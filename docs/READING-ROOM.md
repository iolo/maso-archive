# Reading room

Storage: [what to preserve and where new work belongs](STORAGE.md). Historical paths remain available through compatibility links.

## November 25 local volunteer build

Open the [local volunteer queue](http://127.0.0.1:4189/#/review). Its source
filters cover 1,088 CD1 records, 1,330 CD2 records, 968 CD3 records, 784 PDF
articles and 889 scan articles. The 21 PDF volumes and 23 JPEG volumes cover
43 distinct dates. March 1984 has two independent editions with separate review
notes, article links and downloads. [March 1984 edition links](http://127.0.0.1:4189/#/issues/maso-1984-03/toc/maso-1984-03-toc-0001)

On a scan volume’s contents screen, open **Scan pages and supplementary readings**
to browse covers, numbered pages and retained alternatives. The selector lists
supplementary titles where available. For example, page 153 of December 1987
opens the unlisted Apple LIST feature. Across the 23 volumes the build includes
5,822 source images and 960 supplementary transcription records.
[December 1987 contents](http://127.0.0.1:4189/#/issues/maso-1987-12)

To reproduce in a fresh output directory from the repository root, run

```sh
reader=dist/reading-room-volunteer-rebuild
make export-all-volunteer-reading-room PYTHON=.venv/bin/python VOLUNTEER_OUTPUT="$reader"
make build-volunteer-reading-room VOLUNTEER_OUTPUT="$reader"
python3 -m http.server 4189 --bind 127.0.0.1 --directory "$reader"
```

The export checks the combined static data before publishing it to the local
output directory. Run `make check-volunteer-reading-room PYTHON=.venv/bin/python
VOLUNTEER_OUTPUT="$reader"` for a separate validation pass. The base under
`work/reading-room/all-restored/base/data` can be reused between builds.
The local build shares immutable source assets via hard links on the same
filesystem. Record volunteer corrections through the review notebook.
[CD/PDF inputs](../metadata/catalog/reading-room-volunteer.json) · [Scan closeouts](../metadata/catalog/reading-room-jpeg-volumes.json)

## Current publication policy — November 19, 2026

The reading room is a basic sample consumer of `archive/`, not part of the
preserved archive. The deployed site consists of static files with no application
backend. Its Cloudflare Worker only checks access and streams static objects from
R2. Required image variants are generated during builds, not visitor requests;
the reference-page-image storage migration remains planned separately.

`raw-ocr.zip` is no longer offered as a reader download. New scan projections
exclude it, and the UI also hides it when loading historical reader data.
The deployment uploader validates local staged native packages but excludes OCR
ZIPs from uploads. The Worker refuses their direct URLs, including previously
uploaded copies. Individual regional OCR, source images, article text and code
listings remain available. Archive packages and frozen reader snapshots remain
unchanged. These source changes take effect on the hosted site after a new build
and deployment; no deployment is implied by this policy update.

The final archive-migration target is stronger: `raw-ocr.zip` will not exist in
the archive, local reading-room builds or R2 at all. Migrate unique evidence out
of the containers first, stop generating them, and remove the old local/remote
copies at whole-migration cutover. Remove the transitional Worker filename block
then; retain upload exclusions. This cleanup is deferred, not a request to delete
current files or R2 objects now. See [the storage plan](../PLAN-ARCHIVE-STORAGE.md).

## December 1983 local volunteer preview

Open the [December review queue](http://127.0.0.1:4195/#/review?issue=maso-1983-12)
or the [volume contents](http://127.0.0.1:4195/#/issues/maso-1983-12).
The preview uses the 51 article packages in `issue-r18`, including the partial
article 0028. The [editorial on page 11](http://127.0.0.1:4195/#/articles/scan-maso-1983-12-toc-0051?region=p011-left)
opens directly to the left column, its corrected transcription and its OCR.
Review notes are saved in the current browser. Download the JSON to keep or
share a copy. Use the same hostname and port to resume locally saved notes.

To restart the existing preview from the repository root, run

```sh
python3 -m http.server 4195 --bind 127.0.0.1 --directory dist/reading-room-volunteer-1983-12
```

To reproduce the preview in a fresh output directory, run

```sh
reader=work/reading-room/december-1983-rebuild
PYTHONPATH=src:. .venv/bin/python -m tools.reading_room.scan_volume \
  --volume work/scan-restoration/1983-12-whole/issue-r18 --output "$reader/data"
make build-volunteer-reading-room VOLUNTEER_OUTPUT="$reader" VOLUNTEER_BASE=./
make check-volunteer-reading-room VOLUNTEER_OUTPUT="$reader" PYTHON=.venv/bin/python
```

## November 1984 review preview through R52 — November 16, 2026

The latest local preview is `dist/reading-room-scans-1984-11-r52/`:

- [Issue contents](http://127.0.0.1:4194/#/issues/maso-1984-11)
- [Review queue](http://127.0.0.1:4194/#/review?issue=maso-1984-11)
- [Integrated software, complete 232–239](http://127.0.0.1:4194/#/articles/scan-maso-1984-11-toc-0032)

This snapshot contains **28 complete native articles**, all **40 canonical
contents identities**, six non-owning headings and six unclassified entries.
It selects R52's complete integrated-software assembly instead of R50's opening
segment. Unselected restoration drafts are excluded. Earlier reader snapshots
remain intact. This snapshot records the R52 review pause; the restoration goal
has since resumed. Later checkpoints do not update this saved preview. Remaining
entries, covers/source accounting and whole-issue export/rebuild are still pending.

Use **원문과 나란히 검토하기** to compare corrected content with a source
region and **교정 전 OCR 보기** for original OCR. **복원 기록** opens the
preserved native schema, including its structure and source relationships.
UTF-8 text, listings and source downloads remain available. The native package
is the reproducible restoration artifact; this reader is a sample presentation.
Sample review does not imply full proofreading or human acceptance.

**검토 메모** saves local review notes. Export them before changing browsers,
hosts or ports: storage belongs to the exact browser and origin. The R52 preview
uses port **4194**, separate from R50's port 4193.

To restart this preview:

```sh
python3 -m http.server 4194 --bind 127.0.0.1 --directory dist/reading-room-scans-1984-11-r52
```

To rebuild from the selected ledger, use a fresh output directory:

```sh
PYTHONPATH=src:. python3 -m tools.reading_room.scan_pilot \
  --ledger metadata/catalog/scan-restoration/1984-11-progress.json \
  --output dist/reading-room-scans-1984-11-r52-rebuild/data
cd web
READING_ROOM_OUTPUT=dist/reading-room-scans-1984-11-r52-rebuild READING_ROOM_BASE=./ npm run build
cd ..
PYTHONPATH=src:. python3 -m tools.reading_room.check \
  --data dist/reading-room-scans-1984-11-r52-rebuild/data
```

Production compilation and the full reader integrity check pass. All **5,215
copied native files / 9,208,785,258 bytes** exactly match their selected source
packages. The three prior readers and frozen R52 restoration evidence were
checked unchanged, as were both shared OCR/PDF plans. Export runs no OCR or
restoration checkpoint scripts. Reader code is unchanged.

Fresh browser checks opened all 28 article routes and all 69 integrated-software
source regions on printed pages 232–239. They verified the complete status,
original OCR, a 360px comparison layout, the 28-entry JPEG review queue, the
pending information-radar identity and regional note save/reload/JSON export.
The temporary note was removed. Browser console errors and warnings were zero.
Reader unit tests were not rerun because the reader implementation is unchanged.

Build and browser evidence is retained under
`archive/scans/1984-11/evidence/reading-room-pilot-r52-2026-11-16/`; the receipt is
`metadata/catalog/scan-restoration/1984-11-reading-room-pilot-r52.json`.

## Earlier November 1984 review preview through R50 — November 16, 2026

The earlier local preview is `dist/reading-room-scans-1984-11-r50/`:

- [Issue contents](http://127.0.0.1:4193/#/issues/maso-1984-11)
- [Review queue](http://127.0.0.1:4193/#/review?issue=maso-1984-11)
- [Integrated software, partial](http://127.0.0.1:4193/#/articles/scan-maso-1984-11-toc-0032)

This snapshot contains **27 complete native articles and one partial article**,
all **40 canonical contents identities**, six non-owning headings and six
unclassified entries. It adds SPC-CLOCK, Sound Keyboard and the integrated-software
opening to R47. Integrated software covers printed pages 232–237; pages 238–239
and checked whole-article assembly remain pending. The article retains its partial
status and uncertainty records. Earlier readers remain separate snapshots.

Use **원문과 나란히 검토하기** to compare corrected text with a source region,
and **교정 전 OCR 보기** for its original OCR. **복원 기록** opens the native
schema; text, listings and source downloads are available. The reproducible native
package is the restoration artifact, and this reader is a sample presentation.
**검토 메모** saves local notes. Export notes before changing browsers or ports;
each browser and origin has its own storage.

To restart this preview:

```sh
python3 -m http.server 4193 --bind 127.0.0.1 --directory dist/reading-room-scans-1984-11-r50
```

The production build and full reader integrity check pass. All **5,134 copied
native files / 8,975,590,630 bytes** match their selected source packages.
Build and browser evidence is kept under
`archive/scans/1984-11/evidence/reading-room-pilot-r50-2026-11-16/`; the receipt is
`metadata/catalog/scan-restoration/1984-11-reading-room-pilot-r50.json`.
No OCR or restoration checkpoint scripts run during export. Restoration remains
paused for review. Covers, source accounting and whole-issue closeout are pending.

Fresh browser checks opened all 28 article routes and all 52 integrated-software
regions on printed pages 232–237, confirmed its partial notice, original OCR,
360px comparison layout and 28-entry JPEG review queue, and exercised regional
note save, reload and JSON export. The temporary note was removed. Reader code
is unchanged; earlier unit-test results remain historical.

## Earlier November 1984 review preview through R47 — November 16, 2026

The earlier local preview is `dist/reading-room-scans-1984-11-r47/`:

- [Issue contents](http://127.0.0.1:4192/#/issues/maso-1984-11)
- [Review queue](http://127.0.0.1:4192/#/review?issue=maso-1984-11)
- [MAX-PRINT](http://127.0.0.1:4192/#/articles/scan-maso-1984-11-toc-0027)

It contains **25 selected native articles**, all **40 canonical contents
identities**, six non-owning headings and nine unclassified entries. This adds
the completed R47 MAX-PRINT package to the earlier R46 preview. Selection comes
from the committed issue ledger; unfinished restoration drafts are excluded.
The original R46 preview and its receipt remain intact.

Use **원문과 나란히 검토하기** in an article to compare the correction with its
source region and original OCR. **복원 기록** opens the native article schema;
UTF-8 text, listings and original OCR/crop downloads remain available. The schema
package is the restoration artifact; this reader is one sample presentation.
Review notes are local to the browser and origin. Export them before moving
between this preview and the older port 4191 reader.

To restart this preview:

```sh
python3 -m http.server 4192 --bind 127.0.0.1 --directory dist/reading-room-scans-1984-11-r47
```

Build/validation evidence is kept separately under
`archive/scans/1984-11/evidence/reading-room-pilot-r47-2026-11-16/`.
The corresponding receipt is
`metadata/catalog/scan-restoration/1984-11-reading-room-pilot-r47.json`.
No OCR or restoration checkpoint scripts run during reader export. Covers,
source-image accounting and whole-issue closeout remain pending.

The production build and full reader integrity check pass. All **4,635 copied
native files / 8,358,623,057 bytes** match their selected source packages.
Browser checks opened all 25 articles, all 21 MAX-PRINT regions on printed pages
206–208, original OCR, a 360px layout, the pending SPC-CLOCK identity and the
25-entry JPEG review queue. Regional notes survived reload and exported with
the correct source identity; the temporary note was removed. No browser errors
or warnings were reported. Reader code is unchanged; earlier unit-test results
are historical, while these export, integrity and browser checks ran afresh.

## Earlier November 1984 preview through R46 — November 16, 2026

The local pilot reader is `dist/reading-room-scans-1984-11/`. Open
<http://127.0.0.1:4191/#/issues/maso-1984-11> for its contents or
<http://127.0.0.1:4191/#/review?issue=maso-1984-11> for the review queue.
It contains **24 selected native articles**, all **40 canonical TOC identities**,
six non-owning headings and ten explicitly unclassified entries. The pilot is
separate from the full volunteer collection. Restoration remains paused after
R46; R47/MAX-PRINT has not started. Covers/source accounting and whole-issue
closeout remain pending.

Articles retain exact native packages, correction records, original regional OCR,
scan crops, figures and UTF-8 downloads. JPEG source indexes identify pages;
neither PDF indexes nor filename numbers are substituted for printed folios.
The reading room is a sample presentation of the native restoration schema.
“Complete” describes the selected article's source coverage and reproducible
native package; sample review is distinct from full proofreading or acceptance.

Use the source-comparison link to move between regions, compare corrected text
with the scan, and inspect the original OCR. **검토 메모** saves a note locally;
**내 검토 기록 내려받기** exports notes as JSON. Notes belong to the exact browser
and origin, including port. Export them before changing browsers or origins.

To restart the existing build:

```sh
python3 -m http.server 4191 --bind 127.0.0.1 --directory dist/reading-room-scans-1984-11
```

To rebuild into a fresh directory (about 8.3 GB of native data):

```sh
PYTHONPATH=src:. python3 -m tools.reading_room.scan_pilot \
  --ledger metadata/catalog/scan-restoration/1984-11-progress.json \
  --output dist/reading-room-scans-1984-11-rebuild/data
cd web
READING_ROOM_OUTPUT=dist/reading-room-scans-1984-11-rebuild READING_ROOM_BASE=./ npm run build
cd ..
PYTHONPATH=src:. python3 -m tools.reading_room.check \
  --data dist/reading-room-scans-1984-11-rebuild/data
```

The exporter refuses existing outputs, verifies selection pins and native
packages, retains the ledger and canonical issue/TOC records, and validates
unfinished ownership separately from completed issue accounting. It does not run
OCR, restoration adapters or frozen checkpoint scripts. The dated receipt is
`metadata/catalog/scan-restoration/1984-11-reading-room-pilot.json`; private build
evidence is under `archive/scans/1984-11/evidence/reading-room-pilot-2026-11-16/`.
Validation passed 81 reader tests (84 run, three existing skips), nine PDF reader/
issue tests, 29 frontend tests, TypeScript and production compilation. Browser
checks opened all 24 articles, checked EPROM source pages 198/202/204/205, original
OCR, 360px layout, the pending MAX-PRINT entry and regional note persistence/export.
The temporary test note was removed; the browser console reported no errors or warnings.

## Volunteer reader — November 8, 2026

The current selection includes **all 21 completed PDF issues** and **all three
CDs**: **784 PDF articles + 3,386 CD records = 4,170 records**. March 1995 adds
53 articles and July 1995 adds 51. The reviewed TOC expansion through December
1995 provides 7,110 canonical entries and 176 navigation groups, including CD
native groups. The reader has 4,162 text downloads and 3,672 listing downloads.

The first nineteen issue selections and all three CD manifest pins are unchanged.
The reader consumes the current replay-verified TOC migration, which can expand
the navigation catalog beyond the immutable CD1 reference's original issue count.
July's announced videotape remains unrecovered and its printed body unlocated;
both measures describe the same unresolved identity. The frozen checker verifies
both counts without creating an article or changing the closeout.

Build from preserved inputs with:

```sh
make export-volunteer-reading-room PYTHON=.venv/bin/python
make build-volunteer-reading-room VOLUNTEER_BASE=./
make check-volunteer-reading-room PYTHON=.venv/bin/python
```

The exporter requires a fresh output data directory; see the fresh-output and
resume instructions below. The generated collection occupies about 54 GB.
Input selection: `metadata/catalog/reading-room-volunteer.json`.
The [November 8 deployment receipt](../metadata/catalog/reading-room-cloudflare-2026-11-08.json) records the hosted checks.
The complete inventory, package projections, CD associations and download checks
pass. Validation also passed 78 reader Python tests (81 run, three existing skips), three
TOC migration tests, 26 frontend tests, nine Worker tests, TypeScript and production
compilation. Browser checks cover both new queues, March text/scan comparison,
an exact OCR ZIP download, July's unresolved outcome and a 360px mobile layout.
The dated build receipt is `metadata/catalog/reading-room-volunteer-2026-11-08.json`.
The collection is deployed to the existing Cloudflare Worker with the same share
link. Retrieve it with `.venv/bin/python tools/reading_room/deploy_cloudflare.py --show-link`.
Deployment receipt: `metadata/catalog/reading-room-cloudflare-2026-11-08.json`.
Restoration, full proofreading and human acceptance are not implied by integration.

## Historical volunteer reader — November 3, 2026

The current local reader is `dist/reading-room-volunteer/`: **4,066 records**,
comprising **680 PDF articles across all 19 completed issues** and **3,386 CD
records**. It retains 152 navigation groups, 5,299 canonical TOC entries, 4,058
text downloads and 3,627 listing downloads. The PDF records include 677 readable
articles and three partials; unresolved TOC outcomes stay visible separately.
Readable and sample-reviewed do not mean human accepted or fully proofread.

```sh
python3 -m http.server 4189 --bind 127.0.0.1 --directory dist/reading-room-volunteer
```

Open <http://127.0.0.1:4189/#/review>. March 1993's queue is
<http://127.0.0.1:4189/#/review?issue=maso-1993-03>. PDF and CD versions coexist
on their issue pages; existing CD associations remain, with restored scans first.
The issue page and TOC detail distinguish an eligible PDF leaf whose body remains
unlocated. Volunteer notes remain local to the browser and exact host/port;
export them before changing origins or clearing browser storage.

### Rebuild without a previous reader snapshot

```sh
make export-volunteer-reading-room PYTHON=.venv/bin/python
make build-volunteer-reading-room
make check-volunteer-reading-room PYTHON=.venv/bin/python
```

The exporter consumes the pinned selections in
`metadata/catalog/reading-room-volunteer.json`, preserved CD references, the
current TOC import, donated/verified covers, TOC images and original PDF closeouts.
It needs the private archive; it does not depend on a previous reader or release.
The static data occupies about **47 GB / 44 GiB**, before filesystem overhead.
The exporter checks free staging space before a new copy. Use a fresh output
and stage for another build:

```sh
make export-volunteer-reading-room PYTHON=.venv/bin/python \
  VOLUNTEER_OUTPUT=dist/volunteer-repeat \
  VOLUNTEER_STAGES=work/reading-room/volunteer-repeat
```

The default stage is `work/reading-room/volunteer-full/data`. A fully copied
stage can resume final validation with the same command; success moves it to
the selected output without another full copy. An interruption during an issue
copy requires a fresh stage. Existing outputs are refused. An existing CD-only
stage is checked before use. A pinned CD baseline receipt verifies original
records, files and TOC associations in the combined export.

All original standalone issue files retain their relative layout under
`data/source/pdf-issues/YYYY-MM/`. Four earlier issues use their pinned selected
packages under `data/source/pdf/` and bundled ledgers. Reader validation checks
complete snapshot inventories, package schemas/resources, original accounting,
section anchors, projections and downloads. It consumes the verified closeouts;
it does not rerun OCR or private restoration/assembly adapters. Two explicit
September 1984 title mappings retain original source titles alongside the current
canonical TOC titles. Restoration packages are unchanged.

Evidence and logs: `archive/pdf/shared/evidence/reader-integration-2026-11-03/`.
The dated build receipt is
[`metadata/catalog/reading-room-volunteer-2026-11-03.json`](../metadata/catalog/reading-room-volunteer-2026-11-03.json).
Python checks report 77 passed and three existing skips (80 run); all 26 frontend
tests, TypeScript and production compilation pass. Browser checks cover exact text/listing downloads,
review-note export, partial/unlocated outcomes, all three CD routes, metadata
search, 360px mobile layout and nested static hosting.
The same verified export was subsequently deployed to the dedicated Cloudflare
Worker at the owner's request, with a new random share token. The previous link
is revoked; the current link remains private. Use the deployment guide's
`--show-link` command to retrieve it locally. Release snapshots
are optional and disposable. The dated sections below preserve earlier builds.

## Historical deployment availability — October 28, 2026

Reading-room releases are disposable web deployment outputs, not restoration
archive material. Named snapshots now belong in `dist/releases/`. The owner
has deleted the former release copies; local reader outputs are also absent. The release and
serving commands below require available generated files.

At this date, the exporter still added issues to an existing reader base. A complete
rebuild directly from preserved CD/PDF packages and metadata was still unimplemented.
The November 3 rebuild above
resolves this dependency. See [storage](STORAGE.md#reading-room-deployment-outputs).
The dated sections below describe previous builds, not current file availability.

For session wrap-up, `make clean-session` previews temporary outputs and
`make clean-session CLEAN_ARGS=--apply` removes them, including reader stages in
`work/reading-room/`. After finishing reader use, add `--include-dist` to remove
generated readers and release snapshots too. Export browser review notes before
changing or discarding a reader origin. See [cleanup scope and commands](STORAGE.md#session-cleanup).

## Unified volunteer reading room — October 22, 2026

The current human-review build is `dist/reading-room-volunteer/`. It includes all
11 completed PDF restorations and all three CDs: **3,793 article records**
(407 PDF and 3,386 CD), 3,785 text downloads and 3,475 code
listings. The 152 navigation records preserve canonical issue and native CD group
identities. March 1984's missing-source partial and unresolved CD records remain visible.

| PDF issue | Article records |
| --- | ---: |
| 1983-11 | 35 |
| 1984-02 | 37 |
| 1984-03 | 38 |
| 1984-05 | 36 |
| 1984-06 | 38 |
| 1984-07 | 36 |
| 1984-08 | 37 |
| 1984-09 | 37 |
| 1984-10 | 35 |
| 1984-12 | 30 |
| 1985-02 | 48 |
| PDF total | 407 |
| CD1 / CD2 / CD3 total | 3,386 |

```sh
python3 -m http.server 4189 --bind 127.0.0.1 --directory dist/reading-room-volunteer
```

Open <http://127.0.0.1:4189/#/review> for the full volunteer queue, or
<http://127.0.0.1:4189/#/review?issue=maso-1985-02> for February 1985.
December's contents are at `#/issues/maso-1984-12`; February's at
`#/issues/maso-1985-02`. Scan comparisons retain corrected text, original OCR,
source crops, code, figures and correction evidence. Downloads preserve the
restored package bytes.

Use **검토 메모** to record a proposed correction and its evidence.
**내 검토 기록 내려받기** exports notes as UTF-8 JSON for the coordinator.
Notes autosave in this browser's local storage and belong to its exact origin,
including port. Export before moving hosts or clearing storage. Regional notes
do not mark a whole article checked; personal notes add no official acceptance.

### Reproduce and restore

The incremental export now expects its generated pre-integration reader at
`dist/releases/reading-room-2026-10-22-before-all-restorations/`, with a file/hash
receipt. Its nine PDF issues and all CD data are the base for the immutable
December and February standalone ledgers. Both new issues retain exact package
copies; 129,400 inherited files remain byte-identical. The shared
wrapper checks the four August adapters and February's dispatcher/13 private
adapters against pinned hashes, while retaining the ordinary literal assemblers.

```sh
# If the optional complete snapshot and receipt are available:
make restore-volunteer-reading-room VOLUNTEER_OUTPUT=dist/recovered-volunteer

# Requires the generated base above; use fresh data and intermediate destinations:
make export-volunteer-reading-room VOLUNTEER_OUTPUT=dist/volunteer-rebuild VOLUNTEER_STAGES=work/reading-room/volunteer-rebuild-stages
make check-volunteer-reading-room VOLUNTEER_OUTPUT=dist/volunteer-rebuild
make build-volunteer-reading-room VOLUNTEER_OUTPUT=dist/volunteer-rebuild
```

The optional selected deployment snapshot is
`dist/releases/reading-room-2026-10-22-all-restorations/`; its sibling receipt
records every file's bytes and SHA-256. These commands refuse existing outputs
and differing snapshots. Local reader and snapshot copies are currently absent.
`VOLUNTEER_BASE=./`
supports ordinary static hosting and hash navigation without route rewrites.

Validation covers the full data inventory, ownership and reader projections,
unchanged inherited files and exact new package copies; 13 focused Python tests,
25 frontend tests, TypeScript/production compilation and browser review flows.
Integration evidence, reproduction inputs and browser observations are retained
under `archive/pdf/shared/evidence/reader-integration-2026-10-22/`.
The generated intermediate `stages/` copy was removed during the owner's
2026-10-28 cleanup. New intermediate exports default to
`work/reading-room/volunteer-stages/` and are disposable.
This is a local review build. Human proofreading, source byte/spacing claims,
historical execution and independent backup recovery remain unverified. Deployment
is a separate task; see [the hosting guide](DEPLOY-READING-ROOM.md).

The following October release notes are historical.

## Unified volunteer reading room — October 19, 2026

The current combined release is `dist/reading-room/`. It includes all nine
completed PDF issues through October 1984 and the CD1/CD2/CD3 collection.
For hosting through a secret share URL, see
[Deploy to Cloudflare R2 and Workers](DEPLOY-READING-ROOM.md).

| PDF issue | Article records |
| --- | ---: |
| 1983-11 | 35 |
| 1984-02 | 37 |
| 1984-03 | 38 |
| 1984-05 | 36 |
| 1984-06 | 38 |
| 1984-07 | 36 |
| 1984-08 | 37 |
| 1984-09 | 37 |
| 1984-10 | 35 |
| PDF total | 329 |
| CD1 / CD2 / CD3 total | 3,386 |

There are **3,715 article records**, 3,707 text downloads and 3,423 code listings
across 152 navigation records. Empty library TOCs and native CD date groups keep
their original identities; these are not 152 distinct printed issues. Known partial
and unavailable states remain visible. This integration adds no human acceptance.

```sh
python3 -m http.server 4189 --bind 127.0.0.1 --directory dist/reading-room
```

Open <http://127.0.0.1:4189/#/review?issue=maso-1984-10> for October's volunteer
queue, or <http://127.0.0.1:4189/#/issues/maso-1984-10> for its contents.
The shelf is at `#/`. Queue filters persist in the URL; lists load 60 entries
at a time. PDF articles retain scan comparisons, original OCR, code, figures and
correction evidence; CD articles retain text, code and original attachments.

Open **검토 메모** above an article or scan region. Name is optional; choose
**검토 중**, **수정 제안**, or **대조 완료**, and describe the location, current
text, proposed correction and evidence. Notes autosave in this browser's local
storage. Blocked/full storage gives feedback; an individual memo can still be
exported. Regional notes stay with their region and do not mark a whole article
checked. Current-text correction proposals take priority in the queue.

**내 검토 기록 내려받기** exports saved notes as UTF-8 JSON for delivery to the
coordinator through your usual channel. There is no submission server, shared
queue, account, assignment or automatic official approval. Notes belong to this
browser and origin, including port: export before moving hosts or clearing storage.
The app does not import notes. Text/package fingerprints identify stale notes;
old-text notes do not count toward current personal progress.

### Reproduce and validate

The October export uses the preserved September reader at
`archive/releases/reading-room-2026-10-16-september/data/` and integration ledger
`archive/pdf/1984-10/evidence/reader-integration-2026-10-19/export-ledger.json`.
All 35 inputs come from October's standalone package. No canonical title mappings
were required. All 5,218 original package files copy exactly. All 124,113 inherited
files outside the catalog/search/manifest and October issue/media indexes remain
unchanged. The original October closeout, OCR and corrections are preserved.
August's four hash-pinned validation adapters remain required by the checker.

Use a fresh output consistently:

```sh
make export-volunteer-reading-room VOLUNTEER_OUTPUT=dist/reading-room-volunteer-rebuild
make check-volunteer-reading-room VOLUNTEER_OUTPUT=dist/reading-room-volunteer-rebuild
make build-volunteer-reading-room VOLUNTEER_OUTPUT=dist/reading-room-volunteer-rebuild
make preview-volunteer-reading-room VOLUNTEER_OUTPUT=dist/reading-room-volunteer-rebuild VOLUNTEER_PORT=4190
```

The verified snapshot is `archive/releases/reading-room-2026-10-19-october/`, with
its sibling SHA-256 receipt. `make restore-volunteer-reading-room` selects it by
default and refuses an existing output. Set `VOLUNTEER_OUTPUT=dist/recovered-reader`
to restore alongside the current build. The September release and previous local
reader at `dist/reading-room-before-october-2026-10-19/` remain preserved.
To reproduce September, use its saved August base and integration ledger recorded
under `archive/pdf/1984-09/evidence/reader-integration-2026-10-16/`; select its
saved release with `VOLUNTEER_RELEASE=reading-room-2026-10-16-september`.

`VOLUNTEER_BASE` defaults to `./`: serve the entire output directory with an
ordinary static HTTP server, at its root or inside a subdirectory. Data/assets
resolve relative to `index.html`; hash navigation needs no rewrite or SPA fallback.
`make preview-volunteer-reading-room` is optional. For an intentional absolute
base, the static host must serve the output at that URL prefix.

October's 41 TOC entries resolve to 35 readable, sample-reviewed articles and six
non-owning headings. Human proofreading, news/classified body transcription,
source bytes and historical execution remain unverified. The restoration's batch
35 preflight timing exception remains in its original records.

Browser review caught and corrected an author-display bug: correspondent bylines
in an article without a canonical author now stay beside their questions, rather
than using the first correspondent as the author and hiding the others. Canonical
authors still retain their printed role when a matching byline is available.
Article records, original text and source packages are unchanged.

The full data checker, prior-file preservation checks, nine focused Python tests,
25 frontend tests, TypeScript and production compilation pass. Browser checks
cover October's contents, Q&A correspondents, original scan/corrected-text review,
actual text/code/image downloads, the volunteer queue and mobile layout.
Evidence, implementation pins and logs are preserved under
`archive/pdf/1984-10/evidence/reader-integration-2026-10-19/`.
Data manifest SHA-256: `d22f323dfd07d258158af0d50db863266dcce0652da2a2328827c5988f5f6d0f`.

The reader is prepared locally; this update did not deploy it.

The historical previews below describe earlier datasets and remain intact.

## Complete July routed-OCR review preview

The [July review preview](http://127.0.0.1:4188/archive/#/issues/maso-1984-07)
contains all **36 articles across 225 source pages**, including complete code
listings, the 19-page industry history and advertising index. All 42 contents
entries are accounted for: 36 readable articles and six group headings. Every
article remains pending human acceptance.

Choose **원문과 나란히 검토하기 →**, then **쪽 / 영역** to compare a corrected
region with its scan. Original OCR, correction notes and uncertainties remain
available. Copy a region URL when reporting a correction. This is a read-only
preview; opening an article does not approve it.

The fresh output is `dist/reading-room-routed-july-complete`, staged with
`tools.reading_room.scan_issue` from `dist/reading-room-qwen-june-complete/data`
and `archive/pdf/1984-07/restoration/12-1984-07-comparison/whole-issue-ledger.json`.
It preserves all 184 earlier scan articles and the CD collection, for 220 scan
articles total. The data manifest SHA-256 is
`b5b05a2968da1bc75b6c88622d284d55a7bd49b4e3ffce2d295d4e341c05357c`.

```sh
cd web
READING_ROOM_OUTPUT=dist/reading-room-routed-july-complete READING_ROOM_BASE=/archive/ npm run preview -- --port 4188 --strictPort
```

Full dataset integrity, prior-file preservation, TOC accounting and production
build passed. All 19 frontend tests and seven metric tests passed. Browser checks
covered the 36-article contents page, code article, region navigation, original
OCR disclosure, loaded scans, mobile layout without page overflow, and the final
region of the assembled history. No browser errors were observed in the resumed
review session. Private results and screenshots remain ignored by Git.

See [July accounting](ocr-experiments/ocr-july-accounting.json), [progress](ocr-experiments/ocr-july-progress.json)
and the [OCR decision report](OCR-JULY-DECISION.md). June's separate preview remains
unchanged. Human review, uncertain glyph resolution and code execution validation
remain distinct from this completed restoration-and-preview delivery.

## Complete June Qwen review preview

The [complete private June reader](http://127.0.0.1:4187/archive/#/issues/maso-1984-06)
contains all 38 article bodies across 216 source pages, including the complete
23-page computer-industry history, contest appendix and advertisement index.
All 45 contents entries are accounted for: 38 articles and seven group headings.
Human acceptance remains pending for every article. Refresh an already-open
browser tab to load the complete collection.

Choose **원문과 나란히 검토하기 →** from an article. **쪽 / 영역** and the
previous/next links move between scans. The view shows corrected text beside the
source, with zoom, correction notes, uncertainties and expandable original OCR.
On mobile, the scan sits above the text. Article tables retain empty cells and
scroll horizontally. Copy a region's URL when reporting a correction. The preview
is read-only; browsing does not save an approval or edit.

Graphic-character placeholders in the rebellion game, faint punctuation and
printed technical errors remain flagged. Readable does not mean character-perfect
or executable. The packages retain 325 explicit unresolved-text flags; that is a
review aid, not an exhaustive count of errors.

To restart the complete build:

```sh
cd web
READING_ROOM_OUTPUT=dist/reading-room-qwen-june-complete READING_ROOM_BASE=/archive/ npm run preview -- --port 4187 --strictPort
```

The final staging uses `tools.reading_room.scan_issue` with the private
`archive/pdf/1984-06/restoration/12-1984-06-qwen/whole-issue-ledger.json`, starting from
`dist/reading-room-restored/data` in a fresh output. The checked result is
`archive/pdf/1984-06/restoration/12-1984-06-qwen/reader-complete-result.json`.
Complete data manifest SHA-256:
`551f16c995adf82bbd366e69167e022bf3363b98199e60e60439e3788fef8b7a`.
Use a fresh output for any further staging; each package and ledger is pinned.

This preview preserves the previous 146 scan articles and CD collection. Earlier
June preview directories and the one-article phoneme preview at port4186 remain
unchanged. Data and screenshots remain ignored by Git. [Progress](ocr-experiments/ocr-june-progress.json)
and [whole-issue accounting](ocr-experiments/ocr-june-accounting.json) record package pins and
validation. Full dataset integrity, prior-file preservation, complete TOC
accounting and the production build passed. Browser checks cover the 38-article
issue page, assembled history, appendix tables and source/correction views with
human-pending notices and retained source ambiguities. No frontend code changed.

## Review completed PDF issues

`dist/reading-room-restored/` combines the original CD collection with all
four completed PDF issues: November 1983 (35 articles), February 1984 (37),
March 1984 (38) and May 1984 (36). The 146 scan-derived articles retain their
original text, code, figures, region evidence and independent review states.
March's word-processor article is partial because source pages 250–251 are
absent. The other 145 scan-derived articles are readable; all are sample-reviewed.

```sh
cd web
READING_ROOM_OUTPUT=dist/reading-room-restored READING_ROOM_BASE=/archive/ npm run preview -- --port 4184 --strictPort
```

Open `http://127.0.0.1:4184/archive/`. Issue routes are
`#/issues/maso-1983-11`, `#/issues/maso-1984-02`, `#/issues/maso-1984-03` and
`#/issues/maso-1984-05`. Select an article from its TOC or reading list. Each
article provides text/listing downloads and links to its original scan regions.
“복원 기록” opens the preserved JSON record; data-only restorations do not
require or advertise a separate HTML preview.

To reproduce from the existing validated February reader and completed ledgers,
use fresh output directories (the exporter refuses existing data outputs):

```sh
PYTHONPATH=.:src python3 -m tools.reading_room.scan_issue --base dist/reading-room-pdf-february/data --ledger archive/pdf/1984-03/restoration/12-1984-03/issue-progress.json --output dist/reading-room-restored-march/data
PYTHONPATH=.:src python3 -m tools.reading_room.scan_issue --base dist/reading-room-restored-march/data --ledger archive/pdf/1984-05/restoration/12-1984-05/issue-progress.json --output dist/reading-room-restored/data
cd web
READING_ROOM_OUTPUT=dist/reading-room-restored READING_ROOM_BASE=/archive/ npm run build
```

The exporter validates both complete datasets and preserves existing CD and
previously staged issue bytes. Source packages, restoration ledgers and the older
reader builds remain unchanged. These generated reader assets are private and
ignored by Git. June's separate ongoing trial is described above.

## CD baseline

The static reading room combines the completed **CD1, CD2 and CD3** references.
It contains **3,378 readable texts from 3,386 candidates**, with browsing,
metadata search, figures, source downloads and explicit review states.
CD text is a secondary transcription pending comparison with paper magazines.

| Source | Issue/date groups | Candidates | Readable texts | UTF-8 listings |
| --- | ---: | ---: | ---: | ---: |
| CD1 | 122 library issues | 1,088 | 1,080 | 3,125 |
| CD2 | 12 native date groups | 1,330 | 1,330 | 87 |
| CD3 | 18 native groups | 968 | 968 | 0 (code stays in article text) |
| Combined | 152 | 3,386 | 3,378 | 3,212 |

The 5,299 library TOC entries still cover 1983-11–1993-12. CD2/CD3 groups have
no invented TOC links. CD3 includes anomalous 1994/1996 labels and an undated
group; overlapping labels remain separate by disc. These 152 navigation groups
are not a claim of 152 distinct printed issues.

## Build the local archive

From the repository root, with the private `archive/cd1/reference/`,
`archive/cd2/reference/`, `archive/cd3/reference/`, `archive/toc/current/`, and CD1 reviewed
issue packages present:

```sh
cd web && npm ci && cd ..
make export-reading-room
make check-reading-room
make build-reading-room
cd web && npm run preview
```

Open the local preview address shown by Vite. The complete static site is in
`dist/reading-room-cd/`: `index.html`, hashed frontend assets and the prebuilt
`data/` tree. It needs ordinary static file hosting, with no application server
or API. A direct `file://` browser opening is not supported by the SPA because
browsers restrict local JSON fetches. The older
`archive/cd1/reference/index.html` remains the direct-file reader.

The export refuses a TOC snapshot that does not match the completed reference's
input hashes, and verifies CD2/CD3 file inventories and hashes before copying.
It builds and checks a staging tree before replacing reading-room data, so
missing or changed inputs leave the previous data usable. It does not change
the references, extraction records or publisher sources.
The generated reader data and source assets stay under ignored `dist/` and
must be handled as private content. A checkout without those folders can still
build and test the synthetic demo:

```sh
cd web && npm ci && cd ..
make demo-reading-room
cd web && READING_ROOM_OUTPUT=dist/reading-room-demo npm run preview
```

The demo deliberately uses invented article titles, code and a simple SVG. Its
prepared, recovered, gap, blocked and unmatched cases exercise the same reader.
It lives under `dist/reading-room-demo/`, separate from the real archive.

For development, run `npm run dev` in `web/` after exporting data. Vite serves
the selected build data through its local development middleware. Set
`READING_ROOM_OUTPUT=dist/reading-room-demo` to develop against the demo.

## Add or replace cover images

Put donated JPEGs in the private `covers/` directory as **`YYMM.jpg`**:

```text
covers/8311.jpg  → November 1983
covers/9001.jpg  → January 1990
covers/9509.jpg  → September 1995
```

`YY` means `19YY`; months must be 01–12. Exports select donated images first,
then verified front-cover candidates from `archive/pdf/shared/restoration/covers/`,
then the existing placeholder. PDF eligibility requires the pinned review,
visible date, and candidate hash; `masoYYMM.*` filenames alone are ignored.
PDF preparation and visual review remain a separate workflow. A corrupt donation
fails the export instead of silently selecting a PDF image. Missing source
folders are supported. June 1991 currently has neither source.

Every selected image is decoded and re-encoded as an RGB JPEG at quality 80,
within 480 × 640 pixels, preserving proportions without cropping or upscaling.
EXIF orientation is applied, embedded color profiles are converted to sRGB,
and source metadata is stripped. Donated originals stay unchanged and must
never be committed or served. Private manifests and rebuildable thumbnails
live under ignored `archive/covers/derivatives/`; only derivatives are copied into
`dist/reading-room-cd/data/covers/`. Content-sensitive filenames change when source
bytes or transform settings change.

After adding, replacing or removing a donation:

```sh
make prepare-cover-thumbnails  # Optional: export also prepares all supplied dates.
make export-reading-room
make check-reading-room
make build-reading-room
```

Preparation validates a staged derivative set before replacing the previous one.
CD1 and aggregate exports likewise validate staged readers before replacement.
An export refresh clears obsolete cover assignments and removes stale assets;
a frontend build alone does not refresh data. Dates outside the catalog are
prepared but do not create issues. `coverInputs` describes only public derivatives;
`counts.covers` counts assigned navigation groups and `counts.coverAssets` counts
unique images. Failed image loads retain the placeholder.

Custom export paths use `READING_ROOM_ARGS`, for example
`make export-reading-room READING_ROOM_ARGS="--covers /path/to/covers"`.
Use `--pdf-cover-checkpoint` and `--cover-thumbnails` for alternative private
checkpoint/cache directories. An absent checkpoint disables PDF fallback.
The preparation command uses `COVER_ARGS` and calls its cache option `--thumbnails`.
The synthetic demo never consumes private sources.

Scan staging accepts `--covers` to refresh baseline covers using this same
priority and validation. With no cover refresh requested, it preserves the
baseline, including legacy covers; that copy is not a completed cover migration.
The checker enforces derivative rules for `coverPolicy: thumbnail-v1` outputs;
`--require-thumbnails` additionally rejects unmigrated baselines. Baseline integrity
checks remain available without that option.

After reader checks and browser inspection pass, retire paired legacy JPEGs:

```sh
make cleanup-legacy-covers                    # Writes archive/covers/evidence/cover-cleanup.json; no deletion.
make cleanup-legacy-covers COVER_ARGS=--apply  # Applies the existing report after revalidation.
```

Cleanup requires exact `masoYYMM.jpg` → `YYMM.jpg` pairing, current source and
thumbnail hashes, and a validated reader using the donation for matching dates.
A date outside the reader catalog may use its validated prepared thumbnail.
Changed files or validation evidence invalidate the report. Reapplying the same
report is safe; completed deletions are logged in ignored
`archive/covers/evidence/cover-cleanup.<report-hash>.applied.json`. Unpaired legacy JPEGs, legacy
`.png`, `.jpeg` and `.webp` variants, donated originals, PDF candidates and review records are
preserved. Ordinary preparation, export and checking never delete source files.

For CD2/CD3, matching uses the group's displayed year/month. The same date cover
can illustrate multiple distinct native groups; it does not verify their printed
issue identity or create TOC associations. Undated groups stay without a cover.

## Deployment base and routes

The default build assumes the site is served from `/`. For a nested directory,
set the same base while building and serving, for example:

```sh
cd web
READING_ROOM_BASE=/archive/ npm run build
```

Deploy the **contents** of `dist/reading-room-cd/` at `/archive/` (or choose a
different `READING_ROOM_OUTPUT` directory). The data URL is resolved against
that base. Hash routes (`#/issues/...`, `#/articles/...`) work on static hosts
without a route rewrite. Downloads and images use package-relative data URLs.
Opening an article fetches its issue and article documents; it does not fetch
other article bodies. Search loads its metadata index only when opened.

The app uses the default neutral shadcn/ui palette, including its button
component, with a System/Light/Dark control. System is the initial setting;
an explicit choice persists in local storage. The header is fixed; TOC and
context panels adapt to mobile. Keyboard users can skip to the main content.

## Data and known limits

The aggregate uses static data version 2. The reader also accepts version 1
CD1/demo documents, preserving existing CD1 URLs. CD2/CD3 article IDs are
disc-qualified (for example `cd3:article:topic-0037`), documents use names such
as `articles/cd3-topic-0037.json`, and native groups use `cd3-9501`. Explicit
paths locate media and source blocks without imposing CD1's folder layout.
The manifest pins all three input manifests and inventories every output file,
including the complete copied CD2/CD3 references under `data/source/`.

A separate [version 3 scan pilot](READING-ROOM-STATIC-V3.md) is staged under
`dist/reading-room-pdf-pilot/data`, retaining the complete CD baseline. The
loader accepts version 3. The scan-specific UI described in
[PDF restoration](PDF-RESTORATION.md) passes desktop/mobile checks in
`dist/reading-room-pdf-ui/`, including scan evidence, review states and extracted
covers. The production aggregate above remains unchanged.

CD2 retains 220 success and 1,110 partial outcomes; CD3 retains 792 success and
176 partial outcomes. Partial status can mean text, media, attachment or metadata
uncertainty. It does not imply the body is missing. The adapter preserves
paragraph termination, whitespace, emphasis and source figure markers. CD3
blanket underlining comes from a [HELPDECO font-decoding bug](CD3-HELPDECO-UNDERLINE-BUG.md)
and is suppressed in the reading display. The decoder is unpatched; its generated
flags remain in source blocks, and text/download bytes are unchanged. This
workaround also suppresses genuine CD3 underline. CD3
Click icons resolve to their recovered figure targets; missing originals have
an unavailable state without a broken download link. Native source links open
the portable references for sidebars, author biographies and related topics.
The bookshelf also links the full references, supplemental and unassigned-media
shelves. These auxiliary topics remain outside the article/search counts.

The combined media index has 9,990 group/resource records: 6,783 from CD1,
2,139 from CD2, and 1,068 from CD3 (1,039 copied media records plus 29 explicit
missing-source records). This is not a distinct-image count. CD2/CD3 contribute
1,758 and 79 original attachment links respectively. Original bytes, including
CAB/source files, stay unchanged. The reference-only data tree contains 44,672
inventoried files and approximately 3.43 GB before its root manifest and covers.
The cover contribution depends on the supplied dates; inspect the current manifest
for exact file and cover counts.

For the earlier CD1-only export, run
`PYTHONPATH=src python3 -m tools.reading_room.export --output dist/reading-room-cd1/data`.
The default `make export-reading-room` aggregates all discs; custom paths can
be passed with `READING_ROOM_ARGS`. The historical strict package schema is
unchanged.

For CD1, the adapter projects the existing `catalog.json`, per-article `reference.json`,
text/listing files and media from `archive/cd1/reference/`. It reads the pinned TOC
snapshot or an explicitly validated owner correction migration, plus reviewed
links from existing issue packages. The adapter replays migration decisions and
preserves historical article records; it does not rewrite their source hashes.
Issue TOCs and CD article lists remain separate; an unmatched TOC entry does not
imply absent CD content.
Article IDs, paragraph order, literal runs, code whitespace, gap markers and
download bytes are retained. Source/reference records remain available through
article links. Media has separate issue/resource identities and original links.

The CD1 portion contains 5,299 TOC entries, 3,125 listing downloads and
6,783 issue-specific media records. Those media records represent 6,090 distinct
referenced images: 4,979 viewable derivatives and 1,111 deferred originals.
Eight candidate articles still have unresolved boundaries; 33 other references
have localized marked text gaps. Optional owner-supplied covers are supported;
issues without one show a plain placeholder. Search covers metadata, not full article text.
The aside shows more articles from the same issue and source links; it does not
claim editorial recommendations. The reader does not perform OCR, article
correction, new extraction or paper verification.

## Checks

Donated TOC scans use the separate [TOC image workflow](TOC-RESTORATION.md).
Canonical issues show ordered reduced images; scans outside the catalog appear
in a date-labeled gallery. OCR comparison remains private and never replaces
catalog text. The new export options are `--tocs`, `--toc-images`, and
`--toc-reviews`; missing donation directories and older datasets remain supported.

```sh
make test-reading-room
make check-reading-room
```

The focused target runs Python adapter tests, Vitest and a TypeScript/production
build. `check-reading-room` independently verifies the complete generated file
inventory, hashes, counts and TOC/article links. Browser checks use the
[Playwright CLI skill](https://playwright.dev/) against Vite preview to inspect
real issue/article/media/search flows, mobile layout and the static build.

The real build is large because it ships original and converted media files;
the browser loads only selected documents and images. Do not deploy or publish
the private content without a separate decision about access and rights.

## Build cleanup — October 14, 2026

Twenty obsolete preview/test directories were retired, reclaiming about **108 GiB**.
`build/` decreased from approximately 251 GiB to **143 GiB**. The removed groups
were nine incremental June previews (the completed June reader remains), the
repeated PDF pilot, three TOC validation readers, three cover-reader trials,
three demo/nested builds, and the fallback cover-thumbnail cache.

The current volunteer reader, July rebuild baseline, completed issue readers,
CD references, canonical TOCs, prepared CD packages, and PDF restoration outputs
remain in place. Other historical outputs with unresolved dependencies were
kept. This was a conservative cleanup, not a claim that every remaining build
is necessary to serve the site.

The private cleanup record is `archive/migrations/build-cleanup/2026-10-14/report.json`.
It lists every removed directory, byte totals, retained-file hashes and snapshot
hashes. All 886,430 removed regular files were hashed; unique bytes were copied
and checked, and identical retained copies were verified before deletion.
Compressed inventories preserve file locations, modes, timestamps and symlinks.
The archive (unique files plus indexes and logs) occupies about **246 MiB**.

To restore one historical preview at its original path:

```sh
python3 -m tools.storage_layout restore-retired reading-room-qwen-june-through-car
```

Restoration refuses an existing destination or changed source bytes. It requires
free space for the full restored copy. Historical staging scripts or old preview
URLs that refer to removed directories require restoration first. The synthetic
demo can instead be regenerated with `make demo-reading-room`.

**The compact archive is not an independent backup.** Duplicate bytes are read
from retained `reading-room`, `reading-room-pdf-pilot`,
`reading-room-qwen-june-complete`, `reading-room-routed-july-complete`, and
`reading-room-volunteer` data trees; exact source paths are in the inventories.
Keep those files unchanged along with the cleanup archive if exact historical
restoration is required. Both the archive and generated readers are Git-ignored.

Post-cleanup validation passed: the complete volunteer reader still has all
3,643 article records; the July baseline passes its full integrity check; all
37 August input packages validate; and eight retained manifests are unchanged.
Four cleanup tests covered lossless file/symlink restoration and rejection of
changed candidates, restore sources, and snapshot inventories. The logs and
validation records are beside the cleanup report.
