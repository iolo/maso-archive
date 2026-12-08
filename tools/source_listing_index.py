"""Generate the paper listing index from archived JSON and versioned catalog records."""
import argparse
import json
import re
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = Path('metadata/catalog')


def read(path):
    return json.loads((ROOT / path).read_text())


def witness(spec, volume, article, read=read):
    folder = Path('archive', spec['medium'], volume, 'restoration/whole-issue/articles', article)
    package = folder / ('map.json' if 'april_unit' in spec or spec.get('reading_items') else 'article.json')
    doc = read(package)
    if doc['issue_id'] != 'maso-' + volume or not doc['id'].endswith('-' + article):
        raise ValueError(f'Article ownership differs in {package}')
    regions = {r['id']: r for r in doc['regions']}
    page_key = 'pdf_index' if spec['medium'] == 'pdf' else 'source_index'
    pages = {p[page_key]: p for p in doc['pages']}
    ids = []
    forms = []
    ranges = {}
    numbered_rows = {}
    figure_references = []
    figure_regions = {f['id']: f['region_ids'] for f in doc['figures']}
    if spec.get('reading_items'):
        reading_path = folder / 'reading.json'
        items = {item['id']: item for item in read(reading_path)['items']}
        for item in items.values():
            if item['kind'] == 'figure':
                figure_regions[item['id']] = item['region_ids']
    if spec.get('source_panels'):
        for panel in spec['source_panels']:
            anchors = figure_regions[panel]
            if not anchors or any(regions[r]['kind'] != 'figure' for r in anchors):
                raise ValueError(f'Missing source panel regions for {panel} in {package}')
            ids.extend(anchors)
            figure_references.append(dict(figure=panel, role='source listing', regions=anchors))
    archived_text = None
    if 'reading_excerpt' in spec:
        excerpt = spec['reading_excerpt']
        item = items[excerpt['item']]
        field = excerpt.get('field', 'caption')
        source_text = item[field]
        archived_text = dict(reading=str(reading_path), item=item['id'], field=field)
        if 'column' in excerpt:
            first, end = excerpt['column']
            if not 0 <= first < end:
                raise ValueError(f'Invalid caption column in {reading_path}: {excerpt}')
            lines = source_text.splitlines(keepends=True)
            offset = len(lines[0])  # The first row labels the alternatives.
            spans = []
            for line in lines[1:]:
                cell = line[first:end].rstrip()
                if cell:
                    spans.append([offset + first, offset + first + len(cell)])
                offset += len(line)
            if not spans:
                raise ValueError(f'Empty caption column in {reading_path}: {excerpt}')
            archived_text['character_ranges'] = spans
        elif 'fragments' in excerpt:
            spans = []
            for fragment in excerpt['fragments']:
                if not fragment or source_text.count(fragment) != 1:
                    raise ValueError(f'Ambiguous reading fragment in {reading_path}: {fragment}')
                start = source_text.index(fragment)
                if spans and start < spans[-1][1]:
                    raise ValueError(f'Out-of-order reading fragment in {reading_path}: {fragment}')
                spans.append([start, start + len(fragment)])
            if not spans:
                raise ValueError(f'Empty reading fragments in {reading_path}: {excerpt}')
            archived_text['character_ranges'] = spans
        elif 'rows' in excerpt:
            first, last = excerpt['rows']
            lines = source_text.splitlines(keepends=True)
            if not 1 <= first <= last <= len(lines):
                raise ValueError(f'Invalid reading excerpt rows in {reading_path}: {excerpt}')
            start = sum(map(len, lines[:first - 1]))
            text = ''.join(lines[first - 1:last]).rstrip('\r\n')
            archived_text['character_range'] = [start, start + len(text)]
        else:
            text = excerpt.get('text', source_text)
            if not text or source_text.count(text) != 1:
                raise ValueError(f'Ambiguous figure caption excerpt in {reading_path}: {excerpt}')
            start = source_text.index(text)
            archived_text['character_range'] = [start, start + len(text)]
        ids.extend(item['region_ids'])
        recipe = reading_path
    elif 'april_unit' in spec:
        recipe = CATALOG / 'scan-restoration' / volume / 'logical-lines.json'
        units = read(recipe)['articles'][article]
        roles = {spec['april_unit']: 'source', **spec.get('additional_forms', {})}
        for region, role in roles.items():
            unit, = (u for u in units if u['regions'][0] == region)
            ids.extend(unit['regions'])
            group = unit.get('prose_item', region)
            form = dict(role=role, filename=group + '.' + unit['format'], recipe_id=group,
                        regions=unit['regions'])
            if 'prose_item' in unit:
                form['prose_item'] = unit['prose_item']
            forms.append(form)
    elif 'numbered_panels' in spec:
        catalog = read(CATALOG / 'logical-lines' / (volume + '.json'))
        recipe = CATALOG / 'logical-lines' / catalog['figure_boundary_evidence'][article]
        evidence = read(recipe)
        if (evidence['volume'], evidence['article'], evidence['listing'], evidence['source']) != (
                volume, article, spec['numbered_panels'], str(folder / 'corrections.json')):
            raise ValueError(f'Numbered panel evidence owner differs in {recipe}')
        sequence = read(folder / 'corrections.json')['figure_sequence']
        caption_regions = [region for f in sequence if f.get('caption_block_id') == spec['caption_block']
                           for region in f['region_ids']]
        for panel in evidence['panels']:
            region = panel['region']
            ids.append(region)
            numbered_rows[region] = [panel['first_label'], panel['last_label']]
        if ids != caption_regions:
            raise ValueError(f'Panel sequence differs from the caption record in {recipe}')
    elif spec.get('source_panels') and not spec.get('forms'):
        recipe = package
    elif 'panel_prefix' in spec:
        catalog = read(CATALOG / 'logical-lines' / (volume + '.json'))
        recipe = CATALOG / 'logical-lines' / catalog['figure_boundary_evidence'][article]
        evidence = read(recipe)
        if evidence['article'] != str(package):
            raise ValueError(f'Panel evidence owner differs in {recipe}')
        figures = {f['id']: f for f in doc['figures']}
        for panel in evidence['panels']:
            if panel['figure'].startswith(spec['panel_prefix']):
                region = panel['region']
                if region not in figures[panel['figure']]['region_ids']:
                    raise ValueError(f'Figure region differs for {region}')
                ids.append(region)
                ranges[region] = panel['printed_address_range']
    else:
        recipe = CATALOG / 'logical-lines' / (spec['catalog'] + '.json')
        catalog = read(recipe)
        recipes = catalog['articles'][article]
        blocks = {b['id']: b for b in doc['blocks']}
        for key, role in spec['forms'].items():
            form = recipes[key]
            filename = form.get('basename', key) + '.' + form.get('format', 'bas')
            if spec.get('reading_items'):
                if 'figure_rows' in form and not form.get('from_figure_caption'):
                    region = form['region']
                    if regions[region]['kind'] != 'figure':
                        raise ValueError(f'Invalid figure region for {key} in {reading_path}')
                    item_ids = []
                    if 'caption' in form:
                        caption = items[form['caption']]
                        if caption['kind'] != 'caption':
                            raise ValueError(f'Invalid caption for {key} in {reading_path}')
                        item_ids.append(caption['id'])
                    ids.append(region)
                    forms.append(dict(role=role, filename=filename, recipe_id=key,
                                      reading=str(reading_path), items=item_ids, regions=[region]))
                    continue
                if form.get('from_figure_caption'):
                    captions = [item for item in items.values() if item['kind'] == 'caption'
                                and form['region'] in item['region_ids']]
                    if not captions:
                        rows = '\n' + '\n'.join(form['figure_rows']) + '\n'
                        captions = [item for item in items.values() if item['kind'] == 'figure'
                                    and form['region'] in item['region_ids']
                                    and ('\n' + item.get('caption', '') + '\n').count(rows) == 1]
                    caption, = captions
                    ids.append(form['region'])
                    forms.append(dict(role=role, filename=filename,
                                      recipe_id=key, reading=str(reading_path), items=[caption['id']],
                                      regions=[form['region']]))
                    continue
                if 'assembly_printout' in form:
                    printout, = (f for f in forms if f['filename'] == form['assembly_printout'])
                    forms.append(dict(role=role, filename=filename, recipe_id=key,
                                      derived_from=printout['recipe_id'], reading=str(reading_path),
                                      items=printout['items']))
                    continue
                if 'corrected_from' in form:
                    original, = (f for f in forms if f['filename'] == form['corrected_from'])
                    correction = form['correction']
                    path = Path('archive', spec['medium'], correction['volume'],
                                'restoration/whole-issue/articles', correction['article'], 'reading.json')
                    correction_ids = correction['items'] if 'items' in correction else [correction['item']]
                    available_ids = {item['id'] for item in read(path)['items']}
                    if not correction_ids or set(correction_ids) - available_ids:
                        raise ValueError(f'Missing correction item for {key} in {path}')
                    forms.append(dict(role=role, filename=filename,
                                      recipe_id=key, corrected_from=original['recipe_id'],
                                      reading=str(path), items=correction_ids))
                    continue
                if 'copy_con' in form:
                    session_key = Path(form['session']).stem
                    item_id, = recipes[session_key]['items']
                    item_ids = [item_id]
                else:
                    item_ids = form['items'] if 'items' in form else [form['block']]
                shared_items = spec.get('export_sections', {}).get(key)
                if shared_items is not None:
                    if not shared_items or any(item not in item_ids for item in shared_items):
                        raise ValueError(f'Invalid shared export section for {key}')
                    section_start = item_ids.index(shared_items[0])
                    if item_ids[section_start:section_start + len(shared_items)] != shared_items:
                        raise ValueError(f'Noncontiguous shared export section for {key}')
                    export_items = item_ids
                    item_ids = shared_items
                for item_id in item_ids:
                    ids.extend(items[item_id]['region_ids'])
                record = dict(role=role, filename=filename,
                              recipe_id=key, reading=str(reading_path), items=item_ids)
                if 'copy_con' in form:
                    lines = items[item_id]['text'].splitlines()
                    command = form['copy_con']
                    if lines.count(command) != 1:
                        raise ValueError(f'Ambiguous COPY CON command for {key} in {reading_path}')
                    start = lines.index(command) + 1
                    end = lines.index('^Z', start)
                    if start == end or any(line.startswith('B>') for line in lines[start:end]):
                        raise ValueError(f'Incomplete COPY CON input for {key} in {reading_path}')
                    record.update(derived_from=session_key, prose_rows=[start + 1, end])
                if shared_items is not None:
                    record['export_items'] = export_items
                if 'prose_rows' in form:
                    item_id, = item_ids
                    first, last = form['prose_rows']
                    if not 1 <= first <= last <= len(items[item_id]['text'].splitlines()):
                        raise ValueError(f'Invalid prose row range for {key} in {reading_path}')
                    record['prose_rows'] = [first, last]
                if 'item_slices' in form:
                    record['item_slices'] = form['item_slices']
                if 'item_rows' in form:
                    record['item_rows'] = form['item_rows']
                if 'excerpt' in form:
                    item_id, = item_ids
                    text = items[item_id]['text']
                    excerpt = form['excerpt']
                    if not excerpt or text.count(excerpt) != 1:
                        raise ValueError(f'Ambiguous reading excerpt for {key} in {reading_path}')
                    start = text.index(excerpt)
                    record['character_range'] = [start, start + len(excerpt)]
                forms.append(record)
                continue
            panel_form = recipes[form['numbered_panels_from']] if 'numbered_panels_from' in form else form
            panels = panel_form.get('figure_panels', panel_form.get('panels'))
            if panels is not None:
                panel_regions = [f"{panel['segment']}-{panel['region']}" if 'segment' in panel
                                 else panel['region'] for panel in panels]
                mapped_regions = {r for anchors in figure_regions.values() for r in anchors}
                if set(panel_regions) - mapped_regions:
                    raise ValueError(f'Unmapped figure panel in {recipe}: {key}')
                ids.extend(panel_regions)
                forms.append(dict(role=role, filename=filename,
                                  recipe_id=key, regions=panel_regions, notes=form.get('notes', [])))
                continue
            block_ids = form.get('blocks')
            if 'block' in form:
                block_ids = [form['block']]
            if block_ids is None:
                groups = read(folder / 'corrections.json')['listing_groups']
                source_group, = (g for g in groups if g.get('listing_id') == key)
                block_ids = source_group['block_ids']
            for block in block_ids:
                ids.extend(blocks[block]['region_ids'])
            record = dict(role=role, filename=filename,
                          recipe_id=key, blocks=block_ids)
            if 'rows' in form and 'block' in form:
                first, last = form['rows']
                if not 1 <= first <= last <= len(blocks[form['block']]['text'].splitlines()):
                    raise ValueError(f'Invalid row range for {key} in {package}')
                record['rows'] = [first, last]
            if 'excerpt' in form and len(block_ids) == 1:
                source = blocks[block_ids[0]]['text']
                excerpt = form['excerpt']
                if not excerpt or source.count(excerpt) != 1:
                    raise ValueError(f'Ambiguous excerpt for {key} in {package}')
                start = source.index(excerpt)
                record['character_range'] = [start, start + len(excerpt)]
            forms.append(record)
        filenames = {form['filename'] for form in forms}
        block_ids = {block for form in forms for block in form.get('blocks', [])}
        for figure, ref in catalog.get('figure_listing_references', {}).get(article, {}).items():
            if filenames.isdisjoint(ref.get('files', [])) and block_ids.isdisjoint(ref.get('blocks', [])):
                continue
            anchors = figure_regions.get(figure)
            if anchors is None and figure in regions and regions[figure]['kind'] == 'figure':
                anchors = [figure]
            if not anchors or set(anchors) - regions.keys():
                raise ValueError(f'Missing regions for referenced figure {figure} in {package}')
            figure_references.append(dict(figure=figure, role=ref['role'], regions=anchors))
    if spec.get('facsimile_panels'):
        for panel in spec['facsimile_panels']:
            panel_regions = figure_regions[panel]
            if not panel_regions or set(panel_regions) - regions.keys():
                raise ValueError(f'Missing panel regions for {panel} in {package}')
            figure_references.append(dict(figure=panel, role='printed listing panel', regions=panel_regions))
    if not ids:
        raise ValueError(f'No source regions for {spec} in {package}')
    anchors = []
    for region in dict.fromkeys(ids):
        index = regions[region][page_key]
        anchors.append(dict(region=region, page_index=index, printed_page=pages[index].get('printed_page')))
        if region in numbered_rows:
            anchors[-1]['printed_row_range'] = numbered_rows[region]
        if region in ranges:
            anchors[-1]['address_range'] = ranges[region]
    figures = spec.get('related_figures', [])
    recorded_figures = {reference['figure'] for reference in figure_references}
    for figure in figures:
        if figure in recorded_figures:
            continue
        related_regions = figure_regions.get(figure)
        if not related_regions:
            raise ValueError(f'Missing related figure regions for {figure} in {package}')
        figure_references.append(dict(figure=figure, role='related figure', regions=related_regions))
    # Some packages preserve the printed crop beside its transcribed code region.
    recorded_figures.update(figures)
    for anchor in anchors:
        source = regions[anchor['region']]
        panel = source['id'] + '-original'
        if source['kind'] != 'code' or panel in recorded_figures or figure_regions.get(panel) != [panel]:
            continue
        crop = regions[panel]
        if crop['kind'] != 'figure' or crop[page_key] != source[page_key]:
            continue
        if not crop.get('bbox') or not source.get('bbox'):
            continue
        left, top, right, bottom = crop['bbox']
        x1, y1, x2, y2 = source['bbox']
        width = max(0, min(right, x2) - max(left, x1))
        height = max(0, min(bottom, y2) - max(top, y1))
        # Allow small crop offsets while rejecting unrelated same-page panels.
        if x1 < x2 and y1 < y2 and width * height >= 0.9 * (x2 - x1) * (y2 - y1):
            figure_references.append(dict(figure=panel, role='printed listing panel', regions=[panel]))
    for reference in figure_references:
        for region in reference['regions']:
            if region not in regions or regions[region].get(page_key) not in pages:
                raise ValueError(f'Missing figure page for {region} in {package}')
    caption_block = spec.get('caption_block')
    caption = None
    if caption_block:
        block, = (b for b in doc['blocks'] if b['id'] == caption_block)
        caption = block['text']
    caption_item = spec.get('caption_item')
    if caption_item:
        reading = read(folder / 'reading.json')
        item, = (i for i in reading['items'] if i['id'] == caption_item)
        caption = item['text']
    return dict(caption=caption, caption_block=caption_block, caption_item=caption_item, medium=spec['medium'], article_title=doc['title'], package=str(package), regions=anchors,
                forms=forms, review_record=str(recipe), related_figures=figures, figure_references=figure_references,
                availability='restored text' if archived_text or (forms and not spec.get('source_panels')) else 'image only',
                **({'archived_text': archived_text} if archived_text else {}))


