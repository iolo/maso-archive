"""Project individually reviewed, numbered PDF listing groups from pinned source rows."""
import argparse
import hashlib
import json
import re
from pathlib import Path

from tools.export_april_1984_logical_lines import apply_boundaries, build as export_april, logical_text

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_bytes())


def checked(path, pin):
    data = path.read_bytes()
    if len(data) != pin['bytes'] or hashlib.sha256(data).hexdigest() != pin['sha256']:
        raise ValueError(f'Changed input: {path}')
    return json.loads(data)


def project(data, corrections, group, joins, leading_companion=None, layout_rows=None):
    rows = [r for r in corrections['listing_line_index'] if r['listing_id'] == group]
    logical = [r for r in corrections['logical_listing_line_index'] if r['listing_id'] == group]
    if leading_companion is not None:
        prefix = rows[:len(leading_companion)]
        fragments = [data[r['utf8_byte_start']:r['utf8_byte_end_exclusive']].decode() for r in prefix]
        if fragments != leading_companion or any(r['row_kind'] != 'unnumbered' for r in prefix):
            raise ValueError(f'Leading companion differs from the physical rows: {group}')
        rows = rows[len(prefix):]
    rem_titles = {}
    if layout_rows:
        retained = []
        seen = set()
        for row in rows:
            row_id = row['line_id']
            if row_id not in layout_rows:
                retained.append(row)
                continue
            seen.add(row_id)
            title = layout_rows[row_id]
            raw = data[row['utf8_byte_start']:row['utf8_byte_end_exclusive']].decode()
            if (row['row_kind'] != 'unnumbered' and (title or row['row_kind'] != 'visual-blank')) or raw != title + '\n':
                raise ValueError(f'Layout row differs: {row_id}')
            if title:
                prior = retained[-1]
                prefix = data[prior['utf8_byte_start']:prior['utf8_byte_end_exclusive']].decode()
                if prefix.split()[1:] != ['REM'] or prior['line_id'] in rem_titles:
                    raise ValueError(f'Expected empty REM before heading: {row_id}')
                rem_titles[prior['line_id']] = title
        if seen != set(layout_rows):
            raise ValueError(f'Missing layout rows: {group}')
        rows = retained
    parts_key = 'physical_line_ids' if logical and 'physical_line_ids' in logical[0] else 'source_parts'
    if not logical or [r['line_id'] for r in rows] != [p for l in logical for p in l[parts_key]]:
        raise ValueError(f'Incomplete logical coverage: {group}')
    if set(joins) != {l['line_id'] for l in logical if len(l[parts_key]) > 1}:
        raise ValueError(f'Missing or obsolete join review: {group}')
    by_id = {r['line_id']: r for r in rows}
    output = []
    for line in logical:
        ids = line[parts_key]
        separators = joins.get(line['line_id'], [])
        if len(separators) != len(ids) - 1:
            raise ValueError(f'Unexpected separator count: {line["line_id"]}')
        parts = []
        for i, row_id in enumerate(ids):
            row = by_id[row_id]
            fragment = data[row['utf8_byte_start']:row['utf8_byte_end_exclusive']].decode().removesuffix('\n')
            blank_kept = i and isinstance(separators[i - 1], dict) and separators[i - 1].get('decision') == 'Keep'
            if (not fragment and not blank_kept) or '\n' in fragment or '\r' in fragment:
                raise ValueError(f'Invalid physical row: {row_id}')
            if i:
                decision = separators[i - 1]
                if isinstance(decision, dict) and decision.get('decision') in ('Keep', 'Uncertain') and decision.get('reason'):
                    parts.append('\n')
                elif isinstance(decision, dict) and decision.get('decision') == 'Join':
                    prefix = decision['indent']
                    separator = decision['separator']
                    if not prefix or prefix.strip(' ') or not fragment.startswith(prefix) or separator not in ('', ' '):
                        raise ValueError(f'Unexpected continuation indent: {row_id}')
                    fragment = fragment[len(prefix):]
                    parts.append(separator)
                elif decision in ('', ' '):
                    parts.append(decision)
                else:
                    raise ValueError(f'Unknown boundary decision: {row_id}')
            if row_id in rem_titles:
                fragment += ' ' + rem_titles[row_id]
            parts.append(fragment)
        output.append(''.join(parts))
    return '\n'.join(output) + '\n'


def project_physical_rows(data, corrections, group, spec, blocks):
    rows = [r for r in corrections['listing_line_index'] if r['listing_id'] == group]
    kinds = [r['row_kind'] for r in rows]
    if not rows or kinds != spec.get('row_kinds', [spec.get('row_kind', 'unnumbered')] * len(rows)):
        raise ValueError(f'Unexpected physical row kinds: {group}')
    parts = [data[r['utf8_byte_start']:r['utf8_byte_end_exclusive']].decode() for r in rows]
    text = ''.join(parts)
    group_record, = [g for g in corrections['listing_groups'] if g['listing_id'] == group]
    expected = ''.join(blocks[block_id] for block_id in group_record['block_ids'])
    if text != expected:
        raise ValueError(f'Physical rows differ from the selected code blocks: {group}')
    return apply_joins(text, spec, group)


def apply_joins(text, spec, group):
    for join in spec['joins']:
        old = join['match']
        occurrences = join.get('occurrences', 1)
        if (old.count('\n') != 1 or occurrences < 1 or text.count(old) != occurrences
                or '\n' in join['replacement']):
            raise ValueError(f'Unnumbered join evidence changed: {group}')
        text = text.replace(old, join['replacement'])
    return text


