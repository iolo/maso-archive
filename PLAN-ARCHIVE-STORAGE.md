# Archive storage cleanup for CD restorations, scans and PDFs

Preserve enough to rebuild and verify each selected restoration with an empty
`work/` directory. For CDs, the unit of recovery is the disc and its native
article groups. For scanned and PDF volumes, it is the dated edition and its
ordered pages. The December 2 local storage cleanup passes for CD1, CD2 and
CD3 are complete.

## What belongs in the archive

| Location | What it holds |
| --- | --- |
| Source storage | Original CD ISOs, PDFs and scan donations. Preserve their hashes, locators and intake settings with the archive. |
| `archive/` | Reference pages, original OCR observations and settings, corrected transcriptions, native structures, source ownership, unresolved readings, review evidence, and the recipes and dependencies needed to rebuild an accepted revision. |
| `work/` | Generated crops, annotated views, contact sheets, OCR caches, migration worksheets, materialized packages and sample-reader QA. Record any new editorial finding with its article or volume. |
| `dist/` | Generated publication builds and optional deployment snapshots. |

Apply the same retention test to JSON, text, images and containers. For scan
and PDF derivatives, if the project can regenerate a file from preserved
inputs without donor access, new OCR or editorial work, keep its inputs and
generate the file on demand.
Preserve unique failures and observations. Back up the complete set of
dependencies for each selected volume, including shared schemas, rendering
profiles and runtime records.

## CD cleanup sequence

**Consistency across CD1, CD2 and CD3 takes priority over space savings.**
Use the same directory roles and retention criteria for equivalent material
on each disc. A volunteer should be able to find the selected reference at
`archive/cdN/reference/`, trace it to its sources and verify it the same way,
using each disc's native manifest and checker. Keep a duplicate when removing
it would require a special lookup or recovery step for one disc solely to
save space. Document differences required by the source format.

The November 26 audit gives the following starting point. The overlap column
counts allocated regular-file space in additional inodes with identical file
contents within each disc tree. Actual savings depend on which copies can be
retired and which inodes still have links. [Archive usage audit](docs/progress/archive-storage-audit.md)

| Disc tree | Allocated GiB | Identical-file overlap GiB | Selected reference to reproduce |
| --- | ---: | ---: | --- |
| CD1 | 15.26 | 6.09 | 1,088 candidates, 1,080 text exports, 8 blocked boundaries and 3,125 listings. [CD1 reference](docs/CD1-READABLE-REFERENCE.md) |
| CD2 | 0.98 | 0.13 | 1,330 candidates in 12 native groups, including 1,110 partial results. [CD2 reference](docs/CD2-READABLE-REFERENCE.md) |
| CD3 | 1.53 | 0.53 | 968 candidates in 18 native groups, including 176 partial results and entries with uncertain dates. [CD3 reference](docs/CD3-READABLE-REFERENCE.md) |

1. **Inventory each disc and its callers.** Start at `archive/cd1/`,
   `archive/cd2/` and `archive/cd3/`. Pin each selected `reference/manifest.json`
   to its tracked readable-reference record. Inventory extraction, evidence,
   CD1 packages, the three source ISOs and the separate CD1 transfer bundle.
   Check the bundle member by member against its transfer record and retain
   it for the pending independent restore. [CD1 transfer record](metadata/catalog/preservation/cd1-transfer.json)
   Trace reads from builders, validators and reader exporters, including the
   pinned TOC, reviewed CD1 volume packages, decoder tools and character maps.
   Resolve historical `build/` and `private/` names through
   [the storage map](metadata/storage-layout.json). Measure physical files
   once per device and inode without following aliases.
2. **Compare repeat exports with the selected reference.** Inventory unlisted
   files, verify actual payload bytes and reconstruct each candidate under
   `work/`. In the CD1 pilot, the catalog replay matched all 26,827 selected
   payloads but recorded a different exporter. Its original manifest now lives
   at `archive/cd1/evidence/storage-cleanup-2026-12-02/catalog-replay-manifest.json`.
   The initial edition had a different `index.html` and remains intact at
   `archive/cd1/evidence/cd1-reference-initial/`.
