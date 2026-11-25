"""Data-only JPEG issue export: native articles, covers and all source dispositions.

Every export accounts for the entire issue. A ledger that lists partial
articles produces a partial export with those entries identified.
"""
import argparse
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import re
import shutil
import tempfile

from jsonschema import Draft202012Validator
from PIL import Image

from .build import check_export as check_article, safe_path
from .image_covers import check_export as check_covers, checked, inventory, read
from .inventory import ROOT, pin, write_json

SCHEMA = ROOT / 'schemas/image-issue.schema.json'
OTHER = {'advertisement', 'table-of-contents', 'unlisted-notice', 'section-divider', 'unlisted-form'}
DISPOSITIONS_V2 = 'source-dispositions-v2'
OTHER_V2 = OTHER | {'retained-alternative', 'unlisted-article'}
LIMITATIONS = [
    'Complete means structural article/source accounting and reproducible native artifacts;human acceptance and character-perfect proofreading are not claimed.',
    'Article packages retain their own source ranges,exclusions,glyph alternatives,gaps and verification limits;original encoded bytes and execution remain unverified.',
    'Unlisted material retains full original rasters and selected visual-disposition labels;complete unlisted-text transcription is not claimed.',
    'Source-image coverage does not claim every printed region was transcribed or that every physical page was supplied.',
    'External repository-relative evidence and reconstruction-input pins remain provenance references;the issue contains native component artifacts and unlisted rasters,not the entire working archive.',
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def same_bytes(a, b):
    return all(a[k] == b[k] for k in ('sha256', 'bytes'))


def slug(value):
    require(isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', value),
            'Unsafe issue/component identity')
    return value


def toc_rows(path, issue_id):
    return [row for line in Path(path).read_text().splitlines() if line.strip()
            for row in [json.loads(line)] if row['issue_id'] == issue_id]


def source_order_key(page):
    """Keep unsequenced alternatives after ordered pages without assigning a folio."""
    order = page['reading_order']
    return (order is None, page['source_index'] if order is None else order)


def reviewed_disposition(disposition, mode):
    folio = disposition['printed_folio_observed']
    if mode is None:
        return folio is None
    evidence = disposition.get('review_evidence', {})
    return (folio is None or isinstance(folio, str) and bool(folio.strip())) and (
        isinstance(evidence, dict) and isinstance(evidence.get('path'), str) and
        bool(evidence['path']) and isinstance(evidence.get('sha256'), str) and
        re.fullmatch(r'[0-9a-f]{64}', evidence['sha256']) is not None and
        type(evidence.get('bytes')) is int and evidence['bytes'] >= 0)


def validate_accounting(ledger, toc, source, accounting, articles, covers):
    """Cross-check actual native ownership against canonical identities and sources."""
    issue_id = ledger['issue_id']
    require(source['kind'] == 'jpeg-set' and source['issue_id'] == accounting['issue_id'] == issue_id,
            'Issue/source identity differs')
    entries = ledger['entries']
    ids = [t['id'] for t in toc]
    require(ids and len(ids) == len(set(ids)) and [e['toc_entry_id'] for e in entries] == ids,
            'Canonical TOC coverage/order differs')
    require(all(t['issue_id'] == issue_id for t in toc), 'Foreign canonical TOC entry')
    article_ids, headings, partial_ids, cross_references = [], [], [], []
    owners = {}
    pages = source['pages']
    by_index = {p['source_index']:p for p in pages}
    require(len(by_index) == len(pages) and len({p['image']['path'] for p in pages}) == len(pages),
            'Duplicate source identity')
    mode = accounting.get('source_disposition_mode')
    require(mode in (None, DISPOSITIONS_V2), 'Unknown source disposition mode')
    unordered = [p['source_index'] for p in pages if p['reading_order'] is None]
    declared = accounting.get('unsequenced_source_indices', [])
    require((not unordered and not declared) if mode is None else
            (isinstance(declared, list) and all(type(i) is int for i in declared) and
             len(set(declared)) == len(declared) and sorted(declared) == sorted(unordered)),
            'Unsequenced source alternatives require exact explicit accounting')
    orders = [p['reading_order'] for p in pages if p['reading_order'] is not None]
    require(all(type(n) is int and n > 0 for n in orders) and len(set(orders)) == len(orders),
            'Missing/duplicate source order')
    for e, t in zip(entries, toc, strict=True):
        require(e['title'] == t['title_candidate'] and e['parent_id'] == t['parent_id'],
                'Canonical title/parent differs')
        require(e['parent_id'] is None or e['parent_id'] in ids, 'Unknown canonical parent')
        if e['classification'] == 'contents-cross-reference':
            require(e['body_owner'] is False and e['availability'] == 'not-applicable' and
                    e.get('restoration') is None and 'package' not in e and
                    not e['child_toc_entry_ids'] and not any(row['parent_id'] == t['id'] for row in toc),
                    'Contents cross-reference acquired ownership or children')
            require(e['target_toc_entry_id'] in articles, 'Contents cross-reference target is not a selected article')
            cross_references.append(e['toc_entry_id'])
            continue
        if e['classification'] == 'group-heading':
            require(e['body_owner'] is False and e['availability'] == 'not-applicable' and
                    e.get('restoration') is None and 'package' not in e and
                    e['group_reference']['owns_standalone_body'] is False,
                    'Heading acquired article ownership')
            require(e['child_toc_entry_ids'] == [t2['id'] for t2 in toc if t2['parent_id'] == t['id']],
                    'Heading child context differs')
            headings.append(e['toc_entry_id'])
            continue
        require(e['classification'] == 'article' and e['body_owner'] is True,
                'Unresolved or unsupported canonical disposition')
        a = articles[e['toc_entry_id']]
        require(a['issue_id'] == issue_id and a['toc_entry_id'] == e['toc_entry_id'] and
                a['availability'] == e['availability'] and a['availability'] in ('readable', 'partial') and
                a['verification']['status'] == e['verification'], 'Native article identity/outcome differs')
        if a['availability'] == 'partial':
            require(a['gaps'], 'Partial article requires a recorded gap')
            partial_ids.append(e['toc_entry_id'])
        slug(a['id']); article_ids.append(a['id'])
        require(a['source']['kind'] == 'jpeg-set' and same_bytes(a['source'], accounting['source_descriptor']),
                'Article source descriptor differs')
        require(len({p['source_index'] for p in a['pages']}) == len(a['pages']), 'Duplicate article source')
        for p in a['pages']:
            original = by_index[p['source_index']]
            for key in ('image', 'width_px', 'height_px', 'reading_order', 'source_filename_number'):
                require(p.get(key) == original.get(key), 'Article source geometry/identity differs')
            regions = [r['id'] for r in a['regions'] if r['source_index'] == p['source_index']]
            require(regions, 'Article source has no mapped ownership')
            owners.setdefault(p['source_index'], []).append(dict(toc_entry_id=e['toc_entry_id'],
                article_id=a['id'], package_manifest=e['package']['manifest'], region_ids=regions))
    require(set(articles) == {e['toc_entry_id'] for e in entries if e['classification'] == 'article'} and
            len(article_ids) == len(set(article_ids)), 'Duplicate/unaccounted native article')
    require(ledger.get('partial_article_ids', []) == partial_ids, 'Partial article declaration differs')
    require(ledger['canonical_identities'] == len(toc) and ledger['readable_articles'] == len(article_ids) - len(partial_ids) and
            ledger['group_headings'] == len(headings) and ledger['partial_articles'] == len(partial_ids) and
            ledger.get('contents_cross_references', 0) == len(cross_references) and
            ledger['identitiesAwaitingDisposition'] == 0, 'Canonical outcome counts differ')
    require(covers['issue_id'] == issue_id and covers['availability'] == 'complete' and
            same_bytes(covers['source'], accounting['source_descriptor']) and
            ledger['cover_set']['manifest'] == accounting['cover_package_manifest'],
            'Incomplete/foreign cover set or differing manifest')
    cover_faces = {f['source_index']:f for f in covers['faces']}
    require(not set(owners) & set(cover_faces), 'Cover acquired canonical article ownership')
    rows = accounting['records']
    ordered = sorted(pages, key=source_order_key)
    require(accounting['kind'] == 'jpeg-issue-source-accounting' and
            accounting['total_source_images'] == len(rows) == len(pages) and
            accounting['all_source_images_visually_disposed'] is True and
            accounting['remaining_visual_dispositions'] == 0, 'Incomplete source accounting')
    require([r['source_index'] for r in rows] == [p['source_index'] for p in ordered],
            'Lost/duplicated/reordered source disposition')
    others = []
    for row, original in zip(rows, ordered, strict=True):
        for key in ('source_index', 'width_px', 'height_px', 'reading_order', 'source_filename_number'):
            require(row.get(key) == original.get(key), 'Disposition source geometry/identity differs')
        require(row['source_image'] == original['image'], 'Disposition source pin differs')
        i, kind = row['source_index'], row['classification']
        require((i not in unordered or kind == 'retained-alternative') and
                (kind != 'retained-alternative' or mode == DISPOSITIONS_V2 and i in unordered),
                'Unsequenced source acquired ordered page/body ownership')
        if i in owners:
            require(kind == 'selected-article-source' and row['article_owners'] == owners[i] and
                    'visual_disposition' not in row, 'Native article source ownership differs')
        elif i in cover_faces:
            require(kind == 'cover' and row['face'] == cover_faces[i]['role'] and
                    row['cover_package_manifest'] == accounting['cover_package_manifest'] and
                    'article_owners' not in row, 'Cover source ownership differs')
        else:
            require(kind in (OTHER_V2 if mode == DISPOSITIONS_V2 else OTHER) and
                    'article_owners' not in row, 'Unclassified/unowned source image')
            d = row['visual_disposition']
            require(d['source_index'] == i and d['source_image'] == row['source_image'] and
                    d['source_filename_number'] == row.get('source_filename_number') and
                    d['reading_order'] == row['reading_order'] and d['classification'] == kind and
                    d['body_owner_toc_entry_id'] is None and d['complete_text_transcription'] is False and
                    reviewed_disposition(d, mode) and d['observed_label'] and d['notes'],
                    'Unlisted disposition/claim differs')
            require(set(d.get('related_nonowning_heading_ids', [])) <= set(headings),
                    'Divider references unknown/non-heading identity')
            others.append(row)
    require(accounting['counts'] == dict(Counter(r['classification'] for r in rows)),
            'Source classification counts differ')
    expected_groups = {g: [r['source_index'] for r in others if r['visual_disposition']['group_id'] == g]
                       for g in {r['visual_disposition']['group_id'] for r in others} if g}
    require(len({g['id'] for g in accounting['groups']}) == len(accounting['groups']) and
            {g['id']:g['source_indices'] for g in accounting['groups']} == expected_groups and
            all(g['relationship'] for g in accounting['groups']), 'Source grouping differs')
    counts = dict(canonical_identities=len(toc), article_packages=len(article_ids), group_headings=len(headings),
                source_images=len(pages), selected_article_source_images=len(owners), cover_faces=len(cover_faces),
                other_source_images=len(others), source_classifications=accounting['counts'])
    if cross_references:
        counts['contents_cross_references'] = len(cross_references)
    return counts


def projection(ledger, accounting, articles, counts):
    issue_id = ledger['issue_id']
    result = dict(schema_version=1, kind='jpeg-issue', id='scan-' + issue_id + '-issue', issue_id=issue_id,
                  availability='complete', verification='sample-reviewed', counts=counts,
                  articles=[], headings=[], covers={}, other_sources=[], limitations=LIMITATIONS)
    if ledger['partial_articles']:
        result['availability'] = 'partial'
        result['partial_article_ids'] = ledger['partial_article_ids']
        result['limitations'] = [
            'The identified partial articles retain explicit gaps in their native readings.',
            *LIMITATIONS[1:],
        ]
    for e in ledger['entries']:
        id = slug(e['toc_entry_id'])
        if e['classification'] == 'article':
            a = articles[id]
            result['articles'].append(dict(toc_entry_id=id, article_id=a['id'],
                path='articles/' + id + '/article.json', original_manifest=e['package']['manifest']))
        else:
            if e['classification'] == 'group-heading':
                folder, records, reference = 'headings', result['headings'], e['group_reference']
                item = dict(toc_entry_id=id, body_owner=False)
            else:
                folder = 'cross-references'
                records = result.setdefault('contents_cross_references', [])
                reference = e['cross_reference']
                item = dict(toc_entry_id=id, body_owner=False, target_toc_entry_id=e['target_toc_entry_id'])
            for key, suffix in [('evidence', '.json'), ('validation', '-validation.json')]:
                item[key] = f'{folder}/{id}{suffix}'
            item.update(original_evidence=reference['evidence'], original_validation=reference['validation'])
            records.append(item)
    result['covers'] = dict(path='covers/cover-set.json',original_manifest=ledger['cover_set']['manifest'])
    for row in accounting['records']:
        if row['classification'] in OTHER_V2:
            result['other_sources'].append(dict(source_index=row['source_index'],
                classification=row['classification'], original=row['source_image'],
                asset=dict(row['source_image'],path='other-sources/source-' + str(row['source_index']) + '.jpg')))
    return result


def issue_schema(package, source=SCHEMA):
    schema = read(source)
    if package['availability'] == 'partial':
        schema['$id'] = schema['$id'].replace('image-issue.schema', 'image-issue-partial.schema')
        schema['title'] = 'Source-accounted native JPEG issue with partial readings'
        schema['properties']['availability'] = {'const': 'partial'}
        schema['properties']['partial_article_ids'] = {
            'type': 'array', 'items': schema['properties']['id'], 'minItems': 1, 'uniqueItems': True,
        }
        schema['required'].append('partial_article_ids')
    if package.get('contents_cross_references'):
        schema['$id'] = schema['$id'].replace('.schema.json', '-cross-references.schema.json')
        references = deepcopy(schema['properties']['headings'])
        references['minItems'] = 1
        references['items']['properties']['target_toc_entry_id'] = schema['properties']['id']
        references['items']['required'].append('target_toc_entry_id')
        schema['properties']['contents_cross_references'] = references
        schema['required'].append('contents_cross_references')
        counts = schema['properties']['counts']
        counts['properties']['contents_cross_references'] = {'type': 'integer', 'minimum': 1}
        counts['required'].append('contents_cross_references')
    return schema


def check_export(output):
    output = Path(output)
    manifest = read(output/'manifest.json')
    require(manifest['kind'] == 'jpeg-issue' and manifest['files'] == inventory(output), 'Issue file inventory differs')
    package = read(output/'issue.json')
    Draft202012Validator(read(output/'schema.json')).validate(package)
    recipe, provenance = read(output/'recipe.json'), read(output/'provenance.json')
    expected = {'issue.json','schema.json','recipe.json','provenance.json','source.json','ledger.json','toc.jsonl','source-accounting.json'}
    for key,name in [('source','source.json'),('ledger','ledger.json'),('toc','toc.jsonl'),('accounting','source-accounting.json')]:
        require(provenance[key]['path'] == name and same_bytes(recipe[key],provenance[key]), 'Issue retained input binding differs')
        checked(output,provenance[key])
    for key in ('recipe','schema'):
        require(provenance[key]['path'] == key + '.json', 'Issue provenance path differs')
        checked(output,provenance[key])
    ledger, source, accounting = read(output/'ledger.json'), read(output/'source.json'), read(output/'source-accounting.json')
    require(recipe['issue_id'] == ledger['issue_id'] == package['issue_id'] and
            same_bytes(accounting['source_descriptor'],recipe['source']) and
            ledger['source_accounting']['status'] == 'complete' and
            ledger['source_accounting']['accounting'] == recipe['accounting'] and
            recipe['toc'] in source['toc_inputs'], 'Issue recipe/ledger/source binding differs')
    articles = {}
    for item in package['articles']:
        id = slug(item['toc_entry_id']); path = 'articles/' + id
        require(item['path'] == path + '/article.json' and id not in articles, 'Duplicate/unsafe article path')
        folder = safe_path(output,path)
        require(same_bytes(pin(folder,'manifest.json'),item['original_manifest']), 'Copied article manifest differs')
        articles[id] = check_article(folder)
        expected.update(path + '/' + r['path'] for r in read(folder/'manifest.json')['files'])
        expected.add(path + '/manifest.json')
    cover_folder = output/'covers'
    require(package['covers']['path'] == 'covers/cover-set.json' and
            same_bytes(pin(cover_folder,'manifest.json'),package['covers']['original_manifest']), 'Copied cover manifest differs')
    covers = check_covers(cover_folder)
    expected.update('covers/' + r['path'] for r in read(cover_folder/'manifest.json')['files'])
    expected.add('covers/manifest.json')
    toc = toc_rows(output/'toc.jsonl',package['issue_id'])
    counts = validate_accounting(ledger,toc,source,accounting,articles,covers)
    require(package == projection(ledger,accounting,articles,counts), 'Issue component projection differs')
    for item in navigation_records(package):
        for key in ('evidence','validation'):
            safe_path(output,item[key])
            require(same_bytes(pin(output,item[key]),item['original_' + key]), 'Navigation evidence differs')
            expected.add(item[key])
        outcome = read(output/item['evidence'])
        entry = next(e for e in ledger['entries'] if e['toc_entry_id']==item['toc_entry_id'])
        require(outcome['issue_id']==package['issue_id'] and outcome['toc_entry_id']==item['toc_entry_id'] and
                outcome['body_owner'] is False and outcome['restoration'] is None and
                outcome['title']==entry['title'] and outcome['parent_id']==entry['parent_id'] and
                outcome['child_toc_entry_ids']==entry['child_toc_entry_ids'], 'Heading outcome/context differs')
        if entry['classification'] == 'contents-cross-reference':
            target = item['target_toc_entry_id']
            validation = read(output/item['validation'])
            require(outcome['classification'] == entry['classification'] and
                    outcome['target_toc_entry_id'] == validation['target_toc_entry_id'] == target and
                    outcome['target_opening_image'] == articles[target]['pages'][0]['image'] and
                    any(row['classification'] == 'table-of-contents' and row['source_image'] == outcome['toc_image']
                        for row in accounting['records']) and
                    validation['body_owner'] is False and validation['child_count'] == 0 and
                    validation['heading'] == pin((output/item['evidence']).parent, Path(item['evidence']).name),
                    'Contents cross-reference evidence or target differs')
    page_lookup = {p['source_index']:p for p in source['pages']}
    for item in package['other_sources']:
        path = checked(output,item['asset']); expected.add(item['asset']['path'])
        require(same_bytes(item['asset'],item['original']), 'Unlisted original bytes differ')
        page = page_lookup[item['source_index']]
        with Image.open(path) as im:
            require(im.format=='JPEG' and im.size==(page['width_px'],page['height_px']), 'Unlisted raster geometry/format differs')
            im.load()
    require({r['path'] for r in manifest['files']} == expected, 'Unexpected/missing issue files')
    require(manifest['id']==package['id'] and manifest['issue_id']==package['issue_id'] and
            manifest['availability']==package['availability'], 'Issue manifest identity/outcome differs')
    return package


def navigation_records(package):
    return [*package['headings'], *package.get('contents_cross_references', [])]


def build(recipe_path, output, root=ROOT, components=None):
    recipe_path, output, root = (Path(p).resolve() for p in (recipe_path,output,root))
    require(not output.exists(), 'Use a fresh issue output')
    recipe = read(recipe_path); slug(recipe['issue_id'])
    schema_source = SCHEMA
    revision = recipe_path.with_name('schema-revision.json')
    if revision.is_file():
        selection = read(revision)
        require(checked(recipe_path.parent, selection['recipe']) == recipe_path, 'Schema selection belongs to another recipe')
        schema_source = checked(root, selection['base_schema'])
    inputs = {k:checked(root,recipe[k]) for k in ('source','ledger','toc','accounting')}
    if 'component_selection' in recipe:
        inputs['component_selection'] = checked(root,recipe['component_selection'])
    def component(record):
        if components is None:
            return checked(root, record['manifest']).parent
        selection = read(inputs['component_selection'])
        relative = Path(record['path']).relative_to(selection['component_root'])
        folder = safe_path(components, relative.as_posix())
        return checked(folder, {**record['manifest'], 'path': 'manifest.json'}).parent
    ledger, source, accounting = (read(inputs[k]) for k in ('ledger','source','accounting'))
    require(ledger['issue_id']==recipe['issue_id'] and ledger['source_accounting']['status']=='complete' and
            ledger['source_accounting']['accounting']==recipe['accounting'] and
            recipe['toc'] in source['toc_inputs'] and same_bytes(recipe['source'],accounting['source_descriptor']),
            'Issue recipe input bindings differ')
    folders, articles = {}, {}
    extra_inputs = [recipe_path, SCHEMA, *inputs.values()]
    for e in ledger['entries']:
        slug(e['toc_entry_id'])
        if e['classification'] != 'article': continue
        require(e['package']['manifest']['path'] == e['package']['path'] + '/manifest.json', 'Article manifest path differs')
        folder = component(e['package'])
        extra_inputs.append(folder)
        require(e['toc_entry_id'] not in articles, 'Duplicate selected article')
        folders[e['toc_entry_id']] = folder
        articles[e['toc_entry_id']] = check_article(folder)
    require(ledger['cover_set']['manifest']['path']==ledger['cover_set']['path']+'/manifest.json' and
            ledger['cover_set']['manifest']==accounting['cover_package_manifest'], 'Cover manifest binding differs')
    cover_folder = component(ledger['cover_set'])
    extra_inputs.append(cover_folder)
    covers = check_covers(cover_folder)
    counts = validate_accounting(ledger,toc_rows(inputs['toc'],recipe['issue_id']),source,accounting,articles,covers)
    package = projection(ledger,accounting,articles,counts)
    schema = issue_schema(package, schema_source)
    Draft202012Validator(schema).validate(package)
    for p in source['pages']:
        extra_inputs.append(checked(root,p['image']))
    if accounting.get('source_disposition_mode') == DISPOSITIONS_V2:
        for row in accounting['records']:
            if 'visual_disposition' in row:
                extra_inputs.append(checked(root, row['visual_disposition']['review_evidence']))
    for item in navigation_records(package):
        for key in ('evidence','validation'):extra_inputs.append(checked(root,item['original_'+key]))
    require(not any(output == p or (p.is_dir() and output.is_relative_to(p)) or p.is_relative_to(output)
                    for p in extra_inputs), 'Issue output overlaps inputs')
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent,prefix='.jpeg-issue-') as temporary:
        stage = Path(temporary)/'issue';stage.mkdir()
        for id,folder in folders.items():shutil.copytree(folder,stage/'articles'/id)
        shutil.copytree(cover_folder,stage/'covers')
        for item in navigation_records(package):
            for key in ('evidence','validation'):
                target=stage/item[key];target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(checked(root,item['original_'+key]),target)
        for item in package['other_sources']:
            target=stage/item['asset']['path'];target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(checked(root,item['original']),target)
        for key,name in [('source','source.json'),('ledger','ledger.json'),('toc','toc.jsonl'),('accounting','source-accounting.json')]:
            shutil.copyfile(inputs[key],stage/name)
        shutil.copyfile(recipe_path,stage/'recipe.json')
        if package['availability'] == 'partial' or package.get('contents_cross_references'):
            write_json(stage/'schema.json',schema)
        else:
            shutil.copyfile(schema_source,stage/'schema.json')
        if revision.is_file():
            checked(stage, selection['accepted_schema'])
        write_json(stage/'issue.json',package)
        write_json(stage/'provenance.json',{k:pin(stage,n) for k,n in [('source','source.json'),('ledger','ledger.json'),
            ('toc','toc.jsonl'),('accounting','source-accounting.json'),('recipe','recipe.json'),('schema','schema.json')]})
        write_json(stage/'manifest.json',dict(kind='jpeg-issue',id=package['id'],issue_id=package['issue_id'],
            availability=package['availability'],files=inventory(stage)))
        check_export(stage)
        for k,p in inputs.items():checked(root,recipe[k])
        stage.rename(output)
    return package


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--recipe',type=Path)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--fresh-components', action='store_true',
                        help='Rebuild the selected articles and covers from the archive with an empty crop cache')
    args=parser.parse_args()
    if args.check:package=check_export(args.output)
    else:
        if args.recipe is None:parser.error('--recipe is required when building')
        if args.fresh_components:
            from .page_issue import materialize
            scratch = ROOT / 'work'
            scratch.mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(dir=scratch) as temp:
                folder = Path(temp)
                selection = checked(ROOT, read(args.recipe)['component_selection'])
                materialize(selection, folder / 'cache', folder / 'components')
                package = build(args.recipe, args.output, components=folder / 'components')
        else:
            package=build(args.recipe,args.output)
    print(package['id'] + ': ' + package['availability'])


if __name__=='__main__':main()