def reviewed_row_text(data, corrections, group, block_text):
    rows = [r for r in corrections['listing_line_index'] if r['listing_id'] == group]
    units = [u for u in corrections['logical_listing_line_index'] if u['listing_id'] == group]
    ordered = [i for unit in units for i in unit['physical_line_ids']]
    if not units or ordered != [r['line_id'] for r in rows] or len(set(ordered)) != len(ordered):
        raise ValueError(f'Incomplete reviewed row coverage: {group}')
    fragments = {}
    for row in rows:
        raw = data[row['utf8_byte_start']:row['utf8_byte_end_exclusive']].decode()
        if raw != row['text']:
            raise ValueError(f'Physical text differs: {row["line_id"]}')
        fragments[row['line_id']] = raw
    if ''.join(fragments.values()) != block_text:
        raise ValueError(f'Physical rows differ from the reader blocks: {group}')
    lines = []
    for unit in units:
        line = ''.join(fragments[i].removesuffix('\n') for i in unit['physical_line_ids'])
        if line != unit['logical_text'] or '\n' in line:
            raise ValueError(f'Logical reading differs: {unit["line_id"]}')
        lines.append(line)
    return '\n'.join(lines) + '\n'


def apple_assembler_source(text, rows):
    if ''.join(row['text'] for row in rows) != text:
        raise ValueError('Apple assembler printout differs from indexed rows')
    lines = []
    for row in rows:
        kind = row['row_kind']
        if kind == 'visual-blank' and row['text'] == '\n':
            continue
        if kind in ('source-file-header', 'object-file-header'):
            continue
        _, object_bytes, number, label, opcode, operand, comment = row['text'].removesuffix('\n').split('\t')
        if kind == 'byte-continuation':
            if any((number, label, opcode, operand, comment)) or not bytes.fromhex(object_bytes):
                raise ValueError(f'Unexpected object continuation: {row["line_id"]}')
            continue
        if kind != 'numbered' or int(number) != len(lines) + 1:
            raise ValueError(f'Unexpected source row: {row["line_id"]}')
        if not any((label, opcode, operand)):
            lines.append(comment)
        else:
            lines.append('\t'.join((label, opcode, operand, comment)).rstrip('\t'))
    return '\n'.join(lines) + '\n'


def numbered_assembly_source(text, entries, spaces):
    physical = []
    statements = []
    for entry in entries:
        rows = [r['transcription_excerpt'] for r in entry['physical_fragments']]
        physical.extend(rows)
        number, statement = rows[0].split(' ', 1)
        if number != entry['printed_line_number']:
            raise ValueError(f'Assembly line number differs: {number}')
        separator = ' ' if number in spaces else ''
        statements.append(separator.join([statement, *rows[1:]]))
    if physical != text.splitlines():
        raise ValueError('Assembly fragments differ from the printed listing')
    return '\n'.join(statements) + '\n'


def assembly_from_indexed_rows(text, corrections, blocks):
    rows = [r for r in corrections['assembly_row_index'] if r['block_id'] in blocks]
    if text.splitlines() != [r['transcription_excerpt'] for r in rows]:
        raise ValueError('Assembly row index differs from the printed panels')
    source_fields = {}
    for field in corrections['assembly_field_index']:
        if not field.get('blank') and field['field'] in ('directive', 'instruction', 'mnemonic', 'label', 'operand', 'comment'):
            key = field['block_id'], field.get('transcription_row', field.get('physical_row'))
            source_fields.setdefault(key, []).append(field)
    statements = []
    for row in rows:
        key = row['block_id'], row.get('transcription_row', row.get('physical_row'))
        first = min(source_fields[key], key=lambda field: field['utf8_byte_start'])
        offset = first['utf8_byte_start'] - row['utf8_byte_start']
        statement = row['transcription_excerpt'].encode()[offset:].decode()
        if offset < 0 or not statement.startswith(first['transcription_excerpt']):
            raise ValueError(f'Assembly source field differs: {key}')
        statements.append(statement)
    return '\n'.join(statements) + '\n'


def assembly_source_fields(text, corrections, block):
    rows = [r for r in corrections['assembly_physical_row_index'] if r['block_id'] == block]
    headers = [r for r in corrections['assembly_header_index'] if r['block_id'] == block]
    ordered = sorted(rows + headers, key=lambda r: r['utf8_byte_start'])
    if text.splitlines() != [r['transcription_excerpt'] for r in ordered]:
        raise ValueError(f'Assembly printout differs from archived rows: {block}')
    fields = {}
    for field in corrections['assembly_column_field_index']:
        if field['block_id'] == block and field['field'] in ('label', 'mnemonic', 'operand', 'comment'):
            fields.setdefault(field['source_line_number'], []).append(field)
    statements = []
    for row in rows:
        if row['unnumbered_continuation']:
            continue
        first = fields[row['source_line_number']][0]
        offset = first['utf8_byte_start'] - row['utf8_byte_start']
        statement = row['transcription_excerpt'].encode()[offset:].decode()
        if not statement.startswith(first['transcription_excerpt']):
            raise ValueError(f'Assembly source field differs: {block}')
        statements.append(statement)
    return '\n'.join(statements) + '\n'


def assembly_statement_columns(text, rows):
    if text.splitlines() != [row['text'] for row in rows]:
        raise ValueError('Assembler printout differs from indexed rows')
    lines = []
    for row in rows:
        address, data, number, statement, comment = row['text'].split('\t')
        kind = row['assembly_row_kind']
        if kind == 'source-header' and not any((address, data, number, comment)):
            continue
        if kind == 'machine-byte-wrap' and not any((number, statement, comment)) and bytes.fromhex(data):
            continue
        if kind != 'numbered-source-line' or int(number) != row['printed_line'] or not statement:
            raise ValueError(f'Unexpected assembler source row: {row["line_id"]}')
        lines.append(statement + ('\t' + comment if comment else ''))
    return '\n'.join(lines) + '\n'


