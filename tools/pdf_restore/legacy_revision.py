"""Locate exact records of an accepted revision after retiring its materialized copies."""
import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import read
from .inventory import ROOT, digest
from .revision_inventory import folder as inventory_folder, lines, manifest as inventory_manifest


@lru_cache(maxsize=1)
def paths_by_hash(volume, revision):
    ledger = inventory_folder(volume) / 'files.jsonl'
    manifest = inventory_manifest(volume)
    if digest(ledger) != manifest['inventory_sha256']:
        raise ValueError('Original file inventory differs')
    paths = defaultdict(list)
    for descriptor in sorted((volume / 'packages/whole-issue').glob('*.json')):
        spec = read(descriptor)
        folder = safe_path(ROOT, spec['article_directory']).relative_to(volume)
        for file in spec['files']:
            paths[file['sha256']].append((folder / file['path']).as_posix())
    for file in read(volume / 'packages/shared-page-volume/recipe.json')['metadata']:
        paths[file['sha256']].append('packages/shared-page-volume/metadata/' + file['path'])
    for row in lines(ledger):
        name = row['path']
        if not name.startswith('reference/') and not name.lower().endswith(('.zip','.png','.jpeg','.jpg')):
            paths[row['sha256']].append(name)
    return paths


@lru_cache(maxsize=4)
def generated_documents(volume, revision):
    entries = {}
    for path in sorted((volume / 'packages/whole-issue').glob('*.json')):
        spec = read(path)
        for row in spec.get('generated_documents', []):
            entries.setdefault(row['sha256'], (path, row['path'], spec['native_manifest_sha256']))
    return entries


def recover_document(volume, sha):
    recipe = volume / 'packages/shared-page-volume/recipe.json'
    entry = generated_documents(volume, recipe.stat().st_mtime_ns).get(sha)
    if entry is None:
        return None
    import fcntl
    from .native_page_store import rebuild
    descriptor, name, revision = entry
    cache = ROOT / 'work/pdf-storage-migration' / volume.name / 'native-documents'
    cache.mkdir(parents=True, exist_ok=True)
    folder = cache / revision
    with (cache / (revision + '.lock')).open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not folder.exists():
            with TemporaryDirectory(dir=cache) as tmp:
                staged = Path(tmp) / 'native'
                rebuild(descriptor, staged)
                staged.rename(folder)
        result = safe_path(folder, name)
        if digest(result) != sha:
            raise ValueError(f'Historical document differs: {name}')
        return result


def find_record(volume, record, short=None):
    """Use ordinary restoration inputs first, then surviving historic source records."""
    name, sha = record['path'], record['sha256']
    candidates = []
    if short:
        candidates.append(safe_path(volume / 'restoration/whole-issue/articles' / short, name))
    candidates.extend([safe_path(volume / 'packages/shared-page-volume/metadata', name),
                       volume / 'packages/shared-page-volume/historical-manifest.json'
                       if name == 'manifest.json' else None,
                       volume / 'evidence/accepted-revisions' / sha[:2] / sha])
    def match(path):
        return path is not None and path.is_file() and path.stat().st_size == record['bytes'] and digest(path) == sha
    for candidate in candidates:
        if match(candidate):
            return candidate
    if Path(name).suffix.lower() in ('.pyc', '.bmp', '.tmp', '.lock') or Path(name).name == '.lock':
        from .implementation_files import recover
        recovered = recover(volume, sha)
        if match(recovered):
            return recovered
    ledger = inventory_folder(volume) / 'files.jsonl'
    for historical_name in paths_by_hash(volume, ledger.stat().st_mtime_ns).get(sha, ()):
        candidate = safe_path(volume, historical_name)
        if match(candidate):
            return candidate
    if (volume / 'packages/shared-page-volume/recipe.json').is_file():
        result = recover_document(volume, sha)
        if match(result):
            return result
    raise FileNotFoundError(f'No retained source for {volume.name} {name} {sha}')


def historical_record(volume, name):
    ledger = inventory_folder(volume) / 'files.jsonl'
    for row in lines(ledger):
        if row['path'] == name:
            return row
    raise FileNotFoundError(name)


def reference_file(volume, relative):
    row = historical_record(volume, 'reference/' + relative)
    parts = Path(relative).parts
    if len(parts) > 2 and parts[0] == 'articles':
        return find_record(volume, {**row, 'path': Path(*parts[2:]).as_posix()}, parts[1].split('-')[-1])
    return find_record(volume, {**row, 'path': relative})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    parser.add_argument('path', help='Original path relative to the volume reference directory')
    parser.add_argument('--volume-path', action='store_true', help='Resolve an original non-image file relative to the dated volume')
    args = parser.parse_args()
    if not re.fullmatch(r'\d{4}-\d{2}', args.date):
        parser.error('Expected YYYY-MM')
    volume = ROOT / 'archive/pdf' / args.date
    if args.volume_path:
        source = find_record(volume, historical_record(volume, args.path))
        folder = 'historical-files'
    else:
        source = reference_file(volume, args.path)
        folder = 'historical-reference'
    destination = safe_path(ROOT / 'work/pdf-storage-migration' / args.date / folder, args.path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(destination)
