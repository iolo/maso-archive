"""Publication boundary tests: truncation, payload exclusion and fresh output."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from PIL import Image

from tools.reading_room.excerpts import check_excerpts, excerpt, export_excerpts
from tools.reading_room.deploy_excerpts import publication
from tools.reading_room.export import demo, digest, read, text_for, write


def block(text, kind='paragraph'):
    return {'type': kind, 'preformatted': False, 'paragraphs': [
        {'runs': [{'type': 'text', 'text': text}]}]}


def fixture(root):
    demo(root)
    path = root / 'articles/demo-prepared.json'
    doc = read(path)
    doc['blocks'] = [block('Title', 'title'), block('첫 문단.'), block('둘째 문단.'),
                     block('셋째 문단.'), block('PRIVATE FOURTH PARAGRAPH')]
    doc.update(details='PRIVATE DETAILS', attachments=[{'path': 'PRIVATE ATTACHMENT'}],
               relatedSources=[{'path': 'PRIVATE REFERENCE'}])
    write(root, 'articles/demo-prepared.json', doc)
    write(root, 'manifest.json', {'kind': 'reading-room-static', 'files': [
        {'path': p.relative_to(root).as_posix(), 'bytes': p.stat().st_size, 'sha256': digest(p)}
        for p in sorted(root.rglob('*')) if p.is_file()]})


class ExcerptsTest(unittest.TestCase):
    def test_publisher_uses_only_the_validated_inventory(self):
        with TemporaryDirectory() as temp:
            source, site = Path(temp) / 'source', Path(temp) / 'site'
            fixture(source)
            export_excerpts(source, site)
            (site / 'assets').mkdir()
            (site / 'assets/app.js').write_text('export {};')
            (site / 'index.html').write_text('<script src="./assets/app.js"></script>')

            def add_file_after_check(path):
                counts = check_excerpts(path)
                (path / 'data/extra.txt').write_text('private')
                return counts

            with patch('tools.reading_room.deploy_excerpts.check_excerpts', side_effect=add_file_after_check):
                _, files, routes = publication(site)
            self.assertIn('/data/catalog.json', routes)
            self.assertNotIn('/data/extra.txt', routes)
            self.assertNotIn(site / 'data/extra.txt', [f.path for f in files])

    def test_public_shelf_reencodes_only_assigned_cover_derivatives(self):
        with TemporaryDirectory() as temp:
            source, site = Path(temp) / 'source', Path(temp) / 'site'
            fixture(source)
            name = 'covers/8802-' + 'a' * 24 + '-thumb.jpg'
            path = source / name
            path.parent.mkdir(exist_ok=True)
            Image.new('RGB', (480, 640), 'orange').save(path, comment=b'PRIVATE')
            cover = dict(path=name, width=480, height=640, sha256=digest(path))
            catalog = read(source / 'catalog.json')
            issue = read(source / 'issues/1988-02.json')
            catalog['issues'][0]['cover'] = issue['issue']['cover'] = cover
            write(source, 'catalog.json', catalog)
            write(source, 'issues/1988-02.json', issue)
            files = [dict(path=p.relative_to(source).as_posix(), bytes=p.stat().st_size, sha256=digest(p))
                     for p in source.rglob('*') if p.is_file() and p.name != 'manifest.json']
            write(source, 'manifest.json', dict(kind='reading-room-static', files=files, coverPolicy='thumbnail-v1',
                                                coverInputs=[dict(cover, issueIds=[issue['issue']['id']])]))
            export_excerpts(source, site)
            public = read(site / 'data/catalog.json')['issues'][0]['cover']
            image_path = site / 'data' / public['path']
            self.assertNotEqual(public['sha256'], cover['sha256'])
            self.assertFalse((site / 'data' / name).exists())
            with Image.open(image_path) as thumb:
                self.assertEqual(thumb.size, (160, 213))
                self.assertNotIn('comment', thumb.info)
            self.assertEqual(check_excerpts(site)['issues'], 1)

    def test_paragraphs_inside_scan_runs_count_individually(self):
        blocks, info = excerpt([block('one\n\ntwo\n \nthree\r\n\r\nfour')])
        self.assertEqual(text_for(blocks), 'one\ntwo\nthree\n')
        self.assertTrue(info['truncated'])

    def test_paragraph_selection_and_metadata_exclusion(self):
        blocks, info = excerpt([block('Title'), block('Author'), block('  '),
                                block('code', 'code'), block('첫째'), block('둘째'),
                                block('셋째'), block('넷째')], 'Title', 'Author')
        self.assertEqual(text_for(blocks), '첫째\n둘째\n셋째\n')
        self.assertEqual(info, {'characters': 9, 'paragraphs': 3, 'truncated': True})

    def test_unicode_and_breaks_count_toward_hard_limit(self):
        for text in ('가' * 1200, '😀' * 1200, 'a' * 999):
            blocks, info = excerpt([block(text)])
            self.assertEqual(len(text_for(blocks)), 1000)
            self.assertEqual(info['truncated'], len(text) > 999)
        blocks, info = excerpt([block('가' * 498), block('나' * 700)])
        self.assertEqual(len(text_for(blocks)), 1000)
        self.assertEqual(info['paragraphs'], 2)

    def test_sentence_boundary_and_short_article(self):
        blocks, info = excerpt([block('가' * 650 + '. ' + '나' * 700)])
        self.assertTrue(text_for(blocks).endswith('.\n'))
        self.assertTrue(info['truncated'])
        blocks, info = excerpt([block('짧은 글.')])
        self.assertFalse(info['truncated'])
        self.assertEqual(excerpt([])[1]['paragraphs'], 0)

    def test_export_omits_private_payloads_and_preserves_navigation(self):
        with TemporaryDirectory() as temp:
            source, site = Path(temp) / 'source', Path(temp) / 'site'
            fixture(source)
            before = digest(source / 'articles/demo-prepared.json')
            counts = export_excerpts(source, site)
            self.assertEqual(check_excerpts(site), counts)
            self.assertEqual(counts, {'issues': 1, 'articles': 4, 'excerpts': 3})
            self.assertEqual(digest(source / 'articles/demo-prepared.json'), before)
            self.assertFalse((site / 'data/source').exists())
            for path in site.rglob('*.json'):
                self.assertNotIn('PRIVATE ', path.read_text())
            catalog = read(site / 'data/catalog.json')
            self.assertEqual(len(catalog['articles']), 4)
            self.assertEqual(len(read(site / 'data/issues/1988-02.json')['toc']), 5)
            with self.assertRaisesRegex(ValueError, 'new output'):
                export_excerpts(source, site)
            (site / 'data/full.txt').write_text('PRIVATE')
            with self.assertRaisesRegex(ValueError, 'Unexpected or missing'):
                check_excerpts(site)

    def test_changed_input_fails_without_leaving_a_site(self):
        with TemporaryDirectory() as temp:
            source, site = Path(temp) / 'source', Path(temp) / 'site'
            fixture(source)
            (source / 'search.json').write_text('{}')
            with self.assertRaisesRegex(ValueError, 'Input differs'):
                export_excerpts(source, site)
            self.assertFalse(site.exists())
            with self.assertRaisesRegex(ValueError, 'overlap'):
                export_excerpts(source, source / 'nested')

    def test_site_check_rejects_uninventoried_downloads_outside_data(self):
        with TemporaryDirectory() as temp:
            source, site = Path(temp) / 'source', Path(temp) / 'site'
            fixture(source)
            export_excerpts(source, site)
            (site / 'article.txt').write_text('PRIVATE')
            with self.assertRaisesRegex(ValueError, 'Unexpected site asset'):
                check_excerpts(site)


if __name__ == '__main__':
    unittest.main()
