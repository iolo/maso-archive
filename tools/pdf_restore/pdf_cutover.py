"""Activate a checked PDF volume and retire its inventoried redundant media."""
import argparse
import fcntl
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest, pin, write_json
from .issue import check_export, inventory
from .legacy_variants import lines, project_pin
from .pdf_pages import check as check_pages


def cutover(volume, native):
    history = volume / 'evidence/storage-migration'
    receipt_dir = ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / volume.name
    baseline = read(receipt_dir / 'independent.json')
    original = checked(ROOT, baseline['historical_inventory']).parent
    recipe = checked(ROOT, baseline['recipe'])
    checked(ROOT, baseline['page_map'])
    check_pages(volume)
    if read(recipe).get('preserved_projection'):
        from .pdf_equivalence import checked_volume
        result = checked_volume(recipe, native)
    else:
        from .pdf_validation import validation
        with validation(volume.name):
            result = check_export(native)
    if pin(native, 'manifest.json') != baseline['native_manifest'] or result['counts'] != baseline['counts']:
        raise ValueError('Native export differs from the independent rebuild')
    media = read(history / 'image-bindings.json')
    if media['inventory'] != baseline['historical_inventory']:
        raise ValueError('Historical media bindings use another inventory')
    by_sha = {row['sha256']: row for row in media['assets']}
    summary = read(original / 'manifest.json')
    for name, key in [('files.jsonl', 'inventory_sha256'), ('containers.jsonl', 'containers_sha256')]:
        if digest(original / name) != summary[key]:
            raise ValueError('Historical inventory integrity failure')
    files = list(lines(original / 'files.jsonl'))
    # All non-image member contents require an independently retained loose file.
    ordinary = {r['sha256']: r for r in files if not r['path'].lower().endswith(('.png','.jpg','.jpeg','.zip'))}
    recoverable = by_sha.keys() | ordinary.keys()
    for row in lines(original / 'containers.jsonl'):
        for member in row['members']:
            if not member['found_loose'] or member['sha256'] not in recoverable:
                raise ValueError(f'Unresolved ZIP evidence: {member["path"]}')
    # File moves are journaled and restartable; a historical manifest can only
    # enter retirement after both the independent reconstruction and native checks.
    rollback = ROOT / 'work/pdf-storage-migration' / volume.name / 'retired-media'
    prior = history / 'historical-reference'
    active = volume / 'reference'
    storage = dict(profile='shared-page-pdf-volume-v1', recipe=project_pin(recipe),
                   native_manifest=baseline['native_manifest'], independent=project_pin(receipt_dir / 'independent.json'))
    if not prior.exists() and active.exists() and not (active / 'storage.json').exists():
        if (project_pin(active / 'manifest.json') != baseline['original_manifest'] and
                'ledger' not in baseline.get('selected_input', {})):
            raise ValueError('Historical native volume has changed')
        if (active / 'issue.json').exists():
            from .pdf_validation import check_original
            from .pdf_validation import validation
            with validation(volume.name):
                check_original(volume, active)
        else:
            # The early HTML reference predates the standalone issue.json format.
            # Its ledger pins the whole tree and each selected article manifest.
            selection = baseline['selected_input']
            ledger = read(checked(ROOT, selection['ledger']))
            original_pin = ledger['standalone_reference']['manifest']
            historical = read(active / 'manifest.json')
            if (pin(active, 'manifest.json')['sha256'] != original_pin['sha256'] or
                    historical['files'] != inventory(active) or
                    historical['counts'] != baseline['counts']):
                raise ValueError('Historical HTML reference differs from its checked ledger')
            for entry in selection['packages']:
                folder = active / 'articles' / entry['articleId']
                if pin(folder, 'manifest.json')['sha256'] != entry['manifest']['sha256']:
                    raise ValueError('Historical HTML article selection differs')
        active.rename(prior)
    if not active.exists():
        with TemporaryDirectory(dir=volume) as name:
            stage = Path(name) / 'reference'
            stage.mkdir()
            write_json(stage / 'storage.json', storage)
            stage.rename(active)
    if read(active / 'storage.json') != storage:
        raise ValueError('Published volume descriptor differs')
    containers = {r['sha256'] for r in lines(original / 'containers.jsonl')}
    moved_bytes = moved_blocks = moved = 0
    for record in files:
        name = record['path']
        path = Path(name)
        directory = prior if path.parts[0] == 'reference' else volume
        relative = Path(*path.parts[1:]).as_posix() if directory == prior else name
        suffix = path.suffix.lower()
        if suffix not in {'.zip', '.png', '.jpg', '.jpeg'}:
            # Preserve all historical metadata, raw observations and unique records.
            checked(directory, {**record, 'path': relative})
            continue
        if suffix == '.zip':
            if record['sha256'] not in containers:
                raise ValueError('Unclassified ZIP')
        elif name not in by_sha[record['sha256']]['paths']:
            raise ValueError('Historical image path lacks a binding')
        target = safe_path(rollback, name)
        source = safe_path(directory, relative)
        if target.exists():
            if source.exists():
                raise ValueError(f'Conflicting rollback: {name}')
            checked(rollback, record)
        else:
            checked(directory, {**record, 'path': relative})
            target.parent.mkdir(parents=True, exist_ok=True)
            source.rename(target)
        moved += 1
        moved_bytes += record['bytes']
        moved_blocks += target.stat().st_blocks * 512
    result = dict(volume=volume.name, native_manifest=baseline['native_manifest'],
                  reference=project_pin(active / 'storage.json'), bindings=project_pin(history / 'image-bindings.json'),
                  historical_inventory=baseline['historical_inventory'], retired_paths=moved,
                  retired_logical_bytes=moved_bytes, retired_allocated_bytes=moved_blocks,
                  rollback=rollback.relative_to(ROOT).as_posix())
    from .batch import atomic_json
    atomic_json(receipt_dir / 'media-cutover.json', result)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    parser.add_argument('native', type=Path)
    args = parser.parse_args()
    volume = ROOT / 'archive/pdf' / args.date
    directory = os.open(volume, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        print(cutover(volume, args.native)['retired_paths'], 'historical paths retired')
    finally:
        os.close(directory)
