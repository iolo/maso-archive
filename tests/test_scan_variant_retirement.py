"""Historical review migration remains resumable when the disposable copy is absent."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools.pdf_restore import legacy_variants, retire_scan_variants
from tools.pdf_restore.inventory import pin, write_json


class RetirementTests(unittest.TestCase):
    def test_resume_after_partial_move_and_audited_cache_removal(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            volume = root / 'archive/scans/1984-11'
            history = volume / 'evidence/storage-migration'
            history.mkdir(parents=True)
            rows = []
            for name in ('a.png', 'b.png', 'c.png'):
                (volume / name).write_bytes(name.encode())
                rows.append(pin(volume, name))
            journal = {'files': rows[:2]}
            prior = history / 'retirement.json'
            rollback = root / 'work/scan-restoration/1984-11-migration/legacy-rollback'
            with (patch.object(retire_scan_variants, 'ROOT', root),
                  patch.object(legacy_variants, 'ROOT', root),
                  patch.object(retire_scan_variants, 'plan', return_value=({}, journal))):
                (volume / 'b.png').write_bytes(b'changed')
                with self.assertRaises(ValueError):
                    retire_scan_variants.retire(volume, root / 'export')
                self.assertFalse(prior.exists())
                self.assertEqual((rollback / 'a.png').read_bytes(), b'a.png')

                (volume / 'b.png').write_bytes(b'b.png')
                self.assertEqual(retire_scan_variants.retire(volume, root / 'export'), 2)
                receipt = root / 'metadata/catalog/scan-restoration/storage-migration/1984-11/media-cutover.json'
                write_json(receipt, {'retirement': legacy_variants.project_pin(prior)})
                rollback.rename(root / 'unavailable-old-cache')
                journal['files'] = rows
                self.assertEqual(retire_scan_variants.retire(volume, root / 'export'), 3)
                self.assertEqual((rollback / 'c.png').read_bytes(), b'c.png')
                self.assertFalse((rollback / 'a.png').exists())
