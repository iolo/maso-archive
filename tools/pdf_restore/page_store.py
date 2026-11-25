"""Capture mapped scan observations and materialize reviewed articles under work/."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from PIL import Image, __version__ as pillow_version

from .build import build, checked, copy_pin, safe_path, validate_source
from .image_source import load_image
from .inventory import ROOT, digest, pin, write_json
from .ocr import RUNTIME, orient_image, page_ocr, pixel_box
from .package import validate_package


def read(path):
    return json.loads(path.read_bytes())


def page_name(page):
    return f"ocr-{page['source_index']:03d}"


def inputs(folder):
    spec = read(folder / 'storage.json')
    if spec['profile'] != 'jpeg-region-crops-v1' or spec['pillow'] != pillow_version:
        raise ValueError('Unsupported crop profile or Pillow version')
    mapping = validate_package(json.loads(checked(folder, spec['map'])))
    validate_source(mapping, inventory_pins=spec['inventory'])
    if (type(spec['long_edge']) is not int or not 1000 <= spec['long_edge'] <= 6000 or
            mapping['schema_version'] != 2):
        raise ValueError('Invalid scan render settings')
    return spec, mapping


def observe(folder):
    """Capture each missing page once. Publish complete observation directories atomically."""
    spec, mapping = inputs(folder)
    scratch = ROOT / 'work' / 'ocr'
    scratch.mkdir(parents=True, exist_ok=True)
    for page in mapping['pages']:
        name = page_name(page)
        destination = folder / name
        if destination.exists():
            manifest = read(destination / 'observations.json')
            if (manifest['map'] != spec['map'] or manifest['image'] != page['image'] or
                    manifest['long_edge'] != spec['long_edge'] or manifest['pillow'] != spec['pillow']):
                raise ValueError('Existing observation belongs to another input or crop recipe')
            for record in manifest['files']:
                checked(destination, record)
            continue
        with TemporaryDirectory(dir=scratch) as temp:
            working = Path(temp) / name
            page_ocr(folder / spec['map']['path'], None, working, mode='regions',
                     source_index=page['source_index'], scale_to=spec['long_edge'])
            evidence = read(working / 'evidence.json')
            evidence.pop('images')
            with TemporaryDirectory(dir=folder) as stage_name:
                stage = Path(stage_name) / name
                stage.mkdir()
                files = []
                for original in sorted(working.iterdir()):
                    if original.suffix == '.png' or original.name == 'evidence.json':
                        continue
                    shutil.copyfile(original, stage / original.name)
                    files.append(pin(stage, original.name))
                write_json(stage / 'observations.json', dict(**evidence, files=files,
                           map=spec['map'], long_edge=spec['long_edge'], pillow=spec['pillow']))
                stage.rename(destination)


def render_frame(page, long_edge, exclusions):
    """Decode a canonical JPEG, resize, orient, and mask in upright coordinates."""
    with load_image(page) as source:
        source.thumbnail((long_edge, long_edge), Image.Resampling.LANCZOS)
        frame = orient_image(source, page)
        if frame is source:
            frame = frame.copy()
    for bounds in exclusions:
        frame.paste('white', pixel_box(bounds, frame.size))
    return frame


def cached_crops(spec, mapping, page, cache):
    index = page['source_index']
    regions = [r for r in mapping['regions'] if r['source_index'] == index]
    masks = [r['bbox'] for r in mapping['excluded_regions'] if r['source_index'] == index]
    recipe = [spec['profile'], spec['pillow'], page['image']['sha256'], page.get('orientation_correction'),
              spec['long_edge'], masks, [(r['id'], r['bbox']) for r in regions]]
    key = hashlib.sha256(json.dumps(recipe, separators=(',', ':')).encode()).hexdigest()
    dest = cache / key
    if not dest.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=cache) as temp:
            stage = Path(temp) / 'crops'
            stage.mkdir()
            with render_frame(page, spec['long_edge'], masks) as view:
                for region in regions:
                    view.crop(pixel_box(region['bbox'], view.size)).save(safe_path(stage, region['id']+'.png'))
            try:
                stage.rename(dest)
            except OSError:
                if not dest.is_dir():
                    raise
    return dest, regions


def materialize(folder, output, cache):
    """Use the shared article builder with disposable working inputs."""
    if not all(p.resolve().is_relative_to(ROOT/'work') for p in (output, cache)):
        raise ValueError('Place generated variants and exports under work/')
    spec, mapping = inputs(folder)
    reading = read(folder / 'reading.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        base = Path(temp)
        copy_pin(folder, base, spec['map'])
        blocks, figures, order, records, bundles = [], [], [], [], []
        for item in reading['items']:
            if item['kind'] == 'figure':
                figures.append(dict(id=item['id'], region_ids=item['region_ids'],
                                    region_id=item['region_ids'][0], caption=item.get('caption')))
                order.append(dict(type='figure', id=item['id']))
            else:
                block = {**item, 'uncertainties': item.get('uncertainties', [])}
                block['correction_evidence'] = ['corrections.json#'+rid for rid in item['region_ids']]
                blocks.append(block)
                order.append(dict(type='block', id=item['id']))
        for page in mapping['pages']:
            name = page_name(page)
            durable = folder/name
            evidence = read(durable/'observations.json')
            if (evidence['map'] != spec['map'] or evidence['pillow'] != spec['pillow'] or
                    evidence['long_edge'] != spec['long_edge'] or evidence['image'] != page['image']):
                raise ValueError('OCR observation and current crop recipe differ')
            working = base/name
            working.mkdir()
            raw_text = {}
            for record in evidence['files']:
                copy_pin(durable, working, record)
            for row in evidence['results']:
                rid, = row['region_ids']
                raw_text[rid] = pin(base, name+'/'+row['text']['path'])
            crops, regions = cached_crops(spec, mapping, page, cache)
            images = []
            for region in regions:
                rid = region['id']
                filename = rid+'.png'
                shutil.copyfile(safe_path(crops, filename), safe_path(working, filename))
                images.append(pin(working, filename))
                records.append(dict(id=rid, scan=pin(base, name+'/'+filename), raw_ocr=raw_text.get(rid),
                                    corrected_text=reading['region_text'][rid], review_status='source-compared',
                                    review_note=reading['review']))
            manifest = {k:evidence[k] for k in ('source_sha256','source_index','image','runtime','results')}
            if 'orientation_correction' in evidence:
                manifest['orientation_correction'] = evidence['orientation_correction']
            write_json(working/'evidence.json', dict(**manifest, images=images))
            bundles.append(dict(directory=name, manifest=pin(base, name+'/evidence.json')))
        write_json(base/'corrections.json', dict(article_id=mapping['id'], map=spec['map'],
                                                  records=records, blocks=blocks))
        recipe = dict(map=spec['map'], inventory=spec['inventory'], corrections=pin(base,'corrections.json'),
                      ocr_bundles=bundles, runtime=pin(RUNTIME,'runtime.json'), figures=figures,
                      content_order=order, verification=dict(status='sample-reviewed',
                      reviewed_region_ids=[r['id'] for r in records], evidence=[reading['review']],
                      uncertainties=reading['uncertainties']), availability=reading.get('availability', 'readable'),
                      gaps=reading['uncertainties'])
        write_json(base/'recipe.json', recipe)
        return build(base/'recipe.json', output)


def rebuild(manifest_path, output, cache):
    """Rebuild an accepted article and publish only the recorded native result."""
    manifest = read(manifest_path)
    if manifest['profile'] in ('native-jpeg-regions-v1', 'native-pdf-regions-v1'):
        from .native_page_store import rebuild as rebuild_native
        return rebuild_native(manifest_path, output)
    if manifest['profile'] != 'jpeg-region-crops-v1':
        raise ValueError('Expected a shared page-store article manifest')
    folder = safe_path(ROOT, manifest['article_directory'])
    expected = {r['path']: r for r in manifest['input_files']}
    actual = {p.relative_to(ROOT).as_posix() for p in folder.rglob('*') if p.is_file()}
    if len(expected) != len(manifest['input_files']) or expected.keys() != actual:
        raise ValueError('Article input inventory differs from the accepted manifest')
    for name, record in expected.items():
        if pin(ROOT, name) != record:
            raise ValueError(f'Archived article input differs: {name}')
    if output.exists() or not output.resolve().is_relative_to(ROOT/'work'):
        raise ValueError('Choose a fresh export directory under work/')
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temporary:
        stage = Path(temporary) / 'export'
        article = materialize(folder, stage, cache)
        if (article['toc_entry_id'] != manifest['toc_entry_id'] or article['title'] != manifest['title']
                or digest(stage/'manifest.json') != manifest['native_manifest_sha256']):
            raise ValueError('Native export differs from the accepted manifest')
        stage.rename(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('observe').add_argument('article', type=Path)
    export = commands.add_parser('build')
    export.add_argument('article', type=Path)
    replay = commands.add_parser('rebuild')
    replay.add_argument('manifest', type=Path)
    for command in (export, replay):
        command.add_argument('output', type=Path)
        command.add_argument('--cache', type=Path, default=ROOT/'work/cache/page-crops')
    args = parser.parse_args()
    if args.command == 'observe':
        observe(args.article)
    elif args.command == 'build':
        materialize(args.article, args.output, args.cache)
    else:
        rebuild(args.manifest, args.output, args.cache)
