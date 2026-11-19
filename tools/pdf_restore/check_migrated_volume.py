"""Verify a migrated volume and independently rebuild its articles without old inputs."""
import argparse
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from .image_covers import checked, read
from .image_issue import check_export
from .inventory import ROOT, digest
from .native_page_store import rebuild


def verify(date, native):
    archive = ROOT / 'archive/scans' / date
    spec_dir = archive / 'packages/shared-page-volume'
    selection = read(checked(ROOT, read(spec_dir / 'recipe.json')['component_selection']))
    edition = check_export(native)
    if (edition['issue_id'] != selection['issue_id'] or
            len(selection['page_store_articles']) != len(edition['articles'])):
        raise ValueError('Volume selection differs')
    expected = {r['toc_entry_id']: r['original_manifest']['sha256'] for r in edition['articles']}
    tmp_root = ROOT / 'work/scan-restoration' / (date + '-migration')
    with TemporaryDirectory(dir=tmp_root, prefix='independent-') as name:
        scratch = Path(name)
        allowed = [archive / d for d in ('pages', 'extras', 'covers', 'restoration/whole-issue/articles', 'packages/whole-issue')]
        def guard(event, args):
            if event != 'open' or not isinstance(args[0], (str, bytes)):
                return
            path = Path(args[0]).resolve()
            private = [ROOT / d for d in ('archive','work','dist','maso-img','maso-pdf','private','build')]
            if any(path.is_relative_to(p) for p in private) and not any(path.is_relative_to(p) for p in [scratch, *allowed]):
                raise PermissionError(f'Independent article reconstruction opened an old input: {path}')
        sys.addaudithook(guard)
        for component in selection['page_store_articles']:
            descriptor = checked(ROOT, component)
            key = read(descriptor)['toc_entry_id']
            with TemporaryDirectory(dir=scratch) as temp:
                output = Path(temp) / 'article'
                article = rebuild(descriptor, output)
                if article['toc_entry_id'] != key or digest(output / 'manifest.json') != expected.pop(key):
                    raise ValueError(f'Independent rebuild differs: {key}')
            print(key, 'independent rebuild matched', flush=True)
        if expected:
            raise ValueError('Unchecked articles')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date', choices=('1984-03','1984-11'))
    parser.add_argument('native', type=Path)
    args = parser.parse_args()
    verify(args.date, args.native)
