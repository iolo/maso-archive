"""Convert an existing checked native article to the shared-page archive layout."""
import argparse
import hashlib
import json
import re
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import zipfile

from .build import check_export, safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest, pin, write_json
from .native_page_store import rebuild, verify_native


def check_members(folder, path):
    """Verify each historical ZIP member against its separately retained file."""
    members = []
    with zipfile.ZipFile(path) as archive:
        names = set()
        for info in archive.infolist():
            name = info.filename
            if name in names or info.is_dir():
                raise ValueError(f'Unexpected ZIP member: {name}')
            names.add(name)
            source = safe_path(path.parent, name)
            with archive.open(info) as stream:
                value = hashlib.file_digest(stream, 'sha256').hexdigest()
            if source.stat().st_size != info.file_size or digest(source) != value:
                raise ValueError(f'Unique ZIP evidence: {path}/{name}')
            members.append(dict(path=name, bytes=info.file_size, sha256=value))
    return dict(container=pin(folder, path.relative_to(folder).as_posix()), members=members)


def replace_pins(value, changes):
    if isinstance(value, list):
        return [replace_pins(v, changes) for v in value]
    if isinstance(value, dict):
        if 'path' in value and value.get('sha256') in changes:
            return {**value, **changes[value['sha256']]}
        return {k: replace_pins(v, changes) for k, v in value.items()}
    return value


def metadata(folder, destination, geometry):
    """Rebind changed pins from embedded segments outward; retain original records."""
    manifest = read(folder / 'manifest.json')
    records = [*manifest['files'], pin(folder, 'manifest.json')]
    mapped = {r['path'] for f in geometry['frames'] for r in f['regions']}
    retained = {r['path'] for r in geometry.get('retained_inputs', [])}
    if mapped & retained or mapped | retained != {r['path'] for r in records if r['path'].endswith('.png')}:
        raise ValueError('Incomplete native geometry')
    changes = {}
    documents = {}
    original_hashes = {}
    zip_receipts = []
    changed_previews = []
    files = []
    for record in records:
        name = record['path']
        path = safe_path(folder, name)
        target = safe_path(destination, name)
        if path.suffix == '.png':
            if name in retained:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
                files.append(name)
            continue
        if path.suffix == '.zip':
            zip_receipts.append(check_members(folder, path))
            continue
        if path.suffix not in {'.txt', '.tsv', '.json', '.jsonl', '.md', '.html', '.css', '.py'}:
            raise ValueError(f'Unclassified historical asset: {name}')
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        files.append(name)
        if path.suffix == '.html':
            html = path.read_bytes()
            revised = re.sub(rb'<li><a download href="raw-ocr\.zip">raw-ocr\.zip</a> \([0-9,]+ bytes\)</li>', b'', html)
            if b'href="raw-ocr.zip"' in revised:
                raise ValueError(f'Unclassified legacy download link: {path}')
            if revised != html:
                target.write_bytes(revised)
                value = pin(destination, name)
                changes[record['sha256']] = {k: value[k] for k in ('sha256', 'bytes')}
                changed_previews.append(name)
        if path.suffix != '.json':
            continue
        # Recognition results/settings and maps cannot reference the changed package.
        if path.name.endswith('.settings.json') or path.name in ('map.json', 'runtime.json'):
            continue
        obj = read(path)
        if path.name == 'article.json':
            obj['downloads'] = [r for r in obj['downloads'] if r['path'] != 'raw-ocr.zip']
        if path.name == 'manifest.json' and 'files' in obj:
            obj['files'] = [r for r in obj['files'] if not r['path'].endswith('.zip')]
        documents[name] = obj
        original_hashes[name] = record['sha256']
    # Each changed parent records the new child digest. Always substitute in the
    # original document so stale intermediate hashes cannot escape a later pass.
    for _ in range(len(documents) + 1):
        prior = changes.copy()
        for name, original in documents.items():
            obj = replace_pins(original, prior)
            target = destination / name
            if obj == read(target):
                continue
            write_json(target, obj)
            value = pin(destination, name)
            changes[original_hashes[name]] = {k: value[k] for k in ('sha256', 'bytes')}
        if changes == prior:
            break
    else:
        raise ValueError('Historical metadata reference cycle')
    return files, zip_receipts, changed_previews + [name for name in documents if original_hashes[name] in changes]


def verify_or_rebuild(descriptor, native, spec):
    if not native.exists():
        rebuild(descriptor, native)
        return
    try:
        verify_native(native, spec)
    except (ValueError, FileNotFoundError, UnicodeError):
        if not native.resolve().is_relative_to(ROOT / 'work'):
            raise
        # Replace only a disposable build after proving its replacement independently.
        with TemporaryDirectory(dir=native.parent) as tmp:
            repaired = Path(tmp) / 'article'
            rebuild(descriptor, repaired)
            native.rename(Path(tmp) / 'interrupted')
            repaired.rename(native)


