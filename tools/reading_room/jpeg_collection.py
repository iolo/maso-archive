"""Add the selected native JPEG volumes to a local CD/PDF volunteer reader."""
import argparse
from collections import defaultdict
from errno import EXDEV
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from tools.pdf_restore.inventory import ROOT
from tools.pdf_restore.issue import inventory
from .export import digest, read, safe, write
from .rebuild import checked
from .scan import project

SELECTION = ROOT / 'metadata/catalog/reading-room-jpeg-volumes.json'


def share_file(src, dst):
    """Share immutable source exports locally, including after the cache is cleaned."""
    try:
        os.link(src, dst)
    except OSError as exc:
        if exc.errno != EXDEV:
            raise
        shutil.copyfile(src, dst)


def native_volume(spec):
    closeout = read(checked(ROOT, spec['closeout']))
    manifest = spec['manifest']
    receipt = closeout.get('native_manifest') or read(checked(ROOT, closeout['verification']))['manifest']
    if receipt != manifest:
        raise ValueError(f'JPEG closeout selection differs for {spec["issueId"]}')
    folder = safe(ROOT, manifest['path']).parent
    if not folder.exists():
        from tools.pdf_restore.page_issue import materialize
        from tools.pdf_restore.image_issue import build
        materialize(checked(ROOT, spec['selection']), ROOT / 'work/cache/page-crops')
        build(checked(ROOT, spec['recipe']), folder)
    expected = {r['path'] for r in read(checked(ROOT, manifest))['files']} | {'manifest.json'}
    if expected != {p.relative_to(folder).as_posix() for p in folder.rglob('*') if p.is_file()}:
        raise ValueError(f'JPEG native file inventory differs for {spec["issueId"]}')
    return folder


def index_pages(folder, prefix):
    """Expose every supplied face, page, alternative and supplementary reading."""
    native = read(folder / 'issue.json')
    accounting = read(folder / 'source-accounting.json')
    date = native['issue_id'].removeprefix('maso-')
    covers = read(folder / native['covers']['path'])
    assets = {f['source_index']: 'covers/' + f['asset']['path'] for f in covers['faces']}
    assets.update({s['source_index']: s['asset']['path'] for s in native['other_sources']})
    readings = defaultdict(list)
    for face in covers['faces']:
        texts = [r['text'] for r in face.get('observations', []) if r.get('text')]
        texts.extend(face.get('condition', []))
        if texts:
            readings[face['source_index']].append(dict(title=face['role'], text='\n\n'.join(texts)))
    for doc in [accounting.get('contents_transcription'), *accounting.get('unlisted_transcriptions', [])]:
        if not doc:
            continue
        for page in doc['pages']:
            index = page['source_index']
            texts = [r['text'] for r in doc['regions'] if r['source_index'] == index and r.get('text')]
            if page == doc['pages'][0]:
                if doc.get('listing'):
                    texts.append(doc['listing'])
                if doc.get('table'):
                    table = doc['table']
                    texts.extend(' | '.join(row) for row in [table['columns'], *table['rows']])
            readings[index].append(dict(title=doc.get('title', '차례'), text='\n\n'.join(texts)))
    result = []
    for record in accounting['records']:
        i = record['source_index']
        disposition = record.get('visual_disposition', {})
        if disposition.get('notes') and not readings[i]:
            readings[i].append(dict(title=disposition.get('observed_label') or record['classification'],
                                    text=disposition['notes']))
        path = f'{prefix}/{assets[i]}' if i in assets else f'jpeg-pages/{date}/{i}.jpg'
        result.append(dict(index=i, number=record.get('source_filename_number'), face=record.get('face'),
                           order=record.get('reading_order'), kind=record['classification'],
                           asset=path, readings=readings[i]))
    return dict(schemaVersion=3, pages=result, missing=accounting.get('missing_source_filename_numbers', []))


def prepare_native(spec, destination):
    origin = native_volume(spec)
    date = spec['issueId'].removeprefix('maso-')
    prefix = f'jpeg-volumes/{date}'
    shutil.copytree(origin, destination, copy_function=share_file)
    index = index_pages(destination, prefix)
    records = {r['source_index']: r for r in read(destination / 'source-accounting.json')['records']}
    for page in index['pages']:
        if page['asset'].startswith('jpeg-pages/'):
            original = checked(ROOT, records[page['index']]['source_image'])
            target = safe(destination.parents[1], page['asset'])
            target.parent.mkdir(parents=True, exist_ok=True)
            share_file(original, target)
    return index


