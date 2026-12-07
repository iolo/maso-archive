"""Inventory paper-source listing coverage from article maps and PDF group indexes."""
import argparse
import hashlib
import re
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile
import json

from tools.export_april_1984_logical_lines import apply_boundaries, logical_text
from tools.export_pdf_logical_lines import apply_joins, assemble_block_text, copy_con_input_rows, checksum_basic_source, forth_definition_source, indexed_fortran_source, numbered_rem_source, project, scan_assembly_source, select_panel_rows, source_with_preamble, split_source_rows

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
                region_exports = {}
                block_exports = {}
                if medium == 'pdf':
                    a = read(mapping.with_name('article.json'))
                    d = read(mapping.with_name('corrections.json'))
                    for path in [mapping.with_name('corrections.json'),
                                 *sorted(mapping.parent.glob('segments/*/corrections.json'))]:
                        records = d if path.parent == mapping.parent else read(path)
                        for panel in records.get('source_listing_panels', []):
                            panels.append(dict(index=str(path.relative_to(mapping.parent)),
                                               region=panel['region_id'], sha256=panel['scan']['sha256']))
                    group_evidence = {}
                    owners = set()
                    indexed_blocks = {}
                    unit_blocks = {}
                    for entry in d.get('listing_index', []):
                        if not isinstance(entry, dict):
                            continue
                        block = entry.get('block_id')
                        if block and entry.get('listing_id'):
                            indexed_blocks.setdefault(entry['listing_id'], set()).add(block)
                        source = entry.get('source', {})
                        if entry.get('unit_id') and isinstance(source, dict) and source.get('block_id'):
                            unit_blocks.setdefault(entry['unit_id'], set()).add(source['block_id'])
                    for g in d.get('listing_groups', []):
                        name = g.get('listing_id') or g.get('id') or g['group_id']
                        source_blocks = set(g.get('block_ids', []))
                        source_blocks.update(indexed_blocks.get(name, ()))
                        for unit in g.get('unit_ids', []):
                            source_blocks.update(unit_blocks.get(unit, ()))
                        if g.get('code', {}).get('block_id'):
                            source_blocks.add(g['code']['block_id'])
                        owners.update(source_blocks)
                        for group, spec in selected.get(key, {}).items():
                            anchors = set(spec.get('blocks', []))
                            if 'block' in spec:
                                anchors.add(spec['block'])
                            shared_blocks = anchors & source_blocks
                            if shared_blocks:
                                matches = block_exports.setdefault(name, {}).setdefault(group, [])
                                matches.extend(sorted(shared_blocks - set(matches)))
                        region_ids = set(g.get('region_ids', []))
                        local_regions = list(g.get('source_regions', []))
                        if g.get('source_region'):
                            local_regions.append(g['source_region'])
                        prefix = g.get('source_segment')
                        region_ids.update(f'{prefix}-{r}' if prefix else r for r in local_regions)
                        if region_ids:
                            matches = {}
                            for group, spec in selected.get(key, {}).items():
                                anchors = spec.get('blocks', [])
                                shared = {r for b in a['blocks'] if b['id'] in anchors
                                          for r in b.get('region_ids', []) if r in region_ids}
                                if shared:
                                    matches[group] = sorted(shared)
                            if matches:
                                for group, shared in matches.items():
                                    stored = region_exports.setdefault(name, {}).setdefault(group, [])
                                    stored.extend(sorted(set(shared) - set(stored)))
                            owners.update(b['id'] for b in a['blocks'] if b.get('region_ids')
                                          and set(b['region_ids']).issubset(region_ids))
                        evidence = group_evidence.setdefault(name, {'blocks': set(), 'regions': set()})
                        evidence['blocks'].update(source_blocks)
                        evidence['regions'].update(region_ids)
                        groups[name] = 'selected' if name in selected.get(key, {}) else 'pending'
                    for name, evidence in group_evidence.items():
                        if groups[name] == 'selected':
                            continue
                        for kind, links in [('blocks', block_exports), ('regions', region_exports)]:
                            covered = {anchor for shared in links.get(name, {}).values() for anchor in shared}
                            if evidence[kind] and evidence[kind] <= covered:
                                groups[name] = f'linked-by-{kind}'
                                break
                    outside = [b['id'] for b in a['blocks'] if b['kind'] == 'code' and b['id'] not in owners]
                yield dict(medium=medium, volume=volume.name, article=key, map=str(mapping.relative_to(ROOT)),
                           code_regions=code_regions, pdf_groups=groups, pdf_group_region_exports=region_exports,
                           pdf_group_block_exports=block_exports, source_listing_panels=panels, code_blocks_without_direct_group_link=outside)


# A monitor row has an address and space-separated byte cells. Other text
# (including commands and disassembly) needs its own review.
MONITOR_ROW = re.compile(
    r'[ \t]*([0-9A-Fa-f]{4})(?:[ \t]*[-:][ \t]*|[ \t]+)'
    r'([0-9A-Fa-f]{2}(?:[ \t]+[0-9A-Fa-f]{2})*)'
    r'(?:[ \t]+⟦ASCII display band(?:: [^⟦⟧\r\n]+)?⟧)?[ \t]*'
)

# ADBUG displays eight byte cells followed by eight character cells.
ADBUG_DUMP_ROW = re.compile(r'([0-9A-F]{4})- ((?:[0-9A-F]{2} ){7}[0-9A-F]{2})   [ -~]{8}')

# The MSX sector editor prefixes eight bytes and a text column with a decimal offset.
SECTOR_EDITOR_ROW = re.compile(r' {0,2}([0-9]{1,3}) : (?:[0-9A-F]{2} ){7}[0-9A-F]{2}  [^\r\n]{8}')

# Eight payload cells precede a colon and two check digits or a plus and four.
CHECKSUM_ROW = re.compile(
    r'[ \t]*([0-9A-Fa-f]{4})[-:]?[ \t]+'
    r'((?:[0-9A-Fa-f]{2}[ \t]+){7}[0-9A-Fa-f]{2})[ \t]*'
    r'(?::[ \t]*[0-9A-Fa-f]{2}|\+[0-9A-Fa-f]{4})[ \t]*'
)

# CP/M dumps divide sixteen byte cells into two eight-byte groups.
CPM_DUMP_ROW = re.compile(
    r'[ \t]*([0-9A-Fa-f]{4})[ \t]+'
    r'(?:[0-9A-Fa-f]{2}[ \t]+){7}[0-9A-Fa-f]{2}-'
    r'(?:[0-9A-Fa-f]{2}[ \t]+){7}[0-9A-Fa-f]{2}[ \t]*'
)

# DOS DEBUG separates the two groups of eight bytes with a hyphen.
DEBUG_ROW = re.compile(
    r'[ \t]*([0-9A-Fa-f]{4}):([0-9A-Fa-f]{4})[ \t]+'
    r'(?:[0-9A-Fa-f]{2}[ \t]+){7}[0-9A-Fa-f]{2}-'
    r'(?:[0-9A-Fa-f]{2}[ \t]+){7}[0-9A-Fa-f]{2}(?:[ \t]{2,}[^\r\n]{1,16})?[ \t]*'
)


# Z80 monitor listings place packed or space-separated object bytes before the instruction.
Z80_ROW = re.compile(
    r'[ \t]*([0-9A-Fa-f]{4})(?:[ \t]*[-:][ \t]*|[ \t]+)'
    r'((?:[0-9A-Fa-f]{2}){1,4}|[0-9A-Fa-f]{2}(?:[ \t]+[0-9A-Fa-f]{2}){1,3})[ \t]+'
    r'(?:\$(?i:\1):[ \t]+)?'  # Some rows repeat the address as an assembly label.
    r'(?:ADC|ADD|AND|BIT|CALL|CCF|CP|CPD|CPDR|CPI|CPIR|CPL|DAA|DEC|DI|DJNZ|EI|'
    r'EX|EXX|HALT|IM|IN|INC|IND|INDR|INI|INIR|JP|JR|LD|LDD|LDDR|LDI|LDIR|NEG|'
    r'NOP|OR|OTDR|OTIR|OUT|OUTD|OUTI|POP|PUSH|RES|RET|RETI|RETN|RL|RLA|RLC|'
    r'RLCA|RLD|RR|RRA|RRC|RRCA|RRD|RST|SBC|SCF|SET|SLA|SRA|SRL|SUB|XOR)\b.*'
)


# A 6502 monitor lists one to three object bytes in individual cells.
MOS6502_ROW = re.compile(
    r'[ \t]*([0-9A-Fa-f]{4})(?:[ \t]*[-:][ \t]*|[ \t]+)'
    r'([0-9A-Fa-f]{2}(?:[ \t]+[0-9A-Fa-f]{2}){0,2})[ \t]+'
    r'(?:ADC|AND|ASL|BCC|BCS|BEQ|BIT|BMI|BNE|BPL|BRK|BVC|BVS|CLC|CLD|CLI|CLV|'
    r'CMP|CPX|CPY|DEC|DEX|DEY|EOR|INC|INX|INY|JMP|JSR|LDA|LDX|LDY|LSR|NOP|ORA|'
    r'PHA|PHP|PLA|PLP|ROL|ROR|RTI|RTS|SBC|SEC|SED|SEI|STA|STX|STY|TAX|TAY|TSX|'
    r'TXA|TXS|TYA)\b.*'
)


# Match directives with complete operands on one source row.
CPP_INTEGER = r'[+-]?(?:0[xX][0-9A-Fa-f]+|[0-9]+)[uUlL]*'
CPP_COMPLETE_DIRECTIVE = re.compile(
    r'[ \t]*#[ \t]*(?:include[ \t]*(?:<[^<>\\]+(?:\\[^<>\\]+)*>|"[^"\\]+(?:\\[^"\\]+)*")|'
    r'(?:define|undef|ifdef|ifndef|if)[ \t]+[A-Za-z_][A-Za-z0-9_]*|else|endif|'
    r'define[ \t]+[A-Za-z_]\w*[ \t]+(?:'
    rf'{CPP_INTEGER}|\([ \t]*{CPP_INTEGER}[ \t]*\)|{CPP_INTEGER}[ \t]*[+*][ \t]*{CPP_INTEGER}|'
    r'(?:unsigned|signed)[ \t]+(?:char|short|int|long)|struct[ \t]+[A-Za-z_]\w*|'
    r'[A-Za-z_][A-Za-z0-9_]*|"(?:[^"\\]|\\.)*"|'
    r"'(?:[^'\\]|\\(?:[0-7]{1,3}|.))'))"
    r'[ \t]*(?:/\*(?:(?!\*/).)*\*/[ \t]*|//.*(?<!\\))?'
)


