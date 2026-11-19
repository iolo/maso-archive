"""Replay review sheets made from identified parent images and vector annotations."""
from collections import Counter
from contextlib import ExitStack, contextmanager
from hashlib import sha256

from PIL import Image, ImageDraw, ImageFont

from .image_covers import checked
from .inventory import ROOT
from .review_overlays import encode, output_settings
from .legacy_variants import historical_path


@contextmanager
def painted(recipe, inputs):
    reuse = Counter(op['input'] for op in recipe['operations'] if op['kind'] == 'image' and 'crop' in op)
    with ExitStack() as opened, Image.new('RGB', recipe['size'], recipe['background']) as canvas:
        crop_sources = {}
        fonts = {}
        draw = ImageDraw.Draw(canvas)
        for op in recipe['operations']:
            kind = op['kind']
            if kind == 'image':
                if 'crop' in op:
                    key = op['input']
                    if reuse[key] == 1:
                        with Image.open(inputs[key]) as source:
                            view = source.crop(op['crop'])
                    else:
                        if key not in crop_sources:
                            crop_sources[key] = opened.enter_context(Image.open(inputs[key]))
                        view = crop_sources[key].crop(op['crop'])
                else:
                    view = Image.open(inputs[op['input']])
                if 'bands' in op:
                    panel = Image.new('RGB', op['panel_size'], op['panel_background'])
                    with view:
                        for band in op['bands']:
                            with view.crop(band['crop']) as portion:
                                panel.paste(portion, tuple(band['at']))
                    view = panel
                if 'quarter_turn' in op:
                    with view:
                        view = view.transpose(Image.Transpose[op['quarter_turn']])
                with view:
                    if 'pixels' in op:
                        with view.resize(op['pixels'], Image.Resampling[op['filter']]) as resized:
                            canvas.paste(resized, tuple(op['at']))
                        continue
                    if 'bounds' in op:
                        view.thumbnail(op['bounds'], Image.Resampling[op.get('filter','BICUBIC')])
                    canvas.paste(view, tuple(op['at']))
            elif kind == 'panel':
                with painted(op, inputs) as panel:
                    if 'bounds' in op:
                        panel.thumbnail(op['bounds'], Image.Resampling[op['filter']])
                    canvas.paste(panel, tuple(op['at']))
            elif kind == 'rectangle':
                draw.rectangle(op['box'], outline=op['color'], width=op['width'], fill=op.get('fill'))
            elif kind == 'line':
                draw.line([tuple(point) for point in op['points']], fill=op['color'], width=op['width'])
            elif kind == 'ellipse':
                draw.ellipse(op['box'], fill=op.get('color'), outline=op.get('outline'), width=op.get('width', 1))
            elif kind == 'text':
                font = None
                if 'font' in op:
                    record = op['font']
                    key = (record['file']['sha256'], record['size'])
                    if key not in fonts:
                        path = checked(ROOT, record['file'])
                        fonts[key] = ImageFont.truetype(str(path), record['size'])
                    font = fonts[key]
                draw.text(op['at'], op['text'], fill=op['color'], font=font, stroke_width=op.get('stroke_width', 0))
            else:
                raise ValueError(f'Unknown review canvas operation: {kind}')
        if 'output_crop' in recipe:
            canvas = opened.enter_context(canvas.crop(recipe['output_crop']))
        if 'output_pixels' in recipe:
            canvas = opened.enter_context(canvas.resize(recipe['output_pixels'], Image.Resampling[recipe['output_filter']]))
        if 'output_bounds' in recipe:
            canvas.thumbnail(recipe['output_bounds'], Image.Resampling[recipe['output_filter']])
        yield canvas


def render(recipe, inputs):
    with painted(recipe, inputs) as canvas:
        return encode(canvas, recipe)


def image_inputs(operations):
    for op in operations:
        if op['kind'] == 'image':
            yield op['input']
        elif op['kind'] == 'panel':
            yield from image_inputs(op['operations'])


def capture(volume, files, media, target, operations, background, *, canvas_size=None, output_bounds=None, output_filter='BICUBIC', output_crop=None):
    name = target.relative_to(volume).as_posix()
    parents = list(dict.fromkeys(image_inputs(operations)))
    size, encoding = output_settings(historical_path(volume, name))
    recipe = dict(size=list(canvas_size or size), background=background, operations=operations, **encoding)
    if output_crop:
        recipe['output_crop'] = list(output_crop)
    if output_bounds:
        recipe.update(output_bounds=list(output_bounds), output_filter=output_filter)
    inputs = {sha: historical_path(volume, media[sha]) for sha in parents}
    if sha256(render(recipe, inputs)).hexdigest() != files[name]:
        return {}
    return {files[name]: dict(kind='review-canvas', parent_hashes=parents, recipe=recipe)}
