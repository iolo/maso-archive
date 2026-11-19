"""Recover integer crop bounds for historical PNG review views from canonical scans."""
import argparse
from collections import defaultdict
from pathlib import Path
import re

from PIL import Image, ImageChops

from .image_covers import read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines
from .page_store import render_frame


def exact_box(frame, raw, image):
    if image.mode != frame.mode or image.width > frame.width or image.height > frame.height:
        return None
    width = min(24, image.width)
    # Use several interior scanlines. White margins and dust on a crop edge
    # are poor locators. A match is accepted only after comparing every pixel.
    for fraction in (0.51, 0.23, 0.71):
        x = int((image.width - width) * fraction)
        y = int((image.height - 1) * fraction)
        anchor = image.crop((x, y, x + width, y + 1)).tobytes()
        if len(set(anchor)) < 8:
            continue
        offset = 0
        for _ in range(12):
            offset = raw.find(anchor, offset)
            if offset < 0:
                break
            if offset % 3 == 0:
                row, col = divmod(offset // 3, frame.width)
                left, top = col - x, row - y
                box = (left, top, left + image.width, top + image.height)
                if left >= 0 and top >= 0 and box[2] <= frame.width and box[3] <= frame.height:
                    with frame.crop(box) as crop:
                        if ImageChops.difference(crop, image).getbbox() is None:
                            return box
            offset += 1
    return None


def locate(volume):
    history = volume / 'evidence/storage-migration'
    output = history / 'located-crops.json'
    scratch = ROOT / 'work/scan-restoration' / (volume.name + '-migration') / 'located-crops'
    scratch.mkdir(parents=True, exist_ok=True)
    records = list(lines(history / 'legacy-inventory/files.jsonl'))
    known = {r['sha256'] for r in records if r['path'].startswith('packages/')}
    issue = 'issue-r01' if volume.name == '1984-11' else 'issue-whole-r01'
    pages = {p['source_filename_number']: p for p in read(historical_path(volume, f'packages/{issue}/source.json'))['pages']
             if '/pages/' in p['image']['path']}
    by_page = defaultdict(dict)
    for row in records:
        name, sha = row['path'], row['sha256']
        if sha in known or not name.endswith('.png') or not name.startswith('restoration/'):
            continue
        number = re.search(r'(?:^|[-_/])p(\d{3})(?:[-_.]|$)', name)
        if number and int(number[1]) in pages:
            by_page[int(number[1])][sha] = name
    result = {}
    for number, candidates in sorted(by_page.items()):
        part = scratch / f'page-{number:03}.json'
        if part.exists():
            result.update(read(part))
            continue
        found = {}
        page = pages[number]
        for limit in dict.fromkeys([6000, max(page['width_px'],page['height_px']), 3000, 4000]):
            if len(found) == len(candidates):
                break
            with render_frame(page, limit, []) as frame:
                raw = frame.tobytes()
                for sha, path in candidates.items():
                    if sha in found:
                        continue
                    try:
                        with Image.open(historical_path(volume, path)) as target:
                            box = exact_box(frame, raw, target)
                    except OSError as error:
                        print(f'Historical image decode failed: {path}: {error}', flush=True)
                        continue
                    if box:
                        found[sha] = dict(kind='historical-frame', page=page, long_edge=limit,
                                          exclusions=[], operation=dict(crop=list(box)))
                del raw
        write_json(part, found)
        result.update(found)
    write_json(output, result)
    print(volume.name, len(result), 'exact historical review crop geometries', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', choices=('1984-03','1984-11'))
    locate(ROOT / 'archive/scans' / parser.parse_args().volume)