FIXED_FORM_START = re.compile(
    r'^[ 0-9]{5} [ \t]*(?:'
    r'(?:FORMAT|WRITE|READ|PRINT|DATA|DIMENSION|CALL|RETURN|END|STOP|CONTINUE|'
    r'IF|ELSE|ENDIF|DO|GO[ \t]*TO|PROGRAM|SUBROUTINE|FUNCTION|INTEGER|REAL|COMMON|'
    r'LOGICAL|DOUBLE[ \t]+PRECISION|CHARACTER|OPEN)\b|'
    r'[A-Z][A-Z0-9]*[ \t]*(?:\([^()\r\n]+\)[ \t]*)?=[ \t]*\S)', re.I)


def batch_label_boundaries(text):
    """Locate separate label rows referenced by a GOTO in the same listing."""
    lines = text.splitlines()
    targets = set()
    for line in lines:
        jump = re.fullmatch(r'\s*@?(?:if\s+.+?\s+)?goto\s+([a-z0-9_]+)\s*', line, re.I)
        if jump:
            targets.add(jump[1].upper())
    kept = []
    for row, line in enumerate(lines[1:], 2):
        label = re.fullmatch(r'\s*:\s*([a-z0-9_]+)\s*', line, re.I)
        if label and label[1].upper() in targets:
            kept.append(row)
    return kept


def fixed_form_statement_starts(text):
    """Keep a break between two statement starts with a blank in column six."""
    lines = text.splitlines()
    return [i for i, (left, right) in enumerate(zip(lines, lines[1:]), 2)
            if FIXED_FORM_START.match(left) and FIXED_FORM_START.match(right)]


def fixed_form_continuations(text):
    """Keep column-six continuations of a recognized fixed-form statement."""
    rows = []
    in_statement = False
    for number, line in enumerate(text.splitlines(), 1):
        if in_statement and re.match(r'^ {5}[A-Za-z1-9&].*\S', line):
            rows.append(number)
        else:
            in_statement = bool(re.match(r'^[ 0-9]{5} [ ]*(?:FORMAT|DATA|DIMENSION)\b',
                                         line, re.IGNORECASE))
    return rows


def addressed_boundaries(text):
    """Report only adjacent rows whose byte counts prove address progression."""
    spans = []
    previous_end = None
    for number, line in enumerate(text.splitlines(), 1):
        match = (MONITOR_ROW.fullmatch(line) or CHECKSUM_ROW.fullmatch(line)
                 or MOS6502_ROW.fullmatch(line) or ADBUG_DUMP_ROW.fullmatch(line))
        if match:
            segment = None
            address = int(match[1], 16)
            width = len(match[2].split())
        elif match := SECTOR_EDITOR_ROW.fullmatch(line):
            segment = "sector-offset"
            address = int(match[1])
            width = 8
        elif match := Z80_ROW.fullmatch(line):
            segment = None
            address = int(match[1], 16)
            width = len(bytes.fromhex(match[2]))
        elif match := CPM_DUMP_ROW.fullmatch(line):
            segment = None
            address = int(match[1], 16)
            width = 16
        elif match := DEBUG_ROW.fullmatch(line):
            segment = int(match[1], 16)
            address = int(match[2], 16)
            width = 16
        else:
            previous_end = None
            continue
        if (segment, address) == previous_end:
            if spans and spans[-1]['last_row'] == number - 1:
                spans[-1]['last_row'] = number
            else:
                spans.append(dict(first_row=number - 1, last_row=number))
        previous_end = (segment, address + width)
    return spans


NUMBERED_BASIC = re.compile(
    r'^[ \t]*([0-9]{1,5})[ \t]*(?:'
    r'(?:PRINT|FOR|REM|IF|NEXT|INPUT|GOTO|DATA|POKE|DIM|HOME|GOSUB|END|'
    r'RETURN|READ|RESTORE|ON|CALL|DEF|GET|PUT|OPEN|CLOSE|CLEAR|LPRINT|'
    r'LOCATE|VTAB|HTAB|CLS|SCREEN|TEXT|NORMAL|INVERSE|COLOR|PLOT|HPLOT|HGR|'
    r'LABEL|PATTERN|LSET|RSET|FIELD|CURSOR|ONERR|OUT|SPRITE|GR|BLOAD|DEFINT|VPOKE|PRESET|STOP|SWAP|'
    r'KEY|CONSOLE|WIDTH|HGR2|COPY|LIST|RUN|BSAVE|FLASH|DEFDBL|CGINIT|WAIT|NEW|POP|'
    r'LINE|CIRCLE|PSET|PAINT|DRAW|XDRAW|HLIN|VLIN|PUTSPRITE|PLAY|SOUND|BEEP)\b|'
    r'(?:설명|문장|화면지움|넣기|줄주기|입력|칸주기|쓰기|반복|다음|만일|끝|다녀오기|돌아감|배열|화면|위치|변화|청소|조건|가기|연주|자료|정의|표시)(?=[ \t:]|$)|'
    r'프린트(?=[ \t:"]|$)|(?:반환점|참고)(?=[ \t:]|$)|점프[ \t]+(?=[0-9])|'
    r'입력(?=")|변화(?=[A-Z][A-Z0-9]*=)|'
    r'식[ \t]+(?=[A-Z][A-Z0-9]*[ \t]*=)|'
    r'(?:선|점|원)(?=\()|선(?=-\()|'
    r'IF[A-Z][A-Z0-9]*[$%]?[ \t]*(?:<>|<=|>=|[<>=])[^:\n]+?THEN[ \t]*[^ \t:]|'
    r'IF(?=(?:LEN|PEEK|SGN|VAL|INP|INT|ASC|PLAY|SCRN\$|MID\$)\()|'
    r'PRINT(?=(?:TAB|USR|(?:LEFT|MID|RIGHT|CHR|STRING|SPACE|HEX)\$)\()|'
    r'DATA(?=[A-F][0-9A-F](?:[0-9A-F]{2})?,[ \t]*[0-9A-F]{2}(?=[ \t]*(?:,|:|$)))|'
    r'(?:LOCATE|DATA|SCREEN|COLOR|SOUND|CURSOR|RESTORE|POKE|PUTSPRITE|PLAY)(?=[0-9])|'
    r'(?:LOCATE|CURSOR)(?=[A-Z][A-Z0-9]*[%!]?[ \t]*,)|'
    r'(?:HIMEM|LOMEM)[ \t]*:|SET[ \t]*\(|'
    r'PR[ \t]*#[ \t]*(?:[0-7]|[A-Z])(?=[ \t]*(?:$|:))|'
    r'NEXT[A-Z][0-9]*(?=[ \t]*(?:,|:|$))|'
    r"['?]|(?:GOTO|GOSUB)(?=[0-9])|"
    r'(?:LET[ \t]+)?(?:[A-Z][A-Z0-9]*|[가-힣]+)[$%#!]?[ \t]*'
    r'(?:\([^():\r\n]+\)[ \t]*)?=[ \t]*[^ \t:])',
    re.I,
)


def numbered_basic_boundaries(text):
    """Group adjacent restored BASIC statements with increasing line numbers."""
    spans = []
    previous = None
    for row, line in enumerate(text.splitlines(), 1):
        match = NUMBERED_BASIC.match(line)
        current = int(match[1]) if match else None
        if previous is not None and current is not None and previous < current:
            if spans and spans[-1]['last_row'] == row - 1:
                spans[-1]['last_row'] = row
            else:
                spans.append(dict(first_row=row - 1, last_row=row))
        previous = current
    return spans


def block_text(block):
    return ''.join(''.join(run.get('text', '') for run in para['runs'])
                   + ('\n' if para.get('terminated') else '') for para in block['paragraphs'])


def source_column_excerpt(printed, recipe):
    """Extract source columns from a reviewed excerpt using its listing recipe."""
    layout = recipe.get('scan_assembly_columns', {})
    numbered = recipe.get('numbered_rem_source')
    if recipe.get('basic_checksum_prefix'):
        try:
            return checksum_basic_source(printed, 'catalog excerpt').removesuffix('\n')
        except ValueError:
            return None
    rows = []
    for row in printed.splitlines():
        if row in recipe.get('omit_rows', []):
            continue
        if layout:
            if layout.get('continuation_pattern') and re.fullmatch(layout['continuation_pattern'], row):
                continue
            prefix = re.match(layout['prefix'], row)
            if not prefix:
                return None
            start = layout.get('source_column', prefix.end())
            if start < prefix.end() or row[prefix.end():start].strip():
                return None
            rows.append(row[start:])
        elif numbered:
            prefix = re.match(r"([0-9]+) '", row)
            first, last, step = numbered
            if not prefix or int(prefix[1]) not in range(first, last + 1, step):
                return None
            rows.append(row[prefix.end():])
        elif recipe.get('omit_rows'):
            rows.append(row)
        else:
            return None
    return '\n'.join(rows) if len(rows) >= 2 else None


def replay_join_rows(physical, joins, pending, exported):
    """Track the result row of each pending join through later physical wraps."""
    text = physical
    locations = {}
    for index, join in enumerate(joins):
        old = join['match']
        if text.count(old) != join.get('occurrences', 1):
            return {}
        removed = [text.count('\n', 0, m.start() + old.index('\n')) + 1
                   for m in re.finditer(re.escape(old), text)]
        if index in pending:
            locations[index] = removed
        locations = {key: [row - sum(edge < row for edge in removed) for row in rows]
                     for key, rows in locations.items()}
        text = text.replace(old, join['replacement'])
    return locations if text.removesuffix('\n') == exported.removesuffix('\n') else {}


def apply_tracked_joins(text, rows, joins, region=None):
    physical_breaks = list(range(1, len(rows))) if region is not None else []
    for index, join in enumerate(joins):
        before = join['match']
        matches = list(re.finditer(re.escape(before), text))
        if len(matches) != join.get('occurrences', 1) or before.count('\n') != 1 or '\n' in join['replacement']:
            raise ValueError('Panel join differs from its recorded physical break')
        for match in reversed(matches):
            edge = text.count('\n', 0, match.start() + before.index('\n'))
            rows[edge].extend(rows.pop(edge + 1))
            if region is not None:
                rows[edge].append(dict(region=region, join_index=index, after_physical_row=physical_breaks.pop(edge)))
        text = text.replace(before, join['replacement'])
    return text


