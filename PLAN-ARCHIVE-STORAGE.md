# Unified archive storage for scanned and PDF volumes

**The primary goal is one archive storage contract for scans and PDFs.**
A volume has one ordered set of full reference page images. A scan donation
supplies page JPEGs. PDF intake produces full, unmasked PNGs using recorded
render settings. From that point, the source type should make no difference
to how a volunteer locates a page, rebuilds an article, or verifies the
accepted volume. Disk savings measure one benefit of that design.

For both collections, store the recipe for each crop, resize, mask or contact
sheet that the accepted restoration needs. Generate the image on demand
under `work/`. Historical review can use the same recipes. Keep original
review observations, including captures that document a past reader state.
Separately donated covers and inserts can be original source images in
their own right.

### Durable storage and recovery

`archive/` holds the preservation output for CD, PDF and scan restorations.
This plan defines the storage contract for PDFs and scans. A unified contract
for CD restoration is a separate planning task.
For PDFs and scans, apply the same test to every file, including JSON and text. If the project's
tools can generate its contents from the other archived records, with the
donor media unavailable and without repeating restoration work, generate it
under `work/`. Preserve what that generation needs, including source
identities, reference pages, OCR observations, transcriptions, corrections,
and any human decisions encoded in a recipe.

`archive/` preserves the accepted restoration, including its reference
pages, original OCR observations, corrections, review decisions and recipes.
`work/` holds generated crops, caches and materialized packages. With many
volumes materialized, their combined footprint can approach the old archive
size. The measured savings below apply to the dated PDF archive directories.
Working space varies with what has been generated and kept.

An empty `work/` is a supported starting point. Rebuild the accepted volume
from the archive using the project's tools and catalog. If `archive/` is
lost, recover it from a verified backup. If only the donor originals survive,
the volume needs restoration again. The originals can supply page images,
but the previous corrections and review decisions require a surviving record.

### When a volume's migration is complete

The storage contract above governs the finished archive. The migration
procedures in this document apply only during conversion. For each volume,
check both conditions before declaring migration complete.

1. Inventory all files in the volume and its shared dependencies. Identify
   the source evidence or restoration decision each permanent file preserves.
   Verify that generated files can be recreated from those inputs and retire
   their archive copies. This includes page variants, ZIP member worksheets
   and materialized packages.
2. Starting from the selected volume descriptor and an empty work directory,
   rebuild and verify the accepted package through the shared storage
   contract with migration-only directories unavailable. Check the article
   readings, TOC ownership, review decisions and recorded gaps against the
   accepted revision.

Preserve unique observations and original review evidence at documented
archive paths. The owner approved retirement of superseded checkpoint views
after verifying both the accepted restoration and the surviving review
evidence. Exact replay is required for the selected package. A superseded
view can move to disposable work even when its original pixels cannot be
regenerated. Record that decision against the historical file identity.
Generate migration worksheets under `work/`.

For a PDF or scan restoration pilot, preserve the pilot as a named historical
revision. Connect its original article identity, manifest, OCR observations,
corrections, review findings and unresolved readings to the surviving records.
The November 1983 PDF pilot for article 0012, 숨겨진 미로, records uncertainty
about code lines 550 and 560. The November 1984 scan editorial on printed
page 17 has an R01 review and an independent 29-file rebuild result. Those
records explain what reviewers could establish at the time. When a pilot
fed the accepted volume, verify the selected article from an empty work
directory and check that the pilot's evidence can still be located before
retiring repeated exports or generated crops.

For example, `zip-members.json` listed each retired article ZIP and its
members so the migration could check them against the loose files. The
volume's historical container inventory and the article's original manifest
already record the information needed to reproduce the worksheet. All 784
PDF and 72 scan worksheets matched their regenerated copies byte for byte.
The 72 scan catalog reports cite the paths used at cutover. Their recorded
sizes and SHA-256 hashes can be checked against the regenerated files.

This command regenerates the worksheet for article 0001 of the July 1995 PDF volume.

```sh
PYTHONPATH=.:src python3 -m tools.pdf_restore.legacy_zip_receipts pdf 1995-07 0001
```

The command prints the file it writes under `work/`. Use `scans` for a
migrated scan volume. Omit the article number to regenerate the whole
volume's worksheets.

### November 26 live archive storage audit

The working tree at `19cef637` held **132.29 GiB** under `archive/`.
Regular files accounted for 131.65 GiB of allocated blocks and 128.52 GiB
of logical contents. Directories and symlinks accounted for the remaining
0.65 GiB. Across 1,251,664 regular-file paths, 1,249,643 distinct inodes
held the data.

| Archive area | Allocated regular-file GiB | Extra GiB in identical files within the area |
| --- | ---: | ---: |
| PDF, including shared dependencies | 54.49 | 7.40 |
| Scans, including covers and inserts | 54.45 | 2.75 |
| CD1 | 15.26 | 6.09 |
| TOC | 3.40 | 0.15 |
| CD3 | 1.53 | 0.53 |
| CD2 | 0.98 | 0.13 |
| All other top-level areas combined | 1.52 | 0.21 |

The census used `lstat` without following symlinks, counted each device/inode
once, and used 512-byte `st_blocks` units. It hashed all 1,213,292 inodes
whose file length occurred more than once, with SHA-256 and no minimum size.
Keeping one copy per digest accounts for **17.37 GiB** of extra allocated
blocks across 228,936 groups, including 0.11 GiB of additional overlap
between areas. Extra copies contain 15.67 GiB of logical data. These figures
measure whole-file equality. Retiring a path also requires preserving its
historical identity and resolving its consumers.

