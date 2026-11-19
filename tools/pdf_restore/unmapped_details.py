"""Locate review details without page numbers on the source pages mapped in their batch."""
import argparse
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from PIL import Image

from .image_covers import read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines
from .locate_review_crops import exact_box
from .page_store import render_frame


def locate(volume, names):
    history=volume/'evidence/storage-migration'
    entries={r['path']:r['sha256'] for r in lines(history/'legacy-inventory/files.jsonl')}
    groups=defaultdict(dict)
    pages=defaultdict(dict)
    for name in names:
        path=Path(name)
        if path.suffix=='.png' and path.parts[0]=='restoration' and name in entries:
            groups[path.parts[1]][entries[name]]=name
    for name in entries:
        path=Path(name)
        if path.parts[0]!='restoration' or path.parts[1] not in groups or 'map' not in path.name or path.suffix!='.json':
            continue
        doc=read(volume/path)
        if not isinstance(doc,dict) or not isinstance(doc.get('pages'),list):
            continue
        for page in doc['pages']:
            if isinstance(page,dict) and isinstance(page.get('image'),dict) and 'width_px' in page:
                pages[path.parts[1]][page['image']['sha256']]=page
    scratch=ROOT/'work/scan-restoration'/(volume.name+'-migration')/'unmapped-details'
    scratch.mkdir(exist_ok=True)
    found={}
    dest=history/'unmapped-details.json'
    if dest.exists():
        found.update(read(dest))
    for batch,targets in sorted(groups.items()):
        token=sha256(str(sorted(targets)).encode()).hexdigest()[:12]
        cache=scratch/(batch+'-'+token+'.json')
        if cache.is_file():
            found.update(read(cache))
            continue
        matched={}
        for page in pages[batch].values():
            for scale in dict.fromkeys([6000,max(page['width_px'],page['height_px']),3000,4000]):
                todo=targets.keys()-found.keys()-matched.keys()
                if not todo:
                    break
                with render_frame(page,scale,[]) as frame:
                    raw=frame.tobytes()
                    for digest in todo:
                        with Image.open(historical_path(volume,targets[digest])) as target:
                            try:
                                box=exact_box(frame,raw,target)
                            except OSError:
                                continue
                        if box:
                            with frame.crop(box) as crop:
                                for strip in (False,True):
                                    if strip:
                                        crop.info.clear()
                                    encoded=BytesIO()
                                    crop.save(encoded,format='PNG')
                                    if sha256(encoded.getbuffer()).hexdigest()==digest:
                                        matched[digest]=dict(kind='historical-frame',page=page,long_edge=scale,
                                                             exclusions=[],operation=dict(crop=list(box)),strip_metadata=strip)
                                        break
                    del raw
        write_json(cache,matched)
        found.update(matched)
    write_json(dest,found)
    print(volume.name,len(found),'additional source rectangles located and verified')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume',choices=('1984-03','1984-11'))
    parser.add_argument('--paths',type=Path,help='historical paths to examine, one per line')
    args=parser.parse_args()
    volume=ROOT/'archive/scans'/args.volume
    names=args.paths.read_text().splitlines() if args.paths else [
        r['path'] for r in read(volume/'evidence/storage-migration/remaining-media.json')['unconverted']]
    locate(volume,names)