def panel_join_locations(recipe, exported):
    """Follow joins within each transcribed panel to rows in the combined export."""
    combined = []
    origins = []
    for panel in recipe['figure_panels']:
        text = '\n'.join(panel['transcript'])
        rows = [[] for _ in panel['transcript']]
        text = apply_tracked_joins(text, rows, panel.get('joins', []), panel['region'])
        for line, entries in zip(text.split('\n'), rows, strict=True):
            if line in panel.get('omit_rows', []):
                if entries:
                    raise ValueError('Reviewed panel join falls in an omitted row')
                continue
            combined.append(line)
            origins.append(entries)
    text = '\n'.join(combined) + '\n'
    text = apply_tracked_joins(text, origins, recipe.get('joins', []))
    if text != exported:
        raise ValueError('Panel join row mapping differs from the export')
    return [dict(**entry, export_row=row) for row, entries in enumerate(origins, 1) for entry in entries]


def kept_rows_after_joins(physical, boundaries, target_index, exported):
    """Follow reviewed newlines outside subsequent replacement spans."""
    text = physical.removesuffix('\n')
    positions = []
    for index, boundary in enumerate(boundaries):
        match = boundary['match']
        start = text.find(match)
        if start < 0 or text.find(match, start + 1) >= 0:
            return None
        if index == target_index:
            positions = [start + offset for offset, char in enumerate(match) if char == '\n']
        if boundary['decision'] == 'Join':
            end = start + len(match)
            if any(start <= offset < end for offset in positions):
                return None
            replacement = boundary['replacement']
            delta = len(replacement) - len(match)
            positions = [offset + delta if offset >= end else offset for offset in positions]
            text = text[:start] + replacement + text[end:]
    if not positions or text.removesuffix('\n') + '\n' != exported:
        return None
    return [text.count('\n', 0, offset) + 2 for offset in positions]


def source_block_transitions(listing, blocks):
    """Locate block edges only when all source rows replay the entire export."""
    ids = listing['blocks']
    if len(ids) < 2 or any(i not in blocks for i in ids):
        return []
    rows = []
    transitions = []
    for index, block_id in enumerate(ids):
        panel = block_text(blocks[block_id]).splitlines()
        if not panel:
            return []
        if index:
            transitions.append(dict(after_export_row=len(rows), left_block=ids[index - 1], right_block=block_id))
        rows.extend(panel)
    return transitions if rows == listing['text'].splitlines() else []


def reviewed_break_count(review):
    """Read an explicit count of kept breaks, excluding partial counts and row counts."""
    words = 'zero one two three four five six seven eight nine ten eleven twelve'.split()
    match = re.match(r'^Keep (?:all |the )?(\d+|[a-z]+) '
                     r'(?:(?:internal|displayed|remaining|surviving|screen|addressed row) )?'
                     r'(?:breaks?|boundaries|boundary)(?=[. ])', review)
    if not match:
        return None
    count = match[1]
    if count.isdigit():
        return int(count)
    if count == 'both':
        return 2
    return words.index(count) if count in words else None


