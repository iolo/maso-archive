# maso-archive

An unofficial digital archive of the monthly magazine Microsoftware.

Restoration produces **reproducible, presentation-independent article and issue
packages in the project's own schema**. These preserve content, logical structure,
code, tables, figures and their relationships, together with source provenance,
corrections and explicit gaps or uncertainties. OCR text is one input to this work.
The web reading room is a sample presentation of the restored data.

Reproduction checks rebuild packages from pinned sources and reviewed inputs and
compare the resulting files. Availability labels such as `readable` describe
content availability; review status describes verification. Neither label alone
establishes a reproducible restoration or complete fidelity to the source.

**CD1, CD2, CD3 restoration and the combined reading room are implemented.**
The private reader provides issue/date-group browsing, library TOCs, Korean
article text, code downloads, figures, original attachments and metadata search.
Paper magazines remain authoritative; CD transcription has not been verified
against print.

For PDF restoration, start with the short [OCR handoff](PLAN-OCR.md).
Mapped Tesseract is the default; Qwen is opt-in assistance for difficult prose or
code, with explicit layout and coverage review. The handoff links consolidated
findings, metrics, commands and preserved [experiment history](docs/history/README.md).

March 1995 is complete as a canonical TOC JSON/assets restoration pass: **53
readable/sample-reviewed articles**, nineteen groups, seventeen references and one
eligible leaf with its body unlocated account for all ninety identities. All 545
pages and 530 original exclusions are accounted. The **17,909-file collection** at
`archive/pdf/1995-03/reference/` includes the verified donated cover and matches
independent/fresh-process exports from 82 natives and 21 assemblies. All 214 fresh
PDF tests pass. Full proofreading and human acceptance remain deferred; the FLC gap
does not prove original omission or missing extent. July 1995 is also complete as described below. The volunteer reader selection now includes all 21 completed issue passes.
See [March 1995 progress](docs/progress/9503.md) and private
`archive/pdf/1995-03/restoration/issue-closeout-01/handoff.json` for reproduction.

