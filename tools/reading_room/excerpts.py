"""Build a public excerpt edition from a verified reading-room data export.

The output is a NEW site directory, not a data directory. Refuse reuse so stale
full text or old frontend assets cannot survive a rebuild.
"""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import tempfile

from PIL import Image

from .export import ROOT, digest, read, safe, text_for, write

POLICY = {'kind': 'reading-room-excerpt', 'maxParagraphs': 3, 'maxCharacters': 1000}
SHELF_BOUNDS = (160, 224)
ARTICLE_KEYS = ('reference', 'article_id', 'issue_id', 'title', 'byline', 'page',
                'status', 'disc', 'nativeReference', 'sourceKind', 'scanSourceKind')
ISSUE_KEYS = ('id', 'year', 'month', 'label', 'articleCount', 'textCount',
              'tocCount', 'disc', 'nativeGroup')
TOC_KEYS = ('id', 'parentId', 'depth', 'title', 'byline', 'page', 'kind', 'articleIds')
SEARCH_KEYS = ('kind', 'id', 'issueId', 'title', 'byline', 'articleIds', 'reference', 'status', 'sourceKind')


def pick(row, keys):
    return {key: row[key] for key in keys if key in row}


def shelf_covers(source, data, manifest, inventory):
    """Reduce the full reader's verified, date-assigned cover derivatives."""
    by_issue = {}
    if manifest.get('coverPolicy') != 'thumbnail-v1':
        return by_issue
    for record in manifest['coverInputs']:
        name = record['path']
        if not re.fullmatch(r'covers/[0-9]{4}-[0-9a-f]{24}-thumb\.jpg', name):
            raise ValueError(f'Unexpected cover input: {name}')
        path = safe(source, name)
        if inventory[name]['sha256'] != record['sha256'] or digest(path) != record['sha256']:
            raise ValueError(f'Cover input differs: {name}')
        with Image.open(path) as image:
            if (image.format != 'JPEG' or image.mode != 'RGB' or image.size != (record['width'], record['height'])
                    or image.width > 480 or image.height > 640):
                raise ValueError(f'Expected a reader thumbnail: {name}')
            image.thumbnail(SHELF_BOUNDS, Image.Resampling.LANCZOS)
            clean = Image.new('RGB', image.size)
            clean.paste(image)
            buffer = BytesIO()
            clean.save(buffer, format='JPEG', quality=78, optimize=True)
        encoded = buffer.getvalue()
        sha = hashlib.sha256(encoded).hexdigest()
        public = dict(path=f'covers/{sha}.jpg', width=clean.width, height=clean.height, sha256=sha)
        target = data / public['path']
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(encoded)
        for issue_id in record['issueIds']:
            if issue_id in by_issue:
                raise ValueError(f'Duplicate cover assignment: {issue_id}')
            by_issue[issue_id] = (pick(record, ('path', 'width', 'height', 'sha256')), public)
    return by_issue


def excerpt(blocks, title='', byline=None):
    """Count Unicode code points, including one newline per emitted paragraph."""
    candidates = []
    for block in blocks:
        if block['type'] not in ('paragraph', 'unresolved') or block.get('preformatted'):
            continue
        for paragraph in block['paragraphs']:
            text = ''.join(r['text'] for r in paragraph['runs'] if r['type'] == 'text').strip()
            # Scan restorations can store several printed paragraphs in one run.
            for part in re.split(r'\n[ \t\r]*\n', text):
                part = part.strip()
                if part and part not in (title.strip(), (byline or '').strip()):
                    candidates.append(part)
    selected, remaining = [], POLICY['maxCharacters']
    for text in candidates[:POLICY['maxParagraphs']]:
        budget = remaining - 1  # Include the rendered trailing paragraph break.
        if budget <= 0:
            break
        clipped = len(text) > budget
        shown = text[:budget]
        if clipped:
            ends = [m.end() for m in re.finditer(r'[.!?。！？](?=\s|$)', shown)]
            if ends and ends[-1] >= budget // 2:
                shown = shown[:ends[-1]]
        shown = shown.rstrip()
        if shown:
            selected.append(shown)
            remaining -= len(shown) + 1
        if clipped:
            break
    truncated = selected != candidates
    result = [{'id': f'excerpt-{i}', 'type': 'paragraph', 'preformatted': False,
               'paragraphs': [{'id': f'excerpt-p{i}', 'terminated': True,
                               'runs': [{'type': 'text', 'text': text}]}]}
              for i, text in enumerate(selected, 1)]
    return result, {'characters': len(text_for(result)), 'paragraphs': len(result),
                    'truncated': truncated}


