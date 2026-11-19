"""Recover captioned source-row comparison boards from their recorded row bounds."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re

from PIL import Image, ImageDraw

from .image_covers import checked, read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines, project_pin
from .review_overlays import encode, output_settings


# Width, height, rows per board, caption height, image top, label origin,
# caption format and maximum historical draft length.
PROFILES = [
    (2400,160,10,34,30,5,4,'PDF draft candidate only | {i}: {draft}',200,'LANCZOS'),
    (2300,160,10,32,29,5,3,'PDF comparison draft only | {draft}',None,'BICUBIC'),
    (2100,150,15,31,28,5,3,'PDF draft only | physical{i} | {draft}',None,'BICUBIC'),
    (2300,150,15,28,28,4,3,'Draft only | physical{i} | {draft}',None,'BICUBIC'),
    (2100,150,15,28,28,4,3,'PDF draft only | physical{i} | {draft}',None,'BICUBIC'),
    (2400,160,12,28,28,4,3,'PDF draft only | physical {i} | {draft}',None,'BICUBIC'),
    (2300,150,12,28,28,4,3,'PDF draft only | physical {i} | {draft}',None,'BICUBIC')
]


def render(parent, recipe):
    records = read(checked(ROOT, recipe['geometry']))['regions']
    region = next(row for row in records if row['region_id'] == recipe['region'])
    w,h,count,padding,top,x,y,label,limit,filter_name = recipe['profile']
    start = (recipe['board'] - 1) * count
    pieces = []
    try:
        for row in region['rows'][start:start + count]:
            crop = parent.crop((0, row['top'], parent.width, row['bottom']))
            crop.thumbnail((w,h), Image.Resampling[filter_name])
            pieces.append((crop, label.format(i=row['index'], draft=row['old_draft'].rstrip()[:limit])))
        if not pieces:
            return b''
        with Image.new('RGB',(w,sum(p.height+padding for p,_ in pieces)), 'white') as board:
            cursor = 0
            for crop, caption in pieces:
                # Clip caption ink to its original panel.
                with Image.new('RGB', (w,crop.height+padding),'white') as panel:
                    ImageDraw.Draw(panel).text((x,y), caption, fill='blue')
                    panel.paste(crop,(0,top))
                    board.paste(panel,(0,cursor))
                    cursor += panel.height
            return encode(board, recipe)
    finally:
        for crop,_ in pieces:
            crop.close()


def qualify(volume):
    history = volume / 'evidence/storage-migration'
    files = {r['path']:r['sha256'] for r in lines(history / 'legacy-inventory/files.jsonl')}
    boards = defaultdict(dict)
    for name, digest in files.items():
        m = re.fullmatch(r'(.+)-rows-(\d+)\.jpg', Path(name).name)
        if m and name.startswith('restoration/'):
            boards[Path(name).parts[1],m[1]][digest] = (name,int(m[2]))
    result = {}
    for name in files:
        path = Path(name)
        if path.parts[0] != 'restoration' or 'row-geometry' not in path.name or path.suffix != '.json':
            continue
        geometry = volume / path
        doc = read(geometry)
        if not isinstance(doc, dict):
            continue
        for row in doc.get('regions', []):
            if not isinstance(row,dict) or 'source_review' not in row or not row.get('rows'):
                continue
            source = row['source_review']
            if not isinstance(source,dict):
                continue
            source_name = (path.parent.parent / source['path']).as_posix()
            if files.get(source_name) != source['sha256']:
                continue
            candidates = boards[path.parts[1], row['region_id']]
            with Image.open(historical_path(volume,source_name)) as parent:
                for digest, (target,number) in candidates.items():
                    if digest in result:
                        continue
                    size, encoding = output_settings(historical_path(volume,target))
                    for profile in PROFILES:
                        if profile[0] != size[0]:
                            continue
                        recipe = dict(geometry=project_pin(geometry), region=row['region_id'],
                                      board=number, profile=profile, **encoding)
                        if sha256(render(parent,recipe)).hexdigest() == digest:
                            result[digest] = dict(kind='row-board',parent_sha256=source['sha256'],recipe=recipe)
                            break
    write_json(history / 'row-boards.json', result)
    print(volume.name,len(result),'historical row comparison boards reproduced')


if __name__ == '__main__':
    qualify(ROOT / 'archive/scans/1984-03')