July 1995 is complete as a canonical TOC JSON/assets pass: 51 readable/sample-reviewed
articles, sixteen groups, 35 references and one unrecovered videotape/body outcome
account for 103 identities. Its **24,299-file collection** at
`archive/pdf/1995-07/reference/` reproduces exactly from 82 natives and 24 assemblies.
All 560 pages and 545 exclusions are accounted; the donated cover, source crops,
typed ranges, local resources, assets and 214 fresh PDF tests validate. Full
proofreading, human acceptance and videotape recovery remain unverified.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/issue-closeout-01/handoff.json` for private inputs,
check/reproduction/resume commands and limits. All 21 supplied issue passes now
have outcomes; collection-wide aggregation and handoff remain next. The volunteer reader includes both 1995 issues; CD source data remains unchanged.

March 1993 is complete as a canonical TOC JSON/assets restoration pass with an explicit
gap: 41 readable/sample-reviewed articles, seven groups, three section references and
one eligible leaf with its body unlocated account for all 52 identities. All 433 pages
and 25 original mixed-page exclusions are accounted. The **16,487-file standalone
collection** at `archive/pdf/1993-03/reference/` includes the verified donated cover and
matches independent/fresh-process exports from 66 regenerated natives and twenty
assemblies. All source-crop, range, local-resource, image/ZIP and preservation checks
pass, along with fresh 213 PDF tests. Full original recovery, full proofreading and
human acceptance remain unverified. No reader rebuild.
See [March progress](docs/progress/9303.md) and private
`archive/pdf/1993-03/restoration/issue-closeout-01/handoff.json` for reproduction and limits.

December 1992 is complete as a canonical TOC JSON/assets restoration pass with explicit
gaps: thirty readable/sample-reviewed articles, two partials, seven groups, three section
references and three unresolved identities account for all 45 entries. All 446 pages are
accounted. The **13,097-file standalone collection** at `archive/pdf/1992-12/reference/`
matches an independent export from 59 regenerated natives and fourteen actual assemblies.
Fresh 213 PDF tests and complete source-crop, range, local-reference, image/ZIP and scoped
preservation checks pass. The verified donated-cover thumbnail and provenance are included.
Three original-content gaps plus two related-reference gaps remain explicit; complete
original recovery, full proofreading and human acceptance are not claimed. No reader rebuild.
See the [December record](docs/progress/9212.md) and private
`archive/pdf/1992-12/restoration/issue-closeout-01/handoff-r02.json` for reproduction and limits.

August 1991 is complete as a data-only restoration pass: 28 readable/sample-reviewed
articles, five non-owning headings and two section references account for all35 identities.
All383 pages are accounted for. All9,272 JSON/assets files match an independent rebuild
from48 regenerated natives and16 actual assemblies;213 fresh tests pass. The donated
cover, reading indexes and bounded BASIC/CD1 sidecar are included. Full proofreading,
human acceptance and volunteer body/glyph work remain deferred. No reader rebuild.
See the [August record](docs/progress/9108.md) and private
`archive/pdf/1991-08/restoration/issue-closeout-01/reproduction.json`.

January 1988 is complete as a data-only restoration pass: 36 readable/sample-reviewed
articles, 14 non-owning headings and one explicit unresolved survey entry. All 8,360
JSON/assets files match an independently regenerated export; 213 fresh PDF tests pass.
The original survey reference175 remains unresolved; full proofreading and human
acceptance remain pending. This issue is separate from the existing reader snapshot.
See the [January record](docs/progress/8801.md), [current PDF status](PROGRESS-PDF.md)
and private `archive/pdf/1988-01/restoration/issue-closeout-01/reproduction.json`.

## What to keep

| Directory | Purpose | Preserve? |
| --- | --- | --- |
| `metadata/` | Tracked IDs, catalog records, decisions and provenance | Yes; commit to Git |
| `archive/` | Completed restorations, ongoing work, corrections, recipes, raw OCR, evidence and toolchains | Yes; back up separately |
| `work/` | Verified reproducible caches and temporary processing | Disposable after the task finishes |
| `dist/` | Generated reading rooms and optional deployment snapshots in `dist/releases/` | Disposable; no archival retention required |

Keep original PDFs, ISOs, extracted source files, donated covers and TOCs too.
A completed article does **not** make its restoration evidence disposable.
Reading-room releases are deployment outputs, not restoration archive material.
The volunteer reader builds from preserved CD, PDF and scan restorations and their selection records.
`data`, `private`, `build` and `output` are compatibility links for older recipes.
Use the canonical directories above for new work. See [storage and recovery](docs/STORAGE.md)
for the issue layout, retention rules and reader restore command.

After saving a restoration checkpoint and finishing its jobs, use
`make clean-session` to preview temporary-output cleanup, then
`make clean-session CLEAN_ARGS=--apply` to remove those outputs. Optional reader
and cache cleanup is documented in [session cleanup](docs/STORAGE.md#session-cleanup).

## Read the archive

Anyone can browse 176 volume and CD catalog entries in the public edition.
The December 2, 2026 build has 5,030 article excerpts and 29 metadata-only
records. Each excerpt contains up to three paragraphs and 1,000 characters.
The volume list shows small cover thumbnails on 173 entries. [Open the public excerpt reading room](https://maso-archive-reading-room-excerpt.iolo.workers.dev/)

The December 2 volunteer build has **5,059 records** from all three CDs
(3,386), 21 PDF volumes (784) and 23 JPEG scan volumes (889). The March 1984
contents link to both restored editions. Each scan volume has a page selector
for its covers, original page images and supplementary readings.

```sh
python3 -m http.server 4189 --bind 127.0.0.1 --directory dist/reading-room-volunteer-20261202
```

Open [the volunteer reading room](http://127.0.0.1:4189/#/review).
Filter by source, issue, personal review status, title or author. Open a PDF or JPEG
article's scan comparison to review regions beside corrected text and original
OCR. **검토 메모** autosaves feedback locally; download the JSON and pass it to
the coordinator. Nothing is submitted automatically or marked officially accepted.
Browser data is specific to the host/port and should be exported before clearing it.

Volunteers can use their existing private share link for the December 2
deployment. Retrieve it locally with
`.venv/bin/python tools/reading_room/deploy_cloudflare.py --show-link`.
[Volunteer deployment receipt](metadata/catalog/reading-room-cloudflare-2026-12-02.json)

The default volunteer build directory is `dist/reading-room-volunteer/`. It uses relative
asset and data URLs and works with ordinary static servers, including Python's
`http.server` and `npx serve dist/reading-room-volunteer -l 4189`; Vite is only
needed to build it. Rebuild the UI with
`make build-volunteer-reading-room`; validate its data with
`make check-volunteer-reading-room PYTHON=.venv/bin/python`. Reproduction, frozen inputs,
and private static hosting are described in the [reading-room guide](docs/READING-ROOM.md).
The [Cloudflare deployment guide](docs/DEPLOY-READING-ROOM.md) includes a resumable
uploader and a Worker for sharing the collection through an unlisted URL.
Earlier private previews and the CD-only baseline remain available below.

With the prepared private data, start the existing build:

```sh
cd web
npm run preview
```

Open the local address printed by Vite. The static site is in
`dist/reading-room-cd/`; it needs HTTP hosting for JSON requests, with no backend,
database or runtime extraction. It is not a direct `file://` application.

