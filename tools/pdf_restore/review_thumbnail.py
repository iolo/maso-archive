"""Qualify and regenerate historical full-page JPEG review thumbnails."""
import hashlib
from io import BytesIO
from pathlib import Path

from PIL import Image, JpegImagePlugin

from .image_covers import checked
from .inventory import ROOT, digest, pin


def encode(source, recipe):
    with Image.open(checked(ROOT, source)) as opened:
        view = opened.convert('RGB')
    with view:
        view.thumbnail(tuple(recipe['bounds']), Image.Resampling[recipe['filter']])
        encoded = BytesIO()
        view.save(encoded, 'JPEG', qtables=recipe['qtables'], subsampling=recipe['subsampling'],
                  optimize=recipe['optimize'], progressive=recipe['progressive'])
    return encoded.getvalue()


def qualify(source, original):
    path = checked(ROOT, original)
    with Image.open(path) as image:
        options = dict(qtables=list(image.quantization.values()), subsampling=JpegImagePlugin.get_sampling(image),
                       optimize=False, progressive=bool(image.info.get('progressive')))
        width, height = image.size
    for bounds in ((width, height), (width, 2 * height), (2 * width, height)):
        for method in ('LANCZOS', 'BICUBIC'):
            recipe = dict(profile='jpeg-page-thumbnail-v1', source=source, bounds=list(bounds), filter=method, **options)
            data = encode(source, recipe)
            if hashlib.sha256(data).hexdigest() == original['sha256']:
                return dict(**recipe, historical_view=original)
    raise ValueError(f'No exact thumbnail recipe found: {original["path"]}')


def materialize(recipe, output):
    if not Path(output).resolve().is_relative_to((ROOT / 'work').resolve()):
        raise ValueError('Write review thumbnails under work/')
    data = encode(recipe['source'], recipe)
    if hashlib.sha256(data).hexdigest() != recipe['historical_view']['sha256']:
        raise ValueError('Regenerated review thumbnail differs')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
