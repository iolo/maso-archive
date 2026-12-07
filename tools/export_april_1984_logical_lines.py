"""Generate the April 1984 logical-listing pass from preserved article inputs."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'metadata/catalog/scan-restoration/1984-04'
ARTICLES = ROOT / 'archive/scans/1984-04/restoration/whole-issue/articles'
OUTPUT = ROOT / 'work/logical-lines/1984-04'


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def checked_input(pin):
    path = ROOT / pin['path']
    if hashlib.sha256(path.read_bytes()).hexdigest() != pin['sha256']:
        raise ValueError(f'Changed source: {path}')
    return read(path)


def apply_boundaries(text, decisions):
    for decision in decisions:
        old = decision['match']
        if text.count(old) != 1:
            raise ValueError(f'Boundary evidence changed: {old!r}')
        if decision['decision'] == 'Join':
            text = text.replace(old, decision['replacement'])
        elif decision['decision'] not in ('Keep', 'Uncertain'):
            raise ValueError('Unknown decision')
    return text


def logical_text(items, unit):
    text = '\n'.join(item['text'].removesuffix('\n') for item in items)
    for annotation in unit.get('annotation_suffixes', []):
        suffix, count = ((annotation, 1) if isinstance(annotation, str) else
                         (annotation['suffix'], annotation['count']))
        marker = suffix + '\n'
        framed = text + '\n'
        if not suffix or '\n' in suffix or count < 1 or framed.count(marker) != count:
            raise ValueError(f'Annotation evidence changed: {suffix!r}')
        text = framed.replace(marker, '\n').removesuffix('\n')
    text = apply_boundaries(text, unit.get('boundaries', []))
    for block in unit.get('omit_blocks', []):
        framed = '\n' + text + '\n'
        target = '\n' + '\n'.join(block) + '\n'
        if not block or framed.count(target) != 1:
            raise ValueError(f'Printed block missing or ambiguous: {block!r}')
        text = framed.replace(target, '\n')[1:-1]
    rows = text.split('\n')
    for console_row in unit.get('omit_rows', []):
        if rows.count(console_row) != 1:
            raise ValueError(f'Console evidence changed: {console_row!r}')
        rows.remove(console_row)
    return '\n'.join(rows).removesuffix('\n') + '\n'


def build(output=OUTPUT, reader=None):
    plan = read(CATALOG / 'logical-lines.json')
    inventory = read(CATALOG / 'inventory.json')
    articles = plan['articles']
    if set(articles) != {p.name for p in ARTICLES.iterdir() if p.is_dir()} or len(articles) != inventory['article_candidates']:
        raise ValueError('Incomplete article inventory')
    report = []
    for key, units in articles.items():
        catalog = read(CATALOG / f'{key}.json')
        mapping = checked_input(catalog['map'])
        regions = {r['id']: r for r in mapping['regions']}
        allocated = [rid for unit in units if 'prose_item' not in unit for rid in unit['regions']]
        if sorted(allocated) != sorted(r for r in regions if regions[r]['kind'] == 'code'):
            raise ValueError(f'{key}: incomplete or duplicate region allocation')
        if not units:
            continue
        reading = checked_input(catalog['reading'])
        code = [item for item in reading['items'] if item['kind'] == 'code']
        used = []
        pages = {p['source_index']: p['image']['path'] for p in mapping['pages']}
        for unit in units:
            ids = unit['regions']
            if 'prose_item' in unit:
                items = [i for i in reading['items'] if i['id'] == unit['prose_item'] and i['kind'] == 'prose']
            else:
                items = [i for i in code if i['region_ids'][0] in ids]
                used.extend(i['id'] for i in items)
            if list(dict.fromkeys(r for i in items for r in i['region_ids'])) != ids:
                raise ValueError(f'{key}: reader and source regions differ: {ids}')
            text = logical_text(items, unit)
            filename = f"{key}/{unit.get('prose_item', ids[0])}.{unit['format']}"
            path = output / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())
            if reader is not None:
                reader.setdefault(mapping['id'], []).append(dict(
                    blocks=[item['id'] for item in items], file=path.name, text=text, row=1))
            report.append(dict(file=filename, article=mapping['title'], regions=ids,
                               pages=list(dict.fromkeys(pages[regions[r]['source_index']] for r in ids)),
                               lines=len(text.splitlines()), sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                               uncertainties=reading.get('uncertainties', [])))
        if used != [i['id'] for i in code]:
            raise ValueError(f'{key}: incomplete or reordered reader items')
    (output / 'index.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    links = ['# April 1984 logical listings', '',
             'Generated from the reviewed article regions. The volume index records source pages and article uncertainties.', '',
             '[Volume index](index.json)', '']
    for entry in report:
        links.append(f"- {entry['article']} · [{entry['file']}]({entry['file']})")
    (output / 'README.md').write_text('\n'.join(links) + '\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    print(f'Exported {len(build())} April 1984 listing and companion text files to {OUTPUT}')
