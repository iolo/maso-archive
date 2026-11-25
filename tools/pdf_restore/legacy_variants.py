"""Resolve historical scan image paths through qualified page recipes and source pins."""
import argparse
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest, pin, write_json
from .page_store import render_frame
from .review_thumbnail import encode


def lines(path):
    with path.open(encoding='utf-8') as stream:
        for line in stream:
            yield json.loads(line)


def historical_path(volume, name):
    """Locate an inventoried input during migration, including after retirement."""
    roots = (volume, volume / 'evidence/storage-migration/historical',
             ROOT / 'work/scan-restoration' / (volume.name + '-migration') / 'legacy-rollback')
    for root in roots:
        path = safe_path(root, name)
        if path.is_file():
            return path
    index = volume / 'evidence/storage-migration/image-bindings.json'
    from .revision_inventory import indexed_volume, recipes_path
    if index.is_file() or recipes_path(volume).is_file():
        record = indexed_volume(volume).get(name)
        if record is not None:
            folder = ROOT / 'work/scan-restoration' / (volume.name + '-migration') / 'replayed-inputs'
            target = folder / (record['sha256'] + Path(name).suffix)
            if not target.is_file() or digest(target) != record['sha256']:
                restore(record, target)
            return target
    raise FileNotFoundError(f'Missing historical input in {volume.name}: {name}')


@lru_cache(maxsize=2)
def indexed_paths(index, revision):
    """Refresh the in-process lookup when a new retirement journal is published."""
    return {name: record for record in read(index)['assets'] for name in record['paths']}



def binding_index(volume):
    """Identify every occurrence, including copies embedded in intermediate revisions."""
    history = volume / 'evidence/storage-migration'
    paths = defaultdict(list)
    sources = {}
    for record in lines(history / 'legacy-inventory/files.jsonl'):
        name = record['path']
        if name.endswith(('.png', '.jpg')):
            paths[record['sha256']].append(name)
        if name.startswith(('covers/', 'extras/', 'pages/')):
            sources[record['sha256']] = dict(kind='reference', file=project_pin(volume / name))
    for path in sorted((volume / 'packages/whole-issue').glob('*.json')):
        spec = read(path)
        folder = safe_path(ROOT, spec['article_directory'])
        geometry = read(checked(folder, spec['geometry']))
        records = {r['path']: r for r in read(folder / 'manifest.json')['files']}
        geo = project_pin(folder / 'geometry.json')
        for frame_index, frame in enumerate(geometry['frames']):
            for row in frame['regions']:
                source_hash = records[row['path']]['sha256']
                sources.setdefault(source_hash, dict(kind='region', geometry=geo, frame=frame_index, path=row['path']))
    for path in sorted((history / 'source-views').glob('*.json')):
        spec = read(path)
        sources[spec['historical_view']['sha256']] = dict(kind='thumbnail', recipe=project_pin(path))
    intake = volume / 'restoration/intake-views.json'
    if intake.exists():
        for row in read(intake)['images']:
            sources[row['sha256']] = dict(kind='intake-view', recipe=project_pin(intake), path=row['path'])
    historical_frames = history / 'verified-frames.json'
    if not historical_frames.is_file():
        historical_frames = history / 'verified-frames-checkpoint.json'
    if historical_frames.exists():
        for sha, frame in read(historical_frames).items():
            sources.setdefault(sha, frame)
    for name in ('region-overviews.json', 'page-field-overlays.json', 'plain-overviews.json', 'page-thumbnails.json', 'extra-thumbnails.json', 'unmapped-details.json', 'enlarged-details.json', 'repair-masks.json'):
        path = history / name
        if path.exists():
            for sha, binding in read(path).items():
                sources.setdefault(sha, binding)
    # The earlier March supplemental edition also copied preserved PDF packages.
    # Bind those exact bytes to their existing independent PDF archive.
    if volume.name == '1984-03':
        pdf = ROOT / 'archive/pdf/1984-03/reference'
        migrated = (pdf / 'storage.json').is_file()
        manifest = (pdf.parent / 'packages/shared-page-volume/historical-manifest.json'
                    if migrated else pdf / 'manifest.json')
        for record in read(manifest)['files']:
            if record['sha256'] in paths and record['sha256'] not in sources:
                if migrated:
                    file = {**record, 'path': (pdf.relative_to(ROOT) / record['path']).as_posix()}
                else:
                    file = project_pin(checked(pdf, record))
                sources[record['sha256']] = dict(kind='pdf-archive-input', file=file)
    incident = history / 'incident-sources.json'
    if incident.exists():
        sources.update(read(incident))
    derived = []
    for name in ('jpeg-plates-v2.json', 'png-details.json', 'detail-strips.json',
                 'recorded-details.json', 'linked-previews.json', 'field-plates.json', 'grid-canvases.json', 'map-atlases.json', 'cover-sheets.json', 'review-canvases.json', 'row-boards.json', 'native-overlays.json', 'interrupted-images.json'):
        if (history / name).exists():
            derived.extend(read(history / name).items())
    # Several historical revisions may retain valid recipes for the same image.
    # Resolve from a preserved source, leaving cycles without a source unresolved.
    while True:
        previous = len(sources)
        for sha, row in derived:
            if sha in sources:
                continue
            if row['kind'] == 'review-canvas':
                if all(parent in sources for parent in row['parent_hashes']):
                    sources[sha] = dict(**row, parents={parent:sources[parent] for parent in row['parent_hashes']})
            elif row['parent_sha256'] in sources:
                sources[sha] = dict(**row, parent=sources[row['parent_sha256']])
        if len(sources) == previous:
            break
    return sources, paths


