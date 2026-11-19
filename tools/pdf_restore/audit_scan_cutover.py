"""Reconcile the actual scan volume tree with its pre-migration media inventory."""
import argparse
from collections import Counter
from pathlib import Path

from .image_covers import checked, read
from .inventory import ROOT, write_json
from .legacy_variants import lines, project_pin


def audit(volume):
    history = volume / 'evidence/storage-migration'
    original = {r['path']:r for r in lines(history / 'legacy-inventory/files.jsonl')
                if Path(r['path']).suffix.lower() in ('.png','.jpg','.jpeg','.zip')}
    current = {p.relative_to(volume).as_posix() for p in volume.rglob('*')
               if p.suffix.lower() in ('.png','.jpg','.jpeg','.zip') and p.is_file()}
    canonical = {r['path']:r for r in read(volume/'manifest.json')['images']}
    for row in canonical.values():
        checked(volume,row)
    retired = {r['path']:r for r in read(history / 'retirement.json')['files']}
    if current & retired.keys() or current | retired.keys() != original.keys():
        raise ValueError('Media coverage differs from the historical inventory and retirement journal')
    pending = []
    evidence = []
    for name in sorted(current-canonical.keys()):
        row = original[name]
        if (volume / name).stat().st_size != row['bytes']:
            raise ValueError(f'Unexpected change to historical file: {name}')
        if name.startswith('evidence/reading-room-pilot-') and '/browser/' in name:
            evidence.append(row)
        else:
            pending.append(row)
    for row in evidence:
        checked(volume,row)
    # The historical manifests remain available even if the reversible local rollback is dropped.
    detail = history / 'remaining-media.json'
    write_json(detail,dict(volume=volume.name, unconverted=pending, original_browser_captures=evidence))
    receipt = dict(volume=volume.name, step='archive-media-cutover',
                   historical_inventory=project_pin(history/'legacy-inventory/manifest.json'),
                   retirement=project_pin(history/'retirement.json'),
                   remaining_media=project_pin(detail), canonical_source_images=len(canonical),
                   retired_paths=len(retired), historical_containers_remaining=sum(n.endswith('.zip') for n in current),
                   original_browser_captures=len(evidence), unconverted_paths=len(pending),
                   unconverted_distinct_images=len({r['sha256'] for r in pending}),
                   unconverted_by_directory=dict(sorted(Counter(r['path'].split('/')[0] for r in pending).items())))
    target = ROOT / 'metadata/catalog/scan-restoration/storage-migration' / volume.name / 'media-cutover.json'
    write_json(target,receipt)
    print(volume.name, receipt['retired_paths'], 'retired;', len(pending), 'historical paths await conversion;', len(evidence), 'original browser captures')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume',choices=('1984-03','1984-11'))
    audit(ROOT / 'archive/scans' / parser.parse_args().volume)
