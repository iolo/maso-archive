# Archive storage optimization

Created 2026-11-19. Status: **plan and measured baseline; no migration applied**.

## Purpose and scope

`archive/` is the project's durable restoration output. Preserve the restored
content, native structures, correction history and evidence needed to explain,
verify and reproduce the work. Optimize how those bytes are stored and packaged.

The owner will keep donated originals on separate storage. Their storage and
deduplication are outside this plan. `work/` and `dist/` are also outside scope;
they may be cleaned after issue restoration and reading-room deployment. This
plan addresses permanent growth inside `archive/`, across scans, PDFs, CDs,
TOCs, covers, shared resources and preservation records.

External source storage remains an explicit reconstruction dependency. Preserve
source hashes, selection/collation records, locator information and extraction
recipes. A locally available cleaned master is not automatically disposable
because the donor ZIP exists elsewhere. Any future removal needs a checked
source-recovery path. Native output validation must not require donor storage.

This plan does not alter `PLAN-OCR.md`, `PLAN-PDF.md`, completed restoration
outcomes or current package contracts. Migration and exporter changes are
separate implementation checkpoints after this plan.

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
scale. Region PNGs are then cropped from that processed page. A reviewed
original-master crop, an OCR input crop and a reader thumbnail can therefore
have different pixels and purposes. Their provenance must distinguish them.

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

Keep the exact OCR input pixels once, with masks/orientation/resizing settings.
Keep review images that carry unique annotations or acceptance evidence. A crop
may become a recipe-backed derivative only after its exact regeneration and
dependencies have been demonstrated; a bounding box alone does not prove that.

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

Raw OCR results, settings and exact input evidence remain archival. A second
ZIP representation of those same bytes need not be mandatory in a future
package format. Existing ZIPs are hash-pinned historical artifacts and remain
unchanged until a separately validated migration can preserve their contract.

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
Manifest versions preserve original logical paths, hashes, byte lengths, relevant
file metadata and link semantics. Separate storage serialization from the native
article schema. Preserve all meaningful historical revisions and unique failures;
deduplicate their unchanged payloads instead of erasing history.

The canonical logical record contains corrected content, native structures,
source ownership, continuities, ranges, figures, qualifications and provenance.
Article and issue manifests reference immutable components; they need not contain
another physical copy of each component. Preserve derived native indexes when
they are part of an accepted outcome; their small size is not the first target.

Provide two access forms:

1. **Canonical archive:** manifests plus all referenced objects, suitable for
   long-term validation and backup, without `work/` or `dist/`.
2. **Materialized export:** the complete conventional directory needed by current
   checkers, readers or exchange. Generate it when required, with exact expected
   bytes. Permanent storage need not hold every expansion simultaneously.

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

## Implementation sequence

### A1 — Inventory and define the preservation boundary

- Inventory all of `archive/` without following compatibility aliases into
  duplicate trees or external sources. Record logical bytes, allocated bytes,
  unique inodes, exact duplicate groups and container membership separately.
- Build a dependency graph from selected and historical manifests, ledgers,
  recipes, reviews and frozen checkpoint inventories. Mutable progress records
  and private operational state require their own version/sensitivity handling.
- Distinguish unique restoration inputs/results from repeated packaging,
  identical validation exports and exactly regenerable derivatives.
- Record external donor-source dependencies and recovery procedures. Do not
  move source masters or discard evidence based only on directory names.

Deliverable: a reviewed inventory, dependency graph, storage specification and
per-class proposed action. Existing content stays unchanged.

### A2 — Prove byte-preserving archival storage on an isolated pilot

- Implement object ingestion, logical tree manifests, validation and exact
  materialization into a fresh destination. Verify incoming objects before
  publication; use atomic installation and an interruption/recovery journal.
- Use the March Q&A article, complete feature assembly, their relevant checkpoint
  evidence, heading/cover companions and whole-issue relationships as the pilot.
  Include a historical PDF package to exercise older contracts.
- Preserve each original ZIP as an opaque object initially. Do not depend on
  recreating historical DEFLATE streams with a different library/runtime.
- Reconstruct the original trees and compare every path, byte length and SHA-256;
  run current public native/assembly/issue checkers. Never run frozen helpers.
