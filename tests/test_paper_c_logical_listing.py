"""June 1987, page 22, Program 1. Check the two distinct printed continuations."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / 'archive/scans/1987-06/restoration/whole-issue/articles/0008'


class PaperCListingTests(unittest.TestCase):
    def test_program_one_export_and_reader(self):
        reading = json.loads((ARTICLE / 'reading.json').read_text())
        item, = [item for item in reading['items'] if item['id'] == 'p1']
        self.assertEqual(item['region_ids'], ['p1'])
        source = item['text']
        self.assertEqual(source, reading['region_text']['p1'] + '\n\n')
        self.assertEqual((ROOT / 'examples/scan-listings/1987-06/program-1.c').read_bytes(),
                         source.encode('utf-8'))
        rows = source.splitlines()
        macro = rows.index('#define   LONG_MSG  "This is a too' + '\\')
        self.assertEqual(rows[macro + 1], 'long message."')
        self.assertIn(r'#define   PF       printf("FOUR is %d.\n", FOUR);', rows)
