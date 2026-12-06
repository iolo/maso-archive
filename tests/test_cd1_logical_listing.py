"""February 1989 CD1 Listing 2 retains C source lines through the reference reader."""
import json
import unittest
from hashlib import sha256
from html import unescape
from pathlib import Path

from tools.reference.text import recover, text_for


ROOT = Path(__file__).resolve().parents[1] / 'archive/cd1'
ARTICLE = ROOT / 'reference/issues/1989-02/articles/8902082'
EXPECTED = (
    '#include <stdio.h>\nmain( )\n{\n'
    '   char c1=\'I\', c2=\'C\', *s1="like", *s2="Programming.";\n'
    '   printf("%c %s\\n%c %s\\n",c1,s1,c2,s2);\n}\n\n'
)


class CDListingPilot(unittest.TestCase):
    def test_source_reader_and_download(self):
        catalog = json.loads((ARTICLE / 'reference.json').read_text())
        listing = catalog['listings'][1]
        block = next(b for b in catalog['blocks'] if b['id'] == listing['block_id'])
        spans = [p['source_span'] for p in block['paragraphs']]
        start, end = spans[0]['byte_offset'], spans[-1]['end_exclusive']
        with (ROOT / 'extraction/raw/MASOCD.rtf').open('rb') as stream:
            stream.seek(start)
            raw = stream.read(end - start)
        source = dict(id='cd1:topic:0320', native=dict(ordinal=320),
                      rtf=dict(byte_offset=0, byte_length=len(raw), sha256=sha256(raw).hexdigest()))
        replay = recover(raw, source)
        self.assertFalse(replay['issues'])
        self.assertEqual(replay['normalizations']['par'], 7)
        self.assertEqual(text_for(replay['paragraphs']), EXPECTED)
        self.assertEqual(text_for(block['paragraphs']), EXPECTED)
        self.assertEqual((ARTICLE / listing['path']).read_bytes(), EXPECTED.encode())
        html = (ARTICLE / 'index.html').read_text()
        section = html.split('<section id="listing-2">', 1)[1].split('</section>', 1)[0]
        code = section.split('<code>', 1)[1].split('</code>', 1)[0]
        self.assertEqual(unescape(code), EXPECTED)
