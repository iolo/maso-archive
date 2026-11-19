"""Recover native field, connector and row annotations from preserved review records."""
import argparse
from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw

from .image_covers import checked, read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines, project_pin
from .review_overlays import encode, output_settings


def draw_geometry(base, geometry, style):
    view = base.convert('RGB')
    draw = ImageDraw.Draw(view)
    w, h = view.size
    for connector in geometry['connectors']:
        points = [(x * w, y * h) for x, y in connector['source_path_in_region']]
        draw.line(points, fill='#3355df', width=3)
    for field in geometry['fields']:
        left, top, right, bottom = field['source_bbox_in_region']
        color = '#a13b74' if style == 'literal' and field.get('literal') is None else '#008866'
        draw.rectangle((left*w, top*h, right*w, bottom*h), outline=color, width=2)
    dx, dy = (20, 12) if style == 'literal' else (26, 10)
    for i, row in enumerate(geometry['rows'], 1):
        left, top, _, _ = row['source_bbox_in_region']
        draw.text((max(0, left*w-dx), max(0, top*h-dy)), str(i), fill='#bb3355')
    return view


def render(parent, recipe):
    geometry = read(checked(ROOT, recipe['geometry']))
    with draw_geometry(parent, geometry, recipe['style']) as image:
        if 'bounds' in recipe:
            image.thumbnail(recipe['bounds'], Image.Resampling.LANCZOS)
        return encode(image, recipe)


def qualify(volume):
    history = volume / 'evidence/storage-migration'
    lookup = {r['path']: r for r in lines(history / 'legacy-inventory/files.jsonl')}
    result = {}
    for name in lookup:
        if not name.startswith('restoration/') or 'geometry-' not in Path(name).name or not name.endswith('.json'):
            continue
        path = volume / name
        geometry = read(path)
        if not isinstance(geometry, dict):
            continue
        overlays = geometry.get('overlays')
        if not isinstance(overlays, dict) or 'full' not in overlays or not isinstance(geometry.get('source_crop'), dict):
            continue
        if not all(isinstance(geometry.get(k), list) for k in ('fields', 'rows', 'connectors')):
            continue
        source = geometry['source_crop']
        base = (ROOT / source['path']).relative_to(volume).as_posix()
        if lookup.get(base, {}).get('sha256') != source['sha256']:
            continue
        with Image.open(historical_path(volume, base)) as parent:
            for label in ('full', 'review_view'):
                target = overlays.get(label)
                if not isinstance(target, dict) or target['sha256'] in result:
                    continue
                filename = (ROOT / target['path']).relative_to(volume).as_posix()
                if lookup.get(filename, {}).get('sha256') != target['sha256']:
                    continue
                size, opts = output_settings(historical_path(volume, filename))
                for style in ('standard', 'literal'):
                    recipe = dict(geometry=project_pin(path), style=style, **opts)
                    if label == 'review_view':
                        recipe['bounds'] = [1200, 2400]
                    try:
                        data = render(parent, recipe)
                    except (KeyError, TypeError, ValueError):
                        continue
                    if sha256(data).hexdigest() == target['sha256']:
                        result[target['sha256']] = dict(kind='native-overlay', parent_sha256=source['sha256'], recipe=recipe)
                        break
    write_json(history / 'native-overlays.json', result)
    print(volume.name, len(result), 'exact native annotation views', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', choices=('1984-03', '1984-11'))
    qualify(ROOT / 'archive/scans' / parser.parse_args().volume)
