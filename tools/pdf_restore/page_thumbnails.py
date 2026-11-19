"""Recover historical full-page previews, including JPEG decoder draft reductions."""
import argparse
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re

from PIL import Image

from .image_covers import checked
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines, project_pin
from .review_overlays import encode, output_settings


def render(recipe):
    with Image.open(checked(ROOT, recipe['page'])) as source:
        view = source if recipe['decoder_thumbnail'] else source.convert('RGB')
        try:
            view.thumbnail(recipe['bounds'], Image.Resampling[recipe['filter']])
            return encode(view, recipe)
        finally:
            if view is not source:
                view.close()


def qualify(volume):
    history = volume / 'evidence/storage-migration'
    files = {r['path']:r['sha256'] for r in lines(history / 'legacy-inventory/files.jsonl')}
    pages = {int(Path(n).stem[5:]):n for n in files if re.fullmatch(r'pages/page-\d+\.jpg', n)}
    groups = defaultdict(dict)
    for name, digest in files.items():
        p = Path(name)
        match = re.fullmatch(r'(?:page-(\d+)-(?:full|original)|(?:location|full|initial|page)-(\d+))\.(?:jpg|png)', p.name)
        if not match or p.parts[0] != 'restoration':
            continue
        number = int(match[1] or match[2])
        if number in pages:
            groups[pages[number]][digest] = name
    result = {}
    for page, images in sorted(groups.items()):
        source = project_pin(volume / page)
        for digest, name in images.items():
            size, encoding = output_settings(historical_path(volume, name))
            for shape in (size, (size[0], 2*size[1]), (2*size[0], size[1])):
                for filter_name in ('BICUBIC', 'LANCZOS'):
                    for decoder in (False, True):
                        recipe = dict(kind='page-thumbnail', page=source, bounds=list(shape),
                                      filter=filter_name, decoder_thumbnail=decoder, **encoding)
                        if sha256(render(recipe)).hexdigest() == digest:
                            result[digest] = recipe
                            break
                    if digest in result:
                        break
                if digest in result:
                    break
    write_json(history / 'page-thumbnails.json', result)
    print(volume.name, len(result), 'full-page previews reconstructed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', choices=('1984-03','1984-11'))
    qualify(ROOT / 'archive/scans' / parser.parse_args().volume)
