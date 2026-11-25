"""Export reviewed scan article data; optionally render a separate preview."""
from tools.storage_layout import is_local_output, preserved_input
import argparse
from copy import deepcopy
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import tempfile
from urllib.parse import unquote, urlsplit
import zipfile

from .inventory import ROOT, digest, pin, write_json
from .package import validate_package, page_index, page_selector
from .preview import render_preview


def safe_path(root, relative):
    path = PurePosixPath(relative)
    if not relative or path.is_absolute() or '..' in path.parts or '\\' in relative or ':' in relative:
        raise ValueError(f'Unsafe artifact path: {relative}')
    target = root / relative
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError('Artifact symlink escapes its input directory')
    return target


def checked(root, record):
    path = safe_path(root, record['path'])
    if pin(root, record['path']) != record:
        raise ValueError(f'Artifact hash/size differs: {record["path"]}')
    return path.read_bytes()


def copy_pin(source_root, stage, record, destination=None):
    raw = checked(source_root, record)
    destination = destination or record['path']
    path = safe_path(stage, destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != raw:
        raise ValueError(f'Conflicting artifact destination: {destination}')
    path.write_bytes(raw)
    return pin(stage, destination)


def validate_recognition_map(original, current, *, region_ids=None, unselected_note_revisions=None,
                             added_figure_regions=None, recognition_source_indices=None):
    """Reuse OCR when the selected recognition regions are unchanged.

    Recognition settings still name the original, pinned map. Compare the full
    validated maps, including exclusions and selected text geometry. Explicit
    bundle scope permits other regions' bounds to change for a targeted repair;
    all identities, roles, source/page records and exclusions still match.
    Notes match unless exact dispositions qualify annotations outside the scope.
    Without a scope only figure bounds may differ, as before. An explicit
    added_figure_regions list may account for new figure-only contexts outside
    the retained recognition scope. It must name every added region exactly;
    source/page records, old regions and all text remain bound to the old map.
    """
    before, after = (deepcopy(validate_package(p)) for p in (original, current))
    if recognition_source_indices is not None:
        # A complete JPEG article may combine disjoint, unchanged segment maps.
        # Keep the pinned original mapping commentary with its recognition map;
        # only the combined map's commentary and pages outside this scope differ.
        indices = recognition_source_indices
        if (before['schema_version'] != 2 or after['schema_version'] != 2 or
                not isinstance(indices, list) or not indices or
                any(type(n) is not int or n < 0 for n in indices) or
                len(set(indices)) != len(indices) or
                indices != [p['source_index'] for p in before['pages']] or
                not set(indices) < {p['source_index'] for p in after['pages']} or
                region_ids is None or not region_ids or
                not set(region_ids) <= {r['id'] for r in before['regions']} or
                unselected_note_revisions is not None or added_figure_regions is not None):
            raise ValueError('Recognition source scope requires exact original JPEG pages and region IDs')
        for field in ('pages', 'regions', 'excluded_regions'):
            after[field] = [r for r in after[field] if r['source_index'] in indices]
        after['mapping'] = deepcopy(before['mapping'])
        if before != after:
            raise ValueError('Recognition source scope differs from its complete original map')
        return
    if region_ids is not None:
        known = {r['id'] for r in before['regions']}
        if not region_ids or not set(region_ids) <= known:
            raise ValueError('Recognition scope must name mapped regions')
    if added_figure_regions is not None:
        if (region_ids is None or not isinstance(added_figure_regions, list) or
                not added_figure_regions or
                any(not isinstance(id, str) or not id.strip() for id in added_figure_regions) or
                len(set(added_figure_regions)) != len(added_figure_regions)):
            raise ValueError('Added figures require an explicit recognition scope and distinct region IDs')
        old_regions = {r['id']: r for r in before['regions']}
        new_regions = {r['id']: r for r in after['regions']}
        additions = set(added_figure_regions)
        if (additions != new_regions.keys() - old_regions.keys() or
                additions & set(region_ids) or
                any(new_regions[id]['kind'] != 'figure' for id in additions)):
            raise ValueError('Added figure disposition must cover only every new unrecognized figure region')
        after['regions'] = [r for r in after['regions'] if r['id'] not in additions]
    if unselected_note_revisions is not None:
        if region_ids is None or not isinstance(unselected_note_revisions, list) or not unselected_note_revisions:
            raise ValueError('Note revisions require explicit recognition scope and dispositions')
        old_regions = {r['id']: r for r in before['regions']}
        new_regions = {r['id']: r for r in after['regions']}
        seen = set()
        for revision in unselected_note_revisions:
            if (not isinstance(revision, dict) or set(revision) != {'region_id','before','after','reason'} or
                    any(not isinstance(v,str) or not v.strip() for v in revision.values())):
                raise ValueError('Invalid unselected-region note disposition')
            id = revision['region_id']
            if (id in seen or id in region_ids or id not in old_regions or id not in new_regions or
                    revision['before'] == revision['after'] or
                    old_regions[id].get('notes') != revision['before'] or
                    new_regions[id].get('notes') != revision['after']):
                raise ValueError('Note disposition differs from its unselected source occurrence')
            seen.add(id)
            old_regions[id]['notes'] = revision['after']
    for package in (before, after):
        for region in package['regions']:
            if region['kind'] == 'figure' or region_ids is not None and region['id'] not in region_ids:
                region.pop('bbox')
    if before != after:
        raise ValueError('Recognition map differs beyond unrecognized crop bounds')


def package_pins(package):
    for row in package['raw_ocr']:
        for key in ('text', 'positions', 'settings'):
            yield row[key]
    for row in package['figures']:
        yield row['asset']
    for row in package.get('region_assets', []):
        yield row['asset']
    yield from package['downloads']
    yield from package['corrections']
    yield from package.get('review_records', [])


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                raise ValueError('Duplicate HTML anchor')
            self.ids.add(attrs['id'])
        self.links.extend(attrs[key] for key in ('href', 'src') if key in attrs)


def check_export(output, *, preview=False):
    package = validate_package(json.loads((output / 'article.json').read_bytes()))
    if package['schema_version'] == 3:
        if preview:
            raise ValueError('Source revisions currently deliver native JSON/assets only')
        from .source_revision import check_revision
        return check_revision(output)
    for record in package_pins(package):
        checked(output, record)
    if preview:
        check_preview(output, package)
    manifest_path = output / 'manifest.json'
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_bytes())
        names = [row['path'] for row in manifest['files']]
        actual = {p.relative_to(output).as_posix() for p in output.rglob('*') if p.is_file()}
        if len(names) != len(set(names)) or actual != set(names) | {'manifest.json'}:
            raise ValueError('Export file inventory differs from manifest')
        for record in manifest['files']:
            checked(output, record)
    if (output / 'assembly.json').exists():
        from .assemble import check_assembly
        check_assembly(output, package, preview=preview)
    return package