def indexed_assembly_columns(text, rows, cycle_table):
    if ''.join(row['text'] for row in rows) != text:
        raise ValueError('Indexed assembly columns differ from the printout')
    lines = []
    for row in rows:
        kind = row['row_kind']
        if cycle_table and kind in ('cycle-column-header', 'cycle-or-loop-annotation', 'loop-annotation'):
            continue
        if kind not in ('numbered', 'numbered-blank'):
            raise ValueError(f'Unexpected source row: {row["line_id"]}')
        fields = row['text'].removesuffix('\n').split('\t')
        if len(fields) != (6 if cycle_table else 7) or int(fields[0]) != row['printed_line']:
            raise ValueError(f'Unexpected assembler columns: {row["line_id"]}')
        source = fields[1:4] if cycle_table else fields[3:]
        lines.append('\t'.join(source).rstrip('\t'))
    return '\n'.join(lines) + '\n'


def assembler_source(text, units):
    rows = text.splitlines(keepends=True)
    lines = []
    offset = 0
    for unit in units:
        count = len(unit['physical_line_ids'])
        group = rows[offset:offset + count]
        if not group or ''.join(group).removesuffix('\n') != unit['logical_text']:
            raise ValueError(f'Assembler source group changed: {unit["line_id"]}')
        number, _, _, *fields = group[0].removesuffix('\n').split('\t')
        if len(fields) != 4 or int(number) != unit['printed_line']:
            raise ValueError(f'Assembler columns changed: {unit["line_id"]}')
        for continuation in group[1:]:
            index, address, data, *tail = continuation.removesuffix('\n').split('\t')
            if index or not address or not bytes.fromhex(data) or tail != ['', '', '', '']:
                raise ValueError(f'Expected an object-byte continuation: {unit["line_id"]}')
        while fields and fields[-1] == '':
            fields.pop()
        lines.append('\t'.join(fields))
        offset += count
    if offset != len(rows):
        raise ValueError('Incomplete assembler printout coverage')
    return '\n'.join(lines) + '\n'


def indexed_fortran_source(text, corrections, block):
    if 'fortran_physical_source_index' in corrections:
        rows = [r for r in corrections['fortran_physical_source_index']
                if r['physical_source_row']['block_id'] == block]
        if text.splitlines() != [r['physical_source_row']['transcription_excerpt'] for r in rows]:
            raise ValueError(f'FORTRAN printout differs from indexed source: {block}')
        lines = []
        for ordinal, row in enumerate(rows, 1):
            if ordinal != row['source_ordinal']:
                raise ValueError(f'Unexpected FORTRAN source ordinal: {block}/{ordinal}')
            label = row['label']
            if row['source_blank']:
                lines.append('')
            else:
                prefix = label.ljust(5) if label == '*' else label.rjust(5)
                lines.append(prefix + (row['continuation'] or ' ') + row['source_text'])
        return '\n'.join(lines) + '\n'
    rows = [r for r in corrections['fortran_physical_row_index'] if r['block_id'] == block]
    if [r['transcription_excerpt'] for r in rows] != text.splitlines():
        raise ValueError(f'FORTRAN printout differs from indexed rows: {block}')
    fields = {}
    for index in ('fortran_field_index', 'fortran_depth_gutter_index', 'fortran_statement_label_index',
                  'fortran_comment_marker_index', 'fortran_continuation_column_index'):
        for field in corrections[index]:
            if field['block_id'] == block:
                key = (field['physical_source_row'], field.get('field', 'continuation'))
                if key in fields:
                    raise ValueError(f'Duplicate FORTRAN field: {key}')
                fields[key] = field['transcription_excerpt']
    output = []
    for row in rows:
        number = row['physical_source_row']
        if fields[number, 'compiler-physical-row-ordinal'] != str(number):
            raise ValueError(f'FORTRAN ordinal differs: {number}')
        if (number, 'FORTRAN-comment-marker') in fields:
            line = fields[number, 'FORTRAN-comment-marker'] + ' ' + fields[number, 'comment-text']
        elif (number, 'continuation') in fields:
            line = '     ' + fields[number, 'continuation'] + fields[number, 'continuation-statement-fragment']
        elif (number, 'statement') in fields:
            label = fields.get((number, 'FORTRAN-statement-label'), '')
            line = label.rjust(5) + ' ' + fields[number, 'statement']
        else:
            gutter = fields.get((number, 'compiler-depth-gutter'), '')
            if row['transcription_excerpt'].split() != (gutter + ' ' + str(number)).split():
                raise ValueError(f'Unclassified FORTRAN row: {number}')
            line = ''
        output.append(line)
    return '\n'.join(output) + '\n'


def fixed_form_source(text, spec):
    header, *rows = text.splitlines()
    if header != spec['compiler_header'] or len(rows) != spec['compiler_rows']:
        raise ValueError('Compiler printout extent changed')
    lines = []
    for index, row in enumerate(rows):
        printed_index, offset, field, statement = row.split('\t')
        if printed_index != f'{index}.' or not offset.isdecimal():
            raise ValueError(f'Unexpected compiler columns: {row}')
        if str(index) in spec['continuations']:
            if field != spec['continuations'][str(index)] or len(field) != 1:
                raise ValueError(f'Unexpected continuation field: {row}')
            prefix = '     ' + field
        else:
            if field and (not field.isdecimal() or len(field) > 5):
                raise ValueError(f'Unexpected statement label: {row}')
            prefix = field.rjust(5) + ' '
        lines.append(prefix + statement)
    return '\n'.join(lines) + '\n'


