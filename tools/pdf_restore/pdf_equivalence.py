"""Verify a storage conversion against every file of the accepted native revision."""
from pathlib import Path
import re

from tools.reading_room.frozen import check_package
from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, pin


def unique_files(manifest):
    rows = {r['path']: r for r in manifest['files']}
    if len(rows) != len(manifest['files']):
        raise ValueError('Duplicate native file in revision')
    return rows


def equivalent_value(before, after, changes):
    """Only a file identity of a rebound artifact may change inside a JSON record."""
    if type(before) is not type(after):
        return False
    if isinstance(before, list):
        return len(before) == len(after) and all(equivalent_value(a, b, changes)
                                                for a, b in zip(before, after))
    if not isinstance(before, dict):
        return before == after
    if before.keys() != after.keys():
        return False
    if (isinstance(before.get('path'), str) and before.get('sha256') in changes
            and before['sha256'] != after['sha256']):
        new_hash, size = changes[before['sha256']]
        before = {**before, 'sha256': new_hash, 'bytes': size}
        if before.keys() != after.keys():
            return False
    return all(equivalent_value(value, after[key], changes) for key, value in before.items())


def unchanged_reading(folder, spec):
    """Check native content and prove every changed byte belongs to the storage conversion."""
    article = check_package(folder, spec['native_manifest_sha256'])
    history = safe_path(ROOT, spec['original_metadata']) if 'original_metadata' in spec else None
    def original_file(record):
        if history is not None and (history / record['path']).is_file():
            return checked(history, record)
        from .legacy_revision import find_record
        directory = safe_path(ROOT, spec['article_directory'])
        volume = ROOT.joinpath(*directory.relative_to(ROOT).parts[:3])
        return find_record(volume, record, directory.name)
    original = read(original_file(spec['original_manifest']))
    current = read(folder / 'manifest.json')
    before, after = unique_files(original), unique_files(current)
    if after.keys() != {name for name in before if Path(name).name != 'raw-ocr.zip'}:
        raise ValueError('Native conversion lost or added an artifact')
    changes = {}
    changed_names = []
    for name, row in after.items():
        old = before[name]
        if old == row:
            continue
        if Path(name).suffix not in {'.json', '.html'}:
            raise ValueError(f'Converted native payload differs: {name}')
        new_pin = row['sha256'], row['bytes']
        if changes.setdefault(old['sha256'], new_pin) != new_pin:
            raise ValueError('One historical object resolved to conflicting revisions')
        changed_names.append(name)
    for name in [*changed_names, 'manifest.json']:
        kind = Path(name)
        old_path = original_file(before[name] if name != 'manifest.json' else spec['original_manifest'])
        new_path = safe_path(folder, name)
        if kind.suffix == '.html':
            old_html = old_path.read_bytes()
            expected = re.sub(rb'<li><a download href="raw-ocr\.zip">raw-ocr\.zip</a> \([0-9,]+ bytes\)</li>',
                              b'', old_html)
            if new_path.read_bytes() != expected:
                raise ValueError(f'Native preview changed outside its retired ZIP link: {name}')
            continue
        old_value, new_value = read(old_path), read(new_path)
        if kind.name == 'manifest.json' and 'files' in old_value:
            old_value['files'] = [r for r in old_value['files'] if Path(r['path']).name != 'raw-ocr.zip']
        if kind.name == 'article.json':
            old_value['downloads'] = [r for r in old_value['downloads'] if r['path'] != 'raw-ocr.zip']
        if not equivalent_value(old_value, new_value, changes):
            raise ValueError(f'Native conversion changed original content or provenance: {name}')
    if spec['toc_entry_id'] != article['toc_entry_id'] or spec['issue_id'] != article['issue_id']:
        raise ValueError('Native conversion identity differs')
    return article


def checked_volume(recipe, output, *, compare_original=True):
    """Bind unchanged ledger, TOC, qualifications and article projections to the verified volume."""
    from .issue import inventory
    spec = read(recipe)
    old = read(checked(recipe.parent, spec['historical_manifest']))
    new = read(output / 'manifest.json')
    if new != {**old, 'files': inventory(output)}:
        raise ValueError('Native volume inventory, outcome counts or ledger identity differs')
    old_files = unique_files(old)
    old_index = read(checked(recipe.parent / 'metadata', old_files['issue.json']))
    selected = {r['article_id']:r['descriptor'] for r in spec['articles']}
    expected_paths = set()
    for name, record in old_files.items():
        if not name.startswith('articles/'):
            expected_paths.add(name)
            if name != 'issue.json' and pin(output, name) != record:
                raise ValueError(f'Historical volume evidence differs: {name}')
    for entry in old_index['articles']:
        article_id = entry['articleId']
        folder = safe_path(output, 'articles/' + article_id)
        descriptor = read(checked(ROOT, selected.pop(article_id)))
        name = (folder / 'manifest.json').relative_to(output).as_posix()
        if (entry['path'] != 'articles/' + article_id + '/article.json' or
                entry['manifest'] != old_files[name] or
                {**descriptor['original_manifest'], 'path': name} != old_files[name]):
            raise ValueError('Article descriptor belongs to another historical selection')
        if compare_original:
            package = unchanged_reading(folder, descriptor)
        else:
            package = check_package(folder, descriptor['native_manifest_sha256'])
        if package['id'] != article_id or package['toc_entry_id'] != entry['tocEntryId']:
            raise ValueError('Article identity differs from original volume index')
        entry['manifest'] = pin(output, name)
        expected_paths.add(name)
        expected_paths.update((folder / r['path']).relative_to(output).as_posix()
                              for r in read(folder / 'manifest.json')['files'])
    if (selected or old_index != read(output / 'issue.json') or
            expected_paths != unique_files(new).keys()):
        raise ValueError('Rebuilt volume differs from historical content or membership')
    return new
