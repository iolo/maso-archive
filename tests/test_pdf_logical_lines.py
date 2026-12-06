"""The May PDF exports preserve every source row and join only reviewed boundaries."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.export_pdf_logical_lines import ROOT, export, read


class PDFLogicalLines(unittest.TestCase):
    def test_may_reviewed_groups(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1984-05.json')
        with TemporaryDirectory() as folder:
            root = Path(folder)
            counts = export(plan, root)
            self.assertEqual(len(counts), 83)
            self.assertEqual(sum(counts.values()), 1650)
            wedding = (root / '0011/wedding.bas').read_text().splitlines()
            self.assertEqual(len(wedding), 43)
            self.assertIn('for J=149 to 151:', wedding[2])
            self.assertTrue(wedding[-1].endswith(',6,&2,&e,2,&6,&d,8,0,0,0'))
            exam = (root / '0033/middle-q33-program.bas').read_bytes()
            self.assertIn(b'\n20 \n30 FOR', exam)
            apple = (root / '0009/fugitive-apple.bas').read_text()
            self.assertEqual(counts['fugitive-apple'], 132)
            self.assertEqual(len(apple.splitlines()), 144)
            self.assertIn('1670,1670,1670,1700,1690', apple)
            self.assertIn('0 THEN PRINT "\n";', apple)
            example = (root / '0017/listing-6.bas').read_text()
            self.assertIn('30 A$ = "PROGRAM":Y = 3: GOSUB 360\n', example)
            self.assertIn('GOSUB 340\n', example)
            meteor = (root / '0008/meteor.bas').read_text().splitlines()
            self.assertIn('800 IF NOT(X=R)THENQ=Q-1:CURSOR18,15:PRINTQ:GOTO70', meteor)
            self.assertIn('1455 CURSOR8,18:PRINT"GAME OVER !":CURSOR7,20:PRINT" PRESS KEY Y/N ?"', meteor)
            del plan['articles']['0008']['meteor']['meteor:1455:1']
            with self.assertRaisesRegex(ValueError, 'join review'):
                export(plan, root)
