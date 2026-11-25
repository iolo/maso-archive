"""Inventory pre-migration scan files and ZIP members before replacing old paths."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile

from .build import safe_path
from .inventory import ROOT, digest, write_json


def legacy_files(volume):
    # These directories contain the new selected edition and migration receipts.
    pdf_pages = ('pages/', 'restoration/reference-pages.json') if volume.parent.name == 'pdf' else ()
    new = (*pdf_pages, 'restoration/whole-issue/', 'packages/whole-issue/', 'packages/shared-page-volume/',
           'evidence/storage-migration/')
    for path in sorted(volume.rglob('*')):
        if path.is_symlink():
            raise ValueError(f'Unexpected symlink in the original volume: {path}')
        if path.is_file():
            name = path.relative_to(volume).as_posix()
            if not name.startswith(new):
                yield name, path


def inventory(date, collection='scans'):
    if collection not in ('scans', 'pdf'):
        raise ValueError('Unknown restoration collection')
    volume = ROOT / 'archive' / collection / date
    output = volume / 'evidence/storage-migration/legacy-inventory'
    if output.exists():
        raise ValueError(f'Inventory already present: {output}')
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / 'inventory'
        stage.mkdir()
        files, containers, by_inode = {}, {}, {}
        with (stage / 'files.jsonl').open('w', encoding='utf-8') as stream:
            for name, path in legacy_files(volume):
                stat = path.stat()
                key = stat.st_dev, stat.st_ino, stat.st_mtime_ns, stat.st_size
                if key not in by_inode:
                    by_inode[key] = digest(path)
                sha = by_inode[key]
                files[name] = sha
                if path.suffix == '.zip':
                    containers.setdefault(sha, []).append(name)
                stream.write(json.dumps(dict(path=name, sha256=sha, bytes=stat.st_size)) + '\n')
        print(date, len(files), 'historical paths,', len(containers), 'distinct ZIPs', flush=True)
        by_hash = set(files.values())
        with (stage / 'containers.jsonl').open('w', encoding='utf-8') as stream:
            for sha, paths in containers.items():
                members = []
                with zipfile.ZipFile(volume / paths[0]) as bundle:
                    names = set()
                    for info in bundle.infolist():
                        if info.is_dir() or info.filename in names:
                            raise ValueError(f'Unexpected member: {info.filename}')
                        names.add(info.filename)
                        safe_path(volume, info.filename)
                        with bundle.open(info) as member:
                            value = hashlib.file_digest(member, 'sha256').hexdigest()
                        members.append(dict(path=info.filename, sha256=value, bytes=info.file_size,
                                            found_loose=value in by_hash))
                stream.write(json.dumps(dict(sha256=sha, paths=paths, members=members)) + '\n')
        write_json(stage / 'manifest.json', dict(volume=date, paths=len(files), distinct_containers=len(containers),
                   inventory_sha256=digest(stage / 'files.jsonl'), containers_sha256=digest(stage / 'containers.jsonl')))
        stage.rename(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date', choices=('1984-03', '1984-11'))
    inventory(parser.parse_args().date)
