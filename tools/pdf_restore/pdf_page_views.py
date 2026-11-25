"""Resolve historical PDF crops and masked review pages from canonical page PNGs."""
import argparse
from io import BytesIO
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from PIL import Image

from .batch import atomic_json
from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest
from .ocr import pixel_box
from .package import orientation_degrees


def recipe_path(volume):
    return volume / 'restoration/historical-page-views.json'


@lru_cache(maxsize=2)
def recipes(path, revision):
    return read(path)['views']


def resolve(volume, sha, output):
    path = recipe_path(volume)
    recipe = recipes(path, path.stat().st_mtime_ns)[sha]
    if 'page_render' in recipe:
        write_page_render(volume, recipe, output)
    elif 'prefix_bytes' in recipe:
        write_prefix(volume, recipe, output)
    else:
        from .source_raster import open_pinned
        with open_pinned(volume, recipe['page']) as image:
            render(image, recipe).save(output, format='PNG')
    if digest(output) != sha:
        raise ValueError(f'Recreated historical page view differs: {sha}')


def write_page_render(volume, recipe, output):
    from .source_raster import historical_bytes, open_pinned, page_record, render as sample
    op = recipe['page_render']
    if 'sample' in op:
        page = page_record(volume, recipe['page']['path'])
        with TemporaryDirectory(dir=Path(output).parent) as temp:
            if recipe['page']['sha256'] == page['image']['sha256']:
                path = checked(volume, recipe['page'])
            else:
                path = Path(temp) / 'earlier-reference.png'
                path.write_bytes(historical_bytes(volume, recipe['page']))
            raw = sample(path, page, op['sample'], op['scale'], op.get('poppler_jpeg_quality'))
        if op['format'] == 'original':
            Path(output).write_bytes(raw)
            return
        source = Image.open(BytesIO(raw))
    else:
        source = open_pinned(volume, recipe['page'])
    with source:
        image = source
        if 'resize' in op:
            if op.get('thumbnail'):
                image.thumbnail(op['resize'], Image.Resampling[op['filter']])
            else:
                image = source.resize(op['resize'], Image.Resampling[op['filter']])
        image.save(output, format=op['format'], **op.get('encoder', {}))


def write_prefix(volume, recipe, output):
    from .source_raster import historical_bytes
    pin = recipe['page']
    count = recipe['prefix_bytes']
    if not 0 < count <= pin['bytes']:
        raise ValueError('Invalid interrupted render length')
    try:
        path = checked(volume, pin)
    except ValueError:
        data = historical_bytes(volume, pin)[:count]
    else:
        with path.open('rb') as source:
            data = source.read(count)
    Path(output).write_bytes(data)


def render(page, recipe):
    image = page
    if angle := recipe.get('clockwise'):
        image = page.transpose({90: Image.Transpose.ROTATE_270, 180: Image.Transpose.ROTATE_180,
                                270: Image.Transpose.ROTATE_90}[angle])
    if 'include' in recipe:
        image = image.copy()
        for box in recipe['exclude']:
            image.paste('white', box)
        masked = Image.new('RGB', image.size, 'white')
        for box in recipe['include']:
            masked.paste(image.crop(box), box)
        return masked
    crop = image.crop(recipe['crop'])
    if size := recipe.get('thumbnail'):
        crop.thumbnail(size, Image.Resampling[recipe['filter']])
    return crop


@lru_cache(maxsize=48)
def local_map(folder, volume):
    for parent in [folder, *folder.parents]:
        if parent == volume:
            break
        path = parent / 'map.json'
        if path.is_file():
            doc = read(path)
            if isinstance(doc, dict) and 'regions' in doc and 'pages' in doc:
                return doc
    return None


