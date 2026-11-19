"""Qualify field and connector review plates against the frozen native geometry records."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re

from PIL import Image, ImageDraw

from .image_covers import checked,read
from .inventory import ROOT,write_json
from .legacy_variants import historical_path,lines,project_pin
from .review_overlays import encode,fits,output_settings


def profiles(batch):
    result=set()
    for script in batch.glob('*.py'):
        body=script.read_text(errors='replace')
        for style,token in [('worksheet',"fill='green',width=3"),('diagram',"fill='red',width=2"),
                            ('form',"fill='#3355ff',width=3")]:
            if token not in body or 'source_path_in_region' not in body or 'draw.rectangle' not in body:
                continue
            if '-plate.jpg' in body:
                result.add((style,0,0))
                if 'draw.ellipse' in body and style == 'diagram':
                    result.add(('diagram-arrows',0,0))
            result.update((style,int(w),int(h)) for w,h in re.findall(
                r'im\.thumbnail\(\(\s*(\d+)\s*,\s*(\d+)\s*\),\s*Image\.Resampling\.LANCZOS',body))
    return sorted(result)


def render(source, recipe):
    doc=read(checked(ROOT,recipe['geometry']))
    style=recipe['style']
    paint='diagram' if style=='diagram-arrows' else style
    rid=recipe['region']
    with source.convert('RGB') as view:
        if paint!='worksheet':
            view.thumbnail(recipe['bounds'],Image.Resampling.LANCZOS)
        w,h=view.size
        draw=ImageDraw.Draw(view)
        for field in doc.get('fields',[]):
            if field.get('region_id')!=rid or 'source_bbox_in_region' not in field:
                continue
            a,b,c,d=field['source_bbox_in_region']
            color='blue'
            if paint=='worksheet':
                color='blue' if field.get('blank') else 'red'
            elif paint=='form':
                color='#cc2244' if field.get('blank') else '#008866'
            draw.rectangle((a*w,b*h,c*w,d*h),outline=color,width=2)
        for connector in doc.get('connectors',[]):
            if connector.get('region_id')!=rid or not connector.get('source_path_in_region'):
                continue
            points=[(x*w,y*h) for x,y in connector['source_path_in_region']]
            color={'worksheet':'green','diagram':'red','form':'#3355ff'}[paint]
            draw.line(points,fill=color,width=2 if paint=='diagram' else 3)
            if style=='diagram-arrows':
                for x,y in connector.get('source_arrowhead_positions',[]):
                    draw.ellipse((x*w-6,y*h-6,x*w+6,y*h+6),outline='green',width=2)
        if paint=='worksheet':
            view.thumbnail(recipe['bounds'],Image.Resampling.LANCZOS)
        return encode(view,recipe)


def qualify(volume):
    history=volume/'evidence/storage-migration'
    files={r['path']:r['sha256'] for r in lines(history/'legacy-inventory/files.jsonl')}
    sources=defaultdict(dict)
    targets=defaultdict(dict)
    docs=defaultdict(list)
    seen=set()
    for name,sha in files.items():
        path=Path(name)
        if path.parts[0]!='restoration' or len(path.parts)<3:
            continue
        batch=path.parts[1]
        if path.suffix=='.png':
            rid=path.stem.removesuffix('-master')
            sources[batch,rid][sha]=name
        elif path.name.endswith('-plate.jpg'):
            sources[batch,path.stem.removesuffix('-plate')][sha]=name
        elif path.suffix=='.jpg' and ('native' in path.parent.name or 'geometry' in path.parent.name):
            targets[batch,path.stem.removesuffix('-overlay')][sha]=name
        elif path.suffix=='.json' and 'geometry' in path.name and sha not in seen:
            seen.add(sha)
            obj=read(volume/path)
            if not isinstance(obj,dict) or not isinstance(obj.get('fields'), list):
                continue
            ids={f['region_id'] for f in obj['fields'] if isinstance(f,dict) and 'region_id' in f}
            for rid in ids:
                docs[batch,rid].append(name)
    scratch=ROOT/'work/scan-restoration'/(volume.name+'-migration')/'field-plates-v2'
    scratch.mkdir(exist_ok=True)
    destination=history/'field-plates.json'
    result=read(destination) if destination.exists() else {}
    options={}
    for (batch,rid),outputs in sorted(targets.items()):
        if not docs[batch,rid] or not sources[batch,rid]:
            continue
        part=scratch/(batch+'-'+sha256(rid.encode()).hexdigest()+'.json')
        if part.is_file():
            result.update(read(part))
            continue
        if batch not in options:
            options[batch]=profiles(volume/'restoration'/batch)
        matched={}
        for sha,source in sources[batch,rid].items():
            with Image.open(historical_path(volume,source)) as image:
                for digest,target in outputs.items():
                    if digest in result or digest in matched:
                        continue
                    size,encoding=output_settings(historical_path(volume,target))
                    for style,w,h in options[batch]:
                        if (w,h)==(0,0):
                            w,h=image.size
                        if not fits(image.size,(w,h),size):
                            continue
                        for name in docs[batch,rid]:
                            recipe=dict(geometry=project_pin(volume/name),style=style,region=rid,bounds=[w,h],**encoding)
                            if sha256(render(image,recipe)).hexdigest()==digest:
                                matched[digest]=dict(kind='field-plate',parent_sha256=sha,recipe=recipe)
                                break
                        if digest in matched:
                            break
        write_json(part,matched)
        result.update(matched)
    write_json(history/'field-plates.json',result)
    print(volume.name,len(result),'field and connector annotation plates matched')


if __name__=='__main__':
    qualify(ROOT/'archive/scans/1984-03')
