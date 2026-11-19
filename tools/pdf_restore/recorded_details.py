"""Replay source details whose two image pins and crop bounds survive in review JSON."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

from PIL import Image

from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines
from .review_jpeg_geometry import jpeg_bytes
from .review_overlays import fits, output_settings


def records(doc):
    if isinstance(doc, list):
        for item in doc:
            yield from records(item)
    elif isinstance(doc, dict):
        rects = [v for k,v in doc.items() if isinstance(v,list) and len(v) in (2,4)
                 and any(word in k for word in ('pixel','bounds','box'))
                 and all(isinstance(x,int) for x in v)]
        if rects:
            images = {k:v['sha256'] for k,v in doc.items() if isinstance(v,dict) and
                      v.get('sha256') and str(v.get('path','')).endswith(('.png','.jpg'))}
            for key in ('view','plate','detail','crop','review_view','review_plate','output','asset','image'):
                if key in images:
                    for s in images.values():
                        if s != images[key]:
                            for rect in rects:
                                yield s,images[key],tuple(rect)
        for item in doc.values():
            if isinstance(item,(list,dict)):
                yield from records(item)


def inspection_rotation(volume, doc, media):
    bounds = re.search(r'fit\s*(\d+)x(\d+)', str(doc.get('resampling','')))
    if not bounds or 'rotationDegrees' not in doc or 'bicubic' not in doc['resampling'].lower():
        return {}
    source = doc['input']['sha256']
    target = doc['output']['sha256']
    if source not in media or target not in media:
        return {}
    _, encoding = output_settings(historical_path(volume,media[target]))
    with Image.open(historical_path(volume,media[source])) as image:
        for method in ('BICUBIC','LANCZOS'):
            recipe = dict(box=[0,0,*image.size], bounds=list(map(int,bounds.groups())), filter=method,
                          rotation=dict(degrees=doc['rotationDegrees'],filter='BICUBIC',background='white'), **encoding)
            if sha256(jpeg_bytes(image,recipe)).hexdigest() == target:
                return {target:dict(kind='review-plate',parent_sha256=source,recipe=recipe)}
    return {}


def linked_previews(doc, pending):
    """Find parent and child images pinned in the same review record."""
    if isinstance(doc, list):
        for item in doc:
            yield from linked_previews(item, pending)
    elif isinstance(doc, dict):
        images = {key: pin['sha256'] for key, pin in doc.items() if isinstance(pin, dict)
                  and pin.get('sha256') and str(pin.get('path', '')).endswith(('.png', '.jpg'))}
        parents = {'source', 'source_crop', 'original_crop', 'original_image', 'source_image',
                   'image', 'master', 'input', 'original', 'scan', 'asset', 'full_overlay'}
        for digest in images.values():
            if digest in pending:
                for name in parents & images.keys():
                    if images[name] != digest:
                        yield images[name], digest
        for item in doc.values():
            if isinstance(item, (list, dict)):
                yield from linked_previews(item, pending)


def qualify_previews(volume):
    history = volume / 'evidence/storage-migration'
    records = list(lines(history / 'legacy-inventory/files.jsonl'))
    media = {r['sha256']: r['path'] for r in records if r['path'].endswith(('.jpg', '.png'))}
    pending = {r['sha256'] for r in json.loads((history / 'remaining-media.json').read_bytes())['unconverted']}
    destination = history / 'linked-previews.json'
    result = json.loads(destination.read_bytes()) if destination.exists() else {}
    pending.difference_update(result)
    groups = defaultdict(set)
    seen = set()
    for row in records:
        name = row['path']
        if (not name.startswith('restoration/') or not name.endswith('.json') or
                'manifest' in Path(name).name or row['sha256'] in seen):
            continue
        seen.add(row['sha256'])
        raw = (volume / name).read_bytes()
        if b'.jpg' in raw or b'.png' in raw:
            for parent, target in linked_previews(json.loads(raw), pending):
                if parent in media:
                    groups[parent].add(target)
    for parent, targets in groups.items():
        with Image.open(historical_path(volume, media[parent])) as source:
            for target in sorted(targets - result.keys()):
                size, options = output_settings(historical_path(volume, media[target]))
                bounds_options = (size, (size[0], source.height), (source.width, size[1]))
                for bounds in dict.fromkeys(bounds_options):
                    if not fits(source.size, bounds, size):
                        continue
                    for method in ('LANCZOS', 'BICUBIC'):
                        recipe = dict(box=[0, 0, *source.size], bounds=list(bounds), filter=method, **options)
                        if sha256(jpeg_bytes(source, recipe)).hexdigest() == target:
                            result[target] = dict(kind='review-plate', parent_sha256=parent, recipe=recipe)
                            break
                    if target in result:
                        break
    write_json(destination, result)
    print(volume.name, len(result), 'source-linked review previews reproduced')


def qualify(volume):
    history = volume / 'evidence/storage-migration'
    files = list(lines(history/'legacy-inventory/files.jsonl'))
    media = {r['sha256']:r['path'] for r in files if r['path'].endswith(('.jpg','.png'))}
    groups = defaultdict(set)
    destination = history / 'recorded-details.json'
    result = json.loads(destination.read_bytes()) if destination.exists() else {}
    seen = set()
    for row in files:
        name = row['path']
        if not name.startswith('restoration/') or not name.endswith('.json') or row['sha256'] in seen:
            continue
        seen.add(row['sha256'])
        raw = (volume/name).read_bytes()
        if b'"rotationDegrees"' in raw:
            doc = json.loads(raw)
            if isinstance(doc,dict):
                result.update(inspection_rotation(volume,doc,media))
        if not (b'.png' in raw or b'.jpg' in raw) or not any(k in raw for k in (b'pixel',b'bounds',b'box')):
            continue
        for parent,target,rect in records(json.loads(raw)):
            if parent in media and target in media:
                groups[parent].add((target,rect))
    for parent, details in groups.items():
        with Image.open(historical_path(volume,media[parent])) as original, original.convert('RGB') as source:
            for target,rect in details:
                if target in result:
                    continue
                box = (0,rect[0],source.width,rect[1]) if len(rect)==2 else rect
                w,h = box[2]-box[0],box[3]-box[1]
                if w < 1 or h < 1 or min(box) < 0 or box[2]>source.width or box[3]>source.height:
                    continue
                try:
                    size,encoding = output_settings(historical_path(volume,media[target]))
                except OSError:
                    continue
                for bounds in (size,(size[0],max(h,size[1])),(max(w,size[0]),size[1])):
                    if not fits((w,h),bounds,size):
                        continue
                    for method in ('LANCZOS','BICUBIC'):
                        recipe = dict(box=list(box),bounds=list(bounds),filter=method,**encoding)
                        if sha256(jpeg_bytes(source,recipe)).hexdigest() == target:
                            result[target] = dict(kind='review-plate',parent_sha256=parent,recipe=recipe)
                            break
                    if target in result:
                        break
    write_json(history / 'recorded-details.json',result)
    print(volume.name,len(result),'review panels recovered from explicit source geometry')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume',choices=('1984-03','1984-11'))
    parser.add_argument('--linked-previews', action='store_true')
    args = parser.parse_args()
    (qualify_previews if args.linked_previews else qualify)(ROOT / 'archive/scans' / args.volume)
