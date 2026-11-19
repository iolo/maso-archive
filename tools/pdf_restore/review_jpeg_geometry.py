"""Find reproducible JPEG review plates, full-page views and vertical detail strips."""
import argparse
from collections import defaultdict
from contextlib import ExitStack
import hashlib
from io import BytesIO
from pathlib import Path
import re

from PIL import Image, JpegImagePlugin

from .image_covers import read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines


def jpeg_bytes(image, recipe):
    with ExitStack() as stack:
        view = stack.enter_context(image.crop(recipe['box']))
        if 'rotation' in recipe:
            rotation = recipe['rotation']
            view = stack.enter_context(view.rotate(rotation['degrees'], resample=Image.Resampling[rotation['filter']],
                                                   expand=True, fillcolor=rotation['background']))
        if 'output_pixels' in recipe:
            view = stack.enter_context(view.resize(recipe['output_pixels'], Image.Resampling[recipe['filter']]))
        else:
            view.thumbnail(recipe['bounds'], Image.Resampling[recipe['filter']])
        out = BytesIO()
        if recipe.get('format') == 'PNG':
            view.save(out, format='PNG')
        else:
            view.save(out, format='JPEG', qtables=recipe['qtables'], subsampling=recipe['subsampling'],
                      comment=bytes.fromhex(recipe.get('comment_hex', '')))
    return out.getvalue()


def candidates(name, directory_names, pages):
    stem = Path(name).stem
    for marker in ('full-', 'initial-', 'location-'):
        if stem.startswith(marker) and stem[len(marker):].isdigit():
            number = int(stem[len(marker):])
            if number in pages:
                yield pages[number], 0
    match = re.fullmatch(r'(.+?)(?:-detail|-part|-tile)?-(\d+)', stem)
    if match:
        root, number = match[1], int(match[2])
    else:
        root, number = re.sub(r'-(plate|source|full)$', '', stem), 0
    for suffix in ('-master.png', '-map.png', '.png', '-source.png', '-original.png'):
        parent = str(Path(name).parent / (root + suffix))
        if parent in directory_names:
            yield parent, number


def strips(parent_size, target_size, index, steps):
    w,h = parent_size
    tw,th = target_size
    if index <= 1:
        yield (0,0,w,h)
    if index > 0:
        for step in steps:
            y = (index - 1) * step
            for height in (th, step, step+50, step+55, step+60, step+80, step+100, step+150):
                bottom = min(y + height,h)
                if bottom > y and bottom-y >= th:
                    yield (0,y,w,bottom)


def derive(parent, path, sha, index, steps):
    with Image.open(path) as original:
        size = original.size
        opts = dict(format=original.format)
        if original.format == 'JPEG':
            opts.update(qtables=list(original.quantization.values()), subsampling=JpegImagePlugin.get_sampling(original),
                        comment_hex=original.info.get('comment', b'').hex())
    for box in dict.fromkeys(strips(parent.size, size, index, steps)):
        w,h = box[2]-box[0],box[3]-box[1]
        if w < size[0] or h < size[1] or abs(w * size[1] - h * size[0]) > max(w,h):
            continue
        for bounds in (size, (size[0], 2*h), (2*w, size[1])):
            for filter_name in ('BICUBIC','LANCZOS'):
                recipe = dict(box=list(box), bounds=list(bounds), filter=filter_name, **opts)
                if hashlib.sha256(jpeg_bytes(parent, recipe)).hexdigest() == sha:
                    return recipe
            if (w,h) == size:
                break
    return None


def qualify(volume, png=False):
    history = volume / 'evidence/storage-migration'
    files = {r['path']:r['sha256'] for r in lines(history / 'legacy-inventory/files.jsonl')}
    pages = {int(Path(n).stem[5:]):n for n in files if re.fullmatch(r'pages/page-\d+\.jpg', n)}
    folders = defaultdict(dict)
    for name, sha in files.items():
        suffix = '.png' if png else '.jpg'
        if name.endswith(suffix) and name.startswith('restoration/') and (not png or '-detail-' in name):
            folders[name.split('/')[1]][name] = sha
    result = {}
    profile = 'png-geometry' if png else 'jpeg-geometry-v2'
    scratch = ROOT / 'work/scan-restoration' / (volume.name + '-migration') / profile
    scratch.mkdir(parents=True, exist_ok=True)
    for batch, images in sorted(folders.items()):
        part = scratch / (batch + '.json')
        if part.exists():
            result.update(read(part))
            continue
        found = {}
        steps = {1400, 1455, 1300, 1500, 1200, 1700, 1450, 1100}
        for script in (volume / 'restoration' / batch).glob('*.py'):
            body = script.read_text(errors='replace')
            steps.update(map(int,re.findall(r'range\(0,\s*\w+\.height,\s*(\d+)\)', body)))
        groups = defaultdict(list)
        for name,sha in images.items():
            if sha in result:
                continue
            for parent,index in candidates(name, files, pages):
                groups[parent].append((name, sha, index))
        for source, group in groups.items():
            with Image.open(historical_path(volume, source)) as original:
                parent = original.convert('RGB')
            with parent:
                for name,sha,index in group:
                    if sha in found:
                        continue
                    recipe = derive(parent, historical_path(volume, name), sha, index, sorted(steps))
                    if recipe:
                        found[sha] = dict(kind='review-plate', parent_sha256=files[source], recipe=recipe)
        write_json(part, found)
        result.update(found)
    filename = 'png-details.json' if png else 'jpeg-plates-v2.json'
    write_json(history / filename, result)
    print(volume.name,len(result),'exact review plate recipes',flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date',choices=('1984-03','1984-11'))
    parser.add_argument('--png',action='store_true')
    args=parser.parse_args()
    qualify(ROOT / 'archive/scans' / args.date, args.png)