def reader_inventory(data, projection):
    entries = read(projection)
    basic_indexes = {entry['export']: entry for entry in indexed_basic_inventory(projection.parent)}
    catalogs = {p.stem: read(p) for p in
              (ROOT / 'metadata/catalog/logical-lines').glob('*.json')}
    april_catalog = Path('metadata/catalog/scan-restoration/1984-04/logical-lines.json')
    april_articles = read(ROOT / april_catalog)['articles']
    seen_articles = set()
    statement = re.compile(r'^\s*\d{1,5}\s+(?:PRINT|FOR|REM|IF|NEXT|INPUT|GOTO|DATA|POKE|DIM|HOME|GOSUB|END)\b', re.I)
    for path in sorted((data / 'articles').glob('scan-*.json')):
        article_id = path.stem
        doc = read(path)
        summary = doc['article']
        volume = summary['issue_id'].removeprefix('maso-')
        jpeg = summary.get('scanSourceKind') == 'jpeg-set'
        output = volume + '-scans' if article_id.startswith('scan-jpeg-') else volume
        key = article_id.rsplit('-', 1)[1]
        catalog = catalogs.get(output, {})
        recipes = catalog.get('articles', {}).get(key, {})
        listing_recipes = {
            f"{spec.get('basename', group)}.{spec.get('format', 'bas')}": spec
            for group, spec in recipes.items()
            if isinstance(spec, dict) and ('boundary_review' in spec or 'scan_assembly_columns' in spec or 'copy_con' in spec or any(isinstance(spec.get(field), list)
                                             for field in ('boundaries', 'joins', 'logical_joins', 'figure_panels', 'panels', 'items')))
        }
        if output == '1984-04' and jpeg:
            listing_recipes = {
                f"{unit.get('prose_item', unit['regions'][0])}.{unit['format']}": unit
                for unit in april_articles.get(key, [])
            }
        listings = entries.get(article_id, [])
        blocks = {b['scanBlockId']: b for b in doc['blocks'] if b.get('scanBlockId')}
        anchors = set(blocks) | {'figure:' + r for f in doc['scan']['figures'] for r in f['region_ids']}
        used = {i for listing in listings for i in listing['blocks']}
        missing = [i for i, b in blocks.items() if b.get('preformatted') and i not in used]
        if missing:
            raise ValueError(f'{article_id}: uncovered preformatted blocks {missing}')
        region_assets = {r['id']: r.get('asset', {}) for r in doc['scan']['regions']}
        files = set()
        files_by_region = {}
        source = dict(volume=volume, medium='scans' if jpeg else 'pdf', article=article_id,
                      package=doc['scan']['packagePath'])
        for listing in listings:
            filename = listing['file']
            if filename in files or listing['blocks'][0] not in anchors:
                raise ValueError(f'{article_id}/{filename}: duplicate file or missing reader anchor')
            files.add(filename)
            target = ROOT / 'work/logical-lines' / output / key / filename
            content = target.read_bytes()
            if content != listing['text'].encode():
                raise ValueError(f'{target}: export differs from reader')
            record = dict(**source, kind='export', blocks=listing['blocks'], path=str(target.relative_to(ROOT)),
                       format=target.suffix[1:], sha256=hashlib.sha256(content).hexdigest())
            record['block_regions'] = {
                anchor: blocks[anchor]['regionIds'] for anchor in listing['blocks']
                if anchor in blocks and blocks[anchor].get('regionIds')
            }
            recipe = listing_recipes.get(filename, {})
            if 'copy_con' in recipe:
                session, = (entry for entry in listings if entry['file'] == recipe['session'])
                first, last = copy_con_input_rows(session['text'], recipe['copy_con'], filename)
                entered = session['text'].splitlines()[first - 1:last]
                if session['blocks'] != listing['blocks'] or '\n'.join(entered) + '\n' != listing['text']:
                    raise ValueError(f'{article_id}/{filename}: COPY CON session differs')
                record['copy_con_input'] = dict(session=session['file'], first_row=first, last_row=last)
            layout = recipe.get('scan_assembly_columns', {})
            range_field = next((field for field in ('keep_after_numbered_source_rows', 'keep_after_extracted_rows')
                                if field in layout), None)
            if range_field or 'keep_after_physical_rows' in layout:
                report_file = recipe.get('assembly_printout')
                if 'numbered_panels_from' in recipe:
                    name = recipe['numbered_panels_from']
                    report_spec = recipes[name]
                    report_file = f"{report_spec.get('basename', name)}.{report_spec['format']}"
                if report_file:
                    report, = (entry for entry in listings if entry['file'] == report_file)
                    if report['blocks'] != listing['blocks']:
                        raise ValueError(f'{article_id}/{filename}: assembler report anchors differ')
                    printed = report['text']
                    if 'numbered_panels_from' in recipe:
                        printed = '\n'.join(line for line in printed.splitlines()
                                            if re.match(layout['prefix'], line))
                    record['assembly_printout'] = report['file']
                elif 'items' in recipe:
                    items = []
                    slices = recipe.get('item_slices', {})
                    if 'item_rows' in recipe:
                        item, = recipe['items']
                        slices = {item: recipe['item_rows']}
                    for block_id in recipe['items']:
                        text = block_text(blocks[block_id])
                        if block_id in slices:
                            first, last = slices[block_id]
                            text = '\n'.join(text.splitlines()[first - 1:last])
                        items.append({'text': text})
                    printed = logical_text(items, recipe)
                else:
                    ids = recipe['blocks']
                    parts = [block_text(blocks[block_id]) for block_id in ids]
                    printed = assemble_block_text(ids, parts, recipe, filename)
                    if 'panel_rows' in recipe:
                        printed = select_panel_rows(printed, recipe['panel_rows'], filename)
                        record['panel_rows'] = recipe['panel_rows']
                    printed = apply_joins(printed, recipe, filename)
                    if 'omit_rows' in recipe or 'annotation_suffixes' in recipe:
                        printed = logical_text([{'text': printed}], recipe)
                    else:
                        printed = apply_boundaries(printed, recipe.get('boundaries', []))
            if range_field:
                extracted = source_with_preamble(printed, layout, filename)
                edges = len(extracted.splitlines()) - 1
                if range_field == 'keep_after_numbered_source_rows' and layout.get('keep_blank_rows'):
                    numbered_layout = {**layout, 'skip_blank_rows': True, 'keep_blank_rows': False}
                    numbered = scan_assembly_source(printed, numbered_layout)
                    edges = len(numbered.splitlines()) - 1
                    record['unnumbered_blank_rows'] = len(extracted.splitlines()) - len(numbered.splitlines())
                replay = split_source_rows(extracted, recipe, filename)
                spans = layout[range_field]
                if replay != listing['text'] or spans != ([[1, edges]] if edges else []):
                    raise ValueError(f'{article_id}/{filename}: numbered listing rows differ')
                record[range_field] = spans
                if extracted == replay and not record.get('unnumbered_blank_rows') and edges:
                    record['keep_extracted_export_rows'] = dict(first_row=1, last_row=edges + 1)
                elif extracted == replay and layout.get('unnumbered_blank_review'):
                    pattern = layout.get('continuation_pattern', r'     [0-9A-F]{4} (?:[0-9A-F]{2}){1,4}')
                    printed_rows = [line for line in printed.splitlines()
                                    if not (layout.get('object_continuations') and re.fullmatch(pattern, line))]
                    rows = extracted.splitlines()
                    blanks = [i for i, line in enumerate(printed_rows) if not line]
                    if (len(printed_rows) != len(rows) or any(rows[i] for i in blanks) or
                            [row for row, original in zip(rows, printed_rows) if original] != numbered.splitlines()):
                        raise ValueError(f'{filename}: blank positions differ from the numbered printout')
                    record['physical_export_row_count'] = len(rows)
                    record['uncertain_before_export_rows'] = sorted(
                        {n for i in blanks for n in (i + 1, i + 2) if 2 <= n <= len(rows)})
                    record['unnumbered_blank_review'] = layout['unnumbered_blank_review']
            if 'keep_after_physical_rows' in layout:
                physical = scan_assembly_source(printed, layout)
                origins = [[i] for i in range(1, len(physical.splitlines()) + 1)]
                replay = apply_tracked_joins(physical, origins, recipe.get('logical_joins', []))
                spans = layout['keep_after_physical_rows']
                expected = [i for first, last in spans for i in range(first, last + 1)]
                uncertain = layout.get('uncertain_after_physical_rows', [])
                if replay != listing['text'] or sorted(expected + uncertain) != [rows[-1] for rows in origins[:-1]]:
                    raise ValueError(f'{article_id}/{filename}: numbered source boundary mismatch')
                record['keep_after_physical_rows'] = spans
                record['uncertain_before_export_rows'] = [i for i, rows in enumerate(origins[:-1], 2)
                                                          if rows[-1] in uncertain]
                record['physical_export_row_count'] = len(origins)
                if uncertain:
                    record['uncertain_after_physical_rows'] = uncertain
            if any(panel.get('joins') for panel in recipe.get('figure_panels', [])):
                record['catalog_panel_joins'] = panel_join_locations(recipe, listing['text'])
            panels = recipe.get('figure_panels') or recipe.get('panels')
            if panels:
                panel_regions = []
                for panel in panels:
                    region = panel['region']
                    if panel.get('segment'):
                        region = f"{panel['segment']}-{region}"
                    if region_assets.get(region, {}).get('sha256') != panel['sha256']:
                        raise ValueError(f'{article_id}/{filename}: panel asset differs for {region}')
                    panel_regions.append(region)
                    files_by_region.setdefault(region, set()).add(filename)
                    for entry in panel.get('lines', []):
                        if not isinstance(entry, dict) or entry.get('decision') != 'Uncertain':
                            continue
                        lines = listing['text'].splitlines()
                        for left, separator, right in zip(entry['rows'][:-1], entry['separators'],
                                                          entry['rows'][1:], strict=True):
                            if separator != '\n':
                                continue
                            matches = [i for i, pair in enumerate(zip(lines, lines[1:]), 1)
                                       if pair == (left, right)]
                            if len(matches) != 1:
                                raise ValueError(f'{article_id}/{filename}: uncertain panel break differs')
                            record.setdefault('uncertain_panel_breaks', []).append(
                                dict(region=region, after_export_row=matches[0], reason=entry['reason']))
                record['panel_regions'] = panel_regions
            if output == '1984-04' and jpeg:
                if filename not in listing_recipes:
                    raise ValueError(f'April listing recipe missing for {key}/{filename}')
                record['decision_catalog'] = str(april_catalog)
                record['source_regions'] = recipe['regions']
            for field in ('joins', 'logical_joins'):
                joins = recipe.get(field)
                if not isinstance(joins, list) or not joins:
                    continue
                text = listing['text']
                locations = []
                for index, join in enumerate(joins):
                    replacement = join['replacement']
                    if not replacement:
                        continue
                    if text.count(replacement) != join.get('occurrences', 1):
                        core = replacement.strip(' \t')
                        left, right = (part.strip(' \t') for part in join['match'].split('\n'))
                        if (replacement not in text and join.get('occurrences', 1) == 1 and left and right
                                and core.startswith(left) and core.endswith(right)
                                and text.count(core) == 1):
                            start = len(replacement) - len(replacement.lstrip(' \t'))
                            locations.append(dict(join_index=index, start_chars=[text.index(core)],
                                                  replacement_char_range=[start, start + len(core)]))
                            continue
                        layout = recipe.get('scan_assembly_columns', {})
                        if field == 'joins' and layout and replacement not in text and join.get('occurrences', 1) == 1:
                            prefix = re.match(layout['prefix'], replacement)
                            if prefix:
                                column = layout.get('source_column', prefix.end())
                                row = replacement[column:]
                                framed = '\n' + text.removesuffix('\n') + '\n'
                                needle = '\n' + row + '\n'
                                offset = framed.find(needle)
                                if (row.strip() and column >= prefix.end() and
                                        not replacement[prefix.end():column].strip() and
                                        offset >= 0 and framed.find(needle, offset + 1) < 0):
                                    locations.append(dict(join_index=index, start_chars=[offset],
                                                          replacement_source_column=column))
                                elif recipe.get('split_before') and row.strip():
                                    for suffix in recipe['split_before']:
                                        if row.endswith(' ' + suffix):
                                            split = row[:-len(suffix) - 1] + '\n' + suffix
                                            needle = '\n' + split + '\n'
                                            offset = framed.find(needle)
                                            if offset >= 0 and framed.find(needle, offset + 1) < 0:
                                                first = framed.count('\n', 0, offset) + 1
                                                locations.append(dict(join_index=index, export_rows=[first, first + 1]))
                                                break
                                elif ('ordinal' in prefix.groupdict() and layout.get('first') == 1
                                      and layout.get('rows') == len(text.splitlines()) and row.strip()
                                      and column >= prefix.end() and not replacement[prefix.end():column].strip()):
                                    ordinal = int(prefix['ordinal'])
                                    rows = text.splitlines(keepends=True)
                                    if 1 <= ordinal <= len(rows) and rows[ordinal - 1].startswith(row):
                                        offset = sum(map(len, rows[:ordinal - 1]))
                                        locations.append(dict(join_index=index, start_chars=[offset],
                                                              replacement_source_column=column,
                                                              printed_ordinal=ordinal))
                        continue
                    offsets = [m.start() for m in re.finditer(re.escape(replacement), text)]
                    locations.append(dict(join_index=index, start_chars=offsets))
                if (field == 'joins' and len(locations) < len(joins) and recipe.get('annotation_suffixes')
                        and recipe.get('blocks') == listing['blocks']):
                    physical = ''.join(block_text(blocks[i]) for i in recipe['blocks'])
                    try:
                        joined = apply_joins(physical, recipe, filename)
                        replayed = logical_text([{'text': joined}], recipe)
                    except ValueError:
                        # Other recipes may require an earlier block transformation.
                        replayed = None
                    if replayed == text:
                        located = {entry['join_index'] for entry in locations}
                        for index, join in enumerate(joins):
                            replacement = join['replacement']
                            if index in located or not replacement or joined.count(replacement) != 1:
                                continue
                            row = next(line for line in joined.splitlines() if replacement in line)
                            for suffix_index, annotation in enumerate(recipe['annotation_suffixes']):
                                suffix = annotation if isinstance(annotation, str) else annotation['suffix']
                                if not row.endswith(suffix):
                                    continue
                                command = row.removesuffix(suffix)
                                rows = text.splitlines()
                                if command and rows.count(command) == 1:
                                    locations.append(dict(join_index=index, annotation_index=suffix_index,
                                                          export_row=rows.index(command) + 1,
                                                          joined_row_column=row.index(replacement)))
                                    break
                if field == 'joins' and len(locations) < len(joins):
                    pending = set(range(len(joins))) - {entry['join_index'] for entry in locations}
                    ids = listing['blocks']
                    if all(i in blocks for i in ids):
                        parts = [block_text(blocks[i]) for i in ids]
                        physical = ''.join(parts)
                        if recipe.get('block_rows'):
                            physical = '\n'.join(part.removesuffix('\n') for part in parts) + '\n'
                        if recipe.get('block') and 'rows' in recipe:
                            first, last = recipe['rows']
                            physical = '\n'.join(physical.splitlines()[first - 1:last]) + '\n'
                        later = recipe.get('boundaries', [])
                        steps = list(joins)
                        if isinstance(later, list):
                            steps.extend(b for b in later if b.get('decision') == 'Join'
                                         and b['match'].count('\n') == 1 and '\n' not in b['replacement'])
                        expected = text
                        marker = recipe.get('printed_example_marker')
                        if marker and len(recipe['joins']) == 1:
                            annotated = apply_joins(physical, recipe, filename)
                            if annotated.count(marker + '\n') == 1 and annotated.replace(marker + '\n', '\n') == text:
                                expected = annotated
                        for index, rows in replay_join_rows(physical, steps, pending, expected).items():
                            locations.append(dict(join_index=index, export_rows=rows))
                if locations:
                    record[f'catalog_{field}'] = locations
            if isinstance(recipe.get('boundaries'), list):
                decisions = {b['match']: b['decision'] for b in recipe['boundaries']
                             if isinstance(b, dict) and b.get('match', '').count('\n') == 1
                             and b.get('decision') in ('Keep', 'Uncertain')}
                lines = listing['text'].splitlines()
                pairs = [left + '\n' + right for left, right in zip(lines, lines[1:])]
                counts = Counter(pairs)
                recipe_counts = Counter(b.get('match') for b in recipe['boundaries'] if isinstance(b, dict))
                reviewed = []
                for row, pair in enumerate(pairs, 2):
                    decision = decisions.get(pair)
                    if decision and counts[pair] == recipe_counts[pair] == 1:
                        reviewed.append(dict(before_row=row, decision=decision))
                layout = recipe.get('scan_assembly_columns', {})
                numbered_passages = []
                if layout.get('first') == 1 and layout.get('rows') == len(lines):
                    prefix = re.compile(layout['prefix'])
                    printed_ordinals = layout.get('printed_ordinals', {})
                    for index, boundary in enumerate(recipe['boundaries']):
                        if boundary.get('decision') not in ('Keep', 'Uncertain'):
                            continue
                        printed = boundary['match'].split('\n')
                        if len(printed) < 2 or 'ordinal' not in prefix.groupindex:
                            continue
                        matches = [prefix.match(line) for line in printed]
                        if not all(matches):
                            continue
                        first = int(matches[0]['ordinal'])
                        last = first + len(printed) - 1
                        if not 1 <= first <= last <= len(lines):
                            continue
                        for n, line, match in zip(range(first, last + 1), printed, matches):
                            ordinal = printed_ordinals.get(str(n), n)
                            start = layout.get('source_column', match.end())
                            if int(match['ordinal']) != ordinal or line[start:] != lines[n - 1]:
                                break
                        else:
                            if len(printed) == 2:
                                reviewed.append(dict(before_row=last, decision=boundary['decision'],
                                                     boundary_index=index))
                            elif len(printed) < len(lines):
                                numbered_passages.append(dict(first_row=first, last_row=last,
                                                              boundary_index=index, decision=boundary['decision']))
                # A longer match can explain just one break inside its context.
                # Record the passage and its recipe entry without inferring each edge.
                padded = '\n' + '\n'.join(lines) + '\n'
                passages = numbered_passages
                if recipe.get('indexed_fortran') and len(listing['blocks']) == 1:
                    block_id = listing['blocks'][0]
                    corrections = read((data / 'source' / source['package']).with_name('corrections.json'))
                    physical = block_text(blocks[block_id])
                    if indexed_fortran_source(physical, corrections, block_id) != listing['text']:
                        raise ValueError(f'{filename}: indexed Fortran source differs from export')
                    printed = '\n' + physical.rstrip('\n') + '\n'
                    for index, boundary in enumerate(recipe['boundaries']):
                        if boundary.get('decision') not in ('Keep', 'Uncertain'):
                            continue
                        match = '\n' + boundary['match'] + '\n'
                        start = printed.find(match)
                        if start >= 0 and printed.find(match, start + 1) < 0:
                            first = printed.count('\n', 0, start) + 1
                            passages.append(dict(first_row=first, last_row=first + match.count('\n') - 2,
                                                 boundary_index=index, decision=boundary['decision']))
                fragments = []
                excerpt_spans = []
                for index, boundary in enumerate(recipe['boundaries']):
                    if not isinstance(boundary, dict) or boundary.get('decision') not in ('Keep', 'Uncertain', 'Join'):
                        continue
                    match = boundary.get('match', '')
                    if boundary['decision'] == 'Join':
                        replacement = boundary.get('replacement', '')
                        # Reading down printed columns can retain or increase the row count.
                        if not replacement or replacement == match:
                            continue
                        match = replacement
                        if layout and 'ordinal' in re.compile(layout['prefix']).groupindex:
                            source_rows = []
                            ordinals = []
                            for row in match.splitlines():
                                if layout.get('continuation_pattern') and re.fullmatch(layout['continuation_pattern'], row):
                                    continue
                                prefix = re.match(layout['prefix'], row)
                                if not prefix:
                                    break
                                ordinals.append(int(prefix['ordinal']))
                                source_rows.append(row[layout.get('source_column', prefix.end()):])
                            else:
                                if ordinals and ordinals == list(range(ordinals[0], ordinals[-1] + 1)):
                                    first, last = ordinals[0], ordinals[-1]
                                    if first >= 1 and lines[first - 1:last] == source_rows:
                                        passages.append(dict(first_row=first, last_row=last,
                                                             boundary_index=index, decision='Join'))
                                        continue
                    elif match.count('\n') < 2:
                        if match.count('\n') == 1 and match not in counts and recipe_counts[match] == 1:
                            text = listing['text']
                            offset = text.find(match)
                            if offset >= 0 and text.find(match, offset + 1) < 0:
                                row = text.count('\n', 0, offset) + 2
                                reviewed.append(dict(before_row=row, decision=boundary['decision'],
                                                     boundary_index=index))
                        continue
                    if boundary['decision'] == 'Keep' and len(match.splitlines()) >= len(lines) > 1:
                        projected = match
                        omissions = {k: recipe[k] for k in ('omit_rows', 'omit_blocks') if k in recipe}
                        if omissions:
                            try:
                                projected = logical_text([{'text': match}], omissions)
                            except ValueError:
                                # This excerpt may already exclude the omitted rows.
                                pass
                        try:
                            if layout:
                                projected = scan_assembly_source(projected, layout)
                            elif recipe.get('forth_definition'):
                                projected = forth_definition_source(projected, filename)
                            elif recipe.get('basic_checksum_prefix'):
                                projected = checksum_basic_source(projected, filename)
                            elif recipe.get('numbered_rem_source'):
                                projected = numbered_rem_source(projected, recipe['numbered_rem_source'], filename)
                        except ValueError:
                            # A catalog passage can cover only part of the printed listing.
                            projected = None
                        if projected is not None and projected != match and projected.splitlines() == lines:
                            passages.append(dict(first_row=1, last_row=len(lines),
                                                 boundary_index=index, decision='Keep'))
                            continue
                    needle = '\n' + match + '\n'
                    start = padded.find(needle)
                    if start >= 0 and padded.find(needle, start + 1) < 0:
                        first = padded.count('\n', 0, start) + 1
                        passages.append(dict(first_row=first, last_row=first + match.count('\n'),
                                             boundary_index=index, decision=boundary['decision']))
                    elif start < 0:
                        text = listing['text']
                        offset = text.find(match)
                        if offset >= 0 and text.find(match, offset + 1) < 0:
                            span = dict(boundary_index=index, start_char=offset,
                                        end_char_exclusive=offset + len(match))
                            if boundary['decision'] == 'Join':
                                fragments.append(span)
                            else:
                                # A final terminator closes the last row without starting another.
                                breaks = [text.count('\n', 0, offset) + i + 2
                                          for i, newline in enumerate(re.finditer('\n', match))
                                          if offset + newline.start() + 1 < len(text)]
                                if boundary.get('trailing_blank_only'):
                                    if not text.endswith(match) or not match.endswith('\n\n') or not breaks:
                                        raise ValueError(f'{filename}: trailing blank passage differs')
                                    breaks = breaks[-1:]
                                excerpt_spans.append(dict(**span, decision=boundary['decision'],
                                                          before_rows=breaks))
                if recipe.get('items') == listing['blocks'] and len(listing['blocks']) == 1:
                    block_id = listing['blocks'][0]
                    located = {d.get('boundary_index') for d in reviewed + passages + excerpt_spans}
                    for index, boundary in enumerate(recipe['boundaries']):
                        if (index in located or boundary['decision'] != 'Keep' or
                                boundary['match'] in counts or boundary['match'] in listing['text']):
                            continue
                        rows = kept_rows_after_joins(block_text(blocks[block_id]), recipe['boundaries'],
                                                    index, listing['text'])
                        if rows and rows == list(range(rows[0], rows[-1] + 1)):
                            passages.append(dict(first_row=rows[0] - 1, last_row=rows[-1],
                                                 boundary_index=index, decision='Keep'))
                if layout or any(recipe.get(key) for key in ('numbered_rem_source', 'basic_checksum_prefix', 'omit_rows')):
                    located = {d.get('boundary_index') for d in reviewed + passages + excerpt_spans}
                    for index, boundary in enumerate(recipe['boundaries']):
                        if index in located or boundary['decision'] != 'Keep' or boundary['match'] in counts:
                            continue
                        excerpt = source_column_excerpt(boundary['match'], recipe)
                        if excerpt is None:
                            continue
                        needle = '\n' + excerpt + '\n'
                        start = padded.find(needle)
                        if start >= 0 and padded.find(needle, start + 1) < 0:
                            first = padded.count('\n', 0, start) + 1
                            passages.append(dict(first_row=first, last_row=first + excerpt.count('\n'),
                                                 boundary_index=index, decision='Keep'))
                        elif layout and recipe.get('logical_joins') and recipe.get('items') == listing['blocks']:
                            physical = '\n'.join(block_text(blocks[i]).removesuffix('\n') for i in recipe['items'])
                            if physical.count(boundary['match']) != 1:
                                continue
                            source_text = scan_assembly_source(physical, layout)
                            decisions = [dict(decision='Keep', match=excerpt), *recipe['logical_joins']]
                            rows = kept_rows_after_joins(source_text, decisions, 0, listing['text'])
                            if rows and rows == list(range(rows[0], rows[-1] + 1)):
                                passages.append(dict(first_row=rows[0] - 1, last_row=rows[-1],
                                                     boundary_index=index, decision='Keep'))
                if excerpt_spans:
                    record['catalog_passage_fragments'] = excerpt_spans
                if fragments:
                    record['catalog_join_fragments'] = fragments
                if passages:
                    record['catalog_passages'] = passages
                if reviewed:
                    record['catalog_row_boundaries'] = reviewed
            spans = addressed_boundaries(listing['text'])
            if spans:
                record['keep_addressed_rows'] = spans
            if target.suffix.lower() == '.bat':
                kept = batch_label_boundaries(listing['text'])
                if kept:
                    record['keep_before_batch_labels'] = kept
                    lines = listing['text'].splitlines()
                    commands = [row + 1 for row in kept if row < len(lines) and
                                re.match(r'^\s*@?(?:echo|copy|if|goto|shift|cls|check|prog)\s+\S',
                                         lines[row], re.I)]
                    if commands:
                        record['keep_after_batch_labels'] = commands
            if target.suffix in ('.c', '.C', '.h', '.cpp', '.hpp'):
                rows = listing['text'].splitlines()
                directives = [bool(CPP_COMPLETE_DIRECTIVE.fullmatch(row)) for row in rows]
                kept = [i for i, (left, right) in enumerate(zip(directives, directives[1:]), 2)
                        if left and right]
                if kept:
                    record['keep_before_preprocessor_rows'] = kept
            if target.suffix in ('.f', '.for'):
                starts = fixed_form_statement_starts(listing['text'])
                if starts:
                    record['keep_before_fixed_form_statements'] = starts
                continued = fixed_form_continuations(listing['text'])
                if continued:
                    record['keep_before_fixed_form_rows'] = continued
            if target.suffix.lower() == '.bas':
                spans = numbered_basic_boundaries(listing['text'])
                if spans:
                    record['keep_numbered_basic_rows'] = spans
            if record.get('keep_addressed_rows') or record.get('keep_numbered_basic_rows'):
                edges = source_block_transitions(listing, blocks)
                for rule in ('addressed', 'numbered_basic'):
                    spans = record.get(f'keep_{rule}_rows', [])
                    matches = [edge for edge in edges if any(
                        s['first_row'] <= edge['after_export_row'] < s['last_row'] for s in spans)]
                    if matches:
                        record[f'keep_{rule}_block_transitions'] = matches
            review = recipe.get('boundary_review', '')
            counted = reviewed_break_count(review)
            if counted == len(listing['text'].splitlines()) - 1:
                record['counted_keep_review'] = dict(breaks=counted, reason=review)
            elif review.startswith(('Keep all breaks. ', 'Keep the restored row boundaries. ')):
                record['whole_listing_keep_review'] = review
            partial = re.match(r'^Keep (\d+) of the (\d+) surviving boundaries\.', review)
            if partial:
                record['partial_keep_review'] = dict(keep=int(partial[1]), total=int(partial[2]), reason=review)
            if basic := basic_indexes.get(record['path']):
                record['basic_index_evidence'] = dict(
                    archive=basic['archive'], index=basic['index'], groups=basic['indexed_groups'],
                    keep_spans=basic['keep_indexed_basic_rows'],
                    continuations=[dict(before_row=item['export_row'], decision=item['decision'])
                                   for item in basic['reviewed_continuations']])
            before = re.match(r'^Keep the (\d+) breaks before (?:visibly )?numbered BASIC statements\.', review)
            between = re.match(r'^Keep the breaks between the (\d+) numbered BASIC rows\.', review)
            if (before or between) and target.suffix.lower() == '.bas':
                continuation_rows = {item['before_row'] for item in
                                     record.get('basic_index_evidence', {}).get('continuations', [])}
                continuation_rows.update(item['before_row'] for item in record.get('catalog_row_boundaries', [])
                                         if item['decision'] == 'Uncertain')
                for passage in record.get('catalog_passages', []):
                    if passage['decision'] == 'Uncertain':
                        continuation_rows.update(range(passage['first_row'] + 1, passage['last_row'] + 1))
                numbered = [(n, int(label[1])) for n, line in enumerate(listing['text'].splitlines(), 1)
                            if n not in continuation_rows and (label := re.match(r'^\s*(\d+)\b', line))]
                starts = [n for n, _ in numbered if n > 1]
                increasing = all(left[1] < right[1] for left, right in zip(numbered, numbered[1:]))
                if increasing and ((before and len(starts) == int(before[1])) or
                                   (between and len(numbered) == int(between[1]) == len(listing['text'].splitlines()))):
                    record['reviewed_basic_starts'] = dict(before_rows=starts, reason=review)
            record['retained_catalog_coverage'] = retained_catalog_coverage(record, listing['text'])
            yield record
        for listing in listings:
            for anchor in listing['blocks']:
                regions = ([anchor.removeprefix('figure:')] if anchor.startswith('figure:')
                           else blocks.get(anchor, {}).get('regionIds', []))
                for region in regions:
                    files_by_region.setdefault(region, set()).add(listing['file'])
        regions = {r['id']: r for r in doc['scan']['regions']}
        page_key = 'source_index' if jpeg else 'pdf_index'
        code_on_page = {}
        exports_by_page_asset = {}
        for region_id, filenames in files_by_region.items():
            region = regions.get(region_id, {})
            digest = region.get('asset', {}).get('sha256')
            if digest and page_key in region:
                exports_by_page_asset.setdefault((region[page_key], digest), set()).update(filenames)
            if region.get('kind') == 'code' and page_key in region:
                code_on_page.setdefault(region[page_key], []).append((region, filenames))
        references = dict(catalog.get('figure_listing_references', {}).get(key, {}))
        reviewed_panels = {}
        if evidence_file := catalog.get('figure_boundary_evidence', {}).get(key):
            evidence_path = Path('metadata/catalog/logical-lines') / evidence_file
            evidence = read(ROOT / evidence_path)
            reviewed_panels = {panel.get('figure', panel['region']): panel for panel in evidence['panels']}
        for figure in doc['scan']['figures']:
            related = {name for region in figure['region_ids'] for name in files_by_region.get(region, ())}
            enclosed = {}
            for region_id in figure['region_ids']:
                panel = regions[region_id]
                digest = panel.get('asset', {}).get('sha256')
                related.update(exports_by_page_asset.get((panel.get(page_key), digest), ()))
                x0, y0, x1, y1 = panel['bbox']
                for code, filenames in code_on_page.get(panel.get(page_key), []):
                    left, top, right, bottom = code['bbox']
                    if x0 <= left < right <= x1 and y0 <= top < bottom <= y1:
                        enclosed[code['id']] = sorted(filenames)
            record = dict(**source, kind='figure', figure=figure['id'], regions=figure['region_ids'],
                       caption=figure.get('caption') or '', asset=figure.get('asset'), related_exports=sorted(related),
                       enclosed_code_exports=enclosed)
            if reference := references.pop(figure['id'], None):
                if not set(reference.get('files', [])) <= files:
                    raise ValueError(f'Caption references a missing listing: {figure["id"]}')
                for block_id in reference.get('blocks', []):
                    page_numbers = {regions[r][page_key] for r in figure['region_ids']}
                    source_regions = [r for r in blocks[block_id]['regionIds']
                                      if regions[r][page_key] in page_numbers]
                    if not source_regions:
                        raise ValueError(f'Figure and reference block have no common page: {block_id}')
                    record.setdefault('reference_block_regions', {})[block_id] = source_regions
                record['listing_reference'] = reference
            if panel := reviewed_panels.pop(figure['id'], None):
                if panel['region'] not in record['regions']:
                    raise ValueError(f'Reviewed region differs: {panel["region"]}')
                if 'first_label' in panel:
                    if panel['sha256'] != record['asset']['sha256']:
                        raise ValueError(f'Numbered panel asset differs: {panel["region"]}')
                    record['numbered_figure_review'] = dict(
                        decision='Keep', first_label=panel['first_label'], last_label=panel['last_label'],
                        internal_breaks=panel['last_label'] - panel['first_label'],
                        evidence=str(evidence_path), region=panel['region'])
                else:
                    first, last = (int(address, 16) for address in panel['printed_address_range'])
                    rows = sum(end - start + 1 for start, end in panel['printed_dump_rows_in_draft'])
                    if last - first != 8 * (rows - 1):
                        raise ValueError(f'Printed dump panel differs: {panel["figure"]}')
                    record['printed_dump_review'] = dict(decision='Keep', internal_breaks=rows - 1,
                                                         evidence=str(evidence_path), region=panel['region'])
            spans = addressed_boundaries(record['caption'])
            if spans:
                record['keep_addressed_caption_rows'] = spans
            yield record
        if references:
            raise ValueError(f'Missing referenced figures: {sorted(references)}')
        if reviewed_panels:
            raise ValueError(f'Missing reviewed dump figures: {sorted(reviewed_panels)}')
        for i, b in blocks.items():
            if i in used or b['type'] != 'paragraph':
                continue
            text = '\n'.join(''.join(r.get('text', '') for r in p['runs']) for p in b['paragraphs'])
            spans = addressed_boundaries(text)
            if spans:
                regions = b.get('regionIds', [])
                neighbors = {name for region in regions for name in files_by_region.get(region, ())}
                rows = text.splitlines()
                matches = {}
                for listing in listings:
                    if listing['file'] not in neighbors:
                        continue
                    exported = listing['text'].splitlines()
                    covered = []
                    for span in spans:
                        excerpt = rows[span['first_row'] - 1:span['last_row']]
                        starts = [i for i, line in enumerate(exported) if line == excerpt[0]
                                  and exported[i:i + len(excerpt)] == excerpt]
                        if starts:
                            covered.append(dict(**span, export_first_rows=[i + 1 for i in starts]))
                    if covered:
                        matches[listing['file']] = covered
                yield dict(**source, kind='addressed-prose', block=i, regions=regions,
                           keep_addressed_rows=spans, matching_export_spans=matches,
                           sha256=hashlib.sha256(text.encode()).hexdigest())
            rows = text.splitlines()
            if numbered_basic_boundaries(text) or any(
                    statement.match(left) and statement.match(right) for left, right in zip(rows, rows[1:])
            ):
                review = catalog.get('reviewed_tables', {}).get(key, {}).get(i)
                if review and hashlib.sha256(text.encode()).hexdigest() == review['sha256']:
                    yield dict(**source, kind='reviewed-table', block=i, **review)
                else:
                    yield dict(**source, kind='prose-candidate', block=i)
        seen_articles.add(article_id)
    if set(entries) - seen_articles:
        raise ValueError(f'Missing reader articles: {sorted(set(entries) - seen_articles)}')