def export_candidates():
    """Enumerate versioned paper export recipes, including the April scan layout."""
    folder = CATALOG / 'logical-lines'
    for path in sorted((ROOT / folder).glob('*.json')):
        recipe = read(path)
        for article, groups in sorted(recipe['articles'].items()):
            for group, spec in groups.items():
                filename = f"{spec.get('basename', group)}.{spec.get('format', 'bas')}"
                yield dict(volume=recipe['volume'], article=article, medium=recipe.get('source', 'pdf'),
                           catalog=str(folder / path.name), recipe_id=group, filename=filename)

    path = CATALOG / 'scan-restoration/1984-04/logical-lines.json'
    recipe = read(path)
    for article, units in sorted(recipe['articles'].items()):
        for unit in units:
            group = unit.get('prose_item', unit['regions'][0])
            yield dict(volume=recipe['volume'], article=article, medium='scans', catalog=str(path),
                       recipe_id=group, filename=f"{group}.{unit['format']}")


def candidate_inventory(entries, supporting):
    owners = {}
    for entry in entries:
        for witness_record in entry['witnesses']:
            for form in witness_record['forms']:
                key = (witness_record['review_record'], entry['article'], form['recipe_id'])
                owners.setdefault(key, []).append((entry['key'], form))

    candidates = []
    files = set()
    for candidate in sorted(export_candidates(), key=lambda c: (c['volume'], c['article'], c['medium'], c['recipe_id'])):
        file_key = (candidate['volume'], candidate['article'], candidate['medium'], candidate['filename'])
        if file_key in files:
            raise ValueError(f'Duplicate export filename within a witness: {file_key}')
        files.add(file_key)
        key = (candidate['catalog'], candidate['article'], candidate['recipe_id'])
        owner = owners.pop(key, None)
        if owner and any(candidate['filename'] != form['filename'] for _, form in owner):
            raise ValueError(f'Export filename differs for {key}')
        candidate['listing_key'] = owner[0][0] if owner and len(owner) == 1 else None
        if owner and (len(owner) > 1 or 'export_items' in owner[0][1]):
            expected = owner[0][1].get('export_items')
            if not expected or any(form.get('export_items') != expected for _, form in owner):
                raise ValueError(f'Missing shared export sections for {key}')
            if [item for _, form in owner for item in form['items']] != expected:
                raise ValueError(f'Shared export sections differ from recipe order for {key}')
            candidate['listing_keys'] = [listing for listing, _ in owner]
        if key in supporting:
            if owner:
                raise ValueError(f'Supporting export also has a listing owner: {key}')
            candidate['supporting_material'] = supporting.pop(key)
        candidates.append(candidate)
    if supporting:
        raise ValueError(f'Supporting records reference missing exports: {sorted(supporting)}')
    if owners:
        raise ValueError(f'Listings reference missing export recipes: {sorted(owners)}')
    return candidates


