"""File the superseded native manifests and metadata separately from live recipes."""
import argparse
from collections import defaultdict
from pathlib import Path

from .image_covers import checked, read
from .inventory import ROOT, write_json
from .legacy_variants import lines


def file_history(volume):
    history = volume / 'evidence/storage-migration'
    rollback = ROOT / 'work/scan-restoration' / (volume.name + '-migration') / 'legacy-rollback'
    remaining = defaultdict(list)
    retired = {r['path']: r for r in read(history / 'retirement.json')['files']}
    for record in lines(history / 'legacy-inventory/files.jsonl'):
        path = Path(record['path'])
        if path.parts[0] not in ('packages','reference'):
            continue
        if path.suffix.lower() in ('.jpg','.png','.zip'):
            if retired.get(record['path']) != record or (volume / path).exists():
                raise ValueError(f'Unresolved historical media: {path}')
            if not (rollback / path).is_file():
                raise ValueError(f'Missing retirement copy: {path}')
        else:
            remaining[Path(*path.parts[:2])].append(record)
    for name, rows in remaining.items():
        retired_dir = history / 'historical' / name
        if (volume / name).exists() and retired_dir.exists():
            raise ValueError(f'Conflicting historical directories: {name}')
        root = history / 'historical' if retired_dir.exists() else volume
        actual = {p.relative_to(root).as_posix() for p in (root / name).rglob('*') if p.is_file()}
        if actual != {r['path'] for r in rows}:
            raise ValueError(f'Unclassified historical records: {name}')
        for row in rows:
            checked(root, row)
        if root == volume:
            retired_dir.parent.mkdir(parents=True, exist_ok=True)
            (volume / name).rename(retired_dir)
    receipt = dict(volume=volume.name, directories=sorted(p.as_posix() for p in remaining),
                   stored_metadata_files=sum(map(len,remaining.values())),
                   metadata_root=(history / 'historical').relative_to(ROOT).as_posix())
    write_json(history / 'historical-packages.json', receipt)
    return receipt['stored_metadata_files']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date',choices=('1984-03','1984-11'))
    print(file_history(ROOT / 'archive/scans' / parser.parse_args().date), 'historical records preserved')
