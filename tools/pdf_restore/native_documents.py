"""Derive native text downloads, previews and inventories from accepted article data."""
import json
from pathlib import Path

from .assemble import text_bytes
from .build import safe_path
from .image_covers import read
from .inventory import pin
from .preview import render_preview


def manifest(package, files, mapped, metadata_revision=None):
    result = dict(article_id=package['id'], availability=package['availability'],
                  verification=package['verification']['status'])
    if mapped:
        result['mapped_regions'] = len(package['regions'])
        result['represented_regions'] = len({rid for item in package['blocks'] + package['figures']
                                             for rid in item['region_ids']})
    result['files'] = files
    if metadata_revision is not None:
        if metadata_revision not in {r['path'] for r in files}:
            raise ValueError('Historical metadata revision is absent from its package')
        result['metadata_revision'] = metadata_revision
    return (json.dumps(result, ensure_ascii=False, indent=2) + '\n').encode()


def project(package, name):
    if name in ('article.txt', 'listing.txt'):
        text, listing = text_bytes(package)
        return text if name == 'article.txt' else listing
    if name in ('index.html', 'style.css'):
        html, css = render_preview(package)
        return (html if name == 'index.html' else css).encode()
    raise ValueError(f'Unknown native article document: {name}')


def materialize(stage, rows):
    # Create segment inventories before the assembly inventory that cites them.
    for row in sorted(rows, key=lambda r: (Path(r['path']).name == 'manifest.json',
                                           -len(Path(r['path']).parts), r['path'])):
        path = safe_path(stage, row['path'])
        if path.exists():
            raise ValueError(f'Generated native document collides with a package input: {path}')
        folder = path.parent
        package = read(folder / 'article.json')
        if path.name == 'manifest.json':
            files = [pin(folder, p.relative_to(folder).as_posix()) for p in sorted(folder.rglob('*')) if p.is_file()]
            data = manifest(package, files, row['mapped'], row.get('metadata_revision'))
        else:
            data = project(package, path.name)
        path.write_bytes(data)
        if pin(stage, row['path']) != {k: row[k] for k in ('path', 'sha256', 'bytes')}:
            raise ValueError(f'Generated native article document differs: {row["path"]}')