def indexed_block_joins(archive, corrections, spec, exported):
    """Map literal joins back to indexed rows when the full block recipe replays."""
    article = read(archive.with_name('article.json'))
    blocks = {b['id']: b['text'] for b in article['blocks'] if b['kind'] == 'code'}
    source = ''.join(blocks.values()).encode()
    digest = hashlib.sha256(source).hexdigest()
    if not any(d['path'] == 'listing.txt' and d['sha256'] == digest for d in article['downloads']):
        return []
    offsets = {}
    offset = 0
    for block, text in blocks.items():
        offsets[block] = offset
        offset += len(text.encode())
    indexed = {}
    for row in corrections['listing_line_index']:
        if row.get('download') != 'listing.txt' or not row.get('line_id'):
            continue
        start = row['utf8_byte_start']
        for position, line in enumerate(source[start:row['utf8_byte_end_exclusive']].splitlines(keepends=True), 1):
            end = start + len(line)
            indexed[start] = (end, row, position)
            start = end
    ids = []
    positions = []
    parts = []
    selected = [spec['block']] if 'block' in spec else spec['blocks']
    for block in selected:
        if block not in blocks:
            return []
        lines = blocks[block].splitlines(keepends=True)
        first, last = spec.get('rows', (1, len(lines)))
        if not 1 <= first <= last <= len(lines):
            return []
        start = offsets[block] + sum(len(line.encode()) for line in lines[:first - 1])
        for line in lines[first - 1:last]:
            end = start + len(line.encode())
            item = indexed.get(start)
            if not item or item[0] != end or not line.endswith('\n'):
                return []
            row = item[1]
            if row.get('block_id', block) != block and not any(
                segment.get('block_id') == block and segment.get('download') == 'listing.txt'
                and segment['utf8_byte_start'] <= start and end <= segment['utf8_byte_end_exclusive']
                for segment in row.get('segments', [])
            ):
                return []
            parts.append(line)
            ids.append(item[1]['line_id'])
            positions.append(item[2])
            start = end
    text = ''.join(parts)
    for join in spec['joins']:
        if text.count(join['match']) != join.get('occurrences', 1):
            return []
        text = text.replace(join['match'], join['replacement'])
    origins = [[] for _ in range(len(ids) + 1)]
    apply_tracked_joins(''.join(parts), origins, spec['joins'], 'indexed')
    if text != exported:
        for boundary in spec.get('boundaries', []):
            if boundary['decision'] != 'Join':
                continue
            before = boundary['match']
            after = boundary['replacement']
            if (before.count('\n') != 2 or '\n\n' not in before or
                    after != before.replace('\n\n', '\n') or text.count(before) != 1):
                return []
            blank = text.count('\n', 0, text.index(before) + before.index('\n')) + 1
            if origins[blank]:
                return []
            origins.pop(blank)
            text = text.replace(before, after)
        if spec.get('scan_assembly_columns'):
            projected = source_column_excerpt(text, spec)
            if projected is None or len(projected.splitlines()) != len(text.splitlines()):
                return []
            text = projected + '\n'
        if text != exported:
            return []
    return [dict(export_row=n, join_index=e['join_index'],
                 source_rows=ids[e['after_physical_row'] - 1:e['after_physical_row'] + 1],
                 rows_within_index_entries=positions[e['after_physical_row'] - 1:e['after_physical_row'] + 1])
            for n, entries in enumerate(origins, 1) for e in entries]


