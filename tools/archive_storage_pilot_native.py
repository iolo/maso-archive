"""Materialize the December pilot's two native JPEG articles from a pinned store."""
import argparse
from collections import defaultdict
from pathlib import Path
import shutil
import tempfile

from tools.archive_storage_pilot import ARTICLES, read, restore
from tools.pdf_restore.build import check_export, copy_pin
from tools.pdf_restore.inventory import pin, write_json


def reading_blocks(reading):
    title = reading['title_region']
    rows = [('title', 'title', reading['source_title'], [title])]
    fragments = defaultdict(list)
    fragments[title].append(reading['source_title'])
    if 'paragraphs' in reading:
        join = reading['cross_column_join']
        for number, paragraph in enumerate(reading['paragraphs'], 1):
            text, regions = paragraph['text'], paragraph['regions']
            rows.append((f'paragraph-{number}', 'prose', text, regions))
            if number == join['paragraph']:
                boundary = join['left_end'] + join['right_start']
                if len(regions) != 2 or text.count(boundary) != 1:
                    raise ValueError('Cross-column join differs from the reviewed reading')
                offset = text.index(boundary) + len(join['left_end'])
                fragments[regions[0]].append(text[:offset])
                fragments[regions[1]].append(text[offset:])
            else:
                region, = regions
                fragments[region].append(text)
    else:
        for column in reading['columns']:
            region = column['region']
            for number, row in enumerate(column['rows'], 1):
                text = row['advertiser'] + '\t' + row['printed_reference']
                rows.append((f'{region}-row-{number}', 'prose', text, [region]))
                fragments[region].append(text)
    blocks = [dict(id=id_, kind=kind, text=text, region_ids=regions, uncertainties=[],
                   correction_evidence=[f'corrections.json#{region}' for region in regions])
              for id_, kind, text, regions in rows]
    return blocks, fragments


def materialize_article(source, output, manifest_sha256):
    output.mkdir()
    package = read(source / 'map.json')
    reading = read(source / 'reading.json')
    observations = read(source / 'observations/results.json')
    blocks, fragments = reading_blocks(reading)
    package['blocks'] = blocks
    package['content_order'] = [dict(type='block', id=b['id']) for b in blocks]
    package['region_assets'] = []
    raw_texts = {}
    for row in observations['results']:
        region, = row['region_ids']
        result = dict(region_ids=[region])
        for key in ('text', 'positions', 'settings'):
            record = row[key]
            result[key] = copy_pin(source / 'observations', output, record, 'ocr/' + record['path'])
        package['raw_ocr'].append(result)
        raw_texts[region] = result['text']
    records = []
    for region in package['regions']:
        id_ = region['id']
        relative = f'ocr/{id_}.png'
        shutil.copyfile(source / 'views' / (id_ + '.png'), output / relative)
        scan = pin(output, relative)
        package['region_assets'].append(dict(region_id=id_, asset=scan))
        if region['kind'] == 'figure':
            if reading['figure']['region'] != id_:
                raise ValueError('Figure ownership differs from the reading')
            package['figures'].append(dict(id='rose', region_ids=[id_], asset=scan, caption=None))
            package['content_order'].insert(1, dict(type='figure', id='rose'))
        separator = '\n' if 'columns' in reading else '\n\n'
        records.append(dict(id=id_, scan=scan, raw_ocr=raw_texts.get(id_),
                            corrected_text=separator.join(fragments[id_]) if id_ in fragments else None,
                            review_status='source-compared', review_note=reading['review']))

    for name in ('map.json', 'source-selection.json', 'recipes.json'):
        shutil.copyfile(source / name, output / name)
    copy_pin(source.parent, output, observations['runtime'], 'runtime.json')
    corrections = dict(article_id=package['id'], map=pin(output, 'map.json'), blocks=blocks,
                       records=records, source_reading=reading)
    write_json(output / 'corrections.json', corrections)
    package['corrections'] = [pin(output, 'corrections.json')]
    write_json(output / 'provenance.json', dict(profile='december-1983-native-pilot-v1',
               store_manifest_sha256=manifest_sha256, source_selection=pin(output, 'source-selection.json'),
               recipes=pin(output, 'recipes.json'), map=pin(output, 'map.json'),
               runtime=pin(output, 'runtime.json'), corrections=package['corrections'][0]))
    package['review_records'] = [pin(output, 'provenance.json')]
    package['availability'] = 'readable'
    package['verification'] = dict(status='sample-reviewed', reviewed_region_ids=[r['id'] for r in records],
                                   evidence=[reading['review']], uncertainties=['Independent human proofreading is pending.'])
    texts = {b['id']: b['text'] for b in blocks}
    parts = [texts[item['id']] if item['type'] == 'block' else f'[그림 {item["id"]}: 스캔 이미지 참조]'
             for item in package['content_order']]
    (output / 'article.txt').write_text('\n\n'.join(parts) + '\n', encoding='utf-8')
    package['downloads'] = [pin(output, 'article.txt')]
    write_json(output / 'article.json', package)
    files = [pin(output, p.relative_to(output).as_posix()) for p in sorted(output.rglob('*')) if p.is_file()]
    write_json(output / 'manifest.json', dict(article_id=package['id'], availability=package['availability'],
               verification=package['verification']['status'], mapped_regions=len(records),
               represented_regions=len({r for b in blocks + package['figures'] for r in b['region_ids']}), files=files))
    check_export(output)


def export(store, output, manifest_sha256):
    store, output = store.resolve(), output.absolute()
    if output.exists() or output.is_symlink() or output.resolve().is_relative_to(store):
        raise ValueError('Choose a fresh export outside the object store')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        restored, staged = Path(temp) / 'restored', Path(temp) / 'native'
        restore(store, restored, manifest_sha256)
        staged.mkdir()
        for name in ARTICLES:
            materialize_article(restored / name, staged / name, manifest_sha256)
        staged.rename(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('store', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--manifest-sha256', required=True)
    args = parser.parse_args()
    export(args.store, args.output, args.manifest_sha256)
