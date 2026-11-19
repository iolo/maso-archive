"""Translate fixed panel positions and three-column layouts from the November map audit."""
import ast
from pathlib import Path

from PIL import Image

from .image_covers import read
from .inventory import ROOT,write_json
from .legacy_variants import historical_path,lines
from .review_canvas import capture


def slot_positions(script):
    for statement in ast.parse(script.read_text()).body:
        if isinstance(statement,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='positions' for t in statement.targets):
            return ast.literal_eval(statement.value)
    return {}


def qualify(volume):
    history=volume/'evidence/storage-migration'
    files={r['path']:r['sha256'] for r in lines(history/'legacy-inventory/files.jsonl')}
    media={sha:name for name,sha in files.items() if name.endswith(('.png','.jpg'))}
    result={}
    for name in files:
        dst=volume/name
        if not dst.name.startswith('map-atlas') or dst.suffix!='.jpg':
            continue
        folder=dst.parent
        mapping=next((p for p in (folder/'map.json',folder.parent/'map.json') if p.exists()),None)
        if not mapping:
            continue
        doc=read(mapping)
        positions=slot_positions(mapping.parent/'map-source.py')
        if positions:
            regions=[r for page in doc['pages'] for r in doc['regions'] if page['source_index']==r['source_index']]
        else:
            number=dst.stem.removeprefix('map-atlas-')
            page=next((p for p in doc['pages'] if str(p.get('printed_page'))==number),None)
            if not page:
                continue
            regions=[r for r in doc['regions'] if r['source_index']==page['source_index']]
        ops=[]
        heights=[30,30,30]
        for r in regions:
            rid=r['id']
            candidates=(folder/(rid+'-map.png'),mapping.parent/'review'/(rid+'-map.png'),
                        volume/'restoration'/Path(name).parts[1]/'review'/(rid+'-map.png'))
            parent=next((p.relative_to(volume).as_posix() for p in candidates if p.relative_to(volume).as_posix() in files),None)
            if parent is None:
                break
            if positions:
                x,y,w,h=positions[rid]
                gap=18
            else:
                col=heights.index(min(heights))
                x,y,w,h=col*600+10,heights[col],570,900
                with Image.open(historical_path(volume,parent)) as crop:
                    crop.thumbnail((w,h))
                    heights[col]+=crop.height+40
                gap=16
            ops.extend([dict(kind='text',at=[x,y-gap],text=rid,color='black'),
                        dict(kind='image',input=files[parent],at=[x,y],bounds=[w,h])])
        else:
            result.update(capture(volume,files,media,dst,ops,'#eeeeee'))
    write_json(history/'map-atlases.json',result)
    print(volume.name,len(result),'labeled crop atlases reproduced')


if __name__=='__main__':
    qualify(ROOT/'archive/scans/1984-11')
