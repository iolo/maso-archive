"""Account for historical PDF media against qualified native recipes and retained evidence."""
import argparse
from collections import defaultdict
import re
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from PIL import Image

from .build import safe_path
from .image_covers import checked, read
from .inventory import digest, ROOT, write_json
from .legacy_variants import lines, project_pin
from .ocr import pixel_box
from .pdf_geometry import reference_frame
from .pdf_pages import manifest_path


def panel_parent(volume, name, inventory, bindings, output):
    path = Path(name)
    match = re.fullmatch(r'(.+)-(\d+)\.png', path.name)
    if 'review-panels' not in path.parts or not match:
        return None
    root = volume.joinpath(*path.parts[:path.parts.index('review-panels')])
    suffix = path.parts[path.parts.index('review-panels') + 1:-1]
    roots = [root.joinpath(*suffix)] if suffix else [root]
    if not suffix and not (root / 'map.json').exists():
        roots = [p.parent for p in root.glob('*/map.json')]
    for folder in roots:
        for parent in folder.glob('ocr-page*/' + match[1] + '.png'):
            parent_name = parent.relative_to(volume).as_posix()
            sha = inventory.get(parent_name)
            if sha not in bindings:
                continue
            with Image.open(parent) as src, Image.open(volume / name) as panel:
                y = int(match[2]) * 1026
                if y >= src.height:
                    continue
                box = (0, y, src.width, min(y + 1050, src.height))
                if panel.size != (src.width, box[3] - box[1]):
                    continue
                src.crop(box).save(output, format='PNG')
            if digest(output) == inventory[name]:
                return dict(kind='pdf-review-panel', parent=bindings[sha], parent_sha256=sha,
                            crop_pixels=box)
    return None


def historical_crop(volume, paths, pages, expected, output):
    """Use the recorded OCR dependency for a superseded crop when available."""
    for name in paths:
        path = safe_path(volume, name)
        if path.suffix != '.png':
            continue
        for setting_path in path.parent.glob(path.stem + '-*.settings.json'):
            setting = read(setting_path)
            dependency = setting.get('cache_dependency')
            if not dependency or setting.get('image') != path.name:
                continue
            number = setting.get('pdf_page')
            if number not in pages or dependency['source_sha256'] != expected:
                continue
            page = pages[number]
            view = dict(reference={**page['image'], 'path': (volume.relative_to(ROOT) /
                             page['image']['path']).as_posix()}, page=dependency['page'],
                        render_size=setting['render_size'], exclusions=dependency['exclusions'])
            with reference_frame(view) as frame:
                bounds = list(pixel_box(dependency['region']['bbox'], frame.size))
                if bounds != setting['crop_pixels']:
                    continue
                frame.crop(bounds).save(output, format='PNG')
            if digest(output) == digest(path):
                return dict(kind='pdf-historical-region', frame=view, crop_pixels=bounds)
            # Copies of an identical observation can occur in many exports.
            break
    return None


def classify(volume):
    base = volume / 'evidence/storage-migration'
    source = base / 'legacy-inventory'
    manifest = read(source / 'manifest.json')
    if (digest(source / 'files.jsonl') != manifest['inventory_sha256'] or
            digest(source / 'containers.jsonl') != manifest['containers_sha256']):
        raise ValueError('Historical inventory changed')
    # Build the lookup directly from the accepted compact article geometry.
    bindings = {}
    for path in sorted((volume / 'packages/whole-issue').glob('*.json')):
        spec = read(path)
        folder = safe_path(ROOT, spec['article_directory'])
        geometry = checked(folder, spec['geometry'])
        document = read(geometry)
        records = {r['path']: r for r in read(folder / 'manifest.json')['files']}
        geo_pin = project_pin(geometry)
        for item in document.get('retained_inputs', []):
            path = checked(folder, item)
            bindings.setdefault(item['sha256'], dict(kind='reference', file=project_pin(path),
                                                     reason=item['reason']))
        for idx, view in enumerate(document['frames']):
            for region in view['regions']:
                sha = records[region['path']]['sha256']
                bindings.setdefault(sha, dict(kind='region', geometry=geo_pin, frame=idx, path=region['path']))
    page_map = read(manifest_path(volume))
    pages = {p['pdf_page']:p for p in page_map['pages']}
    for page in pages.values():
        record = page['image']
        bindings.setdefault(record['sha256'], dict(kind='reference', file=project_pin(volume / record['path'])))
    locations = defaultdict(list)
    all_files = {}
    for row in lines(source / 'files.jsonl'):
        name, sha = row['path'], row['sha256']
        all_files[name] = sha
        if name.lower().endswith(('.png', '.jpg', '.jpeg')):
            locations[sha].append(name)
    with TemporaryDirectory(dir=base) as temp:
        test = Path(temp) / 'regenerated.png'
        for sha, names in locations.items():
            if sha not in bindings:
                recipe = historical_crop(volume, names, pages, page_map['source']['sha256'], test)
                if recipe:
                    bindings[sha] = recipe
        for sha, names in locations.items():
            if sha in bindings:
                continue
            for name in names:
                recipe = panel_parent(volume, name, all_files, bindings, test)
                if recipe:
                    bindings[sha] = recipe
                    break
        # Preserve unmatched images once and record all their old paths.
        objects = base / 'retained-images'
        for sha in sorted(locations.keys() - bindings.keys()):
            names = locations[sha]
            original = safe_path(volume, names[0])
            target = objects / sha[:2] / (sha + original.suffix.lower())
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                staged = Path(temp) / 'retained'
                shutil.copyfile(original, staged)
                if digest(staged) != sha:
                    raise ValueError(f'Changed original: {names[0]}')
                staged.replace(target)
            file = project_pin(target)
            if file['sha256'] != sha:
                raise ValueError('Retained historical input differs')
            bindings[sha] = dict(kind='reference', file=file,
                                 reason='Historical view without a verified pixel-exact page recipe')
        assets = [dict(sha256=sha, paths=locations[sha], binding=bindings[sha]) for sha in sorted(locations)]
        result = dict(volume=volume.name, inventory=project_pin(source / 'manifest.json'), assets=assets)
        target = Path(temp) / 'bindings.json'
        write_json(target, result)
        target.replace(base / 'image-bindings.json')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    args = parser.parse_args()
    result = classify(ROOT / 'archive/pdf' / args.date)
    from collections import Counter
    print(Counter(a['binding']['kind'] for a in result['assets']))
