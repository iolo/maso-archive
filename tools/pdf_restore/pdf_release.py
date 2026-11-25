"""Reclaim only verified rollback files after a migrated PDF volume passes replay."""
import argparse
import fcntl
import os
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, pin, write_json
from .legacy_variants import lines, project_pin


def allocated(root):
    sizes = {}
    for path in root.rglob('*'):
        if path.is_file():
            st = path.stat()
            sizes[st.st_dev, st.st_ino] = st.st_blocks * 512
    return sum(sizes.values())


def file_identity(stat):
    return stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns


def release(volume):
    receipts = ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / volume.name
    rollback = ROOT / 'work/pdf-storage-migration' / volume.name / 'retired-media'
    if (receipts / 'storage.json').is_file() and not rollback.exists():
        return read(receipts / 'storage.json')
    cutover = read(receipts / 'media-cutover.json')
    after = read(receipts / 'after-cutover.json')
    replay = read(receipts / 'image-replay.json')
    if (after['native_manifest'] != cutover['native_manifest'] or
            replay['image_bindings'] != cutover['bindings'] or
            read(volume / 'reference/storage.json')['native_manifest'] != after['native_manifest']):
        raise ValueError('Post-cutover verification refers to different inputs')
    checked(ROOT, cutover['reference'])
    checked(ROOT, cutover['bindings'])
    original = checked(ROOT, cutover['historical_inventory']).parent
    history = volume / 'evidence/storage-migration'
    if rollback.relative_to(ROOT).as_posix() != cutover['rollback']:
        raise ValueError('Unexpected rollback location')
    rows = list(lines(original / 'files.jsonl'))
    media = [r for r in rows if Path(r['path']).suffix.lower() in ('.png','.jpg','.jpeg','.zip')]
    if len(media) != cutover['retired_paths']:
        raise ValueError('Retirement journal differs from historical inventory')
    journal = rollback.parent / 'worksheets/release.json'
    journal.parent.mkdir(parents=True, exist_ok=True)
    verified_media = {}
    if not journal.exists():
        # Verify the complete set before unlinking the first byte.
        seen = {}
        for row in rows:
            name = Path(row['path'])
            if name.suffix.lower() in ('.png','.jpg','.jpeg','.zip'):
                path = safe_path(rollback, row['path'])
                before = file_identity(path.stat())
                checked(rollback, row)
                if file_identity(path.stat()) != before:
                    raise ValueError(f'Rollback file changed during verification: {path}')
                verified_media[row['path']] = before
            elif name.parts[0] == 'reference':
                path = checked(history / 'historical-reference', {**row, 'path':Path(*name.parts[1:]).as_posix()})
            else:
                path = checked(volume, row)
            st = path.stat()
            seen[st.st_dev, st.st_ino] = st.st_blocks * 512
        if {r['path'] for r in media} != {p.relative_to(rollback).as_posix() for p in rollback.rglob('*') if p.is_file()}:
            raise ValueError('Rollback contains unclassified files')
        with TemporaryDirectory(dir=journal.parent) as tmp:
            path = Path(tmp) / 'release.json'
            write_json(path, dict(volume=volume.name, before_allocated_file_bytes=sum(seen.values()),
                                  cutover=project_pin(receipts / 'media-cutover.json'),
                                  replay=project_pin(receipts / 'image-replay.json'),
                                  after=project_pin(receipts / 'after-cutover.json')))
            path.replace(journal)
    record = read(journal)
    for key in ('cutover', 'after', 'replay'):
        checked(ROOT, record[key])
    # Flush the replacement archive, receipt chain and rollback moves before unlinking.
    os.sync()
    for row in media:
        path = safe_path(rollback, row['path'])
        if path.exists():
            # On a resumed release, or if a file changed, check its bytes again.
            if verified_media.get(row['path']) != file_identity(path.stat()):
                checked(rollback, row)
            path.unlink()
    if rollback.exists():
        for folder in sorted((p for p in rollback.rglob('*') if p.is_dir()), reverse=True):
            folder.rmdir()
        rollback.rmdir()
    current = allocated(volume)
    result = dict(volume=volume.name, verification=project_pin(journal), retired_paths=len(media),
                  before_allocated_file_bytes=record['before_allocated_file_bytes'],
                  after_allocated_file_bytes=current,
                  saved_allocated_file_bytes=record['before_allocated_file_bytes'] - current,
                  measurement='Distinct regular-file inodes under the dated archive directory, st_blocks times 512; excludes work and directory metadata.')
    from .batch import atomic_json
    atomic_json(receipts / 'storage.json', result)
    return result


def clean_exports(volume):
    """Discard only generated, inventoried copies of the independently verified revision."""
    from .issue import inventory
    receipts = ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / volume.name
    after = read(receipts / 'after-cutover.json')
    checked(ROOT, read(receipts / 'storage.json')['verification'])
    scratch = ROOT / 'work/pdf-storage-migration' / volume.name
    for name in ('independent-01/reference', 'repeat-01/reference', 'after-cutover-01/reference'):
        folder = scratch / name
        if folder.exists():
            if (pin(folder, 'manifest.json') != after['native_manifest'] or
                    read(folder / 'manifest.json')['files'] != inventory(folder)):
                raise ValueError(f'Generated volume copy changed: {folder}')
            shutil.rmtree(folder)
    ledger_copy = scratch / 'historical-ledger-volume'
    if ledger_copy.exists():
        original = read(volume / 'packages/shared-page-volume/recipe.json')['historical_manifest']
        if (pin(ledger_copy, 'manifest.json')['sha256'] != original['sha256'] or
                read(ledger_copy / 'manifest.json')['files'] != inventory(ledger_copy)):
            raise ValueError('Historical ledger comparison build changed')
        shutil.rmtree(ledger_copy)
    for descriptor in (volume / 'packages/whole-issue').glob('*.json'):
        spec = read(descriptor)
        folder = scratch / 'components' / spec['toc_entry_id']
        if folder.exists():
            if (pin(folder, 'manifest.json')['sha256'] != spec['native_manifest_sha256'] or
                    sorted(read(folder / 'manifest.json')['files'], key=lambda r:r['path']) != inventory(folder)):
                raise ValueError(f'Generated article copy changed: {folder}')
            shutil.rmtree(folder)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    args = parser.parse_args()
    volume = ROOT / 'archive/pdf' / args.date
    fd = os.open(volume, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        print(release(volume), flush=True)
        clean_exports(volume)
    finally:
        os.close(fd)
