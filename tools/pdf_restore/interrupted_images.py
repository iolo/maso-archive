"""Verify interrupted scan images that preserve only a prefix of a known render."""
import argparse
from collections import defaultdict
from pathlib import Path

from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines


def qualify(volume):
    history = volume / 'evidence/storage-migration'
    by_name = defaultdict(list)
    for row in lines(history / 'legacy-inventory/files.jsonl'):
        if row['path'].endswith(('.png','.jpg')):
            by_name[Path(row['path']).name].append(row)
    found = {}
    for rows in by_name.values():
        # Short PNGs left by interrupted render jobs can have valid headers.
        # Compare the complete stored byte sequence, including the PNG header.
        unique = {r['sha256']:r for r in rows}
        if len(unique) < 2:
            continue
        groups = defaultdict(list)
        for row in unique.values():
            with historical_path(volume, row['path']).open('rb') as stream:
                groups[stream.read(256)].append(row)
        for group in groups.values():
            group.sort(key=lambda r:r['bytes'],reverse=True)
            if len(group) < 2:
                continue
            for n, candidate in enumerate(group[1:], 1):
                sample = historical_path(volume, candidate['path']).read_bytes()
                for parent in group[:n]:
                    if parent['bytes'] <= len(sample):
                        continue
                    with historical_path(volume, parent['path']).open('rb') as stream:
                        if stream.read(len(sample)) == sample:
                            found[candidate['sha256']] = dict(kind='historical-prefix',parent_sha256=parent['sha256'],bytes=len(sample))
                            break
    write_json(history / 'interrupted-images.json', found)
    print(volume.name,len(found),'verified interrupted image prefixes')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date', choices=('1984-03','1984-11'))
    qualify(ROOT / 'archive/scans' / parser.parse_args().date)