def listing_definitions(read=read):
    for path in sorted((ROOT / CATALOG / 'source-listings').glob('*.json')):
        for item in read(path):
            series = item.get('captioned_file_series')
            if series is None:
                yield item
                continue
            volume, article = item['volume'], item['article']
            folder = Path('archive', series['medium'], volume, 'restoration/whole-issue/articles', article)
            doc = read(folder / 'article.json')
            numbers = []
            recipes = read(CATALOG / 'logical-lines' / (series['catalog'] + '.json'))['articles'][article]
            for block in doc['blocks']:
                match = re.fullmatch(series['caption_pattern'], block.get('text', ''))
                if not match:
                    continue
                number, filename = match.groups()
                numbers.append(int(number))
                group, = (key for key in recipes if key.endswith('-listing' + number))
                kind, language = series['forms_by_extension'][filename.rsplit('.', 1)[1]]
                spec = dict(medium=series['medium'], catalog=series['catalog'], forms={group: kind},
                            caption_block=block['id'])
                if panels := series.get('facsimile_panels', {}).get(filename):
                    spec['facsimile_panels'] = panels
                yield dict(volume=volume, article=article, id=group, kind=kind, language=language,
                           printed_filename=filename, witnesses=[spec])
            if numbers != list(range(series['first'], series['last'] + 1)):
                raise ValueError(f'Printed listing sequence differs in {folder}')