**Reference pages and selections.** All 6,615 ordered PDF PNGs matched their
current page maps by length and SHA-256. All 21 maps, recipes and independent
rebuild receipts matched their pins. The dated PDF directories now use
**52.63 GiB** of allocated regular-file space on the same basis as the
103.88 GiB first-cutover measurement below. PDF pages account for 20.03 GiB.
Across 24 scan intakes, all 6,070 source JPEGs matched their manifests,
including 96 cover faces and 12 extras. The only additional PNGs in these
two collections were the 11 PDF and 19 scan review captures. Both collections
had zero loose ZIP files. All 23 selected scan recipes, selections, closeouts
and materialized volume manifests matched their catalog hashes. February
1984 is the additional scan intake. Full package rebuild results come from
the [November 26 cold reader build](metadata/catalog/reading-room-volunteer-2026-11-26-local.json).

**Where to recover archive space.**

1. **PDF corrections are the largest exact-copy class.** Groups containing
   a `corrections.json` account for **4.54 GiB** of the PDF overlap. For
   example, the March 1985 article 0002 and its batch-36 rebuild carry the
   same 89,962,108-byte correction record. The January 1988 article 0002
   and its batch-54 rebuild have 115,110,324-byte records with different
   segment-manifest pins. Preserve both revisions in that case. Match by
   digest and retain the original paths used by accepted and negative checks.
2. **March and November 1984 scan history still carries repeated metadata.**
   Their `evidence/storage-migration/` trees occupy 2.58 GiB including directory
   blocks. Within them, 31,204 file inodes totaling **1.70 GiB** match a file
   elsewhere under `archive/scans/`. The historical image and ZIP worksheet
   resolvers still read the migration inventories and bindings. Qualify a
   replacement for those lookups before retiring duplicate payloads.
3. **The TOC has a separate source dependency.** Its 240 main OCR input PNGs
   occupy 2.93 GiB. For 29, a donated TOC JPEG matched an archived scan page.
   Reapplying the saved image settings to those archived JPEGs reproduced
   all 29 PNGs byte for byte (0.56 GiB) without running OCR. The other 211
   originals, totaling 0.89 GiB, had no byte-identical loose file in the
   archive. Bind or preserve their source images and verify replay before
   counting further savings. Keep the OCR outputs and human reviews.

**Consistency gaps.** `make check-storage` fails. Of its 1,206 mapped
destinations, 683 exist, seven point to absent disposable outputs, and 516
point to absent PDF archive paths. All 515 dated paths occur in their
historical file inventories. The remaining path is the shared batch cache
now generated under `work/`. The checker needs to verify recorded
dispositions and current replacements while continuing to flag missing
preservation inputs. [Move map](metadata/storage-layout.json) ·
[Layout checker](tools/storage_layout.py)

The plan identifies `reference/storage.json` as the common selection entry.
All 21 PDFs and two selected scans provide it. The scan catalog selects
20 other volumes through `packages/issue/` and December 1983 through
`packages/issue-r18/`. Also, 22 of 24 scan intake READMEs still send
volunteers to absent local contact sheets. Point those guides to the intake
view generator and give both collections a common selection lookup.
[Scan selections](metadata/catalog/reading-room-jpeg-volumes.json) ·
[Intake view generator](tools/pdf_restore/intake_views.py)

**Working space and publication.** Measured separately, `work/` used
90.15 GiB and `dist/` used 128.96 GiB. A single inode-aware measurement
of `archive/ work/ dist/` totaled **223.17 GiB**. The reader shared
4,871 archived scan files (38.73 GiB) by hard link. In-place edits through
those reader paths would modify the masters. The 815 scan `raw-ocr.zip`
files in the reader represent 23.35 GiB of allocated file space and also
appear in the working exports. They remain a publication-cutover item.
The cold reader build also used the separate `covers/` and `tocs/` donor
directories for its galleries. This audit checked local files and hashes.
It did not repeat the cold build or verify a remote deployment or backup.

