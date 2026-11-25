"""Qualify native PDF article crops against archived reference pages."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
import io
import json

from PIL import Image, ImageChops, __version__ as pillow_version

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, pin, write_json
from .migrate_native_article import capture
from .ocr import orient_image, pixel_box
from .package import orientation_degrees
from .pdf_pages import manifest_path, mapped_pages


def reference_frame(view):
    """Open the pinned unmasked reference, orient it, resize and apply mapped exclusions."""
    from .source_raster import open_pinned
    with open_pinned(ROOT, view['reference']) as image:
        upright = orient_image(image, view['page'])
        if list(upright.size) == view['render_size']:
            frame = upright.copy()
        else:
            frame = upright.resize(view['render_size'], Image.Resampling.LANCZOS)
    for bbox in view['exclusions']:
        frame.paste('white', pixel_box(bbox, frame.size))
    return frame


def qualify(folder, volume, references):
    article = read(folder / 'article.json')
    if mapped_pages(article, ROOT) is None or article['issue_id'] != 'maso-' + volume.name:
        raise ValueError('Selected article has no matching canonical PDF edition')
    pages = {p['pdf_index']: p for p in article['pages']}
    regions = {r['id']: r for r in article['regions']}
    settings = {}
    for observation in article['raw_ocr']:
        path = safe_path(folder, observation['settings']['path'])
        setting = read(path)
        for region in observation['region_ids']:
            if len(observation['region_ids']) == 1:
                settings[region] = setting
    groups = defaultdict(list)
    retained = {}
    handled = set()
    for row in article['region_assets']:
        region = regions[row['region_id']]
        asset = row['asset']
        name = asset['path']
        if name in handled:
            continue
        handled.add(name)
        page = pages[region['pdf_index']]
        record = references[page['pdf_page']]
        setting = settings.get(region['id'], {})
        dep = setting.get('cache_dependency', {})
        mapped = dep.get('page', page)
        masks = dep.get('exclusions', [r['bbox'] for r in article['excluded_regions']
                                      if r['pdf_index'] == page['pdf_index']])
        bbox = dep.get('region', region)['bbox']
        size = setting.get('render_size')
        if size is None:
            size = record['size_px']
            if orientation_degrees(mapped) in (90, 270):
                size = size[::-1]
        view = dict(page=mapped, exclusions=masks, render_size=size,
                    reference={**record['image'], 'path': (volume.relative_to(ROOT) /
                               record['image']['path']).as_posix()})
        groups[json.dumps(view, sort_keys=True)].append((asset, bbox, setting.get('crop_pixels')))
    frames = []
    for encoded, crops in groups.items():
        view = json.loads(encoded)
        qualified = []
        with reference_frame(view) as frame:
            for asset, bbox, recorded_box in crops:
                name = asset['path']
                bounds = list(pixel_box(bbox, frame.size))
                original = checked(folder, asset)
                with frame.crop(bounds) as crop, Image.open(original) as historical:
                    reason = None
                    if recorded_box and recorded_box != bounds:
                        reason = 'Historical OCR bounds differ from the mapped crop.'
                    elif (crop.size != historical.size or crop.mode != historical.mode or
                          ImageChops.difference(crop, historical).getbbox() is not None):
                        reason = 'Historical crop pixels differ from this reference-page recipe.'
                    else:
                        data = io.BytesIO()
                        crop.save(data, format='PNG')
                        if hashlib.sha256(data.getbuffer()).hexdigest() != asset['sha256']:
                            reason = 'Matching pixels have a different historical PNG encoding.'
                    if reason:
                        retained[name] = {**asset, 'reason': reason}
                    else:
                        qualified.append(dict(path=name, bbox=bbox, crop_pixels=bounds))
        if qualified:
            frames.append({**view, 'regions': qualified})
    for extra in sorted(folder.rglob('*.png')):
        name = extra.relative_to(folder).as_posix()
        if name not in handled:
            retained[name] = {**pin(folder, name), 'reason': 'Image outside mapped region assets.'}
    return dict(profile='pdf-region-crops-v1', pillow=pillow_version, issue_id=article['issue_id'],
                toc_entry_id=article['toc_entry_id'], original_manifest=pin(folder, 'manifest.json'),
                frames=frames, retained_inputs=list(retained.values()))


def migrate(date, jobs, original=None):
    volume = ROOT / 'archive/pdf' / date
    scratch = ROOT / 'work/pdf-storage-migration' / date
    if original is None:
        original = volume / 'reference'
    manifest = read(manifest_path(volume))
    records = {page['pdf_page']: page for page in manifest['pages']}
    from .pdf_validation import needs_projection_proof
    def article(folder):
        descriptor = volume / 'packages/whole-issue' / (folder.name.split('-')[-1] + '.json')
        if descriptor.exists():
            spec = read(descriptor)
            dest = checked(safe_path(ROOT, spec['article_directory']), spec['geometry'])
            geometry = read(dest)
        else:
            geometry = qualify(folder, volume, records)
            dest = scratch / 'geometry' / (folder.name + '.json')
            write_json(dest, geometry)
        capture(folder, dest, volume, scratch, preserve_projection=needs_projection_proof(date))
        return (folder.name, sum(len(f['regions']) for f in geometry['frames']),
                len(geometry['retained_inputs']))
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for result in pool.map(article, sorted((original / 'articles').iterdir())):
            print(*result, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    parser.add_argument('--jobs', type=int, default=4)
    args = parser.parse_args()
    migrate(args.date, args.jobs)
