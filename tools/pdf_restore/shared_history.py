"""Recover a historical shared PDF image or OCR ZIP under work/."""
import argparse
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import zipfile

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest
from .legacy_variants import SupersededView, regenerate


def materialize(base, name, target, catalog):
    original = safe_path(base, name)
    if original.is_file():
        shutil.copyfile(original, target)
        return
    decisions = ROOT / 'metadata/catalog/pdf-restoration/storage-migration/shared'
    if name not in catalog['paths']:
        aliases = decisions / 'record-sources.json'
        record = read(aliases).get(name) if aliases.is_file() else None
        if record:
            if 'implementation_sha256' in record:
                from .implementation_files import recover
                source = recover(base, record['implementation_sha256'])
            else:
                source = checked(base, record)
            shutil.copyfile(source, target)
            return
        retirement = decisions / 'checkpoint-disposition.json'
        if retirement.is_file() and name in read(retirement)['superseded_views']:
            raise SupersededView(f'Shared superseded checkpoint view was retired: {name}')
    fixture = Path('restoration/data-only-checkpoint')
    if Path(name).is_relative_to(fixture):
        relative = Path(name).relative_to(fixture)
        if relative.parts and relative.parts[0] in ('fixture', 'sample-issue', 'sample-issue-repeat'):
            from .checkpoint_fixture import generate
            with TemporaryDirectory(dir=target.parent) as temp:
                build = Path(temp) / 'checkpoint'
                generate(build)
                shutil.copyfile(safe_path(build, relative.as_posix()), target)
            return
    if name.endswith('/raw-ocr.zip'):
        export_zip(base, original.parent, target, catalog)
        return
    sha = catalog['paths'][name]
    regenerate(catalog['sources'][sha], target)
    if digest(target) != sha:
        raise ValueError(f'Historical shared image differs: {name}')


def export_zip(base, folder, target, catalog):
    package = read(folder / 'article.json')
    record, = [r for r in package['downloads'] if r['path'] == 'raw-ocr.zip']
    files = {r['path']: r for r in read(folder / 'manifest.json')['files']}
    names = {r[k]['path'] for r in package['raw_ocr'] for k in ('text', 'positions', 'settings')}
    names.update(r['asset']['path'] for r in package['region_assets'])
    names.add('runtime.json')
    with TemporaryDirectory(dir=target.parent) as temp, zipfile.ZipFile(target, 'w') as archive:
        staged = Path(temp) / 'member'
        for name in sorted(names):
            full = safe_path(folder, name)
            if full.is_file():
                data = checked(folder, files[name]).read_bytes()
            else:
                materialize(base, full.relative_to(base).as_posix(), staged, catalog)
                if staged.stat().st_size != files[name]['bytes'] or digest(staged) != files[name]['sha256']:
                    raise ValueError(f'Historical ZIP member differs: {name}')
                data = staged.read_bytes()
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    if target.stat().st_size != record['bytes'] or digest(target) != record['sha256']:
        raise ValueError(f'Historical OCR ZIP differs: {folder}')


def export_package(base, folder, target):
    catalog = read(base / 'restoration/historical-images.json')
    manifest = folder / 'manifest.json'
    target.mkdir()
    for row in read(manifest)['files']:
        dest = safe_path(target, row['path'])
        dest.parent.mkdir(parents=True, exist_ok=True)
        name = (folder.relative_to(base) / row['path']).as_posix()
        materialize(base, name, dest, catalog)
        checked(target, row)
    shutil.copyfile(manifest, target / 'manifest.json')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', help='Historical path relative to archive/pdf/shared')
    args = parser.parse_args()
    base = ROOT / 'archive/pdf/shared'
    destination = safe_path(ROOT / 'work/pdf-storage-migration/shared', args.path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    index = base / 'restoration/historical-images.json'
    with TemporaryDirectory(dir=destination.parent) as temp:
        staged = Path(temp) / 'asset'
        try:
            materialize(base, args.path, staged, read(index))
        except SupersededView as error:
            parser.exit(1, str(error) + '\n')
        staged.replace(destination)
    print(destination)