After this census the November 26 cleanup removed the top-level reader QA tree,
its obsolete preview scripts and the dated deployment runs. The existing share
token and credentials moved outside the archive. [Reader QA cleanup](docs/STORAGE.md#retirement-of-sample-reader-qa--2026-11-26) ·
[Deployment state](docs/STORAGE.md#reading-room-deployment-outputs)

### November 25–26 migration and verification

All 21 restored PDF volumes, November 1983 through July 1995, rebuilt from
their selected descriptors into empty working directories with migration
evidence, donor files and existing work caches unavailable. The resulting 784
articles and 21 native volume manifest hashes matched the accepted revisions.
The article checker uses the accepted native manifest digest. The descriptor
lists generated crop files in `generated_regions`. The original
metadata remains available for a historical comparison. All 143,604 retired
metadata files and all 784 PDF ZIP worksheets were reproduced and compared.

The accepted article and segment packages also regenerate 4,273 native
documents from their article records. These include plain text, listings,
previews, stylesheets and current manifests. Seven embedded December 1984
inventories document an earlier revision and retain those original checksums.
Another 243,793 duplicate files from checkpoint exports were verified and
moved to working storage. Unique earlier observations remain reachable by
their original path through `tools.pdf_restore.legacy_revision --volume-path`.

The 755 formerly stored article crop files in November 1983, February 1984,
May 1984 and December 1984 now regenerate byte for byte. They use the PDF's
original sampling behavior at several scales. That technique also recovers
historical cover candidates, lookup views and OCR comparison inputs. Where
the previous reference had lost samples, the archived PNG now preserves the
full source raster. All 107 former reference PNGs were rebuilt byte for byte.
Each affected entry in
`restoration/reference-pages.json` records its former hash, dimensions and
render scale. The renderer reproduces that earlier PNG exactly from the
new page before applying the historical crop. The current page map is the
authority for active hashes. The cutover tables below record the earlier state.

The shared regional OCR cache moved to `work/cache/pdf-batch/`. The dated
restoration records keep the original observations, timing, settings and
source bindings needed to reconstruct all 7,302 entries. Rebuilding them
uses the saved results and requires no OCR or editorial pass.

The 21 accepted PDF volume manifests, 21 cover thumbnails and 42 other
volume illustrations are generated under `work/`. The combined volunteer
reader export verified all 784 PDF articles alongside 3,386 CD articles.
All 23 selected scan-volume packages reproduced their accepted manifests.

The dated PDF volumes preserve historical file and container identities in
`evidence/revision-history/`. To regenerate the former image index, inventory
manifest, release worksheet and volunteer selection in a working directory,
run the following command.

```sh
PYTHONPATH=.:src python3 -m tools.pdf_restore.cutover_records 1995-07
```

All 24 donated scan volumes use their archived pages, covers and inserts
to generate the intake review images. The 217 contact sheets, supplementary
review images, summaries and page lists are available under
`work/scan-restoration/YYYY-MM/intake-views/`. The April 1984 and July 1987
volumes keep hand-selected pagination geometry. The other 22 generate the
pagination crop list from their manifests. To generate one volume's review
materials, run the following command from the repository root.

```sh
PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-07
```

The 21 dated PDF volumes now contain 6,615 canonical page images and 11
original browser-review screenshots. Three captures show the February 1984
review before the spacing correction, three document the September 1984
reader, and five document the October 1984 reader. Each is back at its
original cited path. The shared PDF directory holds no image copies.

The conversion retired 14,005 superseded checkpoint images across the
dated volumes and 29 historical view paths in the shared PDF checkpoints.
Their recorded identities distinguish intentional retirement from a missing
preservation input. The dated PDF volumes have no `evidence/storage-migration/`
directories. The catalog records the accepted volume hashes, reference-page
changes, and checkpoint dispositions. [Conformance inventory](metadata/catalog/pdf-restoration/storage-migration/conformance.json)

### Verified PDF cutover results

All 21 PDF volumes have a canonical page set. All 6,615 ordered PNGs were
checked against the source inventory, recorded geometry, dimensions and
encoded file hashes. All 21 compact volumes reproduced the same native
manifest in an isolated rebuild and a repeat build. They carry 784 restored
articles and 1,021 original TOC identities. All 21 passed their post-cutover
reader checks and disk reclamation.
[Reference page audit](metadata/catalog/pdf-restoration/storage-migration/reference-pages.json)

| PDF volume | Reference pages | Native articles | Exact native crop files | Allocated archive file space |
| --- | ---: | ---: | ---: | ---: |
| [November 1983](metadata/catalog/pdf-restoration/storage-migration/1983-11/storage.json) | 222 | 35 | 975 | 8.55 GiB before, 1.62 GiB after |
| [February 1984](metadata/catalog/pdf-restoration/storage-migration/1984-02/storage.json) | 242 | 37 | 1,704 | 9.74 GiB before, 1.59 GiB after |
| [March 1984](metadata/catalog/pdf-restoration/storage-migration/1984-03/storage.json) | 266 | 38 | 1,794 | 11.35 GiB before, 1.50 GiB after |
| [May 1984](metadata/catalog/pdf-restoration/storage-migration/1984-05/storage.json) | 256 | 36 | 1,484 | 10.85 GiB before, 2.08 GiB after |
| [June 1984](metadata/catalog/pdf-restoration/storage-migration/1984-06/storage.json) | 256 | 38 | 3,082 | 7.10 GiB before, 1.37 GiB after |
| [July 1984](metadata/catalog/pdf-restoration/storage-migration/1984-07/storage.json) | 264 | 36 | 4,940 | 8.96 GiB before, 1.92 GiB after |
| [August 1984](metadata/catalog/pdf-restoration/storage-migration/1984-08/storage.json) | 268 | 37 | 4,163 | 19.23 GiB before, 4.04 GiB after |
| [September 1984](metadata/catalog/pdf-restoration/storage-migration/1984-09/storage.json) | 268 | 37 | 1,235 | 7.06 GiB before, 1.61 GiB after |
| [October 1984](metadata/catalog/pdf-restoration/storage-migration/1984-10/storage.json) | 260 | 35 | 1,234 | 7.16 GiB before, 1.40 GiB after |
| [December 1984](metadata/catalog/pdf-restoration/storage-migration/1984-12/storage.json) | 260 | 30 | 1,836 | 19.45 GiB before, 5.64 GiB after |
| [February 1985](metadata/catalog/pdf-restoration/storage-migration/1985-02/storage.json) | 260 | 48 | 2,874 | 18.78 GiB before, 5.80 GiB after |
| [March 1985](metadata/catalog/pdf-restoration/storage-migration/1985-03/storage.json) | 244 | 39 | 2,743 | 21.39 GiB before, 4.83 GiB after |
| [October 1985](metadata/catalog/pdf-restoration/storage-migration/1985-10/storage.json) | 268 | 35 | 2,416 | 26.36 GiB before, 6.28 GiB after |
| [November 1985](metadata/catalog/pdf-restoration/storage-migration/1985-11/storage.json) | 266 | 39 | 2,630 | 24.95 GiB before, 4.72 GiB after |
| [January 1988](metadata/catalog/pdf-restoration/storage-migration/1988-01/storage.json) | 242 | 36 | 2,329 | 22.10 GiB before, 6.32 GiB after |
| [August 1991](metadata/catalog/pdf-restoration/storage-migration/1991-08/storage.json) | 383 | 28 | 2,460 | 19.92 GiB before, 5.57 GiB after |
| [September 1991](metadata/catalog/pdf-restoration/storage-migration/1991-09/storage.json) | 406 | 23 | 2,534 | 19.12 GiB before, 5.12 GiB after |
| [December 1992](metadata/catalog/pdf-restoration/storage-migration/1992-12/storage.json) | 446 | 32 | 3,365 | 26.64 GiB before, 7.89 GiB after |
| [March 1993](metadata/catalog/pdf-restoration/storage-migration/1993-03/storage.json) | 433 | 41 | 4,473 | 28.48 GiB before, 9.48 GiB after |
| [March 1995](metadata/catalog/pdf-restoration/storage-migration/1995-03/storage.json) | 545 | 53 | 4,510 | 24.86 GiB before, 9.04 GiB after |
| [July 1995](metadata/catalog/pdf-restoration/storage-migration/1995-07/storage.json) | 560 | 51 | 6,167 | 40.39 GiB before, 16.04 GiB after |

At cutover, allocated file space across the dated archive directories fell from
**382.42 GiB to 103.88 GiB**, a saving of **278.55 GiB (72.8%)**.
The measurement counts each regular-file inode once per volume and excludes
generated reader builds, scratch space and donor storage.

At the original cutover, image replay checked all 566,574 historical image paths by encoded
SHA-256. Page recipes reproduce 58,948 native crop files exactly. The
descriptors initially retained 755 native image inputs with their original bytes and
recorded reasons. Across the 7,779 retired ZIP paths, all 362,325 member
entries in the distinct containers matched loose evidence by hash.
[Collection audit and per-volume receipts](metadata/catalog/pdf-restoration/storage-migration/collection.json)

The combined reader rebuilt and validated all 784 PDF articles alongside
3,386 CD records. Its PDF packages contain zero OCR ZIPs. The check covered
the file inventories, article projections, links and downloads.
[Reader verification](metadata/catalog/pdf-restoration/storage-migration/reader-check.json)

The March 1984 PDF volume rebuilt independently after 19,363 historical image
and ZIP paths were retired. All 38 reader projections passed, including the
existing partial article. The image replay covered all 18,917 historical
image paths. It used crop recipes, review panel recipes and 591 distinct
retained images. The comparison included the 1,783 historical March PDF
image references used by the March scan edition.
[Native rebuild](metadata/catalog/pdf-restoration/storage-migration/1984-03/independent.json) ·
[Image replay](metadata/catalog/pdf-restoration/storage-migration/1984-03/image-replay.json) ·
[Reader and scan checks](metadata/catalog/pdf-restoration/storage-migration/1984-03/after-cutover.json)

May 1984 includes pages originally rendered at several scales. At cutover the
canonical PNG used the largest observed OCR scale for those pages. The first
conversion retained 480 historical crop files. All 480 now regenerate from
the archived pages using the recorded source raster and scale. All 36 reader projections and the independent volume
rebuild passed. [May rebuild](metadata/catalog/pdf-restoration/storage-migration/1984-05/independent.json) ·
[May reader check](metadata/catalog/pdf-restoration/storage-migration/1984-05/after-cutover.json)

To rebuild a migrated PDF volume into a fresh output under `work/`, run
`PYTHONPATH=.:src python3 -m tools.pdf_restore.pdf_volume_store rebuild YYYY-MM --output work/pdf-exports/YYYY-MM`.
The compact volume descriptor lives in `reference/storage.json`. The page
map in `restoration/reference-pages.json` records the source geometry,
render scale, canonical path and SHA-256 for every PDF page.

To recover a historical PDF image, give the resolver its original path within
the volume. For example, this restores a verified March 1984 crop.

```sh
PYTHONPATH=.:src python3 -m tools.pdf_restore.legacy_variants 1984-03 --collection pdf \
  --restore reference/articles/scan-maso-1984-03-toc-0004/ocr-page47/r01.png \
  --output work/pdf-exports/march-region.png
```

The per-volume migration command is
`PYTHONPATH=.:src python3 -m tools.pdf_restore.migrate_pdf_volume YYYY-MM`.
It resumes from the saved page map, checked article descriptors and migration
receipts. For an early volume selected through a ledger, it verifies the
ledger's article manifests before assembling its native volume. November 1983
used that path for all 35 articles. Discrepancies, retained historical images
and allocated file space are recorded in each volume's
[migration receipts](metadata/catalog/pdf-restoration/storage-migration/).

August 1984 articles 0018 and 0040 have reviewed transcription ranges tied to
historical segment manifests. The original volume validator checks those
ranges before conversion. The migrated package keeps each reading, correction
and range together with the original manifest. Its independent check compares
every file against that manifest. The permitted changes are removal of the
redundant raw OCR ZIP and its download link, and updated checksums and byte
lengths for the files affected by that removal.

Several later volumes also use closeout-specific assembly and accounting
rules. Where a closeout pins an earlier TOC or validator implementation, the
migration runs the original check with that Git revision. Its receipt records
the revision, validator hashes, original volume manifest and outcome counts.

Created 2026-11-19. The December 1983 restoration has moved beyond the
two-article pilot. The whole issue uses one archived reference page set and
reuses generated crops under `work/`. Two builds reproduced all 5,620 files
in the issue export from the same verified components. The export accounts for
every supplied scan and preserves the partial reading in article 0028.
The March and November 1984 scan volumes now rebuild from shared pages.
Both storage migrations passed the archive-wide media audit. See the
[migration log](PROGRESS-SCAN-RESTORATION.md#march-and-november-1984-shared-page-migration). See the
[December verification record](metadata/catalog/scan-restoration/1983-12-whole-issue.json).

## Purpose and scope

Each donated edition of a volume has one canonical set of reference pages.
For example, the March 1984 scan and PDF editions keep their own page order
and provenance under `archive/scans/1984-03/` and `archive/pdf/1984-03/`.
Both use the same directory layout and page-reference rules.

The storage experiment aims to prevent ongoing restoration from exhausting
available disk space. It tests how to preserve
article evidence while limiting growth from repeated packaging and rendering.
The March and November measurements below motivate the experiment. An
archive-wide inventory and peak disk-use analysis are deferred.

The December 1983 pilot used the cleaned scans and the normal restoration
workflow. Its source checkpoint and article work were independently
recoverable. Older restorations retain their existing contracts until each
volume passes migration checks.

Donated originals remain on separate source storage. Keep source hashes,
selection records, locators and extraction recipes. Native validation uses
preserved evidence. Recreating a reference page from the donation is a
separate source-recovery operation.

## Agreed image preservation model

**Donor originals → reference page images → disposable image variants**

| Layer | Definition | Storage policy |
| --- | --- | --- |
| Donor originals | Donated image files or PDFs, before restoration processing | Preserve on separate source storage; outside this optimization scope |
| Reference page images | Preserved full-page rasters from which restoration views and recognition inputs can be reproduced | Share the archived scan JPEG or canonical PDF page PNG by path and integrity hash |
| Image variants | Crops, thumbnails, navigation images, masked views and other images reproducible from reference page images and recorded operations | Generate when required by restoration; local copies are disposable and require no individual hashes |

For donated scans, the JPEGs in each issue's `pages/` directory form its
canonical reference set.
Every article, batch and revision refers to the same page by its archive path
and SHA-256. Record resize, color, orientation and mask settings in recipes.
Generate the full-page working raster and its crops during processing or
materialization. Changing the processing profile only adds a recipe. For PDF
sources, select the canonical page raster once and share it in the same way.

Cache generated crops under `work/` for reuse across restoration sessions.
Identify each cache entry by its reference page hash, crop recipe and rendering
profile version. A text correction can reuse the crop. A change to the page,
crop bounds, masks or rendering profile generates a fresh entry. An empty
cache can be rebuilt from the archive.

Keep derivative recipes in `archive/` with their reference page image identity (or ordered inputs for a composite),
coordinate frame, integer crop bounds, operation order, output dimensions,
resampling method, rotation, masks and color conversion as applicable. Preserve
the shared rendering implementation/profile. Reference page images plus these
records must suffice to generate the variants without donor storage, `work/`
or `dist/`. Recreating a reference page image from a donor original is a separate
source-recovery operation.

The archive also keeps OCR results, settings, corrections, native content and
structures, source ownership, uncertainties and review decisions. Store
annotations and their placement as archival data so annotated views can also
be regenerated. Any unique evidence not yet captured by reproducible data must
remain preserved until its migration is demonstrated. Regenerating an image
does not rerun OCR or replace an observation or a review decision.

Cache presence, cache warming and exact PNG encoding are not preservation
requirements. No per-variant hash is required at generation or display time.
During conversion, preserve the frozen inputs needed for comparison. Apply
the completion checks above to the resulting archive.

## Migration results for the March and November 1984 scan volumes

Both volumes now build their selected articles from shared pages. The independent
rebuilds checked all 38 March and 34 November articles with access to historical
packages, donor storage and previously generated components blocked. The native
volume builds also succeeded after the old package trees were removed. This
establishes feasibility for rebuilding these two restorations.

| Migrated scan volume | Canonical source images, including covers | Historical image and ZIP paths retired | Image paths awaiting conversion |
| --- | ---: | ---: | ---: |
| [March 1984](metadata/catalog/scan-restoration/storage-migration/1984-03/media-cutover.json) | 273 | 24,863 | 0 |
| [November 1984](metadata/catalog/scan-restoration/storage-migration/1984-11/media-cutover.json) | 246 | 13,101 | 0 |

Each volume has one reference set. Article crops, annotated diagrams and
comparison sheets can be generated under `work/`. The final March replay
reproduced 16 historical views byte for byte, including the operator comparison
and the command table's numbered row guides. November retains 19 original
browser screenshots as evidence of the volunteer review session.
The [migration log](PROGRESS-SCAN-RESTORATION.md#march-and-november-1984-shared-page-migration)
links the article checks, volume builds and historical image replays.

## Measured problem

The [baseline](metadata/catalog/preservation/archive-storage-baseline-2026-11-19.json)
pins the full duplicate audit and sample ZIP inspections. GiB means 2^30 bytes.

| Permanent scan archive | Logical size | Identical extra file copies, at least 1 MiB each |
| --- | ---: | ---: |
| November 1984 | 54.68 GiB | 28.26 GiB |
| March 1984 | 68.40 GiB | 33.53 GiB |

Across these two archives, 12,648 candidate files were hashed. The audit found
2,754 duplicate groups, accounting for **61.77 GiB of extra allocated space**.
It excludes smaller files and content repeated inside differently encoded
containers. This is a lower bound on redundancy, not a completed saving. It
does not estimate savings for the rest of `archive/`.

For example, an identical 127 MiB medical-article OCR ZIP occurs seven times
across checkpoint exports, a selected segment, its assembly and the final issue.
Existing compatibility symlinks are aliases, not extra payload copies.

| Selected issue export | Loose PNGs | `raw-ocr.zip` files | Complete export |
| --- | ---: | ---: | ---: |
| November 1984 scans | 3.66 GiB | 5.83 GiB | 10.03 GiB |
| March 1984 scans | 4.06 GiB | 6.45 GiB | 11.35 GiB |
| March 1984 PDF | 0.57 GiB | 1.00 GiB | 1.63 GiB |

Most ZIP space is PNG content. Source complexity and crop resolution contribute,
but package duplication multiplies those costs through every retained layer.
Do not add estimated ZIP removal savings to duplicate-file savings without
accounting for their overlap.

## What crop size buys us

Distinguish four independent choices:

| Choice | Effect on restoration | Planning rule |
| --- | --- | --- |
| More genuine source pixels | Can expose small Hangul strokes, punctuation, diagram labels, table rules and faint marks | Preserve access to useful source detail; request higher resolution when needed |
| Wider crop boundaries | Can retain complete glyphs, wraps, captions and ownership context; can also introduce unrelated columns or excessive blank space | Use the complete relevant region with suitable context and margin |
| Upscaling or viewer zoom | Can aid inspection or suit an OCR engine, without recovering missing source information | Record processing; never treat interpolation as recovered evidence |
| Larger encoded file | Can reflect color, noise, codec settings or duplicate packaging | File size alone is not a quality measure |

Tesseract's [quality guide](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)
discusses adequate resolution, noise and deskewing, and warns about both missing
and excessive borders. It does not establish that larger crops always improve
recognition. Its DPI guidance must not be confused with changing a DPI tag or
the engine's `--dpi 300` hint without changing actual character pixels.

The current shared OCR path defaults to a **3,000-pixel page long edge**. JPEG
inputs are bounded by thumbnail resizing; PDF inputs are rendered at the selected
scale. Region PNGs are then cropped from that processed page. A source-resolution
detail crop, an OCR input crop and a reader thumbnail can therefore have different
pixels and purposes. Identify the appropriate reference page image and processing
profile for each derivative recipe.

**Keep the current OCR default during initial storage optimization.** Deduplicate
first. Do not reduce existing crop resolution, grayscale color evidence, threshold
faint marks, recompress JPEG evidence lossily or redraw figures to meet a quota.
Changing PNG encoding can preserve decoded pixels while changing file hashes;
that is a versioned representation change, not byte-identical deduplication.

A later prospective quality pilot should compare the current scale with a smaller
scale and a source-detail option on a bounded set: ordinary prose, small Hangul,
code punctuation/hex, dense numeric tables, faint print and labeled diagrams.
Compare missed/changed glyphs, line/cell coverage, correction effort and native
structure fidelity; OCR confidence alone is insufficient. Use a recorded local
exception where more detail helps. Follow the existing bounded review/retry
procedure; no OCR comparison is authorized merely by writing this plan.

Preserve the appropriate reference page image once, with its processing profile
and source relationship. Represent ordinary OCR crops, figure crops and thumbnails
by recipes, rather than storing their pixels separately. Apply the image
preservation model above; require no hash of each generated variant.

Qualify the renderer and recipe migration through direct pixel comparisons in
the pilot. These are implementation checks, not permanent per-crop hash records
or a requirement to check every crop hash whenever it is displayed. PNG encoder
byte identity is not an objective for the new derivative representation.
Keep raw OCR observations and annotation/review records independently;
regenerating an image is not rerunning OCR. A navigation thumbnail must not
replace a higher-resolution reference page image.

## What `raw-ocr.zip` contains

The name describes an evidence download, not just OCR text. The shared
[article builder](tools/pdf_restore/build.py),
[assembler](tools/pdf_restore/assemble.py) and
[mixed-source revision builder](tools/pdf_restore/source_revision.py) have
different member lists.

| Content | Current ordinary article ZIP | Current assembly ZIP |
| --- | --- | --- |
| Raw engine text, `.txt` | Yes, selected mapped recognition results | Yes, from retained segments |
| Word positions, confidence and text, `.tsv` | Yes | Yes |
| Per-result settings/provenance, `.settings.json` | Yes | Yes |
| Mapped region PNGs, including figures | Yes | Yes |
| Runtime descriptor | Root `runtime.json` | Per-segment `runtime.json` |
| Maps, corrections and provenance | Generally outside the ordinary ZIP | Per-segment maps, corrections, provenance; selected recognition maps in supported modes |

Do not assume this download includes the complete source PDF/JPEG pages, donor
files, engine binaries/trained data, every attempt, stderr/timings, full-page OCR
comparisons, all final native article/index JSON, or corrected article/listing
downloads. Those are separate archive records or dependencies. A runtime
descriptor is not a copy of the executable environment. Inspect the actual
member inventory for historical variants.

The March Q&A ZIP has **213 members**: 56 PNGs, 52 text results, 52 TSVs and
53 JSON files. All 213 are also present byte-for-byte as loose package files.
Of its 87.52 MB, 87.36 MB is compressed PNG payload. The sampled March scan
feature assembly has 569 members, and its historical PDF feature has 550;
every member in both samples also exists byte-for-byte loose.

Preserve raw OCR results, settings and exact input evidence. Before retiring a
legacy ZIP, account for its members and migrate every unique observation.
Record reference pages and recipes for reproducible image variants. Preserve
historical container identities and member order once where needed for
provenance. Generate any per-article ZIP member worksheet under `work/`.

## Target storage model

Use a filesystem-independent, content-addressed store: one durable object for
each unique byte sequence, addressed by SHA-256, with versioned logical package
manifests mapping paths to objects. Retain understandable documentation and a
small resolver/materializer in Git; avoid dependence on a running service or
one opaque database for recovery.

```text
archive/
  objects/sha256/<prefix>/<digest>       unique preserved payloads
  manifests/<collection>/<revision>/    logical trees and package relationships
  preservation/                        inventories, journals, checks, restore receipts

logical issue -> article manifest -> segment manifest -> shared evidence objects
```

This is a proposed layout, not an instruction to move existing directories now.
For durable stored objects, manifest versions preserve original logical paths,
hashes, byte lengths, relevant file metadata and link semantics. For generated
images, manifests preserve reference page image identities and rendering recipes,
without individual output hashes or encoded byte lengths. Separate these two record
types explicitly in the new storage/native asset profiles. Preserve all
meaningful historical revisions and unique failures; deduplicate their unchanged
payloads instead of erasing history.

The canonical logical record contains corrected content, native structures,
source ownership, continuities, ranges, figures, qualifications and provenance.
Article and issue manifests reference immutable components; they need not contain
another physical copy of each component. Preserve derived native indexes when
they are part of an accepted outcome; their small size is not the first target.

Provide two access forms:

1. **Canonical archive:** manifests plus all referenced objects, suitable for
   long-term validation and backup, without `work/` or `dist/`.
2. **Materialized export:** a complete directory needed by checkers, readers or
   exchange. Generate derivative images during export/build. Preserve exact
   durable object bytes; generated images follow their recipe and need not
   reproduce a historic PNG encoding. Use current exact-file checks for existing
   packages before any adopted migration. Only the new profile can validate a
   materialization after a required historical payload has been retired.

An individual thin issue manifest needs its object closure. Exporting or backing
up one issue must include that closure, including shared schemas/runtime evidence
where required. Clearly distinguish native validation without external originals
from full source-based rebuilding that requires separate donor storage.

Do not make a blind hard-link sweep the storage architecture. Hard links share
an inode, so in-place writes affect every alias. Copy-on-write sharing has
different behavior and requires filesystem support; neither can be assumed for
all backup destinations. The current volume reports ext4. Any optional filesystem
optimization must pass capability and restore tests without replacing the
portable manifest/object model. See the Linux manual for
[link semantics](https://man7.org/linux/man-pages/man7/symlink.7.html) and
[copy-on-write cloning](https://man7.org/linux/man-pages/man2/FICLONE.2const.html).

## December 1983 pilot

Use two TOC-listed articles from the [cleaned December scan set](docs/SCAN-ISSUE-1983-12.md).
Keep the experiment small enough to drop without unwinding real restoration.
A new checkpoint records observations, source ownership and corrections in
`archive/scans/1983-12/restoration/`. The experimental store and materialized
views belong under `work/scan-restoration/1983-12-storage-pilot/`.

| Canonical article | Printed page | What it exercises |
| --- | ---: | --- |
| 편집자 노트 (`maso-1983-12-toc-0051`) | 11 | Two columns, a paragraph continuing across columns, and an illustration |
| 광고 색인 (`maso-1983-12-toc-0056`) | 232 | Two columns of advertiser/reference pairs on a page shared with other material |

1. Locate the article on the scan, bind its TOC identity and source pin,
   and review the mapped regions before recognition. Keep successful raw OCR,
   positions, settings, corrections, qualifications and native structures.
2. Build an isolated candidate from the selected source checkpoint. Address
   durable objects by SHA-256 and retain each reference page once. Bind region
   recipes to the actual recognition input. Generate crops in scratch space.
   The candidate has no `raw-ocr.zip`.
3. Materialize just these articles from the candidate into a fresh destination
   with empty caches. Compare durable bytes, article ownership, reading order,
   structure and decoded crop pixels against independent source evidence.
   Exercise a missing object and a wrong page binding. Count retained objects,
   reference reuse and omitted generated files for this sample. Disk-use
   analysis is deferred.
4. Record the evidence and open items for the owner's decision. A successful
   storage check and an accepted article restoration are separate results.

### First trial results

The two December articles now have source maps, six first-attempt OCR
observations with positions and settings, and provisional source-compared
readings. The editor's note has eight paragraphs. Its fifth paragraph joins
across the columns. The advertising index has ten rows on the left and nine
on the right. Its map excludes the neighboring article and colophon.

The candidate stored 35 unique objects for 40 durable paths. Six empty OCR
stderr files shared one object. Two reference pages supplied seven
region views. A fresh restore reproduced all seven at the original OCR crop
pixels, including the illustration. A separate comparison against the pinned
JPEGs also reproduced both full-page references. The candidate contains zero
standalone region PNGs and zero OCR ZIPs. Both a missing object and a swapped
reference page failed before the materialized directory was published.

The durable source checkpoint is `archive/scans/1983-12/restoration/storage-pilot-01/`.
It retains raw observations and reviewed readings. Its current recipes point
to the canonical page JPEGs. The input inventory lives in the sibling
`input-01/inventory/` directory. Source hashes, historical locators and relevant
TOC selections travel in the candidate. The broader issue inventory and OCR
runtime for source-based rebuilding are separate dependencies.

The [trial receipt](metadata/catalog/preservation/archive-storage-pilot-1983-12-r01.json)
pins the original tool, manifest and files. The original portable bundle uses
the PNG-based profile and remains readable. The current pack command below
uses the shared-JPEG profile.

### Second trial results

The same compact store produced two JPEG article packages accepted by the
production native checker. All 43 files matched byte-for-byte across two builds.
The second ran from a separate copy on a local memory-backed filesystem using
a fresh interpreter, copies of the required repository modules and schemas,
and a guard against opening the live workspace. It reused all six original
OCR observations.

| Native result | Checks against the source reading |
| --- | --- |
| 편집자 노트, 22 files | Eight paragraphs in order, the rose illustration and the fifth paragraph's column join. The regional corrections preserve the left ending `부` and the right beginning `딪힌`. |
| 광고 색인, 21 files | Ten left-column and nine right-column entries retain all 38 cells. The three printed cover references and the final `6, 7` both survive in the structured record and text download. |

The standard source-backed exporter verified the original JPEGs, inventory
and recognition evidence using the same reviewed corrections. Its crop files,
raw OCR text, positions, settings, corrections and article text matched the
compact projections. The standard exporter created a legacy OCR ZIP only in
the temporary comparison directory. The two pilot exports contain a text
download, individual OCR files and provenance linking the page recipes and
source selections to the compact store. Altering one restored positions file
caused the production checker to reject the package.

To reproduce the native packages from the first trial's store, choose a fresh
output directory:

```sh
pilot=work/scan-restoration/1983-12-storage-pilot
receipt=metadata/catalog/preservation/archive-storage-pilot-1983-12-r01.json
PYTHONPATH=.:src python3 -m tools.archive_storage_pilot_native \
  "$pilot/candidate" "$pilot/native-repeat" --manifest-sha256 "$(jq -r .manifest_sha256 "$receipt")"
```

The [second trial receipt](metadata/catalog/preservation/archive-storage-pilot-1983-12-r02.json)
pins both native manifests and the implementation used for the comparison.
The verification script is preserved under
`archive/scans/1983-12/evidence/storage-pilot-r02/`. Recovery from a durable
off-host backup remains open. Both articles retain their assistant review
status. These single-page cases do not qualify historical assemblies.

### Single reference set in the active December pilot

The sole reference images for these two articles are `pages/page-011.jpg` and
`pages/page-232.jpg` under `archive/scans/1983-12/`. Both article recipes
decode the pinned JPEG to RGB, resize the long edge to 3,000 pixels with
Lanczos, apply the recorded masks and crop in the resized coordinate frame.
The full-page working raster exists in memory. A portable bundle assembled
outside the live archive includes each required JPEG once for offline restore.

Both native packages passed the production checker. All seven regenerated
regions matched their original OCR or figure inputs pixel-for-pixel. The two
historical PNGs were also reproducible byte-for-byte before retirement. The
[first](metadata/catalog/preservation/archive-storage-pilot-1983-12-r01.json)
and [second](metadata/catalog/preservation/archive-storage-pilot-1983-12-r02.json)
receipts describe those earlier trials. The [shared-JPEG receipt](metadata/catalog/preservation/archive-storage-pilot-1983-12-r03.json)
records the active recipes, page hashes and verification results.

To reproduce the current pilot from the live archive, choose fresh destinations:

```sh
pilot=work/scan-restoration/1983-12-storage-pilot
receipt=metadata/catalog/preservation/archive-storage-pilot-1983-12-r03.json
python3 tools/archive_storage_pilot.py pack \
  archive/scans/1983-12/restoration/storage-pilot-01 "$pilot/jpeg-repeat"
PYTHONPATH=.:src python3 -m tools.archive_storage_pilot_native \
  "$pilot/jpeg-repeat" "$pilot/native-jpeg-repeat" --manifest-sha256 "$(jq -r .manifest_sha256 "$receipt")"
```

## Decision after the pilot

The March 1984 PDF feasibility test reproduced the five-segment feature on
PDF pages 14–37 in scratch. Each page was rendered once as an unmasked PNG
at the historical 4,000-pixel long edge. All 127 OCR inputs matched their
recorded crop coordinates and dimensions. Those inputs and all 22 figure
crops matched the saved PNGs pixel-for-pixel and byte-for-byte. The existing
package checker passed on both the archived assembly and a scratch assembly
using all 149 regenerated PNGs. The scratch assembly reused the original
OCR observations, manifests and ZIPs.

The installed Poppler renderer reported the historical version but had a
different binary hash. The comparison qualifies that renderer for this
sample. All 24 pages used one render scale, and none of the five segment maps
contained exclusions. Before choosing a canonical render for a page used at
several historical scales, compare its derived crops with the saved inputs
at each scale. The [PDF feasibility receipt](metadata/catalog/preservation/archive-storage-pdf-feasibility-1984-03.json)
records the source, both renderer hashes, page hashes and comparison results.

| Owner's decision | Action |
| --- | --- |
| Adopt for new restorations | Use the qualified profile for new work. Schedule migration of older restorations as a separate task. |
| Roll back | Drop the isolated candidate store and its generated views. Keep the source scans, original restoration observations, corrections and decision receipt. Continue using the existing storage contract. |
| Revise | Record which evidence, reconstruction or growth criterion failed, change the design and repeat the same small sample before expanding. |

The owner chose the shared reference set and work cache for December 1983.
For historical issues, the preferred approach is a one-time conversion to the
shared layout so the production tools can use a single path. The March PDF
test establishes feasibility for the sampled feature. For any historical migration, classify every
ZIP member before retirement, verify the old package while its original bytes
exist, and retain its historical manifest and comparison receipt. Keep
historical digest citations separate from the objects required to restore a
live revision. The eventual ZIP retirement policy includes the archive and
publication copies, as recorded in [storage and preservation](docs/STORAGE.md).

### Shared issue layout after migration

PDF and scan restorations use the same core directory structure under
`archive/pdf/YYYY-MM/` and `archive/scans/YYYY-MM/`.

| Issue directory | Purpose for both sources |
| --- | --- |
| `pages/` | One canonical set of reference pages for this source and issue |
| `restoration/` | Source observations, recipes, raw OCR and corrections |
| `packages/` | Selected article and volume build descriptors and their durable inputs |
| `reference/` | Accepted volume selection and native manifest identity |
| `evidence/` | Reviews, comparisons and validation records |

Scan pages retain their JPEGs. PDF pages use lossless PNG renders. An issue
present in both collections keeps its source-specific page identities and order.
Source-specific material, such as separately donated scan covers and inserts,
can have additional directories alongside the shared layout.

### Shared restoration tools after migration

Use the same article restoration scripts under `tools/` for both collections.
The volume map is the handoff from source preparation to restoration. Article
tools resolve the mapped image, verify its hash and apply the recorded
coordinates and masks. Articles sharing a page resolve the same image.

`tools/pdf_restore/ocr.py` already handles both source types, and
`tools/pdf_restore/build.py` builds and checks native article exports for
both. The legacy PDF OCR path renders the donor PDF on demand. During
migration, have the shared OCR path open the canonical page from the volume map,
preserving the PDF page number or scan source index in its output. Verify
this change by preparing the OCR input crops and rebuilding the article export
for a migrated PDF article and a December scan pilot article. Check crop
alignment and source identity against the recorded inputs. Reuse the saved
recognition results and reviewed corrections in both exports.

During the separate migration task, put old layout and schema handling in
the conversion tools. Verify each converted issue through the same restoration
and validation paths used for new issues. Once all supported issues and
callers use the canonical layout, retire the superseded production branches.
Keep the historical manifests and verification receipts with the migration
record.

### Older PDF restorations after adoption

For each restored PDF volume, preserve every page, including covers and
unnumbered pages, as **`archive/pdf/YYYY-MM/pages/page-NNN.png`**. This is
the volume's single canonical set of full, unmasked reference page images.
All articles, segments, OCR observations and review records that use
the same PDF page refer to the same PNG by path and SHA-256. The existing
`reference/storage.json` descriptor pins the accepted native manifest.
The volume builder materializes the package and its manifest under `work/`.

Use the one-based PDF page number, padded to at least three digits. For
example, the March 1984 feature map records `pdf_index: 13` and `pdf_page: 14`,
so its page resolves to `archive/pdf/1984-03/pages/page-014.png`. Keep the
printed folio separately. Bind each PNG to the source PDF hash, page geometry,
rotation, renderer and render settings so historical coordinates can be traced
to the canonical page.

For each volume, inventory the scattered page renders and variants. Verify an
existing full-page render for reuse or render the canonical PNG from the
pinned PDF. Record resizing, masking, cropping and annotation in recipes.
Compare regenerated views with the historical inputs before retiring them.
Rendering a PDF directly at a different scale can yield different pixels from
a resized PNG. During conversion, retain an unmatched input and record the
discrepancy. Resolve its archival role under the completion criteria above.
Verify the migrated native package and an independent restore before
retiring superseded files.
