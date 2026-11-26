# Archive storage audit and retirement log

## November 26 live archive storage audit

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
103.88 GiB first-cutover measurement in the [migration log](archive-storage-migration.md#verified-pdf-cutover-results).
PDF pages account for 20.03 GiB.
Across 24 scan intakes, all 6,070 source JPEGs matched their manifests,
including 96 cover faces and 12 extras. The only additional PNGs in these
two collections were the 11 PDF and 19 scan review captures. Both collections
had zero loose ZIP files. All 23 selected scan recipes, selections, closeouts
and materialized volume manifests matched their catalog hashes. February
1984 is the additional scan intake. Full package rebuild results come from
the [November 26 cold reader build](../../metadata/catalog/reading-room-volunteer-2026-11-26-local.json).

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
preservation inputs. [Move map](../../metadata/storage-layout.json) ·
[Layout checker](../../tools/storage_layout.py)

The storage plan identifies `reference/storage.json` as the common selection entry.
All 21 PDFs and two selected scans provide it. The scan catalog selects
20 other volumes through `packages/issue/` and December 1983 through
`packages/issue-r18/`. Also, 22 of 24 scan intake READMEs still send
volunteers to absent local contact sheets. Point those guides to the intake
view generator and give both collections a common selection lookup.
[Scan selections](../../metadata/catalog/reading-room-jpeg-volumes.json) ·
[Intake view generator](../../tools/pdf_restore/intake_views.py)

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
token and credentials moved outside the archive. [Reader QA cleanup](../../docs/STORAGE.md#retirement-of-sample-reader-qa--2026-11-26) ·
[Deployment state](../../docs/STORAGE.md#reading-room-deployment-outputs)

## November 26 audit of remaining reading-room references

The November 26 retirement removed **638 files and four compatibility links**.
The files accounted for 212.1 MiB of allocated blocks. Compacting the October
14 report saved another 15.0 MiB. The largest item was the 16 sample reader
descriptors and their 216 exclusive blobs (202.9 MiB). The report retains
each original snapshot hash, the per-build totals and the October validation
result. Its 75,569 former build-file lookup rows were retired. The surviving
descriptors record their own source paths and hashes.
[Retired file identities and report hashes](../../metadata/catalog/storage-retirement-reader-previews-2026-11-26.json)

The same case-insensitive literal search before and after retirement gave
the following counts. It included hidden and ignored paths, used ripgrep's
normal binary detection, and skipped symlink traversal and decompression.

| Archive area | Matching files before | Matching files after | Occurrences before | Occurrences after |
| --- | ---: | ---: | ---: | ---: |
| PDF | 1,418 | 1,366 | 4,243 | 4,080 |
| Scans | 274 | 106 | 1,245 | 1,062 |
| Migrations | 37 | 13 | 75,748 | 101 |
| CD1 | 37 | 37 | 754 | 754 |
| TOC and covers | 19 | 16 | 42 | 28 |
| **Total** | **1,785** | **1,538** | **82,032** | **6,025** |

Of 28 matching basenames, **four remain**. All four are November 1984 scan
pilot directories. Their 19 original captures (3,353,798 bytes) still match
the cutover inventory. They also retain the manifests and validation records
identifying the reviewed revisions. Synthetic notes, browser configuration
and run logs have been retired. All 11 PDF review captures still match their
recorded hashes. The September 1984 PDF implementation bundle includes
restoration code and remains alongside the review records.
[November scan cutover](../../metadata/catalog/scan-restoration/storage-migration/1984-11/media-cutover.json)

**Retention decisions at the end of the reader cleanup**

- **Restoration records.** A normalization note in the August 1984 PDF
  corrections says “no reading-room rebuild.” Historical inventories,
  closeouts and recipes also cite former builds. Their hashes and original
  wording identify the evidence for each revision. Keep them intact.
- **June 1984 PDF progress.** Two preview input lists duplicated entries
  in `issue-progress.json` and were retired. Six later lists record earlier
  classifications, pending work or different TOC metadata. Keep those
  revisions until their historical states can be recovered elsewhere.
  The retirement receipt preserves the preview's pending human acceptance.
  July's interrupted-session marker was retired after all four fields
  matched its final work-window ledger. [June progress](../../docs/progress/8406.md)
- **October 14 TOC and cover snapshots.** Four descriptors and 32 referenced
  blobs remain in a 28 MiB store. Three TOC validation snapshots need
  absent original build files. The historical TOC completion audit names
  all three builds in its gallery checks and also uses a separate 5.2 MiB
  pre-integration baseline. Retiring snapshot recovery for those checks
  would release 26.5 MiB at the time of this audit. Their ten blobs are separate from the cover cache.
  The cover-thumbnail fallback was restored from local blobs and verified.
  [Recovery guide](../../docs/STORAGE.md#old-paths-and-migration)
- **CD1.** Its 754 occurrences are outside the PDF and scan storage contract.

## November 26 retirement of the October 14 TOC validation snapshots

The follow-up retired `toc-reader-validation`, `toc-reader-scan-validation`
and `toc-reader-cd1-validation` from the October 14 preview store. The three
descriptors and their ten exclusive blobs occupied 27,815,936 allocated bytes
(26.53 MiB). The historical TOC audit still records the checks for each build.
The cover-thumbnail fallback has its own descriptor and 22 separate blobs.
[File identities and TOC audit hash](../../metadata/catalog/storage-retirement-toc-snapshots-2026-11-26.json)

## November 26 legacy path compatibility check

A physical walk of `archive/legacy-paths/` found six directories, 1,200
symlinks and zero regular files, occupying 1,159,168 allocated bytes.
Every link pointed to its destination in the tracked layout map. Of those
targets, 678 existed. The 522 dangling links comprised 516 historical PDF
paths and six disposable validation exports. The repository's `private/`,
`build/` and `output/` links enter this tree. The `data/` link goes directly
to `metadata/`. [Layout map](../../metadata/storage-layout.json)

In a temporary checkout layout with the same archive, the cover-thumbnail
fallback restore failed at `private/build-cleanup/` when the `private/` link
was absent. Adding that link allowed the command to restore all 22 files.
The four adapters used by the August 1984 PDF validation path also resolved
through `private/pdf-restoration/` and matched their expected hashes.
The package reader checks a registered legacy prefix against its physical
target before accepting it. [PDF adapters](../../tools/reading_room/volunteer.py) ·
[Package path resolver](../../src/maso_archive/storage.py)

The owner deferred further retirement of the compatibility tree after this check.
