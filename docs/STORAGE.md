# Storage and preservation

The deciding question is **whether losing a file would lose restoration work or
our ability to explain and reproduce it**, even while an issue is unfinished.
Completion does not make the supporting evidence disposable.

The [archive storage plan](../PLAN-ARCHIVE-STORAGE.md) covers CD references,
scanned volumes and PDFs. For CDs, a consistent set of recovery inputs and
working native references takes priority over space savings. For scans and
PDFs, the plan addresses duplicate page images and repeated OCR ZIP packaging.
The December 1983 volume uses this
model for all 51 restored articles. March and November 1984 now have checked
shared-page volume builds. The article receipts and historical-image retirement
progress are in the [scan restoration log](../PROGRESS-SCAN-RESTORATION.md#march-and-november-1984-shared-page-migration).
The agreed image model is **donor originals → reference page images → disposable
image variants**. Keep one canonical reference page set per issue in `archive/`
so that every article, OCR observation and correction identifies its source
page consistently. This rule applies even when it saves no space. For scan
issues, articles share the pinned JPEGs in the issue’s `pages/` directory. Record
processing profiles as recipes and generate resized full-page views on demand.
The agreed location for reusable generated crops is `work/`. Reuse a crop
when the source page hash, recipe and rendering profile version match.
The reading-room build generates all
required crops, thumbnails and downloads into `dist/` before deployment, and
deploys them as static files. Visitors do not trigger crop/resize operations.
Local generated copies and caches are disposable and require no individual
image hashes. Generation time is accepted during processing/builds. Keep OCR,
corrections, native structures, annotations and review decisions as archival data
independently of those generated image views.

The reading room is a basic sample usage of the archive, not part of the archive
itself. Its deployment serves static files; the Cloudflare Worker is only an
access/static-file bridge to R2, with no application backend or image generation.
Raw OCR evidence remains archival, but its `raw-ocr.zip` container is transitional.
After the whole migration it must exist nowhere in the archive, reader builds or
Cloudflare R2. Preserve unique member evidence as migrated records/reference page
images/recipes, stop generating ZIPs, and remove old containers at final cutover.
This is not a deletion instruction for now. Remote object removal, rather than
a Worker filename block, is the final storage policy.

| Location | Contents | Retention |
| --- | --- | --- |
| `metadata/` | Stable IDs, catalog/provenance records, manual decisions, reference tables and storage map | Keep in Git |
| `archive/` | Completed packages **and ongoing restoration**, corrections, mappings, recipes, raw OCR, failed attempts, review evidence and pinned toolchains | Preserve and back up outside Git |
| `work/` | Temporary processing and caches with a verified reconstruction path | May discard after the task finishes; never the sole copy of work |
| `dist/` | Generated readers and optional deployment snapshots under `dist/releases/` | Disposable; no archival retention required |

`archive/` means local preserved material; it does not mean published or human
accepted. Keep original `maso-pdf/`, `masocd-*.iso`, extracted disc directories,
`covers/`, `tocs/`, and any other irreplaceable source material as well. This
migration leaves those source locations unchanged. Git does not contain them.

## Issue layout

```text
metadata/
  identities/              stable article and TOC IDs
  catalog/                 provenance and restoration records
  overrides/               reviewed decisions
  reference/               licensed decoding/reference tables
  storage-layout.json      exact old-to-new path map
archive/
  pdf/
    1984-09/
      reference/           completed standalone issue package
      packages/            retained article/batch packages
      restoration/         ongoing work, recipes, raw OCR and corrections
      evidence/            comparison reports and unique validation evidence
    shared/                inventories and work shared across issues
  cd1/                     extraction, reference, packages and evidence
  cd2/
  cd3/
  toc/                     current catalog, restoration and image derivatives
  covers/                  cover inventories and retained derivatives
  toolchains/ocr/           exact OCR runtime used by restoration recipes
  experiments/             retained OCR experiments
  migrations/              move journal, original code snapshot and checks
  legacy-paths/            compatibility links and older-script destinations
work/
  cache/toc-snapshots/      historical catalogs reproducible from Git blobs
  validation/              disposable validation outputs
  reading-room/            disposable reader integration stages
  tmp/                     disposable scratch work
dist/                      assembled readers
  releases/                optional, disposable deployment snapshots and receipts
  reading-room-volunteer/  volunteer reader, when generated
  reading-room-cd/         CD-only reader, when regenerated
```

PDF volumes share one canonical PNG set at `archive/pdf/YYYY-MM/pages/page-NNN.png`
in one-based PDF page order. Store original OCR, mappings, corrections and
their provenance under `restoration/`, selected build descriptors under
`packages/`, and unique review evidence under `evidence/`. The selection in
`reference/storage.json` identifies the accepted native volume. Generate the
self-contained article and volume packages, including their images, downloads
and manifests, under `work/`.

The shared PDF batch cache rebuilds from the original OCR observations. The
21 migrated PDF volumes preserve source, review and failure records. Superseded
checkpoint presentations can be retired after checking the accepted build and
the original review evidence. The catalog records each disposition.
[Unified archive storage plan](../PLAN-ARCHIVE-STORAGE.md)

An output belongs in `work/` only if all inputs and instructions are preserved,
regeneration has been checked, and no correction, review or provenance relies on
that copy. Otherwise put it in `archive/`. Do not delete issue work after export.
Use the explicit session cleanup below for disposable outputs.

For an independent rebuild, compare the disposable `work/validation/` output with
the selected archive package and retain the comparison report and hashes under
`evidence/`. A byte-identical rebuild copy needs no separate permanent retention.
Keep any unique failure, correction or review evidence before cleaning its scratch
location. A directory named `evidence` or a file described as a cache does not by
itself establish what needs preservation.

### Rebuilding the migrated March and November 1984 scan volumes

For either volume, `reference/storage.json` identifies its checked recipe
and native manifest. The article text, OCR results, maps, review decisions and
geometry live under `restoration/whole-issue/articles/`. Article descriptors
under `packages/whole-issue/` identify the inputs and expected native manifests.
The following commands use the regular scan materializer and volume exporter.
Use a fresh output path for the final command.

```sh
date_id=1984-11
recipes="archive/scans/$date_id/packages/shared-page-volume"
PYTHONPATH=.:src .venv/bin/python -m tools.pdf_restore.page_issue "$recipes/selection.json"
PYTHONPATH=.:src .venv/bin/python -m tools.pdf_restore.image_issue \
  --recipe "$recipes/recipe.json" --output "work/scan-restoration/$date_id-migration/repeat-volume"
```

Each volume's `evidence/storage-migration/` holds its historical file and ZIP
member inventories. The per-article receipts link the old manifest to the new
descriptor and record the source comparisons. The volunteer reader can consume
the materialized volume through its existing scan-volume exporter.

For a historical image, use the original volume-relative path from the
review record. The image resolver checks the preserved inputs and writes a
verified result under `work/`. For example, to reproduce the worksheet used
to compare November page 184:

```sh
PYTHONPATH=.:src .venv/bin/python -m tools.pdf_restore.legacy_variants 1984-11 \
  --restore restoration/batch-40/review/mapped-184.jpg \
  --output work/scan-restoration/1984-11-migration/review/mapped-184.jpg
```

During migration, `metadata/catalog/scan-restoration/storage-migration/YYYY-MM/media-cutover.json`
reports the number of original scan images, retired paths, remaining variants
and original browser captures. Follow its `remaining_media` pin for individual
paths. A passing native volume build and a fully migrated historical archive
are recorded separately. Retired originals remain recoverable in
`work/scan-restoration/YYYY-MM-migration/legacy-rollback/` during the migration.

### CD1 reference and catalog replay

CD1's selected step 20 reference is available at
`archive/cd1/reference/index.html`. The December 2 cleanup checked all
26,828 files against an isolated rebuild. The initial edition has a different
index and stays under `archive/cd1/evidence/cd1-reference-initial/`. The
19b packages and earlier stage checkpoints retain their original paths.
Historical validators read their outputs and failure evidence there.

The later catalog replay produced all 26,827 selected payloads byte for byte.
Its manifest identifies a different exporter. That original manifest is kept
at `archive/cd1/evidence/storage-cleanup-2026-12-02/catalog-replay-manifest.json`.
The full replay and browser configuration are generated QA under
`work/validation/`. Their historical `build/` aliases point there.
The byte lengths, hashes, before/after allocation and verification results
are in the [CD1 cleanup receipt](../metadata/catalog/preservation/cd1-storage-cleanup-2026-12-02.json).

An older backup can hold that same manifest at
`archive/cd1/evidence/cd1-reference-catalog-replay/manifest.json`. Check
its length and SHA-256 against the receipt when restoring it to the current
evidence path.

To rebuild the selected reference from the repository root, use the recorded
exporter and TOC in a fresh working directory inside the checkout. The CD1
builder uses the preserved decoder probe, processing inventory and 19b
handoff. The pinned Git revision supplies its code and catalog records.

```sh
mkdir -p work
stage=$(mktemp -d work/cd1-reference.XXXXXXXX)
git archive 6fc15db3 Makefile TOC.md tools src schemas data | tar -x -C "$stage"
mkdir -p "$stage/private" "$stage/build"
cp -R archive/cd1/extraction "$stage/private/cd1-probe"
cp -R archive/cd1/evidence/cd1-processing-inventory archive/cd1/evidence/cd1-oem-pass "$stage/build/"
make -C "$stage" import-toc
make -C "$stage" export-cd1-reference
cmp "$stage/build/cd1-reference/manifest.json" archive/cd1/reference/manifest.json
make -C "$stage" check-cd1-reference
```

For the catalog replay, use the same setup in a fresh directory with revision
`d81b7060`. That exporter restores its pinned TOC from Git. After copying
the three input directories, run the following commands.

```sh
make -C "$stage" export-cd1-reference REFERENCE_ARGS="--output build/cd1-reference-catalog-replay"
replay="$stage/build/cd1-reference-catalog-replay"
cmp "$replay/manifest.json" archive/cd1/evidence/storage-cleanup-2026-12-02/catalog-replay-manifest.json
PYTHONPATH=.:src python3 -m tools.reference.check --output "$replay"
```

Both original trees are under `work/storage-rollback/cd1-2026-12-02/`,
outside session cleanup. Keep them until a restore from independent storage
has been verified. Include this rollback directory in the backup while that
check is pending. The separate CD1 transfer bundle also remains in
`archive/preservation/cd1-transfer/`.

### Rebuilding the selected CD2 and CD3 references

The December 2 pass compared both selected references with fresh builds,
including every file and directory. CD2 keeps its single-article pilot and
January 1994 slice as distinct historical editions. CD3 keeps the decoder
bitmaps, portable figure links and original CAB attachments at their native
paths. The staged reader consumes the full portable trees.
[CD2 receipt](../metadata/catalog/preservation/cd2-storage-cleanup-2026-12-02.json) ·
[CD3 receipt](../metadata/catalog/preservation/cd3-storage-cleanup-2026-12-02.json)

Two observations are needed for exact recovery. CD2's selected April group
records the ImageMagick diagnostic for `bm29.wmf`. Replay repeats the
conversion, checks the source hash and failure, and uses the historical note
when only the converter's C source line numbers differ. CD3's manifest also
includes three files from the earlier classification of `topic-0859` as a
document tail. Their source span matches the selected June 1995 article.
The original rendering is preserved under
`archive/cd3/evidence/earlier-classifications/topic-0859/`. The selected
catalog counts it once as an article. Both replay builds generate their native
manifest and check its recorded hash before publishing to a fresh directory.
[Replay inputs and hashes](../metadata/catalog/preservation/cd-reference-replay.json)

When restoring a backup made before the December 2 pass, the original
CD3 selected reference already contains those three files under
`archive/cd3/reference/supplements/topic-0859/`. If the new evidence
directory is absent, copy that directory to
`archive/cd3/evidence/earlier-classifications/topic-0859/`. Replay checks
each file against its recorded length and SHA-256. Include the evidence
directory in future archive backups.

From the repository root, set `disc` to `cd2` or `cd3`. This example uses
an empty workspace, the original ISO, the preserved decoder inputs and the
reviewed inventories. It also installs the logical paths used by the native
checkers. It requires the project's Python dependencies, 7-Zip, ImageMagick
and jq.

```sh
disc=cd2
mkdir -p work
stage=$(mktemp -d "work/$disc-recovery.XXXXXXXX")
mkdir -p "$stage/tools" "$stage/metadata/catalog" "$stage/build" "$stage/archive/$disc/evidence"
cp Makefile "$stage/"
cp tools/*.py "$stage/tools/"
cp -R src "$stage/"
cp -R metadata/catalog/preservation "$stage/metadata/catalog/"
ln -s metadata "$stage/data"
cp -R "archive/$disc/extraction" "$stage/archive/$disc/"
cp -R "archive/$disc/evidence/$disc-preservation" "$stage/archive/$disc/evidence/"
if [ "$disc" = cd3 ]; then
    cp -R archive/cd3/evidence/earlier-classifications "$stage/archive/cd3/evidence/"
fi
ln -s "../archive/$disc/evidence/$disc-preservation" "$stage/build/$disc-preservation"
ln -s "../archive/$disc/reference" "$stage/build/$disc-reference"
record="metadata/catalog/preservation/$disc-inventory.json"
jq -r '.iso | "\(.sha256)  \(.path)"' "$record" | sha256sum -c - &&
    7z x -bd -bb0 "-o$stage/masocd-${disc#cd}" "$(jq -r .iso.path "$record")" &&
    (cd "$stage" && python3 -m tools.replay_cd_reference "$disc" && make "check-$disc-reference")
```

## Session cleanup

After saving the restoration checkpoint and finishing its processing jobs:

```sh
make clean-session                         # Preview; changes nothing
make clean-session CLEAN_ARGS=--apply      # Remove the listed temporary outputs
```

The default locations are `work/tmp/`, `work/validation/` and `work/reading-room/`.
Other `work/` locations are left alone. Optional flags broaden the selection:

```sh
# Preview reader builds/releases and the reproducible TOC cache as well:
make clean-session CLEAN_ARGS="--include-dist --include-caches"
# Remove the same selection:
make clean-session CLEAN_ARGS="--apply --include-dist --include-caches"
```

`--include-dist` adds generated contents of `dist/`, including `dist/releases/`,
while keeping `dist/README.md`. `--include-caches` adds only
`work/cache/toc-snapshots/`; recreate it with `make restore-toc-snapshot` or the
appropriate historical snapshot descriptor. Deleting readers does not implement
the missing full reader rebuild described below.

The command does not inspect or delete `archive/`, `metadata/`, original sources,
compatibility aliases or installed toolchains. It rejects selected paths with
symlinked parents, Git-tracked files, mount points or special files before any
deletion. Links inside temporary directories are unlinked without following
their targets. Space figures are estimates; hard links or filesystem sharing
can affect the actual space reclaimed. Cleanup runs only when explicitly called;
there is no automatic deletion after a failed or interrupted restoration.
The command does not discover temporary copies misplaced inside `archive/`;
those need a separate review of their contents and dependencies. Its default
scope keeps existing readers and TOC caches available between sessions.

### Shared evidence cleanup — 2026-10-28

The owner's cleanup removed the generated reader integration `stages/` tree
from `archive/pdf/shared/evidence/reader-integration-2026-10-22/`. The November 26 follow-up retired the remaining QA files. New reader stages belong under
`work/reading-room/`, with the default `work/reading-room/volunteer-stages/`.

Six repeat exports (`pilot-repeat`, `6a-matchsticks-repeat`,
`6b-turbo-pascal-repeat`, `6c-basic-column-repeat`, `7-cd-comparison-repeat` and
`10-batch-repeat`) were checked file by file with SHA-256 against their selected
copies in `archive/pdf/shared/packages/` before deletion. Those packages retain
all of the duplicate content. Their historical `build/pdf-restoration/` aliases
now point to disposable `work/validation/pdf-shared/` destinations so a later
verification export stays outside the archive. Missing repeats are expected.
Earlier correction/configuration variants and other unique evidence remain.
The cleanup receipt is `metadata/catalog/storage-cleanup-2026-10-28.json`.

### Retirement of sample reader QA — 2026-11-26

The top-level `archive/evidence/` tree was retired. Its 552 files documented
sample reader runs, including screenshots, test notes, downloaded article
copies and the October 8 reading-room validation. Another 115 one-off scripts
prepared, ran or sealed old PDF and scan previews. The dated receipts and
historical file inventories still identify their original artifacts. Replaying
those browser sessions from the removed files is outside the restoration
contract. For new reader QA, write disposable output to `work/validation/`.
Record a source correction or editorial decision with its article or volume.
The general Playwright alias resolves into `work/validation/`. The dated
October 8 review alias was retired in the follow-up.
[Initial retirement receipt](../metadata/catalog/storage-cleanup-reader-evidence-2026-11-26.json)

The follow-up removed the 16 October reader snapshots and their exclusive
blobs, the shared PDF integration runs, and the obsolete parts of the
volume-specific previews. The November 1984 scan and September and October
1984 PDF review captures remain at their pinned paths. The September
implementation bundle also contains historical PDF restoration code. The
private reader planning draft moved to the Git-ignored
`work/reading-room/history/PRD-reading-room-next.md`. It follows the same
disposable-work policy as other reader drafts.
[Disposition by file](../metadata/catalog/storage-retirement-reader-previews-2026-11-26.json) ·
[Remaining references](progress/archive-storage-audit.md#november-26-audit-of-remaining-reading-room-references)

## Successive restoration

Use this sequence for October 1984 and subsequent issues:

1. Read `PLAN-OCR.md` and the latest issue ledger. Verify the source PDF,
   canonical TOC identities and pinned runtime before starting a batch.
2. Create `archive/pdf/YYYY-MM/restoration/batch-NN/` for requests, reviewed
   maps, corrections, OCR state and raw results. Give changed inputs or a new
   attempt a new directory; retain the previous attempt and its failure record.
   The migration lookup describes old paths only; it is not a new-issue allocator.
3. Resume unchanged work with the tool's explicit resume action. Preserve its
   state and source hashes. A changed tool/runtime fingerprint calls for a new
   recorded attempt or the original pinned implementation, not weaker checks.
4. Export to a fresh `packages/batch-NN-r01/`. Build an independent comparison
   under `work/validation/YYYY-MM/`, validate it, retain its report and hashes
   under the issue's `evidence/`, and record the selected package in the ledger.
   Close an issue into a fresh `reference/` (or a named revision if it exists).
   Never replace a completed package in place or edit its manifest to hide a
   provenance change. Small mutable progress ledgers still need Git checkpoints
   or versioned backups; placing them in `archive/` alone does not version them.
5. Keep all selected packages, recipes, corrections, raw OCR, reviews, source
   mappings, runtime fingerprints and required assets after closeout. Record the
   code revision and exact commands. Copy the local archive and original inputs
   to independent backup storage, then verify a restore before calling that
   checkpoint recoverable. Git commits alone do not back up these ignored files.
6. After saving the session checkpoint and finishing its jobs, follow
   [session cleanup](#session-cleanup). Remove disposable scratch, validation and
   reader-stage outputs; keep the selected restoration inputs and results.

The current PDF package/issue exporters refuse an existing destination. The CD2
pilot/issue and CD2/CD3 reference builders now do too. For CD reference groups,
`--resume` checks completed packages before reusing them; `--verify-existing`
compares reconstructed file bytes without changing existing files. A different
result requires a fresh `--output`, for example `archive/cd2/evidence/reference-r02`.
Finalization adds missing files during an ordinary/resumed build, accepts
identical existing bytes, and refuses changes to existing files. Verification
does not repair missing files. Run only one writer for a given batch/output.

Reader integration is a separate task requiring an explicit request. A named
deployment snapshot under `dist/releases/` is optional. `work/` may contain disposable
validation outputs, but should never hold the only OCR result, correction or
review decision needed to continue the next checkpoint.

## Old paths and migration

On 2026-10-16, `data/` moved to `metadata/`. Local `private/`, `build/` and
`output/` contents moved to the locations in `metadata/storage-layout.json`.
Original subtrees were renamed on the same filesystem, preserving their files,
bytes and inode identities. The move journal is under
`archive/migrations/storage-2026-10-16/`.

The old `private/`, `build/` and `output/` roots use the compatibility tree
under `archive/legacy-paths/`. The `data/` link points directly to `metadata/`.
Old manifests, recipes and reports keep their recorded paths and hashes.
Writing or deleting a file through a directory alias affects its target.
Use canonical paths for new work. Further retirement of the compatibility
tree is deferred. [Legacy path audit](progress/archive-storage-audit.md#november-26-legacy-path-compatibility-check)

```sh
make check-storage
python3 -m tools.storage_layout lookup build/pdf-restoration/14-1984-09-reference
```

`check-storage` checks required preserved paths and alias destinations. Missing
regenerable work or dist outputs are reported separately. It is a layout check;
package and reader checkers remain responsible for content validation.

After a fresh checkout, restore `archive/` and original inputs from backup,
then run `make init-storage`. This recreates old-path links from the tracked map.
It does not download or invent missing restoration material. Recreate the TOC
cache with `make restore-toc-snapshot` (other historical snapshot descriptors can
be supplied with `--record`).

Frozen experiments can pin the implementation's hashes as well as their inputs.
For an exact historical rerun, use the Git revision in `storage-layout.json` and
the preserved inputs. The original tracked source is also saved as
`archive/migrations/storage-2026-10-16/tracked-before.tar`.
Current OCR/reader entry points use canonical defaults; older CD commands use
the compatibility paths. Code changes do not rewrite or relax historical hash
checks. Some preserved one-off scripts infer the repository root from their
physical directory depth; those need the original layout or an explicit path
adapter when rerun. Their source bytes are retained unchanged.

Known depth-dependent examples are May's `boundary-review.py`, July's
`report-07-prepare.py`, and September's `typing-segment-b/verify_listing.py` and
`six-compatible/survey.py`. Compatibility symlinks cannot correct
`Path(__file__).resolve().parents[N]`: it sees the new physical depth. Do not
execute these frozen scripts blindly in the relocated tree. Use an isolated
copy of their original layout/code, or a separately reviewed adapter with the
original script's hash checked. The survey also needs its temporary page images
recreated. These historical scripts are not the workflow for a new issue.

The October 14 store retains the cover-thumbnail fallback. Run
`python3 -m tools.storage_layout restore-retired cover-thumbnails-fallback`
to restore it under `work/validation/retired-previews/`. The command verifies
the original descriptor and inputs and refuses to overwrite an existing
output. The [archive audit log](progress/archive-storage-audit.md#november-26-retirement-of-the-october-14-toc-validation-snapshots)
links the retirement records for the sample reader and TOC builds.

## Reading-room deployment outputs

On November 26 the local `archive/operations/` directory and its
`private/reading-room-deploy` alias were retired. The credentials and existing
share token now live under `tools/reading_room/.deploy/` (directory mode
`0700`, files `0600`). The November 3, 8 and 25 run directories and their
one-off scripts were removed. Dated deployment receipts remain under
`metadata/catalog/`. [Deployment and share-link recovery](DEPLOY-READING-ROOM.md)

Reading-room builds and release snapshots are generated web deployment artifacts.
They belong in `dist/`, with optional named snapshots and their JSON hash receipts
under `dist/releases/`. They are not part of the restoration archive and require
no permanent preservation. `work/` remains for temporary processing and caches.
Keep canonical source material, restoration packages, metadata, corrections,
required assets, recipes and validation evidence in their preserved locations.

On October 28, the owner had deleted the former `archive/releases/` copies and
local reader outputs were absent. The November 3 rebuild below creates the
current volunteer output directly from preserved inputs.
The empty old directory was removed when the release location changed. No release
payloads were moved or regenerated. Historical catalogs, receipts and frozen
reproduction records retain their original paths and hashes as evidence; an old
release path in those records does not imply that the generated files still exist.

### Rebuild from preserved inputs

The November 3 volunteer exporter rebuilds directly from the preserved CD
references, PDF closeouts, current TOC metadata, covers and TOC images. Its
selected-input record is `metadata/catalog/reading-room-volunteer.json`.
No previous generated reader or release snapshot is required. The historical
incremental exporter remains available for older workflows.

The current local reader contains all 19 completed PDF restoration passes and
all three CDs: 680 PDF plus 3,386 CD records. Data takes about 47 GB / 44 GiB,
before filesystem overhead. Staging checks free space before copying. Final
validation can resume a completely copied stage, and publication into `dist/`
uses a same-filesystem move rather than another complete copy. Keep the stage
until validation succeeds; a partial issue copy requires a fresh stage.
See [the reader guide](READING-ROOM.md) for exact commands and known limits.

### Optional deployment snapshots

For an available, validated reader, these commands create an independent copy
under `dist/releases/` and copy it back to a fresh serving directory:

```sh
python3 -m tools.storage_layout snapshot-reader --source dist/reading-room-volunteer --release reading-room-YYYY-MM-DD-r01
python3 -m tools.storage_layout restore-reader dist/recovery-check --release reading-room-YYYY-MM-DD-r01
```

The snapshot command refuses differing bytes under an existing name. Copying a
snapshot back verifies its receipt and refuses an existing output. Source and
serving directories must be outside `dist/releases/` to avoid overlapping copies.
If keeping a snapshot for convenience, keep its matching receipt with it; both
are disposable deployment outputs.

`make restore-volunteer-reading-room` selects the optional
`reading-room-2026-10-22-all-restorations` snapshot. It works only while that
snapshot and receipt exist in `dist/releases/`. The lower-level restore command
without `--release` still selects the original `reading-room-2026-10-16` name,
not whichever directory happens to be newest. Neither command rebuilds a reader
from restoration packages. `make build-volunteer-reading-room` builds the UI;
it does not regenerate the reader data.

Back up `archive/` and original sources separately; repository commits cover
`metadata/`, code and documentation only. Browser review notes live in browser
storage and must be exported separately.

## Migration validation

All 1,206 mapped moves and all 67 original metadata file hashes were verified.
The independent reader copy contains 119,311 files, checked against the source
with SHA-256. The current reader, September issue and pinned OCR runtime pass
validation. Focused Python runs cover 287 tests (three skipped); 24 frontend tests
and a build to `work/validation/storage-ui` pass.

The broad historical suite still has pre-existing CD1 extracted-source and
February TOC discrepancies. Migration-related failures were fixed and rechecked
in focused runs. Details and original test output are retained in
`archive/migrations/storage-2026-10-16/validation.json` and its sibling logs.

The subsequent [plans and tools review](STORAGE-REVIEW.md) also tests successive
issues, overwrite refusal, named releases and recovery from the original ISOs.
