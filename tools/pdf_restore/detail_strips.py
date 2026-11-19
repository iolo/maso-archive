"""Recreate historical detail panels using the strip and resize dimensions in their mapping scripts."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re

from PIL import Image

from .image_covers import read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines
from .review_jpeg_geometry import candidates, jpeg_bytes
from .review_overlays import output_settings


def profiles(directory):
    result = set()
    for path in directory.rglob('*.py'):
        script = path.read_text(errors='replace')
        for m in re.finditer(r'range\(0,\s*\w+\.height,\s*(\d+)\)', script):
            # Only read dimensions from the same loop as the strip operation.
            body = script[m.end():].split('save(', 1)[0][:500]
            height = re.search(r'\by\s*\+\s*(\d+)', body)
            bounds = re.search(r'thumbnail\(\(\s*(\d+)\s*,\s*(\d+)\s*\)', body)
            if height and bounds:
                sizes = tuple(map(int, bounds.groups()))
                resample = 'LANCZOS' if 'LANCZOS' in body else 'BICUBIC'
                result.add((int(m[1]), int(height[1]), sizes, resample))
    return sorted(result)


def qualify(volume):
    history = volume / 'evidence/storage-migration'
    records = {row['path']:row['sha256'] for row in lines(history / 'legacy-inventory/files.jsonl')}
    groups = defaultdict(lambda: defaultdict(list))
    for name, digest in records.items():
        path = Path(name)
        if path.parts[0] != 'restoration' or '-detail-' not in path.name or path.suffix not in ('.png', '.jpg'):
            continue
        for source, index in candidates(name, records, {}):
            if index:
                groups[path.parts[1]][source].append((name, digest, index))
    result = {}
    for batch, sources in sorted(groups.items()):
        settings = profiles(volume / 'restoration' / batch)
        if not settings:
            continue
        for source, group in sources.items():
            with Image.open(historical_path(volume, source)) as image, image.convert('RGB') as parent:
                for name, digest, index in group:
                    if digest in result:
                        continue
                    size, opts = output_settings(historical_path(volume, name))
                    for step, height, bounds, resample in settings:
                        y = step*(index-1)
                        bottom = min(parent.height, y+height)
                        if bottom <= y:
                            continue
                        recipe = dict(box=[0,y,parent.width,bottom], bounds=list(bounds), filter=resample, **opts)
                        if sha256(jpeg_bytes(parent,recipe)).hexdigest() == digest:
                            result[digest] = dict(kind='review-plate', parent_sha256=records[source], recipe=recipe)
                            break
    write_json(history / 'detail-strips.json', result)
    print(volume.name, len(result), 'qualified detail panels')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', choices=('1984-03', '1984-11'))
    qualify(ROOT / 'archive/scans' / parser.parse_args().volume)
