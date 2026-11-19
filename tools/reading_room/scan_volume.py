"""Build a single-volume volunteer reader from a checked native JPEG volume."""
import argparse
import json
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

from tools.pdf_restore.image_issue import check_export
from tools.pdf_restore.issue import AVAILABILITY, inventory
from .covers import POLICY, attach_covers
from .export import read, safe, write
from .scan_issue import stage_issue
from .scan_pilot import canonical


def export(volume, output):
    volume, output = Path(volume).resolve(), Path(output).resolve()
    if output.exists() or output.is_relative_to(volume) or volume.is_relative_to(output):
        raise ValueError('Choose a fresh reader directory outside the native volume')
    native = check_export(volume)
    issue_id = native['issue_id']
    date = issue_id.removeprefix('maso-')
    year, month = map(int, date.split('-'))
    with (volume / 'toc.jsonl').open(encoding='utf-8') as stream:
        toc = canonical((json.loads(line) for line in stream), issue_id)
    ledger = read(volume / 'ledger.json')
    selected = {a['toc_entry_id']: a for a in native['articles']}
    verification = {}
    for row in ledger['entries']:
        if row['classification'] != 'article':
            continue
        article = selected[row['toc_entry_id']]
        directory = Path(article['path']).parent
        row['restoration'] = dict(article_id=article['article_id'], availability=row['availability'],
                                  verification=row['verification'], directory=directory.as_posix(),
                                  manifest={**article['original_manifest'], 'path': str(directory / 'manifest.json')})
        status = row['verification']
        verification[status] = verification.get(status, 0) + 1
    totals = native['counts']
    availability = dict.fromkeys(AVAILABILITY, 0)
    availability.update(readable=ledger['readable_articles'], partial=ledger['partial_articles'])
    ledger['counts'] = dict(toc_entries=totals['canonical_identities'], classified_articles=len(selected),
                            group_headings=totals['group_headings'], section_references=0,
                            unresolved_eligibility=0, restoration_availability=availability, verification=verification)

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        base = Path(temp) / 'base'
        cover_set = safe(volume, native['covers']['path'])
        front = next(f['asset'] for f in read(cover_set)['faces'] if f['role'] == 'front')
        cover_source = Path(temp) / 'cover-source'
        cover_source.mkdir()
        copyfile(safe(cover_set.parent, front['path']), cover_source / f'{year % 100:02}{month:02}.jpg')
        summary = dict(id=issue_id, year=year, month=month, label=f'{year % 100:02}.{month:02}',
                       articleCount=0, textCount=0, tocCount=len(toc), cover=None)
        catalog = dict(schemaVersion=3, issues=[summary], articles=[])
        write(base, f'issues/{date}.json', dict(schemaVersion=3, issue=summary, toc=toc, articles=[]))
        covers = attach_covers(base, catalog, cover_source, thumbnails=Path(temp) / 'thumbnails')
        write(base, 'catalog.json', catalog)
        write(base, f'media/{date}.json', dict(schemaVersion=3, issueId=issue_id, items=[]))
        search = [dict(kind='toc', id=t['id'], issueId=issue_id, title=t['title'], byline=t['byline'],
                       articleIds=[], status='unlinked') for t in toc]
        write(base, 'search.json', dict(schemaVersion=3, items=search))
        counts = dict(issues=1, articles=0, texts=0, tocEntries=len(toc), listings=0, mediaRecords=0,
                      covers=len(covers), coverAssets=len(covers))
        write(base, 'manifest.json', dict(kind='reading-room-static', schemaVersion=3, counts=counts,
                                          coverPolicy=POLICY, coverInputs=covers, files=inventory(base)))
        ledger_path = write(Path(temp), 'reader-ledger.json', ledger)
        return stage_issue(base, ledger_path, output, root=volume)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--volume', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    print(export(args.volume, args.output)['counts'])
