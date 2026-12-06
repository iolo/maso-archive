"""Replay reviewed April 1984 휴식의 시간 listing boundaries and export the reader's logical BASIC lines."""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / 'archive/scans/1984-04/restoration/whole-issue/articles/0015'
# Each tuple identifies the numbered row, its following region, and the exact
# boundary text visible on scans 071 and 072. The arrow is editorial.
JOINS = {
    'list1-b': (210, '12,-3,100', ',44,53,21'),
    'list1-c': (300, '45,60,13', ',12,37,100'),
    'list1-d': (390, '8,24,8,24,8,', '24,8,24,8'),
}


SECOND_REGIONS = ['list2-a', 'p73-left', 'p73-right', 'p74-left', 'p74-right', 'p75-left', 'p75-right']
SECOND_JOINS = {
    'p73-right': (490, 'FOR Y = NY', ' TO NY + 14'),
    'p74-left': (770, '"IMAGINE', ' A",TRANQUIL'),
    'p74-right': (1000, '"FIVE', ' SECONDS@#"'),
    'p75-left': (1220, '"NECK BY",', '"PLACING A"'),
}


def export_listing(listing=1):
    reading = json.loads((ARTICLE / 'reading.json').read_text())
    if listing == 1:
        regions = json.loads((ARTICLE / 'opening-and-first-listing.json').read_text())['regions']
        joins = JOINS
        marker = '↳'
        region_ids = ['list1-a', *joins]
        expected = [*range(10, 61, 10), *range(100, 131, 10), *range(200, 421, 10)]
    elif listing == 2:
        regions = reading['region_text']
        joins = SECOND_JOINS
        marker = ''
        region_ids = SECOND_REGIONS
        expected = sorted([*range(100, 1801, 10), 234])
    else:
        raise ValueError('Choose listing 1 or 2')
    lines = []
    for region in region_ids:
        rows = regions[region].splitlines()
        if region in joins:
            number, ending, opening = joins[region]
            fragment = rows.pop(0)
            previous, sources = lines[-1]
            if not (previous.startswith(f'{number} ') and previous.endswith(ending)
                    and fragment.startswith(marker + opening)):
                raise ValueError(f'Join evidence changed at {region}')
            lines[-1] = (previous + fragment[len(marker):], sources + [region])
        lines.extend((row, [region]) for row in rows)

    numbers = [int(row.split(' ', 1)[0]) for row, _ in lines]
    if numbers != expected:
        raise ValueError('Unexpected logical line boundaries')
    reader = [(item['text'], item['region_ids']) for item in reading['items']
              if item['kind'] == 'code' and item['region_ids'][0] in region_ids]
    if lines != reader:
        raise ValueError('Reader lines or source references disagree with the reviewed joins')
    return ''.join(text + '\n' for text, _ in reader)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--listing', type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    sys.stdout.buffer.write(export_listing(args.listing).encode('utf-8'))
