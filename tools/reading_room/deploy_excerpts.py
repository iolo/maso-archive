"""Publish the checked public excerpt edition to its dedicated Worker and R2 bucket."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
import json
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from . import deploy_cloudflare as deployment
from .excerpts import check_excerpts

NAME = 'maso-archive-reading-room-excerpt'
DEFAULT_SITE = deployment.ROOT / 'dist/reading-room-excerpt'


def verify_public(site, origin):
    """Read published files without credentials and check the public boundary."""
    catalog = json.loads((site / 'data/catalog.json').read_bytes())
    articles = catalog['articles']
    samples = {}
    for article in articles:
        if article['paragraphs']:
            source = article.get('scanSourceKind') or article.get('sourceKind') or article.get('disc', 'cd1')
            samples.setdefault(source, article['reference'])
    paths = ['index.html', 'data/manifest.json', 'data/catalog.json', 'data/search.json']
    paths.extend(p.relative_to(site).as_posix() for p in sorted((site / 'assets').iterdir()))
    paths.extend(f'data/articles/{ref}.json' for ref in samples.values())
    cover = next((issue['cover'] for issue in catalog['issues'] if issue.get('cover')), None)
    if cover:
        paths.append('data/' + cover['path'])
    for attempt in range(5):
        try:
            for path in paths:
                url = origin + ('/' if path == 'index.html' else '/' + quote(path))
                request = Request(url, headers={'User-Agent': deployment.USER_AGENT})
                with urlopen(request, timeout=30) as response:
                    local = (site / path).read_bytes()
                    if response.status != 200 or response.read(len(local) + 1) != local:
                        raise ValueError(f'Published file differs: {path}')
            private = Request(origin + '/data/source/issues/1988-01/articles/8801112/article.txt',
                              headers={'User-Agent': deployment.USER_AGENT})
            try:
                with urlopen(private, timeout=30):
                    raise ValueError('A full article download is accessible')
            except HTTPError as error:
                if error.code != 404:
                    raise
            print(f'Anonymous live checks passed for {len(paths)} files and the full-text 404.')
            return
        except (URLError, TimeoutError, ValueError):
            if attempt == 4:
                raise
            time.sleep(3)


def publication(site):
    manifest_file = deployment.inspect_file(site, 'data/manifest.json')
    manifest = json.loads(manifest_file.path.read_bytes())
    counts = check_excerpts(site)
    if deployment.signature(manifest_file.path) != manifest_file.signature:
        raise ValueError('Excerpt manifest changed during validation')
    index = deployment.inspect_file(site, 'index.html')
    html = index.path.read_text(encoding='utf-8')
    refs = {ref for ref in re.findall(r'(?:href|src)="([^"]+)"', html) if not ref.startswith('data:')}
    assets = {f'./assets/{p.name}' for p in (site / 'assets').iterdir()}
    if (refs != assets or not any(ref.endswith('.js') for ref in refs)
            or any(not re.fullmatch(r'\./assets/[^/]+\.(js|css)', ref) for ref in refs)):
        raise ValueError('Build the excerpt frontend with relative asset URLs in a fresh directory')

    verified = [manifest_file, index]
    verified.extend(deployment.inspect_file(site, ref[2:]) for ref in sorted(refs))
    verified.extend(deployment.inspect_file(site, 'data/' + row['path'], row) for row in manifest['files'])
    files, routes = [], {}
    for file in verified:
        key = f'excerpt-objects/{file.sha256}/{file.path.name}'
        files.append(replace(file, key=key))
        routes['/' + quote(file.path.relative_to(site).as_posix())] = key
    return counts, files, routes


def publish(site, apply=False, jobs=32):
    counts, files, routes = publication(site.resolve())
    print(f'{len(files):,} files, {counts["articles"]:,} article records, '
          f'{counts["excerpts"]:,} nonempty excerpts', flush=True)
    if not apply:
        return
    creds = deployment.credentials()
    client = deployment.s3_client(creds, jobs)
    client.head_bucket(Bucket=NAME)
    # Existing readers continue using their version until this release is verified.
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        uploaded = sum(pool.map(lambda file: deployment.upload_one(client, NAME, file), files))
    print(f'Uploaded {uploaded:,} files. Verified {len(files) - uploaded:,} existing files.', flush=True)
    code = Path(__file__).with_name('excerpt-worker.mjs').read_bytes()
    entries = json.dumps(list(routes.items()), separators=(',', ':')).encode()
    code += b'\nexport default serveExcerpts(new Map(' + entries + b'));\n'
    metadata = {
        'main_module': 'worker.mjs', 'compatibility_date': '2026-12-02',
        'bindings': [{'type': 'r2_bucket', 'name': 'EXCERPTS', 'bucket_name': NAME}],
    }
    body, mime = deployment.module_payload(metadata, code)
    deployment.cloudflare(creds, 'PUT', '', body, mime, worker=NAME)
    deployment.cloudflare(creds, 'POST', '/subdomain',
                          json.dumps({'enabled': True, 'previews_enabled': False}).encode(), worker=NAME)
    origin = 'https://' + NAME + '.iolo.workers.dev'
    verify_public(site, origin)
    print('Published ' + origin + '/')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=DEFAULT_SITE)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    publish(args.output, args.apply)
