"""Retire verified historical image copies and OCR containers after native cutover."""
import argparse
import fcntl
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import checked, read
from .image_issue import check_export
from .inventory import ROOT, digest, pin, write_json
from .legacy_variants import catalog, lines, project_pin


def plan(volume, native):
    history = volume / 'evidence/storage-migration'
    inventory = history / 'legacy-inventory'
    manifest = read(inventory / 'manifest.json')
    for name, key in [('files.jsonl', 'inventory_sha256'), ('containers.jsonl', 'containers_sha256')]:
        if digest(inventory / name) != manifest[key]:
            raise ValueError(f'Historical inventory changed: {name}')
    edition = check_export(native)
    if edition['issue_id'] != 'maso-' + volume.name:
        raise ValueError('Wrong native volume')
    recipes = catalog(volume)
    bindings = {r['sha256']: r['binding'] for r in recipes['assets']}
    own = set()
    for frame in read(native / 'source.json')['pages']:
        source = checked(ROOT, frame['image'])
        own.add(source.relative_to(volume).as_posix())
    selected = []
    known = {}
    for row in lines(inventory / 'files.jsonl'):
        name, sha = row['path'], row['sha256']
        if not name.endswith('.zip'):
            known.setdefault(sha, name)
        if name in own:
            continue
        if name.endswith('.zip') or (name.endswith(('.png', '.jpg')) and sha in bindings):
            selected.append(row)
    for container in lines(inventory / 'containers.jsonl'):
        if any(m['sha256'] not in known or not m['found_loose'] for m in container['members']):
            raise ValueError('A ZIP contains unique evidence')
    missing = sorted({r['path'] for r in lines(inventory / 'files.jsonl')
                      if r['path'].startswith(('packages/', 'reference/')) and
                      r['path'].endswith(('.jpg', '.png')) and r['sha256'] not in bindings})
    if missing:
        raise ValueError(f'Historical package assets still unaccounted: {missing[:3]}')
    return recipes, dict(volume=volume.name, native_manifest=project_pin(native / 'manifest.json'),
                         legacy_inventory=project_pin(inventory / 'manifest.json'), files=selected)


def retire(volume, native, packages_only=False):
    """Reversible renames preserve the old bytes until the owner retires the rollback."""
    history = volume / 'evidence/storage-migration'
    directory = os.open(history, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        return retire_locked(volume, native, history, packages_only)
    finally:
        os.close(directory)


def retire_locked(volume, native, history, packages_only):
    rollback = ROOT / 'work/scan-restoration' / (volume.name + '-migration') / 'legacy-rollback'
    recipes, journal = plan(volume, native)
    if packages_only:
        journal['files'] = [r for r in journal['files'] if r['path'].startswith(('packages/', 'reference/'))]
    prior = history / 'retirement.json'
    audited = set()
    if prior.exists():
        old = {r['path']:r for r in read(prior)['files']}
        current = {r['path']:r for r in journal['files']}
        if any(current.get(name) != row for name, row in old.items()):
            raise ValueError('Retirement journal would lose a previously accounted path')
        receipt = ROOT / 'metadata/catalog/scan-restoration/storage-migration' / volume.name / 'media-cutover.json'
        if receipt.is_file() and read(receipt)['retirement'] == project_pin(prior):
            audited.update(old)
    rollback.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=history) as temp:
        stage = Path(temp)
        write_json(stage / 'image-bindings.json', recipes)
        write_json(stage / 'retirement.json', journal)
        (stage / 'image-bindings.json').replace(history / 'image-bindings.json')
        for row in journal['files']:
            name = row['path']
            source = safe_path(volume, name)
            if name in audited and not source.exists():
                continue
            saved = safe_path(rollback, name)
            if saved.exists():
                if source.exists():
                    raise ValueError(f'Both active and rollback paths exist: {name}')
                checked(rollback, row)
                continue
            checked(volume, row)
            saved.parent.mkdir(parents=True, exist_ok=True)
            source.rename(saved)
        (stage / 'retirement.json').replace(prior)
    return len(journal['files'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', choices=('1984-03', '1984-11'))
    parser.add_argument('--native', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--packages-only', action='store_true')
    args = parser.parse_args()
    volume = ROOT / 'archive/scans' / args.volume
    if args.apply:
        print(retire(volume, args.native.resolve(), args.packages_only), 'historical variants and containers moved')
    else:
        recipes, journal = plan(volume, args.native.resolve())
        print(len(journal['files']), 'eligible paths')