def project_pin(path):
    return pin(ROOT, path.relative_to(ROOT).as_posix())


def catalog(volume):
    sources, paths = binding_index(volume)
    return dict(volume=volume.name, assets=[
        dict(sha256=sha, paths=paths[sha], binding=sources[sha])
        for sha in sorted(paths.keys() & sources.keys())])


class SupersededView(FileNotFoundError):
    """The owner retired this historical presentation after checking the accepted volume."""


def regenerate(binding, target):
    kind = binding['kind']
    if kind == 'ocr-response-element':
        import base64
        response = read(checked(ROOT, binding['response']))
        element, = [e for e in response['elements'] if e['id'] == binding['element_id']]
        target.write_bytes(base64.b64decode(element['base64_encoding'], validate=True))
    elif kind == 'pdf-reference-render':
        from .pdf_page_views import render, write_page_render
        volume = safe_path(ROOT / 'archive/pdf', binding['volume'])
        if 'mask' in binding:
            from PIL import Image
            with TemporaryDirectory(dir=target.parent) as temp:
                frame = Path(temp) / 'page.png'
                write_page_render(volume, binding['view'], frame)
                with Image.open(frame) as source:
                    render(source, binding['mask']).save(target, format='PNG')
        else:
            write_page_render(volume, binding['view'], target)
    elif kind == 'pdf-sampled-page':
        from .source_raster import page_record, scaled
        path = checked(ROOT, binding['file'])
        volume = path.parent.parent
        target.write_bytes(scaled(volume, page_record(volume, path.name), binding['scale']))
    elif kind == 'pdf-archive-input' and not safe_path(ROOT, binding['file']['path']).is_file():
        name = Path(binding['file']['path'])
        volume = ROOT.joinpath(*name.parts[:3])
        from .revision_inventory import indexed_volume
        row = indexed_volume(volume)[Path(*name.parts[3:]).as_posix()]
        if row['sha256'] != binding['file']['sha256']:
            raise ValueError('Historical PDF reference differs from scan binding')
        regenerate(row['binding'], target)
    elif kind == 'reference' and '/evidence/storage-migration/retained-images/' in binding['file']['path']:
        from .pdf_page_views import resolve
        source = safe_path(ROOT, binding['file']['path'])
        if source.exists():
            shutil.copyfile(checked(ROOT, binding['file']), target)
        else:
            volume = ROOT.joinpath(*source.relative_to(ROOT).parts[:3])
            sha = binding['file']['sha256']
            from .revision_inventory import dispositions
            retired, captures, rebound = dispositions(volume)
            if sha in captures:
                record = {**binding['file'], 'path': captures[sha]}
                shutil.copyfile(checked(volume, record), target)
                return
            if sha in rebound:
                regenerate(rebound[sha], target)
                return
            if sha in retired:
                raise SupersededView(f'{volume.name} superseded checkpoint view was retired: {sha}')
            from .pdf_page_views import recipe_path, recipes
            views = recipe_path(volume)
            if views.is_file() and sha in recipes(views, views.stat().st_mtime_ns):
                resolve(volume, sha, target)
            elif (volume / 'restoration/historical-panels.json').is_file() and sha in read(volume / 'restoration/historical-panels.json')['panels']:
                from .historical_panels import replay
                replay(volume, sha, target)
            else:
                from .pdf_volume_store import materialize_metadata
                recipe = volume / 'packages/shared-page-volume/recipe.json'
                spec = read(recipe)
                record = next((row for row in spec['metadata'] if row['sha256'] == sha), None)
                if record is None:
                    raise FileNotFoundError(f'No historical image source for {volume.name} {sha}')
                materialize_metadata(recipe, spec, record, target)
    elif kind == 'reference' and binding['file']['path'].startswith('archive/pdf/'):
        from .source_raster import historical_bytes, native_crop
        record = binding['file']
        source = safe_path(ROOT, record['path'])
        volume = ROOT.joinpath(*source.relative_to(ROOT).parts[:3])
        if source.parent == volume / 'pages' and (not source.exists() or digest(source) != record['sha256']):
            target.write_bytes(historical_bytes(volume, record))
        elif not source.is_file() and source.is_relative_to(volume / 'restoration/whole-issue/articles'):
            native_crop(volume, record, target)
        else:
            shutil.copyfile(checked(ROOT, record), target)
    elif kind in ('reference', 'pdf-archive-input'):
        shutil.copyfile(checked(ROOT, binding['file']), target)
    elif kind == 'region':
        geometry = read(checked(ROOT, binding['geometry']))
        frame = geometry['frames'][binding['frame']]
        region, = [r for r in frame['regions'] if r['path'] == binding['path']]
        if geometry['profile'] == 'pdf-region-crops-v1':
            from .pdf_geometry import reference_frame
            rendered = reference_frame(frame)
        else:
            rendered = render_frame(frame['page'], frame['long_edge'], frame['exclusions'])
        with rendered as view:
            with view.crop(region['crop_pixels']) as crop:
                crop.save(target, format='PNG')
    elif kind == 'pdf-historical-region':
        from .pdf_geometry import reference_frame
        with reference_frame(binding['frame']) as frame:
            frame.crop(binding['crop_pixels']).save(target, format='PNG')
    elif kind == 'pdf-review-panel':
        from PIL import Image
        with TemporaryDirectory(dir=target.parent) as temp:
            parent = Path(temp) / 'parent.png'
            regenerate(binding['parent'], parent)
            if digest(parent) != binding['parent_sha256']:
                raise ValueError('Historical review panel source differs')
            with Image.open(parent) as image:
                image.crop(binding['crop_pixels']).save(target, format=binding.get('format', 'PNG'),
                                                       **binding.get('encoder', {}))
    elif kind == 'thumbnail':
        recipe = read(checked(ROOT, binding['recipe']))
        target.write_bytes(encode(recipe['source'], recipe))
    elif kind == 'historical-frame':
        from .historical_frames import image_for
        with render_frame(binding['page'], binding['long_edge'], binding['exclusions']) as view:
            with image_for(view, binding['operation']) as image:
                if binding.get('strip_metadata'):
                    image.info.clear()
                image.save(target, format='PNG')
    elif kind in ('jpeg-plate', 'review-plate', 'native-overlay', 'row-board', 'field-plate'):
        from PIL import Image
        from .review_jpeg_geometry import jpeg_bytes
        with TemporaryDirectory(dir=target.parent) as temp:
            parent = Path(temp) / 'parent'
            regenerate(binding['parent'], parent)
            if digest(parent) != binding['parent_sha256']:
                raise ValueError('Historical review plate parent differs')
            with Image.open(parent) as image:
                with image.convert('RGB') as rgb:
                    if kind == 'native-overlay':
                        from .native_overlays import render
                        target.write_bytes(render(rgb, binding['recipe']))
                    elif kind == 'field-plate':
                        from .field_plates import render
                        target.write_bytes(render(rgb, binding['recipe']))
                    elif kind == 'row-board':
                        from .row_boards import render
                        target.write_bytes(render(rgb, binding['recipe']))
                    else:
                        target.write_bytes(jpeg_bytes(rgb, binding['recipe']))
    elif kind == 'review-canvas':
        from .review_canvas import render
        with TemporaryDirectory(dir=target.parent) as temp:
            inputs = {}
            for sha, parent_binding in binding['parents'].items():
                parent = Path(temp) / str(len(inputs))
                regenerate(parent_binding, parent)
                if digest(parent) != sha:
                    raise ValueError('Historical review canvas parent differs')
                inputs[sha] = parent
            target.write_bytes(render(binding['recipe'], inputs))
    elif kind == 'page-thumbnail':
        from .page_thumbnails import render
        target.write_bytes(render(binding))
    elif kind == 'region-overview':
        from .review_overlays import draw_boxes, encode as encode_overview
        with render_frame(binding['page'],binding['long_edge'],[]) as source:
            with draw_boxes(source,binding) as view:
                target.write_bytes(encode_overview(view, binding))
    elif kind == 'intake-view':
        from .intake_views import generate, checked_pagination
        record = binding['recipe']
        original = safe_path(ROOT, record['path'])
        volume = ROOT.joinpath(*original.relative_to(ROOT).parts[:3])
        # Historical receipts pin the same recipe at its former archive path.
        from .intake_views import recipe_for
        source = recipe_for(volume)
        spec = read(checked(source.parent, {**record, 'path': source.name}))
        if volume.name != spec['issue']:
            raise ValueError('Historical scan intake recipe belongs to another volume')
        checked(volume, spec['manifest'])
        checked_pagination(volume, spec['pagination'])
        with TemporaryDirectory(dir=target.parent) as temp:
            stage = Path(temp) / 'intake'
            generate(volume, stage, spec['overview_height'])
            shutil.copyfile(safe_path(stage, binding['path']), target)
    elif kind == 'historical-prefix':
        regenerate(binding['parent'], target)
        if digest(target) != binding['parent_sha256']:
            raise ValueError('Interrupted render parent differs')
        with target.open('r+b') as stream:
            stream.truncate(binding['bytes'])
    else:
        raise ValueError(f'Unknown historical image binding: {kind}')


