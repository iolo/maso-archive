"""Materialize a legacy regional OCR cache entry from preserved observations."""
from functools import lru_cache
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from PIL import Image

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest, pin, write_json
from .legacy_variants import regenerate
from .ocr import orient_image, pixel_box


@lru_cache(maxsize=8)
def document(path, revision):
    return read(path)


def load(path):
    return document(path, path.stat().st_mtime_ns)


def page_crop(volume, dependency, size):
    page = dependency['page']
    page_map = load(volume / 'restoration/reference-pages.json')
    source = page_map['pages'][page['pdf_index']]
    if page_map['source']['sha256'] != dependency['source_sha256'] or source['pdf_page'] != page['pdf_page']:
        raise ValueError('Historical OCR input identifies a different source page')
    from .source_raster import open_pinned
    original = source.get('previous_reference', source)
    with open_pinned(volume, original['image']) as raster:
        frame = orient_image(raster, page).copy()
    if list(frame.size) != size:
        frame = frame.resize(size, Image.Resampling.LANCZOS)
    for box in dependency['exclusions']:
        frame.paste('white', pixel_box(box, size))
    return frame.crop(pixel_box(dependency['region']['bbox'], size))


def build(volume, key, observation, stage):
    from .batch import key as dependency_key
    plan = load(safe_path(ROOT, observation['plan']))
    task = plan['tasks'][observation['task_index']]
    dep = task['dependency']
    if task['key'] != key or dependency_key(dep) != key:
        raise ValueError('Original batch plan does not match the selected observation')
    size = observation['render_size']
    if binding := observation.get('region_binding'):
        regenerate(binding, stage / 'region.png')
    else:
        with page_crop(volume, dep, size) as region:
            region.save(stage / 'region.png')
    write_json(stage / 'settings.json', dict(dependency=dep, crop_pixels=pixel_box(dep['region']['bbox'], size),
                                              render_size=size))
    write_json(stage / 'timing.json', observation['timing'])
    for name, source in observation['results'].items():
        target = safe_path(stage, name)
        if source is None:
            target.touch(exist_ok=False)
        else:
            shutil.copyfile(safe_path(ROOT, source), target)
    files = [pin(stage, p.name) for p in sorted(stage.iterdir())]
    write_json(stage / 'manifest.json', dict(key=key, dependency=dep, files=files))
    if digest(stage / 'manifest.json') != observation['manifest_sha256']:
        raise ValueError(f'Rebuilt OCR cache entry differs: {key}')


def recover(cache, key):
    if cache != ROOT / 'work/cache/pdf-batch':
        return
    for path in (ROOT / 'archive/pdf').glob('????-??/restoration/batch-observations.json'):
        row = load(path).get(key)
        if row is None:
            continue
        cache.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=cache) as temp:
            stage = Path(temp) / 'entry'
            stage.mkdir()
            build(path.parent.parent, key, row, stage)
            target = cache / key
            try:
                stage.rename(target)
            except OSError:
                if not target.is_dir() or digest(target / 'manifest.json') != row['manifest_sha256']:
                    raise
        return