def project_numbered_panels(spec, corrections, folder):
    index = spec.get('panel_index', 'source_listing_panels')
    records = {None: corrections}
    pins = {s['name']: s['original_corrections'] for s in corrections.get('segments', [])
            if 'original_corrections' in s}
    output = []
    for panel in spec['panels']:
        segment = panel.get('segment')
        if segment not in records:
            pin = pins[segment]
            records[segment] = checked(folder / pin['path'], pin)
        source, = (r for r in records[segment][index] if r['region_id'] == panel['region'])
        if source['scan']['sha256'] != panel['sha256']:
            raise ValueError(f"Changed source panel: {panel['region']}")
        if 'transcript' in panel:
            rows = panel['transcript']
            if 'source_dump_addresses' in source:
                dump = rows[-source['source_dump_rows']:]
                cells = [row.split('- ', 1) for row in dump]
                if ([address for address, _ in cells] != source['source_dump_addresses']
                        or sum(len(bytes.fromhex(data)) for _, data in cells) != source['source_dump_bytes']
                        or len([row for row in rows[:-len(dump)] if row]) != source.get('source_command_lines', 0)):
                    raise ValueError(f"Dump layout differs: {panel['region']}")
            elif ('source_physical_text_rows' in source
                  and sum(bool(row) for row in rows) != source['source_physical_text_rows']):
                raise ValueError(f"Transcript row count differs: {panel['region']}")
            if panel.get('joins'):
                rows = apply_joins('\n'.join(rows), panel, panel['region']).split('\n')
            output.extend(rows)
            continue
        numbers = source.get('printed_number_labels')
        if numbers is None:
            numbers = range(source['first_printed_number'], source['last_printed_number'] + 1,
                            source['printed_number_step'])
        if 'scan_assembly_columns' not in spec:
            output.extend(panel.get('heading', []))
        for number, entry in zip(numbers, panel['lines'], strict=True):
            if isinstance(entry, str):
                line = entry
            else:
                line, *rest = entry['rows']
                for separator, fragment in zip(entry['separators'], rest, strict=True):
                    if separator not in ('', ' ', '\n'):
                        raise ValueError(f'Invalid separator on line {number}')
                    line += separator + fragment
            label, _, _ = line.partition(' ')
            if not label.isascii() or not label.isdigit() or int(label) != number:
                raise ValueError(f'Expected line {number} in {panel["region"]}')
            output.append(line)
        if 'scan_assembly_columns' not in spec:
            output.extend(panel.get('trailer', []))
    text = '\n'.join(output) + '\n'
    if spec.get('joins'):
        text = apply_joins(text, spec, spec['anchor'])
    return text, len(text.splitlines())


def numbered_rem_source(text, number_range, listing):
    first, last, step = number_range
    statements = []
    for number, row in zip(range(first, last + 1, step), text.splitlines(), strict=True):
        prefix = f"{number} '"
        if not row.startswith(prefix):
            raise ValueError(f'{listing}: unexpected assembly wrapper on {number}')
        statements.append(row[len(prefix):])
    return '\n'.join(statements) + '\n'


def forth_definition_source(text, listing):
    rows = text.splitlines()
    statements = []
    for index, row in enumerate(rows):
        prompt = 'C ' if index else 'F '
        if not row.startswith(prompt):
            raise ValueError(f'{listing}: unexpected Forth prompt')
        statements.append(row[len(prompt):].split('  ←', 1)[0])
    if not statements or not statements[0].startswith(': ') or not statements[-1].endswith(';'):
        raise ValueError(f'{listing}: incomplete Forth definition')
    return '\n'.join(statements) + '\n'


def checksum_basic_source(text, listing):
    statements = []
    previous = -1
    for row in text.splitlines():
        match = re.fullmatch(r'[0-9A-F]{1,2}-((\d+) .*)', row)
        if not match or int(match[2]) <= previous:
            raise ValueError(f'{listing}: unexpected BASIC checksum row')
        previous = int(match[2])
        statements.append(match[1])
    return '\n'.join(statements) + '\n'


def source_with_preamble(text, layout, group):
    preamble = layout.get('preamble', '')
    if not text.startswith(preamble):
        raise ValueError(f'Listing preamble differs: {group}')
    return preamble + scan_assembly_source(text[len(preamble):], layout)


def split_source_rows(text, spec, group):
    for suffix in spec.get('split_before', []):
        marker = ' ' + suffix + '\n'
        if not suffix or '\n' in suffix or text.count(marker) != 1:
            raise ValueError(f'Source line split differs: {group}')
        text = text.replace(marker, '\n' + suffix + '\n')
    return text


def copy_con_input_rows(text, command, group):
    rows = text.splitlines()
    if not command.lower().startswith('b>copy con ') or rows.count(command) != 1:
        raise ValueError(f'{group}: missing or ambiguous COPY CON command')
    start = rows.index(command) + 1
    end = rows.index('^Z', start)
    if end == start or any(row.startswith('B>') for row in rows[start:end]):
        raise ValueError(f'{group}: incomplete COPY CON input')
    return start + 1, end


def select_panel_rows(text, span, group):
    first, last = span
    rows = text.splitlines(keepends=True)
    if not 1 <= first <= last <= len(rows):
        raise ValueError(f'Invalid panel row range: {group}')
    return ''.join(rows[first - 1:last])


def assemble_block_text(ids, parts, spec, group):
    for block_id, overlap in spec.get('repeated_panel_rows', {}).items():
        index = ids.index(block_id)
        if index == 0 or not overlap or not parts[index - 1].endswith(overlap) or not parts[index].startswith(overlap):
            raise ValueError(f'Repeated panel rows differ: {block_id}')
        parts[index] = parts[index][len(overlap):]
    if spec.get('block_rows'):
        text = '\n'.join(part.removesuffix('\n') for part in parts) + '\n'
    else:
        text = ''.join(parts)
    return text