def check_preview(output, package):
    """Optional rendering checks, independent of data acceptance."""
    links = Links()
    links.feed((output / 'index.html').read_text())
    for href in links.links:
        url = urlsplit(href)
        if url.scheme or url.netloc:
            raise ValueError('Standalone preview should not depend on external links')
        if url.path and not safe_path(output, unquote(url.path)).is_file():
            raise ValueError(f'Broken preview link: {href}')
        if not url.path and url.fragment not in links.ids:
            raise ValueError(f'Broken preview fragment: {href}')
    # A readable package must render every included item and retain literal code.
    for block in package['blocks']:
        if block['id'] not in links.ids:
            raise ValueError('Preview silently omits a reading block')


def validate_source(package, root=ROOT, *, inventory_pins=None):
    """Check source identity, inventory geometry and TOC eligibility without OCR."""
    from .pdf_pages import mapped_pages
    if mapped_pages(package, root) is None:
        checked(root, {key: package['source'][key] for key in ('path', 'sha256', 'bytes')})
    checked(root, package['toc_pin'])
    if inventory_pins is None:
        if package['schema_version'] == 2:
            raise ValueError('JPEG input requires explicit pinned inventory')
        inventory = preserved_input(root, 'archive/pdf/shared/restoration/inventory',
                                    'private/pdf-restoration/inventory')
    else:
        if set(inventory_pins) != {'sources', 'queue'}:
            raise ValueError('Explicit inventory requires sources and queue pins')
        sources_path = safe_path(root, inventory_pins['sources']['path'])
        queue_path = safe_path(root, inventory_pins['queue']['path'])
        if (sources_path.name != 'sources.json' or queue_path.name != 'queue.jsonl' or
                sources_path.parent != queue_path.parent):
            raise ValueError('Explicit inventory sources and queue must share one directory')
        checked(root, inventory_pins['sources'])
        checked(root, inventory_pins['queue'])
        inventory = sources_path.parent
    sources = json.loads((inventory / 'sources.json').read_bytes())
    source = next((s for s in sources['sources'] if s['id'] == package['source']['id']), None)
    if source is None or source['scope'] != 'toc-entries-and-cover':
        raise ValueError('Article source is not eligible for TOC restoration')
    if any(source[k] != package['source'][k] for k in ('sha256', 'path', 'bytes')):
        raise ValueError('Mapped source disagrees with source inventory')
    if package['schema_version'] == 2:
        from .image_source import validate_image_set
        validate_image_set(package, source, root)
    else:
        for page in package['pages']:
            original = source['pages'][page['pdf_index']]
            if any(page[k] != original[k] for k in ('pdf_page', 'width_pt', 'height_pt', 'rotation', 'MediaBox', 'CropBox')):
                raise ValueError('Mapped page geometry disagrees with source inventory')
    queue = [json.loads(line) for line in (inventory / 'queue.jsonl').read_bytes().splitlines()]
    if not any(q['toc_entry_id'] == package['toc_entry_id'] and q['issue_id'] == package['issue_id']
               and q['source_id'] == package['source']['id'] for q in queue):
        raise ValueError('Article is not an existing eligible TOC entry')
    return inventory