def capture(folder, geometry_path, archive, work, *, preserve_projection=False):
    article = read(folder / 'article.json')
    short = article['toc_entry_id'].split('-')[-1]
    inputs = archive / 'restoration/whole-issue/articles' / short
    descriptor = archive / 'packages/whole-issue' / (short + '.json')
    evidence = archive / 'evidence/storage-migration/articles' / short
    native = work / 'components' / article['toc_entry_id']
    geometry = read(geometry_path)
    if (geometry['original_manifest'] != pin(folder, 'manifest.json') or
            geometry['toc_entry_id'] != article['toc_entry_id'] or geometry['issue_id'] != article['issue_id']):
        raise ValueError('Geometry belongs to another native revision')
    if descriptor.exists():
        spec = read(descriptor)
        if spec['original_manifest'] != geometry['original_manifest'] or spec['geometry'] != pin(inputs, 'geometry.json'):
            raise ValueError('Existing descriptor differs')
        verify_or_rebuild(descriptor, native, spec)
        if digest(native / 'manifest.json') != spec['native_manifest_sha256']:
            raise ValueError('Materialized version differs')
        return
    if preserve_projection:
        from tools.reading_room.frozen import check_package
        check_package(folder, geometry['original_manifest']['sha256'])
    else:
        check_export(folder)
    inputs.parent.mkdir(parents=True, exist_ok=True)
    evidence.parent.mkdir(parents=True, exist_ok=True)
    descriptor.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=inputs.parent) as temp:
        stage = Path(temp) / 'inputs'
        stage.mkdir()
        files, zips, changed = metadata(folder, stage, geometry)
        write_json(stage / 'geometry.json', geometry)
        profile = ('native-pdf-regions-v1' if geometry['profile'] == 'pdf-region-crops-v1'
                   else 'native-jpeg-regions-v1')
        spec = dict(profile=profile, issue_id=article['issue_id'],
                    toc_entry_id=article['toc_entry_id'], title=article['title'],
                    article_directory=inputs.relative_to(ROOT).as_posix(),
                    original_manifest=geometry['original_manifest'], geometry=pin(stage, 'geometry.json'),
                    files=[pin(stage, name) for name in sorted(files)],
                    native_manifest_sha256=digest(stage / 'manifest.json'))
        if preserve_projection:
            spec['validation'] = 'accepted-native-manifest-v1'
            if 'manifest.json' not in changed:
                changed.append('manifest.json')
        history = Path(temp) / 'history'
        history.mkdir()
        for name in changed:
            target = history / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(folder / name, target)
        receipt = work / 'articles' / short / 'zip-members.json'
        write_json(receipt, zips)
        # Older interrupted conversions staged this worksheet beside original metadata.
        old_receipt = evidence / 'zip-members.json'
        if old_receipt.exists():
            if old_receipt.read_bytes() != receipt.read_bytes():
                raise ValueError(f'Conflicting ZIP verification worksheet: {old_receipt}')
            old_receipt.unlink()
        # Reuse verified, identical intermediate trees following an interrupted run.
        for source, target in ((stage, inputs), (history, evidence)):
            if target.exists():
                from .image_covers import inventory
                if inventory(source) != inventory(target) or (
                        (source / 'manifest.json').exists() and
                        digest(source / 'manifest.json') != digest(target / 'manifest.json')):
                    raise ValueError(f'Conflicting conversion output: {target}')
            else:
                source.rename(target)
        draft = Path(temp) / 'descriptor.json'
        write_json(draft, spec)
        verify_or_rebuild(draft, native, spec)
        if preserve_projection:
            from .pdf_equivalence import unchanged_reading
            unchanged_reading(native, spec)
        draft.rename(descriptor)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('receipt', type=Path)
    parser.add_argument('--articles', nargs='+')
    args = parser.parse_args()
    receipt = read(args.receipt)
    folder = checked(ROOT, receipt['package_manifest']).parent
    issue = read(folder / 'issue.json')
    date = issue['issue_id'].removeprefix('maso-')
    archive = ROOT / 'archive/scans' / date
    work = ROOT / 'work/scan-restoration' / (date + '-migration')
    for item in issue['articles']:
        identity = item['toc_entry_id']
        if args.articles and identity.split('-')[-1] not in args.articles:
            continue
        capture(safe_path(folder, item['path']).parent, work / 'geometry' / (identity + '.json'), archive, work)
        print(identity, 'compact metadata and checked native export', flush=True)


if __name__ == '__main__':
    main()