def scan_assembly_source(text, layout):
    statements = []
    continuations = 0
    ordinal = layout.get('first')
    source_rows = 0
    continuation_pattern = layout.get('continuation_pattern', r'     [0-9A-F]{4} (?:[0-9A-F]{2}){1,4}')
    for row in text.splitlines():
        if not row and layout.get('skip_blank_rows'):
            continue
        if not row and layout.get('keep_blank_rows'):
            statements.append(row)
            continue
        if layout.get('object_continuations') and re.fullmatch(continuation_pattern, row):
            continuations += 1
            continue
        unnumbered = layout.get('unnumbered_source_row', {})
        if ordinal in unnumbered.get('ordinals', []) and row == unnumbered['printed']:
            statements.append(row.lstrip())
            source_rows += 1
            ordinal += layout.get('step', 1)
            continue
        prefix = re.match(layout['prefix'], row)
        while ordinal in layout.get('missing_ordinals', []):
            ordinal += layout.get('step', 1)
        if prefix and layout.get('variable_step') and source_rows:
            actual = int(prefix['ordinal'])
            if actual >= ordinal:
                ordinal = actual
        ordinal = layout.get('restart_at_row', {}).get(str(source_rows + 1), ordinal)
        expected = layout.get('printed_ordinals', {}).get(str(ordinal), ordinal)
        if prefix is None or (expected is not None and int(prefix['ordinal']) != expected):
            raise ValueError(f'Unexpected assembly columns at ordinal {ordinal}: {row}')
        start = layout.get('source_column', prefix.end())
        if row[prefix.end():start].strip() or prefix.end() > start:
            raise ValueError(f'Unexpected assembly gutter at ordinal {ordinal}: {row}')
        statements.append(row[start:])
        source_rows += 1
        if ordinal is not None:
            ordinal += layout.get('step', 1)
    if source_rows != layout['rows'] or continuations != layout.get('object_continuations', 0):
        raise ValueError('Assembly printout extent changed')
    return '\n'.join(statements) + '\n'


def export_reading_items(plan, output, reader):
    catalog = ROOT / 'metadata/catalog/scan-restoration' / plan['volume']
    selected = {}
    if plan.get('whole_issue_selection'):
        selection_pin = read(catalog.with_name(plan['volume'] + '-whole-issue.json'))['component_selection']
        selection = checked(ROOT / selection_pin['path'], selection_pin)
        for pin in selection['page_store_articles']:
            package = checked(ROOT / pin['path'], pin)
            selected[package['toc_entry_id'].rsplit('-', 1)[1]] = package
    counts = {}
    for key, groups in plan['articles'].items():
        if plan.get('whole_issue_selection'):
            descriptor = selected[key]
            inputs = {item['path']: item for item in descriptor['input_files']}
            folder = Path(descriptor['article_directory'])
            descriptor = {**descriptor, **{name: inputs[str(folder / (name + '.json'))]
                                          for name in ('map', 'reading')}}
        else:
            descriptor = read(catalog / f'{key}.json')
        mapping, reading = [checked(ROOT / descriptor[k]['path'], descriptor[k])
                            for k in ('map', 'reading')]
        code = {i['id']: i for i in reading['items'] if i['kind'] == 'code'}
        prose = {i['id']: i['text'] for i in reading['items'] if i['kind'] == 'prose'}
        used = []
        sliced = {}
        slices_by_group = {}
        for group, spec in groups.items():
            slices = spec.get('item_slices', {})
            if 'item_rows' in spec:
                item, = spec['items']
                slices = {item: spec['item_rows']}
            ids = spec.get('items', [])
            if not slices.keys() <= set(ids):
                raise ValueError(f'{key}/{group}: unknown sliced item')
            slices_by_group[group] = slices
            used.extend(item for item in ids if item not in slices)
            for item, (first, last) in slices.items():
                if first != sliced.get(item, 0) + 1 or last < first:
                    raise ValueError(f'{key}/{item}: overlapping or missing reader rows')
                sliced[item] = last
        for item, last in sliced.items():
            if last != len(code[item]['text'].splitlines()):
                raise ValueError(f'{key}/{item}: incomplete reader row coverage')
            used.append(item)
        if sorted(used) != sorted(code):
            raise ValueError(f'{key}: incomplete or duplicate reader code')
        regions = {r['id'] for r in mapping['regions'] if r['kind'] == 'code'}
        mixed = set(plan.get('mixed_prose_regions', {}).get(key, []))
        if not mixed.issubset({r['id'] for r in mapping['regions'] if r['kind'] == 'prose'}):
            raise ValueError(f'{key}: unknown mixed prose region')
        prose_examples = set(plan.get('prose_example_items', {}).get(key, []))
        if not prose_examples.issubset(prose):
            raise ValueError(f'{key}: unknown prose example')
        prose_regions = {r for item in reading['items'] if item['id'] in prose_examples
                         for r in item['region_ids']}
        figure_code = set(plan.get('figure_code_regions', {}).get(key, []))
        if not figure_code.issubset({r['id'] for r in mapping['regions'] if r['kind'] == 'figure'}):
            raise ValueError(f'{key}: unknown figure containing code')
        if regions | mixed | figure_code != prose_regions | {r for item in code.values() for r in item['region_ids']}:
            raise ValueError(f'{key}: incomplete mapped code coverage')
        entries = []
        for group, spec in groups.items():
            if 'corrected_from' in spec:
                original, = (entry for entry in entries if entry['file'] == spec['corrected_from'])
                ids = original['blocks']
                correction = spec['correction']
                record = read(catalog.parent / correction['volume'] / (correction['article'] + '.json'))
                reference = checked(ROOT / record['reading']['path'], record['reading'])
                item_ids = correction['items'] if 'items' in correction else [correction['item']]
                witnesses = [i for i in reference['items'] if i['id'] in item_ids]
                if not witnesses or [i['id'] for i in witnesses] != item_ids:
                    raise ValueError(f'{key}/{group}: missing or reordered erratum items')
                if 'row_edits' in spec:
                    item, = witnesses
                    if item['text'].rstrip('\n') != correction['witness']:
                        raise ValueError(f'{key}/{group}: erratum wording changed')
                    edits = spec['row_edits']
                else:
                    if any(i['kind'] != 'code' for i in witnesses):
                        raise ValueError(f'{key}/{group}: expected replacement code')
                    replacement = '\n'.join(logical_text([i], correction).rstrip('\n') for i in witnesses)
                    if 'replace_suffix' in spec:
                        row, = spec['replace_rows']
                        suffix = spec['replace_suffix']
                        if not suffix or not row.endswith(suffix) or '\n' in replacement:
                            raise ValueError(f'{key}/{group}: invalid single-line erratum')
                        replacement = row[:-len(suffix)] + replacement
                    before = (original['text'].splitlines() if spec.get('replace_entire_listing')
                              else spec['replace_rows'])
                    edits = [{'before': before, 'after': replacement.split('\n')}]
                framed = '\n' + original['text']
                for edit in edits:
                    before = '\n' + '\n'.join(edit['before']) + '\n'
                    after = '\n' + '\n'.join(edit['after']) + '\n'
                    if framed.count(before) != 1:
                        raise ValueError(f'{key}/{group}: correction target missing or ambiguous')
                    framed = framed.replace(before, after)
                text = framed[1:]
            elif 'assembly_printout' in spec:
                original, = (entry for entry in entries if entry['file'] == spec['assembly_printout'])
                ids = original['blocks']
                text = scan_assembly_source(original['text'], spec['scan_assembly_columns'])
            elif 'copy_con' in spec:
                session, = (entry for entry in entries if entry['file'] == spec['session'])
                ids = session['blocks']
                first, last = copy_con_input_rows(session['text'], spec['copy_con'], group)
                text = '\n'.join(session['text'].splitlines()[first - 1:last]) + '\n'
            elif 'figure_rows' in spec:
                items = reading['items']
                if 'caption' in spec:
                    ids = [spec['caption']]
                    position, = (i for i, item in enumerate(items) if item['id'] == spec['caption']
                                 and item['kind'] == 'caption')
                    figure = items[position + 1]
                else:
                    figure, = (item for item in items if item['kind'] == 'figure'
                               and item['region_ids'] == [spec['region']])
                    ids = ['figure:' + spec['region']]
                if figure['kind'] != 'figure' or figure['region_ids'] != [spec['region']]:
                    raise ValueError(f'{key}/{group}: figure differs from listing reference')
                region, = (r for r in mapping['regions'] if r['id'] == spec['region'])
                page, = (p for p in mapping['pages'] if p['source_index'] == region['source_index'])
                image = page['image']
                if hashlib.sha256((ROOT / image['path']).read_bytes()).hexdigest() != image['sha256']:
                    raise ValueError(f'{key}/{group}: figure source page changed')
                text = '\n'.join(spec['figure_rows']) + '\n'
                if 'input_evidence' in spec:
                    evidence = spec['input_evidence']
                    if not evidence['excerpt'] or prose[evidence['block']].count(evidence['excerpt']) != 1:
                        raise ValueError(f'{key}/{group}: figure keystroke explanation changed')
                if spec.get('from_figure_caption') and ('\n' + figure['caption'] + '\n').count('\n' + text) != 1:
                    raise ValueError(f'{key}/{group}: missing or ambiguous rows in figure caption')
                text = apply_boundaries(text, spec.get('boundaries', []))
            elif 'prose_rows' in spec:
                ids = [spec['block']]
                rows = prose[spec['block']].splitlines()
                first, last = spec['prose_rows']
                if not 1 <= first <= last <= len(rows):
                    raise ValueError(f'{key}/{group}: invalid prose row range')
                text = logical_text([{'text': '\n'.join(rows[first - 1:last])}], spec)
            elif 'excerpt' in spec:
                ids = [spec['block']]
                excerpt = spec['excerpt']
                if not excerpt or prose[spec['block']].count(excerpt) != 1:
                    raise ValueError(f'{key}/{group}: missing or ambiguous prose excerpt')
                text = logical_text([{'text': excerpt}], spec)
            else:
                ids = spec['items']
                if not ids or ids != [i for i in code if i in ids]:
                    raise ValueError(f'{key}/{group}: missing or reordered reader items')
                items = []
                for item in ids:
                    if item in slices_by_group[group]:
                        first, last = slices_by_group[group][item]
                        rows = code[item]['text'].splitlines()[first - 1:last]
                        items.append({'text': '\n'.join(rows)})
                    else:
                        items.append(code[item])
                text = logical_text(items, spec)
                if 'scan_assembly_columns' in spec:
                    text = scan_assembly_source(text, spec['scan_assembly_columns'])
                if 'logical_joins' in spec:
                    text = apply_joins(text, {'joins': spec['logical_joins']}, group)
                if spec.get('forth_definition'):
                    text = forth_definition_source(text, f'{key}/{group}')
                if spec.get('basic_checksum_prefix'):
                    text = checksum_basic_source(text, f'{key}/{group}')
                if 'numbered_rem_source' in spec:
                    text = numbered_rem_source(text, spec['numbered_rem_source'], f'{key}/{group}')
            path = output / key / f"{spec.get('basename', group)}.{spec['format']}"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())
            counts[f'{key}/{group}'] = len(text.splitlines())
            entries.append(dict(blocks=ids, file=path.name, text=text, row=1))
        if reader is not None:
            reader['scan-' + descriptor['toc_entry_id']] = entries
    return counts


