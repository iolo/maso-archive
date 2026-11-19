"""Rebuild historical partial-retry OCR masks using their selected task rectangles."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from .historical_frames import image_for
from .image_covers import read
from .inventory import ROOT,write_json
from .legacy_variants import historical_path, lines
from .page_store import render_frame


def qualify(volume):
    history = volume / 'evidence/storage-migration'
    known = set(read(history/'historical-frames.json'))
    records = list(lines(history/'legacy-inventory/files.jsonl'))
    issue = 'issue-r01' if volume.name == '1984-11' else 'issue-whole-r01'
    source = historical_path(volume,f'packages/{issue}/source.json')
    pages = {p['image']['sha256']:p for p in read(source)['pages']}
    found = {}
    for row in records:
        if Path(row['path']).name != 'eligible-page.png' or row['sha256'] in known or row['sha256'] in found:
            continue
        directory = (volume/row['path']).parent
        specs = [read(p) for p in sorted(directory.glob('*.settings.json'))]
        if not specs:
            continue
        first = specs[0]
        if 'image' not in first or not isinstance(first['image'],dict):
            continue
        page = pages.get(first['image']['sha256'])
        if not page or not first.get('render_scale_to'):
            continue
        eligible = [s['crop_pixels'] for s in specs if s.get('psm')!=3 and s.get('crop_pixels')]
        if not eligible:
            continue
        recipe = dict(kind='historical-frame',page=page,long_edge=first['render_scale_to'],exclusions=[],
                      operation=dict(eligible=eligible))
        with render_frame(page,recipe['long_edge'],[]) as frame, image_for(frame,recipe['operation']) as view:
            encoded=BytesIO()
            view.save(encoded,format='PNG')
            if sha256(encoded.getbuffer()).hexdigest() == row['sha256']:
                found[row['sha256']]=recipe
    write_json(history/'repair-masks.json',found)
    print(volume.name,len(found),'historical OCR retry masks rebuilt')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume',choices=('1984-03','1984-11'))
    qualify(ROOT/'archive/scans'/parser.parse_args().volume)
