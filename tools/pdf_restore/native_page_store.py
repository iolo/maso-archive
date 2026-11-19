"""Materialize a migrated native article from its metadata and canonical JPEGs."""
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


def rebuild(descriptor, output):
    spec = read(descriptor)
    if spec['profile'] != 'native-jpeg-regions-v1':
        raise ValueError('Unsupported native page storage profile')
    output = output.resolve()
    if not output.is_relative_to((ROOT / 'work').resolve()) or output.exists():
        raise ValueError('Choose a fresh output under work/')
    folder = safe_path(ROOT, spec['article_directory'])
    names = [r['path'] for r in [*spec['files'], spec['geometry']]]
    if (len(names) != len(set(names)) or
            set(names) != {p.relative_to(folder).as_posix() for p in folder.rglob('*') if p.is_file()}):
        raise ValueError('Compact article input inventory differs')
    geometry = read(checked(folder, spec['geometry']))
    if geometry['pillow'] != pillow_version or geometry['toc_entry_id'] != spec['toc_entry_id']:
        raise ValueError('Crop renderer or article identity differs')
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / 'article'
        stage.mkdir()
        for record in spec['files']:
            target = safe_path(stage, record['path'])
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(checked(folder, record), target)
        for view in geometry['frames']:
            with render_frame(view['page'], view['long_edge'], view['exclusions']) as frame:
                if list(frame.size) != view['render_size']:
                    raise ValueError('Source coordinate frame differs')
                for region in view['regions']:
                    path = safe_path(stage, region['path'])
                    if list(pixel_box(region['bbox'], frame.size)) != region['crop_pixels'] or path.exists():
                        raise ValueError(f'Conflicting crop geometry: {path}')
                    path.parent.mkdir(parents=True, exist_ok=True)
                    with frame.crop(region['crop_pixels']) as crop:
                        crop.save(path)
        if digest(stage / 'manifest.json') != spec['native_manifest_sha256']:
            raise ValueError('Native manifest differs from the accepted revision')
        article = check_export(stage)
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
