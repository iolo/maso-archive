"""Rebuild scan intake contact sheets and pagination samples from canonical pages."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageOps
from tools.scan_cleanup import contact_sheets
from tools.scan_campaign import assets, pagination_samples

from .image_covers import checked, read
from .inventory import ROOT, digest, pin
from .batch import atomic_json


def pagination_bytes(volume):
    path = volume / 'review/pagination-crops.json'
    if path.is_file():
        return path.read_bytes()
    rows = pagination_samples(read(volume / 'manifest.json'))
    return (json.dumps(rows, ensure_ascii=False, indent=2) + '\n').encode()


def checked_pagination(volume, pin):
    data = pagination_bytes(volume)
    if len(data) != pin['bytes'] or hashlib.sha256(data).hexdigest() != pin['sha256']:
        raise ValueError('Pagination sample geometry differs from the accepted review')
    return data


def generate(volume, stage, overview_height):
    manifest = read(volume / 'manifest.json')
    for row in manifest['images']:
        if digest(volume / row['path']) != row['sha256']:
            raise ValueError('Changed scan master')
    stage.mkdir(parents=True)
    if contact_sheets(stage, manifest['images'], source=volume) != manifest['contactSheets']:
        raise ValueError('Intake contact sheets differ')
    pagination = json.loads(pagination_bytes(volume))
    if overview_height is None:
        # The April 1984 pilot labeled its corner samples individually.
        folder = stage / 'review'
        folder.mkdir()
        atlas = Image.new('RGB', (1400, 190 * ((len(pagination) + 1) // 2)), '#eeeeee')
        draw = ImageDraw.Draw(atlas)
        for index, row in enumerate(pagination):
            x, y = index % 2 * 700, index // 2 * 190
            draw.text((x + 5, y + 3), Path(row['path']).name + ' bottom left / right', fill='black')
            with Image.open(volume / row['path']) as page:
                for side, box in enumerate(row['cropBoxes']):
                    atlas.paste(ImageOps.contain(page.crop(box), (340, 160)), (x + side * 350, y + 25))
        atlas.save(folder / 'pagination-samples.jpg', quality=94)
    else:
        assets(volume.name, output=stage, overview_height=overview_height)
        by_path = {row['path']: row for row in pagination}
        for row in read(stage / 'review/pagination-crops.json'):
            accepted = by_path[row['path']]
            if any(accepted[key] != value for key, value in row.items()):
                raise ValueError('Pagination sample geometry differs')


def recipe_for(volume):
    return volume / 'restoration/intake-views.json'


def qualify(volume):
    path = recipe_for(volume)
    if not path.is_file():
        overview = volume / 'review/overview.jpg'
        height = None
        if overview.exists():
            with Image.open(overview) as atlas:
                height = atlas.height
        elif volume.name != '1984-04':
            raise ValueError(f'Missing original overview in {volume}')
        names = [row['path'] for row in read(volume / 'manifest.json')['contactSheets']]
        names.append('review/pagination-samples.jpg')
        if height is not None:
            names.append('review/overview.jpg')
        recipe = dict(profile='scan-intake-views-v1', issue=volume.name, overview_height=height,
                      manifest=pin(volume, 'manifest.json'), pagination=pin(volume, 'review/pagination-crops.json'),
                      images=[pin(volume, name) for name in names])
        path.parent.mkdir(parents=True, exist_ok=True)
        atomic_json(path, recipe)
    output = materialize(volume, path)
    for row in read(path)['images']:
        original = volume / row['path']
        if original.exists():
            checked(output, row)
            checked(volume, row).unlink()
    return len(read(path)['images'])


def materialize(volume, recipe_path):
    recipe = read(recipe_path)
    if recipe['profile'] != 'scan-intake-views-v1' or recipe['issue'] != volume.name:
        raise ValueError('Wrong intake view recipe')
    checked(volume, recipe['manifest'])
    data = checked_pagination(volume, recipe['pagination'])
    output = ROOT / 'work/scan-restoration' / volume.name / 'intake-views'
    if any(not (output / row['path']).is_file() for row in recipe['images']):
        output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=output.parent) as temp:
            stage = Path(temp) / 'views'
            generate(volume, stage, recipe['overview_height'])
            for row in recipe['images']:
                checked(stage, row)
            for row in recipe['images']:
                target = output / row['path']
                target.parent.mkdir(parents=True, exist_ok=True)
                (stage / row['path']).replace(target)
    for row in recipe['images']:
        checked(output, row)
    geometry = output / 'review/pagination-crops.json'
    if not geometry.is_file() or geometry.read_bytes() != data:
        with TemporaryDirectory(dir=geometry.parent) as temp:
            staged = Path(temp) / geometry.name
            staged.write_bytes(data)
            staged.replace(geometry)
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    parser.add_argument('--qualify', action='store_true', help='compare with the original intake views during conversion')
    args = parser.parse_args()
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}', args.date):
        parser.error('Expected YYYY-MM')
    volume = ROOT / 'archive/scans' / args.date
    if args.qualify:
        print(qualify(volume), 'exact intake views')
    else:
        from tools.scan_tables import materialize as render_tables
        render_tables(volume)
        if (volume / 'restoration/review-views.json').is_file():
            from .scan_review_views import materialize as render_review
            render_review(volume)
        if recipe_for(volume).is_file():
            print(materialize(volume, recipe_for(volume)))
        else:
            assets(volume.name)
