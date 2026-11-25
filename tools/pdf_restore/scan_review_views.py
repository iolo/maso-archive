"""Render preserved scan review layouts using the volume's intake manifest."""
import argparse
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageOps

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest


def render(volume, recipe, output):
    images = {row['path']: row for row in read(volume / 'manifest.json')['images']}
    canvas = Image.new('RGB', tuple(recipe['size']), recipe.get('background', '#eeeeee'))
    draw = ImageDraw.Draw(canvas)
    if 'white_cells_width' in recipe:
        draw.rectangle((0, 0, recipe['white_cells_width'] - 1, canvas.height - 1), fill='white')
    for item in recipe['items']:
        row = images[item['page']]
        with Image.open(checked(volume, row)) as source:
            if recipe.get('keep_source_comment'):
                canvas.info['comment'] = source.info['comment']
            if draft := recipe.get('draft'):
                source.draft('RGB', tuple(draft))
            view = source
            if 'crop' in item:
                view = view.crop(item['crop'])
            if recipe.get('convert_rgb'):
                view = view.convert('RGB')
            bounds = tuple(item['bounds'])
            method = recipe.get('method', 'contain')
            if method == 'contain':
                view = ImageOps.contain(view, bounds)
            else:
                view.thumbnail(bounds, Image.Resampling[method])
            x, y = item['at']
            if width := item.get('center_in'):
                x += (width - view.width) // 2
            canvas.paste(view, (x, y))
        if 'label' in item:
            draw.text(item['label_at'], item['label'], fill='black')
    canvas.save(output, format='JPEG', quality=recipe['quality'])


def materialize(volume):
    spec = read(volume / 'restoration/review-views.json')
    checked(volume, spec['manifest'])
    work = ROOT / 'work/scan-restoration' / volume.name / 'intake-views'
    for name, recipe in spec['views'].items():
        target = safe_path(work, name)
        if target.is_file() and digest(target) == recipe['sha256']:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=target.parent) as temp:
            candidate = Path(temp) / target.name
            render(volume, recipe, candidate)
            if digest(candidate) != recipe['sha256']:
                raise ValueError(f'Regenerated scan review differs: {name}')
            candidate.replace(target)
    return work


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    args = parser.parse_args()
    if not re.fullmatch(r'\d{4}-\d{2}', args.date):
        parser.error('Expected YYYY-MM')
    print(materialize(ROOT / 'archive/scans' / args.date))
