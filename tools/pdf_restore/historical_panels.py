"""Render labeled PDF review sheets from their original region bindings."""
from pathlib import Path
from functools import lru_cache
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

from .image_covers import read
from .inventory import digest


def render(spec, assets, output):
    crops = [Image.open(assets[r['sha256']]).convert('RGB') for r in spec['regions']]
    if spec['layout'] == 'stack':
        width = max(c.width for c in crops)
        height = sum(c.height + 28 for c in crops)
        sheet = Image.new('RGB', (width, height), 'white')
        draw = ImageDraw.Draw(sheet)
        y = 0
        for region, crop in zip(spec['regions'], crops, strict=True):
            draw.text((0, y), region['label'], fill='red')
            sheet.paste(crop, (0, y + 28))
            y += crop.height + 28
        if size := spec.get('thumbnail'):
            sheet.thumbnail(size)
    elif spec['layout'] == 'tiles':
        columns = spec['columns']
        width = spec['tile_width']
        tiles = []
        for region, crop in zip(spec['regions'], crops, strict=True):
            crop.thumbnail(spec['thumbnail'])
            tile = Image.new('RGB', (width, crop.height + spec['padding']), 'white')
            tile.paste(crop, tuple(spec['image_offset']))
            ImageDraw.Draw(tile).text(tuple(spec['label_offset']), region['label'], fill='black')
            tiles.append(tile)
        heights = [sum(t.height for t in tiles[i::columns]) for i in range(columns)]
        sheet = Image.new('RGB', (columns * width, max(heights)), '#ddd')
        offsets = [0] * columns
        for i, tile in enumerate(tiles):
            column = i % columns
            sheet.paste(tile, (column * width, offsets[column]))
            offsets[column] += tile.height
    elif spec['layout'] == 'two-columns':
        sheet = Image.new('RGB', (1500, 1800), 'white')
        draw = ImageDraw.Draw(sheet)
        for region, crop in zip(spec['regions'], crops, strict=True):
            crop.thumbnail((735, 900))
            x, y = region['position']
            draw.text((x + 3, y + 2), region['label'], fill='blue')
            sheet.paste(crop, (x + 3, y + 20))
    else:
        raise ValueError('Unknown historical review sheet layout')
    sheet.save(output, format='PNG')


@lru_cache(maxsize=3)
def catalog_for(path, revision):
    return read(path)


def replay(volume, sha, target):
    from .legacy_variants import regenerate
    path = volume / 'restoration/historical-panels.json'
    catalog = catalog_for(path, path.stat().st_mtime_ns)
    spec = catalog['panels'][sha]
    with TemporaryDirectory(dir=target.parent) as temp:
        assets = {}
        for region in spec['regions']:
            key = region['sha256']
            if key not in assets:
                dest = Path(temp) / key
                regenerate(catalog['sources'][key], dest)
                if digest(dest) != key:
                    raise ValueError('Historical panel input differs')
                assets[key] = dest
        render(spec, assets, target)
    if digest(target) != sha:
        raise ValueError('Historical review sheet differs')
