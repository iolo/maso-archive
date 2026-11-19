"""Translate measured November character grids and their contact sheets into review canvases."""


from .image_covers import read
from .inventory import ROOT,write_json
from .legacy_variants import lines
from .review_canvas import capture


def qualify(volume):
    history=volume/'evidence/storage-migration'
    files={r['path']:r['sha256'] for r in lines(history/'legacy-inventory/files.jsonl')}
    media = {sha:name for name,sha in files.items() if name.endswith(('.jpg','.png'))}
    result={}
    for path in sorted((volume/'restoration/batch-28').rglob('grid-readings.json')):
        thumbnails=[]
        for index,grid in enumerate(read(path)['grids']):
            target=path.parent/(grid['region_id']+'-cell-review.jpg')
            source=grid['source_crop']['sha256']
            bounds=grid['source_grid_bounds_px']
            x,y,right,bottom=bounds
            ops=[dict(kind='image',input=source,at=[0,0]),dict(kind='rectangle',box=bounds,color='red',width=2)]
            for cell in grid['cells']:
                cx=x+(cell['column']-.5)*(right-x)/grid['columns']
                cy=y+(cell['row']-.5)*(bottom-y)/grid['rows']
                ops.append(dict(kind='ellipse',box=[cx-2,cy-2,cx+2,cy+2],
                                color='red' if cell['mark']=='filled' else 'blue'))
            result.update(capture(volume,files,media,target,ops,'white'))
            thumbnails.append(dict(kind='image',input=files[target.relative_to(volume).as_posix()],
                                   at=[(index//4)*720,(index%4)*610],bounds=[710,590]))
        result.update(capture(volume,files,media,path.parent/'grids-cell-contact.jpg',thumbnails,'white'))
    write_json(history/'grid-canvases.json',result)
    print(volume.name,len(result),'historical grid review views matched')


if __name__=='__main__':
    qualify(ROOT/'archive/scans/1984-11')