- Test interrupted ingest, mismatched hashes, missing objects, extra files,
  unsafe paths, symlink escape and restoration without the original archive tree.
- Produce a measured space/time report and a reversible cutover proposal.

Deliverable: a working isolated storage pilot and full validation receipts.
No replacement of the live archive until the cutover is concrete and reviewable.

### A3 — Stop new duplication in future package production

- Add an explicit versioned compact-storage profile. Current legacy readers,
  schemas and hash-pinned exports must continue to work.
- Register each input/result once. Store article/segment/issue relationships as
  manifest references; avoid recursive physical copying into every layer.
- Preserve loose logical OCR text, TSV, settings and exact image evidence through
  shared objects. Make the future OCR ZIP an on-demand download, with an explicit
  member/encoding recipe, rather than an obligatory second archival payload.
- Adapt the reading-room build to consume the archive or materialized native
  exports and generate downloads. No reader redesign is part of this plan.
- Keep comparison receipts permanently; put redundant rebuild expansions in
  `work/`, including those formerly written under archive checkpoint directories.

Deliverable: one real issue reproduced in both compact storage and conventional
export, with equal restored content, structures, assets and provenance. Retain
historical bytes while qualifying the new format; do not silently remove a
required `downloads` member from old article JSON.

### A4 — Migrate existing archives in bounded groups

- Start with the two audited scan issues, then inventory/priority-selected PDF
  collections, followed by other archive families. Share objects across families
  where their bytes match; preserve source-specific identities and ownership.
- Before each cutover, preserve the old logical inventory, storage metadata,
  dependency graph and rollback journal. Confirm independent backup recovery.
- Validate an isolated restored tree with no access to the old live tree or
  `work/`/`dist/`; supply separately stored originals only for a rebuilding gate.
- Replace redundant physical expansions only after equivalence, backup/restore
  and reader compatibility gates pass. Remove neither unique evidence nor old
  hashes to make validation pass.
- Report actual net allocated-space change, including object/manifests and
  rollback overhead. Retain rollback data until the migration is accepted.

Deliverable: accepted per-group migration receipts with exact preservation and
actual savings, followed by collection reconciliation.

### A5 — Evaluate remaining representation costs

After whole-file deduplication, measure PNG duplication inside ZIPs, full-page
renders, overlapping crops and other large unique derivatives. For old ZIPs,
keep the opaque object unless exact byte reconstruction has been proven. A new
ZIP with equivalent extracted files is not the same historical ZIP.

Evaluate recipe-backed crops/renders and lossless encodings separately from
resolution changes. Record encoded-byte hashes and decoded-pixel checks where
appropriate. Preserve unique OCR observations even if rerunning OCR is possible.
Use the crop-quality pilot above before changing future recognition scale.
Do not assume the archive can be reduced to text plus coordinates.

Deliverable: measured optional optimizations with separate preservation and
quality acceptance; no blanket image conversion or evidence deletion.

## Acceptance and ongoing policy

An optimized archive must pass all of these gates:

- Every preserved logical file remains available directly or by verified exact
  materialization; old native manifests/hashes remain meaningful.
- Corrected text/code, native structures, source mappings, byte ranges, assets,
  uncertainty, failure history and review decisions remain unchanged.
- Native checks work without `work/`, `dist/` or donor storage. Full reconstruction
  dependencies are separately declared and recoverable.
- A clean restore from independent storage succeeds, including shared object
  closure, required metadata, schemas, recipes and runtime evidence.
- Tampered/missing objects and wrong package relationships fail validation;
  interrupted operations resume or roll back without damaging live data.
- The existing reading-room adapter still consumes validated restored content.
- Space reports distinguish logical size, physical allocation, unique content,
  duplicate representations and actual savings. No savings are double-counted.

For future issue closeout, record newly added unique bytes, references reused,
image/ZIP shares and the materialized issue size. Canonical duplicate payload
storage should approach one object per digest; do not impose a size cap that
forces evidence loss. Deduplication is not a backup. Garbage collection must
honor all retained revisions, frozen receipts and active migration roots, with
a reviewed deletion manifest and recovery policy.

**Next executable checkpoint: A1.** Complete the archive-wide inventory and
dependency specification before implementing the isolated A2 pilot. This plan
does not authorize an in-place migration, deletion or re-encoding of existing
archive evidence.
