"""The May PDF exports preserve every source row and join only reviewed boundaries."""
import re
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.export_pdf_logical_lines import ROOT, export, read


class PDFLogicalLines(unittest.TestCase):
    def test_eps_keep_preserves_unterminated_final_row(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1991-09.json')
        article = '0007'
        group = 'p229-eps-listing'
        plan['articles'] = {article: {group: plan['articles'][article][group]}}
        source = ROOT / 'archive/pdf/1991-09/restoration/whole-issue/articles/0007/article.json'
        block, = (b for b in read(source)['blocks'] if b['id'] == group)
        with TemporaryDirectory() as folder:
            export(plan, Path(folder))
            text = (Path(folder) / article / f'{group}.eps').read_text()
        self.assertTrue(text.endswith('/terminate get exec'))
        self.assertEqual(text, block['text'])

    def test_makefile_keep_preserves_final_blank_row(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1991-09.json')
        group = 'b-p280-make'
        article = '0014'
        plan['articles'] = {article: {group: plan['articles'][article][group]}}
        source = ROOT / 'archive/pdf/1991-09/restoration/whole-issue/articles/0014/article.json'
        block, = (b for b in read(source)['blocks'] if b['id'] == group)
        with TemporaryDirectory() as folder:
            export(plan, Path(folder))
            text = (Path(folder) / article / f'{group}.mak').read_text()
        self.assertTrue(text.endswith('rc exam.exe\n\n'))
        self.assertEqual(text, block['text'])

    def test_november_numbered_program_boundaries(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1983-11.json')
        programs = [
            ('0022', 'program', 'gun-man'),
            ('0024', 'program', 'mark'),
            ('0025', 'program', 'digits18'),
            ('0026', 'program', 'equation-main'),
            ('0028', 'program', 'english-main'),
            ('0030', 'gil-editor', 'gil-editor-main'),
        ]
        with TemporaryDirectory() as folder:
            output = Path(folder)
            export(plan, output)
            for article, filename, group in programs:
                with self.subTest(article=article, group=group):
                    source = ROOT / 'archive/pdf/1983-11/restoration/whole-issue/articles' / article
                    rows = read(source / 'corrections.json')['listing_line_index']
                    expected = [row['printed_line'] for row in rows if row['listing_id'] == group]
                    self.assertTrue(expected)
                    lines = (output / article / f'{filename}.bas').read_text().splitlines()
                    self.assertEqual(len(lines), len(expected))
                    for line, number in zip(lines, expected):
                        self.assertRegex(line, rf'^\s*{number}(?!\d)')

    def test_basic_line_labels_across_indexed_groups(self):
        programs = [
            ('1984-03', '0010', 'program', ['listing-a', 'listing-ending']),
            ('1984-09', '0024', 'medical-calculator-basic',
             ['medical-calculator-basic', 'medical-calculator-basic-final']),
            ('1984-12', '0013', 'perspective-gbasic', ['gbasic-opening-144-148', 'gbasic-ending-149']),
            ('1984-12', '0024', 'display-and-music', ['column64-test2-opening', 'column64-test2-ending']),
        ]
        with TemporaryDirectory() as folder:
            output = Path(folder)
            for volume, article, filename, groups in programs:
                with self.subTest(volume=volume, article=article, file=filename):
                    plan = read(ROOT / f'metadata/catalog/logical-lines/{volume}.json')
                    plan['articles'] = {article: {filename: plan['articles'][article][filename]}}
                    export(plan, output)
                    source = ROOT / 'archive/pdf' / volume / 'restoration/whole-issue/articles' / article
                    corrections = read(source / 'corrections.json')
                    expected = []
                    for group in groups:
                        for index in ('logical_listing_line_index', 'listing_line_index'):
                            rows = [r for r in corrections.get(index, []) if r.get('listing_id') == group]
                            if rows:
                                break
                        self.assertTrue(rows)
                        expected.extend(row['printed_line'] for row in rows)
                    lines = (output / article / f'{filename}.bas').read_text().splitlines()
                    self.assertEqual(len(lines), len(expected))
                    for line, number in zip(lines, expected):
                        self.assertRegex(line, rf'^\s*{number}(?!\d)')

    def test_june_reviewed_groups(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1984-06.json')
        with TemporaryDirectory() as folder:
            root = Path(folder)
            counts = export(plan, root)
            for name, step, last in [('0002/speech-z80', 10, 1370), ('0003/phoneme-example', 1, 39),
                                     ('0003/phoneme-main', 1, 364)]:
                lines = (root / f'{name}.txt').read_text().splitlines()
                self.assertEqual([line[:4] for line in lines],
                                 [f'{number:04}' for number in range(step, last + 1, step)])
            self.assertEqual((root / '0002/speech-list-command.txt').read_text(), 'LIST\n')
            self.assertIn('0363     NEWSP:\n0364     END START', (root / '0003/phoneme-main.txt').read_text())
            sort = root / '0032'
            records = (sort / 'data-example.txt').read_text().splitlines()
            self.assertEqual((sort / 'one-data-example.txt').read_text().splitlines(), records[:1])
            program = (sort / 'hangul-sort-basic.bas').read_text().splitlines()
            self.assertEqual([row.replace('␣', ' ') for row in records], program[-5:])
            editor = (root / '0031/graphic-editor-basic.bas').read_text().splitlines()
            self.assertIn('&HCD,&HE1,&H7', editor[0])
            self.assertTrue(any(row.startswith('4095 ') and row.endswith('GOSUB300:GOTO4010') for row in editor))
            puzzle = (root / '0033/puzzle-basic.bas').read_text().splitlines()
            glyph_bytes = []
            tiles = []
            for row in puzzle:
                match = re.fullmatch(r'(10\d{3}) DATA (.+)', row)
                if match:
                    values = match[2].split(',')
                    if int(match[1]) < 10170:
                        glyph_bytes.extend(int(value, 16) for value in values)
                    else:
                        tiles.append([int(value) for value in values])
            self.assertEqual(len(bytes(glyph_bytes)), 52 * 12)
            self.assertEqual([len(tile) for tile in tiles], [7] * 16)
            self.assertIn('370 LOCATE 17,12:PRINT"│13│14│15│ *│"', puzzle)
            printers = root / '0026'
            hangul = (printers / 'hangul-print.bas').read_text().splitlines()
            original = (printers / 'visiprint.bas').read_text().splitlines()
            for number in ('1480 ', '1510 ', '2220 '):
                self.assertIn(next(row for row in original if row.startswith(number)), hangul)
            self.assertIn('1613 PRINT T$"032수주금액";T$"060판매대수"', hangul)
            self.assertIn('포항 대리점,,,소 계,,총 계,,', next(row for row in hangul if row.startswith('97 DATA')))
            self.assertEqual((printers / 'dif-inspect-prompt.txt').read_text(), 'LIST\n\n')
            insurance = root / '0025'
            disease = (insurance / 'disease.bas').read_text()
            patients = (insurance / 'patients.bas').read_text()
            padding = next(row for row in patients.splitlines() if row.startswith('1120 '))
            self.assertIn('TL$ = "0000" + STR$ (TL)', padding)
            self.assertIn(padding + '\n', disease)
            self.assertIn('IF X1 < X5 THEN 6700\n', disease)
            self.assertIn('SPACE BAR\n=GOTO MENU', disease)
            visisum = (root / '0024/visisum.bas').read_text()
            self.assertIn('403 PRINT "' + '-' * 39 + '"\n', visisum)
            self.assertIn('INT(S(I,J) * 100 + .5) / 100;', visisum)
            self.assertIn('THEN 9260\n', visisum)
            board = (root / '0014/apple.bas').read_text()
            self.assertIn('AND M - 2 < > M1 THEN 1430', board)
            self.assertIn(' IS OCCUPIED\n', board)
            clock = (root / '0005/clock-main.bas').read_text().splitlines()
            self.assertEqual(len(clock), 194)
            self.assertTrue(any(s.startswith('970 ') and s.endswith('GOTO1090') for s in clock))
            self.assertEqual([s.partition('PRINT')[2].strip() for s in clock if s.startswith(('570 ', '1720 '))],
                             ['"O.K???"', '"O.K???"'])
            tape = (root / '0009/listing2.bas').read_text()
            self.assertIn('Do you want this program to be run again?', tape)
            self.assertIn('&H4c,&H4f:', (root / '0009/listing8.bas').read_text())
            numbers = root / '0011'
            self.assertEqual((numbers / 'korean-prompt.txt').read_text(), ') 보기\n')
            korean = (numbers / 'numbers-korean.bas').read_text()
            english = (numbers / 'numbers-english.bas').read_text()
            self.assertIn('숫자로 답하세요.', korean)
            self.assertIn('게임은 끝나게 되며 남은 숫자는 모두 제것입니다.', korean)
            self.assertIn(' *YOU* : "YOU\n', english)
            self.assertIn('I = 1 TO 50:LI(I) = I', english)
            phone = root / '0013'
            self.assertEqual((phone / 'address-book-prompt.txt').read_bytes(), b'U\n]LIST\n\n')
            maker = (phone / 'file-maker.bas').read_text()
            self.assertIn('SP$ = SP$ + "\n": NEXT', maker)
            book = (phone / 'address-book.bas').read_text()
            self.assertIn('1000 REM * INITIAL VALUE *\n\n1010 ', book)
            self.assertIn('TKGKDDMF RLDLQGKDU WNTLQTLDH.', book)
            self.assertIn('PRINT WR$;"0": PRINT LF$\n', book)
            race = root / '0012'
            game = (race / 'race-basic.bas').read_text().splitlines()
            for numbers, filename in [({1070, 1080}, 'race-scroll.txt'), ({1120}, 'race-attributes.txt')]:
                source = ' '.join(row for row in game if row.partition(' ')[0] in {str(n) for n in numbers})
                data = bytes(int(token, 16) for token in re.findall(r'&h([0-9a-f]+)', source))
                listing = (race / filename).read_text()
                machine = bytes.fromhex(''.join(re.findall(r'^[A-F0-9]{4}\s+([0-9A-F]+)\s', listing, re.M)))
                self.assertEqual(data, machine + bytes([0]))
            heat = (root / '0021/heat-and-work.bas').read_text()
            self.assertTrue(heat.startswith('10  REM\n'))
            self.assertIn('33,19: RETURN\n\n8100 POKE', heat)
            self.assertIn('물체의 질량', heat)
            self.assertIn('소\nㄱ도', heat)
            self.assertIn('177,57: HPLOT 180,60 TO 177,63', heat)
            self.assertIn('9550 DATA 1,0,4,0,192,11,45,21,63,63,46,45,53,63,55,24,14,45,4,0\n', heat)
            self.assertEqual((root / '0021/heat-list-prompt.txt').read_text(), ']LIST\n\n')
            tips = root / '0020'
            self.assertIn('10 REM SUBROUTINE START\n100 REM MAIN ROUTINE START\n',
                          (tips / 'tip1-example.txt').read_text())
            self.assertIn('1 FOR I=1 TO 2 : NEXTI', (tips / 'tip12-example.txt').read_text())
            self.assertIn('0818- 00 00 00\n*\n', (tips / 'tip5-dump.txt').read_text())
            formula = (root / '0021/worked-formula.txt').read_text()
            self.assertEqual(len(formula.splitlines()), 1)
            self.assertTrue(formula.endswith('^ 2 / 2 : ?W 리턴\n'))
            graphics = root / '0019'
            game = (graphics / 'game2-code1.bas').read_text()
            self.assertIn('140 IF A(X,I - 1) = - 1 THEN 350\n', game)
            self.assertIn('350 PRINT " ": PRINT "VICTORY"\n', game)
            self.assertIn('120 DATA 291057,1424243,582934,2955999\n', (graphics / 'population-code.bas').read_text())
            lesson = root / '0018'
            self.assertEqual((lesson / 'list1-prompt.txt').read_bytes(), b']LIST\n\n')
            self.assertTrue((lesson / 'list4-1.bas').read_text().endswith('70 GOTO 30\n'))
            self.assertTrue((lesson / 'list4-1-following-example.bas').read_text().startswith('10 SCREEN 4,4,4\n'))
            maze = (root / '0006/maze-main.bas').read_text()
            self.assertEqual(counts['0006/maze-main'], 106)
            self.assertEqual(len(maze.splitlines()), 111)
            self.assertIn('CHR$ (3) THEN 2600\n', maze)
            self.assertIn('HLIN 0,39 A\n39: VLIN', maze)
            self.assertIn('DI = DI + 1: IF DI > 4 THEN DI = 1\n', maze)
            sprite = (root / '0007/sprite-example.bas').read_text().splitlines()
            self.assertEqual(sprite[-3], '80 SPRITE(1)=A$(1)+A$(2)+A$(3)+A$(4)')
            self.assertTrue(sprite[-2].endswith('18, 20, 40, 40, 80, 80, 80,'))
            orchard = (root / '0008/orchard-main.bas').read_text().splitlines()
            self.assertTrue(any('PRINT"GAME OVER!"' in line for line in orchard))
            score = next(line for line in orchard if line.startswith('330 '))
            self.assertEqual(score.count('CSR$(F+3,19)'), 3)
            self.assertIn('CURSORF+3,19:PRINT" "', score)
            relocator = (root / '0029/relocator-assembly.txt').read_text().splitlines()
            self.assertEqual([row.split()[0] for row in relocator], [f'{i:04}' for i in range(297)])
            lowercase = (root / '0042/apple-lowercase.bas').read_text().splitlines()
            self.assertEqual(len(lowercase), 3)
            self.assertEqual(lowercase[0].count('PEEK (176) - 21))'), 2)
            listing = (root / '0016/listing2-main1.txt').read_text().splitlines()
            self.assertTrue(listing[0].startswith("8503'"))
            self.assertEqual(listing[-2:], ["8541' C9 RET", 'END'])
            logo = root / '0017'
            self.assertEqual(sum(v for k, v in counts.items() if k.startswith('0017/')), 77)
            self.assertEqual((logo / 'countdown-code.logo').read_text().splitlines(),
                             ['TO COUNTDOWN : NUMBER', 'PRINT : NUMBER', 'COUNTDOWN : NUMBER -1', 'END'])
            self.assertIn('COUNTDOWOWN : NUMBER - 1', (logo / 'countdown-stop-code.logo').read_text())
            self.assertIn('POLYSPI(:SIDE+3):ANGLE', (logo / 'polyspi-code.logo').read_text())

    def test_may_source_coverage(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1984-05.json')['articles']
        folder = ROOT / 'archive/pdf/1984-05/restoration/whole-issue/articles'
        articles = sorted(folder.glob('*/article.json'))
        self.assertEqual(len(articles), 36)
        for article in articles:
            key = article.parent.name
            with self.subTest(article=key):
                specs = plan.get(key, {})
                blocks = {b['id']: b for b in read(article)['blocks'] if b['kind'] == 'code'}
                data = ''.join(b['text'] for b in blocks.values()).encode()
                regions = read(article.with_name('map.json'))['regions']
                mapped = {r['id'] for r in regions if r['kind'] == 'code'}
                self.assertFalse(mapped - {r for b in blocks.values() for r in b['region_ids']})
                notes = read(article.with_name('corrections.json'))
                grouped = set()
                for group in notes.get('listing_groups', []):
                    name = group['listing_id']
                    self.assertIn(name, specs)
                    rows = [r for r in notes['listing_line_index'] if r['listing_id'] == name]
                    physical = b''.join(data[r['utf8_byte_start']:r['utf8_byte_end_exclusive']] for r in rows)
                    self.assertEqual(physical, ''.join(blocks[b]['text'] for b in group['block_ids']).encode())
                    grouped.update(group['block_ids'])
                for block_id in blocks.keys() - grouped:
                    covered = set()
                    for spec in specs.values():
                        if spec.get('block') == block_id:
                            start, end = spec['rows']
                            covered.update(range(start, end + 1))
                    self.assertEqual(covered, set(range(1, 1 + len(blocks[block_id]['text'].splitlines()))))

    def test_may_reviewed_groups(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1984-05.json')
        with TemporaryDirectory() as folder:
            root = Path(folder)
            reader = {}
            counts = export(plan, root, reader)
            displayed = {}
            for article_id, entries in reader.items():
                for entry in entries:
                    path = root / article_id[-4:] / entry['file']
                    self.assertEqual(entry['text'].encode(), path.read_bytes())
                    self.assertTrue(entry['blocks'])
                    displayed[str(path.relative_to(root).with_suffix(''))] = entry['text']
            self.assertEqual(set(displayed), set(counts))
            self.assertEqual(len(counts), 196)
            self.assertEqual(sum(counts.values()), 5028)
            raccoon = (root / '0031/raccoon-basic.bas').read_text().splitlines()
            self.assertEqual(len(raccoon), 172)
            self.assertIn('50 SC=0:NU$="⟦G-r32-050⟧":NU=8:ROUND=1', raccoon)
            happy = (root / '0032/happy-basic.bas').read_text()
            self.assertEqual(counts['0032/happy-basic'], 284)
            self.assertEqual(len(happy.splitlines()), 286)
            self.assertIn('"BLOAD SHAPE TABLE,A$6000"', happy)
            self.assertIn('1920 DATA 255,194,171,152,144\n28\n', happy)
            notes = read(ROOT / 'archive/pdf/1984-05/restoration/whole-issue/articles/0032/corrections.json')
            for entry in notes['data_statements']:
                prefix = f"{entry['printed_line']} DATA "
                row, = [s for s in happy.splitlines() if s.startswith(prefix)]
                self.assertEqual([int(n) for n in row[len(prefix):].split(',')], entry['literal_values'])
            serpent = (root / '0004/serpent-basic.bas').read_text()
            self.assertEqual(len(serpent.splitlines()), 196)
            self.assertIn('PRINT"REPLAY?\n[Y/ ]"', serpent)
            self.assertIn('PRINT"Thank you!"', serpent)
            notes = read(ROOT / 'archive/pdf/1984-05/restoration/whole-issue/articles/0004/corrections.json')
            for entry in notes['data_statements'] + notes['hex_data_statements']:
                prefix = f"{entry['printed_line']} DATA "
                row, = [s for s in serpent.splitlines() if s.startswith(prefix)]
                expected = entry.get('literal_tokens') or list(map(str, entry['literal_values']))
                self.assertEqual(row[len(prefix):].split(','), expected)
            air = (root / '0013/aircombat.bas').read_text().splitlines()
            self.assertEqual(len(air), 114)
            self.assertIn('810 LOCATE9,9:PRINT"PLAY AGAIN? (Y/N)"', air)
            self.assertIn('870 NEXTA:LOCATE22,9:PRINT"Y/N";', air)
            glyphs = read(ROOT / 'archive/pdf/1984-05/restoration/whole-issue/articles/0013/corrections.json')
            for glyph in glyphs['glyph_definition_statements']:
                expression = '+'.join(f'CHR$({value})' for value in glyph['literal_tokens'])
                self.assertIn(f"{glyph['printed_line']} DEFCHR$({glyph['declared_target_token']})={expression}", air)
            cat = (root / '0029/cat-program.bas').read_text().splitlines()
            self.assertEqual(len(cat), 231)
            self.assertTrue(cat[0].startswith('1 REM '))
            self.assertEqual((root / '0029/cat-list-command.txt').read_text(), ' ]LIST\n')
            self.assertIn('1020 HTAB 7: PRINT " XXXXX     X         X"', cat)
            self.assertIn('1080 VTAB 12: HTAB 8: PRINT "I\'M A CAT GOT LOST MY WAY."', cat)
            cat_notes = read(ROOT / 'archive/pdf/1984-05/restoration/whole-issue/articles/0029/corrections.json')
            for entry in cat_notes['data_statements']:
                prefix = f"{entry['printed_line']} DATA "
                row, = [s for s in cat if s.startswith(prefix)]
                self.assertEqual([int(n) for n in row[len(prefix):].split(',')], entry['literal_values'])
            wedding = (root / '0011/wedding.bas').read_text().splitlines()
            self.assertEqual(len(wedding), 43)
            self.assertIn('for J=149 to 151:', wedding[2])
            self.assertTrue(wedding[-1].endswith(',6,&2,&e,2,&6,&d,8,0,0,0'))
            exam = (root / '0033/middle-q33-program.bas').read_bytes()
            self.assertIn(b'\n20 \n30 FOR', exam)
            apple = (root / '0009/fugitive-apple.bas').read_text()
            self.assertEqual(counts['0009/fugitive-apple'], 132)
            self.assertEqual(len(apple.splitlines()), 144)
            self.assertIn('1670,1670,1670,1700,1690', apple)
            self.assertIn('0 THEN PRINT "\n";', apple)
            example = (root / '0017/listing-6.bas').read_text()
            self.assertIn('30 A$ = "PROGRAM":Y = 3: GOSUB 360\n', example)
            self.assertIn('GOSUB 340\n', example)
            billing = (root / '0020/listing-2.bas').read_text()
            self.assertIn('"RUN " + FL$(A)', billing)
            self.assertIn('HD$(A):VT VT + 2:', billing)
            factorial = (root / '0002/factorial-example.lisp').read_text().splitlines()
            self.assertEqual(len(factorial), 3)
            self.assertIn('(FACTORIAL (DIFFERENCE N 1)', factorial[-1])
            editor = (root / '0025/copy-sub-editor-screen.txt').read_text()
            self.assertIn('A>TYPE COPY.SUB\n$1 $2:TEST.MAC\n', editor)
            commands = (root / '0025/copy-sub.sub').read_text().splitlines()
            self.assertEqual(commands, [f'$1 $2:TEST.{ext}' for ext in ('MAC', 'COM', 'PRN', 'REL')])
            for number, command in enumerate(commands, 1):
                self.assertIn(f'{number}: {command}\n', editor)
            listing = (root / '0015/listing-2.txt').read_text()
            self.assertIn("8133'  4F 52 45\n8136'  20 52 55", listing)
            keyboard = (root / '0030/function-basic-example.txt').read_text()
            self.assertEqual(keyboard.splitlines(), ['1 FOR I= 1 TO 100↓', '2 ? I; ↓', '3 NEXT↓', 'RUN↓'])
            database = (root / '0022/conditional-loop.txt').read_text()
            self.assertIn('명령어 화일용 변수에 초기값 1을 지정해 준다.\nIF Index', database)
            commands = (root / '0022/command-sequence-example.txt').read_text()
            self.assertIn('COPY TO ⟨new file⟩ STRUCTURE”\n“USE', commands)
            transcript = (root / '0019/sort-uniq-physical-rows.txt').read_text()
            self.assertIn('Ikegami Kenji\nIkegami Kenji\n', transcript)
            reset = (root / '0001/reset-example.bas').read_text()
            self.assertIn('\n20 \n20 POKE', reset)
            fishing = (root / '0012/fishing.bas').read_text()
            self.assertIn('ON OM + 1 GOSUB 550,500', fishing)
            self.assertIn('VTAB 22: PRINT "\nHIT ANY KEY"', fishing)
            echo = (root / '0039/echo-music-patch.bas').read_text().splitlines()
            self.assertIn("1103 'GOTO 880", echo)
            data_index = read(ROOT / 'archive/pdf/1984-05/restoration/whole-issue/articles/0039/corrections.json')
            for entry in data_index['data_statements']:
                prefix = f"{entry['printed_line']} DATA "
                row, = [s for s in echo if s.startswith(prefix)]
                self.assertEqual([int(n) for n in row[len(prefix):].split(',')], entry['literal_values'])
            lunar = (root / '0007/lunar-basic.bas').read_text().splitlines()
            import re
            addresses = [int(a) for row in lunar[1:5] for a in re.findall(r'POKE (\d+),', row)]
            self.assertEqual(addresses, list(range(790, 849)))
            self.assertIn('330 ROT= 0: SCALE= 1: FOR C = 1 TO 100 STEP 2', lunar)
            repeat = (root / '0016/repeat.logo').read_text()
            self.assertEqual(repeat, 'REPEAT 10[REPEAT 4 [FORWARD 50 RIGHT 90]RIGHT 36]\n')
            box = (root / '0016/box.logo').read_text().splitlines()
            self.assertEqual(box[:3], ['TO BOX', 'FORWARD 40 RIGHT 90', 'FORWARD 20 RIGHT90'])
            meteor = (root / '0008/meteor.bas').read_text().splitlines()
            self.assertIn('800 IF NOT(X=R)THENQ=Q-1:CURSOR18,15:PRINTQ:GOTO70', meteor)
            self.assertIn('1455 CURSOR8,18:PRINT"GAME OVER !":CURSOR7,20:PRINT" PRESS KEY Y/N ?"', meteor)
            del plan['articles']['0008']['meteor']['meteor:1455:1']
            with self.assertRaisesRegex(ValueError, 'join review'):
                export(plan, root)
