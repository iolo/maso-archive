"""Project the paper listing index into the full volunteer reading room."""
import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from tools.source_listing_index import ROOT


@lru_cache(maxsize=32)
def read(path):
    return json.loads(Path(path).read_bytes())


def publish(path, value, check):
    if check:
        if read(path) != value:
            raise ValueError(f"Packaged listing data differs from archive projection: {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    temp.replace(path)


def uncertain(value):
    if isinstance(value, dict):
        if value.get('decision') == 'Uncertain':
            yield value['reason']
        for child in value.values():
            yield from uncertain(child)
    elif isinstance(value, list):
        for child in value:
            yield from uncertain(child)


def text_form(filename, role, text, notes):
    return dict(filename=filename, role=role, text=text, notes=list(dict.fromkeys(notes)),
                sha256=hashlib.sha256(text.encode()).hexdigest())


def project_form(entry, witness, form):
    review = Path(witness['review_record'])
    april = review.name == 'logical-lines.json'
    volume = entry['volume'] if april else review.stem
    recipe = read(ROOT / review)['articles'][entry['article']]
    if april:
        spec, = [unit for unit in recipe if unit.get('prose_item', unit['regions'][0]) == form['recipe_id']]
    else:
        spec = recipe[form['recipe_id']]
    path = ROOT / 'work/logical-lines' / volume / entry['article'] / form['filename']
    text = path.read_bytes().decode()
    notes = list(form.get('notes', [])) + list(uncertain(spec))
    if 'export_items' in form:
        items = {i['id']: i['text'] for i in read(ROOT / form['reading'])['items'] if i['id'] in form['items']}
        section = '\n'.join(items[k].removesuffix('\n') for k in form['items']).rstrip('\n') + '\n'
        if text.count(section) != 1:
            raise ValueError(f"Cannot locate reviewed section of {path}: {entry['key']}")
        return text_form(entry['id'] + path.suffix, form['role'], section, notes)
    return text_form(form['filename'], form['role'], text, notes)


def register_files(data, paths, check):
    """Extend the immutable file inventory without rereading unrelated media."""
    manifest_path = data / 'manifest.json'
    manifest = json.loads(manifest_path.read_bytes())
    previous = {row['path']: row for row in manifest['files'] if row['path'].startswith('source-listings/')}
    pins = {}
    for path in paths:
        content = path.read_bytes()
        name = path.relative_to(data).as_posix()
        pins[name] = dict(path=name, bytes=len(content), sha256=hashlib.sha256(content).hexdigest())
    if check:
        if previous != pins:
            raise ValueError('Source listing file inventory differs')
        return
    for name in previous.keys() - pins.keys():
        # Only remove obsolete files previously registered by this projection.
        path = (data / name).resolve()
        if not path.is_relative_to(data / 'source-listings'):
            raise ValueError(f'Invalid source listing path: {name}')
        path.unlink(missing_ok=True)
    records = [row for row in manifest['files'] if row['path'] not in previous]
    manifest['files'] = sorted(records + list(pins.values()), key=lambda row: row['path'])
    publish(manifest_path, manifest, False)


def project(data, check=False):
    entries = read(ROOT / 'work/source-listing-index/index.json')
    catalog = read(data / 'catalog.json')
    if catalog.get('publication'):
        raise ValueError('The volunteer projection requires the full reading room')
    articles = {a['article_id']: a for a in catalog['articles'] if a.get('sourceKind') == 'scan'}
    output = data / 'source-listings'
    groups = defaultdict(list)
    routes = {}
    summaries = []
    full_collection = bool(read(data / 'manifest.json').get('jpegVolumes'))
    for entry in entries:
        group = entry['key'].rsplit('/', 1)[0]
        primary = f"scan-maso-{entry['volume']}-toc-{entry['article']}"
        names = list(entry['printed_filenames'])
        witnesses = []
        for w in entry['witnesses']:
            jpeg = primary.replace('scan-', 'scan-jpeg-', 1)
            route = jpeg if w['medium'] == 'scans' and jpeg in articles else primary
            article = articles.get(route)
            jpeg_witness = w['medium'] == 'scans'
            if not article or jpeg_witness != (article.get('scanSourceKind') == 'jpeg-set'):
                if full_collection:
                    raise ValueError(f"Missing paper witness for {entry['key']}: {route}")
                continue
            doc = read(data / 'articles' / (article['reference'] + '.json'))
            scan = doc['scan']
            native_regions = {r['id'] for r in scan['regions']}
            if routes.setdefault(route, group) != group:
                raise ValueError(f'Article route collision: {route}')
            forms = [project_form(entry, w, f) for f in w['forms']]
            excerpt = w.get('archived_text')
            if excerpt:
                item, = [i for i in read(ROOT / excerpt['reading'])['items'] if i['id'] == excerpt['item']]
                source = item[excerpt['field']]
                spans = excerpt.get('character_ranges') or [excerpt['character_range']]
                text = '\n'.join(source[start:end] for start, end in spans)
                forms.append(text_form(entry['id'] + '.txt', 'restored excerpt', text, []))
            regions = w['regions']
            if any(r['region'] not in native_regions for r in regions):
                raise ValueError(f"Missing reader region for {entry['key']} in {route}")
            witnesses.append(dict(medium=w['medium'], route=route, package=w['package'], regions=regions,
                                  availability=w['availability'], forms=forms))
            names.extend(f['filename'] for f in w['forms'])
            names.extend(f['filename'] for f in forms)
        if not witnesses:
            continue
        summary = dict(key=entry['key'], label=entry['label'] or entry['id'], title=entry['witnesses'][0]['article_title'],
                       route=witnesses[0]['route'], filenames=list(dict.fromkeys(names)))
        summaries.append(summary)
        groups[group].append(dict(summary, witnesses=witnesses, kind=entry['kind'], language=entry['language'],
                                  printedNames=entry['printed_filenames'], machine=entry['machine'],
                                  notes=[entry[k] for k in ('witness_note', 'open_identity_question') if entry.get(k)]))
    for group, listings in groups.items():
        publish(output / (group + '.json'), dict(schemaVersion=1, listings=listings), check)
    publish(output / 'index.json', dict(schemaVersion=1, listings=summaries), check)
    publish(output / 'routes.json', routes, check)
    files = [output / (group + '.json') for group in groups]
    register_files(data, files + [output / 'index.json', output / 'routes.json'], check)
    print(f'{"Checked" if check else "Projected"} {len(summaries)} paper listings in {len(groups)} articles')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    project(args.data.resolve(), args.check)
