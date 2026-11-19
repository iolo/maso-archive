"""Bind the migrated articles and original page set to a native scan volume recipe."""
import argparse
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import checked, read
from .image_issue import build
from .inventory import ROOT, digest, pin, write_json
from .page_issue import materialize


def project_pin(path):
    return pin(ROOT, path.relative_to(ROOT).as_posix())


def prepare(receipt_path):
    historical = read(receipt_path)
    date = historical['issue_id'].removeprefix('maso-')
    archive = ROOT / 'archive/scans' / date
    work = ROOT / 'work/scan-restoration' / (date + '-migration')
    components = work / 'components'
    packages = archive / 'packages'
    output = packages / 'shared-page-volume'
    if output.exists():
        return output / 'recipe.json'
    old = checked(ROOT, historical['package_manifest']).parent
    issue = read(old / 'issue.json')
    accounting = read(old / 'source-accounting.json')
    ledger = read(old / 'ledger.json')
    recipe = read(old / 'recipe.json')
    cover_recipe = archive / 'restoration/whole-issue/covers/recipe.json'
    cover_recipe.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(old / 'covers/recipe.json', cover_recipe)
    review = read(cover_recipe)['review']
    shutil.copyfile(old / 'covers/review.json', safe_path(cover_recipe.parent, review['path']))
    checked(cover_recipe.parent, review)
    originals = {a['toc_entry_id']: a['original_manifest'] for a in issue['articles']}
    article_specs = []
    owners = {}
    for row in ledger['entries']:
        identity = row['toc_entry_id']
        if row['classification'] == 'group-heading':
            continue
        path = packages / 'whole-issue' / (identity.rsplit('-', 1)[-1] + '.json')
        spec = read(path)
        if (spec['toc_entry_id'] != identity or
                spec['original_manifest']['sha256'] != originals[identity]['sha256']):
            raise ValueError(f'Wrong article revision: {identity}')
        article_specs.append(project_pin(path))
        component = components / identity
        file = project_pin(component / 'manifest.json')
        if file['sha256'] != spec['native_manifest_sha256']:
            raise ValueError(f'Native package differs: {identity}')
        owners[identity] = file
        row['package'] = dict(path=component.relative_to(ROOT).as_posix(), manifest=file)
    cover = dict(recipe=project_pin(cover_recipe), native_manifest_sha256=issue['covers']['original_manifest']['sha256'])
    selection = dict(issue_id=issue['issue_id'], component_root=components.relative_to(ROOT).as_posix(),
                     page_store_articles=article_specs, covers=cover)
    with TemporaryDirectory(dir=packages) as temp:
        stage = Path(temp) / 'volume'
        write_json(stage / 'selection.json', selection)
        materialize(stage / 'selection.json', work / 'cache')
        cover_manifest = project_pin(components / 'covers/manifest.json')
        ledger['cover_set'].update(path=(components / 'covers').relative_to(ROOT).as_posix(), manifest=cover_manifest)
        accounting['cover_package_manifest'] = cover_manifest
        for row in accounting['records']:
            if 'cover_package_manifest' in row:
                row['cover_package_manifest'] = cover_manifest
            for owner in row.get('article_owners', []):
                owner['package_manifest'] = owners[owner['toc_entry_id']]
            disposition = row.get('visual_disposition', {})
            evidence = disposition.get('review_evidence', {})
            if evidence.get('path', '').endswith('.jpg'):
                thumb = archive / 'evidence/storage-migration/source-views' / f"source-{row['source_index']:03}.json"
                if read(thumb)['historical_view'] != evidence:
                    raise ValueError('Wrong review thumbnail recipe')
                disposition['review_evidence'] = project_pin(thumb)
        write_json(stage / 'accounting.json', accounting)
        def final_pin(name):
            return dict(pin(stage, name), path=(output / name).relative_to(ROOT).as_posix())
        ledger['source_accounting']['accounting'] = final_pin('accounting.json')
        write_json(stage / 'ledger.json', ledger)
        recipe.update(accounting=final_pin('accounting.json'), ledger=final_pin('ledger.json'),
                      component_selection=final_pin('selection.json'))
        write_json(stage / 'recipe.json', recipe)
        stage.rename(output)
    return output / 'recipe.json'


def record_reference(recipe_path, native):
    recipe = read(recipe_path)
    date = recipe['issue_id'].removeprefix('maso-')
    receipt = ROOT / 'metadata/catalog/scan-restoration/storage-migration' / date / 'volume.json'
    verified = read(receipt)
    if (project_pin(recipe_path) != verified['recipe'] or
            digest(native / 'manifest.json') != verified['native_manifest']['sha256']):
        raise ValueError('Rebuilt native volume differs from the migration receipt')
    record = dict(kind='shared-page-scan-volume', issue_id=recipe['issue_id'], schema_version=1,
                  recipe=verified['recipe'], selection=verified['selection'], counts=verified['counts'],
                  native_manifest_sha256=verified['native_manifest']['sha256'], verification_receipt=project_pin(receipt))
    write_json(ROOT / 'archive/scans' / date / 'reference/storage.json', record)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('receipt', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if not args.output.resolve().is_relative_to((ROOT / 'work').resolve()):
        parser.error('Choose a new native volume output under work/')
    recipe_path = prepare(args.receipt)
    print(build(recipe_path, args.output)['counts'])
    record_reference(recipe_path, args.output)