def restore(record, output):
    if not output.resolve().is_relative_to((ROOT / 'work').resolve()):
        raise ValueError('Restore disposable images under work/')
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / 'image'
        regenerate(record['binding'], stage)
        if digest(stage) != record['sha256']:
            raise ValueError('Historical image differs from its recorded content')
        stage.replace(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', metavar='YYYY-MM')
    parser.add_argument('--collection', choices=('scans', 'pdf'), default='scans')
    parser.add_argument('--restore', metavar='HISTORICAL_PATH')
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    import re
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}', args.volume):
        parser.error('Supply a dated archive volume')
    volume = ROOT / 'archive' / args.collection / args.volume
    index = volume / 'evidence/storage-migration/image-bindings.json'
    if args.collection == 'pdf':
        from .revision_inventory import image_index
        result = image_index(volume)
    else:
        result = read(index) if args.restore and index.exists() else catalog(volume)
    if args.restore:
        record = next((r for r in result['assets'] if args.restore in r['paths']), None)
        if record is None:
            parser.error(f'No verified reconstruction recorded for {args.restore}. Consult the volume media-cutover receipt.')
        try:
            restore(record, args.output)
        except SupersededView as error:
            parser.exit(1, str(error) + '\n')
    else:
        write_json(args.output, result)
