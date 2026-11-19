"""Recover historical full-page previews, including JPEG decoder draft reductions."""
import argparse
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re

from PIL import Image

from .image_covers import checked, read
from .inventory import ROOT, write_json
from .legacy_variants import historical_path, lines, project_pin
from .review_overlays import encode, output_settings


def render(recipe):
    with Image.open(checked(ROOT, recipe['page'])) as source:
        view = source if recipe['decoder_thumbnail'] else source.convert('RGB')
        if 'quarter_turn' in recipe:
            rotated = view.transpose(Image.Transpose[recipe['quarter_turn']])
            if view is not source:
                view.close()
            view = rotated
        try:
            if 'output_pixels' in recipe:
                with view.resize(recipe['output_pixels'], Image.Resampling[recipe['filter']]) as resized:
                    return encode(resized, recipe)
            view.thumbnail(recipe['bounds'], Image.Resampling[recipe['filter']])
            return encode(view, recipe)
        finally:
            if view is not source:
                view.close()


def qualify(volume, supplemental=False, names=None):
    history = volume / 'evidence/storage-migration'
    files = {r['path']:r['sha256'] for r in lines(history / 'legacy-inventory/files.jsonl')}
    pages = {int(Path(n).stem[5:]):n for n in files if re.fullmatch(r'pages/page-\d+\.jpg', n)}
    groups = defaultdict(dict)
    for name, digest in files.items():
        if names is not None and name not in names:
            continue
        p = Path(name)
        pattern = (r'(?:source|grid|orientation|edges)-(\d+)\.(?:jpg|png)' if supplemental
                   else r'(?:page-(\d+)-(?:full|original)|(?:location|full|initial|page)-(\d+))\.(?:jpg|png)')
        match = re.fullmatch(pattern, p.name)
        if not match or p.parts[0] != 'restoration':
            continue
        number = int(next(n for n in match.groups() if n))
        if number in pages:
            groups[pages[number]][digest] = name
    if supplemental:
        for shots in (volume/'restoration').glob('*/cover-views.json'):
            for item in read(shots).get('views',[]):
                source=(ROOT/item['source']['path']).relative_to(volume).as_posix()
                name=(shots.parent/item['review']['path']).relative_to(volume).as_posix()
                if source in files and files.get(name)==item['review']['sha256']:
                    groups[source][files[name]]=name
    result = {}
    scratch = ROOT/'work/scan-restoration'/(volume.name+'-migration')/('extra-thumbnails' if supplemental else 'page-thumbnails')
    scratch.mkdir(exist_ok=True)
    for page, images in sorted(groups.items()):
        token = sha256(str(sorted(images)).encode()).hexdigest()[:12]
        if any('orientation-' in n for n in images.values()):
            token += '-rotation'
        part = scratch / (Path(page).stem+'-'+token+'.json')
        if part.exists():
            result.update(read(part))
            continue
        found = {}
        source = project_pin(volume / page)
        for digest, name in images.items():
            size, encoding = output_settings(historical_path(volume, name))
            for shape in (size, (size[0], 2*size[1]), (2*size[0], size[1])):
                for filter_name in ('BICUBIC', 'LANCZOS'):
                    for decoder in (False, True):
                        recipe = dict(kind='page-thumbnail', page=source, bounds=list(shape),
                                      filter=filter_name, decoder_thumbnail=decoder, **encoding)
                        turns = ('ROTATE_90','ROTATE_270') if Path(name).stem.startswith('orientation-') else (None,)
                        for turn in turns:
                            if turn:
                                recipe['quarter_turn'] = turn
                            if sha256(render(recipe)).hexdigest() == digest:
                                found[digest] = recipe
                                break
                        if digest in found:
                            break
                    if digest in found:
                        break
                if digest in found:
                    break
        write_json(part, found)
        result.update(found)
    destination = history / ('extra-thumbnails.json' if supplemental else 'page-thumbnails.json')
    if destination.is_file():
        result = {**read(destination), **result}
    write_json(destination, result)
    print(volume.name, len(result), 'full-page previews reconstructed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', choices=('1984-03','1984-11'))
    parser.add_argument('--supplemental', action='store_true')
    parser.add_argument('--paths', type=Path, help='optional list of historical paths to compare')
    args = parser.parse_args()
    names = set(args.paths.read_text().splitlines()) if args.paths else None
    qualify(ROOT / 'archive/scans' / args.volume, args.supplemental, names)
