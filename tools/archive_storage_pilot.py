"""Pack and restore the two December 1983 storage-pilot articles."""
import argparse
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile

from PIL import Image


ARTICLES = {'editor-note': 'maso-1983-12-toc-0051', 'ad-index': 'maso-1983-12-toc-0056'}
PROFILE = 'december-1983-storage-pilot-v1'
JPEG_PROFILE = 'december-1983-shared-jpeg-v2'
ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def jpeg_path(root, record):
    if not re.fullmatch(r'archive/scans/1983-12/pages/page-[0-9]{3}\.jpg', record['path']):
        raise ValueError('Expected an archived December page JPEG')
    path = root / record['path']
    if path.resolve() != path.absolute():
        raise ValueError('Unexpected linked page JPEG')
    verify_pin(path, record)
    return path


def pack(checkpoint, store):
    objects = store / 'objects' / 'sha256'
    recipes = [read(checkpoint / article / 'recipes.json') for article in ARTICLES]
    profiles = {r['profile'] for r in recipes}
    if profiles == {'archived-jpeg-crop-v2'}:
        profile = JPEG_PROFILE
        inputs = {r['source']['path']: jpeg_path(ROOT, r['source']) for r in recipes}
    elif profiles == {'upright-rgb-crop-v1'}:
        profile = PROFILE
        inputs = {}
    else:
        raise ValueError('Inconsistent recipe profiles')
    for path in sorted(checkpoint.rglob('*')):
        if path.is_symlink():
            raise ValueError('Unexpected link in pilot checkpoint')
        if not path.is_file():
            continue
        if path.suffix.lower() not in {'.json', '.tsv', '.txt'} and not (
                profile == PROFILE and path.name == 'reference.png'):
            raise ValueError(f'Unexpected generated payload: {path}')
        inputs[path.relative_to(checkpoint).as_posix()] = path
    objects.mkdir(parents=True)
    files = {}
    for name, path in inputs.items():
        sha = digest(path)
        obj = objects / sha[:2] / sha
        obj.parent.mkdir(exist_ok=True)
        if not obj.exists():
            shutil.copyfile(path, obj)
        if digest(obj) != sha:
            raise ValueError('Source changed during ingest')
        files[name] = dict(sha256=sha, bytes=obj.stat().st_size)
    (store / 'manifest.json').write_text(json.dumps(dict(profile=profile, files=files),
                                                   indent=2, sort_keys=True) + '\n', encoding='utf-8')


def verify_pin(path, record):
    if path.stat().st_size != record['bytes'] or digest(path) != record['sha256']:
        raise ValueError(f'Durable bytes differ for {path.name}')


def pixel_box(box, size):
    w, h = size
    return [math.floor(box[0]*w), math.floor(box[1]*h), math.ceil(box[2]*w), math.ceil(box[3]*h)]


def reference_view(folder, recipes, page, profile):
    if profile == PROFILE and recipes['profile'] == 'upright-rgb-crop-v1':
        verify_pin(folder / 'reference.png', recipes['reference'])
        return Image.open(folder / 'reference.png')
    if profile != JPEG_PROFILE or recipes['profile'] != 'archived-jpeg-crop-v2':
        raise ValueError('Reference recipe and storage profile differ')
    prep = recipes['render_preparation']
    edge = prep['long_edge']
    if (prep['decode'] != 'JPEG to RGB' or prep['resize'] != 'Pillow thumbnail LANCZOS'
            or type(edge) is not int or edge <= 0):
        raise ValueError('Unsupported JPEG render recipe')
    with Image.open(jpeg_path(folder.parent, page['image'])) as master:
        if master.format != 'JPEG' or master.size != (page['width_px'], page['height_px']):
            raise ValueError('Archived JPEG differs from the source geometry')
        view = master.convert('RGB')
    view.thumbnail((edge, edge), Image.Resampling.LANCZOS)
    return view