def export_excerpts(source, output):
    source, output = Path(source).resolve(), Path(output).resolve()
    if output.is_relative_to(source) or source.is_relative_to(output):
        raise ValueError('Output must not overlap the private input')
    if output.exists():
        raise ValueError('Use a new output directory; existing sites are never reused')
    manifest = read(source / 'manifest.json')
    if manifest.get('kind') != 'reading-room-static':
        raise ValueError('Expected a completed private reading-room export')
    inventory = {row['path']: row for row in manifest['files']}

    def checked(name):
        path = safe(source, name)
        row = inventory.get(name)
        if not row or path.stat().st_size != row['bytes'] or digest(path) != row['sha256']:
            raise ValueError(f'Input differs from its manifest: {name}')
        return read(path)

    catalog = checked('catalog.json')
    if catalog['schemaVersion'] not in (1, 2, 3):
        raise ValueError('Unsupported input version')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.excerpts-', dir=output.parent) as temp:
        stage = Path(temp) / 'site'
        data = stage / 'data'
        articles = []
        for original in catalog['articles']:
            doc = checked(f"articles/{original['reference']}.json")
            if doc['article'] != original:
                raise ValueError('Article and catalog differ')
            blocks, info = excerpt(doc['blocks'] if original['text'] else [],
                                   original['title'], original.get('byline'))
            article = {**pick(original, ARTICLE_KEYS), 'path': '', 'text': None,
                       'text_sha256': None, 'paragraphs': info['paragraphs'],
                       'listings': 0, 'image_occurrences': 0, 'resources': []}
            articles.append(article)
            write(data, f"articles/{article['reference']}.json",
                  {'schemaVersion': 2, 'article': article, 'blocks': blocks,
                   'excerpt': info, 'listings': [], 'details': '', 'media': []})
        issues = []
        covers = shelf_covers(source, data, manifest, inventory)
        for original in catalog['issues']:
            date = original['id'].removeprefix('maso-')
            doc = checked(f'issues/{date}.json')
            if doc['issue'] != original:
                raise ValueError('Issue and catalog differ')
            members = [a for a in articles if a['issue_id'] == original['id']]
            toc = [pick(row, TOC_KEYS) for row in doc['toc']]
            source_cover, public_cover = covers.get(original['id'], (None, None))
            if manifest.get('coverPolicy') == 'thumbnail-v1' and source_cover != original.get('cover'):
                raise ValueError(f'Cover assignment differs for {date}')
            issue = {**pick(original, ISSUE_KEYS), 'cover': public_cover,
                     'articleCount': len(members), 'textCount': sum(a['paragraphs'] > 0 for a in members),
                     'tocCount': len(toc)}
            issues.append(issue)
            write(data, f'issues/{date}.json', {'schemaVersion': 2, 'issue': issue,
                                              'articles': members, 'toc': toc})
            write(data, f'media/{date}.json', {'schemaVersion': 2, 'issueId': issue['id'], 'items': []})
        write(data, 'catalog.json', {'schemaVersion': 2, 'publication': POLICY,
                                    'issues': issues, 'articles': articles})
        write(data, 'search.json', {'schemaVersion': 2, 'items': [pick(row, SEARCH_KEYS)
                                   for row in checked('search.json')['items']]})
        result = {'schemaVersion': 2, 'kind': POLICY['kind'], 'policy': POLICY,
                  'counts': {'issues': len(issues), 'articles': len(articles),
                             'excerpts': sum(a['paragraphs'] > 0 for a in articles)},
                  'files': [{'path': p.relative_to(data).as_posix(), 'bytes': p.stat().st_size,
                             'sha256': digest(p)} for p in sorted(data.rglob('*')) if p.is_file()]}
        write(data, 'manifest.json', result)
        check_excerpts(stage)
        stage.rename(output)
    return result['counts']


