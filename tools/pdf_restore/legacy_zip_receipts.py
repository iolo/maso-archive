"""Recreate historical per-article ZIP member worksheets under work/."""
import argparse
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from .image_covers import checked, read
from .inventory import ROOT, digest, write_json
from .legacy_variants import lines


def regenerate(volume, destination, articles=None):
    if not destination.resolve().is_relative_to((ROOT / 'work').resolve()):
        raise ValueError('Choose a worksheet destination under work/')
    history = volume / 'evidence/storage-migration'
    from .revision_inventory import folder, manifest
    ledger = folder(volume)
    inventory = manifest(volume)
    containers = ledger / 'containers.jsonl'
    if inventory['volume'] != volume.name or digest(containers) != inventory['containers_sha256']:
        raise ValueError('Historical container inventory differs')
    by_sha = {row['sha256']: row['members'] for row in lines(containers)}
    if len(by_sha) != inventory['distinct_containers']:
        raise ValueError('Unexpected number of historical containers')
    for descriptor in sorted((volume / 'packages/whole-issue').glob('*.json')):
        short = descriptor.stem
        if articles is not None and short not in articles:
            continue
        spec = read(descriptor)
        old = history / 'articles' / short
        # An unchanged manifest can also be read from the compact native inputs.
        source = old if (old / 'manifest.json').exists() else ROOT / spec['article_directory']
        if not (old / 'manifest.json').exists() and volume.parent.name == 'pdf':
            from .legacy_revision import find_record
            manifest = read(find_record(volume, spec['original_manifest'], short))
        else:
            manifest = read(checked(source, spec['original_manifest']))
        worksheet = []
        for row in manifest['files']:
            if row['path'].endswith('.zip'):
                members = [{key: member[key] for key in ('path', 'bytes', 'sha256')}
                           for member in by_sha[row['sha256']]]
                container = {key: row[key] for key in ('path', 'sha256', 'bytes')}
                worksheet.append(dict(container=container, members=members))
        target = destination / 'articles' / short / 'zip-members.json'
        target.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=target.parent) as temp:
            staged = Path(temp) / target.name
            write_json(staged, worksheet)
            staged.replace(target)
        yield target


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('collection', choices=('pdf', 'scans'))
    parser.add_argument('volume')
    parser.add_argument('articles', nargs='*', help='Optional four-digit TOC entry numbers')
    args = parser.parse_args()
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}', args.volume):
        parser.error('Expected YYYY-MM')
    volume = ROOT / 'archive' / args.collection / args.volume
    work = (ROOT / 'work/pdf-storage-migration' / args.volume if args.collection == 'pdf'
            else ROOT / 'work/scan-restoration' / (args.volume + '-migration'))
    for short in args.articles:
        descriptor = volume / 'packages/whole-issue' / (short + '.json')
        if not re.fullmatch(r'[0-9]{4}', short) or not descriptor.is_file():
            parser.error(f'Unknown article number: {short}')
    for target in regenerate(volume, work, set(args.articles) or None):
        print(target.relative_to(ROOT))