def export(plan, output, reader=None):
    source = plan.get('source', 'pdf')
    if source not in ('pdf', 'scans'):
        raise ValueError(f'Unknown paper source: {source}')
    volume = ROOT / 'archive' / source / plan['volume']
    if source == 'scans' and plan.get('layout') == 'reading-items':
        return export_reading_items(plan, output, reader)
    storage = read(volume / 'reference/storage.json')
    if source == 'scans':
        pin = storage['selection']
        selection = checked(ROOT / pin['path'], pin)
        descriptors = {Path(r['path']).stem: r for r in selection['page_store_articles']}
    else:
        pin = storage['recipe']
        recipe = checked(ROOT / pin['path'], pin)
        descriptors = {Path(r['descriptor']['path']).stem: r['descriptor'] for r in recipe['articles']}
    pdf_witness = {}
    if plan.get('pdf_witness'):
        pdf_witness = read(ROOT / f'metadata/catalog/logical-lines/{plan["volume"]}.json')['articles']
    counts = {}
    for key, groups in plan['articles'].items():
        pin = descriptors[key]
        descriptor = checked(ROOT / pin['path'], pin)
        folder = volume / 'restoration/whole-issue/articles' / key
        files = {f['path']: f for f in descriptor['files']}
        article = checked(folder / 'article.json', files['article.json'])
        corrections = checked(folder / 'corrections.json', files['corrections.json'])
        blocks = {b['id']: b['text'] for b in article['blocks'] if b['kind'] == 'code'}
        order = plan.get('reference_block_order', {}).get(key, list(blocks))
        if sorted(order) != sorted(blocks):
            raise ValueError(f'Invalid reference block order: {key}')
        data = ''.join(blocks[i] for i in order).encode()
        downloads = [d for d in article['downloads'] if d['path'] == 'listing.txt']
        if (data or downloads) and [hashlib.sha256(data).hexdigest()] != [d['sha256'] for d in downloads]:
            raise ValueError(f'Code blocks differ from the reference download: {key}')
        source_groups = {(g.get('listing_id') or g.get('id') or g['group_id']): g
                         for g in corrections.get('listing_groups', [])}
        entries = []
        for group, joins in groups.items():
            if 'pdf_wraps' in joins:
                reference = pdf_witness[key][joins['pdf_wraps']]
                joins = {**joins, 'joins': reference['joins']}
            if 'numbered_panels_from' in joins:
                joins = {**groups[joins['numbered_panels_from']], **joins}
            spec = joins
            if spec.get('projection') == 'reviewed-row-text':
                ids = source_groups[group]['block_ids']
                text = reviewed_row_text(data, corrections, group, ''.join(blocks[i] for i in ids))
                extension = spec['format']
                count = len(text.splitlines())
            elif 'figure_panels' in spec:
                panels = spec['figure_panels']
                region_ids = [panel['region'] for panel in panels]
                wanted = {(r,) for r in region_ids}
                figures = [f for f in article['figures'] if tuple(f['region_ids']) in wanted]
                if not panels or [f['region_ids'][0] for f in figures] != region_ids:
                    raise ValueError(f'{key}/{group}: figure panels missing, duplicated or out of order')
                rows = []
                for figure, panel in zip(figures, panels, strict=True):
                    if figure['asset']['sha256'] != panel['sha256'] or not panel['transcript']:
                        raise ValueError(f'{key}/{group}: changed panel or empty transcription')
                    physical = '\n'.join(panel['transcript'])
                    if panel.get('joins'):
                        physical = apply_joins(physical, panel, panel['region'])
                    if panel.get('omit_rows'):
                        physical = logical_text([{'text': physical}], panel).removesuffix('\n')
                    rows.extend(physical.split('\n'))
                text = '\n'.join(rows) + '\n'
                if spec.get('joins'):
                    text = apply_joins(text, spec, group)
                if spec.get('boundaries'):
                    text = logical_text([{'text': text}], spec)
                count = len(text.splitlines())
                extension = spec['format']
            elif 'panels' in spec:
                if spec['anchor'] not in {b['id'] for b in article['blocks']}:
                    raise ValueError(f'Missing reader anchor: {group}')
                text, count = project_numbered_panels(spec, corrections, folder)
                if 'scan_assembly_columns' in spec:
                    text = scan_assembly_source(text, spec['scan_assembly_columns'])
                    count = len(text.splitlines())
                extension = spec['format']
            elif 'blocks' in spec:
                ids = spec['blocks']
                if not ids or len(ids) != len(set(ids)):
                    raise ValueError(f'Expected distinct source blocks: {group}')
                if spec.get('block_kind') == 'prose':
                    panels = [b for b in article['blocks'] if b['kind'] == 'prose' and b['id'] in ids]
                    if [b['id'] for b in panels] != ids:
                        raise ValueError(f'Prose panel order differs: {group}')
                    parts = [b['text'] for b in panels]
                    if 'excerpt' in spec:
                        source_text, = parts
                        excerpt = spec['excerpt']
                        if not excerpt or source_text.count(excerpt) != 1:
                            raise ValueError(f'Missing or ambiguous prose excerpt: {group}')
                        parts = [excerpt]
                else:
                    parts = [blocks[block_id] for block_id in ids]
                text = assemble_block_text(ids, parts, spec, group)
                if 'preceding_prose_suffix' in spec:
                    prefix = spec['preceding_prose_suffix']
                    source, = (b for b in article['blocks'] if b['id'] == prefix['block']
                               and b['kind'] == 'prose')
                    if not source['text'].rstrip('\n').endswith('\n' + prefix['text']):
                        raise ValueError(f'Preceding listing fragment differs: {group}')
                    text = prefix['text'] + '\n' + text
                if 'panel_rows' in spec:
                    text = select_panel_rows(text, spec['panel_rows'], group)
                if 'start_at_row' in spec:
                    pivot = spec['start_at_row']
                    rows = text.rstrip('\n').split('\n')
                    if rows.count(pivot['first']) != 1:
                        raise ValueError(f'Ambiguous column boundary: {group}')
                    first = rows.index(pivot['first'])
                    if not first or rows[first - 1] != pivot['previous'] or rows[-1] != pivot['last']:
                        raise ValueError(f'Column boundary differs: {group}')
                    text = '\n'.join(rows[first:] + rows[:first]) + '\n'
                for annotation in spec.get('row_prefixes', []):
                    rows = text.splitlines(keepends=True)
                    index = annotation['row'] - 1
                    prefix = annotation['prefix']
                    if not prefix or not 0 <= index < len(rows) or not rows[index].startswith(prefix):
                        raise ValueError(f'Printed row prefix differs: {group}')
                    rows[index] = rows[index][len(prefix):]
                    text = ''.join(rows)
                text = apply_joins(text, spec, group)
                if 'annotation_suffixes' in spec or 'omit_rows' in spec:
                    text = logical_text([{'text': text}], spec)
                elif spec.get('boundaries'):
                    text = apply_boundaries(text, spec['boundaries'])
                if spec.get('final_newline') and not text.endswith('\n'):
                    text += '\n'
                if 'scan_assembly_columns' in spec:
                    layout = spec['scan_assembly_columns']
                    text = source_with_preamble(text, layout, group)
                if 'logical_joins' in spec:
                    text = apply_joins(text, {'joins': spec['logical_joins']}, group)
                text = split_source_rows(text, spec, group)
                if 'numbered_segments' in spec:
                    segments = spec['numbered_segments']
                    if ids != [block for name in segments for block in source_groups[name]['block_ids']]:
                        raise ValueError(f'Segment order differs from the reader blocks: {group}')
                    text = ''.join(project(data, corrections, name, boundaries)
                                   for name, boundaries in segments.items())
                if 'assembly_columns' in spec:
                    rows = [r for r in corrections['listing_line_index'] if r['listing_id'] == group]
                    if spec['assembly_columns'] == 'statement-comment':
                        text = assembly_statement_columns(text, rows)
                    else:
                        text = indexed_assembly_columns(text, rows, spec['assembly_columns'] == 'cycles')
                if 'apple_assembler_group' in spec:
                    rows = [r for r in corrections['listing_line_index']
                            if r['listing_id'] == spec['apple_assembler_group']]
                    text = apple_assembler_source(text, rows)
                if 'assembler_group' in spec:
                    units = [u for u in corrections['logical_listing_line_index']
                             if u['listing_id'] == spec['assembler_group']]
                    text = assembler_source(text, units)
                if 'numbered_assembly_index' in spec:
                    text = numbered_assembly_source(text, corrections[spec['numbered_assembly_index']],
                                                    spec['space_at_wrap'])
                if spec.get('indexed_assembly_rows'):
                    text = assembly_from_indexed_rows(text, corrections, ids)
                if spec.get('indexed_source_statement'):
                    headers = [r['transcription_excerpt'] for r in corrections['assembly_header_index']
                               if r['block_id'] in ids]
                    rows = [r for r in corrections['assembly_statement_index'] if r['source']['block_id'] in ids]
                    if text.splitlines() != headers + [r['source']['transcription_excerpt'] for r in rows]:
                        raise ValueError(f'Assembly statement index differs from the printout: {group}')
                    text = ''.join(r['source_statement']['transcription_excerpt'] + '\n' for r in rows)
                if spec.get('indexed_assembly_fields'):
                    block, = ids
                    text = assembly_source_fields(text, corrections, block)
                if spec.get('indexed_fortran'):
                    block, = ids
                    text = indexed_fortran_source(text, corrections, block)
                if 'compiler_header' in spec:
                    text = fixed_form_source(text, spec)
                extension = spec['format']
                count = len(text.splitlines())
            elif 'block' in joins:
                block, = [b for b in article['blocks'] if b['id'] == joins['block']]
                rows = block['text'].splitlines()
                first, last = joins['rows']
                if not 1 <= first <= last <= len(rows):
                    raise ValueError(f'Invalid source rows: {group}')
                rows = rows[first - 1:last]
                if 'prompts' in joins:
                    for i, prefix in enumerate(joins['prompts']):
                        if not rows[i].startswith(prefix):
                            raise ValueError(f'Prompt differs: {group}')
                        rows[i] = rows[i][len(prefix):]
                text = apply_joins('\n'.join(rows) + '\n', joins, group)
                text = apply_boundaries(text, joins.get('boundaries', []))
                extension = joins['format']
                count = len(text.splitlines())
            elif 'format' in joins and isinstance(joins.get('boundaries', []), list):
                extension = joins['format']
                text = project_physical_rows(data, corrections, group, joins, blocks)
                text = apply_boundaries(text, joins.get('boundaries', []))
                count = len(text.splitlines())
            else:
                extension = joins.get('format', 'bas')
                companion = None
                if 'leading_companion' in joins:
                    source = groups[joins['leading_companion']]
                    start, end = source['rows']
                    if start != 1 or end < 1:
                        raise ValueError(f'Expected leading companion rows: {group}')
                    companion = blocks[source['block']].splitlines(keepends=True)[:end]
                joins = joins.get('boundaries', joins)
                text = project(data, corrections, group, joins, companion, spec.get('layout_rows'))
                count = sum(line['listing_id'] == group for line in corrections['logical_listing_line_index'])
                count += sum(isinstance(boundary, dict) and boundary.get('decision') == 'Keep'
                             for decisions in joins.values() for boundary in decisions)
            if 'printed_example_marker' in spec:
                marker = spec['printed_example_marker'] + '\n'
                if text.count(marker) != 1:
                    raise ValueError(f'Printed example marker differs: {group}')
                text = text.replace(marker, '\n')
            path = output / key / f"{spec.get('basename', group)}.{extension}"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())
            counts[f'{key}/{group}'] = count
            if reader is not None:
                if 'figure_panels' in spec:
                    ids = ['figure:' + panel['region'] for panel in spec['figure_panels']]
                elif 'panels' in spec:
                    ids = [spec['anchor']]
                elif 'block' in spec:
                    ids = [spec['block']]
                elif 'blocks' in spec:
                    ids = spec['blocks']
                else:
                    ids = source_groups[group]['block_ids']
                entries.append(dict(blocks=ids, file=path.name, text=text, row=spec.get('rows', [1])[0]))
        if reader is not None:
            article_id = 'scan-jpeg-' + article['toc_entry_id'] if pdf_witness else article['id']
            reader[article_id] = sorted(entries, key=lambda entry: entry['row'])
    return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volumes', nargs='+')
    parser.add_argument('--reader', type=Path, help='Write the volunteer reader listing projection')
    args = parser.parse_args()
    reader = {} if args.reader else None
    for volume in args.volumes:
        if volume == '1984-04':
            print(f'April 1984: {len(export_april(reader=reader))} listing exports')
            continue
        plan = read(ROOT / f'metadata/catalog/logical-lines/{volume}.json')
        print(export(plan, ROOT / 'work/logical-lines' / volume, reader))
    if args.reader:
        args.reader.write_text(json.dumps(reader, ensure_ascii=False), encoding='utf-8')