def check_excerpts(site):
    """Verify limits, the exact data inventory, and absence of source payloads."""
    site = Path(site)
    data = site / 'data'
    manifest = read(data / 'manifest.json')
    if manifest['kind'] != POLICY['kind'] or manifest['policy'] != POLICY:
        raise ValueError('Not a public excerpt snapshot')
    expected = {row['path'] for row in manifest['files']} | {'manifest.json'}
    actual = {p.relative_to(data).as_posix() for p in data.rglob('*') if p.is_file()}
    if actual != expected:
        raise ValueError('Unexpected or missing data files')
    for row in manifest['files']:
        path = safe(data, row['path'])
        if path.stat().st_size != row['bytes'] or digest(path) != row['sha256']:
            raise ValueError(f'Changed excerpt data: {row["path"]}')
    catalog = read(data / 'catalog.json')
    if set(catalog) != {'schemaVersion', 'publication', 'issues', 'articles'} or catalog['publication'] != POLICY:
        raise ValueError('Unexpected catalog payload')
    allowed = {'catalog.json', 'search.json', 'manifest.json'}
    article_ids = {a['article_id'] for a in catalog['articles']}
    issue_ids = {i['id'] for i in catalog['issues']}
    search = read(data / 'search.json')
    if set(search) != {'schemaVersion', 'items'} or any(set(row) - set(SEARCH_KEYS) for row in search['items']):
        raise ValueError('Unexpected search payload')
    for issue in catalog['issues']:
        date = issue['id'].removeprefix('maso-')
        allowed.update((f'issues/{date}.json', f'media/{date}.json'))
        doc = read(safe(data, f'issues/{date}.json'))
        cover = issue['cover']
        if cover is not None:
            if (set(cover) != {'path', 'width', 'height', 'sha256'} or not re.fullmatch('[0-9a-f]{64}', cover['sha256'])
                    or cover['path'] != f"covers/{cover['sha256']}.jpg"):
                raise ValueError('Unexpected bookshelf cover')
            path = safe(data, cover['path'])
            if digest(path) != cover['sha256']:
                raise ValueError('Bookshelf cover checksum differs')
            with Image.open(path) as image:
                image.load()
                if (image.format != 'JPEG' or image.mode != 'RGB'
                        or image.width > SHELF_BOUNDS[0] or image.height > SHELF_BOUNDS[1]
                        or image.size != (cover['width'], cover['height'])
                        or set(image.info) - {'jfif', 'jfif_version', 'jfif_unit', 'jfif_density'}):
                    raise ValueError('Unexpected bookshelf image size, format or metadata')
            allowed.add(cover['path'])
        if (set(issue) - (set(ISSUE_KEYS) | {'cover'})
                or set(doc) != {'schemaVersion', 'issue', 'articles', 'toc'}
                or doc['issue'] != issue
                or doc['articles'] != [a for a in catalog['articles'] if a['issue_id'] == issue['id']]
                or any(set(row) - set(TOC_KEYS) or set(row['articleIds']) - article_ids for row in doc['toc'])):
            raise ValueError('Unexpected issue payload or broken article links')
        if read(safe(data, f'media/{date}.json')) != {'schemaVersion': 2, 'issueId': issue['id'], 'items': []}:
            raise ValueError('Media is not included in this snapshot')
    for article in catalog['articles']:
        name = f"articles/{article['reference']}.json"
        allowed.add(name)
        doc = read(safe(data, name))
        if (set(article) - (set(ARTICLE_KEYS) | {'path', 'text', 'text_sha256', 'paragraphs', 'listings', 'image_occurrences', 'resources'})
                or article['issue_id'] not in issue_ids or doc['article'] != article
                or set(doc) != {'schemaVersion', 'article', 'blocks', 'excerpt', 'listings', 'details', 'media'}):
            raise ValueError(f'Unexpected article payload: {name}')
        for block in doc['blocks']:
            if set(block) != {'id', 'type', 'preformatted', 'paragraphs'} or block['type'] != 'paragraph' or block['preformatted']:
                raise ValueError('Only plain body paragraphs are allowed')
            for paragraph in block['paragraphs']:
                if (set(paragraph) != {'id', 'terminated', 'runs'} or paragraph['terminated'] is not True
                        or any(set(run) != {'type', 'text'} or run['type'] != 'text' for run in paragraph['runs'])):
                    raise ValueError('Only literal excerpt text is allowed')
        text = text_for(doc['blocks'])
        count = sum(len(b['paragraphs']) for b in doc['blocks'])
        if (len(text) > POLICY['maxCharacters'] or count > POLICY['maxParagraphs']
                or re.search(r'\n[ \t\r]*\n', text)
                or set(doc['excerpt']) != {'characters', 'paragraphs', 'truncated'}
                or doc['excerpt']['characters'] != len(text) or doc['excerpt']['paragraphs'] != count):
            raise ValueError(f'Excerpt exceeds limits or counts differ: {name}')
        if (article['text'] or article['path'] or article['resources'] or doc['listings']
                or doc['media'] or doc['details'] or doc.get('attachments') or doc.get('relatedSources')):
            raise ValueError(f'Private payload present: {name}')
    if actual != allowed:
        raise ValueError('Unexpected public excerpt files')
    for path in site.rglob('*'):
        if path.is_symlink():
            raise ValueError('Symlinks are not allowed in a snapshot')
        if not path.is_file() or path.is_relative_to(data):
            continue
        relative = path.relative_to(site).as_posix()
        if relative == 'index.html':
            continue
        if len(path.relative_to(site).parts) == 2 and relative.startswith('assets/') and path.suffix in ('.js', '.css'):
            continue
        raise ValueError(f'Unexpected site asset: {relative}')
    return manifest['counts']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=ROOT / 'dist/reading-room-volunteer/data')
    parser.add_argument('--output', type=Path, default=ROOT / 'dist/reading-room-excerpt')
    parser.add_argument('--check', action='store_true', help='Check an exported/built site without changing it')
    args = parser.parse_args()
    print(json.dumps(check_excerpts(args.output) if args.check else export_excerpts(args.source, args.output)))


if __name__ == '__main__':
    main()
