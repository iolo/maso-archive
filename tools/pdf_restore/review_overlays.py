"""Translate historical source-region overview maps into qualified annotation recipes."""
import argparse
from collections import defaultdict
import hashlib
from io import BytesIO
from pathlib import Path
import re

from PIL import Image, ImageDraw, JpegImagePlugin

from .image_covers import checked, read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines
from .page_store import render_frame
from .ocr import pixel_box


def encode(view, recipe):
    out = BytesIO()
    if recipe['format'] == 'PNG':
        view.save(out, format='PNG')
    else:
        view.save(out, format='JPEG', qtables=recipe['qtables'], subsampling=recipe['subsampling'],
                  comment=bytes.fromhex(recipe['comment_hex']))
    return out.getvalue()


def draw_boxes(frame, recipe):
    overview = frame.copy()
    if 'pixel_rectangles' in recipe:
        draw = ImageDraw.Draw(overview)
        for box, color in recipe['pixel_rectangles']:
            draw.rectangle(box, outline=color, width=recipe['line_width'])
        overview.thumbnail(recipe['bounds'], Image.Resampling[recipe['resample']])
        return overview
    if recipe.get('annotate_before_resize'):
        draw = ImageDraw.Draw(overview)
        for label, bbox, kind in recipe['regions']:
            box = pixel_box(bbox, overview.size)
            color = recipe['figure_color'] if kind == 'figure' else recipe['outline']
            draw.rectangle(box, outline=color, width=recipe['line_width'])
            offset = recipe['label_offset']
            if offset is not None:
                draw.text((box[0] + offset, box[1] + offset), label, fill=recipe.get('text_color') or color,
                              stroke_width=recipe.get('label_stroke', 0))
        overview.thumbnail(recipe['bounds'], Image.Resampling[recipe['resample']])
        return overview
    overview.thumbnail(recipe['bounds'], Image.Resampling[recipe['resample']])
    draw = ImageDraw.Draw(overview)
    w,h = overview.size
    for label, bbox in recipe['regions']:
        box = [v * (h if i % 2 else w) for i,v in enumerate(bbox)]
        draw.rectangle(box, outline=recipe['outline'], width=recipe['line_width'])
        if recipe.get('text_color'):
            draw.text((box[0],box[1]), label, fill=recipe['text_color'])
    return overview


def output_settings(path):
    with Image.open(path) as image:
        settings = dict(format=image.format)
        if image.format == 'JPEG':
            settings.update(qtables=list(image.quantization.values()), subsampling=JpegImagePlugin.get_sampling(image),
                            comment_hex=image.info.get('comment',b'').hex())
        return image.size, settings


def march_map(frame, page, regions, size, encoding, bounds, scale, early=False):
    # Different batches used different pen widths; accept exact encoded output only.
    shapes = [b for b in bounds if fits(frame.size, b, size)]
    styles = [(w, 'blue', 'red', None, 3) for w in (4, 5)]
    styles += [(5, 'red', 'blue', 'red', 3), (5, 'red', 'red', 'red', 4)]
    if early:
        styles = [(8,'red','red',None,None), (7,'red','red','red',3),
                  (7,'red','red',None,None), (5,'blue','red',None,5)]
    for width, figure, outline, text, offset in styles:
        for shape in shapes:
            recipe = dict(kind='region-overview', annotate_before_resize=True, page=page,
                          long_edge=scale, bounds=list(shape), resample='BICUBIC' if early else 'LANCZOS', regions=regions,
                          figure_color=figure, outline=outline, text_color=text,
                          line_width=width, label_offset=offset, **encoding)
            yield recipe


def fits(original, bounds, target):
    factor = min(1, bounds[0]/original[0], bounds[1]/original[1])
    return all(abs(v*factor-t) < 1 for v, t in zip(original, target))


