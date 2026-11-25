"""Capture and rebuild a checked PDF volume using its compact article descriptors."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest, pin, write_json
from .issue import check_export, inventory
from .native_page_store import rebuild
from .pdf_validation import needs_projection_proof


def project_pin(path):
    return pin(ROOT, path.relative_to(ROOT).as_posix())


def materialize_metadata(recipe, spec, record, target):
    binding = spec.get('metadata_images', {}).get(record['path'])
    if binding is None:
        shutil.copyfile(checked(recipe.parent / 'metadata', record), target)
        return
    if binding['kind'] == 'donated-cover-thumbnail':
        from tools.reading_room.covers import transform
        source = binding['source']
        path = checked(ROOT, source)
        transform({**source, 'path': str(path)}, target)
    elif binding['kind'] == 'cd-bitmap':
        source = checked(ROOT, binding['source'])
        subprocess.run(['magick', str(source), '-strip', 'png:' + str(target)], check=True)
    elif binding['kind'] == 'historical-page-view':
        from .pdf_page_views import resolve
        resolve(recipe.parents[2], record['sha256'], target)
    else:
        from .legacy_variants import regenerate
        regenerate(binding, target)
    if target.stat().st_size != record['bytes'] or digest(target) != record['sha256']:
        raise ValueError(f'Volume metadata image differs: {record["path"]}')


def prepare(volume, original=None):
    if original is None:
        original = volume / 'reference'
    recipes = volume / 'packages/shared-page-volume'
    if recipes.exists():
        return recipes / 'recipe.json'
    from .pdf_validation import check_original
    old_manifest = check_original(volume, original)
    index = read(original / 'issue.json')
    records = []
    for row in index['articles']:
        identity = row['tocEntryId']
        descriptor = volume / 'packages/whole-issue' / (identity.split('-')[-1] + '.json')
        article = read(descriptor)
        if (article['toc_entry_id'] != identity or article['issue_id'] != index['issueId'] or
                article['original_manifest'] != pin(safe_path(original, row['path']).parent, 'manifest.json')):
            raise ValueError(f'Wrong selected article revision: {identity}')
        records.append(dict(article_id=row['articleId'], descriptor=project_pin(descriptor)))
    with TemporaryDirectory(dir=recipes.parent) as name:
        stage = Path(name) / 'volume'
        durable = stage / 'metadata'
        durable.mkdir(parents=True)
        files = []
        for record in old_manifest['files']:
            if record['path'].startswith('articles/'):
                continue
            dest = safe_path(durable, record['path'])
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(checked(original, record), dest)
            files.append(record)
        shutil.copyfile(original / 'manifest.json', stage / 'historical-manifest.json')
        write_json(stage / 'recipe.json', dict(profile='shared-page-pdf-volume-v1',
                   issue_id=index['issueId'], **({'preserved_projection': True} if needs_projection_proof(volume.name) else {}),
                   page_map=project_pin(volume / 'restoration/reference-pages.json'),
                   historical_manifest=pin(stage, 'historical-manifest.json'), metadata=files, articles=records))
        stage.rename(recipes)
    return recipes / 'recipe.json'


def materialize(recipe, output, jobs=4):
    from .pdf_validation import validation
    spec = read(recipe)
    if spec.get('preserved_projection'):
        return _materialize(recipe, output, jobs)
    date = spec['issue_id'].removeprefix('maso-')
    with validation(date):
        return _materialize(recipe, output, jobs)


def _materialize(recipe, output, jobs):
    output = output.resolve()
    if not output.is_relative_to(ROOT / 'work') or output.exists():
        raise ValueError('Choose an unused volume output under work/')
    spec = read(recipe)
    if spec['profile'] != 'shared-page-pdf-volume-v1':
        raise ValueError('Unexpected volume storage profile')
    page_map = read(checked(ROOT, spec['page_map']))
    if 'maso-' + page_map['volume'] != spec['issue_id']:
        raise ValueError('Mismatched PDF page set')
    old = read(checked(recipe.parent, spec['historical_manifest']))
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / 'volume'
        stage.mkdir()
        for record in spec['metadata']:
            target = safe_path(stage, record['path'])
            target.parent.mkdir(parents=True, exist_ok=True)
            materialize_metadata(recipe, spec, record, target)
        index = read(stage / 'issue.json')
        def article(item):
            target = safe_path(stage, 'articles/' + item['article_id'])
            descriptor = checked(ROOT, item['descriptor'])
            data = rebuild(descriptor, target)
            if data['issue_id'] != spec['issue_id'] or data['id'] != item['article_id']:
                raise ValueError('Incorrect PDF article in volume')
            return data['toc_entry_id'], pin(stage, (target / 'manifest.json').relative_to(stage).as_posix())
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            selected = dict(pool.map(article, spec['articles']))
        for row in index['articles']:
            row['manifest'] = selected.pop(row['tocEntryId'])
        if selected:
            raise ValueError('Unindexed PDF articles')
        write_json(stage / 'issue.json', index)
        manifest = {**old, 'files': inventory(stage)}
        write_json(stage / 'manifest.json', manifest)
        if spec.get('preserved_projection'):
            from .pdf_equivalence import checked_volume
            checked_volume(recipe, stage, compare_original=False)
        else:
            check_export(stage)
        storage_path = recipe.parents[2] / 'reference/storage.json'
        if storage_path.is_file():
            selected = read(storage_path)
            if checked(ROOT, selected['recipe']) != recipe.resolve() or pin(stage, 'manifest.json') != selected['native_manifest']:
                raise ValueError('Rebuilt volume differs from its selected descriptor')
        stage.rename(output)
    return digest(output / 'manifest.json')


def isolate(volume, output):
    allowed = [volume / d for d in ('pages', 'packages/whole-issue', 'packages/shared-page-volume',
                                    'restoration/whole-issue/articles', 'restoration/reference-pages.json',
                                    'restoration/native-region-views.json', 'restoration/historical-page-views.json',
                                    'reference/storage.json')]
    allowed.append(ROOT / 'archive/covers/originals' / (volume.name[2:].replace('-', '') + '.jpg'))
    if volume.name == '1991-08':
        allowed.append(ROOT / 'archive/cd1/reference/issues/1991-08/media/bm1137.bmp/bm1137.bmp')
    protected = [ROOT / d for d in ('archive', 'private', 'maso-pdf', 'maso-img', 'build', 'work', 'dist')]
    def guard(event, args):
        if event != 'open' or not isinstance(args[0], str):
            return
        path = Path(args[0]).resolve()
        if any(path.is_relative_to(base) for base in protected) and not any(
                path.is_relative_to(base) for base in [*allowed, output.parent.resolve()]):
            raise PermissionError(f'Independent volume rebuild opened historical input: {path}')
    sys.addaudithook(guard)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'rebuild', 'independent'))
    parser.add_argument('date')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    volume = ROOT / 'archive/pdf' / args.date
    from .pdf_validation import validation
    from contextlib import nullcontext
    with (validation(args.date) if args.action == 'prepare' else nullcontext()):
        if args.action == 'prepare':
            print(prepare(volume))
        else:
            if args.output is None:
                parser.error('Supply an unused output directory under work/')
            output = args.output.resolve()
            recipe = volume / 'packages/shared-page-volume/recipe.json'
            if args.action == 'independent':
                if not output.is_relative_to(ROOT / 'work') or output.exists():
                    parser.error('Choose an unused independent output under work/')
                output.parent.mkdir(parents=True, exist_ok=True)
                # A failed process may leave earlier temporary files in the parent.
                # Grant the independent builder access only to its own fresh workspace.
                with TemporaryDirectory(dir=output.parent) as temp:
                    fresh = Path(temp) / 'reference'
                    isolate(volume, fresh)
                    result = materialize(recipe, fresh)
                    fresh.rename(output)
                print(result)
            else:
                print(materialize(recipe, output))