3. **Review the remaining candidates by disc.** On CD1, compare successive
   package, sample and retry trees against the 19b handoff and the step 20
   reference. Retain distinct failure records, source associations, decoder
   decisions, text gaps and original media for deferred previews. On CD2,
   compare the January 1994 and single-article pilot payloads to the selected
   groups, preserving distinct pilot findings, listings, unassigned resources
   and missing attachment records. On CD3, check repeated figure and attachment
   bytes across the decoder output and reference. Preserve topic spans, figure
   aliases, CAB member inventories, supplements and unresolved links. Keep
   disc-native IDs and CD-to-print review decisions throughout.
4. **Prove recovery from the proposed inputs.** In a fresh directory, verify
   each `masocd-*.iso` against its inventory and extract the required source
   tree. The October drill verified ISO extraction on all three discs and the
   CD2/CD3 references using restored sources. Repeat the per-disc builds with
   only the proposed retained inputs available. In an isolated checkout, put
   the rebuilt trees at the logical paths the checkers expect. Compare each
   result to its pinned manifest and run
   `make check-cd1-reference`, `make check-cd2-reference` and
   `make check-cd3-reference` against the corresponding rebuilt trees. Check
   text and listing bytes, native coverage and exceptions, media and relative
   links. Exercise the existing CD reader export and checker against the
   rebuilt inputs in staging. Keep private payloads in ignored storage.
   [ISO recovery drill and CD1 historical test limits](docs/STORAGE-REVIEW.md) ·
   [Reader build inputs and checks](docs/READING-ROOM.md#build-the-local-archive)
5. **Retire verified copies one batch at a time.** Record each original path,
   byte length, SHA-256, disposition, retained source or replay recipe, and the
   verification result. Preserve unique bytes when replay differs. Check
   historical lookups and current callers before changing an alias. Stage
   rollback material and test recovery from independent storage before
   discarding the last rollback copy. Record actual allocated bytes before
   and after each batch, with `work/`, `dist/` and the transfer bundle
   accounted for separately. Close each disc pass by checking directory roles
   and retention decisions against the other discs. Record the verified
   reference identity and reasons for any exceptions in its receipt. A pass
   that meets these checks can finish with zero bytes reclaimed.

The CD1 pass retired the verified catalog replay and browser configuration
from archive storage. It retained the initial edition with its distinct index,
the selected reference and all historical package and retry evidence. CD1
archive allocation fell by 1.09 GiB. The working copies and the originals
held for rollback each occupy about 1.10 GiB outside the archive. Keep the
rollback copies until recovery from independent storage has been verified.
[CD1 receipt](metadata/catalog/preservation/cd1-storage-cleanup-2026-12-02.json) ·
[CD1 recovery procedure](docs/STORAGE.md#cd1-reference-and-catalog-replay)

CD2 retained both historical pilots. Their source blocks, article pages and
January candidate states differ from the selected group. CD3 retained its
native media paths and preserved the three earlier `topic-0859` files needed
for exact recovery. Both selected trees rebuilt byte for byte. CD2 archive
allocation stayed constant. CD3 added 208 KiB of recovery evidence.
[CD2 receipt](metadata/catalog/preservation/cd2-storage-cleanup-2026-12-02.json) ·
[CD3 receipt](metadata/catalog/preservation/cd3-storage-cleanup-2026-12-02.json) ·
[Recovery procedure](docs/STORAGE.md#rebuilding-the-selected-cd2-and-cd3-references)

## Scan and PDF volume layout and reference pages

Use `archive/scans/YYYY-MM/` and `archive/pdf/YYYY-MM/` with the same roles.

| Directory | Purpose |
| --- | --- |
| `pages/` | One ordered set of full reference pages for this edition, including covers and unnumbered pages. |
| `restoration/` | Page maps, original recognition results, source bindings, corrections and recipes. |
| `packages/` | Article and volume build descriptors and their durable inputs. |
| `reference/` | The accepted selection and native manifest identity, exposed through `storage.json`. |
| `evidence/` | Original reviews, comparison results and validation records that explain a restoration decision. |

Retain scanned page JPEGs at their donated resolution. Separately donated
covers and inserts can be sources in their own right. For a PDF, preserve
each unmasked page as `pages/page-NNN.png` using the one-based PDF page
number. Record the source hash, geometry, rotation, renderer and scale.
Keep the printed folio separately. Scan and PDF editions of the same dated
volume retain their own page order and provenance.

An article refers to a reference page by path and SHA-256. A derivative
recipe records its inputs in order, coordinate frame, integer bounds, masks,
resizing and resampling, color conversion, annotations and operation order.
Key disposable crops by page hash, recipe and renderer version. Multiple
articles can reuse a page or crop. Preserve the source detail needed for
recognition and review. Keep the current 3,000-pixel OCR long-edge default and
record exceptions. Evaluate any proposed scale change against glyphs, code,
tables, diagrams and correction effort in a separate quality trial.

Qualify a new rendering profile by comparing its pixels with the original
recognition inputs. The recipe and referenced source suffice for ordinary
generated views. Existing native packages carry their accepted hashes until
a versioned migration establishes the replacement. Keep original color,
fine strokes and crop margins needed to interpret the page.

## Scan and PDF conversion and acceptance

1. Inventory the volume and its shared inputs. Identify the accepted revision,
   its validator and TOC, and each earlier revision or failed check that carries
   distinct evidence. Verify the old package while its inputs are available.
2. Bind each article and segment to its reference pages. Compare regenerated
   views with the recorded OCR inputs, including pages used at different
   scales. Preserve unmatched inputs until their role is resolved. Keep the
   original recognition text, positions, settings, corrections and annotation
   geometry. Inspect every member of each legacy OCR ZIP before retiring it.
3. Rebuild the selected volume in a fresh working directory with donor
   media, old package trees, existing caches and migration-only directories
   unavailable. Verify the accepted native manifest, article bytes, TOC
   ownership, reading order, figures, partial articles and review decisions.
   Exercise missing inputs and incorrect page bindings when qualifying a new
   storage profile. Keep the original validator revision for historical checks.
4. Retire verified duplicate payloads and reproducible outputs. Record each
   disposition against its original identity and preserve the lookup needed
   by historical citations. Keep a restoration pilot as a named revision with
   its source evidence and unresolved readings. A superseded view may be
   retired after verifying the accepted package and surviving review evidence,
   even when its old pixels cannot be reproduced. Preserve original review
   captures that document a past state.
5. Generate worksheets, OCR downloads and publication packages under working
   or publication storage. Verify archive recovery from a separate backup.
   Measure allocated bytes by distinct inode and report archive savings
   separately from generated work and publication storage.

## Remaining scan, PDF and shared storage work

- Give PDF and scan volumes a common selection lookup. Update intake guides
  to direct volunteers to the generated review materials.
- Teach the storage checker to distinguish a documented retirement from a
  missing preservation input. Preserve the historical identity and check its
  replacement wherever the disposition requires one.
- Deduplicate identical PDF corrections and scan migration metadata while
  preserving divergent revisions, negative checks and historical lookups.
  Bind the source images required by TOC OCR before retiring any input raster.
- Finish publication cutover for generated scan OCR ZIPs and protect archive
  masters from in-place edits through hard-linked reader files.
- Evaluate a portable SHA-256 object store with versioned logical manifests.
  Qualify a resolver and a full restore of a volume with its shared dependencies
  before adopting the proposed layout. Keep original paths, lengths, hashes
  and link semantics for durable objects. Generated views use rendering recipes.
- Use the same article builders and validators for both source types. Keep
  layout conversions in migration tools and retire legacy production paths
  once all supported volumes and callers resolve the canonical pages.

## Logs and recovery instructions

- [Baseline measurements, December 1983 scan pilot and March 1984 PDF feasibility trial](docs/progress/archive-storage-pilots.md)
- [PDF and scan migration results, volume receipts and replay commands](docs/progress/archive-storage-migration.md)
- [Archive usage audits and reader and TOC snapshot retirements](docs/progress/archive-storage-audit.md)
- [Storage layout and recovery procedures](docs/STORAGE.md)
