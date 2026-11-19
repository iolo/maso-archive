# Archive storage optimization

Created 2026-11-19. Status: **plan and measured baseline; no migration applied**.

Owner decisions: preserve unique **reference page images** and transformation
recipes. Generate restoration variants when needed and reading-room variants
**at build time**, then deploy the latter as static files. Generated local copies
and caches are disposable. Generation time is acceptable during processing/builds;
visitors do not wait for crop/resize operations. **Derived image variants require
no individual hashes.** Hashes identify and protect reference page images and
other durable objects.

Post-migration decision: **`raw-ocr.zip` must not exist in the archive,
reading-room build outputs or Cloudflare R2 storage.** This is the final state
after the whole migration, **not an instruction to delete ZIPs now**. Preserve
raw OCR observations, settings and provenance as records, and image evidence as
reference page images plus recipes. Do not retain hidden ZIP payloads in the
object store or provide an optional generator that recreates `raw-ocr.zip`.

## Purpose and scope

`archive/` is the project's durable restoration output. Preserve the restored
content, native structures, correction history and evidence needed to explain,
verify and reproduce the work. Optimize how those bytes are stored and packaged.

**The reading room is a basic sample consumer of the archive, not part of the
archive itself.** Its presentation, static deployment and generated assets are
replaceable usage outputs. Archive preservation must not depend on a reader
build, deployment, hosting service or reading-room-specific package.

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

## Agreed image preservation model

**Donor originals → reference page images → disposable image variants**

| Layer | Definition | Storage policy |
| --- | --- | --- |
| Donor originals | Donated image files or PDFs, before restoration processing | Preserve on separate source storage; outside this optimization scope |
| Reference page images | Full-page raster images at the resolution and processing profile used as the basis for restoration views and recognition inputs | Preserve each unique image once in `archive/`, with integrity hash and source provenance |
| Image variants | Crops, thumbnails, navigation images, masked views and other images reproducible from reference page images and recorded operations | Generate when needed for restoration or during the reading-room build; deploy reader variants as static files; local copies/caches are disposable, with no individual hashes |

Use **reference page image** consistently for the preserved raster layer. A
donated image may be decoded/resized into this layer; a PDF page is rasterized
into it. A small navigation image is a derivative, not a replacement for the
required reference page image. Batches reference shared images instead of
preserving another copy of the same page. Where genuinely different processing
profiles are needed, preserve each unique reference page image and record its
profile; a new batch does not itself justify a new image copy.

Keep derivative recipes in `archive/` with their reference page image identity,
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

### Reading-room build and deployment

```text
archive/reference page images + transformation recipes + restored content
    -> reading-room build
    -> generated crops/thumbnails and downloads in dist/
    -> deployment of static files
    -> visitors receive those static files
```

The build generates every required reader image variant before deployment.
The deployed reading room consists of static web pages, data and assets, with
no application backend or database. The existing Cloudflare Worker is only an
access/static-file bridge to Cloudflare **R2** storage. It does not render pages,
generate images or perform restoration. Visitors do not trigger cropping,
resizing or local archive access. The deployed site works with its static files,
independently of the local archive and cache.

**Do not offer or deploy `raw-ocr.zip` as a reading-room download.** Preserve raw
OCR, settings and other archival evidence under the archive policy. The sample
reader can still present individual regional OCR and corrected text/code
downloads. After the whole migration, delete existing OCR ZIP objects from R2
and verify their absence. Removal from storage is the final policy, rather than
a Worker filename block. Keep the upload exclusion so later builds/deployments
cannot reintroduce these objects. Any transitional Worker block is not the final
storage solution. No R2 object deletion is to be performed now under this plan.

Restoration tools may generate and cache variants as needed while work is in
progress. Reading-room builds may reuse such caches, but must also succeed from
reference page images and recipes with all variant caches empty. After a verified
deployment, local `work/` and `dist/` outputs may be cleaned without losing the
archive's ability to rebuild the site. Deployed static variants remain available
on the hosting service; disposable local output does not mean deleting the live
site's required assets.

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
   reproduce a historic PNG encoding. A separately named legacy compatibility
   export may retain the old contract where required. Permanent storage need
   not hold every expansion simultaneously.

The reading-room build resolves reference page images and recipes into static
image assets and static download files. The deployed reader references those
assets directly. Generation costs belong to the build, not visitor requests.
Preserve sufficient reference page image detail so generation does not become
an implicit resolution reduction.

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
- Identify reference page images separately from navigation images, processing
  variants and crops. Map each derivative to its reference page image and
  operations, including annotations currently present only in rendered views.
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
- Preserve existing OCR ZIPs temporarily during this isolated pilot. Inventory
  their members and identify unique evidence. This temporary copy is not a
  permanent object-store design; complete migration must retire the ZIP payloads.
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
- Store unique reference page images once. Replace ordinary crop/thumbnail payloads
  with the complete rendering recipes described above. Support a derived-asset
  record without an output hash; do not force generated images into the old
  file-pin schema. Preserve annotations as data and generate annotated views;
  retain unique image evidence until it has an equivalent reproducible record.
