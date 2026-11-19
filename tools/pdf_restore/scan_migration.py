"""Qualify historical native scan crops against the volume's canonical pages."""
import argparse
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops, __version__ as pillow_version

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, pin, write_json
from .ocr import pixel_box
from .page_store import render_frame


def source_frames(folder, article):
    """Recover the actual OCR scale, including the separate graph-review frame."""
    pages = {p['source_index']: p for p in article['pages']}
    regions = {r['id']: r for r in article['regions']}
    settings = defaultdict(set)
    page_settings = defaultdict(set)
    for observation in article['raw_ocr']:
        path = safe_path(folder, observation['settings']['path'])
        setting = read(path)
        settings[path.parent].add(setting['render_scale_to'])
        page_settings[setting['source_index']].add(setting['render_scale_to'])
    groups = defaultdict(list)
    for row in article['region_assets']:
        region = regions[row['region_id']]
        asset = row['asset']
        scales = settings[safe_path(folder, asset['path']).parent] or page_settings[region['source_index']]
        if len(scales) > 1:
            raise ValueError(f'Ambiguous scale for {asset["path"]}')
        # A page containing only figures has no OCR settings of its own.
        # Use the historical campaign default and require exact pixel equality.
        scale = next(iter(scales), 6000)
        groups[region['source_index'], scale].append((asset['path'], region['bbox']))
    assembly = folder / 'assembly-recipe.json'
    if assembly.exists():
        for coordinate in read(assembly).get('coordinate_assets', []):
            groups[coordinate['source_index'], coordinate['scale_to']].append(
                (coordinate['destination'], coordinate['bbox']))
    for (index, scale), crops in groups.items():
        yield pages[index], scale, [r['bbox'] for r in article['excluded_regions']
                                    if r['source_index'] == index], crops


def qualify(folder, destination):
    """Publish an article geometry receipt only after comparing every native PNG."""
    article = read(folder / 'article.json')
    expected = {p.relative_to(folder).as_posix() for p in folder.rglob('*.png')}
    seen = set()
    frames = []
    for page, scale, masks, crops in source_frames(folder, article):
        frame_info = dict(page=page, long_edge=scale, exclusions=masks, regions=[])
        with render_frame(page, scale, masks) as frame:
            frame_info['render_size'] = list(frame.size)
            for path, bbox in crops:
                bounds = pixel_box(bbox, frame.size)
                with Image.open(safe_path(folder, path)) as original, frame.crop(bounds) as regenerated:
                    if (original.mode != regenerated.mode or original.size != regenerated.size or
                            ImageChops.difference(original, regenerated).getbbox() is not None):
                        raise ValueError(f'Crop pixels differ: {folder.name}/{path}, {bbox}, {bounds}, {scale}')
                if path in seen:
                    raise ValueError(f'Duplicate asset path: {path}')
                seen.add(path)
                frame_info['regions'].append(dict(path=path, bbox=bbox, crop_pixels=list(bounds)))
        frames.append(frame_info)
    if seen != expected:
        raise ValueError(f'Geometry coverage differs: {seen ^ expected}')
    result = dict(profile='jpeg-region-crops-v1', pillow=pillow_version,
                  issue_id=article['issue_id'], toc_entry_id=article['toc_entry_id'],
                  original_manifest=pin(folder, 'manifest.json'), frames=frames)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as temp:
        staged = Path(temp) / 'geometry.json'
        write_json(staged, result)
        staged.replace(destination)
    return len(seen)


def qualify_volume(receipt_path, selection):
    receipt = read(receipt_path)
    folder = checked(ROOT, receipt['package_manifest']).parent
    volume = receipt['issue_id'].removeprefix('maso-')
    scratch = ROOT / 'work/scan-restoration' / (volume + '-migration') / 'geometry'
    errors = []
    for item in read(folder / 'issue.json')['articles']:
        identity = item['toc_entry_id']
        if selection and identity.split('-')[-1] not in selection:
            continue
        article = safe_path(folder, item['path']).parent
        dest = scratch / (identity + '.json')
        if dest.exists() and read(dest)['original_manifest'] == pin(article, 'manifest.json'):
            continue
        try:
            count = qualify(article, dest)
            print(identity, count, 'matched source regions', flush=True)
        except ValueError as error:
            print(error, flush=True)
            errors.append(identity)
    if errors:
        raise ValueError(f'Unqualified articles: {errors}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('receipt', type=Path)
    parser.add_argument('--articles', nargs='+')
    args = parser.parse_args()
    qualify_volume(args.receipt, args.articles)
