"""Materialize a migrated native article from its metadata and canonical page images."""
import argparse
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from PIL import __version__ as pillow_version

from .build import check_export, safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest
from .ocr import pixel_box
from .page_store import render_frame


def verify_native(folder, spec):
    if spec.get('validation') == 'accepted-native-manifest-v1' or 'original_metadata' in spec:
        # Conversion checked the old and new packages before accepting this hash.
        from tools.reading_room.frozen import check_package
        return check_package(folder, spec['native_manifest_sha256'])
    return check_export(folder)


def rebuild(descriptor, output):
    spec = read(descriptor)
    if spec['profile'] not in ('native-jpeg-regions-v1', 'native-pdf-regions-v1'):
        raise ValueError('Unsupported native page storage profile')
    output = output.resolve()
    if not output.is_relative_to((ROOT / 'work').resolve()) or output.exists():
        raise ValueError('Choose a fresh output under work/')
    folder = safe_path(ROOT, spec['article_directory'])
    names = [r['path'] for r in [*spec['files'], spec['geometry']]]
    actual = {p.relative_to(folder).as_posix() for p in folder.rglob('*') if p.is_file()}
    volume = ROOT.joinpath(*folder.relative_to(ROOT).parts[:3])
    generated = spec.get('generated_regions', [])
    derived = {row['path']: row for row in generated}
    if len(generated) != len(derived) or set(names) & derived.keys():
        raise ValueError('Conflicting generated article regions')
    # Earlier descriptors listed the region at its former stored path.
    legacy = {}
    if actual != set(names) and (volume / 'restoration/native-region-views.json').is_file():
        views = read(volume / 'restoration/native-region-views.json')
        legacy = {r['path']: r for r in spec['files'] if r['path'] not in actual
                   and r['path'].endswith('.png') and r['sha256'] in views}
    if len(names) != len(set(names)) or set(names) != actual | legacy.keys():
        raise ValueError('Compact article input inventory differs')
    geometry = read(checked(folder, spec['geometry']))
    if geometry['pillow'] != pillow_version or geometry['toc_entry_id'] != spec['toc_entry_id']:
        raise ValueError('Crop renderer or article identity differs')
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / 'article'
        stage.mkdir()
        for record in [*spec['files'], *generated]:
            target = safe_path(stage, record['path'])
            target.parent.mkdir(parents=True, exist_ok=True)
            if record['path'] in derived or record['path'] in legacy:
                from .source_raster import native_crop
                native_crop(volume, record, target)
            else:
                shutil.copyfile(checked(folder, record), target)
        for view in geometry['frames']:
            if spec['profile'] == 'native-pdf-regions-v1':
                from .pdf_geometry import reference_frame
                rendered = reference_frame(view)
            else:
                rendered = render_frame(view['page'], view['long_edge'], view['exclusions'])
            with rendered as frame:
                if list(frame.size) != view['render_size']:
                    raise ValueError('Source coordinate frame differs')
                for region in view['regions']:
                    path = safe_path(stage, region['path'])
                    if list(pixel_box(region['bbox'], frame.size)) != region['crop_pixels'] or path.exists():
                        raise ValueError(f'Conflicting crop geometry: {path}')
                    path.parent.mkdir(parents=True, exist_ok=True)
                    with frame.crop(region['crop_pixels']) as crop:
                        crop.save(path)
        if documents := spec.get('generated_documents'):
            from .native_documents import materialize
            materialize(stage, documents)
        if digest(stage / 'manifest.json') != spec['native_manifest_sha256']:
            raise ValueError('Native manifest differs from the accepted revision')
        article = verify_native(stage, spec)
        if article['issue_id'] != spec['issue_id'] or article['toc_entry_id'] != spec['toc_entry_id']:
            raise ValueError('Wrong materialized article')
        os.rename(stage, output)
    return article


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('descriptor', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    rebuild(args.descriptor, args.output)
