"""The May PDF exports preserve every source row and join only reviewed boundaries."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.export_pdf_logical_lines import ROOT, export, read


class PDFLogicalLines(unittest.TestCase):
    def test_may_first_batch(self):
        plan = read(ROOT / 'metadata/catalog/logical-lines/1984-05.json')
        with TemporaryDirectory() as folder:
            root = Path(folder)
            counts = export(plan, root)
            self.assertEqual(sum(counts.values()), 708)
            meteor = (root / '0008/meteor.bas').read_text().splitlines()
            self.assertIn('800 IF NOT(X=R)THENQ=Q-1:CURSOR18,15:PRINTQ:GOTO70', meteor)
            self.assertIn('1455 CURSOR8,18:PRINT"GAME OVER !":CURSOR7,20:PRINT" PRESS KEY Y/N ?"', meteor)
            del plan['articles']['0008']['meteor']['meteor:1455:1']
            with self.assertRaisesRegex(ValueError, 'join review'):
                export(plan, root)
