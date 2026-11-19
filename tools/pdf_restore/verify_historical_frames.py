"""Qualify the historical PNG encoding once per distinct crop in each render frame."""
import argparse
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from .historical_frames import image_for
from .image_covers import read
from .inventory import ROOT, write_json
from .page_store import render_frame


def encoded_hash(image):
    stream = BytesIO()
    image.save(stream, format='PNG')
    return sha256(stream.getbuffer()).hexdigest()


def verify(volume, cached_only=False):
    history = volume / 'evidence/storage-migration'
    work = ROOT / 'work/scan-restoration' / (volume.name + '-migration') / 'verified-frames'
    work.mkdir(parents=True, exist_ok=True)
    frames = {}
    for name in ('historical-frames.json','located-crops.json'):
        if (history / name).exists():
            frames.update(read(history / name))
    groups = defaultdict(dict)
    for sha, row in frames.items():
        frame = {k: row[k] for k in ('page', 'long_edge', 'exclusions')}
        groups[json.dumps(frame,sort_keys=True)][sha] = row['operation']
    qualified = {}
    for key, operations in groups.items():
        token = sha256(json.dumps([key, operations],sort_keys=True).encode()).hexdigest()
        cache = work / (token + '.json')
        if not cache.exists() and cached_only:
            continue
        if not cache.exists():
            matched = {}
            frame = json.loads(key)
            with render_frame(**frame) as pixels:
                for sha, op in operations.items():
                    with image_for(pixels, op) as image:
                        if encoded_hash(image) == sha:
                            matched[sha] = frames[sha]
                        else:
                            clean = Image.frombytes(image.mode, image.size, image.tobytes())
                            if encoded_hash(clean) == sha:
                                matched[sha] = dict(**frames[sha], strip_metadata=True)
                            clean.close()
            write_json(cache, matched)
        qualified.update(read(cache))
    # A checkpoint can be used while the remaining frame groups are verified.
    target = history / ('verified-frames-checkpoint.json' if cached_only else 'verified-frames.json')
    with TemporaryDirectory(dir=history) as tmp:
        staged = Path(tmp) / target.name
        write_json(staged, qualified)
        staged.replace(target)
    print(volume.name, len(qualified), 'byte-exact historical PNGs from', len(frames), 'pixel matches',flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date',choices=('1984-03','1984-11'))
    parser.add_argument('--cached-only', action='store_true')
    args = parser.parse_args()
    verify(ROOT / 'archive/scans' / args.date, args.cached_only)
