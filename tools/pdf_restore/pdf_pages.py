"""Prepare and verify canonical page PNGs for a previously restored PDF volume."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import errno
import fcntl
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image

from .inventory import ROOT, digest, pin, write_json

INVENTORY = Path('archive/pdf/shared/restoration/inventory/sources.json')
PROFILE = 'poppler-pdf-pages-v1'


def inventory_path(date):
    # The expanded inventory first assigned canonical identities to the 1995 donations.
    if date in {'1995-03', '1995-07'}:
        return INVENTORY.parent.parent / 'inventory-2026-11-04/sources.json'
    return INVENTORY


def source_for(date):
    sources = json.loads((ROOT / inventory_path(date)).read_bytes())['sources']
    selected = [s for s in sources if s['provisional_issue_id'] == 'maso-' + date]
    if len(selected) != 1:
        raise ValueError(f'Expected one dated PDF source for {date}')
    return selected[0]


def historical_scales(volume, source):
    """Count distinct OCR inputs once even when copied into many assemblies."""
    counts = defaultdict(Counter)
    seen = set()
    for directory, _, files in os.walk(volume):
        for name in files:
            if not name.endswith('.settings.json'):
                continue
            raw = (Path(directory) / name).read_bytes()
            key = hashlib.sha256(raw).digest()
            if key in seen:
                continue
            seen.add(key)
            record = json.loads(raw)
            if record.get('source_sha256') != source['sha256']:
                continue
            scale = record.get('render_scale_to', record.get('scale_to'))
            number = record.get('pdf_page')
            if scale is None or number is None:
                continue
            if not (1 <= number <= source['page_count'] and 1000 <= scale <= 6000):
                raise ValueError(f'Invalid historical render settings in {directory}/{name}')
            counts[number][scale] += 1
    return counts


def manifest_path(volume):
    return volume / 'restoration/reference-pages.json'


def mapped_pages(package, root):
    """Resolve a PDF map to its archived edition if that volume has prepared pages."""
    if package['schema_version'] != 1:
        return None
    date = package['issue_id'].removeprefix('maso-')
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}', date):
        raise ValueError('Invalid PDF volume identity')
    volume = root / 'archive/pdf' / date
    path = manifest_path(volume)
    storage = volume / 'reference/storage.json'
    if storage.is_file():
        from .image_covers import checked
        descriptor = json.loads(storage.read_bytes())
        recipe = json.loads(checked(root, descriptor['recipe']).read_bytes())
        if recipe['page_map'] != pin(root, path.relative_to(root).as_posix()):
            raise ValueError('Canonical page map differs from the selected volume')
    if not path.exists():
        return None
    manifest = json.loads(path.read_bytes())
    expected = {k: package['source'][k] for k in ('path', 'sha256', 'bytes')}
    if manifest['profile'] != PROFILE or manifest['volume'] != date or manifest['source'] != expected:
        raise ValueError('Mapped PDF differs from the canonical page set')
    pages = {}
    for page in package['pages']:
        index = page['pdf_index']
        if type(index) is not int or not 0 <= index < len(manifest['pages']):
            raise ValueError('Mapped page falls outside the PDF')
        canonical = manifest['pages'][index]
        if (page['pdf_page'] != index + 1 or
                any(page[k] != canonical[k] for k in
                    ('pdf_index', 'pdf_page', 'MediaBox', 'CropBox', 'rotation', 'width_pt', 'height_pt'))):
            raise ValueError('Mapped PDF page geometry differs from the canonical reference')
        name = f"pages/page-{index + 1:03d}.png"
        if canonical['image']['path'] != name or pin(volume, name) != canonical['image']:
            raise ValueError('Mapped PDF reference image differs')
        pages[index] = (volume / name, canonical)
    return pages


def prepare_raster(path, scale_to, reference=None):
    """Decode an archived PDF page at its canonical size or the requested OCR scale."""
    path = Path(path)
    volume = path.parent.parent
    if path.parent == volume / 'pages' and manifest_path(volume).is_file():
        from io import BytesIO
        from .source_raster import historical_bytes, page_record, scaled
        page = page_record(volume, path.name)
        if reference and reference['sha256'] != page['image']['sha256']:
            path = BytesIO(historical_bytes(volume, reference))
        elif 'source_raster' in page:
            with Image.open(BytesIO(scaled(volume, page, scale_to))) as sampled:
                return sampled.copy()
    with Image.open(path) as source:
        if max(source.size) == scale_to:
            return source.copy()
        ratio = scale_to / max(source.size)
        size = tuple(max(1, round(v * ratio)) for v in source.size)
        return source.resize(size, Image.Resampling.LANCZOS)


def check(volume):
    manifest = json.loads(manifest_path(volume).read_bytes())
    source = source_for(volume.name)
    expected_source = {k: source[k] for k in ('path', 'bytes', 'sha256')}
    if (manifest['profile'] != PROFILE or manifest['source'] != expected_source or
            len(manifest['pages']) != source['page_count']):
        raise ValueError('Unexpected PDF reference source or page count')
    if manifest['volume'] != volume.name or manifest['inventory'] != pin(ROOT, inventory_path(volume.name).as_posix()):
        raise ValueError('Reference page inventory or edition differs')
    names = set()
    for geometry, record in zip(source['pages'], manifest['pages'], strict=True):
        name = f"pages/page-{geometry['pdf_page']:03d}.png"
        if (record['image'] != pin(volume, name) or
                any(record[k] != geometry[k] for k in geometry if k != 'text_layer')):
            raise ValueError(f'PDF page identity or source geometry differs: {name}')
        with Image.open(volume / name) as image:
            if image.format != 'PNG' or list(image.size) != record['size_px'] or image.mode != 'RGB':
                raise ValueError(f'Unexpected reference image: {name}')
            image.verify()
        names.add(Path(name).name)
    if names != {p.name for p in (volume / 'pages').iterdir()}:
        raise ValueError('Unexpected contents in pages directory')
    return manifest


def prepare(date, jobs):
    source = source_for(date)
    volume = ROOT / 'archive/pdf' / date
    scratch = ROOT / 'work/pdf-storage-migration' / date
    scratch.mkdir(parents=True, exist_ok=True)
    with (scratch / 'prepare.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if manifest_path(volume).is_file():
            return check(volume)
        original = {k: source[k] for k in ('path', 'bytes', 'sha256')}
        if pin(ROOT, source['path']) != original:
            raise ValueError('Donated PDF differs from the archived inventory')
        scales = historical_scales(volume, source)
        frequency = sum(scales.values(), Counter())
        default = max(frequency, key=lambda s: (frequency[s], s)) if frequency else 3000
        binary = Path(shutil.which('pdftoppm')).resolve()
        renderer = dict(name=binary.name, sha256=digest(binary),
                        version=subprocess.check_output([binary, '-v'], stderr=subprocess.STDOUT)
                        .decode().splitlines()[0])
        staged = scratch / 'reference-pages'
        staged.mkdir(exist_ok=True)
        def render(page):
            number = page['pdf_page']
            scale = max(scales[number], default=default)
            filename = f'page-{number:03d}.png'
            receipt = staged / f'{filename}.json'
            settings = dict(source_sha256=source['sha256'], renderer=renderer, scale_to=scale,
                            pdf_page=number)
            target = staged / filename
            if target.is_file() and receipt.is_file():
                try:
                    saved = json.loads(receipt.read_bytes())
                except (ValueError, UnicodeError):
                    saved = None
                if (isinstance(saved, dict) and saved.get('settings') == settings and
                        saved.get('pin') == pin(staged, filename) and isinstance(saved.get('record'), dict)):
                    return saved['record']
            # Regenerate an interrupted or stale scratch render from the pinned PDF.
            with TemporaryDirectory(dir=staged) as temp:
                prefix = Path(temp) / 'page'
                subprocess.run([binary, '-f', str(number), '-l', str(number), '-singlefile',
                                '-scale-to', str(scale), '-png', ROOT / source['path'], prefix],
                               capture_output=True, check=True)
                png = prefix.with_suffix('.png')
                with Image.open(png) as image:
                    image.load()
                    if image.format != 'PNG' or image.mode != 'RGB' or max(image.size) != scale:
                        raise ValueError(f'Unexpected Poppler RGB output on page {number}')
                    size = list(image.size)
                png.replace(target)
                file_pin = pin(staged, filename)
                record = {k: v for k, v in page.items() if k != 'text_layer'}
                record.update(image={**file_pin, 'path': 'pages/' + filename}, size_px=size,
                              scale_to=scale, historical_scales=sorted(scales[number]))
                tmp_receipt = Path(temp) / 'receipt.json'
                write_json(tmp_receipt, dict(settings=settings, pin=file_pin, record=record))
                tmp_receipt.replace(receipt)
                return record
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            pages = list(pool.map(render, source['pages']))
        if pin(ROOT, source['path']) != original:
            raise ValueError('Source changed during rendering')
        target_dir = volume / 'pages'
        if not target_dir.exists():
            with TemporaryDirectory(dir=volume) as temp:
                output = Path(temp) / 'pages'
                output.mkdir()
                for page in pages:
                    filename = Path(page['image']['path']).name
                    try:
                        os.link(staged / filename, output / filename)
                    except OSError as error:
                        if error.errno != errno.EXDEV:
                            raise
                        shutil.copyfile(staged / filename, output / filename)
                output.rename(target_dir)
        for page in pages:
            if pin(volume, page['image']['path']) != page['image']:
                raise ValueError('Conflicting published page')
        if set(p.name for p in target_dir.iterdir()) != {Path(p['image']['path']).name for p in pages}:
            raise ValueError('Unexpected published page inventory')
        with TemporaryDirectory(dir=manifest_path(volume).parent) as temp:
            manifest = Path(temp) / 'reference-pages.json'
            write_json(manifest, dict(profile=PROFILE, volume=date, source=original, renderer=renderer,
                                      inventory=pin(ROOT, inventory_path(volume.name).as_posix()), pages=pages))
            manifest.replace(manifest_path(volume))
        result = check(volume)
        for page in pages:
            filename = Path(page['image']['path']).name
            (staged / filename).unlink()
            (staged / (filename + '.json')).unlink()
        return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'check'))
    parser.add_argument('date')
    parser.add_argument('--jobs', type=int, default=6)
    args = parser.parse_args()
    result = (prepare(args.date, args.jobs) if args.action == 'prepare'
              else check(ROOT / 'archive/pdf' / args.date))
    print(args.date, len(result['pages']), 'verified PDF reference pages')