def candidates(volume, records, pages):
    groups = defaultdict(list)
    for row in records:
        file = row['binding'].get('file', {})
        if '/retained-images/' not in file.get('path', ''):
            continue
        for name in row['paths']:
            p = Path(name)
            if p.suffix != '.png':
                continue
            doc = local_map((volume / p).parent, volume)
            if not doc:
                continue
            if p.name == 'eligible-page.png':
                match = re.search(r'page-?(\d+)', p.parent.name)
                if not match:
                    continue
                page_id = int(match[1])
                region = None
            else:
                region = next((r for r in doc['regions'] if r['id'] == p.stem), None)
                if not region or 'pdf_index' not in region:
                    continue
                page_id = region['pdf_index'] + 1
            mapped = next((m for m in doc['pages'] if m.get('pdf_page') == page_id), None)
            if not mapped or page_id not in pages:
                continue
            ref = pages[page_id]
            angle = orientation_degrees(mapped)
            size = ref['size_px'][::-1] if angle in (90, 270) else ref['size_px']
            recipe = {'page': ref['image']}
            if angle:
                recipe['clockwise'] = angle
            if region:
                recipe['crop'] = pixel_box(region['bbox'], size)
            else:
                recipe['include'] = [pixel_box(r['bbox'],size) for r in doc['regions']
                                     if r.get('pdf_index') == page_id - 1]
                recipe['exclude'] = [pixel_box(r['bbox'],size) for r in doc.get('excluded_regions', [])
                                     if r.get('pdf_index') == page_id - 1]
            groups[page_id].append((row['sha256'], file, recipe))
            break
    return groups


def qualify(volume, work):
    path = recipe_path(volume)
    views = read(path)['views'] if path.exists() else {}
    from .revision_inventory import image_index
    records = image_index(volume)['assets']
    pages = {p['pdf_page']: p for p in read(volume / 'restoration/reference-pages.json')['pages']}
    groups = candidates(volume, (r for r in records if r['sha256'] not in views), pages)
    work.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=work) as temp:
        trial = Path(temp) / 'view.png'
        for page_id, group in sorted(groups.items()):
            with Image.open(checked(volume, pages[page_id]['image'])) as page:
                page.load()
                for sha, file, recipe in group:
                    with Image.open(safe_path(ROOT, file['path'])) as old:
                        size = old.size
                    rendered = render(page, recipe)
                    if rendered.size == size:
                        rendered.save(trial, format='PNG')
                        if digest(trial) == sha:
                            views[sha] = recipe
                    elif 'crop' in recipe and size[0] <= rendered.width and size[1] <= rendered.height:
                        for method in ('BICUBIC', 'LANCZOS'):
                            resized = rendered.copy()
                            resized.thumbnail(size, Image.Resampling[method])
                            if resized.size == size:
                                resized.save(trial, format='PNG')
                                if digest(trial) == sha:
                                    views[sha] = dict(recipe, thumbnail=size, filter=method)
                                    break
        if views:
            atomic_json(path, dict(volume=volume.name, views=views))
    return len(views)


def retire(volume, work):
    path = recipe_path(volume)
    if not path.exists():
        return 0
    objects = volume / 'evidence/storage-migration/retained-images'
    work.mkdir(parents=True, exist_ok=True)
    count = 0
    groups = defaultdict(list)
    for sha, recipe in read(path)['views'].items():
        old = objects / sha[:2] / (sha + '.png')
        if not old.exists():
            old = old.with_suffix('.jpg')
        if old.exists():
            groups[(recipe['page']['path'], recipe['page']['sha256'])].append((sha, recipe, old))
    from .source_raster import open_pinned
    with TemporaryDirectory(dir=work) as temp:
        trial = Path(temp) / 'view.png'
        for rows in groups.values():
            with open_pinned(volume, rows[0][1]['page']) as page:
                for sha, recipe, old in rows:
                    if 'page_render' in recipe:
                        write_page_render(volume, recipe, trial)
                    elif 'prefix_bytes' in recipe:
                        write_prefix(volume, recipe, trial)
                    else:
                        render(page, recipe).save(trial, format='PNG')
                    if digest(trial) != sha or digest(old) != sha:
                        raise ValueError(f'Page recipe differs from the historical input: {old}')
                    trial.replace(work / old.name)
                    old.unlink()
                    count += 1
    return count


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('qualify','retire'))
    parser.add_argument('date')
    args = parser.parse_args()
    if not re.fullmatch(r'\d{4}-\d{2}', args.date):
        parser.error('Expected a dated volume')
    volume = ROOT/'archive/pdf'/args.date
    work = ROOT/'work/pdf-storage-migration'/args.date/'page-views'
    print(args.date, (qualify if args.action == 'qualify' else retire)(volume, work), flush=True)
