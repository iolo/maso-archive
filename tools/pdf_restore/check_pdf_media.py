"""Replay each distinct historical PDF image without access to retired media."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from .image_covers import read
from .inventory import ROOT, digest
from .legacy_variants import SupersededView, project_pin, regenerate


def check(volume, jobs):
    from .revision_inventory import dispositions, image_index
    data = image_index(volume)
    _, captures, _ = dispositions(volume)
    records = data['assets']
    scratch = ROOT / 'work/pdf-storage-migration' / volume.name
    with TemporaryDirectory(dir=scratch) as name:
        stage = Path(name)
        allowed = [volume / d for d in ('pages', 'restoration/whole-issue/articles',
                                         'restoration/historical-page-views.json', 'restoration/historical-panels.json',
                                         'restoration/reference-pages.json', 'restoration/native-region-views.json',
                                         'evidence/storage-migration/retained-images',
                                         'packages/shared-page-volume')]
        allowed.append(ROOT / 'archive/covers/originals' / (volume.name[2:].replace('-', '') + '.jpg'))
        allowed.extend(volume / path for path in captures.values())
        if volume.name == '1991-08':
            allowed.append(ROOT / 'archive/cd1/reference/issues/1991-08/media/bm1137.bmp/bm1137.bmp')
        protected = [ROOT / d for d in ('work', 'archive', 'dist', 'private', 'build', 'maso-pdf', 'maso-img')]
        def guard(event, args):
            if event == 'open' and isinstance(args[0], str):
                path = Path(args[0]).resolve()
                if any(path.is_relative_to(p) for p in protected) and not any(
                        path.is_relative_to(p) for p in [stage, *allowed]):
                    raise PermissionError(f'Unexpected image replay input: {path}')
        sys.addaudithook(guard)
        def replay(row):
            target = stage / row['sha256']
            try:
                regenerate(row['binding'], target)
            except SupersededView:
                return 'superseded'
            if digest(target) != row['sha256']:
                raise ValueError(f'Historical image replay differs: {row["paths"][0]}')
            target.unlink()
            return row['binding']['kind']
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            counts = Counter(pool.map(replay, records))
        return counts, sum(len(r['paths']) for r in records)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    parser.add_argument('--jobs', type=int, default=6)
    args = parser.parse_args()
    volume = ROOT / 'archive/pdf' / args.date
    from .revision_inventory import disposition_path, receipt, recipes_path
    index = receipt(volume)['bindings'] if recipes_path(volume).exists() else project_pin(volume / 'evidence/storage-migration/image-bindings.json')
    counts, paths = check(volume, args.jobs)
    output = ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / args.date / 'image-replay.json'
    if disposition_path(volume).is_file():
        output = ROOT / 'work/pdf-storage-migration' / args.date / 'media-audit.json'
    from .batch import atomic_json
    report = dict(volume=args.date, image_bindings=index, distinct_images=dict(counts))
    if disposition_path(volume).is_file():
        report.update(inventoried_paths=paths, comparison='Encoded SHA-256 for preserved views with superseded views accounted separately')
    else:
        report.update(replayed_paths=paths, comparison='SHA-256 of each encoded historical image')
    atomic_json(output, report)
    print(counts, paths)
