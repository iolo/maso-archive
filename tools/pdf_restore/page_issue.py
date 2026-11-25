"""Materialize the native inputs of a shared-page scan issue under work/."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.archive_storage_pilot import pack
from tools.archive_storage_pilot_native import export as export_pilot

from .build import check_export as check_article, safe_path
from .image_covers import build as build_covers, check_export as check_covers, checked
from .inventory import ROOT, digest
from .page_store import read, rebuild


def verify_manifest(folder, expected, checker, issue_id, toc_entry_id=None):
    if digest(folder / 'manifest.json') != expected:
        raise ValueError(f'Component manifest differs: {folder}')
    package = checker(folder)
    if package['issue_id'] != issue_id or (toc_entry_id and package['toc_entry_id'] != toc_entry_id):
        raise ValueError(f'Component identity differs: {folder}')


def materialize(selection_path, cache, destination=None):
    selection = read(selection_path)
    issue_id = selection['issue_id']
    if destination is None:
        destination = safe_path(ROOT, selection['component_root'])
    if not all(p.resolve().is_relative_to(ROOT / 'work') for p in (destination, cache)):
        raise ValueError('Choose native output and crop cache under work/')
    destination.mkdir(parents=True, exist_ok=True)
    for entry in selection['page_store_articles']:
        recipe = checked(ROOT, entry)
        descriptor = read(recipe)
        folder = safe_path(destination, descriptor['toc_entry_id'])
        if not folder.exists():
            rebuild(recipe, folder, cache)
        verify_manifest(folder, descriptor['native_manifest_sha256'], check_article,
                        issue_id, descriptor['toc_entry_id'])

    if 'pilot' in selection:
        pilot = selection['pilot']
        receipt = read(checked(ROOT, pilot['receipt']))
        folder = destination / 'pilot'
        if not folder.exists():
            with TemporaryDirectory(dir=destination) as working:
                store = Path(working) / 'store'
                pack(safe_path(ROOT, receipt['checkpoint']), store)
                export_pilot(store, folder, receipt['manifest_sha256'])
        for entry in pilot['article_recipes']:
            article = read(checked(ROOT, entry))
            info = receipt['articles'][article['article']]
            if any(info[k] != article[k] for k in ('toc_entry_id', 'native_manifest_sha256')):
                raise ValueError('Pilot article differs from receipt')
            verify_manifest(safe_path(folder, article['article']), article['native_manifest_sha256'],
                            check_article, issue_id, article['toc_entry_id'])

    cover = selection['covers']
    recipe = checked(ROOT, cover['recipe'])
    folder = destination / 'covers'
    if not folder.exists():
        build_covers(recipe, folder)
    verify_manifest(folder, cover['native_manifest_sha256'], check_covers, issue_id)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('selection', type=Path)
    parser.add_argument('--cache', type=Path, default=ROOT / 'work/cache/page-crops')
    args = parser.parse_args()
    materialize(args.selection, args.cache)