def indexed_join_locations(archive, corrections, groups, rows, decisions, exported, spec, recipes):
    """Replay indexed BASIC groups in export order and locate each physical join."""
    if not rows or not all(row.get('listing_id') in groups and 'line_id' in row for row in rows):
        return []
    reviewed = {row['line_id']: row.get('physical_line_ids', row.get('source_parts', []))
                for row in rows}
    wrapped = {line for line, ids in reviewed.items() if len(ids) > 1}
    if not wrapped or wrapped != set(decisions):
        return []
    article = read(archive.with_name('article.json'))
    source = ''.join(b['text'] for b in article['blocks'] if b['kind'] == 'code').encode()
    digest = hashlib.sha256(source).hexdigest()
    if not any(d['path'] == 'listing.txt' and d['sha256'] == digest for d in article['downloads']):
        return []
    parts = []
    for group in groups:
        logical_ids = [row['line_id'] for row in rows if row['listing_id'] == group]
        physical = [r['line_id'] for r in corrections['listing_line_index'] if r['listing_id'] == group]
        companion = None
        if 'leading_companion' in spec:
            prompt = recipes[spec['leading_companion']]
            first, last = prompt['rows']
            block, = (b for b in article['blocks'] if b['id'] == prompt['block'])
            if first != 1 or last < first:
                raise ValueError(f'{archive}/{group}: invalid leading companion range')
            companion = block['text'].splitlines(keepends=True)[:last]
            physical = physical[len(companion):]
        annotations = spec.get('layout_rows', {})
        physical = [part for part in physical if part not in annotations]
        if physical != [part for line in logical_ids for part in reviewed[line]]:
            return []
        separators = {line: decisions[line] for line in logical_ids if line in decisions}
        parts.append(project(source, corrections, group, separators, companion, annotations))
    if ''.join(parts) != exported:
        return []
    locations = []
    export_row = 1
    for line, ids in reviewed.items():
        for i, decision in enumerate(decisions.get(line, [])):
            if isinstance(decision, dict) and decision['decision'] != 'Join':
                export_row += 1
                continue
            location = dict(export_row=export_row, source_rows=ids[i:i + 2])
            if isinstance(decision, dict):
                location.update(separator=decision['separator'], removed_indent=decision['indent'])
            else:
                location['separator'] = decision
            locations.append(location)
        export_row += 1
    return locations