def build(recipe_path, output, root=ROOT, *, preview=False):
    root, recipe_path, output = Path(root).resolve(), Path(recipe_path).resolve(), Path(output).resolve()
    if not is_local_output(output, root):
        raise ValueError('Generated export must remain under archive/, work/ or dist/')
    if output.exists():
        raise ValueError('Export already exists; rebuild into a separate output for comparison')
    base = recipe_path.parent
    recipe = json.loads(recipe_path.read_bytes())
    package = validate_package(json.loads(checked(base, recipe['map'])))
    inventory = validate_source(package, root, inventory_pins=recipe.get('inventory'))
    corrections = json.loads(checked(base, recipe['corrections']))
    if corrections['article_id'] != package['id'] or corrections['map'] != recipe['map']:
        raise ValueError('Corrections belong to a different article or region map')
    regions = {r['id']: r for r in package['regions']}
    records = {r['id']: r for r in corrections['records']}
    if len(records) != len(corrections['records']) or set(records) != set(regions):
        raise ValueError('Require an explicit review outcome for every mapped region')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent, prefix='.pdf-export-') as temporary:
        stage = Path(temporary) / 'export'
        stage.mkdir()
        package = deepcopy(package)
        package['blocks'] = corrections['blocks']
        package['raw_ocr'], package['region_assets'] = [], []
        raw_regions = set()
        selector = page_selector(package)
        for bundle in recipe['ocr_bundles']:
            if 'recognition_source_indices' in bundle and 'recognition_map' not in bundle:
                raise ValueError('Recognition source scope requires an original recognition map')
            if 'unselected_note_revisions' in bundle and 'recognition_map' not in bundle:
                raise ValueError('Note dispositions require an original recognition map')
            if 'added_figure_regions' in bundle and 'recognition_map' not in bundle:
                raise ValueError('Added figure dispositions require an original recognition map')
            folder = safe_path(base, bundle['directory'])
            manifest = json.loads(checked(base, bundle['manifest']))
            bundle_page = next((p for p in package['pages'] if p[selector] == manifest[selector]), None)
            if bundle_page is None:
                raise ValueError('OCR bundle names an unmapped page')
            bundle_index = page_index(bundle_page)
            page_regions = {id for id, region in regions.items() if page_index(region) == bundle_index}
            selected_ids = bundle.get('region_ids', sorted(page_regions))
            if (not isinstance(selected_ids, list) or not selected_ids or
                any(not isinstance(id, str) for id in selected_ids) or
                len(set(selected_ids)) != len(selected_ids) or not set(selected_ids) <= page_regions):
                raise ValueError('OCR bundle scope must name distinct regions on its page')
            selected_ids = set(selected_ids)
            recognition_map = bundle.get('recognition_map', recipe['map'])
            if 'recognition_map' in bundle:
                original = json.loads(checked(base, recognition_map))
                # Compare the input map, before blocks/assets are added below.
                current = json.loads(checked(base, recipe['map']))
                validate_recognition_map(original, current, region_ids=selected_ids,
                    unselected_note_revisions=bundle.get('unselected_note_revisions'),
                    added_figure_regions=bundle.get('added_figure_regions'),
                    recognition_source_indices=bundle.get('recognition_source_indices'))
                copy_pin(base, stage, recognition_map,
                         f'{bundle["directory"]}/recognition-map.json')
            page = next((p for p in package['pages'] if p[selector] == manifest[selector]), None)
            if page is None or manifest.get('orientation_correction') != page.get('orientation_correction'):
                raise ValueError('OCR evidence orientation differs from mapped page')
            if manifest['source_sha256'] != package['source']['sha256'] or manifest['runtime'] != recipe['runtime']:
                raise ValueError('OCR source or runtime provenance differs')
            if package['schema_version'] == 2 and manifest.get('image') != page['image']:
                raise ValueError('OCR image pin differs from mapped source image')
            bundle_index = page_index(page)
            images = {r['path']: r for r in manifest['images']}
            for row in manifest['results']:
                ids = row['region_ids']
                if len(ids) != 1:  # Page-level comparison remains in private evidence.
                    continue
                id = ids[0]
                if id not in regions or page_index(regions[id]) != bundle_index:
                    raise ValueError('Unknown or wrong-page OCR region')
                if id not in selected_ids:
                    continue
                if id not in regions or id in raw_regions:
                    raise ValueError('Duplicate or unknown OCR region')
                settings = json.loads(checked(folder, row['settings']))
                page = next(p for p in package['pages'] if page_index(p) == page_index(regions[id]))
                if settings.get('orientation_correction') != page.get('orientation_correction'):
                    raise ValueError('OCR orientation correction differs from mapped page')
                if (settings['package']['sha256'] != recognition_map['sha256'] or
                    settings['source_sha256'] != package['source']['sha256'] or
                    page_index(settings) != page_index(regions[id]) or
                    manifest[selector] != settings[selector] or settings['region_ids'] != ids):
                    raise ValueError('OCR was prepared for a different region map')
                if package['schema_version'] == 2 and settings.get('image') != page['image']:
                    raise ValueError('OCR settings image pin differs from mapped source image')
                raw_regions.add(id)
                exported = {'region_ids': ids}
                for key in ('text', 'positions', 'settings'):
                    exported[key] = copy_pin(folder, stage, row[key], f'{bundle["directory"]}/{row[key]["path"]}')
                package['raw_ocr'].append(exported)
            for id, region in regions.items():
                if id in selected_ids:
                    asset = images.get(id + '.png')
                    if asset is None:
                        raise ValueError('Missing scan-region image')
                    record = copy_pin(folder, stage, asset, f'{bundle["directory"]}/{asset["path"]}')
                    if records[id]['scan'] != record:
                        raise ValueError('Reviewed scan differs from exported scan')
                    if records[id]['raw_ocr'] is not None:
                        checked(base, records[id]['raw_ocr'])
                        checked(stage, records[id]['raw_ocr'])
                    package['region_assets'].append({'region_id': id, 'asset': record})
        required_ocr = {id for id, region in regions.items() if region['kind'] != 'figure'}
        if raw_regions != required_ocr:
            raise ValueError('Missing raw OCR outcome for a mapped text region')
        asset_ids = [row['region_id'] for row in package['region_assets']]
        if len(asset_ids) != len(set(asset_ids)) or set(asset_ids) != set(regions):
            raise ValueError('Require exactly one scan asset per mapped region')
        assets = {r['region_id']: r['asset'] for r in package['region_assets']}
        package['figures'] = [dict(id=f['id'], region_ids=f['region_ids'], asset=assets[f['region_id']],
                                   caption=f['caption']) for f in recipe['figures']]
        package['content_order'] = recipe['content_order']
        package['availability'], package['verification'], package['gaps'] = (
            recipe['availability'], recipe['verification'], recipe['gaps'])
        for block in package['blocks']:
            expected = [f'corrections.json#{id}' for id in block['region_ids']]
            if block['correction_evidence'] != expected:
                raise ValueError('Reading block correction evidence is not tied to its scan regions')
        package['corrections'] = [copy_pin(base, stage, recipe['corrections'], 'corrections.json')]
        copy_pin(base, stage, recipe['map'], 'map.json')
        default_runtime = preserved_input(root, 'archive/toolchains/ocr', 'private/pdf-restoration/ocr-runtime')
        runtime = safe_path(root, recipe.get('runtime_directory', default_runtime.relative_to(root).as_posix()))
        runtime_pin = copy_pin(runtime, stage, recipe['runtime'], 'runtime.json')
        write_json(stage / 'provenance.json', dict(recipe=pin(base, recipe_path.name),
                   inventory=pin(inventory, 'sources.json'), queue=pin(inventory, 'queue.jsonl'),
                   map=recipe['map'], corrections=recipe['corrections'], runtime=runtime_pin,
                   ocr_bundles=recipe['ocr_bundles'],
                   review_scope='See per-region review records; structural completeness is not transcription accuracy.'))
        package['review_records'] = [pin(stage, 'provenance.json')]
        ordered_blocks = {b['id']: b for b in package['blocks']}
        parts, code = [], []
        for item in package['content_order']:
            if item['type'] == 'block':
                block = ordered_blocks[item['id']]
                parts.append(block['text'])
                if block['kind'] == 'code':
                    code.append(block['text'])
            else:
                parts.append(f'[그림 {item["id"]}: 스캔 이미지 참조]')
        (stage / 'article.txt').write_text('\n\n'.join(parts) + '\n', encoding='utf-8')
        if code:
            (stage / 'listing.txt').write_text(''.join(code), encoding='utf-8')
        with zipfile.ZipFile(stage / 'raw-ocr.zip', 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            names = {record[key]['path'] for record in package['raw_ocr'] for key in ('text', 'positions', 'settings')}
            names |= {row['asset']['path'] for row in package['region_assets']} | {'runtime.json'}
            for name in sorted(names):
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                archive.writestr(info, (stage / name).read_bytes())
        download_names = ['article.txt'] + (['listing.txt'] if code else []) + ['raw-ocr.zip']
        package['downloads'] = [pin(stage, name) for name in download_names]
        validate_package(package)
        write_json(stage / 'article.json', package)
        if preview:
            html, css = render_preview(package)
            (stage / 'index.html').write_text(html, encoding='utf-8')
            (stage / 'style.css').write_text(css, encoding='utf-8')
        check_export(stage, preview=preview)
        write_json(stage / 'manifest.json', dict(article_id=package['id'], availability=package['availability'],
                   verification=package['verification']['status'], mapped_regions=len(regions),
                   represented_regions=len({id for b in package['blocks'] + package['figures'] for id in b['region_ids']}),
                   files=[pin(stage, p.relative_to(stage).as_posix()) for p in sorted(stage.rglob('*')) if p.is_file()]))
        # Recheck immutable review and map before publishing a completed export.
        checked(base, recipe['map'])
        checked(base, recipe['corrections'])
        stage.rename(output)
    return package


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--recipe', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--preview', action='store_true', help='Also generate or check optional HTML')
    args = parser.parse_args()
    if args.check:
        package = check_export(args.output, preview=args.preview)
    else:
        if args.recipe is None:
            parser.error('--recipe is required when building')
        package = build(args.recipe, args.output, preview=args.preview)
    print(f"{'Checked' if args.check else 'Built'} {package['id']}: {package['availability']} / {package['verification']['status']}")


if __name__ == '__main__':
    main()
