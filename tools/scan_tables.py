"""Generate the scan intake summary and reviewed page list from archival records."""
import argparse
import csv
import io
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from .scan_cleanup import ROOT


def table_bytes(volume, name):
    manifest = json.loads((volume / 'manifest.json').read_bytes())
    if name == 'summary.json':
        return (json.dumps(manifest['summary'], ensure_ascii=False, indent=2) + '\n').encode()
    if name != 'page-list.csv':
        raise ValueError(f'Unknown scan table: {name}')
    review = json.loads((volume / 'review.json').read_bytes())
    numbers = {r['path']: r['printedPage'] for r in review['printedPageSamples']}
    roles = {r['path']: r['role'] for r in review['roleOverrides']}
    overrides = {r['path']: r['readingOrder'] for r in review.get('readingOrderOverrides', [])}
    def order(row):
        return overrides.get(row['path'], row['readingOrder'])
    rows = sorted(manifest['images'], key=lambda r: (order(r) is None, order(r) or 0, r['path']))
    stream = io.StringIO(newline='')
    writer = csv.writer(stream)
    anchor = volume.name != '1984-04'
    header = ['reading_order', 'source_filename_number']
    if anchor:
        header.append('source_filename_anchor')
    writer.writerow(header + ['verified_printed_page', 'role', 'working_file', 'width', 'height',
                              'bytes', 'sha256', 'source_entries'])
    for row in rows:
        values = [order(row), row['sourceFilenameNumber']]
        if anchor:
            values.append(row.get('sourceFilenameAnchor'))
        writer.writerow([*values, numbers.get(row['path']), roles.get(row['path'], row['role']), row['path'],
                         *row['dimensions'], row['bytes'], row['sha256'], len(row['originals'])])
    return stream.getvalue().encode()


def materialize(volume, root=ROOT):
    work = root / 'work/scan-restoration' / volume.name / 'intake-views'
    work.mkdir(parents=True, exist_ok=True)
    for name in ('page-list.csv', 'summary.json'):
        data = table_bytes(volume, name)
        path = work / name
        if path.exists() and path.read_bytes() == data:
            continue
        with TemporaryDirectory(dir=work) as temp:
            staged = Path(temp) / name
            staged.write_bytes(data)
            staged.replace(path)
    return work


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    args = parser.parse_args()
    if not re.fullmatch(r'\d{4}-\d{2}', args.date):
        parser.error('Expected YYYY-MM')
    print(materialize(ROOT / 'archive/scans' / args.date))
