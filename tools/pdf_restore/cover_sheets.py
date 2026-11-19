"""Recover archived cover label comparison sheets from the original faces and label bounds."""
from PIL import Image

from .image_covers import read
from .inventory import ROOT,write_json
from .legacy_variants import lines
from .ocr import pixel_box
from .review_canvas import capture


def qualify(volume):
    history=volume/'evidence/storage-migration'
    records={r['path']:r['sha256'] for r in lines(history/'legacy-inventory/files.jsonl')}
    media={sha:name for name,sha in records.items() if name.endswith(('.jpg','.png'))}
    folder=volume/'restoration/batch-59'
    review=read(folder/'cover-review.json')
    result={}
    for face in review['faces']:
        role=face['role']
        name=f'covers/{role}.jpg'
        sha=records[name]
        target=folder/'review'/f'labels-{role}.jpg'
        with Image.open(volume/name) as img:
            size=img.size
        for method in ('outward','floor','round'):
            for filter_name in ('BICUBIC','LANCZOS'):
                ops=[]
                for i,label in enumerate(face['observations']):
                    x,y=1100*(i%2)+5,205*(i//2)
                    bbox=label['bbox']
                    if method=='outward':
                        box=pixel_box(bbox,size)
                    else:
                        convert=int if method=='floor' else round
                        box=[convert(v*size[j%2]) for j,v in enumerate(bbox)]
                    ops.extend([dict(kind='text',at=[x,y+5],text=label['id'],color='black'),
                                dict(kind='image',input=sha,at=[x,y+30],crop=box,bounds=[1050,170],filter=filter_name)])
                matched=capture(volume,records,media,target,ops,'white')
                if matched:
                    result.update(matched)
                    break
            if matched:
                break
    write_json(history/'cover-sheets.json',result)
    print(volume.name,len(result),'cover label sheets reconstructed')


if __name__=='__main__':
    qualify(ROOT/'archive/scans/1984-11')