def volume_coverage(entries, candidates):
    volumes = sorted({row['volume'] for row in entries + candidates})
    rows = {v: dict(listings=0, paper_witnesses=0, image_only_listings=0,
                    export_candidates=0, associated_exports=0, supporting_exports=0, pending_exports=0,
                    open_identity_questions=[])
            for v in volumes}
    for entry in entries:
        row = rows[entry['volume']]
        witnesses = entry['witnesses']
        if entry.get('open_identity_question'):
            row['open_identity_questions'].append(entry['key'])
        row['listings'] += 1
        row['paper_witnesses'] += len(witnesses)
        if all(w['availability'] == 'image only' for w in witnesses):
            row['image_only_listings'] += 1
    for candidate in candidates:
        row = rows[candidate['volume']]
        row['export_candidates'] += 1
        field = 'pending_exports' if not (candidate['listing_key'] or candidate.get('listing_keys')) else 'associated_exports'
        if 'supporting_material' in candidate:
            field = 'supporting_exports'
        row[field] += 1
    return rows


def build(output):
    read_record = lru_cache(maxsize=16)(read)
    by_article = defaultdict(list)
    seen = set()
    supporting = {}
    for item in listing_definitions(read_record):
        volume, article = item['volume'], item['article']
        if 'supporting_export' in item:
            spec = item['supporting_export']
            key = spec['recipe_id']
            context = ('context_item', 'caption_item') if 'context_item' in spec else ('context_block', 'caption_block')
            context_key, caption_key = context
            record = witness(dict(spec, forms={key: 'supporting material'},
                                  **{caption_key: spec[context_key]}), volume, article, read_record)
            identity = (record['review_record'], article, key)
            if identity in supporting:
                raise ValueError(f'Duplicate supporting export {identity}')
            supporting[identity] = dict(reason=spec['reason'], package=record['package'],
                                        regions=record['regions'], **{context_key: spec[context_key]})
            continue
        key = '/'.join([volume, article, item['id']])
        if key in seen:
            raise ValueError(f'Duplicate listing {key}')
        seen.add(key)
        witnesses = [witness(s, volume, article, read_record) for s in item['witnesses']]
        filenames = item.get('printed_filenames', [])
        if 'printed_filename' in item:
            filenames = [item['printed_filename']]
        by_article[volume, article].append(dict(item, printed_filenames=filenames, label=item.get('label') or witnesses[0]['caption'], key=key, language=item.get('language'), machine=item.get('machine'),
                            witnesses=witnesses))
    entries = []
    for _, listings in sorted(by_article.items()):
        first = listings[0]['witnesses'][0]
        if all(e['witnesses'][0]['package'] == first['package'] for e in listings):
            page_key = 'pdf_index' if first['medium'] == 'pdf' else 'source_index'
            page_order = {page[page_key]: position for position, page in
                          enumerate(read_record(first['package'])['pages'])}
            # Preserve the reviewed sequence for listings beginning on the same page.
            listings.sort(key=lambda e: page_order[e['witnesses'][0]['regions'][0]['page_index']])
        entries.extend(listings)
    output.mkdir(parents=True, exist_ok=True)
    candidates = candidate_inventory(entries, supporting)
    coverage = volume_coverage(entries, candidates)
    (output / 'coverage.json').write_text(json.dumps(coverage, indent=2) + '\n')
    (output / 'export-candidates.json').write_text(json.dumps(candidates, ensure_ascii=False, indent=2) + '\n')
    (output / 'index.json').write_text(json.dumps(entries, ensure_ascii=False, indent=2) + '\n')
    lines = ['# Paper source listings', '', 'Reviewed listings in printed order.', '']
    previous = None
    for entry in entries:
        article = (entry['volume'], entry['article'])
        if article != previous:
            lines.extend([f"## {article[0]} · {article[1]} · {entry['witnesses'][0]['article_title']}", ''])
            previous = article
        heading = ' '.join(entry['label'].splitlines()) if entry['label'] else f"Untitled listing ({entry['id']})"
        lines.extend([f"### {heading}", ''])
        details = [entry['kind']]
        for field in ('language', 'machine'):
            if entry.get(field):
                details.append(entry[field])
        for filename in entry['printed_filenames']:
            if filename not in heading:
                details.append(f"printed filename `{filename}`")
        lines.extend([' · '.join(details), ''])
        if entry.get('witness_note'):
            lines.extend([entry['witness_note'], ''])
        if entry.get('open_identity_question'):
            lines.extend([entry['open_identity_question'], ''])
        for w in entry['witnesses']:
            names = ', '.join(f"{f['filename']} ({f['role']})" for f in w['forms'])
            if w.get('archived_text'):
                names = f"restored text in `{w['archived_text']['reading']}` (item `{w['archived_text']['item']}`)"
            if w['availability'] == 'image only':
                names = ' · '.join(filter(None, ['image-only source', names]))
            index_label = 'scan index' if w['medium'] == 'scans' else 'PDF index'
            pages = dict.fromkeys(
                f"page {r['printed_page']}" if r['printed_page'] is not None
                else f"{index_label} {r['page_index']}" for r in w['regions']
            )
            location = ', '.join(pages)
            lines.append(f"- {w['medium']} · {location} · {names} · `{w['package']}`")
            figures_by_role = defaultdict(list)
            for ref in w['figure_references']:
                if (w['availability'] == 'image only' and ref['role'] == 'source listing'
                        and ref['regions'] == [ref['figure']]):
                    continue  # The detailed panel rows below already give this identifier.
                figures_by_role[ref['role']].append(ref['figure'])
            for role, figures in figures_by_role.items():
                label = 'Related figures' if role == 'related figure' else role.capitalize()
                lines.append(f'  - {label} · ' + ', '.join(f'`{figure}`' for figure in figures))
            if w['availability'] == 'image only':
                for region in w['regions']:
                    panel = f"  - `{region['region']}`"
                    if 'address_range' in region:
                        first_address, last_address = region['address_range']
                        panel += f" · row addresses {first_address}–{last_address}"
                    if 'printed_row_range' in region:
                        first_row, last_row = region['printed_row_range']
                        panel += f" · printed rows {first_row}–{last_row}"
                    lines.append(panel)
        lines.append('')
    (output / 'index.md').write_text('\n'.join(lines))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'work/source-listing-index')
    build(parser.parse_args().output)