- Preserve OCR text, TSV, settings and reference page image/recipe bindings.
  Remove `raw-ocr.zip` from the new package contract and all export/build
  production. Neither the archive nor optional offline exports nor the reading
  room recreate it. Other software-attachment ZIPs are a separate content class.
- Adapt the reading-room build to consume the archive or materialized native
  exports and generate all required image variants and downloads into `dist/`.
  Deploy those files statically; do not add runtime image generation or archive
  access to visitor requests. Keep the existing Worker limited to access and R2
  static-file delivery. No application backend or reader redesign is part of
  this plan.
- Verify a clean reader build with empty variant caches and verify all deployed
  image/download links against the static build output.
- Keep comparison receipts permanently; put redundant rebuild expansions in
  `work/`, including those formerly written under archive checkpoint directories.

Deliverable: one real issue reproduced in both compact storage and conventional
export, with equal restored content, structures, assets and provenance. Retain
historical bytes while qualifying the new format; do not silently remove a
required `downloads` member from old article JSON. Migration to the explicit new
profile can retire stored derivative payloads after direct reconstruction
checks. Keep historical manifests as history; do not claim a regenerated PNG
matches an old encoded-file hash when only its pixels match. The new profile
does not require crop hashes to be carried forward or recalculated.

### A4 — Migrate existing archives in bounded groups

- Start with the two audited scan issues, then inventory/priority-selected PDF
  collections, followed by other archive families. Share objects across families
  where their bytes match; preserve source-specific identities and ownership.
- Before each cutover, preserve the old logical inventory, storage metadata,
  dependency graph and rollback journal. Confirm independent backup recovery.
- Validate an isolated restored tree with no access to the old live tree or
  `work/`/`dist/`; supply separately stored originals only for a rebuilding gate.
- Replace redundant physical expansions and recipe-backed derivative payloads
  only after preservation, reconstruction, backup/restore and reader compatibility
  gates pass. Preserve historical receipts and document the contract transition;
  do not weaken an old checker or rewrite its manifests to hide a mismatch.
- Report actual net allocated-space change, including object/manifests and
  rollback overhead. Retain rollback data until the migration is accepted;
  after whole-migration acceptance, retire the temporary OCR ZIP rollback
  payloads and opaque copies too. Historical metadata receipts remain.
- At final cutover, remove all `raw-ocr.zip` payloads from the archive and local
  reading-room outputs, and delete the deployed copies from R2. Inventory exact
  target keys before remote deletion and verify the remaining objects. Remove
  the transitional Worker filename block; upload exclusions prevent recurrence.
  This final cleanup is deferred until migration, not authorized to run now.

Deliverable: accepted per-group migration receipts with exact preservation and
actual savings, followed by collection reconciliation.

### A5 — Evaluate remaining representation costs

After whole-file deduplication and recipe-backed crops, measure PNG duplication
inside legacy ZIPs, full-page renders and other large unique representations.
Use ZIP member inventories to prove evidence coverage before retiring the
containers. Do not require recreation of historical compressed ZIP bytes or
retain opaque ZIP copies after whole-migration acceptance. Preserve historical
hashes as provenance records, not as a requirement to keep the container alive.

Evaluate further reference page image sharing and lossless encodings separately
from resolution changes. Hash preserved objects and use direct decoded-pixel checks
for representation pilots; do not introduce a per-crop hash requirement.
Preserve unique OCR observations even if rerunning OCR is possible.
Use the crop-quality pilot above before changing future recognition scale.
Do not assume the archive can be reduced to text plus coordinates.

Deliverable: measured optional optimizations with separate preservation and
quality acceptance; no blanket image conversion or evidence deletion.

## Acceptance and ongoing policy

An optimized archive must pass all of these gates:

- Every durable stored object remains byte-exact. Generated crops/thumbnails
  resolve from preserved reference page images and complete recipes, without
  per-variant hashes. Every ordinary image variant is disposable, and removing
  all variant caches leaves restoration content and generation ability intact.
  Historical native manifests remain intact as records; migrated packages state
  the new asset contract explicitly.
- Corrected text/code, native structures, source mappings, byte ranges, assets,
  uncertainty, failure history and review decisions remain unchanged.
- Native checks work without `work/`, `dist/` or donor storage. Full reconstruction
  dependencies are separately declared and recoverable.
- A clean restore from independent storage succeeds, including shared object
  closure, required metadata, schemas, recipes and runtime evidence.
- Tampered/missing objects and wrong package relationships fail validation;
  interrupted operations resume or roll back without damaging live data.
- The reading-room build consumes validated restored content, reference page
  images and recipes, and produces all required static images and downloads.
  It succeeds with empty caches; the deployed site requires no runtime image
  generation, application backend or access to the local archive. OCR ZIPs are
  excluded from reader downloads/publication. The reader remains a sample
  consumer and is not required to preserve or restore the archive.
- After the whole migration, no `raw-ocr.zip` files or opaque copies of their
  payloads remain in the archive, reading-room builds or Cloudflare R2. Builds
  do not generate them, deployments do not upload them, and the Worker needs no
  filename-specific block. All unique OCR evidence remains accounted for in the
  migrated records and reference page image/recipe model. This is a final
  migration gate, not an immediate cleanup instruction.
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