def reviewed_basic_breaks(archive, corrections, rows, decisions, lines, labels):
    """Locate retained continuations by statement label and archived fragment bytes."""
    blocks = read(archive.with_name('article.json'))
    source = ''.join(b['text'] for b in blocks['blocks'] if b['kind'] == 'code').encode()
    digest = hashlib.sha256(source).hexdigest()
    if not any(d['path'] == 'listing.txt' and d['sha256'] == digest for d in blocks['downloads']):
        return []
    physical = {r['line_id']: r for r in corrections['listing_line_index'] if 'line_id' in r}
    cursor = 0
    breaks = []
    for row in rows:
        if cursor >= len(lines) or labels[cursor] != row['printed_line']:
            return []
        cursor += 1
        ids = row.get('physical_line_ids', row.get('source_parts', []))
        for i, decision in enumerate(decisions.get(row['line_id'], []), 1):
            if not isinstance(decision, dict) or decision.get('decision') not in ('Keep', 'Uncertain'):
                continue
            fragment = physical[ids[i]]
            raw = source[fragment['utf8_byte_start']:fragment['utf8_byte_end_exclusive']].decode().removesuffix('\n')
            if cursor >= len(lines) or not lines[cursor].startswith(raw) or (not raw and lines[cursor]):
                return []
            sides = []
            for line_id in ids[i - 1:i + 1]:
                part = physical[line_id]
                start, end = part['utf8_byte_start'], part['utf8_byte_end_exclusive']
                if not 0 <= start <= end <= len(source):
                    raise ValueError(f'{archive}/{line_id}: invalid archived row extent')
                sides.append(dict(line_id=line_id, block=part['block_id'],
                                  utf8_byte_start=start, utf8_byte_end_exclusive=end))
            breaks.append(dict(export_row=cursor + 1, source_row=ids[i], source_rows=sides,
                               printed_line=row['printed_line'], **decision))
            cursor += 1
    return breaks if cursor == len(lines) else []


def reviewed_passage_breaks(boundaries, lines, actual, expected):
    candidates = []
    for decision in boundaries:
        if decision['decision'] not in ('Uncertain', 'Keep'):
            continue
        passage = decision['match'].split('\n')
        if len(passage) < 2:
            continue
        positions = [i for i, line in enumerate(lines) if line == passage[0]
                     and lines[i:i + len(passage)] == passage]
        if len(positions) == 1:
            candidates.extend(dict(export_row=positions[0] + offset + 1, **decision)
                              for offset in range(1, len(passage)))
    skipped = {item['export_row'] for item in candidates}
    if [n for i, n in enumerate(actual, 1) if i not in skipped] == expected:
        return candidates
    return []


def indexed_keep_spans(labels, continuations=(), kept_blanks=()):
    """Keep boundaries between increasing labels aligned with the source index."""
    spans = []
    fragments = {item['export_row'] for item in continuations}
    blanks = set(kept_blanks)
    previous_label = None
    for row, (left, right) in enumerate(zip(labels, labels[1:]), 1):
        if row not in fragments and row not in blanks:
            previous_label = left
        if row + 1 in fragments:
            continue
        if row + 1 not in blanks and (previous_label is None or right is None or previous_label >= right):
            continue
        if spans and spans[-1]['last_row'] == row:
            spans[-1]['last_row'] += 1
        else:
            spans.append(dict(first_row=row, last_row=row + 1))
    return spans


def check_indexed_catalog_joins(spec, locations, path):
    """Require both source rows for each literal catalog join in an indexed export."""
    if not spec.get('joins'):
        return
    expected = {i: join.get('occurrences', 1) for i, join in enumerate(spec['joins'])}
    if Counter(item['join_index'] for item in locations) != expected or any(
        len(item['source_rows']) != 2 for item in locations
    ):
        raise ValueError(f'{path}: incomplete physical-row references for catalog joins')


def native_basic_inventory(folder, volume, article, archive, recipes, corrections):
    """Compare the native BASIC statement index when its fragments identify the export block."""
    by_block = {}
    for row in corrections.get('basic_logical_line_index', []):
        if not isinstance(row, dict):
            continue
        blocks = {part.get('block_id') for part in row.get('fragments', [])}
        if len(blocks) == 1:
            by_block.setdefault(blocks.pop(), []).append(row)
    for name, spec in recipes.items():
        blocks = spec.get('blocks', [spec.get('block', name)])
        if spec.get('format') != 'bas' or not all(block in by_block for block in blocks):
            continue
        rows = [row for block in blocks for row in by_block[block]]
        expected = [row.get('printed_line_number') for row in rows]
        if not expected or any(type(label) is not int for label in expected):
            continue
        path = folder / volume / article / (spec.get('basename', name) + '.bas')
        lines = path.read_text().splitlines()
        joined = {}
        for i, row in enumerate(rows):
            if not i or not row.get('opening_in_prior_native') or expected[i] != expected[i - 1]:
                continue
            fragments = rows[i - 1]['fragments'] + row['fragments']
            physical = '\n'.join(part['transcription_excerpt'] for part in fragments)
            position = i - 1 - len(joined)
            if position < len(lines) and any(j['match'] == physical and j['replacement'] == lines[position]
                                             for j in spec.get('joins', [])):
                joined[i] = row['printed_line_number']
        expected = [label for i, label in enumerate(expected) if i not in joined]
        actual = [int(m[1]) if (m := re.match(r'^\s*([0-9]+)', line)) else None for line in lines]
        mismatch = next((i for i, (a, b) in enumerate(zip(expected, actual), 1) if a != b), None)
        if mismatch is None and len(expected) != len(actual):
            mismatch = min(len(expected), len(actual)) + 1
        retained = reviewed_passage_breaks(spec.get('boundaries', []), lines, actual, expected) if mismatch else []
        kind = 'label-difference' if mismatch else 'matching-labels'
        if retained:
            kind = 'matching-labels-with-reviewed-continuations'
        indexed_joins = []
        matches = {}
        for index, join in enumerate(spec.get('joins', [])):
            matches.setdefault(join['match'], []).append((index, join['replacement']))
        if kind != 'label-difference' and matches:
            groups = []
            for i, row in enumerate(rows):
                if i in joined:
                    groups[-1].extend(row['fragments'])
                else:
                    groups.append(list(row['fragments']))
            continuations = {item['export_row'] for item in retained}
            openings = ((n, line) for n, line in enumerate(lines, 1) if n not in continuations)
            for parts, (number, line) in zip(groups, openings, strict=True):
                if number + 1 in continuations:
                    continue
                if len(parts) < 2:
                    continue
                merged = parts[0]['transcription_excerpt']
                traced = []
                for left, right in zip(parts, parts[1:]):
                    prefix = ''
                    before = merged + '\n' + right['transcription_excerpt']
                    candidates = matches.get(before, [])
                    if not candidates and merged.endswith(left['transcription_excerpt']):
                        before = left['transcription_excerpt'] + '\n' + right['transcription_excerpt']
                        prefix = merged.removesuffix(left['transcription_excerpt'])
                        candidates = matches.get(before, [])
                    if len(candidates) != 1:
                        break
                    index, replacement = candidates[0]
                    merged = prefix + replacement
                    if traced and index <= traced[-1]['join_index']:
                        break
                    traced.append(dict(export_row=number, join_index=index,
                                       source_rows=[dict(region=p['region_id'], row=p['panel_row'],
                                                         block=p['block_id']) for p in (left, right)]))
                else:
                    if merged == line:
                        indexed_joins.extend(traced)
        check_indexed_catalog_joins(spec, indexed_joins, path)
        yield dict(volume=volume, article=article, medium='pdf', group=name,
                   indexed_groups=list(dict.fromkeys(row['group_id'] for row in rows)),
                   index='basic_logical_line_index', indexed_joins=indexed_joins, archive=str(archive.relative_to(ROOT)),
                   export=str(path.relative_to(ROOT)), indexed_rows=len(expected), export_rows=len(lines),
                   keep_indexed_basic_rows=indexed_keep_spans(actual, retained) if kind != 'label-difference' else [],
                   joined_segment_labels=list(joined.values()), first_different_row=mismatch,
                   kind=kind, reviewed_continuations=retained)


