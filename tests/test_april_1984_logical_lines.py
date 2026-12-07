"""April 1984 listing-pass coverage, source boundaries and copyable exports."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.export_april_1984_listing_1 import export_listing
from tools.export_april_1984_logical_lines import build


class AprilLogicalLines(unittest.TestCase):
    def test_clean_replay(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            entries = build(root)
            self.assertEqual(len(entries), 93)
            self.assertEqual(sum(len(entry['regions']) for entry in entries), 189)
            self.assertEqual((root / '0001/p21-left-4.bas').read_text(), '10 SCREEN1,1,4: OUT&H17E0,255\n20GOTO20\n')
            for n in (1, 2):
                self.assertEqual((root / f'0015/list{n}-a.bas').read_text(), export_listing(n))
            mole = (root / '0040/listing1.bas').read_text()
            self.assertIn('HLIN 4 + X,5 + X AT 11 + Y\n300 X = X + 13', mole)
            speaker = (root / '0020/speaker-example.bas').read_text()
            self.assertIn('30 A=PEEK(S)+PEEK(S)\n     PEEK(S)+PEEK(S)\n40 NEXT', speaker)
            for path in root.glob('*/*.bas'):
                rows = path.read_text().splitlines()
                self.assertFalse(set(rows) & {'OK', ']LIST', ']RUN', 'READY.', 'list1810-2860'})
