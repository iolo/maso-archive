"""Run the one-time shared-page migration for a checked standalone PDF volume."""
import argparse
import fcntl
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from .image_covers import checked, read
from .inventory import ROOT, pin, write_json
from .legacy_scan_inventory import inventory
from .legacy_variants import lines, project_pin
from .pdf_geometry import migrate
from .pdf_media import classify
from .pdf_pages import prepare as prepare_pages, manifest_path
from .pdf_volume_store import prepare, materialize


def subprocess_step(module, *args):
    subprocess.run([sys.executable, '-m', 'tools.pdf_restore.' + module, *map(str, args)],
                   cwd=ROOT, check=True)


def independent(date, dest):
    if not dest.exists():
        subprocess_step('pdf_volume_store', 'independent', date, '--output', dest)


def record_baseline(volume, receipts, scratch, historical, recipe, original):
    historical_pin = project_pin(original / 'manifest.json')
    selected = selected_issue(volume.name)
    if 'manifest' in selected and selected['manifest'] != historical_pin:
        raise ValueError('Historical volume differs from the selected reader revision')
    primary = scratch / 'independent-01/reference'
    repeat = scratch / 'repeat-01/reference'
    independent(volume.name, primary)
    if not repeat.exists():
        materialize(recipe, repeat)
    native = pin(primary, 'manifest.json')
    if pin(repeat, 'manifest.json') != native:
        raise ValueError('Independent and repeated native manifests differ')
    manifest = read(primary / 'manifest.json')
    pages = read(manifest_path(volume))['pages']
    crops = retained = 0
    for article in read(recipe)['articles']:
        spec = read(checked(ROOT, article['descriptor']))
        geometry = read(checked(ROOT / spec['article_directory'], spec['geometry']))
        crops += sum(len(f['regions']) for f in geometry['frames'])
        retained += len(geometry['retained_inputs'])
    containers = list(lines(historical / 'containers.jsonl'))
    from .batch import atomic_json
    receipts.mkdir(parents=True, exist_ok=True)
    atomic_json(receipts / 'independent.json', dict(volume=volume.name,
               page_map=project_pin(manifest_path(volume)), pages=len(pages),
               page_bytes=sum(p['image']['bytes'] for p in pages), native_crops_exact=crops,
               retained_native_inputs=retained, original_manifest=historical_pin,
               recipe=project_pin(recipe), native_manifest=native, native_files=len(manifest['files'])+1,
               counts=manifest['counts'], selected_input=selected, builds=['independent-01', 'repeat-01'],
               historical_inventory=project_pin(historical / 'manifest.json'),
               historical_zip_paths=sum(len(z['paths']) for z in containers), distinct_containers=len(containers),
               distinct_container_members_checked=sum(len(z['members']) for z in containers),
               zip_members_missing_loose=sum(not m['found_loose'] for z in containers for m in z['members'])))


def selected_issue(date):
    from tools.reading_room.rebuild import INPUTS
    return next(row for row in read(INPUTS)['issues'] if row['issueId'] == 'maso-' + date)