def indexed_basic_inventory(folder):
    """Compare linked PDF BASIC exports with ordered archival statement labels."""
    import itertools

    catalogs = {}
    for record in map(json.loads, (folder / 'collection-inventory.jsonl').read_text().splitlines()):
        if record['medium'] != 'pdf':
            continue
        volume, article = record['volume'], record['article']
        if volume not in catalogs:
            catalogs[volume] = read(ROOT / f'metadata/catalog/logical-lines/{volume}.json')['articles']
        recipes = catalogs[volume].get(article, {})
        archive = ROOT / record['map']
        if not recipes:
            continue
        corrections = read(archive.with_name('corrections.json'))
        if not record['pdf_groups']:
            yield from native_basic_inventory(folder, volume, article, archive.with_name('corrections.json'),
                                              recipes, corrections)
        for group in record['pdf_groups']:
            names = set(record['pdf_group_block_exports'].get(group, {}))
            names.update(record['pdf_group_region_exports'].get(group, {}))
            if group in recipes:
                names.add(group)
            for name in sorted(names):
                spec = recipes[name]
                basename = spec.get('basename', name)
                path = folder / volume / article / (basename + '.bas')
                if spec.get('format', 'bas') != 'bas' or not path.is_file():
                    continue
                segments = spec.get('numbered_segments', {})
                groups = list(segments) or spec.get('indexed_label_groups', [group])
                if group in groups and group != groups[0]:
                    continue
                if group not in groups:
                    groups = [group]
                program = next((entry for entry in corrections.get('source_program_index', [])
                                if entry.get('ordered_fragment_ids') == spec.get('blocks', [])
                                and group in entry.get('ordered_fragment_ids', [])
                                and entry.get('source_labels')), None)
                if program:
                    groups = program['ordered_fragment_ids']
                    if group != groups[0]:
                        continue
                    index = 'source_basic_logical_line_index'
                    rows = [row for row in corrections.get(index, []) if row.get('program_id') == program['id']]
                    if not rows:
                        index = 'source_program_index'
                        rows = [{'printed_line': label} for label in program['source_labels']]
                    elif [row['printed_line'] for row in rows] != program['source_labels']:
                        raise ValueError(f'{volume}/{article}/{name}: program indexes disagree')
                else:
                    for index in ('logical_listing_line_index', 'listing_line_index'):
                        parts = [[row for row in corrections.get(index, []) if row.get('listing_id') == part]
                                 for part in groups]
                        if all(parts):
                            break
                    if not all(parts):
                        continue
                    rows = [row for part in parts for row in part]
                if spec.get('indexed_continuations'):
                    fragments = spec['indexed_continuations']
                    article_blocks = read(archive.with_name('article.json'))['blocks']
                    texts = {block['id']: block['text'] for block in article_blocks}
                    source = ''.join(texts[block] for block in spec['blocks']).encode()
                    indexed = {r['line_id']: source[r['utf8_byte_start']:r['utf8_byte_end_exclusive']].decode().removesuffix('\n')
                               for r in rows if r.get('printed_line') is None}
                    if indexed != fragments:
                        raise ValueError(f'{volume}/{article}/{name}: indexed continuations changed')
                    rows = [r for r in rows if r['line_id'] not in fragments]
                if any(type(row.get('printed_line')) is not int for row in rows):
                    continue
                expected = [row['printed_line'] for row in rows]
                lines = path.read_text().splitlines()
                actual = [int(m[1]) if (m := re.match(r'^\s*([0-9]+)', line)) else None
                          for line in lines]
                mismatch = next((i for i, pair in enumerate(itertools.zip_longest(expected, actual,
                                      fillvalue=object()), 1) if pair[0] != pair[1]), None)
                kind = 'label-difference' if mismatch else 'matching-labels'
                kept_blanks = []
                boundaries = spec.get('boundaries', spec)
                if segments and group in segments:
                    boundaries = {line: decisions for segment in segments.values()
                                  for line, decisions in segment.items()}
                if (mismatch and index == 'logical_listing_line_index' and '' in lines
                        and isinstance(boundaries, dict)):
                    expanded = []
                    for row in rows:
                        expanded.append(row['printed_line'])
                        decisions = boundaries.get(row.get('line_id'), [])
                        if decisions and isinstance(decisions[-1], dict) and decisions[-1].get('decision') == 'Keep':
                            expanded.append(None)
                            kept_blanks.append(len(expanded))
                    if expanded == actual and kept_blanks == [i for i, line in enumerate(lines, 1) if not line]:
                        kind = 'matching-labels-with-reviewed-blanks'
                    else:
                        kept_blanks = []
                source_range = None
                if mismatch and 'block' in spec and 'rows' in spec:
                    first, last = spec['rows']
                    physical = [r for r in corrections.get('listing_line_index', [])
                                if r.get('block_id') == spec['block'] and r.get('listing_id') == group]
                    if [r.get('physical_line') for r in physical] == list(range(1, len(physical) + 1)):
                        part = physical[first - 1:last]
                        blocks = read(archive.with_name('article.json'))['blocks']
                        source = next(b['text'] for b in blocks if b['id'] == spec['block'])
                        if (1 <= first <= last <= len(physical) and lines == source.splitlines()[first - 1:last]
                                and actual == [r.get('printed_line') for r in part]):
                            kind = 'matching-indexed-section'
                            source_range = [first, last]
                retained = []
                if kind == 'label-difference' and index == 'logical_listing_line_index' and isinstance(boundaries, dict):
                    retained = reviewed_basic_breaks(archive, corrections, rows, boundaries, lines, actual)
                    if retained:
                        kind = 'matching-labels-with-reviewed-continuations'
                if kind == 'label-difference' and isinstance(boundaries, list):
                    retained = reviewed_passage_breaks(boundaries, lines, actual, expected)
                    if retained:
                        kind = 'matching-labels-with-reviewed-continuations'
                joins = []
                if index == 'logical_listing_line_index' and isinstance(boundaries, dict):
                    joins = indexed_join_locations(archive, corrections, groups, rows, boundaries, path.read_text(), spec, recipes)
                if (spec.get('blocks') or spec.get('block')) and spec.get('joins') and not joins:
                    joins = indexed_block_joins(archive, corrections, spec, path.read_text())
                check_indexed_catalog_joins(spec, joins, path)
                yield dict(volume=volume, article=article, medium='pdf', group=group, indexed_groups=groups, index=index,
                           indexed_joins=joins,
                           archive=str(archive.with_name('corrections.json').relative_to(ROOT)),
                           export=str(path.relative_to(ROOT)), indexed_rows=len(expected),
                           export_rows=len(actual), first_different_row=mismatch,
                           keep_indexed_basic_rows=indexed_keep_spans(actual, retained, kept_blanks) if kind != 'label-difference' else [],
                           kind=kind, source_row_range=source_range, reviewed_blank_rows=kept_blanks, reviewed_continuations=retained)


def retained_catalog_coverage(record, text):
    """Count retained export breaks with explicit row or passage decisions."""
    decisions = {'Keep': set(), 'Uncertain': set()}
    for item in record.get('catalog_row_boundaries', []):
        if item['decision'] in decisions:
            decisions[item['decision']].add(item['before_row'])
    for passage in record.get('catalog_passages', []):
        if passage['decision'] in decisions:
            decisions[passage['decision']].update(range(passage['first_row'] + 1, passage['last_row'] + 1))
    for fragment in record.get('catalog_passage_fragments', []):
        decisions[fragment['decision']].update(fragment['before_rows'])
    decisions['Uncertain'].update(item['after_export_row'] + 1 for item in record.get('uncertain_panel_breaks', []))
    keep, uncertain = decisions.values()
    edges = set(range(2, len(text.splitlines()) + 1))
    if record.get('counted_keep_review') or record.get('whole_listing_keep_review'):
        keep.update(edges)
    if partial := record.get('partial_keep_review'):
        if partial['total'] == len(edges) and uncertain <= edges and partial['keep'] == len(edges - uncertain):
            keep.update(edges - uncertain)
    catalog_complete = keep | uncertain == edges and not keep & uncertain
    coverage = dict(breaks=len(edges), keep=len(keep & edges), uncertain=len(uncertain & edges),
                    complete=catalog_complete)
    supported = set(edges) if record.get('copy_con_input') else set()
    for key in ('keep_addressed_rows', 'keep_numbered_basic_rows'):
        for span in record.get(key, []):
            supported.update(range(span['first_row'] + 1, span['last_row'] + 1))
    supported.update(record.get('reviewed_basic_starts', {}).get('before_rows', []))
    if basic := record.get('basic_index_evidence'):
        for span in basic['keep_spans']:
            supported.update(range(span['first_row'] + 1, span['last_row'] + 1))
        for continuation in basic['continuations']:
            if continuation['decision'] == 'Uncertain':
                uncertain.add(continuation['before_row'])
            else:
                supported.add(continuation['before_row'])
    if span := record.get('keep_extracted_export_rows'):
        supported.update(range(span['first_row'] + 1, span['last_row'] + 1))
    if record.get('physical_export_row_count') == len(text.splitlines()):
        physical_uncertain = set(record['uncertain_before_export_rows'])
        uncertain.update(physical_uncertain)
        supported.update(edges - physical_uncertain)
    for key in ('keep_before_batch_labels', 'keep_after_batch_labels', 'keep_before_preprocessor_rows',
                'keep_before_fixed_form_statements', 'keep_before_fixed_form_rows'):
        supported.update(record.get(key, []))
    # An explicit unresolved reading takes precedence over a format-based candidate.
    keep.update(supported - uncertain)
    coverage['with_format_evidence'] = dict(keep=len(keep & edges), uncertain=len(uncertain & edges),
                                            complete=(keep | uncertain == edges and not keep & uncertain))
    return coverage


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reader-audit', action='store_true', help='Check the volunteer reader and inventory its exports')
    parser.add_argument('--indexed-basic-audit', action='store_true', help='Compare archived PDF labels to BASIC exports')
    args = parser.parse_args()
    folder = ROOT / 'work/logical-lines'
    if args.indexed_basic_audit:
        records = indexed_basic_inventory(folder)
        output = folder / 'indexed-basic-inventory.jsonl'
    elif args.reader_audit:
        records = reader_inventory(ROOT / 'dist/reading-room-volunteer/data', folder / 'reader.json')
        output = folder / 'reader-inventory.jsonl'
    else:
        records = inventory()
        output = folder / 'collection-inventory.jsonl'
    output.parent.mkdir(parents=True, exist_ok=True)
    counts = Counter()
    with NamedTemporaryFile('w', encoding='utf-8', dir=output.parent, delete=False) as stream:
        for entry in records:
            stream.write(json.dumps(entry, ensure_ascii=False) + '\n')
            counts[entry.get('kind', entry['medium'])] += 1
    Path(stream.name).replace(output)
    print(dict(counts))
