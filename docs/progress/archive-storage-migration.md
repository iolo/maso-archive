# PDF and scan storage migration log

## Migration results for the March and November 1984 scan volumes

Both volumes now build their selected articles from shared pages. The independent
rebuilds checked all 38 March and 34 November articles with access to historical
packages, donor storage and previously generated components blocked. The native
volume builds also succeeded after the old package trees were removed. This
establishes feasibility for rebuilding these two restorations.

| Migrated scan volume | Canonical source images, including covers | Historical image and ZIP paths retired | Image paths awaiting conversion |
| --- | ---: | ---: | ---: |
| [March 1984](../../metadata/catalog/scan-restoration/storage-migration/1984-03/media-cutover.json) | 273 | 24,863 | 0 |
| [November 1984](../../metadata/catalog/scan-restoration/storage-migration/1984-11/media-cutover.json) | 246 | 13,101 | 0 |

Each volume has one reference set. Article crops, annotated diagrams and
comparison sheets can be generated under `work/`. The final March replay
reproduced 16 historical views byte for byte, including the operator comparison
and the command table's numbered row guides. November retains 19 original
browser screenshots as evidence of the volunteer review session.
The [migration log](../../PROGRESS-SCAN-RESTORATION.md#march-and-november-1984-shared-page-migration)
links the article checks, volume builds and historical image replays.

## Verified PDF cutover results

All 21 PDF volumes have a canonical page set. All 6,615 ordered PNGs were
checked against the source inventory, recorded geometry, dimensions and
encoded file hashes. All 21 compact volumes reproduced the same native
manifest in an isolated rebuild and a repeat build. They carry 784 restored
articles and 1,021 original TOC identities. All 21 passed their post-cutover
reader checks and disk reclamation.
[Reference page audit](../../metadata/catalog/pdf-restoration/storage-migration/reference-pages.json)

| PDF volume | Reference pages | Native articles | Exact native crop files | Allocated archive file space |
| --- | ---: | ---: | ---: | ---: |
| [November 1983](../../metadata/catalog/pdf-restoration/storage-migration/1983-11/storage.json) | 222 | 35 | 975 | 8.55 GiB before, 1.62 GiB after |
| [February 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-02/storage.json) | 242 | 37 | 1,704 | 9.74 GiB before, 1.59 GiB after |
| [March 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-03/storage.json) | 266 | 38 | 1,794 | 11.35 GiB before, 1.50 GiB after |
| [May 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-05/storage.json) | 256 | 36 | 1,484 | 10.85 GiB before, 2.08 GiB after |
| [June 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-06/storage.json) | 256 | 38 | 3,082 | 7.10 GiB before, 1.37 GiB after |
| [July 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-07/storage.json) | 264 | 36 | 4,940 | 8.96 GiB before, 1.92 GiB after |
| [August 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-08/storage.json) | 268 | 37 | 4,163 | 19.23 GiB before, 4.04 GiB after |
| [September 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-09/storage.json) | 268 | 37 | 1,235 | 7.06 GiB before, 1.61 GiB after |
| [October 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-10/storage.json) | 260 | 35 | 1,234 | 7.16 GiB before, 1.40 GiB after |
| [December 1984](../../metadata/catalog/pdf-restoration/storage-migration/1984-12/storage.json) | 260 | 30 | 1,836 | 19.45 GiB before, 5.64 GiB after |
| [February 1985](../../metadata/catalog/pdf-restoration/storage-migration/1985-02/storage.json) | 260 | 48 | 2,874 | 18.78 GiB before, 5.80 GiB after |
| [March 1985](../../metadata/catalog/pdf-restoration/storage-migration/1985-03/storage.json) | 244 | 39 | 2,743 | 21.39 GiB before, 4.83 GiB after |
| [October 1985](../../metadata/catalog/pdf-restoration/storage-migration/1985-10/storage.json) | 268 | 35 | 2,416 | 26.36 GiB before, 6.28 GiB after |
| [November 1985](../../metadata/catalog/pdf-restoration/storage-migration/1985-11/storage.json) | 266 | 39 | 2,630 | 24.95 GiB before, 4.72 GiB after |
| [January 1988](../../metadata/catalog/pdf-restoration/storage-migration/1988-01/storage.json) | 242 | 36 | 2,329 | 22.10 GiB before, 6.32 GiB after |
| [August 1991](../../metadata/catalog/pdf-restoration/storage-migration/1991-08/storage.json) | 383 | 28 | 2,460 | 19.92 GiB before, 5.57 GiB after |
| [September 1991](../../metadata/catalog/pdf-restoration/storage-migration/1991-09/storage.json) | 406 | 23 | 2,534 | 19.12 GiB before, 5.12 GiB after |
| [December 1992](../../metadata/catalog/pdf-restoration/storage-migration/1992-12/storage.json) | 446 | 32 | 3,365 | 26.64 GiB before, 7.89 GiB after |
| [March 1993](../../metadata/catalog/pdf-restoration/storage-migration/1993-03/storage.json) | 433 | 41 | 4,473 | 28.48 GiB before, 9.48 GiB after |
| [March 1995](../../metadata/catalog/pdf-restoration/storage-migration/1995-03/storage.json) | 545 | 53 | 4,510 | 24.86 GiB before, 9.04 GiB after |
| [July 1995](../../metadata/catalog/pdf-restoration/storage-migration/1995-07/storage.json) | 560 | 51 | 6,167 | 40.39 GiB before, 16.04 GiB after |

At cutover, allocated file space across the dated archive directories fell from
**382.42 GiB to 103.88 GiB**, a saving of **278.55 GiB (72.8%)**.
The measurement counts each regular-file inode once per volume and excludes
generated reader builds, scratch space and donor storage.

At the original cutover, image replay checked all 566,574 historical image paths by encoded
SHA-256. Page recipes reproduce 58,948 native crop files exactly. The
descriptors initially retained 755 native image inputs with their original bytes and
recorded reasons. Across the 7,779 retired ZIP paths, all 362,325 member
entries in the distinct containers matched loose evidence by hash.
[Collection audit and per-volume receipts](../../metadata/catalog/pdf-restoration/storage-migration/collection.json)

The combined reader rebuilt and validated all 784 PDF articles alongside
3,386 CD records. Its PDF packages contain zero OCR ZIPs. The check covered
the file inventories, article projections, links and downloads.
[Reader verification](../../metadata/catalog/pdf-restoration/storage-migration/reader-check.json)

The March 1984 PDF volume rebuilt independently after 19,363 historical image
and ZIP paths were retired. All 38 reader projections passed, including the
existing partial article. The image replay covered all 18,917 historical
image paths. It used crop recipes, review panel recipes and 591 distinct
retained images. The comparison included the 1,783 historical March PDF
image references used by the March scan edition.
[Native rebuild](../../metadata/catalog/pdf-restoration/storage-migration/1984-03/independent.json) ·
[Image replay](../../metadata/catalog/pdf-restoration/storage-migration/1984-03/image-replay.json) ·
[Reader and scan checks](../../metadata/catalog/pdf-restoration/storage-migration/1984-03/after-cutover.json)

May 1984 includes pages originally rendered at several scales. At cutover the
canonical PNG used the largest observed OCR scale for those pages. The first
conversion retained 480 historical crop files. All 480 now regenerate from
the archived pages using the recorded source raster and scale. All 36 reader projections and the independent volume
rebuild passed. [May rebuild](../../metadata/catalog/pdf-restoration/storage-migration/1984-05/independent.json) ·
[May reader check](../../metadata/catalog/pdf-restoration/storage-migration/1984-05/after-cutover.json)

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
[migration receipts](../../metadata/catalog/pdf-restoration/storage-migration/).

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

## December 1983 scan volume verification

The December 1983 restoration has moved beyond the
two-article pilot. The whole issue uses one archived reference page set and
reuses generated crops under `work/`. Two builds reproduced all 5,620 files
in the issue export from the same verified components. The export accounts for
every supplied scan and preserves the partial reading in article 0028.
The March and November 1984 scan volumes now rebuild from shared pages.
Both storage migrations passed the archive-wide media audit. See the
[migration log](../../PROGRESS-SCAN-RESTORATION.md#march-and-november-1984-shared-page-migration). See the
[December verification record](../../metadata/catalog/scan-restoration/1983-12-whole-issue.json).

## November 25–26 migration and verification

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
authority for active hashes. The [PDF cutover table](#verified-pdf-cutover-results) records the earlier state.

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
changes, and checkpoint dispositions. [Conformance inventory](../../metadata/catalog/pdf-restoration/storage-migration/conformance.json)

## Regenerating ZIP worksheets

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
