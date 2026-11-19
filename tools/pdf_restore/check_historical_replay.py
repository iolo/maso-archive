"""Replay a representative of every retired image recipe with legacy media inaccessible."""
import argparse
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from .image_covers import read
from .inventory import ROOT, write_json
from .legacy_variants import project_pin, restore


def verify(volume):
    history = volume / 'evidence/storage-migration'
    journal = {r['path'] for r in read(history/'retirement.json')['files']}
    current = read(history/'image-bindings.json')
    selected = {}
    for asset in current['assets']:
        name = next((n for n in asset['paths'] if n in journal), None)
        if name is not None:
            selected.setdefault(asset['binding']['kind'], (asset,name))
    source_paths = {(volume/r['path']).resolve() for r in read(volume/'manifest.json')['images']}
    # The March supplemental edition and its incident record cite independent PDF inputs.
    pending = [asset['binding'] for asset,_ in selected.values()]
    while pending:
        binding = pending.pop()
        if binding['kind'] == 'pdf-archive-input':
            source_paths.add((ROOT/binding['file']['path']).resolve())
        if 'parent' in binding:
            pending.append(binding['parent'])
        pending.extend(binding.get('parents',{}).values())
    work = ROOT / 'work'
    forbidden = [ROOT/p for p in ('maso-img','maso-pdf','private','dist','build')]
    receipt = []
    with TemporaryDirectory(dir=work) as temp:
        scratch = Path(temp)
        def restrict(event, args):
            if event != 'open' or not isinstance(args[0],(str,bytes)):
                return
            path = Path(args[0].decode() if isinstance(args[0],bytes) else args[0]).resolve()
            if ((path.is_relative_to(work) and not path.is_relative_to(scratch)) or
                any(path.is_relative_to(p) for p in forbidden) or
                (path.is_relative_to(ROOT/'archive') and path.suffix.lower() in ('.jpg','.png','.zip')
                 and path not in source_paths)):
                raise PermissionError(f'Replay depends on old media or work cache: {path}')
        sys.addaudithook(restrict)
        for kind,(asset,name) in sorted(selected.items()):
            restore(asset,scratch/(kind+Path(name).suffix))
            receipt.append(dict(kind=kind,historical_path=name,sha256=asset['sha256']))
    target = ROOT/'metadata/catalog/scan-restoration/storage-migration'/volume.name/'historical-replay.json'
    write_json(target,dict(volume=volume.name,scope='one retired image per qualified recipe kind',
                           legacy_inventory=project_pin(history/'legacy-inventory/manifest.json'),samples=receipt))
    print(volume.name,len(receipt),'historical image recipe kinds independently replayed')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume',choices=('1984-03','1984-11'))
    verify(ROOT/'archive/scans'/parser.parse_args().volume)