def qualify(volume, outline_only=False):
    hist = volume / 'evidence/storage-migration'
    files = {r['path']:r['sha256'] for r in lines(hist / 'legacy-inventory/files.jsonl')}
    march = volume.name == '1984-03'
    maps = defaultdict(list)
    map_hashes = set()
    for name, sha in files.items():
        p = Path(name)
        if not name.startswith('restoration/') or not p.name.endswith('.json') or 'map' not in p.name or sha in map_hashes:
            continue
        m = read(volume / name)
        if not isinstance(m,dict) or not m.get('regions') or not m.get('pages') or not all('image' in row for row in m['pages']):
            continue
        map_hashes.add(sha)
        for page in m['pages']:
            scope = p.parts[1], page['source_filename_number']
            regions = [(r['id'],r['bbox']) for r in m['regions'] if r['source_index']==page['source_index']]
            if march:
                regions = [(r['id'], r['bbox'], r['kind']) for r in m['regions'] if r['source_index'] == page['source_index']]
            pair = (page,regions)
            keys = [scope]
            if outline_only and str(page.get('printed_page', '')).isdigit():
                keys.append((p.parts[1], int(page['printed_page'])))
            for key in keys:
                if pair not in maps[key]:
                    maps[key].append(pair)
    existing_path = hist / 'region-overviews.json'
    existing = read(existing_path) if outline_only and existing_path.exists() else {}
    samples = defaultdict(dict)
    for name, sha in files.items():
        p = Path(name)
        match = re.fullmatch(r'(?:mapped|map)-(\d+)(?:-r\d+)?(?:-overlay)?\.(jpg|png)',p.name)
        if match and sha not in existing and name.startswith('restoration/'):
            samples[p.parts[1],int(match[1])][sha]=name
    result = {}
    scratch = ROOT / 'work/scan-restoration' / (volume.name+'-migration') / ('outline-overlays' if outline_only else 'review-overlays')
    scratch.mkdir(parents=True,exist_ok=True)
    for (batch,number), group in sorted(samples.items()):
        part = scratch / f'{batch}-{number}.json'
        if part.exists():
            result.update(read(part))
            continue
        found = {}
        sizes = []
        for script in (volume/'restoration'/batch).glob('*.py' if march else '*map*.py'):
            body = script.read_text(errors='replace')
            sizes.extend((int(w),int(h)) for w,h in re.findall(r'overview\.thumbnail\(\(\s*(\d+)\s*,\s*(\d+)\s*\)',body))
            if march:
                sizes.extend((int(w),int(h)) for w,h in re.findall(r'(?:overlay|ov|over|preview|im)\.thumbnail\(\(\s*(\d+)\s*,\s*(\d+)\s*\)',body))
        for page,regions in maps[batch,number]:
            scales = (6000, max(page['width_px'],page['height_px']))
            for scale in reversed(scales) if march and outline_only else scales:
                if len(found) == len(group):
                    break
                with render_frame(page,scale,[]) as frame:
                    for sha,name in group.items():
                        if sha in found:
                            continue
                        size,encoding = output_settings(historical_path(volume, name))
                        bounds_options = list(dict.fromkeys([*sizes,size,(size[0],2*size[1]),(2*size[0],size[1])]))
                        if march:
                            for recipe in march_map(frame,page,regions,size,encoding,bounds_options,scale,early=outline_only):
                                with draw_boxes(frame,recipe) as overview:
                                    if overview.size == size and hashlib.sha256(encode(overview,recipe)).hexdigest() == sha:
                                        found[sha] = recipe
                                        break
                            continue
                        for bounds in bounds_options:
                            recipe = dict(kind='region-overview',page=page,long_edge=scale,bounds=list(bounds),
                                          resample='BICUBIC',outline='red',line_width=2,text_color=None if outline_only else 'blue',
                                          regions=regions,**encoding)
                            with draw_boxes(frame,recipe) as overview:
                                if overview.size==size and hashlib.sha256(encode(overview,recipe)).hexdigest()==sha:
                                    found[sha]=recipe
                                    break
        write_json(part,found)
        result.update(found)
    write_json(hist / ('plain-overviews.json' if outline_only else 'region-overviews.json'), result)
    print(volume.name,len(result),'verified labeled page overviews')


def qualify_projected_fields(volume):
    hist = volume / 'evidence/storage-migration'
    original = {r['path']:r['sha256'] for r in lines(hist/'legacy-inventory/files.jsonl')}
    issue = historical_path(volume,'packages/issue-whole-r01/source.json')
    pages = {r['image']['sha256']:r for r in read(issue)['pages']}
    found = {}
    for name in original:
        location = Path(name)
        if location.parts[0] != 'restoration' or 'geometry' not in location.name or location.suffix != '.json':
            continue
        path = volume / name
        doc = read(path)
        if not isinstance(doc,dict) or not isinstance(doc.get('page_overlays'),list):
            continue
        positions = volume/'restoration'/location.parts[1]/'selected-review-crops-01.json'
        if not positions.is_file():
            continue
        crops = {r['region_id']:r for r in read(positions)['records'] if 'crop_pixels' in r}
        for view in doc['page_overlays']:
            if not isinstance(view,dict) or 'view' not in view or 'actual_folio' not in view:
                continue
            target = view['view']
            if target['sha256'] in found:
                continue
            geometries = [read(checked(ROOT,p)) for p in view.get('selected_geometry_files',[])] or [doc]
            boxes = []
            page = None
            for geom in geometries:
                for field in geom.get('fields',[]):
                    crop = crops.get(field.get('region_id'))
                    if not crop or crop.get('actual_folio') != view['actual_folio']:
                        continue
                    page = pages[crop['original_image']['sha256']]
                    x,y,right,bottom = crop['crop_pixels']
                    w,h = geom.get('source_image_size',[right-x,bottom-y])
                    a,b,c,d = field['source_bbox_in_region']
                    color = '#264acc' if field.get('literal') is None else '#008866'
                    boxes.append(([x+a*w,y+b*h,x+c*w,y+d*h],color))
            if not boxes:
                continue
            relative = (ROOT/target['path']).relative_to(volume).as_posix()
            size,encoding = output_settings(historical_path(volume,relative))
            with render_frame(page,6000,[]) as frame:
                for bounds in ((1800,2800),(2000,3000),size):
                    if not fits(frame.size,bounds,size):
                        continue
                    recipe = dict(kind='region-overview',page=page,long_edge=6000,pixel_rectangles=boxes,
                                  line_width=3,bounds=list(bounds),resample='LANCZOS',**encoding)
                    with draw_boxes(frame,recipe) as out:
                        if hashlib.sha256(encode(out,recipe)).hexdigest() == target['sha256']:
                            found[target['sha256']] = recipe
                            break
    write_json(hist/'page-field-overlays.json',found)
    print(volume.name,len(found),'full-page native field overviews recovered')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date',choices=('1984-03','1984-11'))
    parser.add_argument('--outline-only', action='store_true')
    parser.add_argument('--project-fields', action='store_true', help='compare full-page March field overlays')
    args = parser.parse_args()
    volume = ROOT/'archive/scans'/args.date
    if args.project_fields:
        if args.date != '1984-03':
            parser.error('Full-page field projection applies to the March scan restoration')
        qualify_projected_fields(volume)
    else:
        qualify(volume, args.outline_only)
