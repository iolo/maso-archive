import hashlib
import json
import re
from collections import defaultdict
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import source_listing_index as index


def input_digests(root):
    return {
        path.relative_to(root): hashlib.sha256(path.read_bytes()).digest()
        for tree in ('archive', 'metadata')
        for path in (root / tree).rglob('*') if path.is_file()
    }


class SourceListingPilotTests(unittest.TestCase):
    def assert_numbered_figure_coverage(self, root, entries, candidates):
        covered = defaultdict(set)
        references = defaultdict(list)
        for entry in entries:
            for witness in entry['witnesses']:
                folder = Path(witness['package']).parent
                covered[folder].update(r['region'] for r in witness['regions'])
                for reference in witness['figure_references']:
                    covered[folder].update(reference['regions'])
                ids = [ref['figure'] for ref in witness['figure_references']]
                self.assertEqual(len(ids), len(set(ids)), entry['key'])
                self.assertTrue(set(witness['related_figures']).issubset(ids), entry['key'])
                references[folder].extend(witness['figure_references'])
        for candidate in candidates:
            support = candidate.get('supporting_material')
            if support:
                covered[Path(support['package']).parent].update(r['region'] for r in support['regions'])

        unassigned = set()
        numbered = re.compile(r'^\s*[<〈《【(\[]?\s*(?:프로그램\s*리스트|소스\s*리스트|리스트|리스팅|listing|list|예제|예시|example|프로그램|program|루틴|routine|덤프|dump|코드|code)\s*[.:#-]?\s*\d', re.I)
        for folder in root.glob('archive/*/*/restoration/whole-issue/articles/[0-9][0-9][0-9][0-9]'):
            package = folder / 'article.json'
            if not package.exists():
                package = folder / 'map.json'
            if not package.exists():
                continue
            doc = json.loads(package.read_text())
            items = doc.get('blocks', [])
            reading = folder / 'reading.json'
            if reading.exists():
                items = items + json.loads(reading.read_text())['items']
            captions = {item['id']: item.get('text', '') for item in items}
            figures = doc['figures'] + [item for item in items if item.get('kind') == 'figure']
            relative = folder.relative_to(root)
            declared = {figure['id']: figure['region_ids'] for figure in figures}
            regions = {region['id']: region for region in doc['regions']}
            for reference in references[relative]:
                figure_id = reference['figure']
                if figure_id in declared:
                    self.assertEqual(reference['regions'], declared[figure_id], (relative, figure_id))
                else:
                    self.assertEqual(reference['regions'], [figure_id], (relative, figure_id))
                    self.assertEqual(regions[figure_id]['kind'], 'figure')
            for figure in figures:
                caption = figure.get('caption') or captions.get(figure.get('caption_block_id'), '')
                mentions_listing = re.search(r"(?:리스트|listing)\s*\d", caption, re.I)
                listing_id = re.search(r'(?:^|[-_])(?:listing|dump|code|loader)(?:[-_0-9]|$)', figure['id'])
                if not (numbered.match(caption) or mentions_listing or listing_id):
                    continue
                if not figure['region_ids'] or set(figure['region_ids']) - covered[relative]:
                    unassigned.add((str(relative), figure['id']))

        # The numbered CompuServe menu and forum directory are service references.
        compuserve = 'archive/pdf/1991-08/restoration/whole-issue/articles/0007'
        expected = {(compuserve, figure) for figure in
                    ('a-p159-list1-image', 'b-p161-list2-image', 'b-p162-list2-image')}
        # These examples illustrate generations of Conway's Game of Life.
        life = 'archive/scans/1985-06/restoration/whole-issue/articles/0006'
        expected.update((life, figure) for figure in ('blinker', 'block', 'sequence'))
        # Example of illustrating a manuscript in the contributor instructions.
        expected.add(('archive/pdf/1988-01/restoration/whole-issue/articles/0037', 'example-panel-original'))
        # A prose closing mark and a screen with a disputed printed listing number.
        expected.add(('archive/pdf/1991-09/restoration/whole-issue/articles/0015', 'p286-closing-mark'))
        expected.add(('archive/pdf/1995-03/restoration/whole-issue/articles/0051', 'a-screen4'))
        # Identifiers can also name compiler prompts, reference tables and illustrations.
        for medium, volume, article, figures in [
            ('pdf', '1984-08', '0016', ['opening-fortran-110-listing-file-screen-original-p110r05',
                                        'opening-fortran-110-opening-code-screen-original-p110r19']),
            ('pdf', '1992-12', '0034', ['p414-code-table-original']),
            ('pdf', '1984-09', '0023', ['region-code-table']),
            ('pdf', '1984-02', '0028', ['segment-01-loader-process']),
            ('scans', '1984-11', '0018', ['c-listing-paper-illustration']),
            ('pdf', '1984-12', '0002', ['listing-p32-photo']),
            ('pdf', '1995-07', '0092', ['code-portrait']),
            ('pdf', '1984-05', '0025', ['middle-a-figure-11-command-code', 'middle-a-figure-12-status-code']),
            ('scans', '1987-01', '0003', ['punch-code']),
            ('scans', '1987-12', '0039', ['code']),
        ]:
            package = f'archive/{medium}/{volume}/restoration/whole-issue/articles/{article}'
            expected.update((package, figure) for figure in figures)
        self.assertEqual(unassigned, expected)

    def test_clean_offline_builds_and_reference_lookups(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            patterns = [
                'metadata/catalog/source-listings/*.json',
                'metadata/catalog/logical-lines/**/*.json',
                'metadata/catalog/scan-restoration/1984-04/logical-lines.json',
            ]
            for filename in ('article', 'map', 'reading', 'corrections'):
                patterns.append(f'archive/*/*/restoration/whole-issue/articles/*/{filename}.json')
            for pattern in patterns:
                for source in index.ROOT.glob(pattern):
                    target = root / source.relative_to(index.ROOT)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(source, target)
            original_inputs = input_digests(root)
            with patch.object(index, 'ROOT', root):
                for destination in ('one', 'nested/two'):
                    index.build(root / destination)
                    self.assertEqual(original_inputs, input_digests(root), destination)
            for filename in ('index.json', 'index.md', 'coverage.json', 'export-candidates.json'):
                self.assertEqual((root / 'one' / filename).read_bytes(), (root / 'nested/two' / filename).read_bytes())
            candidates = json.loads((root / 'one/export-candidates.json').read_text())
            coverage = json.loads((root / 'one/coverage.json').read_text())
            self.assertEqual(coverage['1984-03']['paper_witnesses'], 175)
            self.assertEqual(coverage['1984-09']['image_only_listings'], 5)
            self.assertEqual(coverage['1984-11']['open_identity_questions'],
                             ['1984-11/0027/unassigned-basic-panel'])
            entries = json.loads((root / 'one/index.json').read_text())
            self.assertEqual(set(coverage), {e['volume'] for e in entries} | {c['volume'] for c in candidates})
            for volume, counts in coverage.items():
                listings = [e for e in entries if e['volume'] == volume]
                exports = [c for c in candidates if c['volume'] == volume]
                witnesses = [w for e in listings for w in e['witnesses']]
                with self.subTest(volume=volume):
                    self.assertEqual(counts['listings'], len(listings))
                    self.assertEqual(counts['paper_witnesses'], len(witnesses))
                    self.assertEqual(counts['image_only_listings'], sum(
                        {w['availability'] for w in e['witnesses']} == {'image only'} for e in listings))
                    self.assertEqual(counts['open_identity_questions'],
                                     [e['key'] for e in listings if e.get('open_identity_question')])
                    self.assertEqual(counts['export_candidates'], len(exports))
                    self.assertEqual(counts['associated_exports'],
                                     sum(bool(c['listing_key'] or c.get('listing_keys')) for c in exports))
                    self.assertEqual(counts['supporting_exports'], sum('supporting_material' in c for c in exports))
                    self.assertEqual(len(exports), counts['associated_exports'] + counts['supporting_exports']
                                     + counts['pending_exports'])
            shell, = [c for c in candidates if c['recipe_id'] == 'b-p346-shell-example' and c['volume'] == '1991-09']
            self.assertEqual(shell['supporting_material']['context_block'], 'b-p346-shell-prose')
            self.assertIsNone(shell['listing_key'])
            paired = [c for c in candidates if c['listing_key'] == '1984-03/0020/binary-a']
            self.assertEqual({c['medium'] for c in paired}, {'pdf', 'scans'})
            self.assertEqual(len(coverage), 43)
            self.assertEqual(len(candidates), 7756)
            self.assertTrue(all(c['pending_exports'] == 0 for c in coverage.values()))
            self.assert_numbered_figure_coverage(root, entries, candidates)
            february_listing, = [e for e in entries if e['key'] == '1985-02/0055/list1']
            self.assertEqual([r['figure'] for r in february_listing['witnesses'][0]['figure_references']],
                             [f'list-{letter}-original' for letter in 'abcdefghi'])
            cpp_pair, = [e for e in entries if 'clrctrl.hpp' in e['printed_filenames']]
            self.assertEqual(cpp_pair['printed_filenames'], ['clrctrl.hpp', 'clrctrl.cpp'])
            self.assertEqual(cpp_pair['key'], '1992-12/0015/clrctrl-header')
            excerpt_cases = {
                '1987-02/0005/eg2-b': ['CLC', 'ROL $380', 'ROL $381'],
                '1987-01/0015/accumulator-addition': [
                    'CLC / LDA $FE / ADC #$20 / STA $AF',
                    'LDA $FF / ADC #$00 / STA $B0 / RTS',
                ],
            }
            for key, expected in excerpt_cases.items():
                entry, = [e for e in entries if e['key'] == key]
                reference = entry['witnesses'][0]['archived_text']
                reading = json.loads((root / reference['reading']).read_text())
                panel, = [i for i in reading['items'] if i['id'] == reference['item']]
                self.assertEqual([panel['caption'][a:b] for a, b in reference['character_ranges']], expected, key)
            previous_page = {}
            for entry in entries:
                primary = entry['witnesses'][0]
                page = primary['regions'][0]['printed_page']
                if str(page).isdecimal():
                    package = primary['package']
                    self.assertGreaterEqual(int(page), previous_page.get(package, 0), entry['key'])
                    previous_page[package] = int(page)
            source_regions = {
                (entry['volume'], entry['article'], witness['medium'], anchor['region'])
                for entry in entries for witness in entry['witnesses'] for anchor in witness['regions']
            }
            supporting_regions = {
                (c['volume'], c['article'], c['medium'], anchor['region'])
                for c in candidates if 'supporting_material' in c
                for anchor in c['supporting_material']['regions']
            }
            code_regions = set()
            for filename in ('article.json', 'map.json'):
                pattern = 'archive/*/*/restoration/whole-issue/articles/[0-9][0-9][0-9][0-9]/' + filename
                for path in root.glob(pattern):
                    _, medium, volume, _, _, _, article, _ = path.relative_to(root).parts
                    for region in json.loads(path.read_text())['regions']:
                        if region['kind'] == 'code':
                            code_regions.add((volume, article, medium, region['id']))
            # These four source regions preserve non-program material.
            reference_material = {
                ('1984-10', '0019', 'pdf', 'opening-af115-ascii-table'),  # ASCII lookup table
                ('1985-06', '0031', 'scans', 'p85-document'),  # Lara sample document
                ('1985-11', '0013', 'pdf', 'p228-handwriting'),  # handwritten scores
                ('1985-11', '0013', 'pdf', 'p228-screen-labels'),  # BANK PANIC game display
            }
            self.assertEqual(code_regions - source_regions - supporting_regions, reference_material)
            for path in (root / 'metadata/catalog/logical-lines').glob('*.json'):
                review = json.loads(path.read_text())
                for article, regions in review.get('figure_code_regions', {}).items():
                    for region in regions:
                        self.assertIn((review['volume'], article, review['source'], region), source_regions)
            self.assertEqual(coverage['1984-04']['associated_exports'], 93)
            self.assertEqual(coverage['1984-04']['pending_exports'], 0)
            scores, = [e for e in entries if e['key'] == '1984-04/0021/program']
            self.assertEqual([f['recipe_id'] for f in scores['witnesses'][0]['forms']], ['program', 'input', 'output'])
            embedded, = [e for e in entries if e['key'] == '1984-04/0001/p21-left-4']
            form, = embedded['witnesses'][0]['forms']
            self.assertEqual((form['prose_item'], form['filename']), ('p21-left-4', 'p21-left-4.bas'))
            self.assertEqual(coverage['1983-12']['associated_exports'], 91)
            self.assertEqual(coverage['1983-12']['pending_exports'], 0)
            screen, = [e for e in entries if e['key'] == '1983-12/0049/screen-session']
            self.assertEqual([f['items'] for f in screen['witnesses'][0]['forms']], [['screen-116']] * 3)
            self.assertEqual(coverage['1983-11']['associated_exports'], 105)
            self.assertEqual(coverage['1983-11']['supporting_exports'], 2)
            self.assertEqual(coverage['1983-11']['pending_exports'], 0)
            loops = [e for e in entries if e['volume'] == '1983-11' and e['article'] == '0029'
                     and e['id'] in ('for-template', 'fortran-increasing', 'basic-increasing')]
            self.assertEqual([e['language'] for e in loops], ['Pascal', 'Fortran', 'BASIC'])
            library = [e for e in entries if e['volume'] == '1983-11' and e['article'] == '0021']
            self.assertEqual([e['label'].split('.')[0] for e in library], [f'리스트 {i}' for i in range(1, 8)])
            self.assertEqual(len(library[-1]['witnesses'][0]['forms']), 10)
            submarine, = [e for e in entries if e['key'] == '1983-11/0017/submarine']
            self.assertEqual(submarine['label'], '잠수함 게임')
            self.assertEqual(len(submarine['witnesses'][0]['forms'][0]['blocks']), 17)
            self.assertEqual(coverage['1987-12']['associated_exports'], 78)
            self.assertEqual(coverage['1987-12']['pending_exports'], 0)
            sine, = [e for e in entries if e['key'] == '1987-12/0021/sine-function']
            self.assertEqual(sine['witnesses'][0]['forms'][0]['prose_rows'], [11, 14])
            polynomial, = [e for e in entries if e['key'] == '1987-11/0003/src']
            self.assertEqual(polynomial['witnesses'][0]['figure_references'],
                             [dict(figure='exec', role='output', regions=['exec']),
                              dict(figure='fig4', role='related figure', regions=['fig4'])])
            self.assertEqual(coverage['1987-11']['pending_exports'], 0)
            convert, = [e for e in entries if e['key'] == '1987-11/0036/c1']
            corrected = convert['witnesses'][0]['forms'][1]
            self.assertEqual(corrected['corrected_from'], 'c1')
            self.assertTrue(corrected['reading'].endswith('1987-12/restoration/whole-issue/articles/0017/reading.json'))
            msx = [e for e in entries if e['volume'] == '1985-09' and e['article'] == '0001']
            numerical = [e for e in entries if e['volume'] == '1985-09' and e['article'] == '0006']
            self.assertEqual([e['id'] for e in numerical if e['label'] == '리스트 5'],
                             ['basic5-1', 'basic7a-1'])
            life_versions = [e for e in entries if e['volume'] == '1985-09' and e['article'] == '0040']
            self.assertEqual([e['label'].split()[1] for e in life_versions], ['1', '1-1', '2', '2-1', '2-2', '3'])
            joystick = [e for e in entries if e['volume'] == '1985-09' and e['article'] == '0019']
            self.assertEqual([e['label'] for e in joystick], ['리스트 1', '리스트 2'])
            rom_dump, = [e for e in msx if e['id'] == 'fig09']
            self.assertEqual(rom_dump['witnesses'][0]['forms'][0]['items'], ['fig09-a-code', 'fig09-b-code'])
            self.assertEqual(sum(len(e['witnesses'][0]['forms']) for e in msx), 26)
            outputs = [(e['label'], f['figure']) for e in msx for f in e['witnesses'][0]['figure_references']]
            self.assertEqual(outputs, [(f'리스트 {i}', f'list{i:02}-output') for i in range(4, 9)])
            phone = [e for e in entries if e['volume'] == '1987-11' and e['article'] == '0002' and 'printed_filename' in e]
            self.assertEqual([e['printed_filename'] for e in phone], ['PHONE.H', 'PHONE.C'])
            scripts, = [e for e in entries if e['key'] == '1987-12/0007/OLD']
            old, new = scripts['witnesses'][0]['forms']
            self.assertEqual(old['items'], new['items'])
            self.assertLess(old['item_rows'][1], new['item_rows'][0])
            rabbit = [e for e in entries if e['volume'] == '1983-12' and e['article'] == '0015']
            self.assertEqual([e['label'].split('.')[0] for e in rabbit], [f'리스트 {i}' for i in range(1, 5)])
            life, = [e for e in entries if e['key'] == '1983-12/0009/program']
            form, = life['witnesses'][0]['forms']
            self.assertEqual(form['items'], ['input-49', 'array-51', 'display-start-53', 'display-cont-54', 'evolve-56'])
            self.assertTrue((root / form['reading']).is_file())
            solar, = [e for e in entries if e['key'] == '1984-04/0003/listing-a']
            self.assertEqual((solar['label'], solar['machine']), ('태양계', 'FC-100'))
            self.assertEqual([r['region'] for r in solar['witnesses'][0]['regions']],
                             ['listing-a', 'listing-b', 'listing-c', 'listing-d'])
            structures = [e for e in entries if e['volume'] == '1984-04' and e['article'] == '0025']
            self.assertEqual([e['label'] for e in structures], ['STK', 'POSTFIX', 'USEQ', 'USECQ'])
            self.assertEqual([r['region'] for r in structures[0]['witnesses'][0]['regions']],
                             ['stack-prog', 'push', 'pop'])
            techniques = [e for e in entries if e['volume'] == '1984-04' and e['article'] == '0023']
            self.assertEqual([e['label'] for e in techniques],
                             [f'그림 {i}' for i in range(1, 11)] + ['(애플용)', '(FC-100, SPC-1000용)'])
            relax = [e for e in entries if e['witnesses'][0]['article_title'] == '휴식의 시간']
            self.assertEqual([e['label'] for e in relax], ['리스트 1.', '리스트 2.'])
            self.assertEqual(relax[1]['witnesses'][0]['regions'][0]['region'], 'list2-a')
            by_file = {f['filename']: e for e in entries for w in e['witnesses'] for f in w['forms']}
            self.assertEqual(coverage['1984-03']['associated_exports'], 261)
            self.assertEqual(coverage['1984-03']['pending_exports'], 0)
            tape, = [e for e in entries if e['key'] == '1984-03/0019/opening-additional-dump']
            self.assertEqual([w['forms'][1]['recipe_id'] for w in tape['witnesses']],
                             ['opening-screen-code-image', 'opening-screen-code-image-text'])
            regression, = [e for e in entries if e['key'] == '1984-03/0023/program']
            for witness in regression['witnesses']:
                self.assertEqual(len(witness['forms']), 18)
                self.assertEqual(witness['forms'][0]['role'], 'source')
            conversion, = [e for e in entries if e['key'] == '1984-03/0015/conversion-listing-a']
            for witness in conversion['witnesses']:
                self.assertEqual([f['recipe_id'] for f in witness['forms']],
                                 ['conversion-listing-a', 'hex-input', 'hex-prompt'])
            syntax, = [e for e in entries if e['key'] == '1984-03/0021/syntax-instruction']
            pdf, scan = syntax['witnesses']
            self.assertEqual([f['regions'] for f in pdf['forms']], [['r32'], ['r32']])
            self.assertEqual([f['blocks'] for f in scan['forms']], [['syntax-instruction'], ['syntax-comment']])
            hunting, = [e for e in entries if e['key'] == '1984-03/0009/ending-main-listing-a']
            for witness in hunting['witnesses']:
                self.assertEqual([form['recipe_id'] for form in witness['forms']],
                                 ['ending-main-listing-a', 'opening-draw-example', 'opening-and-source-example',
                                  'annotated-program-excerpts'])
            adc, = [e for e in entries if e['key'] == '1984-03/0033/adc-program']
            self.assertEqual([len(w['forms']) for w in adc['witnesses']], [2, 1])
            machine_code = [e for e in entries if e['volume'] == '1984-03' and e['article'] == '0030']
            self.assertEqual([e['label'] for e in machine_code],
                             ['프로그램 리스트 1', 'LD A, 44H', '리스트 2.', 'LD DE, START ADDRESS', '리스트 3.'])
            correction, = [e for e in entries if e['key'] == '1984-03/0041/subway-correction']
            self.assertEqual([w['forms'][0]['recipe_id'] for w in correction['witnesses']],
                             ['subway-correction', 'underground-monster'])
            hourglass = [e for e in entries if e['volume'] == '1984-03' and e['article'] == '0004']
            self.assertEqual([e['label'] for e in hourglass],
                             ['스포트라이트Ⅱ', 'FC-100', 'SPC-1000', '애플(SCRN 사용)', '애플(로직 사용)'])
            self.assertTrue(all(w['caption'] == e['label'] for e in hourglass for w in e['witnesses']))
            partial, = [e for e in entries if e['key'] == '1984-03/0035/program']
            human_index = (root / 'one/index.md').read_text()
            self.assertIn('  - `p164r05` · row addresses 7160–71C0', human_index)
            self.assertIn('  - `ending-mc200-test-code` · printed rows 4–9', human_index)
            self.assertIn('  - `p252r09`', human_index)
            self.assertIn('  - Flowchart · `b-flow-4`', human_index)
            self.assertIn('  - Output · `exec`', human_index)
            self.assertIn('  - Source listing · `fig4`', human_index)
            self.assertIn('scans · scan index 152, page 150 · dog-a-107', human_index)
            self.assertIn('pdf · page 293, PDF index 295 · ', human_index)
            self.assertIn('printed filename `SPECIAL`', human_index)
            self.assertIn('image-only source · output3.bas (LIST output before patch)', human_index)
            section = human_index.split('## 1984-03 · 0035 · ', 1)[1].split('\n## ', 1)[0]
            self.assertIn(partial['witness_note'], section)
            self.assertEqual([w['forms'][0]['role'] for w in partial['witnesses']], ['partial source', 'source'])
            march = [e for e in entries if e['volume'] == '1984-03' and e['article'] == '0020']
            self.assertEqual([e['id'] for e in march],
                             ['test-a', 'binary-a', 'factorial', 'direct', 'indirect', 'polynomial-a'])
            for entry in march:
                self.assertEqual([w['medium'] for w in entry['witnesses']], ['pdf', 'scans'])
                blocks = []
                for w in entry['witnesses']:
                    doc = json.loads((root / w['package']).read_text())
                    block_id, = w['forms'][0]['blocks']
                    blocks.append(next(b['text'] for b in doc['blocks'] if b['id'] == block_id))
                self.assertEqual(*blocks)
            self.assertEqual(len(by_file['binary-a.pas']['witnesses']), 2)
            self.assertIs(by_file['b-listing-4.asm'], by_file['b-listing-4-printout.txt'])
            self.assertEqual(by_file['b-listing-4.asm']['witnesses'][0]['related_figures'], ['b-flow-4'])
            november = [e for e in entries if e['volume'] == '1984-11' and e['article'] == '0001' and '-listing-' in e['id']]
            self.assertEqual([e['label'].split()[1].rstrip('.') for e in november], list('12345678'))
            self.assertEqual(sum(len(e['witnesses'][0]['forms']) for e in november), 15)
            platform_versions = [e for e in entries if e['volume'] == '1984-04' and e['article'] == '0026']
            self.assertEqual([e['label'] for e in platform_versions], ['PET', 'SPC-1000, FC-100', '애플'])
            self.assertEqual([len(e['witnesses'][0]['regions']) for e in platform_versions], [3, 2, 2])
            emulator = [e for e in entries if e['volume'] == '1991-09' and e['article'] == '0010']
            self.assertEqual([e['printed_filename'] for e in emulator],
                             ['EHAN.C', 'EHAN2.C', 'COMBINE.C', 'KEY.C'])
            for number, entry in enumerate(emulator, 1):
                self.assertEqual(entry['label'], f"〈리스트 {number}〉 {entry['printed_filename']}")
            self.assertEqual(coverage['1991-09']['pending_exports'], 0)
            self.assertEqual(coverage['1991-09']['export_candidates'], 132)
            lifecycle, = [e for e in entries if e['key'] == '1991-09/0008/a-p237-lifecycle']
            self.assertEqual([f['role'] for f in lifecycle['witnesses'][0]['forms']], ['source', 'run transcript'])
            interpreter = [e for e in entries if e['volume'] == '1991-09' and e['article'] == '0011']
            self.assertEqual(len(interpreter), 22)
            stages = next(e for e in interpreter if e['id'] == 'a-p252-figure1')
            self.assertEqual([f['role'] for f in stages['witnesses'][0]['forms']], ['stage 1', 'stage 2', 'stage 3'])
            self.assertEqual(interpreter[-1]['printed_filename'], 'RUN.C')
            self.assertEqual(interpreter[-1]['witnesses'][0]['regions'][-1]['region'], 'c-p263-run-right')
            batches, = [e for e in entries if e['key'] == '1991-09/0019/b-p347-listing2']
            self.assertEqual([f['role'] for f in batches['witnesses'][0]['forms']], ['CL.BAT', 'TL.BAT'])
            database = [e for e in entries if e['volume'] == '1991-09' and e['article'] == '0015']
            self.assertEqual(len(database), 9)
            self.assertEqual(database[-1]['printed_filename'], 'MULTI.UDF')
            self.assertEqual(len(database[-2]['witnesses'][0]['forms']), 2)
            mayonet = [e for e in entries if e['volume'] == '1991-09' and e['article'] == '0018']
            self.assertEqual([e['kind'] for e in mayonet[:2]], ['command example'] * 2)
            series = mayonet[2:]
            self.assertEqual(len(series), 21)
            self.assertEqual(series[2]['printed_filename'], 'MAYONET4.PRJ')
            self.assertEqual(series[2]['kind'], 'project file')
            self.assertEqual(series[17]['printed_filename'], 'JAMING.C')
            self.assertEqual(series[17]['witnesses'][0]['forms'][0]['filename'], 'e-listing18.c')
            self.assertEqual(coverage['1984-09']['associated_exports'], 140)
            self.assertEqual(coverage['1984-09']['pending_exports'], 0)
            chain, = [e for e in entries if e['key'] == '1984-09/0020/chain']
            reference = chain['witnesses'][0]
            article_text = json.loads((root / reference['package']).read_text())
            for form, expected in zip(reference['forms'], ['100 CHAIN "PROG2"', '100 RUN PROG 2'], strict=True):
                block, = form['blocks']
                source = next(b['text'] for b in article_text['blocks'] if b['id'] == block)
                self.assertEqual(source[slice(*form['character_range'])].strip(), expected)
            z80 = [e for e in entries if e['volume'] == '1984-09' and e['article'] == '0018']
            self.assertEqual(len(z80), 4)
            for listing in z80:
                printed, source, dump = listing['witnesses'][0]['forms']
                self.assertEqual(printed['blocks'], source['blocks'])
                self.assertTrue(set(dump['blocks']).isdisjoint(printed['blocks']))
            inferno = [e for e in entries if e['volume'] == '1984-09' and e['article'] == '0010']
            self.assertEqual([e['label'] for e in inferno],
                             ['리스트 1. NIBBLE INFERNO', '리스트 2. INFERNO SHAPES', '리스트 3. INFERNO OBJ'])
            third, = [e for e in entries if e['key'] == '1984-09/0034/list-3']
            source, printout = third['witnesses'][0]['forms']
            self.assertEqual(source['regions'], printout['regions'])
            self.assertEqual(len(source['regions']), 7)
            hangul, = [e for e in entries if e['key'] == '1984-09/0032/apple-hangul']
            form, = hangul['witnesses'][0]['forms']
            self.assertEqual(len(form['regions']), 21)
            self.assertEqual(sum(note.startswith('Unverified') for note in form['notes']), 2)
            memory, = [e for e in entries if e['key'] == '1984-10/0027/memory-test-1']
            panels = memory['witnesses'][0]
            self.assertEqual(panels['availability'], 'image only')
            self.assertEqual([r['printed_row_range'] for r in panels['regions']], [[4, 9], [10, 64], [65, 119]])
            dumps = [w for e in entries for w in e['witnesses'] if e['kind'] == 'addressed dump' and w['availability'] == 'image only']
            self.assertEqual([len(w['regions']) for w in dumps], [24, 15])
            self.assertTrue(all(r['address_range'] for w in dumps for r in w['regions']))