def reader_id(native_id, shared):
    return 'scan-jpeg-' + native_id.removeprefix('scan-') if shared else native_id


def add_volume(data, spec, catalog, search, manifest):
    issue_id = spec['issueId']
    date = issue_id.removeprefix('maso-')
    prefix = f'jpeg-volumes/{date}'
    folder = data / 'source' / prefix
    pages = prepare_native(spec, folder)
    page_path = f'volume-pages/{date}.json'
    write(data, page_path, pages)
    issue = read(data / f'issues/{date}.json')
    media = read(data / f'media/{date}.json')
    native = read(folder / 'issue.json')
    if native['issue_id'] != issue_id:
        raise ValueError('Selected JPEG volume date differs')
    articles = {a['toc_entry_id']: a for a in native['articles']}
    shared = 'scanRestoration' in issue
    toc_search = {s['id']: s for s in search['items'] if s['kind'] == 'toc' and s['issueId'] == issue_id}
    ledger = read(folder / 'ledger.json')
    for toc, row in zip(issue['toc'], ledger['entries'], strict=True):
        key = toc['id']
        if (key, toc['title'], toc['parentId']) != (row['toc_entry_id'], row['title'], row['parent_id']):
            raise ValueError(f'Scan volume differs from the catalog at {key}')
        if not shared:
            toc['restorationKind'] = row['classification']
        if row['classification'] == 'contents-cross-reference':
            toc['jpegTargetId'] = row['target_toc_entry_id']
        if row['body_owner']:
            article = articles[key]
            package = read(safe(folder, article['path']))
            article_id = reader_id(article['article_id'], shared)
            directory = Path(article['path']).parent
            doc, paragraphs = project(package, toc, prefix=f'{prefix}/{directory}', reader_id=article_id)
            doc['scan']['packageSha256'] = digest(folder / article['path'])
            summary = doc['article']
            if (data / 'articles' / f'{article_id}.json').exists() or (data / 'source' / summary['paragraphsPath']).exists():
                raise ValueError(f'JPEG reader ID already exists: {article_id}')
            write(data / 'source', summary['paragraphsPath'], paragraphs)
            write(data, f'articles/{article_id}.json', doc)
            issue['articles'].append(summary)
            catalog['articles'].append(summary)
            media['items'].extend(doc['media'])
            manifest['scanInputs'].append(dict(articleId=article_id, manifestSha256=article['original_manifest']['sha256'],
                                               packagePath=doc['scan']['packagePath']))
            search['items'].append(dict(kind='article', id=article_id, issueId=issue_id, title=summary['title'],
                                        byline=summary['byline'], reference=summary['reference'], status=summary['status'],
                                        sourceKind='scan', availability=summary['availability'], verification=summary['verification']))
            toc['articleIds'].append(article_id)
            for k, v in dict(articles=1, texts=int(bool(summary['text'])), listings=len(doc['listings']), mediaRecords=len(doc['media'])).items():
                manifest['counts'][k] += v
        search_row = toc_search[key]
        search_row.update(articleIds=toc['articleIds'], status='linked' if toc['articleIds'] else toc['restorationKind'])
    issue.update(schemaVersion=3, jpegVolume=page_path)
    issue['issue'].update(articleCount=len(issue['articles']), textCount=sum(bool(a['text']) for a in issue['articles']))
    catalog['issues'] = [issue['issue'] if i['id'] == issue_id else i for i in catalog['issues']]
    write(data, f'issues/{date}.json', issue)
    write(data, f'media/{date}.json', media)
    print(f'{date}: {len(articles)} scan articles, {len(pages["pages"])} source images', flush=True)