To regenerate it from the completed private references, use Python 3.11+ with
`requirements.txt` installed and Node.js 20.19+ (20.x) or 22.12+:

```sh
cd web && npm ci && cd ..
make export-reading-room
make check-reading-room
make build-reading-room
cd web && npm run preview
```

The export requires `archive/cd1/reference/`, `archive/cd2/reference/`,
`archive/cd3/reference/`, the pinned `archive/toc/current/` snapshot and CD1 reviewed issue
packages. It verifies the inputs and stages a checked replacement before
updating the reader. A Git checkout alone does not contain publisher sources or
finished private outputs. See the [reading-room guide](docs/READING-ROOM.md) for
input details, synthetic demo, development, routes and nested hosting.

Without private inputs:

```sh
cd web && npm ci && cd ..
make demo-reading-room
cd web && READING_ROOM_OUTPUT=dist/reading-room-demo npm run preview
```

Donated covers go in private `covers/` as `YYMM.jpg` (for example `8311.jpg`).
Exports generate JPEG thumbnails bounded by 480 × 640 pixels for the bookshelf
and issue page. Donated images take priority over verified PDF covers, then
placeholders. Originals stay unchanged and must never be committed or served.
See [adding covers and retiring legacy JPEGs](docs/READING-ROOM.md#add-or-replace-cover-images).

## Delivered coverage

| Source | Navigation groups | Candidates | Readable texts | UTF-8 listings |
| --- | ---: | ---: | ---: | ---: |
| CD1 | 122 library issues, 72 with CD1 bodies | 1,088 | 1,080 | 3,125 |
| CD2 | 12 native date groups | 1,330 | 1,330 | 87 |
| CD3 | 18 native groups | 968 | 968 | Inline code stays in article text |
| Combined | 152 | 3,386 | 3,378 | 3,212 |

The archive target is November 1983–December 1995 (146 monthly issues).
The canonical TOC uses donated printed TOC images and the National Library
transcription as its [primary sources](docs/TOC-IMPORT.md#source-priority).
CD and PDF article records retain their own source metadata and reviewed links.
`TOC.md` now covers all 146 issues through December 1995, with 7,110 entries,
including the additional National Library TOCs for 1994–1995. The pinned reader
catalog still covers 122 issues through December 1993, with 5,299 entries after
the owner’s manual corrections; the new source entries await a separate catalog
migration. The 152 navigation groups are
**not 152 distinct verified printed issues**: CD2/CD3 keep their own identities,
overlapping dates and CD3's
anomalous 1994/1996 labels and undated group. No later TOC associations were
invented. The combined media index has 9,990 group/resource records, including
unavailable states; CD2/CD3 supply 1,837 original attachment links.

The reader also includes 239 donated TOC pages as reduced images, including a
separate gallery for the 24 issue sets from 1994–1995. The original scans and OCR
stay private. [TOC comparison results](docs/TOC-RESTORATION.md#reviewed-donation-results--2026-09-30)
record 420 historical visual findings. The owner’s subsequent catalog corrections
are imported through the [reviewed identity migration](docs/TOC-IMPORT.md#owner-correction-migration--2026-10-01).

All three standalone references remain available:

| Reference | Private entry point | Reproduction and coverage |
| --- | --- | --- |
| CD1 | `archive/cd1/reference/index.html` | [CD1 guide](docs/CD1-READABLE-REFERENCE.md) |
| CD2 | `archive/cd2/reference/index.html` | [CD2 guide](docs/CD2-READABLE-REFERENCE.md) |
| CD3 | `archive/cd3/reference/index.html` | [CD3 guide](docs/CD3-READABLE-REFERENCE.md) |

The reading room includes all three discs. Its CD2/CD3 source links also expose
supplemental texts, biographies and unassigned-media shelves, outside the article
counts. CD1's historical strict packages and earlier retry results remain intact.

## Known limits

- CD1 retains eight unresolved article boundaries, 33 texts with localized gaps,
  and 1,111 deferred distinct images with original links.
- CD2 has 220 success and 1,110 partial outcomes; CD3 has 792 success and 176
  partial outcomes. Partial can mean a text, media, attachment or metadata
  exception; readable bodies are retained.
- **HELPDECO misreads CD3's font character-set byte as double underline.** The
  current display workaround removes CD3 underlining in the reader and standalone
  pages. The decoder is unpatched; generated RTF/source flags retain the defect,
  and genuine underline is also suppressed. See the
  [bug record and deferred correction](docs/CD3-HELPDECO-UNDERLINE-BUG.md).
- Complete cover coverage, print verification, corrected transcriptions, further TOC matching,
  independent backup/restore verification and publication remain future work.
  Search covers metadata, not full article text.

The completed implementation is a private reading/restoration reference. Original
ISOs, decoder probes, recovered bodies/assets, generated sites and browser
artifacts are excluded from Git. No public deployment was performed.

PDF restoration is a separate JSON/assets campaign. November 1983; February,
March, May, June, July, August, September, October and December 1984; and February,
March and October 1985 are complete. March 1984 retains one missing-source terminal
partial; no April PDF was supplied. October 1985 accounts for all 39 canonical
entries: 35 readable, assistant sample-reviewed articles and four non-owning headings.
All 268 source pages are classified and the donated cover is verified. Its index is
`archive/pdf/1985-10/reference/issue.json`; the whole-issue report is
`archive/pdf/1985-10/evidence/issue-closeout/report.json`. All 9,031 files match the
independent rebuild, including 9,025 exact selected-package files; fresh 213 tests pass.
Human acceptance/full proofreading, source bytes/spacing/glyph counts, claims,
execution and independent backup recovery remain unverified. Volunteer body/glyph/
diagram-label work and the batch32/46 timing supplements remain explicit. No reader
rebuild followed this closeout. See the [PDF plan](PLAN-PDF.md),
[issue progress](docs/progress/README.md) and [successor handoff](docs/SUCCESSOR-NOTES.md).

November 1985's canonical TOC restoration pass is complete: 39 readable articles,
six non-owning headings and one explicitly unresolved Software Contest entry among
46 identities. The JSON/assets collection has 9,644 files, independently identical;
all 39 packages were regenerated into 9,638 exact files. All 266 pages are accounted,
the donated-cover thumbnail is verified, and fresh 213 tests pass. Original errors
and uncertainties remain; full proofreading and human acceptance are unverified.
No HTML or reader rebuild. Logs and documentation use English.
See [the November progress log](docs/progress/8511.md).

## Validation and handoff

Donated-scan restoration is tracked separately in
[PLAN-SCAN-RESTORATION.md](PLAN-SCAN-RESTORATION.md). The whole March 1984 issue
now has 38 complete native articles, six non-owning headings and dispositions for
all 273 supplied images. Its 7,940-file export reproduces exactly; see the
[whole-issue handoff](docs/SCAN-RESTORATION-1984-03-WHOLE.md). Original PDF and
supplementary outcomes remain preserved.

```sh
make test-reading-room    # Python adapter tests, Vitest, TypeScript and build
make check-reading-room   # Prepared private data: inventory, hashes and links
```

Per-disc checks are `make check-cd1-reference`, `make check-cd2-reference` and
`make check-cd3-reference`; prerequisites and rebuild commands are in their guides.
`make check` runs the broader historical Python suite when relevant to a change.
Focused tests and real-browser checks cover article/media navigation, search,
downloads, missing states and mobile reading. Checks establish extraction
consistency and usability, not agreement with print.

- [Current successor handoff and deferred work](docs/SUCCESSOR-NOTES.md)
- Completed plans: [CD1](PLAN-CD1.md), [CD2](PLAN-CD2.md), [CD3](PLAN-CD3.md),
  [reading room](PLAN-reading-room.md)
- [Chronological implementation and validation record](PROGRESS.md)
- Source maps: [initial inspection](docs/SOURCE-INVENTORY.md),
  [CD1 extraction](docs/CD1-EXTRACTION.md), [CD2](docs/CD2-SOURCE-MAP.md),
  [CD3](docs/CD3-SOURCE-MAP.md)
- [Optional physical-magazine and backup tasks](docs/OFFLINE-TASKS.md)
- Historical foundations: [TOC import](docs/TOC-IMPORT.md),
  [donated TOC images and read-only OCR comparison](docs/TOC-RESTORATION.md),
  [strict v1 package contract](docs/READING-ROOM-CONTENT-V1.md),
  [CD1 19b checkpoint](docs/CD1-OEM-PASS.md),
  [original reading-room PRD](PRD-reading-room.md),
  [design reference](docs/DESIGN-REFERENCE.md)
