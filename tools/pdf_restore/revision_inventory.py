"""Resolve historical file identities and rebuild PDF cutover indexes."""
from collections import defaultdict
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from .image_covers import read
from .inventory import ROOT, digest, write_json


def folder(volume):
    archived = volume / 'evidence/revision-history'
    return archived if (archived / 'files.jsonl').is_file() else volume / 'evidence/storage-migration/legacy-inventory'


def lines(path):
    with path.open(encoding='utf-8') as stream:
        for line in stream:
            yield json.loads(line)


def receipt(volume):
    return read(ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / volume.name / 'media-cutover.json')


def verify_document(doc, record):
    raw = (json.dumps(doc, ensure_ascii=False, indent=2) + '\n').encode()
    if len(raw) != record['bytes'] or hashlib.sha256(raw).hexdigest() != record['sha256']:
        raise ValueError('Historical inventory differs: ' + record['path'])


def manifest(volume):
    source = folder(volume)
    if (source / 'manifest.json').is_file():
        return read(source / 'manifest.json')
    files, containers = (source / name for name in ('files.jsonl', 'containers.jsonl'))
    def count(path):
        with path.open('rb') as f:
            return sum(1 for _ in f)
    doc = dict(volume=volume.name, paths=count(files), distinct_containers=count(containers),
               inventory_sha256=digest(files), containers_sha256=digest(containers))
    verify_document(doc, receipt(volume)['historical_inventory'])
    return doc


def recipes_path(volume):
    return volume / 'restoration/historical-image-recipes.json'


def disposition_path(volume):
    return ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / volume.name / 'checkpoint-disposition.json'


@lru_cache(maxsize=24)
def _dispositions(path, revision):
    record = read(path)
    return set(record['superseded_views']), record['review_captures'], record['rebound_views']


def dispositions(volume):
    path = disposition_path(volume)
    return _dispositions(path, path.stat().st_mtime_ns) if path.is_file() else (set(), {}, {})


def compact_index(volume):
    source = folder(volume)
    records = read(recipes_path(volume))
    names = defaultdict(list)
    sizes = {}
    for row in lines(source / 'files.jsonl'):
        name = row['path']
        if name.lower().endswith(('.png', '.jpg', '.jpeg')):
            sha = row['sha256']
            names[sha].append(name)
            sizes[sha] = row['bytes']
    assets = []
    for sha in sorted(names):
        binding = records.get(sha)
        if binding is None:
            # Recreate the original cutover classification, including its historical locator.
            suffix = Path(names[sha][0]).suffix.lower()
            path = volume / 'evidence/storage-migration/retained-images' / sha[:2] / (sha + suffix)
            binding = dict(kind='reference', file=dict(path=path.relative_to(ROOT).as_posix(), sha256=sha, bytes=sizes[sha]),
                           reason='Historical view without a verified pixel-exact page recipe')
        assets.append(dict(sha256=sha, paths=names[sha], binding=binding))
    baseline = receipt(volume)
    doc = dict(volume=volume.name, inventory=baseline['historical_inventory'], assets=assets)
    verify_document(doc, baseline['bindings'])
    return doc


def image_index(volume):
    if recipes_path(volume).is_file():
        return compact_index(volume)
    return read(volume / 'evidence/storage-migration/image-bindings.json')


@lru_cache(maxsize=2)
def _by_path(volume, revision):
    return {p: row for row in image_index(volume)['assets'] for p in row['paths']}


def indexed_volume(volume):
    anchor = recipes_path(volume)
    if not anchor.is_file():
        anchor = volume / 'evidence/storage-migration/image-bindings.json'
        return _by_path(volume, anchor.stat().st_mtime_ns)
    return _by_path(volume, (anchor.stat().st_mtime_ns, (folder(volume) / 'files.jsonl').stat().st_mtime_ns))


def materialize(volume, output):
    write_json(output / 'manifest.json', manifest(volume))
    write_json(output / 'image-bindings.json', image_index(volume))
