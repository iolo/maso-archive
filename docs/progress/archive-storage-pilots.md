# Archive storage baseline and pilot log

## Measured problem

The [baseline](../../metadata/catalog/preservation/archive-storage-baseline-2026-11-19.json)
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

## Sampled OCR ZIP contents

The name describes an evidence download, not just OCR text. The shared
[article builder](../../tools/pdf_restore/build.py),
[assembler](../../tools/pdf_restore/assemble.py) and
[mixed-source revision builder](../../tools/pdf_restore/source_revision.py) have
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

## December 1983 pilot

Use two TOC-listed articles from the [cleaned December scan set](../../docs/SCAN-ISSUE-1983-12.md).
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

The [trial receipt](../../metadata/catalog/preservation/archive-storage-pilot-1983-12-r01.json)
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

The [second trial receipt](../../metadata/catalog/preservation/archive-storage-pilot-1983-12-r02.json)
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
[first](../../metadata/catalog/preservation/archive-storage-pilot-1983-12-r01.json)
and [second](../../metadata/catalog/preservation/archive-storage-pilot-1983-12-r02.json)
receipts describe those earlier trials. The [shared-JPEG receipt](../../metadata/catalog/preservation/archive-storage-pilot-1983-12-r03.json)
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
at each scale. The [PDF feasibility receipt](../../metadata/catalog/preservation/archive-storage-pdf-feasibility-1984-03.json)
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
publication copies, as recorded in [storage and preservation](../../docs/STORAGE.md).

## Restoration pilot history

The November 1983 PDF pilot for article 0012, 숨겨진 미로, records uncertainty
about code lines 550 and 560. The November 1984 scan editorial on printed
page 17 has an R01 review and an independent 29-file rebuild result. Those
records explain what reviewers could establish at the time.
