"""Inventory paper-source listing coverage from article maps and PDF group indexes."""
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile
import json

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_bytes())


def inventory():
    for medium in ('scans', 'pdf'):
        for volume in sorted((ROOT / 'archive' / medium).glob('[0-9]*')):
            articles = volume / 'restoration/whole-issue/articles'
            plan = ROOT / f'metadata/catalog/logical-lines/{volume.name}.json'
            selected = read(plan)['articles'] if medium == 'pdf' and plan.exists() else {}
            for mapping in sorted(articles.glob('*/map.json')):
                key = mapping.parent.name
                source = read(mapping)
                code_regions = [r['id'] for r in source['regions'] if r['kind'] == 'code']
                groups = {}
                outside = []
                panels = []
                if medium == 'pdf':
                    a = read(mapping.with_name('article.json'))
                    d = read(mapping.with_name('corrections.json'))
                    for path in [mapping.with_name('corrections.json'),
                                 *sorted(mapping.parent.glob('segments/*/corrections.json'))]:
                        records = d if path.parent == mapping.parent else read(path)
                        for panel in records.get('source_listing_panels', []):
                            panels.append(dict(index=str(path.relative_to(mapping.parent)),
                                               region=panel['region_id'], sha256=panel['scan']['sha256']))
                    owners = set()
                    for g in d.get('listing_groups', []):
                        name = g.get('listing_id') or g.get('id') or g['group_id']
                        owners.update(g.get('block_ids', []))
                        region_ids = set(g.get('region_ids', []))
                        if region_ids:
                            owners.update(b['id'] for b in a['blocks'] if b.get('region_ids')
                                          and set(b['region_ids']).issubset(region_ids))
                        groups[name] = 'selected' if name in selected.get(key, {}) else 'pending'
                    outside = [b['id'] for b in a['blocks'] if b['kind'] == 'code' and b['id'] not in owners]
                yield dict(medium=medium, volume=volume.name, article=key, map=str(mapping.relative_to(ROOT)),
                           code_regions=code_regions, pdf_groups=groups, source_listing_panels=panels, code_blocks_without_direct_group_link=outside)


if __name__ == '__main__':
    output = ROOT / 'work/logical-lines/collection-inventory.jsonl'
    output.parent.mkdir(parents=True, exist_ok=True)
    counts = Counter()
    with NamedTemporaryFile('w', encoding='utf-8', dir=output.parent, delete=False) as stream:
        for entry in inventory():
            stream.write(json.dumps(entry, ensure_ascii=False) + '\n')
            counts[entry['medium']] += 1
    Path(stream.name).replace(output)
    print(dict(counts))