def render_article(folder, toc_id, runtime, profile=PROFILE):
    mapping = read(folder / 'map.json')
    reading = read(folder / 'reading.json')
    recipes = read(folder / 'recipes.json')
    observations = read(folder / 'observations/results.json')
    selection = read(folder / 'source-selection.json')
    page, = mapping['pages']
    if (mapping['toc_entry_id'] != toc_id or reading['toc_entry_id'] != toc_id or
            recipes['source'] != page['image'] or observations['image'] != page['image'] or
            recipes['source_index'] != page['source_index'] or observations['source_index'] != page['source_index']):
        raise ValueError('Article or reference page binding differs')
    if (selection['canonical_entry']['id'] != toc_id or selection['source_descriptor'] != mapping['source']
            or selection['selected_page']['image'] != page['image'] or selection['folio_seen'] != page['printed_page']):
        raise ValueError('Selection differs from the canonical entry or scan')
    if observations['source_sha256'] != mapping['source']['sha256']:
        raise ValueError('OCR source descriptor differs')
    verify_pin(runtime, observations['runtime'])
    images = folder / 'views'
    images.mkdir()
    with reference_view(folder, recipes, page, profile) as image:
        if image.mode != 'RGB' or list(image.size) != recipes['render_size']:
            raise ValueError('Reference raster profile differs')
        masks = [pixel_box(r['bbox'], image.size) for r in mapping['excluded_regions']]
        regions = [dict(id=r['id'], crop=pixel_box(r['bbox'], image.size)) for r in mapping['regions']]
        if regions != recipes['regions'] or masks != recipes['exclusions']:
            raise ValueError('Image recipe differs from the source region map')
        for box in masks:
            image.paste('white', box)
        for region in regions:
            if not re.fullmatch(r'[a-z0-9-]+', region['id']):
                raise ValueError('Unsafe region name')
            image.crop(region['crop']).save(images / (region['id'] + '.png'))
    expected = {r['id'] for r in mapping['regions'] if r['kind'] != 'figure'}
    bounds = {r['id']: r['crop'] for r in regions}
    for observation in observations['results']:
        region_id, = observation['region_ids']
        expected.remove(region_id)
        for key in ('text', 'positions', 'settings'):
            record = observation[key]
            if Path(record['path']).name != record['path']:
                raise ValueError('Unsafe observation path')
            verify_pin(folder / 'observations' / record['path'], record)
        settings = read(folder / 'observations' / observation['settings']['path'])
        if (settings['package']['sha256'] != digest(folder / 'map.json') or
                settings['region_ids'] != [region_id] or settings['crop_pixels'] != bounds[region_id] or
                settings['image'] != page['image'] or settings['runtime'] != observations['runtime'] or
                settings['render_size'] != recipes['render_size']):
            raise ValueError('Recognition settings or input geometry differ')
    if expected:
        raise ValueError('Missing recognition results')
    reading_regions = {reading['title_region']}
    if 'paragraphs' in reading:
        reading_regions.add(reading['figure']['region'])
        for paragraph in reading['paragraphs']:
            reading_regions.update(paragraph['regions'])
    else:
        reading_regions.update(column['region'] for column in reading['columns'])
    if reading_regions != set(bounds):
        raise ValueError('Reading omits or misidentifies a mapped region')


def restore(store, output, manifest_sha256):
    manifest_file = store / 'manifest.json'
    if digest(manifest_file) != manifest_sha256:
        raise ValueError('Manifest differs from receipt')
    manifest = read(manifest_file)
    if manifest['profile'] not in (PROFILE, JPEG_PROFILE):
        raise ValueError('Unsupported pilot profile')
    for name, record in manifest['files'].items():
        rel = PurePosixPath(name)
        sha = record['sha256']
        if (rel.is_absolute() or '..' in rel.parts or rel.as_posix() != name or
                not rel.parts or '\\' in name or not re.fullmatch(r'[0-9a-f]{64}', sha)):
            raise ValueError('Invalid pilot manifest entry')
        obj = store / 'objects/sha256' / sha[:2] / sha
        if obj.resolve() != obj.absolute():
            raise ValueError('Unexpected linked object')
        dst = output / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(obj, dst)
        verify_pin(dst, record)
    for name, toc_id in ARTICLES.items():
        render_article(output / name, toc_id, output / 'runtime.json', manifest['profile'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('pack', 'restore'))
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--manifest-sha256', help='trusted digest from the pilot receipt')
    args = parser.parse_args()
    source, dest = args.source.resolve(), args.destination.absolute()
    if dest.resolve().is_relative_to(ROOT / 'archive'):
        parser.error('Put portable pilot bundles and materializations outside the live archive')
    if (dest.exists() or dest.is_symlink() or dest.resolve().is_relative_to(source)
            or source.is_relative_to(dest.resolve())):
        parser.error('Use a fresh destination outside the source tree')
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        stage = Path(temp) / 'result'
        stage.mkdir()
        if args.action == 'pack':
            pack(source, stage)
        else:
            if not args.manifest_sha256:
                parser.error('Restore requires --manifest-sha256')
            restore(source, stage, args.manifest_sha256)
        stage.rename(dest)


if __name__ == '__main__':
    main()