def check_volumes(root, manifest, issues, articles):
    """Bind complete native inventories and every JPEG edition to the local reader."""
    files = {r['path']: r for r in manifest['files']}
    packages = {}
    dates = set()
    search = {s['id']: s for s in read(root / 'search.json')['items'] if s['kind'] == 'toc'}
    for spec in manifest['jpegVolumes']:
        issue_id = spec['issueId']
        if issue_id in dates or issue_id not in issues:
            raise ValueError('Duplicate or unknown JPEG volume')
        dates.add(issue_id)
        date = issue_id.removeprefix('maso-')
        prefix = f'jpeg-volumes/{date}'
        folder = root / 'source' / prefix
        native_manifest = folder / 'manifest.json'
        if digest(native_manifest) != spec['manifest']['sha256']:
            raise ValueError('JPEG native manifest differs from closeout')
        for record in read(native_manifest)['files']:
            name = f'source/{prefix}/{record["path"]}'
            if files.get(name) != dict(record, path=name):
                raise ValueError(f'Changed native JPEG volume input: {name}')
        native = read(folder / 'issue.json')
        issue = read(root / f'issues/{date}.json')
        if native['issue_id'] != issue_id or issue.get('jpegVolume') != f'volume-pages/{date}.json':
            raise ValueError('JPEG volume identity differs')
        pages = read(safe(root, issue['jpegVolume']))
        if pages != index_pages(folder, prefix):
            raise ValueError('JPEG page index differs from restored readings')
        records = read(folder / 'source-accounting.json')['records']
        for page, record in zip(pages['pages'], records, strict=True):
            path = 'source/' + page['asset']
            if files.get(path) != dict(record['source_image'], path=path):
                raise ValueError(f'JPEG full-page source differs: {path}')
        native_articles = {a['toc_entry_id']: a for a in native['articles']}
        volume_ids = set()
        shared = 'scanRestoration' in issue
        for toc, row in zip(issue['toc'], read(folder / 'ledger.json')['entries'], strict=True):
            key = toc['id']
            if key != row['toc_entry_id'] or toc['title'] != row['title'] or toc['parentId'] != row['parent_id']:
                raise ValueError('JPEG canonical TOC differs')
            if not shared and toc.get('restorationKind') != row['classification']:
                raise ValueError('JPEG TOC disposition differs')
            if toc.get('jpegTargetId') != row.get('target_toc_entry_id'):
                raise ValueError('JPEG contents cross-reference differs')
            expected_links = []
            if row['body_owner']:
                a = native_articles[key]
                article_id = reader_id(a['article_id'], shared)
                summary = articles[article_id]
                package_path = f'{prefix}/{a["path"]}'
                package = read(safe(root / 'source', package_path))
                if (package['id'] != a['article_id'] or package['toc_entry_id'] != key or
                    package['source']['kind'] != 'jpeg-set' or summary['referencePath'] != package_path or
                    row['availability'] != summary['availability'] or row['verification'] != summary['verification']):
                    raise ValueError('JPEG article differs from its selected package')
                volume_ids.add(article_id)
                expected_links.append(article_id)
                packages[article_id] = package_path
            jpeg_links = [a for a in toc['articleIds'] if articles[a].get('scanSourceKind') == 'jpeg-set']
            if jpeg_links != expected_links or search[key]['articleIds'] != toc['articleIds']:
                raise ValueError('JPEG article navigation differs')
        if volume_ids != {a['article_id'] for a in issue['articles'] if a.get('scanSourceKind') == 'jpeg-set'} or len(volume_ids) != len(native_articles):
            raise ValueError('JPEG volume article coverage differs')
    if set(packages) != {a for a, s in articles.items() if s.get('scanSourceKind') == 'jpeg-set'}:
        raise ValueError('JPEG collection coverage differs')
    return packages

def export(base, output, selection=SELECTION, inputs=ROOT / 'metadata/catalog/reading-room-volunteer.json'):
    from .check import check
    base, output = base.resolve(), output.resolve()
    if output.exists() or base.is_relative_to(output) or output.is_relative_to(base):
        raise ValueError('Choose a fresh reader directory outside the CD/PDF baseline')
    if read(base / 'volunteer-inputs.json') != read(inputs):
        raise ValueError('CD/PDF reader selection differs from the current collection')
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent, prefix='.volunteer-') as tmp:
        data = Path(tmp) / 'data'
        # Share only the immutable source tree. All mutable catalogs are private copies.
        shutil.copytree(base, data, ignore=lambda folder, names: {'source'} if Path(folder) == base else set())
        shutil.copytree(base / 'source', data / 'source', copy_function=share_file)
        catalog, search, manifest = (read(data / name) for name in ('catalog.json', 'search.json', 'manifest.json'))
        specs = read(selection)
        manifest['jpegVolumes'] = specs
        for spec in specs:
            add_volume(data, spec, catalog, search, manifest)
        write(data, 'catalog.json', catalog)
        write(data, 'search.json', search)
        manifest['files'] = inventory(data)
        write(data, 'manifest.json', manifest)
        del manifest, catalog, search
        print('Checking combined volunteer reader', flush=True)
        counts = check(data, require_thumbnails=True)
        data.rename(output)
    return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--inputs', type=Path, default=ROOT / 'metadata/catalog/reading-room-volunteer.json')
    args = parser.parse_args()
    print(export(args.base, args.output, inputs=args.inputs))
