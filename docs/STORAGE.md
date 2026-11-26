# Storage and preservation

The deciding question is **whether losing a file would lose restoration work or
our ability to explain and reproduce it**, even while an issue is unfinished.
Completion does not make the supporting evidence disposable.

The [archive storage optimization plan](../PLAN-ARCHIVE-STORAGE.md) addresses
duplicate payloads, image evidence and repeated OCR ZIP packaging. It targets
preservation with fewer physical copies. The December 1983 volume uses this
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
from `archive/pdf/shared/evidence/reader-integration-2026-10-22/`. Its reports,
scripts and browser observations remain. New reader stages belong under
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
Both former review locations now resolve through their compatibility links
into `work/validation/`. [Retirement receipt](../metadata/catalog/storage-cleanup-reader-evidence-2026-11-26.json)

Other sample reader material found during this pass:

| Location | Finding |
| --- | --- |
| `archive/migrations/build-cleanup/2026-10-14/` | 246 MiB for the compact preview collection, including 16 dated or named reading-room snapshot descriptors. The documented `restore-retired` command still uses its script and shared blobs. Retiring the collection would also retire that recovery feature. |
| `archive/scans/1984-11/evidence/reading-room-pilot*/browser/` | Four browser folders use 3.27 MiB. The November scan cutover explicitly records 19 captures. The synthetic note exports and browser configuration accompany those captures. [Scan cutover receipt](../metadata/catalog/scan-restoration/storage-migration/1984-11/media-cutover.json) |
| `archive/pdf/shared/evidence/reader-integration-2026-10-22/` and its November 3 counterpart | The two runs retain about 0.41 MiB of checks and logs, including a 60 KiB October browser-download folder with sample text, a listing and an exported test note. |
| `archive/pdf/1984-09/evidence/reader-integration-2026-10-16/` and the October 1984 volume’s October 19 integration run | The two directories use 2.64 MiB. Their browser logs are candidates for retirement. Eight screenshots are explicitly identified by the [September](../metadata/catalog/pdf-restoration/storage-migration/1984-09/checkpoint-disposition.json) and [October](../metadata/catalog/pdf-restoration/storage-migration/1984-10/checkpoint-disposition.json) volume records. |
| Repository-root `.playwright-cli/` | Outside the archive, 655 session snapshots and console logs use 14.02 MiB. Fifteen separate exports include `toc-human-decisions.json`, which needs its own retention decision. |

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

The four old root names remain as symlinks. Old manifests, recipes and reports
keep their recorded paths and hashes. Compatibility links under
`archive/legacy-paths/` connect them to canonical locations. New files created by
older scripts through those paths also remain in preserved storage. They are
not duplicate copies; **deleting through a compatibility link deletes the real
file**. Keep the links and use the canonical layout for new work.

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

For the earlier compact preview archive, use
`python3 -m tools.storage_layout restore-retired SNAPSHOT_NAME`. This invokes
only the original hash-checked restore function with its repository root adapted;
it retains the original source/snapshot checks and overwrite refusal. Restore
the volunteer reader first if a retired snapshot depends on it.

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
