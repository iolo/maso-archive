"""Generate the historical PDF cutover worksheets from cataloged decisions."""
import argparse
from pathlib import Path

from .image_covers import checked, read
from .inventory import ROOT, pin, write_json

CATALOG = ROOT / 'metadata/catalog/pdf-restoration/storage-migration'


def old_selection(date):
    proof = read(CATALOG / date / 'independent.json')
    return proof.get('selected_input') or dict(issueId='maso-' + date, manifest=proof['original_manifest'])


def regenerate(date, prior, output):
    receipts = CATALOG / date
    storage = read(receipts / 'storage.json')
    def receipt(name):
        return pin(ROOT, (receipts / name).relative_to(ROOT).as_posix())
    write_json(output / 'release.json', dict(volume=date, before_allocated_file_bytes=storage['before_allocated_file_bytes'],
               cutover=receipt('media-cutover.json'), replay=receipt('image-replay.json'), after=receipt('after-cutover.json')))
    selection = read(CATALOG / 'conformance.json')['historical_reader_template']
    for i, label in enumerate(selection['issues']):
        if label in prior:
            selection['issues'][i] = old_selection(label)
        else:
            native = read(CATALOG / label / 'independent.json')['native_manifest']
            selection['issues'][i] = dict(issueId='maso-' + label,
                manifest={**native, 'path': f'archive/pdf/{label}/reference/manifest.json'})
    write_json(output / 'historical-volunteer-selection.json', selection)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume')
    args = parser.parse_args()
    record = read(CATALOG / 'conformance.json')['pdf_volumes'][args.volume]['cutover_worksheets']
    output = ROOT / 'work/pdf-storage-migration' / args.volume / 'worksheets'
    regenerate(args.volume, record['preceding_revisions'], output)
    for row in record['files']:
        checked(output, row)
    from .revision_inventory import materialize
    materialize(ROOT / 'archive/pdf' / args.volume, output)
    print(output)
