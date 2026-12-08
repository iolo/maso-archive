import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import source_listing_index as index


class SourceListingPilotTests(unittest.TestCase):
    def test_clean_offline_builds_and_reference_lookups(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            inputs = ['archive/scans/1984-11/restoration/whole-issue/articles/0001/corrections.json',
                      'metadata/catalog/scan-restoration/1984-04/logical-lines.json',
                      'metadata/catalog/logical-lines/evidence/1984-09-sam-reciter-boundaries.json']
            inputs.append('metadata/catalog/logical-lines/evidence/1984-10-memory-test-boundaries.json')
            for filename in ('article', 'corrections'):
                inputs.append(f'archive/pdf/1984-10/restoration/whole-issue/articles/0027/{filename}.json')
            inputs.extend(f'metadata/catalog/source-listings/{v}.json' for v in ('1984-03', '1984-04', '1984-09', '1984-10', '1984-11', '1991-09'))
            for volume in ('1984-05', '1984-06', '1984-07', '1984-08', '1984-12'):
                catalog = f'metadata/catalog/source-listings/{volume}.json'
                inputs.extend([catalog, f'metadata/catalog/logical-lines/{volume}.json'])
                for article in sorted({e['article'] for e in json.loads((index.ROOT / catalog).read_text())}):
                    package = f'archive/pdf/{volume}/restoration/whole-issue/articles/{article}'
                    inputs.extend([package + '/article.json', package + '/corrections.json'])
            november = json.loads((index.ROOT / 'metadata/catalog/source-listings/1984-11.json').read_text())
            for article in sorted({e['article'] for e in november}):
                package = f'archive/scans/1984-11/restoration/whole-issue/articles/{article}'
                inputs.extend([package + '/article.json', package + '/corrections.json'])
            october = json.loads((index.ROOT / 'metadata/catalog/source-listings/1984-10.json').read_text())
            for article in sorted({e['article'] for e in october}):
                inputs.append(f'archive/pdf/1984-10/restoration/whole-issue/articles/{article}/article.json')
            february_catalog = 'metadata/catalog/source-listings/1984-02.json'
            inputs.extend([february_catalog, 'metadata/catalog/logical-lines/1984-02.json'])
            for article in sorted({e['article'] for e in json.loads((index.ROOT / february_catalog).read_text())}):
                inputs.append(f'archive/pdf/1984-02/restoration/whole-issue/articles/{article}/article.json')
            november_catalog = 'metadata/catalog/source-listings/1983-11.json'
            inputs.extend([november_catalog, 'metadata/catalog/logical-lines/1983-11.json'])
            for article in sorted({e['article'] for e in json.loads((index.ROOT / november_catalog).read_text())}):
                inputs.append(f'archive/pdf/1983-11/restoration/whole-issue/articles/{article}/article.json')
            for article in ('0001', '0003', '0004', '0006', '0007', '0008', '0009', '0010', '0011', '0012', '0013', '0015', '0018', '0019', '0021', '0023', '0025', '0028', '0030', '0032', '0033', '0035', '0036', '0041', '0042'):
                for medium in ('pdf', 'scans'):
                    inputs.append(f'archive/{medium}/1984-03/restoration/whole-issue/articles/{article}/article.json')
            inputs.append('archive/scans/1984-03/restoration/whole-issue/articles/0026/article.json')
            inputs.extend(['metadata/catalog/source-listings/1987-12.json', 'metadata/catalog/logical-lines/1987-12.json'])
            for article in ('0001', '0002', '0003', '0005', '0006', '0007', '0008', '0017', '0021', '0022', '0024', '0025', '0026', '0027', '0028', '0038'):
                for filename in ('map', 'reading'):
                    inputs.append(f'archive/scans/1987-12/restoration/whole-issue/articles/{article}/{filename}.json')
            inputs.extend(['metadata/catalog/source-listings/1987-11.json', 'metadata/catalog/logical-lines/1987-11.json'])
            for article in ('0002', '0003', '0004', '0005', '0019', '0023', '0024', '0025', '0027', '0029', '0030', '0031', '0032', '0035', '0036'):
                for filename in ('map', 'reading'):
                    inputs.append(f'archive/scans/1987-11/restoration/whole-issue/articles/{article}/{filename}.json')
            inputs.extend(['metadata/catalog/source-listings/1985-09.json', 'metadata/catalog/logical-lines/1985-09.json'])
            for article in ('0001', '0002', '0005', '0006', '0007', '0008', '0009', '0010', '0011', '0012', '0013', '0016', '0018', '0019', '0020', '0024', '0026', '0038', '0040', '0042', '0043'):
                for filename in ('map', 'reading'):
                    inputs.append(f'archive/scans/1985-09/restoration/whole-issue/articles/{article}/{filename}.json')
            december = json.loads((index.ROOT / 'metadata/catalog/source-listings/1983-12.json').read_text())
            inputs.extend(['metadata/catalog/source-listings/1983-12.json', 'metadata/catalog/logical-lines/1983-12.json'])
            for article in sorted({entry['article'] for entry in december}):
                for filename in ('reading', 'map'):
                    inputs.append(f"archive/scans/1983-12/restoration/whole-issue/articles/{article}/{filename}.json")
            for catalog in ('1984-03', '1984-03-scans', '1984-09', '1984-10', '1984-11', '1991-09'):
                inputs.append(f'metadata/catalog/logical-lines/{catalog}.json')
            for article in ('0006', '0007', '0008', '0009', '0010', '0011', '0013', '0014', '0015', '0017', '0018', '0019', '0020', '0024',
                            '0027', '0028', '0030', '0032', '0033', '0034', '0040', '0043'):
                inputs.append(f'archive/pdf/1984-09/restoration/whole-issue/articles/{article}/article.json')
            for medium, volume, article, file in [
                ('pdf', '1984-03', '0020', 'article'), ('scans', '1984-03', '0020', 'article'),
                ('scans', '1984-04', '0015', 'map'), ('pdf', '1984-09', '0026', 'article'),
                ('scans', '1984-11', '0001', 'article'), ('pdf', '1991-09', '0018', 'article'), ('pdf', '1991-09', '0015', 'article'),
            ]:
                inputs.append(f'archive/{medium}/{volume}/restoration/whole-issue/articles/{article}/{file}.json')
            for article in ('0007', '0008', '0010', '0011', '0012', '0014', '0017', '0019', '0021', '0024', '0026'):
                inputs.append(f'archive/pdf/1991-09/restoration/whole-issue/articles/{article}/article.json')
            for article in ('0001', '0008', '0022', '0032', '0021', '0030', '0027', '0029', '0031', '0039', '0040', '0041', '0048', '0003', '0004', '0005', '0006', '0007', '0009', '0010', '0011',
                            '0012', '0013', '0014', '0016', '0020', '0025', '0036', '0037'):
                inputs.append(f'archive/scans/1984-04/restoration/whole-issue/articles/{article}/map.json')
            for article in ('0019', '0023', '0024', '0026', '0033', '0035'):
                for filename in ('map', 'reading'):
                    inputs.append(f'archive/scans/1984-04/restoration/whole-issue/articles/{article}/{filename}.json')
            for file in inputs:
                (root / file).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(index.ROOT / file, root / file)
            with patch.object(index, 'ROOT', root):
                index.build(root / 'one')
                index.build(root / 'nested/two')
            for filename in ('index.json', 'index.md', 'coverage.json', 'export-candidates.json'):
                self.assertEqual((root / 'one' / filename).read_bytes(), (root / 'nested/two' / filename).read_bytes())
            candidates = json.loads((root / 'one/export-candidates.json').read_text())
            coverage = json.loads((root / 'one/coverage.json').read_text())
            self.assertEqual(coverage['1984-03']['paper_witnesses'], 175)
            self.assertEqual(coverage['1984-09']['image_only_listings'], 2)
            for volume, counts in coverage.items():
                total = sum(c['volume'] == volume for c in candidates)
                self.assertEqual(total, counts['associated_exports'] + counts['supporting_exports'] + counts['pending_exports'])
            shell, = [c for c in candidates if c['recipe_id'] == 'b-p346-shell-example' and c['volume'] == '1991-09']
            self.assertEqual(shell['supporting_material']['context_block'], 'b-p346-shell-prose')
            self.assertIsNone(shell['listing_key'])
            paired = [c for c in candidates if c['listing_key'] == '1984-03/0020/binary-a']
            self.assertEqual({c['medium'] for c in paired}, {'pdf', 'scans'})
            self.assertTrue(any(c['listing_key'] is None for c in candidates))
            entries = json.loads((root / 'one/index.json').read_text())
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
                             [dict(figure='exec', role='output', regions=['exec'])])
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
