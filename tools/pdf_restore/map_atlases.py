"""Translate fixed panel positions and three-column layouts from the November map audit."""
import ast
import re
from pathlib import Path

from PIL import Image

from .image_covers import read
from .inventory import ROOT,write_json
from .legacy_variants import historical_path,lines
from .review_canvas import capture
from .review_overlays import output_settings


def slot_positions(script):
    for statement in ast.parse(script.read_text()).body:
        if isinstance(statement,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='positions' for t in statement.targets):
            return ast.literal_eval(statement.value)
    return {}


def page_contacts(volume, files, media):
    output = {}
    for name in files:
        path = Path(name)
        match = re.fullmatch(r'(?:lookup|extent|location|contact)-(\d+)-(\d+)\.jpg',path.name)
        if not match or path.parts[0] != 'restoration':
            continue
        numbers = range(int(match[1]), int(match[2])+1)
        pages = [f'pages/page-{n:03}.jpg' for n in numbers]
        if not all(page in files for page in pages):
            continue
        size,_ = output_settings(historical_path(volume,name))
        dimensions = {}
        for page in pages:
            with Image.open(volume/page) as source:
                dimensions[page] = source.size
        for columns in (4,3,5):
            rows = (len(pages)+columns-1)//columns
            if size[0] % columns or size[1] % rows:
                continue
            w,h = size[0]//columns,size[1]//rows
            if w >= h:
                continue
            ops = []
            for i,(page,number) in enumerate(zip(pages,numbers)):
                x,y = i%columns*w,i//columns*h
                ops.extend([dict(kind='text',at=[x+5,y+5],text=str(number),color='black'),
                            dict(kind='image',input=files[page],crop=[0,0,*dimensions[page]],at=[x,y+25],
                                 bounds=[w-10,h-40])])
            matched = capture(volume,files,media,volume/name,ops,'#dddddd')
            if matched:
                output.update(matched)
                break
    return output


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
    result.update(page_contacts(volume,files,media))
    write_json(history/'map-atlases.json',result)
    print(volume.name,len(result),'labeled crop atlases reproduced')


if __name__=='__main__':
    qualify(ROOT/'archive/scans/1984-11')
