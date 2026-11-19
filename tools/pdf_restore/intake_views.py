"""Rebuild scan intake contact sheets and pagination samples from canonical pages."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from tools.scan_cleanup import contact_sheets
from tools.scan_campaign import assets

from .image_covers import checked, read
from .inventory import ROOT, digest, pin, write_json


def generate(volume, stage, overview_height):
    manifest = read(volume / 'manifest.json')
    for row in manifest['images']:
        if digest(volume / row['path']) != row['sha256']:
            raise ValueError('Changed scan master')
    stage.mkdir(parents=True)
    if contact_sheets(stage, manifest['images'], source=volume) != manifest['contactSheets']:
        raise ValueError('Intake contact sheets differ')
    assets(volume.name, output=stage, overview_height=overview_height)
    if read(stage / 'review/pagination-crops.json') != read(volume / 'review/pagination-crops.json'):
        raise ValueError('Pagination sample geometry differs')


def qualify(volume):
    work = ROOT / 'work/scan-restoration' / (volume.name + '-migration')
    output = work / 'intake-views'
    with Image.open(volume / 'review/overview.jpg') as atlas:
        height = atlas.height
    if not output.exists():
        with TemporaryDirectory(dir=work) as temp:
            stage = Path(temp) / 'views'
            generate(volume, stage, height)
            for image in stage.rglob('*.jpg'):
                checked(volume, pin(stage, image.relative_to(stage).as_posix()))
            stage.rename(output)
    images = [pin(output, image.relative_to(output).as_posix()) for image in sorted(output.rglob('*.jpg'))]
    for row in images:
        checked(volume, row)
    write_json(volume / 'evidence/storage-migration/intake-views.json',
               dict(profile='scan-intake-views-v1', issue=volume.name, overview_height=height, manifest=pin(volume, 'manifest.json'),
                    pagination=pin(volume,'review/pagination-crops.json'), images=images))
    return len(images)


def materialize(volume, recipe_path):
    recipe = read(recipe_path)
    if recipe['profile'] != 'scan-intake-views-v1' or recipe['issue'] != volume.name:
        raise ValueError('Wrong intake view recipe')
    checked(volume, recipe['manifest'])
    checked(volume, recipe['pagination'])
    output = ROOT / 'work/scan-restoration' / (volume.name + '-migration') / 'intake-views'
    if not output.exists():
        output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=output.parent) as temp:
            stage = Path(temp) / 'views'
            generate(volume, stage, recipe['overview_height'])
            for row in recipe['images']:
                checked(stage, row)
            stage.rename(output)
    for row in recipe['images']:
        checked(output, row)
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date', choices=('1984-11','1984-03'))
    parser.add_argument('--qualify', action='store_true', help='compare with the original intake views during conversion')
    args = parser.parse_args()
    volume = ROOT / 'archive/scans' / args.date
    if args.qualify:
        print(qualify(volume), 'exact intake views')
    else:
        print(materialize(volume, volume / 'evidence/storage-migration/intake-views.json'))
