"""Reconcile the actual scan volume tree with its pre-migration media inventory."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path

from .image_covers import checked, read
from .inventory import ROOT, write_json
from .legacy_variants import lines, project_pin


def audit_ocr_members(volume):
    history = volume / 'evidence/storage-migration'
    inventory = history / 'legacy-inventory'
    containers = list(lines(inventory / 'containers.jsonl'))
    member_sizes = {}
    for container in containers:
        for member in container['members']:
            sha = member['sha256']
            if member_sizes.setdefault(sha, member['bytes']) != member['bytes']:
                raise ValueError(f'Conflicting historical OCR member sizes for {sha}')
    loose = defaultdict(list)
    for record in lines(inventory / 'files.jsonl'):
        if record['sha256'] in member_sizes:
            loose[record['sha256']].append(record)
    bindings = history / 'image-bindings.json'
    kinds = {item['sha256']: item['binding']['kind'] for item in read(bindings)['assets']}
    sources = {}
    for sha, size in sorted(member_sizes.items()):
        if sha in kinds:
            sources[sha] = {'image_binding': kinds[sha]}
            continue
        for record in loose[sha]:
            for root in (volume, history / 'historical'):
                source = root / record['path']
                if source.is_file():
                    checked(root, dict(path=record['path'], sha256=sha, bytes=size))
                    sources[sha] = {'file': source.relative_to(volume).as_posix()}
                    break
            if sha in sources:
                break
        if sha not in sources:
            raise ValueError(f'No archived source for historical OCR member {sha}')
    detail = history / 'ocr-member-sources.json'
    write_json(detail, dict(volume=volume.name, sources=sources))
    target = ROOT / 'metadata/catalog/scan-restoration/storage-migration' / volume.name / 'ocr-continuity.json'
    write_json(target, dict(volume=volume.name, containers=project_pin(inventory / 'containers.jsonl'),
                            bindings=project_pin(bindings), member_sources=project_pin(detail),
                            distinct_members=len(sources), loose_files_rehashed=sum('file' in r for r in sources.values()),
                            members_with_qualified_image_bindings=sum('image_binding' in r for r in sources.values())))
    print(volume.name, len(sources), 'distinct historical OCR members accounted for in the archive')


def audit(volume):
    history = volume / 'evidence/storage-migration'
    original = {r['path']:r for r in lines(history / 'legacy-inventory/files.jsonl')
                if Path(r['path']).suffix.lower() in ('.png','.jpg','.jpeg','.zip')}
    current = {p.relative_to(volume).as_posix() for p in volume.rglob('*')
               if p.suffix.lower() in ('.png','.jpg','.jpeg','.zip') and p.is_file()}
    canonical = {r['path']:r for r in read(volume/'manifest.json')['images']}
    for row in canonical.values():
        checked(volume,row)
    retired = {r['path']:r for r in read(history / 'retirement.json')['files']}
    if current & retired.keys() or current | retired.keys() != original.keys():
        raise ValueError('Media coverage differs from the historical inventory and retirement journal')
    pending = []
    evidence = []
    for name in sorted(current-canonical.keys()):
        row = original[name]
        checked(volume,row)
        if name.startswith('evidence/reading-room-pilot-') and '/browser/' in name:
            evidence.append(row)
        else:
            pending.append(row)
    # The historical manifests remain available even if the reversible local rollback is dropped.
    detail = history / 'remaining-media.json'
    write_json(detail,dict(volume=volume.name, unconverted=pending, original_browser_captures=evidence))
    receipt = dict(volume=volume.name, step='archive-media-cutover',
                   historical_inventory=project_pin(history/'legacy-inventory/manifest.json'),
                   retirement=project_pin(history/'retirement.json'),
                   remaining_media=project_pin(detail), canonical_source_images=len(canonical),
                   retired_paths=len(retired), historical_containers_remaining=sum(n.endswith('.zip') for n in current),
                   original_browser_captures=len(evidence), unconverted_paths=len(pending),
                   remaining_media_integrity='all live original media checked against the historical SHA-256 values',
                   unconverted_distinct_images=len({r['sha256'] for r in pending}),
                   unconverted_by_directory=dict(sorted(Counter(r['path'].split('/')[0] for r in pending).items())))
    target = ROOT / 'metadata/catalog/scan-restoration/storage-migration' / volume.name / 'media-cutover.json'
    write_json(target,receipt)
    audit_ocr_members(volume)
    print(volume.name, receipt['retired_paths'], 'retired;', len(pending), 'historical paths await conversion;', len(evidence), 'original browser captures')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume',choices=('1984-03','1984-11'))
    audit(ROOT / 'archive/scans' / parser.parse_args().volume)