def select_migrated(volume, baseline):
    from tools.reading_room.rebuild import INPUTS
    fd = os.open(INPUTS.parent, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        original = read(INPUTS)
        selected = next(r for r in original['issues'] if r['issueId'] == 'maso-' + volume.name)
        record = read(volume / 'reference/storage.json')['native_manifest']
        current = {**record, 'path': (volume / 'reference/manifest.json').relative_to(ROOT).as_posix()}
        if selected.get('manifest') == current:
            return
        if selected != baseline.get('selected_input', dict(issueId='maso-'+volume.name, manifest=baseline['original_manifest'])):
            raise ValueError('Active reader selection changed during migration')
        history = ROOT / 'work/pdf-storage-migration' / volume.name / 'worksheets/historical-volunteer-selection.json'
        history.parent.mkdir(parents=True, exist_ok=True)
        if not history.exists():
            shutil.copyfile(INPUTS, history)
        selected.clear()
        selected.update(issueId='maso-' + volume.name, manifest=current)
        from .batch import atomic_json
        atomic_json(INPUTS, original, mode=INPUTS.stat().st_mode & 0o777)
    finally:
        os.close(fd)


def verify_reader(volume, native, baseline):
    from tools.reading_room.rebuild import load_issue
    from tools.reading_room.scan import project
    from .legacy_variants import indexed_paths, regenerate
    from .inventory import digest
    if pin(native, 'manifest.json') != baseline['native_manifest']:
        raise ValueError('Post-cutover native volume differs')
    report, packages, _, _ = load_issue(selected_issue(volume.name), {}, ROOT, materialized=native)
    for toc in read(native / 'toc.json'):
        package = packages.get(toc['id'])
        if package:
            result, _ = project(package, toc, prefix='pdf-issues/'+volume.name+'/articles/'+package['id'])
            if result['article']['title'] != package['title']:
                raise ValueError('Original reader title differs')
    # The March 1984 scan migration holds historical inputs from several PDFs.
    scan = ROOT / 'archive/scans/1984-03/evidence/storage-migration/image-bindings.json'
    prefix = volume.relative_to(ROOT).as_posix() + '/'
    from .revision_inventory import indexed_volume
    available = indexed_volume(volume)
    dependencies = {}
    def visit(value):
        if isinstance(value, list):
            for item in value:
                visit(item)
        elif isinstance(value, dict):
            if value.get('kind') == 'pdf-archive-input' and value['file']['path'].startswith(prefix):
                file = value['file']
                if available[file['path'][len(prefix):]]['sha256'] != file['sha256']:
                    raise ValueError('Scan edition PDF source differs')
                dependencies[file['path']] = value
            else:
                for child in value.values():
                    visit(child)
    visit(read(scan))
    ordered = list(dependencies.values())
    samples = [ordered[i] for i in sorted({0,len(ordered)//2,len(ordered)-1})] if ordered else []
    with TemporaryDirectory(dir=ROOT / 'work') as tmp:
        target = Path(tmp) / 'image'
        for sample in samples:
            regenerate(sample, target)
            if digest(target) != sample['file']['sha256']:
                raise ValueError('Scan edition PDF image replay differs')
    return dict(volume=volume.name, native_manifest=baseline['native_manifest'], pages=baseline['pages'],
                reader_articles=len(packages), scan_edition_pdf_bindings_checked=len(ordered),
                scan_edition_sample_images_replayed=len(samples))


def ledger_volume(volume, selected, scratch):
    """Assemble the selected historical packages using a ledger with resolved archive paths."""
    from .issue import export, check_export, inventory
    from .inventory import digest
    ledger_path = checked(ROOT, selected['ledger'])
    original = read(ledger_path)
    owners = {r['tocEntryId']:r for r in selected['packages']}
    for entry in original['entries']:
        if entry['classification'] == 'article':
            package = owners.pop(entry['toc_entry_id'])
            folder = checked(ROOT, package['manifest']).parent
            restored = entry['restoration']
            if (restored['article_id'] != package['articleId'] or
                    any(restored['manifest'][k] != package['manifest'][k] for k in ('sha256','bytes'))):
                raise ValueError('Historical ledger selection differs')
            restored.update(directory=folder.relative_to(ROOT).as_posix(), manifest=package['manifest'])
    if owners:
        raise ValueError('Unaccounted selected legacy articles')
    reference = volume / 'reference'
    if (reference / 'issue.json').exists():
        existing = {r['tocEntryId']: r['manifest']['sha256'] for r in read(reference / 'issue.json')['articles']}
        expected = {r['tocEntryId']: r['manifest']['sha256'] for r in selected['packages']}
        if existing == expected:
            return reference
    assembled = scratch / 'historical-ledger-volume'
    if not assembled.exists():
        base = ROOT / 'work/reading-room/all-restored/base/data'
        if not (base / 'issues' / (volume.name + '.json')).exists():
            base = ROOT / 'dist/reading-room-volunteer/data'
        with TemporaryDirectory(dir=scratch) as name:
            temp = Path(name)
            write_json(temp / 'ledger.json', original)
            stage = temp / 'volume'
            export(temp / 'ledger.json', base, stage)
            shutil.copyfile(ledger_path, stage / 'ledger.json')
            manifest = read(stage / 'manifest.json')
            manifest.update(files=inventory(stage), ledgerSha256=digest(ledger_path))
            write_json(stage / 'manifest.json', manifest)
            check_export(stage)
            stage.rename(assembled)
    return assembled


def migrate_volume(date, jobs):
    volume = ROOT / 'archive/pdf' / date
    receipts = ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / date
    scratch = ROOT / 'work/pdf-storage-migration' / date
    if (receipts / 'storage.json').exists():
        from .pdf_release import clean_exports
        clean_exports(volume)
        print(date, 'verified migration already released')
        return
    prepare_pages(date, jobs)
    history = volume / 'evidence/storage-migration'
    legacy = history / 'legacy-inventory'
    if not (receipts / 'independent.json').exists():
        selected = selected_issue(date)
        original = (ledger_volume(volume, selected, scratch) if 'ledger' in selected
                    else volume / 'reference')
        recipe = volume / 'packages/shared-page-volume/recipe.json'
        if not recipe.exists():
            from .pdf_validation import validation
            with validation(date):
                migrate(date, jobs, original)
                recipe = prepare(volume, original)
        if not (legacy / 'manifest.json').exists():
            inventory(date, 'pdf')
        record_baseline(volume, receipts, scratch, legacy, recipe, original)
    baseline = read(receipts / 'independent.json')
    if not (history / 'image-bindings.json').exists():
        classify(volume)
    if not (receipts / 'image-replay.json').exists():
        subprocess_step('check_pdf_media', date, '--jobs', jobs)
    if not (receipts / 'media-cutover.json').exists():
        subprocess_step('pdf_cutover', date, scratch / 'independent-01/reference')
    select_migrated(volume, baseline)
    if not (receipts / 'after-cutover.json').exists():
        after = scratch / 'after-cutover-01/reference'
        independent(date, after)
        from .batch import atomic_json
        atomic_json(receipts / 'after-cutover.json', verify_reader(volume, after, baseline))
    subprocess_step('pdf_release', date)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('date')
    parser.add_argument('--jobs', type=int, default=6)
    args = parser.parse_args()
    from .pdf_pages import source_for
    source_for(args.date)
    scratch = ROOT / 'work/pdf-storage-migration' / args.date
    scratch.mkdir(parents=True, exist_ok=True)
    with (scratch / 'migration.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        migrate_volume(args.date, args.jobs)
