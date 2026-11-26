# Unified archive storage for scanned and PDF volumes

Preserve each accepted volume so a volunteer can locate its pages, rebuild its
articles, and verify its reviewed content from the archive with an empty
`work/` directory. This plan covers donated scans and PDFs. CD restoration
has a separate planning scope.

## What belongs in the archive

| Location | What it holds |
| --- | --- |
| Donor storage | Original PDFs, scan donations and other source media. Preserve their hashes, locators and intake settings with the archive. |
| `archive/` | Reference pages, original OCR observations and settings, corrected transcriptions, native structures, source ownership, unresolved readings, review evidence, and the recipes and dependencies needed to rebuild an accepted revision. |
| `work/` | Generated crops, annotated views, contact sheets, OCR caches, migration worksheets, materialized packages and sample-reader QA. Record any new editorial finding with its article or volume. |
| `dist/` | Generated publication builds and optional deployment snapshots. |

Apply the same retention test to JSON, text, images and containers. If the
project can regenerate a file from preserved inputs without donor access,
new OCR or editorial work, keep its inputs and generate the file on demand.
Preserve unique failures and observations. Back up the complete set of
dependencies for each selected volume, including shared schemas, rendering
profiles and runtime records.

## Volume layout and reference pages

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

## Conversion and acceptance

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

## Remaining work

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
