"""OCR input exclusions and evidence retention without a real engine or scans."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image

from tools.pdf_restore.inventory import pin, write_json
from tools.pdf_restore.ocr import page_ocr
from tools.pdf_restore.package import page_transform

EXAMPLE = Path(__file__).resolve().parents[1] / 'examples/pdf-article.json'


class PDFOCRTests(unittest.TestCase):
    def test_shared_page_masks_boundary_pixels_and_keeps_raw_evidence(self):
        for degrees in (0, 90, 180, 270):
            with self.subTest(degrees=degrees):
                self.check_shared_page(degrees)

    def test_migrated_pdf_uses_pinned_png_without_donor(self):
        from tools.pdf_restore.ocr import mapped_raster
        from tools.pdf_restore.pdf_pages import mapped_pages, PROFILE
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            volume = root / 'archive/pdf/1984-03'
            pages = volume / 'pages'
            pages.mkdir(parents=True)
            image_path = pages / 'page-001.png'
            Image.new('RGB', (10, 15), 'red').save(image_path)
            source = dict(path='donor.pdf', sha256='a' * 64, bytes=10)
            page = dict(pdf_index=0, pdf_page=1, width_pt=10, height_pt=15, rotation=0,
                        MediaBox=[0, 0, 10, 15], CropBox=[0, 0, 10, 15])
            package = dict(schema_version=1, issue_id='maso-1984-03', source=source, pages=[page])
            record = dict(page, image=pin(volume, 'pages/page-001.png'), scale_to=15)
            write_json(volume / 'restoration/reference-pages.json',
                       dict(profile=PROFILE, volume='1984-03', source=source, pages=[record]))
            with mapped_raster(package, page, 15, mapped_pages(package, root), root) as frame:
                self.assertEqual(frame.size, (10, 15))
                self.assertEqual(frame.getpixel((0, 0)), (255, 0, 0))
            Image.new('RGB', (10, 15), 'blue').save(image_path)
            with self.assertRaisesRegex(ValueError, 'reference image differs'):
                mapped_pages(package, root)

    def check_shared_page(self, degrees):
        scale_to = 4000 if degrees == 90 else 3000
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'source.pdf').write_bytes(b'synthetic source')
            write_json(root / 'runtime/runtime.json', {'synthetic': True})
            package = json.loads(EXAMPLE.read_bytes())
            package['source'].update(pin(root, 'source.pdf'))
            page = dict(pdf_index=0, pdf_page=1, printed_page='7', width_pt=100, height_pt=101,
                        MediaBox=[0, 0, 100, 101], CropBox=[0, 0, 100, 101], rotation=0)
            if degrees:
                page['orientation_correction'] = dict(clockwise_degrees=degrees, evidence='Synthetic sideways page')
            page['pdf_to_upright_normalized'] = page_transform(page)
            package['pages'] = [page]
            package['regions'] = [dict(id='body', pdf_index=0, kind='prose', bbox=[0, 0, 1, .5], notes='')]
            package['excluded_regions'] = [dict(id='ad', pdf_index=0, kind='advertisement', bbox=[0, .5, 1, 1], notes='')]
            write_json(root / 'package.json', package)
            def render(args, **kwargs):
                self.assertEqual(args[args.index('-scale-to') + 1], str(scale_to))
                image = Image.new('RGB', (100, 101), 'blue')
                image.paste('red', (0, 50, 100, 101))  # Excluded advertisement sentinel.
                if degrees:
                    image = image.transpose({90: Image.Transpose.ROTATE_90, 180: Image.Transpose.ROTATE_180,
                                             270: Image.Transpose.ROTATE_270}[degrees])
                image.save(args[-1] + '.png')
            def engine(image, destination, config, runtime):
                with Image.open(image) as rendered:
                    colors = rendered.getcolors(rendered.width * rendered.height)
                    self.assertNotIn((255, 0, 0), [color for _, color in colors])
                    self.assertIn((0, 0, 255), [color for _, color in colors])
                    self.assertEqual(rendered.size, (100, 101) if config['name'] == 'page-psm3' else (100, 51))
                destination.with_suffix('.txt').write_text('unchanged raw\n')
                destination.with_suffix('.tsv').write_text('positional evidence\n')
                return .1
            output = root / 'private/ocr'
            with patch('tools.pdf_restore.ocr.ROOT', root), patch('tools.pdf_restore.ocr.verify_runtime'), \
                 patch('tools.pdf_restore.ocr.subprocess.run', side_effect=render), \
                 patch('tools.pdf_restore.ocr.run_region', side_effect=engine):
                result = page_ocr(root / 'package.json', 1, output, runtime=root / 'runtime',
                                  **({'scale_to': scale_to} if scale_to != 3000 else {}))
                self.assertEqual(len(result), 2)
                for row in result:
                    for field in ('text', 'positions', 'settings'):
                        self.assertEqual(row[field], pin(output, row[field]['path']))
                with self.assertRaisesRegex(ValueError, 'already exists'):
                    page_ocr(root / 'package.json', 1, output, runtime=root / 'runtime')
                self.assertEqual((output / 'body-psm6.txt').read_text(), 'unchanged raw\n')
                settings = json.loads((output / 'body-psm6.settings.json').read_bytes())
                self.assertEqual(settings['render_scale_to'], scale_to)
                evidence = json.loads((output / 'evidence.json').read_bytes())
                for record in (settings, evidence):
                    self.assertEqual(record.get('orientation_correction'), page.get('orientation_correction'))
                self.assertEqual(settings['render_size'], [100, 101])
                self.assertEqual(settings['crop_pixels'], [0, 0, 100, 51])

    def test_invalid_scale_fails_before_touching_inputs(self):
        for scale in (True, 999, 6001, 3000.5):
            with self.subTest(scale=scale), self.assertRaisesRegex(ValueError, 'scale_to'):
                page_ocr(Path('missing-map'), 1, Path('unused'), scale_to=scale)


if __name__ == '__main__':
    unittest.main()
