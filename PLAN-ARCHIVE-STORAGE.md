# Archive storage optimization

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

**Each issue has one canonical set of reference page images.** This keeps page
identity consistent across articles, OCR runs, corrections and review. The rule
applies regardless of available disk space or the storage format chosen after
the pilot.

The storage experiment aims to prevent ongoing restoration from exhausting
available disk space. It tests how to preserve
article evidence while limiting growth from repeated packaging and rendering.
The March and November measurements below motivate the experiment. An
archive-wide inventory and peak disk-use analysis are deferred.

Use the cleaned December scans and the normal restoration workflow. Keep the
source checkpoint and genuine article work independently recoverable so the
experimental store can be dropped. Older restorations keep their existing
contracts through the decision. Reading-room work and deployment belong to a
separate follow-up if the owner adopts the storage model.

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
This is the target contract; existing frozen files remain unchanged until
the versioned migration and validation steps below are applied.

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

Raw OCR results, settings and exact input evidence remain archival. Their ZIP
container is retired by the migration. Existing ZIPs stay unchanged for now;
first account for their members and migrate every unique record or observation,
using reference page images and recipes for reproducible image variants.
Historical ZIP hashes/member inventories can remain in migration receipts, but
the completed archive must not depend on the ZIP bytes or their reconstruction.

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
| `restoration/` | Work in progress, recipes, raw OCR and corrections |
| `packages/` | Checked article and batch packages |
| `reference/` | Completed native issue package |
| `evidence/` | Reviews, comparisons and validation records |

Scan pages retain their JPEGs. PDF pages use lossless PNG renders. An issue
present in both collections keeps its source-specific page identities and order.
Source-specific material, such as separately donated scan covers and inserts,
can have additional directories alongside the shared layout.

### Shared restoration tools after migration

Use the same article restoration scripts under `tools/` for both collections.
Source preparation supplies the canonical page: retain the donated scan JPEG
or render the PDF page to PNG with the issue's recorded settings. The issue
map identifies that page by its source selector, archive path and SHA-256.
Article tools can then verify the page and use the recorded coordinates for
cropping, masking and OCR. Articles that share a page use the same image.

`tools/pdf_restore/ocr.py` already handles both source types, and
`tools/pdf_restore/build.py` builds and checks native article exports for
both. The PDF OCR path currently renders the donor PDF on demand. After
adoption, have the shared OCR path open the canonical page from the issue map,
preserving the PDF page number or scan source index in its output. Verify
this change by running the same OCR and export tools on a migrated PDF article
and a December scan pilot article, checking crop alignment and source identity
for each.

During the separate migration task, put old layout and schema handling in
the conversion tools. Verify each converted issue through the same restoration
and validation paths used for new issues. Once all supported issues and
callers use the canonical layout, retire the superseded production branches.
Keep the historical manifests and verification receipts with the migration
record.

### Older PDF restorations after adoption

Migrate one PDF issue at a time to **`archive/pdf/YYYY-MM/pages/page-NNN.png`**.
This directory holds the issue's single canonical set of full, unmasked page
rasters. All articles, segments, OCR observations and review records that use
the same PDF page refer to the same PNG by path and SHA-256. The existing
`reference/` directory holds the completed native issue package.

Use the one-based PDF page number, padded to at least three digits. For
example, the March 1984 feature map records `pdf_index: 13` and `pdf_page: 14`,
so its page resolves to `archive/pdf/1984-03/pages/page-014.png`. Keep the
printed folio separately. Bind each PNG to the source PDF hash, page geometry,
rotation, renderer and render settings so historical coordinates can be traced
to the canonical page.

For each issue, inventory the scattered page renders and variants. Verify an
existing full-page render for reuse or render the canonical PNG from the
pinned PDF. Record resizing, masking, cropping and annotation in recipes.
Compare regenerated views with the historical inputs before retiring them.
Rendering a PDF directly at a different scale can yield different pixels from
a resized PNG. Preserve any unmatched input as historical evidence and record
the discrepancy. Verify the migrated native package and an independent restore
before retiring superseded files. This work begins only after adoption.
