"""Recover page, region and eligible-page recipes from frozen maps and OCR observations."""
import argparse
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageChops

from .image_covers import read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines
from .ocr import pixel_box
from .page_store import render_frame


def named_regions(value):
    if isinstance(value, dict):
        if all(k in value for k in ('pixel_bounds', 'render_scale_to', 'asset')):
            yield value
        else:
            for child in value.values():
                yield from named_regions(child)
    elif isinstance(value, list):
        for child in value:
            yield from named_regions(child)


def image_for(frame, operation):
    if 'crop' in operation:
        crop = frame.crop(operation['crop'])
        if 'resize' in operation:
            with crop:
                return crop.resize(operation['resize'], Image.Resampling[operation['filter']])
        return crop
    if 'eligible' in operation:
        img = Image.new('RGB', frame.size, 'white')
        for box in operation['eligible']:
            img.paste(frame.crop(box), box)
        return img
    return frame.copy()


def compare(root, path, img):
    with Image.open(historical_path(root, path)) as original:
        return (img.size == original.size and img.mode == original.mode and
                ImageChops.difference(img, original).getbbox() is None)


def qualify(volume):
    output = volume / 'evidence/storage-migration/historical-frames.json'
    history = {r['path']: r['sha256'] for r in lines(volume / 'evidence/storage-migration/legacy-inventory/files.jsonl')}
    by_hash = defaultdict(list)
    for name, sha in history.items():
        by_hash[sha].append(name)
    bindings = read(output) if output.exists() else {}
    def record(page, scale, masks, operations):
        candidates = [(name, op) for name, op in operations if name in history and history[name] not in bindings]
        if not candidates:
            return
        with render_frame(page, scale, masks) as frame:
            for name, op in candidates:
                with image_for(frame, op) as result:
                    if compare(volume, name, result):
                        bindings[history[name]] = dict(kind='historical-frame', page=page, long_edge=scale,
                                                       exclusions=masks, operation=op)
    for name in history:
        if not name.startswith('classifications/') or '/group-' not in name or not name.endswith('.json'):
            continue
        doc = read(volume / name)
        for region in named_regions(doc):
            filename = str(Path(name).parent / region['asset']['path'])
            record(doc['source_view'], region['render_scale_to'], [], [(filename, dict(crop=region['pixel_bounds']))])
    print(volume.name, len(bindings), 'distinct historic frames after headings', flush=True)
    for name in history:
        if not name.startswith('restoration/') or not name.endswith('/evidence.json'):
            continue
        bundle = read(volume / name)
        if not isinstance(bundle, dict) or not bundle.get('image') or not bundle.get('results'):
            continue
        folder = Path(name).parent
        setting_name = str(folder / bundle['results'][0]['settings']['path'])
        if setting_name not in history:
            continue
        setting = read(volume / setting_name)
        maps = by_hash[setting.get('package', {}).get('sha256')]
        if not maps:
            continue
        mapping = read(historical_path(volume, maps[0]))
        if not mapping.get('regions') or 'source_index' not in bundle:
            continue
        index = bundle['source_index']
        page = next((r for r in mapping['pages'] if r['source_index'] == index), None)
        if not page or page['image'] != bundle['image']:
            continue
        scale = setting['render_scale_to']
        size = setting['render_size']
        regions = {r['id']: pixel_box(r['bbox'], size) for r in mapping['regions'] if r['source_index'] == index}
        masks = [r['bbox'] for r in mapping['excluded_regions'] if r['source_index'] == index]
        raw_page = {k: v for k, v in page.items() if k != 'orientation_correction'}
        record(raw_page, scale, [], [(str(folder / 'page.png'), {})])
        operations = [(str(folder / (rid + '.png')), dict(crop=box)) for rid, box in regions.items()]
        operations.append((str(folder / 'eligible-page.png'), dict(eligible=list(regions.values()))))
        record(page, scale, masks, operations)
    write_json(output, bindings)
    print(volume.name, len(bindings), 'qualified image recipes', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', choices=('1984-03','1984-11'))
    qualify(ROOT / 'archive/scans' / parser.parse_args().volume)
