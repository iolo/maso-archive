# Progress

## 2026-12-08 — Published paper source listings in the volunteer reading room

The hosted index covers 6,237 paper listings in 997 articles. In the April 1984 휴식의 시간 browser pilot, both Copy and Download reproduced the 11,024-byte List 2 export. The deployment rotated the volunteer share link and verified the previous link returned HTTP 404. [Deployment receipt](metadata/catalog/reading-room-cloudflare-2026-12-08.json)

## 2026-11-25 — Published the combined volunteer reader

Published the November 25 build to the existing volunteer share link. The hosted catalog has 5,059 article records, including 889 JPEG restorations across 23 volumes. The January 1987 volume now has 41 linked articles alongside its 49 contents entries. A browser check opened 붓한자루 from the volume screen and displayed the restored text. [Deployment receipt](metadata/catalog/reading-room-cloudflare-2026-11-25.json)

## 2026-11-25 — Volunteer deployment catalog mismatch

The hosted catalog matched the November 8 CD/PDF catalog byte for byte, with 4,170 articles and zero JPEG articles. The hosted December 1987 contents document contained zero articles, and its scan page index returned HTTP 404. The November 25 local catalog contained all 5,059 records, including 37 from the December 1987 scans.

Updated the deployment guide to use the same full export for preflight and publication. The uploader now checks the staged catalog against the selected scan volumes and their article counts. Hosted verification compares each scan volume’s contents and page index with the local files. The real CD/PDF-only export failed the new preflight as expected. All 17 uploader tests and 11 Worker tests passed. [Deployment guide](docs/DEPLOY-READING-ROOM.md)

## 2026-11-25 — Local volunteer build with all restored sources

Built and verified `dist/reading-room-volunteer/` for local review. Its 5,059 records include 5,051 texts and 4,197 listings. The scan page browser includes 960 supplementary readings and all 5,822 supplied source images across the 23 scan volumes. Verified all 415,784 files in the data inventory, including the manifest. Browser checks covered each source collection, separate March 1984 PDF and JPEG article routes, a JPEG review region and the December 1987 unlisted Apple LIST feature. [Local build receipt](metadata/catalog/reading-room-volunteer-2026-11-25-local.json) · [Build guide](docs/READING-ROOM.md)

## 2026-11-25 — Combined volunteer reader catalog and page browser

Added all 889 selected JPEG article packages to the CD/PDF catalog and matched all 5,059 resulting source records against their archive identities. March 1984’s two editions have separate review routes, region images and notes. The page browser exposes the covers, full pages and supplementary readings from each scan volume. Browser checks opened all five source types and the December 1987 Apple LIST supplement. The reader test suites passed 83 Python tests and 31 web tests, with three fixture-dependent Python tests skipped. [Local build guide](docs/READING-ROOM.md)

## 2026-11-25 — Volunteer reading-room input selection

Rebuilt and checked the three CD collections and all 21 PDF restoration passes. The baseline has 3,386 CD records and 784 PDF articles. Selected 23 native JPEG volumes by their restoration and migration receipts, covering 889 article packages and 5,822 source images. The March 1984 volume has both a PDF and a JPEG edition. The February 1984 donation has an image inventory and its restored articles come from the PDF pass. [CD/PDF selection](metadata/catalog/reading-room-volunteer.json) · [JPEG volume selection](metadata/catalog/reading-room-jpeg-volumes.json)

## 2026-11-08 — July 1995 issue closeout

July's canonical TOC JSON/assets restoration pass is complete: **51 readable,
sample-reviewed articles**, sixteen groups, 35 non-owning references and one
announced videotape supplement with unrecovered media and an unlocated printed
instructional body account for all **103 identities**. There are no partials or
pending eligibility decisions. All 560 physical pages, 326 body pages, 328 owner/page
assignments and 545 exclusions are accounted. The donated cover is verified.

The **24,299-file standalone collection** at `archive/pdf/1995-07/reference/`
reproduces byte-for-byte in a fresh process from 82 regenerated native packages,
24 original-adapter assemblies and regenerated cover/gap companions. All 24,126
selected article files remain exact. Validation covers 6,167 source crops, 5,683
OCR settings, 607,760 typed ranges and 269,550 native source pairs in 106 contexts.
All 82,718 local resource references, 35 parent anchors, 6,166 distinct images,
106 ZIPs and 39,745 ZIP members pass. All 214 fresh PDF tests and 25 accounting
rejection cases pass. Ten failed closeout-helper attempts are retained; no OCR,
new source correction or package modification occurred.

Preservation covers 106,677 prior July files, 153 classification pins, thirty core
modules, thirty frozen assembly files, three OCR adapters, the figure repair
helper, 336 global cover files, 38,805 CD reference files and 1,575 retained native
CD3 extraction files. The historical CD3 ISO is absent at its recorded path;
its fingerprint is retained without a fresh ISO-verification claim. Incomplete
donated TOCs, the batch-25 timing exception, source-linked glyph/spacing uncertainty,
unverified program execution, full proofreading and human acceptance remain explicit.
The videotape gap does not establish original omission, absolute absence, format,
duration, missing-page count or a CD3 association.

Next: PLAN-PDF steps 13–14 reconcile the complete collection across all 21 supplied
issues and finish the collection-wide regression/handoff. That aggregation is
separate from July's issue pass. No reader rebuild or deployment is included.
Private reproduction commands and limits are in
`archive/pdf/1995-07/restoration/issue-closeout-01/handoff.json`; final committed
preservation/cleanup evidence is in the same closeout directory.

## 2026-11-07 — July Visual Basic SDK complete assembly

July batch 60 actually assembles complete VB SDK0053 across PDF419–429/printed
408–418 from two immutable natives. All533 selected,independent and fresh-process
files match,including all524 independently regenerated native files. SetImeMode
joins424 to425 using its existing serialization LF exactly once;no extra blank,
word splice or physical-code-row splice. All99 source blocks remain in98 combined
blocks,with137 exact crops,123 original OCR outcomes,14 original visuals and
seven unique literal captions. Reading order retains911 rows and912 regional fragments.

All11,909 native metadata occurrences,including seven earlier-native ranges,
project into the complete article. All23,877 current ranges and115,740 scalar
values validate against original text and metadata. Seventeen join groups retain
25 boundaries,including the original dropcap zero join and DrowSysInfo page wrap.
Eight prose listing references now resolve to their original listing bodies.
Two retained metadata revisions correct root IME section reading order and isolate
it from historical native metadata;all text,listing,image and native files remain
byte-identical. Both earlier assemblies and adapter versions remain preserved.

Twenty-nine combined code blocks retain690 physical rows,36 blanks,seven Korean
comments,59 English comments,five Korean strings,one omission,six explanatory
prefixes and five circled callouts. Three numbered listings retain303 rows,
thirteen blank payloads and duplicate132. exehdr output retains35 unsorted export
rows and two segment rows. The directory retains14 rows,28 filenames,two headers
and four duplicated names. All68 glyph candidates and printed errors remain.
Source author 전성욱 and separate editor 박은숙 retain their roles;all three
screenshot/caption mismatches remain literal. Prose ends426 and listings429;
adjacent418/430 advertisements are excluded.

All78 invalid cases reject and214 fresh PDF tests pass. All48,814 earlier July
files,thirty core modules,fifteen prior adapters and72 classification pins remain
exact. The new selected frozen adapter is batch60/vbsdk_adapter_r03.py,bringing
the current count to sixteen. One canonical task,zero newly mapped pages and
seven reused source lookups remain within limits. No new OCR or source correction.
Canonical groups0051/0052 and ancestor forum0043 remain unchanged and incomplete.

Totals: twenty-six readable articles,zero partials,ten groups,seventeen references
and50 unresolved identities. Next: verify0054, Win32를 뛰어넘자[마지막회] : 컨트롤의 사용,
from its observed PDF431/printed420 opening,then restore at most six mapped pages.
Its full extent remains unverified. Whole July560-page accounting,cover and
standalone JSON/assets closeout remain pending. Incomplete donated TOCs,full
proofreading,human acceptance,exact source bytes and historical execution remain
explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July Visual Basic SDK final pages

July batch 59 preserves article0053 final PDF425–429/printed414–418 as a second
immutable native. All eleven source pages419–429 now exist across two packages;
actual article assembly remains a separate checkpoint. Prose ends426, listings
continue through429, and following430 is advertising.

All207 selected, independent and fresh-process files match. All57 pixel-exact
crops,47 original OCR outcomes,34 blocks,491 reading/regional rows and7,240 typed
ranges validate. Ten original images retain five unique literal captions,
including seven listing panels and the CHARMODE-captioned SysMonitor graph.
Seven local join groups preserve thirteen boundaries. Earlier title, author,
series and incoming SetImeMode ranges retain their original package namespace.

Eleven code blocks retain421 physical rows,nine blank rows,49 English comments
and five Korean string occurrences,including mixed-script 入出力. Three numbered
listings retain303 physical rows and thirteen blank payloads;both printed132
occurrences remain distinct. Listing2 is exehdr output,with two segment rows and
35 unsorted export ordinals,not program line numbers. The directory retains14
physical rows,28 filename cells,two repeated headers and four duplicated filenames.
Separate editor 박은숙 is preserved. Sixteen glyph occurrence candidates and
literal System Infomation,GrahpBoard,DrowSysInfo and WINDOWAPI remain source-linked.

Three pre-OCR maps retain24 crop-bound repairs. All47 drafts were read before
one prospective source pass. One retained within-pass refinement adds two source
paragraph separators;zero retries,post-OCR crop changes or post-pass text changes.
All52 invalid cases reject. All48,054 earlier July files,thirty core modules,
fifteen frozen adapters and72 classification pins remain exact;the unchanged214-test
batch56 baseline is reused. One canonical task,five mapped pages and two outside
lookups remain within limits. Groups0051/0052 and ancestor0043 remain unchanged.

Totals: twenty-five readable articles,one partial,ten groups,seventeen references
and50 unresolved identities. Next: actually assemble419–429 from the two immutable
natives,joining incoming SetImeMode with one LF and preserving all original contexts.
No word or physical-code-row splice is required. Whole July560-page accounting,
cover and standalone JSON/assets closeout remain pending. Incomplete donated TOCs,
full proofreading,human acceptance,exact source bytes and historical execution remain
explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July Visual Basic SDK opening

July batch 58 preserves article0053, 비주얼 베이직에서의 SDK 함수 호출,
opening PDF 419–424/printed 408–413 as an immutable partial native. Its complete
extent 419–429 is verified: prose ends426, but listings1–4 continue through429;
430 is advertising and the next article opens431. Five final pages and actual
assembly remain separate checkpoints.

All317 selected, independent and fresh-process files match. All80 pixel-exact
crops,76 original OCR outcomes,65 blocks,420 reading rows,421 regional rows and
4,662 typed ranges validate. Four original images retain two literal captions.
The SYSINFO/SYSMON captions remain beside their mismatched pictured programs;
source author 전성욱, affiliation, four-row deck and original title/banner remain.
Nine groups retain eleven boundaries, including the drop cap joined once and
the DrowSysInfo code wrap across423–424 with its original LF.

Nineteen code blocks retain269 physical rows,27 blanks,seven Korean comments,
ten English comments,one colon omission,six Korean explanatory prefixes and five
circled callouts. The INI sample, six explained steps, resource functions,
repeated SYSHEAPINFO declarations and distinct initialization examples remain
separate. Printed IMI/CRTL filenames, SystermInit, duplicate declarations,
486-to-386 output, Standard Mode and DrowSysInfo are not repaired. Fifty-two
glyph occurrence candidates retain their original crops. SetImeMode remains
explicitly incomplete at424, continuing425 after a complete physical code row.

Two pre-OCR maps retain thirteen crop-bound repairs. All76 initial drafts were
read before one source correction pass; zero OCR retries, within-pass saved-text
refinements, post-OCR crop changes or post-pass text changes. All51 invalid cases
reject. All47,019 earlier July files,thirty core modules,fifteen frozen adapters
and72 classification pins remain exact; the unchanged214-test batch56 baseline
is reused. One canonical task,six mapped pages and eight outside lookups remain
within limits. Canonical groups0051/0052 and forum0043 remain unchanged and incomplete.

Totals: twenty-five readable articles,one partial,ten groups,seventeen references
and50 unresolved identities. Next: restore PDF425–429/printed414–418 as a separate
immutable native, then actually assemble419–429. Preserve the incoming SetImeMode
LF join, final prose/editor, directory and numbered listings without deduplicating
examples or repairing printed errors. Whole July560-page accounting,cover and
standalone JSON/assets closeout remain pending. Incomplete donated TOCs,full
proofreading,human acceptance,exact encoded bytes and historical execution remain
explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July serial and Windows headings

July batch 57 classifies0051 연재 and0052 윈도우즈 as non-owning groups.
Canonical0051 has one direct subgroup0052 and six descendants;0052 has five
article children0053–0057. Original titles,parent links and null folios remain.
Neither heading receives article text,pages,an inherited folio or a restoration
package. Classification does not complete either family or ancestor forum0043.

Source article0053 opens PDF419/printed408 with 비주얼 베이직과 윈도우즈[1],
title 비주얼 베이직에서의 SDK 함수 호출 and author 전성욱. Its419/421 headers
read 연재강좌;420/409 carries 프로그래밍포럼. Article0054 opens431/420 with
Win32를 뛰어넘자[마지막회],title 컨트롤의 사용 and author 김종원. Canonical
연재 is not rewritten as the printed 연재강좌. No standalone 윈도우즈 banner
was observed on these reviewed pages;the subgroup follows the canonical hierarchy,
without claiming its absence throughout the issue. Complete article extents remain
unverified. Prior417 ends MDB;418 is advertising.

All thirteen selected,independent and fresh-process classification files match.
Ten pixel-exact crops retain banners,titles,credits and folios. Fifty invalid
hierarchy,ownership,completion,source-reading and glyph-certainty cases reject.
One retained metadata revision explicitly marks a historical Hangul product glyph
in0054's affiliation as uncertain;the first export,readings and source pixels
remain unchanged. This does not affect the unambiguous author name 김종원.
All46,946 earlier July files,thirty core modules,fifteen frozen adapters and69
previous classification pins remain exact. The unchanged214-test batch56 baseline
is reused. Two canonical tasks,three mapped evidence pages419/420/431 and three
outside lookups417/418/421 remain within limits. No new OCR or source correction.

Totals: twenty-five readable articles,zero partials,ten groups,seventeen references
and51 unresolved identities. Seventy-two classification pins are now required for
issue closeout. All five leaf article restorations and forum reconciliation remain
pending;classification does not inflate readable coverage.

Next: verify article0053's complete source extent from observed419/408 opening and
420–421 continuations. The next article opens431/420,but that does not establish
0053's ending. Restore an opening native of at most six mapped pages after boundary
review;defer any remaining pages and actual assembly to separate checkpoints.
Whole July560-page accounting,cover and standalone JSON/assets closeout remain
pending. Incomplete donated TOCs,full proofreading,human acceptance,exact encoded
bytes and historical execution remain explicit limits. No automatic CD3 association,
reader rebuild or deployment.

Evidence: `archive/pdf/1995-07/restoration/batch-57/validation.json`,
`reproduction.json`, `source-reviewed.json` and `handoff.json`.
Selected classification: `archive/pdf/1995-07/classifications/batch-57-r02/`;
original `batch-57-r01/` remains retained.

## 2026-11-07 — July MDB assembly

July batch 56 actually assembles MDB0050 across PDF 405–417/printed 394–406.
All 1,022 selected, independent and fresh-process files match, including all
1,013 independently regenerated native files. One LF joins PCX steps1–3 on416
to step4 on417. No opening-to-continuation word or code-row join is introduced.
The two printed OnFilter examples and separate AVI signature/call remain distinct.

All 261 pixel-exact crops, 242 original OCR outcomes, 220 source blocks projected
into 219 assembled blocks, nineteen images and eleven literal captions validate.
The assembly retains 922 reading rows and 923 regional rows. All 7,283 native
metadata occurrences, including seventeen earlier-native ranges, project into
14,597 current ranges; 68,351 scalar values are independently checked. Native b
references a; native c references a and its nested incoming context references b.
All original metadata and creation-time partial declarations remain immutable.

All 321 physical code rows, eighteen blank rows, 74 Korean comments, seven English
comments, 24 printed omissions and seven unprefixed Korean explanatory rows remain.
Nineteen join groups retain 23 boundaries, including the opening zero-separator
drop-cap. Three table contexts retain five blank cells; the two-panel directory
retains37 rows and78 nonblank cells. Twenty tab-order numbers, two source authors,
unassigned portrait order, separate editor 박재곤 and82 glyph candidates remain.
Filename-column suffixes, repeated cells and printed anomalies are unchanged.
Canonical parent forum0043 remains unchanged and incomplete.

All 63 invalid cases reject; all 214 fresh PDF tests pass. All 45,879 earlier July
files, thirty core modules, fourteen prior frozen adapters and69 classification
pins remain exact. The new MDB adapter is the fifteenth frozen adapter. One task,
zero mapped pages, seven outside lookups, no new OCR or source correction.
Totals: twenty-five readable articles, zero partials, eight groups, seventeen
references and 53 unresolved identities.

Next: review canonical headings0051 연재 and0052 윈도우즈 against source evidence
and their existing child hierarchy, within the two-task limit. Do not invent group
bodies or complete forum0043 while descendants remain pending. Then restore the
remaining eligible July articles. Whole July560-page accounting, cover and standalone
JSON/assets closeout remain pending. Incomplete donated TOCs, full proofreading,
human acceptance, exact encoded bytes and historical execution remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.

Evidence: `archive/pdf/1995-07/restoration/batch-56/assembly-audit.json`,
`reproduction.json`, `assembly-negative-checks.json` and `handoff.json`.
Selected assembly: `archive/pdf/1995-07/packages/article-mdb-r01/`.

## 2026-11-07 — July MDB final page

July batch 55 preserves MDB0050 final PDF 417/printed 406 as a third immutable
partial native. All thirteen source pages 405–417 are now preserved across three
natives; actual article assembly remains required. Final PCX step4 follows steps1–3
on416, without a word or code-row split. The conclusion, ending emblem, separate
editor 박재곤 and two-panel file directory precede the excluded lower advertisement.
Following418 is a full-page advertisement. Canonical parent forum0043 remains unchanged.

All 59 selected, independent and fresh-process files match: fifteen pixel-exact
crops, twelve OCR outcomes, twelve blocks, 92 reading/regional rows and 497 current
typed occurrences. Earlier title, authors and series retain opening-native ranges;
incoming PCX steps retain their continuation-native namespace. Three originals
retain the ending emblem and both table panels; none has an invented caption.

The directory retains 37 data rows: eleven in the left panel and 26 in the right.
Seventy-four data cells and four physical header cells are nonblank. Repeated
descriptions remain separate source occurrences. BMP, PCX and 3D suffixes remain
in the printed filename column; RES MDB. retains its space and terminal period.
The conclusion's sample-picture list still includes WAV and its icon extension
remains ICM. One localized lview16/1view16 candidate remains source-linked.
The monthly disk1 and online-service heading does not establish media availability
or an automatic CD3 association. No new code or internal joins occur in this native.

All twelve drafts were read before one prospective source pass. Two pre-OCR maps
retain twelve margin adjustments. Zero retries, within-pass refinements, post-pass
changes or post-OCR crop changes. All twelve text regions use kor+eng, OEM1/PSM6,
one thread and a 3000-pixel long edge. All 47 invalid cases reject. All 45,655 earlier
July files, thirty core modules, fourteen frozen adapters and 69 classification
pins remain exact. The unchanged 214-test batch51 baseline is reused. One task,
one mapped page and two outside lookups remain within limits. Totals remain
twenty-four readable articles, one partial, eight groups, seventeen references
and 53 unresolved identities.

Next: actually assemble MDB PDF 405–417/printed 394–406 from the three immutable
natives. Join pcx-steps-a in native b to pcx-step4 in native c with one LF. No
opening-to-continuation join is required. Preserve all existing joins, tables,
code rows, blank rows, omissions, comments, glyph candidates and earlier-native
range namespaces. Retain the two distinct OnFilter examples and separate AVI
signature/call. Whole July560-page accounting, cover and standalone JSON/assets
closeout remain pending. Incomplete donated TOCs, full proofreading, human
acceptance, exact encoded bytes and historical execution remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July MDB continuation

July batch 54 preserves MDB0050 continuation PDF 411–416/printed 400–405 as a
second immutable partial native. Opening 405–410 remains unchanged. Twelve of
the thirteen verified source pages are now preserved; final 417 and actual
405–417 assembly remain required. Canonical parent forum0043 is unchanged despite
alternating 원리구현 and 프로그래밍포럼 running headers.

All 447 selected, independent and fresh-process files match: 111 pixel-exact crops,
109 OCR outcomes, 101 blocks, 466 reading/regional rows and 4,419 current typed
occurrences. Earlier title, title regions, authors, series and incoming heading
remain linked to immutable opening-native ranges. Two original screenshots retain
two literal captions and twenty separately mapped tab-order numbers. Their
different orders, independent tip3/tip4 contexts and all eight joins remain.

Twenty-seven code blocks retain 33 physical regions and 287 physical rows,
including eighteen blank rows, 58 Korean comments, six English comments, twenty
omission rows and seven unprefixed Korean explanatory rows. Abbreviated and expanded
OnFilter examples remain separate. AVI signature415 does not join to the separate
call416 across intervening prose. Printed swich, size(Buffer), pDec, Oder, missing
semicolon and double period remain literal; no code repair or execution claim.
Sixty-nine localized candidates retain bracket/brace and l/1 ambiguities.

All 109 drafts were read before one prospective source pass. Two pre-OCR maps
retain 111 adjustments. Zero OCR retries, within-pass refinements, post-pass
changes or post-OCR crop changes. Thirty-three code regions use eng and 76 other
text regions use kor+eng, OEM1/PSM6, one thread and a 3000-pixel long edge.
All 56 invalid cases reject. All 44,234 earlier July files, thirty core modules,
fourteen frozen adapters and 69 classification pins remain exact. The unchanged
214-test batch51 baseline is reused. One canonical task, six mapped pages and two
outside lookup pages remain within limits. Totals remain twenty-four readable
articles, one partial, eight groups, seventeen references and 53 unresolved identities.

Next: restore MDB final PDF 417/printed 406, then actually assemble 405–417.
The PCX steps 1–3 on416 continue with step4 on417; preserve the list continuation
with one LF, without a word or code-row join. Keep the final conclusion, editor
and file directory separate from the lower advertisement. Preserve both existing
natives, all source anomalies and occurrence-specific candidates. Whole July
560-page accounting, cover and standalone JSON/assets closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact encoded bytes
and historical execution remain explicit limits. No automatic CD3 association,
reader rebuild or deployment.

## 2026-11-07 — July MDB opening

July batch 53 preserves MDB0050 opening PDF 405–410/printed 394–399 as an
immutable partial native. The complete article spans PDF 405–417/printed 394–406;
remaining 411–417 and actual assembly require later checkpoints. Source title
ODBC 기반 멀티미디어 데이터베이스 MDB, series C 파워 프로그래밍 and authors 배성은,
이기환 retain their roles. Odd-page headers read 원리구현; even-page headers read
프로그래밍포럼. Canonical parent forum0043 remains unchanged and incomplete.

All 507 selected, independent and fresh-process files match: 135 pixel-exact crops,
121 OCR outcomes, 107 blocks, 364 reading rows and 2,350 typed occurrences.
Fourteen original visuals retain nine literal captions, eight screenshots and an
unlabeled two-person portrait. Two title regions and the six-row deck remain separate;
the intro dropcap joins once without a separator. Ten join groups retain fourteen
boundaries, including prose around the independent JPEG sidebar. Two tables retain
five blank cells: one runtime requirement and four schema lengths. The schema has
thirteen field rows, four merged table names and 57 nonblank cells including headers.
Its three repeated TCount descriptions remain separate source occurrences.

Six code groups preserve 34 physical rows, sixteen Korean comments, one English
header-guard comment and four omission rows. Printed jconfig.mc6-to-makefile,
peg5 path, SERCHWORD table name, repeated filename descriptions, Objected Oriented
Database and the closing brace without a semicolon remain literal. Twelve localized
glyph candidates retain the broken-bar, underscore-count and l/1 uncertainties.
Independent JPEG, installation and two tip contexts, five application categories,
five wizard options, five recordset steps and four installation substeps validate.
Screenshots retain incidental UI text as original images; complete UI transcription
and historical execution are not claimed.

All 121 drafts were read before one prospective source pass. Two pre-OCR maps
retain 123 adjustments. Zero retries, within-pass refinements, post-pass changes
or post-OCR crop changes. Six code regions use eng and 115 other text regions use
kor+eng, OEM1/PSM6, one thread and a 3000-pixel long edge. All 53 invalid cases reject.
All 42,610 earlier July files, thirty core modules, fourteen frozen adapters and
69 classification pins remain exact. The unchanged 214-test batch51 baseline is
reused. One canonical task, six mapped pages and nine outside lookup pages remain
within limits; extra renders 419–423 are retained unreviewed and unused.
Totals: twenty-four readable articles, one partial, eight groups, seventeen
references and 53 unresolved identities.

Next: restore MDB continuation PDF 411–416/printed 400–405, then final PDF 417 and
actually assemble 405–417. The filter-dialog heading and member label on 410
continue with declarations on 411; no word or code-row join is required there.
Preserve original tables, printed anomalies and all immutable evidence. Whole July
560-page accounting, cover and standalone JSON/assets closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical execution remain explicit limits. No automatic CD3 association,
reader rebuild or deployment.

## 2026-11-07 — July ancestor0044 reconciliation

July batch 52 completes external reconciliation of ancestor0044, 원리구현.
Its two direct children and five descendants are complete: game0045 and non-owning
subgroup0046, whose socket0047, WinG0048 and curves0049 articles remain separate.
Four unchanged article records own forty distinct PDF pages: 333–340, 341–352,
353–365 and 367–373. PDF366 remains outside their bodies; its prior review records
advertising. This family reconciliation does not replace whole-issue page accounting.
Neither heading receives an article body, inherited folio or duplicate text.

Two external classification files reproduce independently and in a fresh process.
All thirteen current title/credit ranges and thirteen original-native ranges validate.
Nine external field resolutions, eleven inherited resolutions, twenty historical
notes and eight article-gap notes preserve the original declarations unchanged.
Group extent completion explicitly means its descendant outcomes are complete.
Forum0043 remains incomplete, with its other direct children0050,0051 and0058 pending.
All 57 invalid cases reject. All 42,579 earlier July files, thirty core modules,
fourteen frozen adapters and 67 previous classification pins remain exact. The
unchanged 214-test batch51 baseline is reused. One canonical task, zero mapped or
lookup pages, no new OCR or source correction. There are now 69 classification pins.
Totals remain twenty-four readable articles, zero partials, eight groups, seventeen
references and 54 unresolved identities.

Next: locate and verify article0050, C 파워 프로그래밍 : ODBC 기반 멀티미디어 데이터베이스 MDB,
with canonical authors 배성은 and 이기환 and printed opening394. PDF405 is only a
search hypothesis from earlier folios, not an assigned page. Confirm its opening,
credits, interior continuity and ending directly, then restore at most six mapped
pages in one checkpoint. Keep the two-task and twenty outside-lookup limits.
Whole July560-page accounting, cover and standalone JSON/assets closeout remain
pending. Incomplete donated TOCs, full proofreading, human acceptance, exact original
encoded bytes and historical execution remain explicit limits. No automatic CD3
association, reader rebuild or deployment.

## 2026-11-07 — July curves assembly and subgroup completion

July batch 51 completes actual curves0049 assembly across PDF 367–373/printed356–362.
Its 570 selected, independent and fresh-process files include all 561 independently
regenerated immutable native files. All 147 pixel-exact crops, 132 original OCR
outcomes, 115 assembled blocks, 480 reading rows, 3,804 native metadata occurrences,
7,614 current ranges and 35,154 scalar values validate. Five earlier-native ranges
retain native-a ownership. Conclusion372→373 joins once with the original physical
newline; figure5 remains independent. All fourteen local join groups and seventeen
regional boundaries preserve source text, including the single drop-cap zero separator.
Fifteen originals retain nine figure captions; two listing captions bring the literal
caption total to eleven. All 35 diagram labels, three mathematical linearizations,
eight typography fields, five series entries, five numbered references, wrapped
contact and separate author/editor remain. PostScript retains seventy physical rows,
including one blank and four English comments; the two independent OpenGL functions
retain thirteen and sixteen rows. No code repair or execution claim is made.
Positive final-page evidence resolves figure5/listing2 references while preserving
original native uncertainty flags and all source anomalies/glyph candidates.
Two external subgroup0046 status files reproduce independently and in a fresh process.
They preserve socket0047 and WinG0048, add curves0049, and complete all three child
restorations without a group body. Five original fields, thirteen historical notes,
two previous pending arrays, one copied article note and three child ranges validate.
Ancestor0044 reconciliation remains a separate checkpoint;forum0043 still has other
pending descendants. All 52 assembly and 34 status invalid cases reject;all 214 fresh
PDF tests pass. One audit-script field lookup was corrected with the failed attempt
retained;no package or source text changed. All 41,953 earlier July files,thirty core
modules,thirteen prior adapters and 65 previous classification pins remain exact.
Two canonical tasks,zero mapped pages,five reused lookup views,no new OCR or source
correction. Totals: twenty-four readable articles, zero partials, eight groups,
seventeen references and 54 unresolved identities. There are now 67 classification
pins and fourteen frozen adapters including the new curves adapter.
Next: reconcile ancestor0044 from its complete direct article0045 and complete
subgroup0046 using immutable descendant evidence,without completing forum0043 or
inventing a group body. Then continue canonical0050 and the remaining July queue
with the two-task/six-mapped-page/twenty-lookup limits. Whole July560-page accounting,
cover and standalone JSON/assets closeout remain pending. Incomplete donated TOCs,
full proofreading,human acceptance,exact original encoded bytes and historical
claims remain explicit limits. No automatic CD3 association,reader build or deployment.

## 2026-11-07 — July curves final page

July batch 50 preserves curves0049 final PDF 373/printed 362 as a second immutable
partial native. All seven source pages 367–373 are now preserved; actual assembly
remains required. Its 151 selected, independent and fresh-process files match:
37 pixel-exact crops, 35 OCR outcomes, 34 blocks, 88 reading rows and 933 current
text ranges, plus five earlier-native context ranges. Both originals and two literal
captions retain their source roles. Figure 5 is positively present on 373: its
OpenGL/NT architecture preserves 21 labels, original arrows/boxes and the client/server
boundary. Two identical IHV-specific DDI labels remain separate occurrences. New
resolution metadata links the earlier figure5/listing2 references; original opening
creation-time uncertainty flags remain unchanged.
Listing2 preserves drawCone and drawPyramid as two independent examples with 13
and 16 physical rows. Printed square delimiters, coordinates, types and identifiers
remain literal; neither function has internal blank rows, comments or omissions.
No syntax repair, executable completeness or execution claim is made. Ending prose
retains Compiter, the physical cslim@/viplabl.hanyang.ac.kr wrap, ending emblem and
separate editor 박재곤. Five numbered references retain eleven physical rows,
principle, Van dam, Jhon and the unnumbered NURBS Surface Editor tail within entry5.
No sixth number or bibliographic correction is inferred. Two glyph candidates retain
the contact l/1 and diagram I/l uncertainty; email validity remains unverified.
All 35 drafts were read before one prospective source pass. Two pre-OCR maps retain
28 margin and contact/emblem separation adjustments. Zero retries, within-pass text
refinements, post-pass changes or post-OCR crop changes. Two code regions use eng;
33 text regions use kor+eng with OEM1/PSM6, one thread and a 3000-pixel long edge.
All 45 invalid cases reject. All 41,448 earlier July files, thirty core modules,
thirteen frozen adapters and 65 classification pins remain exact. The unchanged
214-test batch48 baseline is reused. One canonical task, one mapped page and two
outside lookups. Totals remain twenty-three readable articles, one partial, eight
groups, seventeen references and 54 unresolved identities.
Next: actually assemble curves367–373 from batch49-r01/curves-a and batch50-r01/curves-b,
joining conclusion-a372 to conclusion-b373 with one physical LF. Preserve all 561
native files and five earlier-native context ranges. Keep diagram5 separate from
prose, all 99 code rows, 35 diagram labels, 15 images, eleven captions, mathematical
linearizations, typography, series entries, contacts and references. Reconcile group
completion only with descendant evidence and within the two-task limit. Whole July
560-page accounting, cover and standalone closeout remain pending. Incomplete donated
TOCs, full proofreading, human acceptance, exact encoded bytes and historical claims
remain explicit limits. No automatic CD3 association, reader build or deployment.

## 2026-11-07 — July curves opening

July batch 49 preserves curves0049 opening PDF367–372/printed356–361 as an
immutable partial native. Full source extent367–373 is directly verified;final373
and actual assembly remain separate. Source title 곡선의 미래 기술,series 곡선
프로그래밍 and author 임채성(한양대 전자계산학과 VIP 연구실) retain their roles.
All410 selected,independent and fresh-process files match:110 pixel-exact crops,
97 OCR outcomes,82 blocks,392 reading rows and2,866 typed occurrences. The separate
intro dropcap joins once without a separator;393 regional fragments yield392 rows.
Thirteen originals retain nine captions,five series entries,14 diagram labels and
eight typography fields. Four screenshots preserve incidental UI lettering as images;
complete searchable UI transcription is not claimed. Three searchable formula rows
retain original stacked geometry through two source images,with explicit mathematical
linearizations rather than inferred corrections.
PostScript listing1 preserves70 physical rows across two columns:one blank gap,
four English comments and65 command rows. Its original 한 outline output remains
unchanged;no execution or replacement rendering is claimed. Twelve local join groups
retain15 boundaries. Printed 조작형,[1,7,1],missing denominator(t),1/2 and later1/√2,
362188 lineto,and the stacked fraction numerator6 versus input/inline5 remain literal.
Five glyph candidates retain small superscript,vector-bracket and typography limits.
The prose's forward figure5 reference remains unresolved within this opening native;
reconcile final373 without inventing an absent source figure or renumbering it.
All97 raw drafts were read before one prospective source pass. Three pre-OCR maps
retain96 adjustments;two within-pass text refinements preserve the initial transcript.
Zero OCR retries,post-pass changes or post-OCR crop changes. Two code regions use eng;
95 text regions use kor+eng with OEM1/PSM6,one thread and3000-pixel long edge. The pass
spans conversation turns,including a read-only status response;elapsed audit boundaries
are not uninterrupted active-review time. A read-only inspection initially addressed
a nonexistent map pdf_page key;the corrected inspection used existing region IDs and
changed no source or OCR state.
All47 invalid cases reject. All39,889 earlier July files,thirty core modules,thirteen
frozen adapters and65 classification pins remain exact. The unchanged214-test batch48
baseline is reused. One canonical task,six mapped pages,fourteen outside lookups;
extra377–385 renders are retained unreviewed and unused within that conservative count.
Totals: twenty-three readable articles,one partial,eight groups,seventeen references
and54 unresolved identities. Original subgroup0046 and ancestor0044 evidence remains
unchanged;this partial does not complete their families.
Next: restore final curves PDF373/printed362,including the incoming conclusion,
ending/editor,five references and independent OpenGL listing2;then actually assemble
367–373. Reconcile the figure5 reference during final-page review. Whole July560-page
accounting,cover and standalone closeout remain pending. Incomplete donated TOCs,
full proofreading,human acceptance,exact source bytes,mathematical claims and historical
execution remain explicit limits. No automatic CD3 association or reader build.

## 2026-11-07 — July WinG assembly

July batch 48 completes actual WinG0048 assembly across PDF 353–365/printed342–354.
All 803 selected, independent and fresh-process files match, including all 794
independently regenerated files from three immutable natives. Two literal joins
connect conclusion358→361 across independent API359–360 and listing2 across364→365.
The code join consumes the existing serialization LF without an invented blank row;
no source text, OCR or corrections change. Original physical reading order remains.
All 203 pixel-exact crops, 188 OCR outcomes, 165 source blocks in163 assembled blocks,
15 figures, six figure/table captions, two listing captions and1,058 reading rows
validate. All14,181 native typed occurrences project, including six native-b ranges
in native-a context and two native-c ranges in native-b context. The assembled
package validates28,378 current ranges and135,879 scalar values. All custom metadata
and the two earlier-native namespaces retain exact original evidence.
Four short code examples, eight API declarations and two numbered listings preserve
557 physical code rows,54 blank payloads,16 comment-start rows and three omissions.
Thirteen join groups retain25 boundaries. GDI listing1 has217 physical rows;WinG
listing2 has252 despite ending at printed250. Printed184 occurs at physical184/186,
and185 at185/187. Both captions and45 numbered blank payloads remain. Printed source
anomalies, square delimiters, broken-bar representations and glyph candidates remain;
no syntax repair, complete-executable or execution claim is made.
The independent API reference retains nine headings, eight declarations and32 parameter
rows, including repeated WinGGetDIBPointer headings and WinGStretchBlt under WinGBitBlt.
Four tables retain34 cells;three diagrams retain27 labels. Original halftone formula
geometry remains authoritative without inferred floor operators. Duplicate figure1
captions, two series rows, printed [마지막회] versus canonical [2], author 남민우,
editor 홍동선 and three references retain separate source contexts.
Two external subgroup0046 status files resolve five original fields,eight historical
notes,two previous pending arrays and one copied article gap note. Socket0047 completion
stays exact;only WinG0048 is newly complete. Curves0049 remains pending. All original
ancestor/group evidence and native partial flags remain historical. Classification
inventory now requires65 pins. All59 assembly and30 status invalid cases reject;
214 fresh PDF tests pass. All39,039 earlier July files,thirty core modules,twelve
frozen prior adapters and63 previous classification pins remain exact. A new private
adapter handles both joins and all metadata projections without changing core modules.
One retained pre-export adapter check expected paragraph instead of the native prose
kind;the corrected kind guard passed before any export. No source change or failed
package resulted. Two canonical tasks,zero mapped pages,ten reused source lookups,
no new OCR or source correction. Totals: twenty-three readable articles, zero partials,
eight groups,seventeen references and55 unresolved identities.
Next: verify curves0049 from PDF367/printed356, source title 곡선의 미래 기술 and author
임채성. Establish full extent from source opening,continuities and ending;selected
opening views alone do not prove it. Restore at most six opening pages in the next
native,then any remaining pages and actual assembly in separate checkpoints.
Whole July560-page accounting,cover and standalone closeout remain pending.
Incomplete donated TOCs,full proofreading,human acceptance,exact source bytes and
historical execution remain explicit limits. No automatic CD3 association or reader build.


## 2026-11-07 — July WinG final page

July batch 47 preserves WinG0048 final PDF 365/printed 354 as a third immutable
partial native. All thirteen pages 353–365 are now preserved across unchanged
opening, continuation and final natives. Actual article assembly remains required.
All 17 selected, independent and fresh-process files match. Two exact source crops,
two OCR outcomes, one block, 101 reading/code rows and 2,356 current typed ranges
validate; two earlier-native ranges retain their original namespace. The listing2
caption remains in native b; no figure or caption is invented for this page.
The final listing has 52 physical rows on the left and 49 on the right, including
five numbered blank payloads. Printed 184 occurs at final-local rows 33/35 and
full-listing rows 184/186; printed 185 occurs at local 34/36 and full 185/187.
Earlier 151 plus final 101 gives 252 physical rows despite ending at printed 250.
Physical ordinals and printed numbering remain separate. One local LF join links
the columns; the incoming 364→365 join remains for actual assembly.
Printed SretchDIBits, DIB-RGB-COLORS, (spCar[1]0,, lowercase Dibptr and OldPalette
remain literal. Three occurrence-specific l/1 or O/0 candidates retain source
links. Square block delimiters and spacing approximations remain explicit;
no syntax repair, original-byte certification or executable claim is made.
Both drafts were read before one timed source pass. One pre-OCR map, zero crop
adjustments, OCR retries, within-pass refinements, post-pass changes or post-OCR
crop changes. All 40 invalid cases reject. All 38,957 earlier July files, thirty
core modules, twelve frozen adapters and 63 classification pins remain exact;
the unchanged 214-test batch-44 baseline is reused. One task, one mapped page and
two outside lookups stay within limits. Advertisement 366 remains excluded.
Totals: twenty-two readable articles, one partial, eight groups, seventeen
references and 55 unresolved identities. Next: actually assemble WinG 353–365
from all 794 immutable native files. Join the conclusion across independent API
pages 359–360 and join listing2 across 364–365 without duplicating its serialization
newline. Preserve both earlier-native namespaces and all source contexts.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical execution remain explicit limits.

## 2026-11-07 — July WinG continuation

July batch 46 preserves WinG0048 continuation PDF 359–364/printed 348–353 as a
second immutable partial native. Opening 353–358 remains unchanged; final 365 and
actual assembly remain separate. The conclusion resumes 358→361 across independent
API reference pages 359–360 and reaches its ending, editor 홍동선 and three references.
All 273 selected, independent and fresh-process files match. All 69 exact crops,
65 OCR outcomes, 53 blocks, 520 nonblank reading rows and 8,781 current typed ranges
validate; six earlier-native ranges retain their original namespace. Four original
images and two literal listing captions retain distinct source roles.
The API reference preserves nine heading occurrences, eight declaration contexts
and 32 parameter rows. Repeated WinGGetDIBPointer headings remain separate.
GetDIBColorTable continues 359→360; the declaration under WinGBitBlt crosses columns
and is printed WinGStretchBlt, with ten arguments but eight parameter descriptions.
Printed UNIT, NumberOfEnteries, REBQUAD, hHeader, far pHeader, Stack and differing
Recommended/Recommend spellings remain literal; no missing arguments are inferred.
Ten code blocks retain twenty physical regions, 387 rows and forty numbered blank
payloads. GDI listing1 is complete at 001–217; WinG listing2 retains 001–151 and
continues 365. Five local joins preserve twelve LF boundaries. Printed
WS.OVERLAPPEDWINDOW, wm-lbuttondown, WM-RBUTTONDOWN, reyurn, repeated decrement,
count*33, 319 and TOP SPEED!!! remain. Four occurrence-specific glyph candidates
and two broken-bar representations retain source links without syntax repair.
All 65 drafts were read before one timed source pass. Three pre-OCR maps retain
74 crop adjustments. Zero OCR retries, within-pass refinements, post-pass changes
or post-OCR crop changes. A local variable shadowed the native name during the
first export; its script, recipe, corrections, reproduction and 273-file package
remain. Selected r02/wing-b has byte-identical content under the correct name;
source text and OCR were unchanged. All 54 invalid cases reject.
All 37,703 earlier July files, thirty core modules, twelve frozen adapters and
63 classification pins remain exact; the unchanged 214-test batch-44 baseline is
reused. One canonical task, six mapped pages and two outside lookups stay within limits.
Totals: twenty-two readable articles, one partial, eight groups, seventeen
references and 55 unresolved identities. Next: restore final WinG page 365, verify
its repeated printed 184/185 and physical row count, then actually assemble 353–365.
Keep the independent API reference separate from the incoming conclusion join;
join the final numbered listing without duplicating its serialization newline.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical execution remain explicit limits.

## 2026-11-07 — July WinG opening

July batch 45 preserves WinG0048 opening PDF 353–358/printed 342–347 as an
immutable partial native. Full extent 353–365 is directly verified: the conclusion
continues 358→361 across independent API reference pages 359–360, and the two
listings continue through 365. Advertisement 366 and separately credited curves
opening 367 are excluded. Source author 남민우 and affiliation remain literal;
printed [마지막회] stays distinct from canonical [2].
All 504 selected, independent and fresh-process files match. All 132 exact crops,
121 OCR outcomes, 111 blocks, 437 nonblank reading rows and 3,036 typed ranges
validate. Eleven original visuals retain six literal captions and 27 diagram or
screenshot labels. Four file tables preserve 34 cells, including eight headers
and thirteen data rows. The original halftone formula retains its stacked fractions;
its searchable linearization adds no floor operators or mathematical repairs.
Four code blocks retain five source regions, 69 physical rows, nine blank rows,
sixteen comment rows and three explicit omissions. PAINT continues 354→355;
eight local joins preserve ten boundaries. The conclusion remains incomplete.
Duplicate figure1 captions, WinGStretchcBlt(), SelectBimap, WinGBibBlt(), differing
SAMPLE/SAMPLES paths, z/a versus z/x keys, HIGH SPEED versus screenshot TOP SPEED!!,
and repeated CODE3.LZH footnotes remain literal. Five occurrence-specific glyph
candidates retain uncertainty. The source explicitly omits WinG car movement;
no code completion, historical performance or execution is certified.
All 121 drafts were read before one timed source pass. Two pre-OCR maps retain
122 crop adjustments. A reading-order assertion failed before map export; its
script and receipt are retained. Zero OCR retries, within-pass refinements,
post-pass changes or post-OCR crop changes. All 52 invalid cases reject.
All 36,092 earlier July files, thirty core modules, twelve frozen adapters and
63 classification pins remain exact; the unchanged 214-test batch-44 baseline is
reused. One canonical task, six mapped pages and ten outside lookups stay within limits.
Totals: twenty-two readable articles, one partial, eight groups, seventeen
references and 55 unresolved identities. Next: restore WinG continuation 359–364,
then final 365 and actual assembly. Keep the API sidebar independent of the
conclusion, preserve both numbered listings and verify repeated 184/185 on 365.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical execution remain explicit limits.

## 2026-11-07 — July socket assembly

July batch 44 actually assembles socket0047 across PDF 341–352/printed 330–341.
All 694 selected, independent and fresh-process files match, including all 685
independently regenerated native files. Only the datagram server example joins
across 346→347, using the opening native's existing serialization LF once. Both
original natives, their source transcriptions, raw OCR and metadata remain unchanged.
All 175 crops, 164 OCR outcomes, 142 original blocks in 141 assembled blocks,
eleven figures and 955 reading rows validate. Five figure captions and two listing
captions retain their separate associations. All 11,158 native typed occurrences,
including six references into the opening native, project correctly. The complete
package validates 22,338 current ranges and 106,348 scalar values.
Twenty-two code blocks retain 527 physical rows, 28 blank payload rows, 93
comment-start rows and one omission. Seventeen join groups preserve 23 boundaries.
The independent byte-order sidebar on 344 retains 34 prototypes; the main database
paragraph still continues 343→345 across it. Three series rows, 48 diagram-label
regions, four macro rows, source author 박경호 and separate editor 홍동선 retain
source roles. Prose ends on 349; server/client listings continue through 352.
The numbered listings retain 141/143 physical rows, including duplicate printed 067
at client physical row 69 and twenty numbered blank payload rows. Printed anomalies,
l/1 candidates, broken bars and the image-only won-sign-like mark remain. Omitted
window initialization stays explicit; no complete executable or execution is claimed.
All 55 assembly and 26 status invalid cases reject; all 214 fresh PDF tests pass.
All 35,340 earlier July files, thirty core modules, eleven frozen prior adapters
and 61 earlier classification pins remain exact. A new private assembly adapter
preserves complete metadata, the combined title and code offsets without core edits.
Two external subgroup 0046 status files resolve five original fields, three
historical notes and one copied article gap note. Only socket 0047 is complete; children 0048–0049 remain pending.
Original subgroup and ancestor evidence remains unchanged. The first status
export is retained; the selected revision adds only the inherited partial-note
resolution. The assembled package and all source text remain unchanged. The classification
inventory now requires 63 pins. Two canonical tasks, zero mapped pages, eight
reused source lookups and no new OCR or source correction stay within limits.
Totals: twenty-two readable articles, zero partials, eight groups, seventeen
references and 56 unresolved identities. Next: verify WinG 0048 from PDF 353,
including interior continuity and ending before advertisement 366 and curves 367, then
restore at most six opening pages 353–358. Preserve the printed [마지막회] suffix
versus canonical [2]. Whole July 560-page accounting, cover and standalone closeout
remain pending. Incomplete donated TOCs, full proofreading, human acceptance,
exact source bytes and historical execution remain explicit limits.

## 2026-11-07 — July socket final segment

July batch 43 preserves socket0047 final PDF 347–352/printed 336–341 as a
second immutable native. All twelve source pages 341–352 are now preserved;
the opening native remains unchanged and actual article assembly is still required.
All 260 selected files match independent and fresh-process exports. All 65 crops,
62 OCR outcomes, 52 blocks, 522 nonblank reading rows and 7,224 current typed
ranges validate, alongside six original earlier-native title/author/boundary ranges.
Three original visuals retain diagram 5, its small unresolved mark and the ending
emblem. Three captions, thirteen diagram-label regions, four macro rows and
separate editor 홍동선 retain source roles. Prose ends on 349; listings continue to 352.
Eleven code blocks retain seventeen regions, 375 physical rows, 25 blank payload
rows, 57 comment-start rows and one six-dot omission. Server listing 1 has 141
numbered rows; client listing 2 has 143 physical rows. Its physical row 69 repeats
printed 067; both occurrences remain under distinct physical ordinals. Twenty
numbered blank payload rows retain their prefixes. Ordinary window initialization
is explicitly omitted; no complete executable or execution is claimed.
Six join groups preserve ten LF boundaries. Printed If, lingerInfo.i_onoff,
argument-free closesocket(), cldsesocket(), PSOCKADDR, missing struct, wrapped
string, case differences and the 켓 comment remain literal. Eight occurrence-specific
l/1 candidates and broken-bar alternatives remain source-linked. The won-sign-like
mark near connect remains image-only, with no inferred encoded byte.
All 62 drafts were read before one prospective source pass. Two pre-OCR maps
retain 63 events: sixty text-margin changes, one conclusion split and two visual-margin
changes. Zero retries, within-pass refinements, post-pass changes or post-OCR crop
changes. All 48 invalid cases reject. All 34,487 earlier July files, thirty core
modules, eleven frozen adapters and 61 classification pins remain exact. The
unchanged 214-test batch-41 baseline is reused. One canonical task, six mapped
pages and three outside lookups remain within limits.
Totals: twenty-one readable articles, one partial, eight groups, seventeen
references and 56 unresolved identities. Next: actually assemble socket 341–352,
joining only datagram-code-a to datagram-code-b at 346→347 with one physical LF.
Preserve the independent sidebar, prototypes, listings, original natives and all
source contexts. Whole July 560-page accounting, cover and standalone closeout
remain pending. Incomplete donated TOCs, full proofreading, human acceptance,
exact source bytes and historical execution remain explicit limits.

## 2026-11-07 — July socket opening

July batch 42 preserves socket0047 opening PDF 341–346/printed 330–335 as
an immutable partial native. Full extent 341–352 is verified: prose ends 349,
server/client listings continue through 352, and WinG opens separately on 353.
All 425 selected files match independent and fresh-process exports. All 110 crops,
102 OCR outcomes, 90 blocks, 433 nonblank reading rows and 3,928 typed ranges
validate. Eight originals retain four literal captions; source author 박경호,
three installment rows and 35 diagram-label regions retain their source roles.
Twelve code blocks preserve fifteen physical regions, 152 rows, three blanks and
36 Korean comment rows. The independent byte-order sidebar on 344 retains
34 API prototypes in 48 physical rows; getpeername spans columns. Main prose
continues 343→345 across the sidebar. Ten joins retain twelve boundaries,
including server code 345→346 and client code across the columns of 346.
Printed readfrom(), cldsesocket(), missing structure semicolons, macro semicolons,
missing prototype pointer marks and connect's client-address variable remain
literal. Square bracket shapes are preserved without historical syntax repair.
All 102 drafts were read before one prospective source pass. Two pre-OCR maps
retain 100 events: two region splits and 98 margin adjustments. Zero retries,
within-pass refinements, post-pass changes or post-OCR crop changes. The start
receipt undercounted diagram labels as 34; all 35 were already mapped and
recognized. The completion receipt records this count correction explicitly.
All 43 invalid cases reject. All 33,127 earlier July files, thirty core modules,
eleven frozen adapters and 61 classification pins remain exact. The unchanged
214-test batch-41 baseline is reused. One canonical task, six mapped pages and
eight outside lookups remain within limits. Parent0046 stays non-owning;
its original pending-child evidence remains unchanged.
Totals: twenty-one readable articles, one partial, eight groups, seventeen
references and 56 unresolved identities. Next: restore final socket pages 347–352,
including incoming datagram code, remaining API explanations, diagram5, ending
and editor on 349, server listing1 rows001–141 on 350–351, and client listing2
rows001–143 on 351–352. Then actually assemble 341–352 separately.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical execution remain explicit limits.

## 2026-11-07 — July complete game assembly and parent status

July batch 41 actually assembles game0045 across PDF 333–340/printed 322–329.
All 449 selected files match independent and fresh-process exports, including
440 independently regenerated native files. Both immutable natives remain exact.
Only DisplaySprite joins across 338→339, using the existing serialization LF
without inserting a blank row. No new mapping, OCR or source correction occurred.
All 110 crops, 104 original OCR outcomes, 90 original blocks in 89 assembled blocks,
six figures, one literal caption and 603 reading rows validate. All 5,641 native
metadata occurrences project, including four earlier-native title/author/boundary
ranges. The audit checks 11,293 current ranges and 52,747 scalar values.
Eleven code blocks preserve 299 physical rows, fifteen blanks, seven Korean comments
and six omissions. Twelve join groups retain fifteen boundaries. Seven series
entries, five diagram labels and the 15-row directory with 32 cells retain their
contexts. Source author 김경만 and editor 홍동선 remain distinct. Printed anomalies,
PutBlSprite/PutB1Sprite and broken-bar candidates remain explicit; no syntax repair.
All 47 assembly and 22 status invalid cases reject; all 214 fresh PDF tests pass.
All 32,628 earlier July files, thirty core modules, ten frozen prior adapters and
59 earlier classification pins remain exact. A new frozen game adapter projects
custom metadata and blank-code-row ranges without changing the core modules.
Two external parent0044 status files reproduce exactly, resolving eleven original
fields and one historical copied gap note. Subgroup0046 remains non-owning; its
three children0047–0049 remain pending. The first status export matched an active
family limit as well as the historical note. Its script and partial output remain;
the selected metadata revision narrows the selector. No article or source changed.
Two new pins bring classification evidence to 61. Two canonical tasks, zero mapped
pages and six reused source lookups remain within checkpoint limits.
Totals: twenty-one readable articles, zero partials, eight groups, seventeen
references and 57 unresolved identities. Next: verify socket article0047 from
PDF 341/printed 330, including its interior continuity and final listing observed
on 352 before the separate WinG opening on 353. Restore at most six opening pages
in the next bounded native; remaining pages and assembly require later checkpoints.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical execution remain explicit limits.

See [July progress](docs/progress/9507.md) and its ledger.

## 2026-11-07 — July game final pages and Windows subgroup

July batch 40 preserves game0045 final PDF339–340/printed328–329 as a second
immutable partial native. All eight pages333–340 now exist across two natives;
actual assembly and the incoming DisplaySprite join remain required. All203
selected files match independent and fresh-process exports:50 exact crops,
48 OCR outcomes,45 blocks,177 nonblank reading rows and1,615 current typed ranges.
Four original earlier-native title/author/boundary ranges validate separately.
Three code regions preserve74 physical rows,two blanks and one omission. Two
prose joins retain three boundaries. Two original visuals have null captions;
editor 홍동선 remains separate from the opening author. The independent disk#2
notice retains go MASO,README.TXT and15 directory rows with32 source-linked cells.
Printed brackets,AA6.C,awkward wording and IMS spacing remain literal. Localized
PutBlSprite/PutB1Sprite and broken-bar candidates remain visible;no syntax repair,
source-byte reconstruction or historical download-availability claim.
All48 drafts were read before one prospective source pass. Two pre-OCR maps retain
48 adjustments;zero retries,within-pass refinements,post-pass changes or post-OCR
crop changes. All54 invalid native/group cases reject. All31,946 earlier July
files,30 core modules,10 frozen adapters and57 earlier classification pins remain
exact;the unchanged214-test baseline is reused.
Nested heading 윈도우즈0046 is now non-owning with three pending children0047–0049.
Eleven classification files reproduce independently and in a fresh process. Nine
exact crops on341/353/367 retain titles,credits,folios330/342/356 and the observed
parent banner 원리구현. No standalone 윈도우즈 banner or inherited folio is claimed.
WinG's printed [마지막회] remains distinct from canonical [2]. Selected boundary
observations do not establish complete child extents. Two new classification pins
bring the retained total to59. Two canonical tasks,five mapped pages,six outside
lookups remain within the checkpoint limits.
Totals: twenty readable articles,one partial,eight groups,seventeen references
and57 unresolved identities. Next: actually assemble game0045 across333–340,
joining only DisplaySprite across338→339 with one physical LF and preserving
other examples,blank rows,omissions,candidates and source contexts. No new OCR
or source correction is required. Whole July560-page accounting,cover and
standalone closeout remain pending. Incomplete donated TOCs,full proofreading,
human acceptance,exact source bytes and historical execution remain explicit limits.

See [July progress](docs/progress/9507.md) and its ledger.

## 2026-11-07 — July game opening and parent classification

July batch 39 preserves game-programming 0045 opening PDF 333–338/printed
322–327 as an immutable partial native. Its full extent is verified as 333–340;
final 339–340 and separate actual assembly remain required. The title
게임다운 게임 프로그래밍, series 게임 제작의 모든 것 and source author
김경만(Ablex 3팀 게임 기획 담당) retain their distinct source roles.
All 237 selected files match independent and fresh-process exports: sixty exact
crops, 56 OCR outcomes, 45 blocks, 426 reading rows and 4,022 typed ranges validate.
Four original visuals retain one literal caption. Seven series rows, five diagram
labels and eight sections retain context. Nine code blocks preserve twelve physical
regions, 225 rows, thirteen blank rows, seven Korean comments and five omission rows.
Nine internal joins retain eleven boundaries. DisplaySprite ends mid-expression
at 338→339; no continuation or executable syntax is invented. Printed bracket
shapes, comma-separated case labels, DIsplay_FLI, a dot before an opening bracket,
0x80 and differing identifier cases remain literal.
All 56 drafts were read before one prospective source pass. Two pre-OCR maps retain
56 margin adjustments; the opening paragraph separator preserves its earlier layout.
Zero retries, within-pass text refinements, post-pass changes or post-OCR crop changes.
Parent 원리구현 0044 is classified as non-owning, with two direct children and five
descendants. Four classification files reproduce independently and in a fresh process;
two exact banner crops reuse the mapped pages. Its null folio and original hierarchy
remain unchanged. Family 0046–0049 remains unresolved. All 49 invalid cases reject.
All 31,144 earlier July files, thirty core modules, ten frozen adapters
and 55 earlier classification pins remain exact. The unchanged 214-test baseline
is reused; two new pins bring the classification evidence list to 57.
Totals: twenty readable articles, one partial, seven groups, seventeen references
and 58 unresolved identities. Next: restore final game pages 339–340 as a separate
native and verify/classify nested heading 0046 as the second task. Actual game
assembly follows separately. Whole July 560-page accounting, cover and standalone
closeout remain pending. Incomplete donated TOCs, full proofreading, human acceptance,
exact source bytes and historical technical behavior remain explicit limits.

See [July progress](docs/progress/9507.md) and its ledger.

## 2026-11-07 — July clinic completion and programming-forum classification

July batch 38 completes external clinic 0029 reconciliation and classifies
programming-forum heading 0043 as non-owning. The clinic retains five direct
children and thirteen descendants: eleven complete leaf articles and two nested
groups. All eleven leaf records, title/credit ranges and article packages remain
unchanged. Nine external field resolutions finish the two nested-family statuses
and the buttons article's previously unknown start/ownership fields.
The leaf articles occupy 48 distinct pages; ten intervening pages remain unassigned
for later whole-issue accounting. No clinic or nested heading owns duplicate text.
Forum 0043 retains four direct children, fifteen descendants and its null canonical
page. Its running banner appears on PDF 334/printed 323 within the game article
opening 333/322 under 원리구현, after the two advertisements on 331–332. All fifteen
forum descendants remain unresolved; the article's full extent is not yet verified.
Nine classification files reproduce independently and in a fresh process. Five
pixel-exact crops, seventeen leaf title/credit ranges and nine external resolutions
validate; all 35 invalid hierarchy/ownership cases reject. Two tasks, two mapped
evidence pages, three outside lookups, no OCR and no source-text correction.
All 31,097 earlier July files, thirty core modules, ten frozen adapters
and 51 earlier classification pins remain exact. The unchanged 214-test baseline
is reused; four new pins bring the classification evidence list to 55.
Totals: twenty readable articles, zero partials, six groups, seventeen references
and 60 unresolved identities. Next: verify game-programming 0045's complete extent,
restore its opening within six mapped pages, and classify parent 원리구현 0044 as
the second task. Longer coverage requires separate natives and actual assembly.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical technical behavior remain explicit limits.

See [July progress](docs/progress/9507.md) and its ledger.

## 2026-11-07 — July network Q&A and group completion

July batch 37 completes network child 0042 on PDF 274–276/printed 263–265.
Six Q&As retain six asker credits, including two handle-only credits; no article
author is inferred. The HWP LAN and Net2com modem-sharing sidebars remain
independent, as does the submission invitation. The final FTP answer and ending
emblem precede an advertisement on 277.
All 189 selected files match independent and fresh-process exports. Forty-nine
source crops, 44 OCR outcomes, 36 blocks, 245 reading rows and 1,202 typed ranges
validate. Five original images have no invented captions. Seven joins preserve
eight boundaries; 34 prose paragraphs and 231 source fields retain their contexts.
Three printer conditions, two FTP methods and 24 inline command occurrences remain
in prose. Seven occurrences of the araea software name use decomposed Old Hangul.
Printed RFC1055 wording, 이전 가짜 SLIP류, 100MBPS, WINVTP, IP쪽 and mget advice
remain literal. Two credit readings retain ODH0I04/ODH0104 and DCQ01/DCQO1 candidates.
All 44 drafts were read before one prospective source pass. Two pre-OCR maps retain
two refinements: an upper crop margin and the final FTP row separated from its
ending emblem. One rejected pre-map attempt corrected a generic footer exclusion;
its failure evidence remains. Zero retries, within-pass text refinements, post-pass
changes or post-OCR crop changes.
Two external Q&A status files reproduce independently and in a fresh process.
Six child-local title ranges and 24 creation-time field resolutions validate;
all six children 0037–0042 are complete in distinct extents across PDF 259–276.
The original OSC member and all original group files remain unchanged. Canonical
order is preserved despite Paradise preceding Xbase. The group owns no body.
All 41 native and thirty status invalid cases reject. All 30,463 earlier July files,
thirty core modules, ten frozen adapters and 49 prior classification pins remain
exact; the unchanged 214-test batch-31 baseline is reused. Two tasks, three mapped
pages, two outside lookups. The two new status files bring classification pins to 51.
Totals: twenty readable articles, zero partials, five groups, seventeen references
and 61 unresolved identities. Next: externally reconcile clinic 0029 with its
completed technique and Q&A families, and classify programming-forum heading 0043
as a second bounded task. Its first body descendant 0045 has canonical printed
page 322; source location and ownership require direct verification.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical technical behavior remain explicit limits.

See [July progress](docs/progress/9507.md) and its restoration ledger.

## 2026-11-07 — July Paradise and Xbase Q&A restored

July batch 36 completes Paradise hardware 0041 on PDF 268–270/printed 257–259
and Xbase 0040 on PDF 271–273/printed 260–262. Their observed order reverses the
canonical sibling order; both identities remain unchanged. Paradise retains nine
Q&As and nine asker credits; Xbase retains five Q&As and four credits, with no
invented credit for its final printer question. Each has an independent technical
sidebar and submission invitation. Paradise's four-field settings panel belongs
to step 3 of its five-step virtual-memory answer.
Paradise's 297 and Xbase's 394 selected files match independent and fresh-process
exports. All 175 source crops, 166 OCR outcomes, 152 blocks, 511 reading rows and
2,790 typed ranges validate. Nine original images have no invented captions.
Two Xbase tables retain 40 nonempty cells, including ten headers, and twelve
explicit blank cells. Eight code groups retain sixty physical rows, including
four blanks. The 53-row TBrowse listing crosses pages and columns, preserving
square bracket outlines and distinct omission rows without syntax repair.
Ten joins preserve fourteen boundaries; 123 prose paragraphs and 459 source
fields validate. Printed 386SPART.PAR, schema widths 8/30/30/70/100/100, filename
spacing and historical technical claims remain literal. Quoted scl3001 retains
sc13001 as a glyph candidate.
All 166 drafts were read before one prospective source pass. Two pre-OCR maps
per article retain 74 crop refinements. Two pre-correction paragraph-separator
adjustments and one declaration typo correction preserve their original evidence.
Zero retries, within-pass text refinements, post-pass changes or post-OCR crop changes.
All 107 invalid cases reject. All 28,309 earlier July files, thirty core modules,
ten frozen adapters and 49 classification pins remain exact; the unchanged
214-test batch-31 baseline is reused. Two tasks, six mapped pages, four outside
lookups. Original Q&A group and clinic evidence remain immutable; their historical
pending-child flags require later external reconciliation.
Totals: nineteen readable articles, zero partials, five groups, seventeen references
and 62 unresolved identities. Next: verify and restore network child 0042 from
observed PDF 274–276/printed 263–265, including the adjacent 277 boundary. Use a
second task for external Q&A group 0036 completion status if its children are final;
keep the larger clinic reconciliation separate and preserve original evidence.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical technical behavior remain explicit limits.

See [July progress](docs/progress/9507.md) and its restoration ledger.

## 2026-11-07 — July Hanme and Lee Junhui Q&A restored

July batch 35 completes Hanme child 0038 on PDF 262–264/printed 251–253 and
Lee Junhui child 0039 on PDF 265–267/printed 254–256. Both three-page articles
retain four Q&A contexts, separate asker credits, an independent submission
invitation and two technical sidebars. Lee's printed title includes C; its canonical
title remains unchanged. No standalone article author is inferred.
Hanme's 213 and Lee's 181 selected files match independent and fresh-process exports.
All 100 source crops, 92 OCR outcomes, 76 blocks, 505 reading rows and 2,646 typed
ranges validate. Eight original images have no invented captions. Sixteen code
blocks retain 141 physical rows, including two blank rows; ten ExtTextOut parameter
and comment rows retain their alignment context. Eleven joins preserve sixteen
continuation boundaries; fifty prose paragraphs and 578 source fields validate.
Printed GetDlgItemMessage, UNIT cdString, WM_CHR, WM_EYDOWN, movax and
SetDIBitToDevice remain literal. Single greater-than and less-than operators are
not repaired into shifts. One asker handle retains jaksal1/jaksall candidates.
All 92 drafts were read before one timed source pass. Two pre-OCR maps per article
retain nineteen crop refinements; original maps and crops remain. Zero retries,
within-pass text refinements, post-pass text changes or post-OCR crop changes.
All 87 invalid cases reject. All 27,052 earlier July files, thirty core modules,
ten frozen adapters and 49 classification pins remain exact; the unchanged
214-test batch-31 baseline is reused. Two tasks, six mapped pages, three outside
lookups. Original Q&A group and clinic evidence remain immutable; their historical
pending-child flags require later external reconciliation.
Totals: seventeen readable articles, zero partials, five groups, seventeen references
and 64 unresolved identities. Next: locate Xbase child 0040 and verify Paradise
hardware child 0041 from PDF 268/printed 257; 269 continues Paradise. Source order
differs from canonical TOC order, so Xbase's location or absence is not inferred.
Verify full endings and adjacent boundaries before mapping within the 2/6/20 limits.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical technical behavior remain explicit limits.

See [July progress](docs/progress/9507.md) and its restoration ledger.

## 2026-11-07 — July OSC Q&A and parent group restored

July batch 34 completes OSC의 운영체제 About child 0037 on PDF 259–261/
printed 248–250 and classifies 물어보세요 0036 as a non-owning group. Its canonical
page 248, clinic parent and six children remain unchanged. Only OSC is restored;
five other child restorations remain pending. Hanme opens 262/251 and Lee Junhui
opens 265/254; no body location is inferred for the remaining three children.
All 269 selected, independent and fresh-process native files match: 68 exact crops,
64 OCR outcomes, 61 blocks, 233 reading rows and 1,161 typed ranges validate.
Four original images have no invented captions. Nine Q&A items retain headings,
questions, asker credits and answer labels; askers are not article authors.
Seven circled checks, a nine-row error trace and two independent shaded tips retain
source contexts. Three joins preserve three continuation boundaries; 40 prose
paragraphs and 190 technical/numeric fields remain source-linked. Two inline
DoubleSpace commands retain their separate occurrences without execution claims.
Two ambiguous handles retain candidates. Printed Istrunction, extra 램과들과,
question 8's About without ellipsis, and the physical 1/newline/2MB split remain
literal. No decimal point or corrected numeric value is inferred.
All 64 drafts were read before one timed source pass. One pre-OCR map, zero retries,
source-text refinements, post-pass text changes or post-OCR crop changes. One
assembly separator preserves an indented paragraph across question 6's column
boundary; regional text and original layout remain unchanged and retained.
Five selected r02 group files reproduce exactly. Three source crops and 24 group
faults validate. The r01 export remains; direct crop review found the top of the
large C clipped in the following-child title, and r02 extends that crop upward.
All 66 combined native/group invalid cases reject. All 26,225 earlier July files,
thirty core modules, ten frozen adapters and 47 prior classification pins remain
exact; the unchanged 214-test batch-31 baseline is reused. The classification
inventory now requires 49 pins. Two canonical tasks, three mapped pages and five
outside lookups stay within the operating limits.
Totals: fifteen readable articles, zero partials, five groups, seventeen references
and 66 unresolved identities. Next: verify and restore Hanme child 0038 from
PDF 262/printed 251 and Lee Junhui child 0039 from PDF 265/printed 254, establishing
full endings and adjacent boundaries before mapping within the six-page ceiling.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and historical technical behavior remain explicit limits.

See [July progress](docs/progress/9507.md) and its restoration ledger.

## 2026-11-07 — July grid-cell article and technique completion restored

July batch 33 completes 그리드 셀에서 직접 입력하자 child 0035 on
PDF 253–258/printed 242–247, source author 한병희(현대정보기술), with separate
editor 홍동선. All 506 selected, independent and fresh-process files match:
131 exact crops, 122 OCR outcomes, 112 blocks, 401 nonblank reading rows and
2,551 typed ranges validate. Nine original images retain five literal captions.
Nineteen code groups preserve 147 rows, including eight blank rows. Lostfocus
continues across columns on 256; get_grid_val continues from 256 to 257. Two
wrapped signatures, the explicit 이하 생략 omission and the call to an unprinted
implementation remain literal. No complete original program or execution is claimed.
Two tables preserve 26 cells including four headers: seven property rows and four
filenames. Three formulas, two size labels, five assignments, five activation
steps, eight movement keys and four test-program steps retain source contexts.
Three screenshots retain their captions and associations. Nine local joins preserve
ten boundaries; 66 prose paragraphs and 619 technical fields remain source-linked.
The printed EDITGRID,BAS comma and concluding double period remain unchanged.
Fourteen occurrence-specific glyph candidates preserve digit1/l and I/l/1 ambiguity.
Three pre-OCR maps retain seventeen coverage/separation events. All 122 drafts
were read before one timed source pass; zero retries, source-text refinements or
post-pass changes. The lower advertisement on 258 is excluded from article ownership.
Two external status files reproduce exactly. Four child-local title/credit ranges
and 25 ownership/status faults validate; both technique children 0034/0035 are now
complete. Original group evidence remains immutable and non-owning. Larger clinic
completion is not claimed. All 77 combined native/status invalid cases reject.
All 24,469 earlier July files, thirty core modules, ten frozen adapters and 45 prior
classification pins remain exact; the unchanged 214-test batch-31 baseline is reused.
The classification inventory now requires 47 pins. Two canonical tasks, six mapped
pages and two outside lookups stay within the operating limits.
Totals: fourteen readable articles, zero partials, four groups, seventeen references
and 68 unresolved identities. Next: verify ownership for 물어보세요 0036 and
restore its first child 0037 OSC의 운영체제 About from PDF 259/printed 248,
establishing its ending and adjacent title boundaries before mapping.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and program execution remain explicit limits.

See [July progress](docs/progress/9507.md) and its restoration ledger.

## 2026-11-07 — July homepage article and technique heading restored

July batch 32 completes 홈페이지 코디네이터가 돼보자 child 0034 on
PDF 249–252/printed 238–241 and classifies parent 0033 테크닉 as a non-owning
group under clinic 0029. Source author 임지호 and editor 정인성 retain separate
roles. Its 316 native files reproduce independently and in a fresh process:
82 pixel-exact crops, 75 OCR outcomes, 68 blocks, 262 physical rows and 1,531
text-range occurrences validate. Seven original images retain two literal captions.
Three main steps, twelve main headings, a four-row deck and an independent
four-topic tips box retain their contexts. Fourteen code groups preserve 44 rows;
ten color rows preserve twenty cells. Five HR options, five MapEdit steps,
twelve historical link/file contexts and three contact identifiers remain indexed.
Six local joins preserve seven boundaries; 46 prose paragraphs and 304 technical
fields retain their source positions. Twelve source discrepancies and six glyph
candidates preserve printed missing quotes/angles, BR>, IMS and uncertain marks.
No syntax repair, execution or historical link verification is claimed.
Two pre-OCR maps retain 75 margin adjustments; all 75 drafts were read before one
timed source pass. Zero retries, within-pass text refinements or post-pass changes.
The final prose row, omitted by OCR, is recovered from its complete mapped crop.
Five selected r02 group files reproduce exactly. Three source crops and 21 group
faults validate; child 0035 remains pending. The first group export is retained;
one crop bottom was extended to include the following article's full byline.
An unsupported map-kind attempt and a verifier started before its fresh export
finished are retained; neither changed source text or recognition evidence.
All 75 combined native/group invalid cases reject. All 23,427 earlier July files,
thirty core modules, ten frozen adapters and 43 prior classification pins remain
exact; the unchanged 214-test batch-31 baseline is reused. The classification
inventory now requires 45 pins. Two canonical tasks, four mapped pages and three
outside lookups stay within the operating limits.
Totals: thirteen readable articles, zero partials, four groups, seventeen references
and 69 unresolved identities. Next: verify and restore child 0035 그리드 셀에서
직접 입력하자 from PDF 253/printed 242, establishing its ending before mapping.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and program execution remain explicit limits.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-32/handoff.json`.

## 2026-11-07 — July buttons/dialog article assembled

July batch 31 actually assembles child 0032 버튼과 다이얼로그 박스 조립하기
across PDF 237–247/printed 226–236. All 630 selected, independent and fresh-process
files match, including all 621 independently regenerated native files. The sole
cross-native join connects calculator rows 033→034 using the existing newline;
the code download equals the exact concatenation of both native downloads.
All 168 pixel-exact crops, 145 original OCR outcomes, 111 source blocks in 110
combined blocks, 23 images, thirteen literal captions and 984 reading rows validate.
All 10,057 native typed occurrences, 20,128 current ranges and 97,853 scalar values
retain source context, including four references into the earlier native.
Four numbered listings preserve 335/47/149/55 rows and all 24 blank-numbered rows.
Six short examples and the filter template remain separate. All 598 code-offset
projections, 38 table/directory cells, seven screenshots, author 장석원 and editor
박은숙 retain their roles. Sixteen join groups preserve 35 boundaries.
Two external clinic status files reproduce exactly, retain inherited child 0031
resolutions and finalize child 0032. Seven child-local title/credit ranges validate;
direct children 0033/0036 and nested descendants remain pending. Original group
evidence and native partial flags remain historical; two copied assembly-pending
notes are resolved externally. All 78 combined invalid cases reject and all 214
fresh PDF tests pass. All 22,745 earlier July files, thirty core modules, nine
prior adapters and 41 prior classification pins remain unchanged; 43 classification
pins are now required. An audit expectation was corrected to count the filter
template alongside six examples; the original failure log is retained, with no
source, OCR, adapter or article change. Two canonical tasks, zero mapped pages,
eight reused outside lookups, no new OCR and no source correction.
Totals: twelve readable articles, zero partials, three groups, seventeen references
and 71 unresolved identities. Next: verify technique group 0033 and homepage
coordinator child 0034 from observed PDF 249/printed 238 before mapping its body.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes
and program execution remain explicit limits.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-31/handoff.json`.

## 2026-11-07 — July buttons/dialog final listings preserved

July batch 30 preserves child 0032 final listing pages 243–247/printed 232–236
as a second immutable native. All 125 selected/independent/fresh-process files
match: 35 exact crops, 27 OCR outcomes, seven blocks, 556 physical reading rows,
7,644 current typed ranges and four earlier-native contexts validate. Calculator
listing 1 continues 034–335; listings 2, 3 and 4 preserve 01–47, 001–149 and 01–55.
All 553 numbered rows include 24 blank-numbered rows. Three literal captions and
eight original bordered panels keep distinct roles. Four code groups retain twenty
continuation boundaries, six physical-wrap contexts and 1,751 technical fields.
Two pre-OCR maps retain seven left-margin repairs. One timed source pass, zero
retries, zero text refinements and zero post-pass changes. Korean comments,
case-sensitive source spellings, printed anomalies and digit1/l, broken-bar and
dot/ink candidates remain explicit. No syntax repair or execution is claimed.
A premature coverage field in the pre-OCR review receipt was corrected with the
original retained; source text, maps, OCR and correction timing are unchanged.
All 54 invalid cases reject. All 22,282 earlier July files, thirty core modules,
nine frozen adapters and 41 classification pins remain exact; the unchanged
214-test batch-19 baseline is reused. Clinic child completion remains pending.
Totals remain eleven readable articles, one partial, three groups, seventeen
references and 71 unresolved identities. All source pages 237–247 are preserved
across two natives. Next: actually assemble 237–247, joining only calculator
033→034 across natives, then resolve clinic group 0029 child 0032 externally.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-30/handoff.json`.

## 2026-11-07 — July buttons/dialog article opening preserved

July batch 29 preserves child 0032 버튼과 다이얼로그 박스 조립하기 opening
PDF 237–242/printed 226–231 as an immutable partial native. Source author 장석원
is verified in the portrait banner and biography. Full extent is 237–247/226–236:
prose ends 242, but four numbered listings continue through 247; 248 is advertising.
All 496 selected/independent/fresh-process files match: 133 exact crops, 118 OCR
outcomes, 104 blocks, 428 physical rows and 2,409 typed occurrences validate.
Seven screenshots retain seven literal captions. Two descriptive tables and a
six-row file directory preserve 38 cells, including six headers. Six short code
examples, a filter template and calculator listing rows 001–033 retain physical
rows, Korean literals/comments and explicit glyph candidates. Thirteen local
groups preserve fourteen boundaries; 49 prose paragraphs and 364 technical/numeric
occurrences retain source positions. Original title artwork, independent deck,
author biography and editor 박은숙 keep distinct roles.
Three pre-OCR maps retain 139 coverage/separation events. One timed source pass,
one retained sound-glyph refinement, zero retries and zero post-pass source changes.
The first export is retained; selected revision r02 only clarifies child/group
wording, with article, listing and corrections byte-identical. A review-receipt
path correction also retains its original record without changing source text.
All 52 invalid cases reject. All 20,032 earlier July files, thirty core modules
and nine frozen adapters remain exact; the unchanged 214-test batch-19 baseline
is reused. Existing clinic status and all 41 classification evidence pins remain
unchanged. No automatic CD3 association or program execution is claimed.
Totals: eleven readable articles, one partial, three groups, seventeen references
and 71 unresolved identities. Next: restore final listing pages 243–247, then
actually assemble 237–247 and resolve clinic group 0029 child 0032 externally.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-29/handoff.json`.

## 2026-11-07 — July Windows optimization article completed

July batch 28 completes Windows optimization child 0031 윈도우즈를 애인처럼
on PDF 223–227/printed 212–216, source author 권태호. Its 177 native files reproduce
independently and in a fresh process: 46 exact crops, 41 OCR outcomes, 26 blocks,
344 physical rows and 1,354 typed occurrences validate. Nine headings retain six
numbered recommendations; opening portrait-wrap prose, independent three-row deck,
closing greeting and editor 정주향 keep their contexts. Five original images have
null captions. Ten local groups preserve fifteen continuation boundaries; 97
technical/numeric occurrences and ten configuration contexts retain source positions.
The inline XCOPY command preserves its two physical rows. Printed 64KB and source
spelling remain literal; a localized 청개구리띠/청개구리때 candidate remains explicit.
Two pre-OCR maps retain 41 text-margin adjustments and two paragraph-join repairs;
one source pass, zero retries and zero within/post-pass source-text changes.
Two external status files resolve only clinic child 0031's historical pending status,
null manifest and incomplete extent. Five child-local ranges validate; other direct
children 0032/0033/0036 and nested descendants remain pending. Original group evidence
is unchanged. All 65 invalid native/status cases reject. All 19,400 earlier July files,
thirty core modules and nine frozen adapters remain exact; the unchanged 214-test
batch-19 baseline is reused.
Totals: eleven readable articles, three groups, seventeen references and 72 unresolved
identities, with zero partials. Next: verify and restore child 0032 버튼과 다이얼로그
박스 조립하기 from saved PDF 237/printed 226. Verify canonical author 장석원 against
the source and establish actual extent before mapping at most six pages per native.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-28/handoff.json`.

## 2026-11-07 — July hooking article and clinic group completed

July batch 27 completes Windows hooking article 0030 on PDF 219–222/printed
208–211 and classifies parent 0029 종합클리닉 as a non-owning group. Its 133 native
files reproduce independently and in a fresh process: 35 exact crops, 30 OCR
outcomes, 24 blocks, 224 physical rows and 989 typed occurrences validate. Eight
sections retain four prose methods; the two-row title, author portrait, two independent
quotations, conclusion and editorial credit keep their contexts. Five original images
have null captions. Six local groups preserve six continuation boundaries; 156
technical/numeric occurrences and five wrapped terms retain source positions.
Three pre-OCR maps retain two title repairs; one source pass, zero retries and zero
within/post-pass text changes. Printed API aliases and source anomalies remain literal.
Five group files reproduce exactly, preserving three source crops, five direct
children and thirteen descendants. Only child 0030 is restored; other children remain
pending. All 59 invalid native/group cases reject. All 18,879 earlier July files,
thirty core modules and nine frozen adapters remain exact; the unchanged 214-test
batch-19 baseline is reused.
Totals: ten readable articles, three groups, seventeen references and 73 unresolved
identities, with zero partials. Next: verify and restore child 0031 윈도우즈를
애인처럼 from saved PDF 223/printed 212, source author 권태호. Establish its actual
extent and adjacent boundary; segment into natives if longer than six mapped pages.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-27/handoff.json`.

## 2026-11-07 — July Unicode article and forum-group completion

July batch 26 completes Unicode article 0028 on PDF 215–217/printed 204–206,
with source author 양왕성. Its 222 native files reproduce independently and in a
fresh process: 57 exact crops, 52 OCR outcomes, 45 blocks, 284 physical rows and
2,036 typed occurrences validate. Five sections, vertical title/author, independent
deck, editorial credit and five original images retain their contexts. Two literal
captions accompany the diagram and listing. The diagram preserves thirty visible
hexadecimal/glyph cells and three axes without interpolating omitted cells. All 85
numbered code rows, including twenty blank-numbered rows and two wrapped printf
statements, remain literal. Five local groups preserve seven continuation boundaries.
Three pre-OCR maps retain four repairs; one source pass, zero retries and zero
within/post-pass text changes. Tiny glyph candidates, printed code anomalies and
approximate rule lengths remain explicit; no syntax repair or execution is claimed.
Failed map-kind construction and export-kind validation attempts remain archived.
Two exact external status files resolve group 0026's pending child while preserving
original evidence. Four child-local title/credit ranges and 65 combined invalid
native/status cases validate. Interview production credits remain distinct from
the Unicode author's byline. All 18,040 earlier July files, thirty core modules and
nine frozen adapters remain exact; the unchanged 214-test batch-19 baseline is reused.
Totals: nine readable articles, two groups, seventeen references and 75 unresolved
identities, with zero partials. Next: verify group 0029 종합클리닉 and restore
child 0030 from saved PDF 219/printed 208, source author 이창원. Establish its full
extent and group ownership within the two-task/six-mapped/twenty-lookup limits.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-26/handoff.json`.

## 2026-11-07 — July parallel interviews and forum group completed

July batch 25 completes interview 0027 on PDF 211–214/printed 200–203 and
classifies parent 0026 나눔터 as a non-owning group. Its 224 native files reproduce
independently and in a fresh process: 57 exact crops, 53 OCR outcomes, 37 blocks,
365 physical rows and 1,394 typed occurrences validate. The two parallel interviews
remain distinct: six question/answer pairs for 김덕중 and seven for 장세환. Four
original images, two literal portrait captions, two pull quotes and separate
reporting/photo credits retain their source contexts. Fourteen local groups preserve
sixteen continuation boundaries. Two pre-OCR maps retain two coverage/separation
repairs; one source pass, zero retries and zero within/post-pass text revisions.
A failed timing-receipt write left six crop inspections before the corrected start
receipt; no corrected text was written before it. This exception remains recorded.
Five group files reproduce exactly, with three source crops and both child links;
second child 0028 remains pending. All 52 invalid native/group cases reject.
All 17,292 earlier July files, thirty core modules and nine frozen adapters remain
exact; the unchanged 214-test batch-19 baseline is reused.
Totals: eight readable articles, two groups, seventeen references and 76 unresolved
identities, with zero partials. Next: verify and restore child 0028 유니코드와 한글
통합형 코드 from saved PDF 215/printed 204, source author 양왕성. Establish its
full extent and following boundary within the two-task/six-mapped/twenty-lookup
limits; preserve group creation-time evidence and resolve its pending status later.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-25/handoff.json`.

## 2026-11-07 — July column family completed

July batch 24 completes child 0025 개똥철학 on PDF 159–160/printed 148–149.
Its 132 selected/independent/fresh-process files match: 34 exact crops, 30 OCR
outcomes, 23 blocks, 146 rows and 611 typed occurrences validate. Three headings,
fifteen main-body paragraphs, six proverbs, an independent pull quote and author
biography retain source contexts. Four original images have null captions;
six local groups preserve seven boundaries, including the page continuation.
One pre-OCR map, one timed source pass, zero retries or crop changes and zero
within/post-pass text revisions. Thirty-five invalid article cases reject.
Two exact external status files resolve column group 0023’s historical pending
child without changing original evidence. Both children are complete and distinct;
four child-local title/author ranges and nineteen status/ownership faults validate.
All 16,874 earlier July files, thirty core modules and nine frozen adapters remain
exact; the unchanged 214-test batch-19 baseline is reused.
Totals: seven readable articles, one group, seventeen references and 78 unresolved
identities, with zero partials. Next: verify group 0026 나눔터 and locate interview
child 0027 from canonical printed 200 within the two-task/six-mapped/twenty-lookup
limits. Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-24/handoff.json`.

## 2026-11-07 — July home-computer column and group completed

July batch 23 completes home-computer child 0024 on PDF 157–158/printed 146–147
and classifies parent 0023 컬럼 마소쉘 as a non-owning group. The 104-file native
reproduces independently and in a fresh process: 27 exact crops, 23 OCR outcomes,
17 blocks, 148 rows and 575 typed occurrences validate. Two section headings,
eleven main-body paragraphs, an independent pull quote and author biography
retain their contexts. Four original images have null captions; five local groups
preserve six boundaries. Two pre-OCR maps/four margin adjustments, one timed
source pass, zero retries and zero within/post-pass text revisions.
Five group files reproduce exactly, including three source crops. Matching body
banners and canonical hierarchy establish the group; contents 5 supplies no
corroboration. Child 0025 is located at its opening only and remains pending.
All 45 invalid cases reject. All 16,494 earlier July files, thirty core modules
and nine frozen adapters remain exact; the unchanged 214-test batch-19 baseline
is reused. Totals: six readable articles, one group, seventeen references and
79 unresolved identities, with zero partials.
Next: verify and restore child 0025 개똥철학 from saved PDF 159/printed 148,
including its full extent, credit and following boundary. Preserve the group’s
creation-time pending-child evidence; resolve that status externally when restored.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain an explicit limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-23/handoff.json`.

## 2026-11-07 — July editorial and reader letters restored

July batch 22 completes editorial 0021 on PDF 154/printed 143 and reader letters
0022 on PDF 155–156/printed 144–145. Their 223 selected/independent/fresh-process
files match: 60 exact crops, 49 OCR outcomes, 38 blocks, 218 physical rows and 897
current typed ranges. Eleven original images have no invented captions.
Seven editorial paragraphs, seven independent letters and credits, the invitation
and four-paragraph editorial reply retain their contexts. Eight local groups
preserve eleven boundaries, including the fourth letter's 155→156 continuation.
Three retained pre-OCR maps/eleven adjustments, one timed source pass, zero retries,
zero within/post-pass text revisions and zero post-OCR crop changes.
All 48 invalid cases reject;15,691 earlier July files, thirty core modules and nine
frozen adapters remain exact. The unchanged 214-test batch 19 baseline is reused.
Totals: five readable articles, zero partials, seventeen references and 81 unresolved.
Next: verify pageless group 0023 컬럼 마소쉘 and child 0024 가정용 컴퓨터,
structurally located on PDF 157–158, within the two-task/six-mapped/twenty-lookup limits.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOCs remain explicit; probe 4 was advertising, not TOC evidence.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-22/handoff.json`.

## 2026-11-07 — All July GNU section references finalized

July batch 21 finalizes GNU Part 3 child 0020 on PDF 327–330/printed 316–319
as a non-owning reference into complete parent 0017. All 71 regions, 64 blocks,
three original images and two captions retain the author/editor credits, compiler
options, annotated examples and literal makefile. Four classification files
reproduce independently and in a fresh process. All 631 typed occurrences
(74 direct, 557 linked) validate; all 33 invalid cases reject.
All three GNU children are now final. Their complete family partition accounts
for 460 regions, 401 blocks and 25 figures, with one body owner and three shared
opening regions outside the child scopes. Historical native flags remain unchanged.
All 1,827 parent files, 15,658 earlier July files, thirty core modules and nine
frozen adapter files remain exact; the unchanged 214-test batch-19 baseline is
reused. No new mapping, OCR or source correction. Totals: three readable parents,
zero partials, seventeen references and 83 unresolved.
Next: locate and verify editorial 0021 from canonical printed 143, then continue
the remaining July entries within the two-task/six-mapped/twenty-lookup limits.
Whole July 560-page accounting, cover and standalone closeout remain pending.
Incomplete donated TOC scans remain explicit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-21/handoff.json`.

## 2026-11-07 — July GNU Parts 1 and 2 references finalized

July batch 20 finalizes GNU Parts 1/2 children 0018/0019 as non-owning
references into complete parent 0017. Part 1 spans PDF 297–312/printed 286–301;
Part 2 spans PDF 313–326/printed 302–315. Their 145/241 regions, 122/213 blocks
and seven/fourteen images retain original credits and independent source contexts.
Shared artwork/title/deck remain parent-owned; the advertisement on 312 is excluded.
The complete directory, GPL essay, interrupted prose joins, utility box and repeated
less/perl prose remain. No cross-part prose join, new OCR or source correction.
Four classification files reproduce independently and in a fresh process. All
6,857 direct/linked typed occurrences validate; all 36 invalid cases reject.
All 460 parent regions partition into 145/241/71 part regions plus three shared
regions. All 1,827 parent files, 15,621 earlier July files, thirty core modules and
nine frozen adapter files remain exact; the unchanged 214-test batch-19 baseline
is reused. Explicit namespace resolutions retain native-local ending/ad IDs;
external status dispositions preserve seven historical completion flags.
Totals: three readable parents, zero partials, sixteen references and 84 unresolved.
Next: finalize Part 3 child 0020 on PDF 327–330, then inspect editorial 0021 from
canonical printed 143. Whole July 560-page accounting, cover and standalone
closeout remain pending. Incomplete donated TOC scans remain explicit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-20/handoff.json`.

## 2026-11-06 — Complete July GNU feature assembled

July batch 19 actually assembles complete GNU 0017 across PDF 297–330/printed
286–319 from six immutable natives. All 1,827 selected/independent/fresh-process
files match, including all 1,818 separately regenerated native files. All 460 crops,
435 original OCR outcomes, 403 source blocks in 401 combined blocks, 2,590 reading
rows, 13,428 projected native occurrences, 26,732 current ranges and 128,208 scalar
values validate. Two interrupted prose joins resolve gzip 302→304 across GPL 303
and fontutils 304→310 across the directory. The directory preserves 904 rows,
1,808 cells, 48 headers and 24 panels. All three parts, 25 original images, eight
literal captions, code, diagrams, utility box and repeated prose retain source
contexts. No new OCR or source correction. All 45 invalid cases reject and all
214 fresh PDF tests pass; 11,898 prior July files, thirty core modules and six
frozen prior adapter files remain exact.
Selected article-gnu-r02 resolves six obsolete coverage notes from the retained
first assembly. Text/listing/raw ZIP and native files are unchanged; external
status dispositions resolve seven copied native completion flags. Totals are
three readable parents, zero partials, fourteen references and 86 unresolved.
Next: finalize GNU child references 0018/0019, then 0020, preserving exact part
ownership without duplicate bodies. Whole July 560-page accounting, cover and
standalone closeout remain pending. Incomplete donated TOC scans remain explicit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-19/handoff.json`.

## 2026-11-06 — July GNU final native preserved; assembly next

July batch 18 preserves final GNU PDF 327–330/printed 316–319 as the sixth
immutable native. All 284 selected/independent/fresh-process files match:
71 exact crops, 68 OCR outcomes, 64 blocks, 251 reading rows and 1,247 current
text ranges, plus one earlier-native boundary context. Eight sections retain
52 prose paragraphs, nine option rows/eighteen cells/two headers, seven annotated
examples and 35 literal code rows. The makefile retains fifteen ink rows, seven
groups, five rules and two assignments. Three originals have two literal captions;
four local joins and twenty-two source fields validate. All 57 invalid cases reject.
One pre-OCR map, one timed source pass, zero retries, one retained within-pass
particle refinement and zero post-pass changes. All 10,988 earlier July files,
thirty core modules and six frozen adapter files remain exact; the unchanged
214-test batch 08 baseline is reused. Totals remain two readable, one partial,
fourteen references and 86 unresolved.
All 34 GNU pages 297–330 now have coverage across six immutable natives.
Next: actual complete feature assembly, then child references 0018–0020.
Directory 305–310 and gzip 302→304 across GPL 303/fontutils 304→310 across the
directory require explicit assembly contexts and joins. Preserve the independent
utility box, repeated prose, literal code and every native source range.
Whole July 560-page accounting, cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-18/handoff.json`.

## 2026-11-06 — July GNU libraries, utility box and Part 2 ending preserved

July batch 17 preserves GNU continuation PDF 321–326/printed 310–315 as a
fifth immutable native. All 495 selected/independent/fresh-process files match:
126 exact crops, 120 OCR outcomes, 115 blocks, 319 reading rows and 1,595 current
text ranges, plus one original earlier-native boundary range. Twenty-four main
sections, three categories, thirteen boxed tools, thirty list items, nineteen code
rows and ten diagram labels retain their source roles. Six originals have two
literal captions. Three download rows retain six host/path cells; five local joins,
91 prose paragraphs and twenty-two fields validate. All 60 invalid cases reject.
One pre-OCR map, one timed source pass, zero retries, two retained within-pass
refinements and zero post-pass changes. Printed texiinfo and lowercase www remain;
repeated boxed less/main perl prose stays in both original contexts. All 9,434
earlier July files, thirty core modules and six frozen adapter files remain exact;
the unchanged 214-test batch 08 baseline is reused. Totals remain two readable,
one partial, fourteen references and 86 unresolved.
Next: final GNU 327–330, beginning Part 3 GNU C++, gcc, without a prose/code join
from the Part 2 ending on 326. Then actual 297–330 assembly and children 0018–0020.
Natives now preserve 297–326. Directory 305–310 assembly and earlier gzip 302→304
across GPL 303/fontutils 304→310 across the directory remain pending. Whole July
560-page accounting, cover and standalone closeout also remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-17/handoff.json`.

## 2026-11-06 — July GNU development tools continuation preserved

July batch 16 preserves GNU continuation PDF 315–320/printed 304–309 as a
fourth immutable native. All 376 selected/independent/fresh-process files match:
97 exact crops, 90 OCR outcomes, 83 blocks, 384 reading rows and 1,896 current
text ranges, plus one original earlier-native boundary range. Steps 2–4, fifteen
section contexts, seventeen option items, 106 code rows, 54 numbered calculator
rows and 21 diagram labels retain their source roles. Seven original images have
four literal captions. Seven local joins, 81 prose paragraphs and twenty source
fields validate; all 57 invalid cases reject. One pre-OCR map, one timed source
pass, zero retries, one within-pass list-separator refinement and zero post-pass
source changes. A retained metadata revision corrects the final calculator output
9 occurrence pointer; source text and OCR are unchanged. All 7,940 earlier July
files, thirty core modules and six frozen adapter files remain exact; the unchanged
214-test batch 08 baseline is reused. Totals remain two readable, one partial,
fourteen references and 86 unresolved.
Next: GNU 321–326, beginning GNU 개발 라이브러리 with dld on 321, without a prose/code
join from 320. Then 327–330, actual 297–330 assembly and children 0018–0020.
Natives now preserve 297–320. Directory 305–310 assembly and earlier gzip 302→304
across GPL 303/fontutils 304→310 across the directory remain pending. Whole July
560-page accounting, cover and standalone closeout also remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-16/handoff.json`.

## 2026-11-06 — July GNU directory ending and Part 2 opening preserved

July batch 15 preserves GNU continuation PDF 309–314/printed 298–303 as a
third immutable native. All 229 selected/independent/fresh-process files match:
58 exact crops, 54 OCR outcomes, 49 blocks, 505 reading rows and 2,622 current
text ranges, plus six original earlier-native context ranges. Final directory
panels retain 266 rows, 532 data cells, sixteen headers and fourteen repeated
program names. Part 1 ends 312 and Part 2 opens 313 with its title/author/drop-cap;
eight Emacs modes and the deliberately erroneous five-line C example remain.
Five local joins, twelve section contexts, three Runeberg conditions and twenty
source fields validate. Four original images retain null captions. All 53 invalid
cases reject. Two pre-OCR maps, one timed source pass, zero retries or within/post-pass
source changes. All 7,169 earlier July files, thirty core modules and six frozen
adapter files remain exact; the unchanged 214-test batch 08 baseline is reused.
Totals remain two readable, one partial, fourteen references and 86 unresolved.
Next: GNU 315–320, beginning Step 2 compilation on 315, without a prose/code join
from 314. Then 321–326 and 327–330, actual 297–330 assembly and children 0018–0020.
Natives now preserve 297–314; directory 305–310 is covered across two natives but
not assembled. Earlier gzip 302→304 across GPL 303 and fontutils 304→310 across the
directory require explicit assembly joins. Whole July 560-page accounting, cover
and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-15/handoff.json`.

## 2026-11-06 — July GNU GPL and directory continuation preserved

July batch 14 preserves GNU continuation PDF 303–308/printed 292–297 as a
second immutable native. All 253 selected/independent/fresh-process files match:
64 exact crops, 60 OCR outcomes, 58 blocks, 781 reading rows and 4,559 current
text ranges, plus one original earlier-native boundary context. The independent
GPL preamble, eight utility contexts and two local joins remain. Four original
directory panels retain 638 rows, 1,276 data cells, 32 header cells and twelve
repeated program names as separate occurrences. All 43 invalid cases reject.
Two pre-OCR maps, one timed source pass, zero retries or within/post-pass source
changes. A retained first export's language-provenance note was corrected in a
metadata revision: sixteen English directory regions and 44 Korean-plus-English
regions; source/OCR/text unchanged. All 6,064 earlier July files and thirty core
modules remain exact; the unchanged 214-test batch-08 baseline is reused.
Totals remain two readable, one partial, fourteen references and 86 unresolved.
Next: GNU 309–314, completing directory 309–310 and preserving fontutils prose
304→310 below its final panel, then inspecting the Part1/Part2 transition.
Incoming gzip 302→304 across GPL303 remains pending actual assembly. Natives now
preserve 297–308; remaining 309–330, full assembly, children 0018–0020 and whole
July 560-page accounting, cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-14/handoff.json`.

## 2026-11-06 — July GNU opening preserved

July batch 13 preserves GNU feature 0017 opening PDF 297–302/printed 286–291
as an immutable partial native. Its 181 selected/independent/fresh-process files
match: 44 pixel-exact crops, 43 OCR outcomes, 34 blocks, 350 reading rows and
1,499 typed occurrences. Original artwork and overlapping searchable headings,
three independent pull quotes, a boxed FSF essay, source credit and nine prose
joins retain their contexts. Nine source fields and 45 paragraph ranges validate.
One pre-OCR map, zero retries, one timed source pass, one retained within-pass
reading refinement and zero post-pass changes. All 33 invalid cases reject;
5,465 earlier July files and thirty core modules remain exact. The unchanged
214-test batch-08 baseline is reused. Observed part starts are 297/313/327 and
the ending is 330; remaining interior continuity is not yet fully reviewed.
Totals: two readable, one partial, fourteen references and 86 unresolved.
Next: GNU 303–308, preserving independent GPL preamble 303 and gzip continuation
302→304 across it. Later segments, actual assembly and children 0018–0020 remain
pending. Whole July 560-page accounting, cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-13/handoff.json`.

## 2026-11-06 — July overseas child references complete

July batch 12 finalizes HSC 0015 and KPT Convolver 0016 as two non-owning
references to one printed notice in complete overseas 0007. Both canonical identities
remain; exact heading components distinguish the HSC description from the KPT line.
Their shared complete scope is PDF 181–182/printed 170–171: prose/contact on 181 and
original Convolver screenshot/caption on 182. HP, Painter and Spry remain excluded.
Four classification files reproduce independently and in a fresh process. All 32
reference typed occurrences validate, sixteen per child. Unique source scope is six
regions, four blocks, one continuation, two product fields, one contact and one
screenshot/caption. All 33 invalid cases reject. All 5,432 earlier July files,
451 parent files and thirty core modules remain exact; the unchanged 214-test
batch-08 baseline is reused. No new OCR or source correction.
All nine overseas children 0008–0016 are final, with eight distinct source anchors
and no duplicate bodies. Totals: two readable, zero partials, fourteen references
and 87 unresolved. Next: locate and verify GNU feature 0017 from canonical printed
286 before mapping its first bounded segment. Whole July 560-page accounting,
cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-12/handoff.json`.

## 2026-11-06 — July privacy and Norton references complete

July batch 11 finalizes privacy 0013 and Norton 0014 as non-owning references
into complete overseas 0007. The privacy box is complete on PDF 179/printed 168;
Norton's box is complete on PDF 180/printed 169. Privacy retains three paragraphs;
Norton retains its deck, two prose regions with a paragraph break, screenshot,
four-line caption, contact and literal price. Both independent box contexts remain.
Four classification files reproduce independently and in a fresh process. All 26
typed ranges, nine regions, seven blocks, one continuation, two product fields,
one contact and one screenshot/caption validate; 28 invalid cases reject.
All 5,397 earlier July files, 451 parent files and thirty core modules remain exact;
the unchanged 214-test batch-08 baseline is reused. No new OCR or source correction.
Totals: two readable, zero partials, twelve references and 89 unresolved. Next:
resolve HSC/KPT children 0015/0016 from their shared heading on PDF 181 and image
continuation on 182. Whole July 560-page accounting, cover and standalone closeout
remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-11/handoff.json`.

## 2026-11-06 — July IDE and Novell Nest references complete

July batch 10 finalizes IDE 0011 and Novell Nest 0012 as non-owning references
into complete overseas 0007. Both are complete on PDF 179/printed 168. Each retains
two prose regions and a column continuation; the original EIDE logo and caption
belong only to IDE. Nest's printed `실현할` remains distinct from canonical `실현`.
The adjacent privacy box is excluded. Printed capacity, speed and license claims
remain literal and unverified. Four classification files reproduce independently
and in a fresh process. All 21 typed ranges, eight regions, five blocks, two
continuations, three product fields and one logo/caption validate; 28 invalid cases
reject. All 5,364 earlier July files, 451 parent files and thirty core modules
remain exact; the unchanged 214-test batch-08 baseline is reused. No new OCR or
source correction. Totals: two readable, zero partials, ten references and
91 unresolved. Next: children 0013/0014 (boxed privacy and Norton notices on PDF
179/180), then 0015/0016. Whole July 560-page accounting, cover and standalone
closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-10/handoff.json`.

## 2026-11-06 — July VRML and Windows NT references complete

July batch 09 finalizes VRML 0009 and boxed Windows NT 0010 as non-owning
references into complete overseas 0007. Both are complete on PDF 178/printed 167.
VRML retains five prose regions, four boundaries, two screenshots and one shared
caption; NT retains its separate title and two body paragraphs without an image.
Two historical web addresses keep their physical wrapping, and the printed name
`Marc Andressen` remains unchanged. Parent banners and neighboring items are excluded.
Four classification files reproduce independently and in a fresh process. All 30
typed ranges, 12 regions and six blocks validate; all 29 invalid cases reject.
All 5,332 earlier July files, 451 parent files and thirty core modules remain exact;
the unchanged 214-test batch-08 baseline is reused. No new OCR or source correction.
External dispositions retain final overseas children 0008–0010 and six pending
children. Totals: two readable, zero partials, eight references and 93 unresolved.
Next: children 0011/0012 (expanded IDE and Novell Nest on PDF 179), then 0013–0016.
Whole July 560-page accounting, cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-09/handoff.json`.

## 2026-11-06 — July overseas parent and MSN reference complete

July batch 08 actually assembles complete overseas 0007 across PDF 177–184:
451 exact parent files contain all 443 independently regenerated native files.
All 118 crops, 103 original OCR outcomes, 75 blocks, 723 rows, 3,432 native typed
occurrences, 6,864 current ranges and 30,643 scalar values validate. Twenty-one
notices, three boxed items, 15 image regions, 12 unique captions, 15 contacts and
45 product fields retain their source contexts. No cross-native prose join,
new mapping, OCR or source correction. All 214 fresh PDF tests pass; all 4,835
earlier July files and thirty core modules remain exact.
MSN child 0008 is final at `a-msn-title`, complete on PDF 177/printed 166, with
two screenshots sharing one literal caption. Parent banners and following VRML
are excluded; the source title discrepancy and canonical metadata remain unchanged.
Three sidecars, 26 child typed ranges and 57 combined invalid cases validate.
External status dispositions preserve immutable creation-time flags. Totals:
two readable, zero partials, six references and 95 unresolved. Next: finalize
children 0009/0010 (VRML and boxed Windows NT on PDF 178), then 0011–0016 within
the two-task limit. Whole July 560-page accounting, cover and standalone closeout
remain pending. Incomplete donated TOC scans remain an explicit verification limit.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-08/handoff.json`.

## 2026-11-06 — July overseas source segments preserved

July batch 07 preserves final overseas 0007 pages 183–184/printed 172–173 as a
second immutable native. Its 170 selected/independent/fresh-process files match:
45 pixel-exact crops, 39 OCR outcomes, 33 blocks, 210 rows and 1,008 typed ranges.
Nine product notices retain nine contacts, five captioned images, a separate ending
emblem and 22 product fields. ScreenCam prose on 183 retains its screenshot and
caption on 184. The Panasonic contact remains one block across two mapped regions.
Two pre-OCR maps, zero retries, one timed source pass and zero within/post-pass
revisions. All 27 invalid cases reject; 4,278 earlier July files and thirty core
modules remain exact. The unchanged 214-test batch-03 baseline is reused.
All eight overseas source pages 177–184 are now preserved across two natives;
actual assembly remains required. Totals: one readable, one partial, five references
and 96 unresolved. Next: assemble overseas 0007, then finalize its nine children.
Whole July 560-page accounting, cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-07/handoff.json`.

## 2026-11-06 — July overseas opening preserved

July batch 06 preserves overseas 0007 opening PDF 177–182/printed 166–171 as
an immutable partial native. Full extent is 177–184; final 183–184 remains deferred.
All 273 selected/independent/fresh-process files match: 73 pixel-exact crops,
64 OCR outcomes, 42 blocks, 513 rows and 2,424 typed ranges. Twelve independent
notices retain three boxed items, nine images, seven unique captions, six contacts
and 23 product fields. HP and Painter prose continuations and HSC's later photo
retain their contexts; two image pairs share their respective literal captions.
Two pre-OCR maps, zero retries, one timed source pass, one within-pass refinement
and zero post-pass changes. All 27 invalid cases reject; 3,365 earlier July files
and thirty core modules remain exact. The unchanged 214-test batch-03 baseline
is reused. Totals: one readable, one partial, five references and 96 unresolved.
Next: final overseas 183–184, then actual assembly and child classifications.
Whole July 560-page accounting, cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-06/handoff.json`.

## 2026-11-06 — July domestic child references complete

July batch 05 finalizes Daewoo 0005 and Newtec 0006 as non-owning references into
complete domestic 0001. Daewoo is complete on PDF 172/printed 161; Newtec is complete
on PDF 174/printed 163. Four classification files reproduce independently and in a
fresh process. All 26 typed ranges, 11 regions, seven blocks, two contacts, three
product fields, three continuations and one photo/caption validate; all 25 invalid
cases reject. The 765-file parent, 3,333 earlier July files and thirty core modules
remain unchanged; the 214-test baseline is reused. No new OCR or source correction.
All five domestic children 0002–0006 are final. Totals: one readable, zero partials,
five references and 97 unresolved. Next: locate and restore overseas 0007 from
PDF 177/printed 166 in bounded segments. Whole July 560-page accounting, cover
verification and separate standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-05/handoff.json`.

## 2026-11-06 — July IBM/Lotus and GUI references complete

July batch 04 finalizes IBM/Lotus 0003 and GUI 0004 as non-owning references into
complete domestic 0001. IBM spans PDF 168–169/printed 157–158; GUI is complete on PDF 167/printed 156.
The separate Kim and MUD interviews remain parent-owned, with Kim's related GUI
topic explicit. Four classification files reproduce independently and in a fresh
process; 38 typed ranges, 17 regions, eight blocks, two photos/captions and seven
continuation boundaries validate. All 24 invalid cases reject. All 3,301 earlier
July files, 765 parent files and 30 core modules remain exact; the 214-test baseline is reused.
No new OCR or source correction. Totals: one readable, zero partials, three references
and 99 unresolved. Next: children 0005/0006, then overseas 0007. Whole July 560-page
accounting, cover verification and separate standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-04/handoff.json`. No reader rebuild.

## 2026-11-06 — July domestic assembly and SEK reference complete

Batch 03 completes domestic 0001 across PDF 165–176 from two immutable natives.
The 765-file parent reproduces independently and in a fresh process, retaining
all 757 native files, 204 exact crops, 179 OCR outcomes, 144 source blocks, 927 rows
and 4,413 projected occurrences. Complete custom metadata, 37 item contexts,
two interviews, 25 images, 21 captions and 30 contacts remain. All 214 fresh PDF
tests pass; all 2,492 earlier July files and thirty core modules remain exact.

SEK child 0002 is a final non-owning reference covering 165–166, including its
ten-photo/ten-caption spread. Three classification sidecars reproduce; 25 child
ranges and 51 combined faults validate. External status dispositions preserve
frozen native/assembly records. Totals: one readable, zero partials, one reference
and 101 unresolved. Next: classify children 0003/0004, then 0005/0006 and continue
overseas 0007. July 560-page accounting, cover and standalone closeout remain pending.
See [July progress](docs/progress/9507.md) and
`archive/pdf/1995-07/restoration/batch-03/handoff.json`. No reader rebuild.

## 2026-11-06 — July domestic source extent preserved

July batch 02 preserves PDF 171–176 as a second immutable native for domestic 0001.
Both natives now cover 165–176; actual parent assembly and five child classifications
remain pending. The 473 final-native files reproduce independently and in a fresh
process:123 exact crops, 114 OCR outcomes, 591 rows and 2,898 typed ranges validate.
Twenty-nine notices retain 27 contacts, nine original images and eight literal captions.
One timed source pass, zero retries, one retained within-pass refinement; all871
earlier July files/thirty core modules remain exact. The214-test baseline is reused.

July totals remain one partial and 102 unresolved. Next: separate actual domestic
assembly, then bounded child classification. Remaining entries, 560-page accounting,
cover and standalone closeout are still required. See [July progress](docs/progress/9507.md)
and `archive/pdf/1995-07/restoration/batch-02/handoff.json`. No reader rebuild.

## 2026-11-06 — March 1995 restoration complete

Batch 100 completes the March 1995 canonical TOC JSON/assets restoration pass.
All ninety identities have explicit outcomes: 53 readable/sample-reviewed articles,
zero partials, nineteen non-owning headings, seventeen section references and one
eligible leaf, FLC0019, whose body remains unlocated. All 545 supplied pages and
530 original exclusions on 297 pages are accounted; 309 owner/page assignments
cover 308 body pages, including the shared reader-card/subscriptions page538.
The verified donated cover supplies a reproducible 472×640 thumbnail.

The **17,909-file standalone collection** at `archive/pdf/1995-03/reference/`
matches both independent and fresh-process exports. All 82 native packages and
21 assemblies regenerate all 17,779 selected article files through the unchanged
original adapters. All 110 classification files and seventeen parent anchors resolve.
Five Q&A anchors address the complete native parent; nine domestic/overseas anchors
retain section-label headings. CD-ROM0082 preserves its original0045 execution
context and explicit final ownership assignment.

Validation covers 4,510 pixel-exact source crops, 4,131 selected OCR settings,
278,217 typed range occurrences and 124,650 source projection pairs in 104 contexts.
All 60,190 consumer-resource occurrences resolve locally. All 4,498 distinct images
decode; 103 ZIPs and 28,642 members pass path, CRC and raw-byte checks. Twenty-one
new semantic accounting models are rejected, alongside 51 retained source/gap/cover
cases. Fresh focused PDF regressions pass all **214 tests**.

Preservation checks cover 76,957 earlier March files, all selected packages, thirty
core modules, twenty-one assembly adapters, 336 global cover files, nineteen earlier
issue ledgers and 38,805 existing CD reference files. Historical evidence retains
23 source passes without separate start timestamps and two retrospective draft-reading
attestations; no missing chronology is invented. Readability remains assistant sample
review. Full proofreading, human acceptance, exact original glyph/encoded-byte recovery
and program execution remain unverified. FLC0019 does not establish original printed
omission, absolute absence or a missing-page count; reopen it on new identifying evidence.

Reproduction, resume/check commands, private prerequisites and limits:
`archive/pdf/1995-03/restoration/issue-closeout-01/handoff.json`.
Content and reproduction reports:
`archive/pdf/1995-03/evidence/issue-closeout-01/report.json` and
`archive/pdf/1995-03/restoration/issue-closeout-01/reproduction.json`.
The final saved-state, cleanup and committed requirement audit is recorded in
`archive/pdf/1995-03/evidence/issue-closeout-01/completion-audit.json`.

No further March checkpoint is required for this supplied-PDF pass. July 1995's
103 canonical identities are next, followed by collection aggregation and handoff
in PLAN-PDF steps 13–14. The frozen November 4 queue retains its original snapshot;
current issue ledgers now account for 918 identities across twenty completed passes.
No reader rebuild or deployment.

## 2026-11-06 — March package reconstruction and source audits

Closeout stage 01 has rebuilt all 53 selected March article packages exactly.
The 82 native packages reproduce from their frozen recipes, including CD-ROM
0082 through its unchanged batch85 ownership-assignment exporter. All 21 assembled
articles consume regenerated native inputs through their original private adapters.
Every one of the 17,779 selected files is byte-identical to the retained originals.
No new OCR, source correction, PDF inspection or reader work was performed.

Source validation confirms 4,510 pixel-exact crops across 309 native page assignments,
4,131 original OCR settings and 4,497 distinct decoded package images. The content
order and original native metadata validate for all 53 bodies, with 379 figures
and 277 literal display captions. One collage caption intentionally combines four
source captions; its ordered source blocks, scans and text ranges validate exactly.
The range audit checks 278,217 typed occurrences in 104 current/native/execution
contexts and 124,650 projected-to-native source pairs, including explicit native
boundary switches and all reconstructed prose/code joins. Fresh focused PDF
regressions pass all 214 tests.

The closeout helpers now handle this issue's recorded formats explicitly: five
Q&A references address a complete native parent; nine domestic/overseas references
use section-label headings. Original adapters are activated individually because
they were written for isolated use. CD-ROM0082 retains the separate original0045
execution context and final ownership assignment. Failed helper attempts and repair
receipts remain preserved. No shared pipeline module or historical package changed.

All 76,957 pre-closeout March files, 17,779 selected files, 336 global cover files,
thirty core modules and twenty-one original assembly adapters remain exact.
Ninety canonical outcomes remain: 53 readable, zero partial, nineteen non-owning
headings, seventeen references and one eligible leaf, FLC0019, with its body
unlocated. The final supplied-PDF gap disposition and verified donated472×640
cover remain unchanged. All545 supplied pages and530 original exclusions are
accounted; this does not prove original printed omission, absolute absence,
missing extent, character-perfect recovery, full proofreading or human acceptance.

Closeout recipes, requirement declaration and stage evidence:
`archive/pdf/1995-03/restoration/issue-closeout-01/`.
Retained regenerated packages and source/range/test audit reports:
`archive/pdf/1995-03/evidence/issue-closeout-01/`.
Stage validation: `archive/pdf/1995-03/restoration/issue-closeout-01/stage01-validation.json`.
Final gap/cover: `archive/pdf/1995-03/restoration/batch-99/outcome-r01/`.
Complete source accounting: `archive/pdf/1995-03/restoration/batch-98/accounting-r01/`.

March remains in progress. Next build and independently/fresh-process reproduce
the portable standalone JSON/assets issue collection and evidence companions.
Reconcile all110 classification pins, seventeen parent anchors, source accounting
and historical statuses; validate every consumer resource and ZIP archive. Run
semantic negative checks, then assess all twenty declared closeout requirements
and finish the README, commands, English handoff, committed preservation and cleanup.
July follows that separate closeout. No issue collection has yet been declared
complete.
The full March goal remains active. No reader rebuild or deployment.


## 2026-11-06 — Final March source gap and donated cover

Batch 99 finalizes the FLC 0019 supplied-PDF gap disposition and verifies the
preferred donated March cover. The canonical title, parent, absent individual folio
and absent byline remain unchanged. FLC 0019 is an eligible canonical TOC leaf whose
body remains unlocated in this supplied-PDF review. Its classification and
availability remain unresolved, with no body owner, restored body, inferred extent
or missing-page count. All ninety outcomes remain: 53 readable, zero partial,
nineteen non-owning headings, seventeen references and 1 unresolved body location.
Humor 0089 and all six forum children remain complete.

This final current-PDF outcome uses the complete 545-page accounting, all 530
original map exclusions and 100 retained source-review records, plus batch89's
contents/Q&A neighborhood review. Encoder flicker245, CDEG256-color247 and BMP
palettes250–251 remain rejected substitutions. No further blind FLC search is
queued; new identifying source evidence can reopen the gap. Structural coverage
does not prove absolute source-wide absence or original printed omission. Earlier
bounded dispositions and accounting artifacts remain immutable historical records.
Reader-card/subscription boundaries on538 and giro front539/reverse 540 remain
unchanged. Unlisted public-software186–189, game-room 190–191 and CD194–195 remain
outside canonical article ownership.

The donated `covers/9503.jpg` is visually verified as the full front cover, with
1995.3 explicitly visible. Its 472×640 RGB JPEG thumbnail uses the unchanged shared
cover policy and exactly matches the existing global derivative. Masthead, date,
main composition, barcode and price remain visible; source wear and the thin spine
edge are preserved. Prior PDF1 full-cover and PDF545 clipped-wrap observations are
reused explicitly, not counted as new page inspections. The donated original,
global cover inventory, derivatives and evidence remain unchanged. No cover
retouching or PDF fallback replacement is performed.

Six final gap/cover files reproduce independently and in a fresh process. Thirty
rehashed invalid semantic cases are rejected. All76,921 earlier March files,
thirty core PDF modules and336 global cover files remain exact. The unchanged
214-test baseline is reused here; fresh focused tests are required at issue closeout.
This checkpoint has one canonical task and one cover task, zero mapped pages,
zero newly inspected PDF pages, zero OCR and zero source corrections.

Current gap/cover artifact:
`archive/pdf/1995-03/restoration/batch-99/outcome-r01/`.
Review, recipe, reproduction, validation and preservation:
`archive/pdf/1995-03/restoration/batch-99/`.
Current complete source accounting remains:
`archive/pdf/1995-03/restoration/batch-98/accounting-r01/`.
One hundred ten final classification/accounting evidence pins are retained.

Next resolve every selected native recipe and original private assembly adapter,
rebuild the selected packages, and export/reproduce the standalone JSON/assets
issue collection. Validate all consumer resources, source crops, raw OCR provenance,
typed byte ranges, ownership and final gap/cover evidence. Run fresh focused PDF
regressions and a separate requirement-by-requirement closeout audit, then update
the handoff before July 1995. March remains in progress until these checks pass.
No complete original recovery, exact-glyph recovery, full proofreading or human
acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — All545 March source pages accounted

Batch 98 completes structural accounting for all 545 supplied PDF pages and
all 530 original map exclusions. There are no unclassified pages or unresolved
exclusion dispositions. Evidence comprises 180 direct accounting reviews, 308
restored-body review bindings and 57 classifications from preserved nonbody reviews.
All ninety canonical outcomes remain unchanged: 53 readable, zero partial, nineteen
non-owning headings, seventeen references and 1 unresolved, FLC 0019. Humor 0089 and
all six forum children remain complete. Full page accounting does not complete
article recovery or the separate issue closeout.

Direct review of the final twenty pages covers 254, 255, 261, 380–392 and 542–545.
Seventeen are independent advertisements. Page542 is the reverse of Microsoft's
promotional postcard541, with product-interest/software survey fields; it is not
assigned to the magazine reader-card or subscription bodies. Page544 is an HP
DeskJet back-cover advertisement. Page545 is a clipped wrap showing part of that
advertisement, the spine dated1995.3 and a cropped front-cover portion. The supplied
clipping remains explicit; no full cover, missing text or missing-page count is
reconstructed. No FLC body is found in this range. No OCR or source correction.

The full audit resolves every page's source image/hash, original geometry and
classification evidence, backed by 100 actual review records. All 545 PNGs pass
integrity/geometry checks. All53 selected package maps, 308 body pages, 309 owner/page
records and three retained-render bridges resolve. Every original included map
region and all530 excluded rectangles resolve without changing their source maps.
The exclusions comprise 515 furniture regions, twelve advertisements, one publisher
naming notice and two other-owner areas across297 pages. Shared538 retains original
reader-card/subscription boundaries and rotations; giro front539/reverse 540 remains
preserved. Unlisted public-software186–189, game-room 190–191 and CD194–195 remain
accounted without creating canonical articles. All525 previously completed rows
remain unchanged. Historical reviews are reused, not claimed as new inspections.

A failed audit attempt used the wrong source field name for native maps. The
attempt and repair receipt remain; the checker now reads the existing map.source
schema. No source evidence or article package changed. The corrected complete
source audit passes. Five accounting files reproduce independently and in a fresh
process;21 semantic faults reject. All 76,854 earlier March files and thirty core
modules remain exact; the unchanged214-test baseline is reused.

Current accounting: `archive/pdf/1995-03/restoration/batch-98/accounting-r01/`.
Full audit: `archive/pdf/1995-03/restoration/batch-98/whole-source-audit.json`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-98/`.
One hundred eight final classification/accounting pins are retained. Earlier
accounting artifacts remain immutable historical snapshots.

Next finalize the FLC0019 eligible/unlocated supplied-PDF gap disposition from the
completed structural accounting and retained contents/Q&A evidence. Verify the
preferred donated cover and its provenance; `covers/9503.jpg` and an existing
thumbnail are present but final cover verification remains pending. Then revalidate
original-adapter assemblies and export/rebuild standalone JSON/assets with separate
issue closeout before July. No absolute source-wide FLC absence, original print
omission, exact-glyph recovery, full proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March page accounting advances to 525 pages

Batch 97 completes accounting for 525 of 545 physical pages: 160 directly
reviewed source pages, 308 restored-body pages with preserved review bindings and
57 pages classified from explicit earlier observations. All ninety canonical
outcomes remain unchanged: 53 readable, zero partial, nineteen non-owning headings,
seventeen references and 1 unresolved, FLC 0019. Humor 0089 and all six forum children
remain complete. No article package or canonical identity changes.

Direct review covers PDF 141–150, 158, 225–231, 237 and 253. All twenty pages are
advertisements: notebooks, monitors, Oksori hardware/media, motherboards, Video-CDs,
remote-control products, books, storage/network equipment and technical journals.
The newspaper-style endorsements on 146 belong to Oksori's commercial promotion;
no canonical editorial body is created. The Ahn book advertisement on 158 remains
separate from the restored developer/editorial articles. Publisher catalogues on
225, 230–231 and 237 and journal promotion on 253 remain outside article extraction.

Pages 225/226, previously rendered without recorded inspection, are now directly
reviewed and classified. The prior rendered-only records remain immutable; current
page evidence points to this actual review. No printed folio is inferred and no FLC
body is found in this bounded set. Review start was prospective, and elapsed wall
time includes analysis and evidence reconciliation. No OCR or source correction.

All 505 previously completed page rows remain exactly unchanged. The 308 body-review
bindings, 57 earlier nonbody classifications and all 530 resolved original map
exclusions remain preserved: 515 furniture regions, twelve advertisements, one
publisher naming notice and two other-owner areas. Shared 538 retains its original
reader-card/subscription boundaries and rotations. Giro front 539/reverse 540,
unlisted public-software 186–189, game-room 190–191 and CD reviews 194–195 remain
accounted. Advertising labels on 122/139 remain literal; postcard reverse542 is
still pending and is not inferred from its already reviewed front.

Five accounting files reproduce independently and in a fresh process. Nineteen
semantic faults reject. All 76,791 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused. Current source images and
geometry validate. All ninety canonical outcomes and article packages are unchanged.

Current accounting: `archive/pdf/1995-03/restoration/batch-97/accounting-r01/`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-97/`.
One hundred seven final classification/accounting pins are retained. Only twenty
primary pages remain: 254, 255, 261, 380–392 and 542–545. No original map-exclusion
disposition remains pending. Earlier accounting artifacts remain historical snapshots.

Next directly review those final twenty pages. Final FLC eligibility/gap disposition,
cover preservation, original-adapter assembly revalidation and standalone JSON/assets
export/rebuild with separate issue closeout remain required before July. No whole-PDF
FLC absence, exact-glyph recovery, full proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March page accounting advances to 505 pages

Batch 96 completes accounting for 505 of 545 physical pages: one hundred forty directly
reviewed front pages, 308 restored-body pages with preserved review bindings and
57 pages classified from explicit earlier observations. All ninety canonical
outcomes remain unchanged: 53 readable, zero partial, nineteen non-owning headings,
seventeen references and 1 unresolved, FLC 0019. Humor 0089 and all six forum children
remain complete. No article package or canonical identity changes.

Direct review of PDF 121–140 finds twenty full-page advertisements: FaxMessenger,
요술바람, LG computers, storage/video equipment, COBOL, English-learning software,
a CD-ROM encyclopedia, Word, UPS equipment, networking, printers, video compression,
OCR, CD-ROM drives, dictionary software, business software and a multimedia notebook.
Descriptive spread relationships remain for 122–123 and 124–125. The advertising
folios광고110 on PDF122 and광고120 on PDF139 are preserved as observed labels;
they do not establish editorial page numbers or offsets. No FLC body is found in
this range. The review start was recorded prospectively; elapsed wall time includes
analysis and evidence reconciliation. No OCR or source correction occurred.

All 485 previously completed page rows remain exactly unchanged. The 308 body-review
bindings, 57 earlier nonbody classifications and all 530 resolved original map
exclusions remain preserved. The exclusions still comprise 515 furniture regions,
twelve advertisements, one publisher naming notice and two other-owner areas.
Shared 538 retains the original reader-card/subscription boundaries and rotations.
Giro front 539/reverse 540, unlisted public-software 186–189, game-room 190–191 and
CD reviews 194–195 remain accounted. Rendered-only 225/226 and postcard reverse542
remain pending; earlier observations are not expanded by inference.

Five accounting files reproduce independently and in a fresh process. Nineteen
semantic faults reject. All 76,728 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused. Current source images and
geometry validate, and all ninety canonical outcomes and article packages remain
unchanged. The selected prior-classification evidence is copied exactly.

Current accounting: `archive/pdf/1995-03/restoration/batch-96/accounting-r01/`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-96/`.
One hundred six final classification/accounting pins are retained. There are
40 primary pages still unclassified; no original map-exclusion disposition remains
pending. Earlier accounting artifacts remain immutable historical snapshots.

Next inspect PDF 141–150, 158, 225–231, 237 and 253: twenty remaining supplied pages.
Then finish the final twenty primary-page classifications. Final
FLC eligibility/gap disposition, cover preservation, original-adapter assembly
revalidation and standalone JSON/assets export/rebuild with separate issue closeout
remain required before July. No whole-PDF FLC absence, exact-glyph recovery, full
proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March page accounting advances to 485 pages

Batch 95 completes accounting for 485 of 545 physical pages: one hundred twenty directly
reviewed front pages, 308 restored-body pages with preserved review bindings and
57 pages classified from explicit earlier observations. All ninety canonical
outcomes remain unchanged: 53 readable, zero partial, nineteen non-owning headings,
seventeen references and 1 unresolved, FLC 0019. Humor 0089 and all six forum children
remain complete. No article package or canonical identity changes.

Direct review of PDF 101–120 finds twenty full-page advertisements: PowerPC/486,
Windows NT training, scanners, MPEG boards, color printers, controller cards,
monitor filters, BIT training, Microsoft Home Mouse, Xter computers, HP cartridges,
graphics hardware, PVCS, Borland tools, Q+E/DataDirect and carrying cases. Descriptive
spread relationships remain for 100–101, 108–109, 112–113 and 114–115. The sideways
hardware advertisement on 116 retains its supplied orientation; no article body is
created from advertising copy. No printed folios are inferred and no FLC body is
found in this range. The review start was recorded prospectively; elapsed wall time
includes analysis and evidence reconciliation. No OCR or source correction occurred.

All 465 previously completed page rows remain exactly unchanged. The 308 body-review
bindings, 57 earlier nonbody classifications and all 530 resolved original map
exclusions remain preserved. The exclusions still comprise 515 furniture regions,
twelve advertisements, one publisher naming notice and two other-owner areas.
Shared 538 retains the original reader-card/subscription boundaries and rotations.
Giro front 539/reverse 540, unlisted public-software 186–189, game-room 190–191 and
CD reviews 194–195 remain accounted. Rendered-only 225/226 and postcard reverse542
remain pending; earlier observations are not expanded by inference.

Five accounting files reproduce independently and in a fresh process. Seventeen
semantic faults reject. All 76,665 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused. Current source images and
geometry validate, and all ninety canonical outcomes and article packages remain
unchanged. The selected prior-classification evidence is copied exactly.

Current accounting: `archive/pdf/1995-03/restoration/batch-95/accounting-r01/`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-95/`.
One hundred five final classification/accounting pins are retained. There are
60 primary pages still unclassified; no original map-exclusion disposition remains
pending. Earlier accounting artifacts remain immutable historical snapshots.

Next inspect PDF 121–140, then finish the remaining primary-page accounting. Final
FLC eligibility/gap disposition, cover preservation, original-adapter assembly
revalidation and standalone JSON/assets export/rebuild with separate issue closeout
remain required before July. No whole-PDF FLC absence, exact-glyph recovery, full
proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March page accounting advances to 465 pages

Batch 94 completes accounting for 465 of 545 physical pages: one hundred directly
reviewed front pages, 308 restored-body pages with preserved review bindings and
57 pages classified from explicit earlier observations. All ninety canonical
outcomes remain unchanged: 53 readable, zero partial, nineteen non-owning headings,
seventeen references and 1 unresolved, FLC 0019. Humor 0089 and all six forum children
remain complete. No article package or canonical identity changes.

Direct review of PDF 81–100 finds twenty full-page advertisements: FaxMan, Samsung
computers and monitors, Smart modems, IBM dealer promotions, PowerView, Visual C++,
CA-Visual Objects, Video-CDs, CTL computers and motherboards, JAPAN9, a CD-ROM drive
and PowerPC/486. The Samsung monitor advertising sequence on 84–88 retains each
supplied panel separately. Similar images on 85/86 have different visible text;
no deduplication, missing-text reconstruction or assumed original panel order is
introduced. Samsung82/83 and IBM90/91 retain descriptive spread relationships.
No printed folios are inferred and no FLC body is found in this range. The review
start was recorded prospectively; elapsed wall time includes analysis and evidence
reconciliation. No OCR or source correction was performed.

All 445 previously completed page rows remain exactly unchanged. The 308 body-review
bindings, 57 earlier nonbody classifications and all 530 resolved original map
exclusions remain preserved. The exclusions still comprise 515 furniture regions,
twelve advertisements, one publisher naming notice and two other-owner areas.
Shared 538 retains the original reader-card/subscription boundaries and rotations.
Giro front 539/reverse 540, unlisted public-software 186–189, game-room 190–191 and
CD reviews 194–195 remain accounted. Rendered-only 225/226 and postcard reverse542
remain pending; earlier observations are not expanded by inference.

Five accounting files reproduce independently and in a fresh process. Seventeen
semantic faults reject. All 76,602 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused. Current source images and
geometry validate, and all ninety canonical outcomes and article packages remain
unchanged. The selected prior-classification evidence is copied exactly.

Current accounting: `archive/pdf/1995-03/restoration/batch-94/accounting-r01/`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-94/`.
One hundred four final classification/accounting pins are retained. There are
80 primary pages still unclassified; no original map-exclusion disposition remains
pending. Earlier accounting artifacts remain immutable historical snapshots.

Next inspect PDF 101–120, then finish the remaining primary-page accounting. Final
FLC eligibility/gap disposition, cover preservation, original-adapter assembly
revalidation and standalone JSON/assets export/rebuild with separate issue closeout
remain required before July. No whole-PDF FLC absence, exact-glyph recovery, full
proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March page accounting advances to 445 pages

Batch 93 completes accounting for 445 of 545 physical pages: eighty directly
reviewed front pages, 308 restored-body pages with preserved review bindings and
57 pages classified from explicit earlier observations. All ninety canonical
outcomes remain unchanged: 53 readable, zero partial, nineteen non-owning headings,
seventeen references and 1 unresolved, FLC 0019. Humor 0089 and all six forum children
remain complete. No article package or canonical identity changes.

Direct review of PDF 61–80 finds twenty full-page advertisements. The range includes
NT workstations, Canon and Ssangyong printers, GoldStar and Speed Star computers,
BackOffice and network integration, motherboard and sound-card products, FoxPro
and Access, SGI and HP equipment, online services, VoiceMan and 씨앗. Advertising
spreads retain descriptive continuity across 60–61, 64–65, 68–69, 72–73, 74–75 and
76–77 without creating canonical bodies. The Seorak CD-ROM advertisement on 63 is
distinct from canonical review 0075 on 193. No printed folios are inferred and no
FLC body is found in this range. The prospective review interval includes analysis
and evidence reconciliation; no OCR or source correction was performed.

All 425 previously completed page rows remain exactly unchanged. The 308 body-review
bindings, 57 earlier nonbody classifications and all 530 resolved original map
exclusions remain preserved. The exclusions still comprise 515 furniture regions,
twelve advertisements, one publisher naming notice and two other-owner areas.
Shared 538 retains the original reader-card/subscription boundaries and rotations.
Giro front 539/reverse 540, unlisted public-software 186–189, game-room 190–191 and
CD reviews 194–195 remain accounted. Rendered-only 225/226 and postcard reverse542
remain pending; earlier observations are not expanded by inference.

Five accounting files reproduce independently and in a fresh process. Seventeen
semantic faults reject. All 76,539 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused. Current source images and
geometry validate, and all ninety canonical outcomes and article packages remain
unchanged. The selected prior-classification evidence is copied exactly.

Current accounting: `archive/pdf/1995-03/restoration/batch-93/accounting-r01/`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-93/`.
One hundred three final classification/accounting pins are retained. There are
100 primary pages still unclassified; no original map-exclusion disposition remains
pending. Earlier accounting artifacts remain immutable historical snapshots.

Next inspect PDF 81–100, then finish the remaining primary-page accounting. Final
FLC eligibility/gap disposition, cover preservation, original-adapter assembly
revalidation and standalone JSON/assets export/rebuild with separate issue closeout
remain required before July. No whole-PDF FLC absence, exact-glyph recovery, full
proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March page accounting advances to 425 pages

Batch 92 completes accounting for 425 of 545 physical pages: sixty directly
reviewed front pages, 308 restored-body pages with preserved review bindings and
57 additional pages classified from explicit earlier observations. All ninety
canonical outcomes remain unchanged: 53 readable, zero partial, nineteen non-owning
headings, seventeen references and 1 unresolved, FLC 0019. Humor 0089 and all six
forum children remain complete. No article package or canonical identity changes.

The 57 reused classifications are bound to 25 actual review records, their exact
source PNGs, original checkpoint source identities and matching source geometry:
47 full-page advertisements, eight unlisted editorial pages, the non-owning
Information Radar divider on 159 and the independent Microsoft commercial postcard
on 541. Public-software pages 186–189, game-room 190–191 and CD reviews 194–195 are
accounted as unlisted editorial material; no new canonical body is created. The
later batch80 finding for 194–195 supersedes earlier pending ownership notes.

The initial 55-binding discovery result remains intact. Explicit source-page lists
in batches24/26 supply the two remaining review declarations for advertisements
317/325, producing the selected 57-binding revision. A failed pre-export collector
attempt and repair receipt remain: when a prior batch has no local source-metadata
copy, its preserved source identity is checked against original batch01 metadata.
Printed folios are taken only from matching per-page observations, never inherited
from the preceding article's ending record. Rendered-only 225/226 and unreviewed
postcard reverse 542 remain pending. No prior image was newly inspected here.

Direct review of PDF 41–60 finds twenty full-page advertisements, including NEWTEC,
Sindo Ricoh, Adtec, Compaq, Intel, LEO notebooks, communications products, training,
AutoCAD and Windows NT equipment. No printed folio is inferred and no FLC body is
found in this range. Review start was prospective; elapsed wall time includes
analysis and evidence reconciliation. No OCR or source correction was performed.

All 348 earlier completed page rows remain exactly unchanged, including the 308
body-review bindings and 530 reconciled map exclusions on 297 pages: 515 furniture
regions, twelve independent advertisements, one publisher naming notice and two
other-owner areas. Shared 538 still preserves reader-card 0086 on raw x=0–0.721
and subscriptions 0087 on x=0.721–1, with original rotations and independent bodies.
Giro front 539/reverse 540 remain preserved. Publisher advertisements 202–203 remain
excluded from the book-review bodies and fully accounted.

Five accounting files reproduce independently and in a fresh process; seventeen
semantic faults reject. All 76,469 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused. Source images, metadata,
review pointers and actual page declarations validate for every reused classification.

Current accounting: `archive/pdf/1995-03/restoration/batch-92/accounting-r01/`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-92/`.
One hundred two final classification/accounting pins are retained. There are
120 primary pages still unclassified; no original map-exclusion disposition remains
pending. Earlier accounting artifacts remain immutable historical snapshots.

Next inspect PDF 61–80 and continue the remaining primary-page accounting. Final
FLC eligibility/gap disposition, cover preservation, original-adapter assembly
revalidation and standalone JSON/assets export/rebuild with separate issue closeout
remain required before July. No whole-PDF FLC absence, exact-glyph recovery, full
proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March review and exclusion evidence reconciled

Batch 91 completes accounting for 348 of 545 physical pages: forty directly
reviewed front pages and 308 restored-body pages linked to preserved source review.
All ninety canonical outcomes remain unchanged: 53 readable, zero partial, nineteen
non-owning headings, seventeen references and 1 unresolved, FLC 0019. Humor 0089
and all six forum children remain complete. No source body or identity is rewritten.

All 308 restored pages now have explicit review/render bindings, backed by 73
actual review records, their source metadata and exact retained full-page images.
Three documented retained-render links resolve pages 152/153/156; a scalar review
declaration resolves 218. The initial 304-binding discovery result remains intact.
No prior page image was newly inspected in this checkpoint; existing review is reused.
Image geometry and original source identity validate. Render existence alone still
does not establish review, and planned extents are not substituted for actual records.

All 530 original map exclusions on 297 pages are reconciled from their exact
rectangles, 91 distinct source notes and saved source reviews: 515 pieces of page
furniture, twelve independent advertisements, one publisher naming notice and two
areas belonging to another canonical owner. Original maps stay immutable. Shared
538 remains reader-card 0086 on raw x=0–0.721 and subscriptions 0087 on x=0.721–1;
reader rotation is 90° and subscription rotation is 0°. Existing final batch88
ownership evidence resolves both exclusions without duplicated bodies or coordinate
rewrites. Publisher advertisements 202–203 remain excluded from book-review bodies.

Direct review of PDF 21–40 finds twenty full-page advertisements, including continued
spreads for YU&I, Ilsacheonri, Acer and Garnet. The DOCS OPEN advertisement on 30
is distinct from canonical review 0047. No printed folios are inferred and no FLC
body is found in this range. Review start and elapsed wall time were recorded
prospectively; that interval includes analysis and evidence reconciliation, not
pure manual-review time. No OCR or source correction was performed.

Five accounting files reproduce independently and in a fresh process. All slots,
source geometry, review links, exclusion dispositions and shared ownership validate;
22 semantic faults reject. All 76,399 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused. All ninety canonical
outcomes and all native/assembled article packages remain unchanged.

Accounting artifact: `archive/pdf/1995-03/restoration/batch-91/accounting-r01/`.
Source audit, reproduction and validation: `archive/pdf/1995-03/restoration/batch-91/`.
One hundred one final classification/accounting pins are retained. There are
197 primary pages still unclassified; no original map-exclusion disposition remains
pending. Earlier provisional accounting files are immutable historical snapshots;
the issue ledger points to the current accounting artifact.

Next classify remaining primary pages using explicit prior observations or bounded
direct review; inspect PDF 41–60 next. Preserve giro front 539/reverse 540 and unlisted
CD 194–195, public-software 186–189 and game-room 190–191 in final accounting.
Final FLC eligibility/gap disposition, cover preservation, original-adapter assembly
revalidation and standalone JSON/assets export/rebuild with separate issue closeout
remain required before July. No whole-PDF FLC absence, exact-glyph recovery, full
proofreading or human acceptance is claimed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. No reader rebuild or deployment.

## 2026-11-06 — March source accounting initialized

Batch 90 initializes all 545 physical source-page records and begins final page
accounting with direct review of PDF 1–20. All ninety canonical outcomes remain
unchanged: 53 readable, zero partial, nineteen non-owning headings, seventeen
references and 1 unresolved, FLC 0019. Humor 0089 and all six forum children remain
complete; no article body or canonical identity is added or rewritten.

The selected ownership index binds 53 packages to 308 physical pages and 309
owner/page records; page 538 has two existing owners. There are 530 original map
exclusions on 297 pages, including ordinary headers/footers, advertisements and
shared areas. These are inventoried exactly and await explicit reconciliation;
the count does not represent 530 missing bodies. The discovery index retains
222 prior review/preflight/mapping records and renders for 384 page identities.
Render existence alone is not accepted as evidence of review.

Twenty complete supplied pages were inspected: front cover 1, contents 4,
contents/colophon 5, fifteen full-page advertisements, advertising insert 19 and
blank scan 20. Sparse teaser 12 is advertising, not blank. Page 16 has sideways
advertising; original PDF rotation metadata stays unchanged. Insert 19 and blank
20 retain their smaller landscape dimensions, 427.44×251.76pt and 426×257.52pt.
No normal-page geometry, missing-page count or historical omission is inferred.
The cover visibly identifies March 1995; cover installation remains separate.
FLC is listed in contents 4, but its body is not on these twenty pages. The bounded
lookup remains unresolved without a whole-PDF absence claim or final eligibility decision.

Primary material is known for 328 pages: 308 selected-body pages and twenty current
whole-page reviews. Another 217 primary classifications remain pending. Only the
current twenty pages have complete accounting records in this initial ledger;
the 525 remaining records need prior-evidence reconciliation or direct review.
Restored article portions do not automatically classify excluded or unmapped areas.
All 530 exclusions remain explicitly pending in this initial accounting artifact.

Five accounting files reproduce independently and in a fresh process. All 545
slots, original geometry, ownership links and pending states validate; twenty
semantic faults reject. All 76,333 earlier March files and thirty core modules
remain exact, and the unchanged 214-test baseline is reused. No new OCR or source
correction was performed. An initial collector invoked the generic legacy assembly
checker, which cannot project the custom MUD listing index. That failed script is
retained. The collector now checks schemas, complete inventories and all file pins,
and binds the prior specialized validation/reproduction. Original assembly adapters
must be used again at issue closeout; no package or core code was changed.

Accounting artifact: `archive/pdf/1995-03/restoration/batch-90/accounting-r01/`.
Reproduction, source review and validation: `archive/pdf/1995-03/restoration/batch-90/`.
One hundred final classification/accounting pins are retained.
Next reconcile prior review evidence and inspect PDF 21–40, then continue bounded
accounting. Preserve shared 538 ownership, giro front 539/reverse 540, publisher
advertisements 202–203 and unlisted CD 194–195, public-software 186–189 and
game-room 190–191. Final FLC disposition, cover preservation, standalone JSON/assets
export/rebuild and separate closeout remain required before July.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one canonical task, zero mapped pages and twenty outside lookups.
The full March goal remains active. Exact glyphs, full proofreading and human acceptance
remain unverified. No reader rebuild or deployment.

## 2026-11-06 — March humor and bounded FLC lookup

Batch 89 completes humor 0089 on PDF 536/observed printed 528 and records a
bounded lookup for FLC 0019. Canonical title, parent 0083 and folio 528 remain
unchanged. All six forum children 0084–0089 are now readable; their parent stays
non-owning and the physical bodies remain scattered. No byline or artist is inferred.

The humor page preserves two jokes, nine story paragraphs including a separately
set italic punchline, and an independent invitation with two paragraphs. Original
banner/cartoon images supplement four separately serialized hand-drawn labels.
The cartoon retains incidental invitation-edge fragments; invitation text is
serialized once. Small lettering and italic wordplay remain localized candidates.
Printed `있는데.` and `안되여` are retained without punctuation or grammar repair.

All 58 native files and three status files reproduce independently and in fresh
processes. Fourteen crops are pixel-exact; twelve OCR outcomes, twelve text blocks,
31 physical reading rows, two figures and 145 typed ranges validate. Twelve initial
recognitions, zero retries, one source correction pass, two retained maps and two
pre-OCR margin refinements were used, with zero within/post-pass text repairs.
Twenty-one native and thirteen status faults reject. One structural verifier
assertion omitted the expected figure count; the failed script and fixture repair
remain preserved, with no source/OCR/text/package change. Fifty-one frozen status
fields resolve externally. All 76,074 earlier March files and thirty core modules
remain exact; the unchanged 214-test baseline is reused.

FLC 0019 is explicitly listed in contents 4 but remains unlocated after review of
the complete Q&A bundle 244–249 and neighboring 238–243/250–252. Video-encoder
flicker, CDEG 256-color still images and About BMP palettes are different topics.
No synthetic body or anchor is created, no missing-page count is inferred, and no
whole-PDF absence is claimed. Final eligibility/gap disposition remains pending.

Packages: `archive/pdf/1995-03/packages/batch-89-r01/`.
Current forum and bounded FLC status: `archive/pdf/1995-03/classifications/batch-89-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-89/`.
Ninety-nine final classification/accounting pins are retained. Totals: 53 readable,
zero partial, nineteen non-owning headings, seventeen references and
1 unresolved: FLC 0019. Exact glyphs, encoded bytes, full proofreading and human
acceptance remain unverified.

Next prepare complete 545-page accounting using preserved evidence and bounded
review of unaccounted pages. Shared 538 ownership remains reader 0086 left and
subscriptions 0087 right; giro front 539/reverse 540 belongs to 0087. Microsoft
postcard 541/reverse 542 and remaining tail 543–545 need accounting. Introduction
0082 owns 458; special-feature 0045 and forum 0083 remain non-owning. Library 0067
has all fourteen canonical descendants complete. Keep publisher advertisements
202–203 and unlisted CD 194–195, public-software 186–189 and game-room 190–191 in
final page accounting. Resolve the remaining FLC gap explicitly, preserve the cover,
and build/rebuild the separate standalone issue export before closeout and July.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one mapped page and nineteen outside lookups.
The full March goal remains active through final accounting, cover and separate closeout.
No reader rebuild or deployment.

## 2026-11-06 — March subscriptions and advertising index

Batch 88 completes subscriptions 0087 on noncontiguous PDF 533/538–540 and
advertising index 0088 on PDF 534–535. Canonical titles, parent 0083 and folio
references 525/526 remain unchanged; no observed body folios or bylines are
invented. Forum 0083 remains non-owning, with five readable children 0084–0088
and only humor 0089 pending.

All 608 native files and two external status files reproduce independently and
in fresh processes. The 157 crops are pixel-exact; 145 OCR outcomes, 145 blocks,
933 nonblank physical reading rows, twelve original figures and 3,379 typed ranges
validate. There were 145 initial recognitions, zero retries, one source correction
pass, four retained maps, twelve pre-OCR crop refinements and zero within/post-pass
text repairs. Forty native and thirteen status faults reject; 77 frozen fields
resolve externally. All 74,027 earlier March files and thirty core modules remain
exact; the unchanged 214-test baseline is reused.

Subscriptions preserve twenty rate cells, fifteen CD-retailer city groups and
57 national distributor entries with eleven merged province labels. The final
overseas region cell retains its two physical lines. Historical names, phone
numbers, prices and geographic groupings remain literal. Giro front 539 and
reverse 540 use clockwise 90° and 270° corrections respectively. Twenty-five
response-field groups remain blank, including six postcode boxes and three
publication choices. Three reverse rate groups remain separate. MICR signs are
Unicode visual approximations, without machine verification.

Shared page 538 ownership is final: reader-card 0086 owns raw x=0–0.721;
subscriptions 0087 owns raw x=0.721–1. Subscription 538 keeps its original
orientation and excludes the reader form. The earlier reader package stays
immutable; its creation-time pending ownership is resolved externally. The giro
reverse includes ancillary publisher purposes, five business items and thirteen
shareholder readings. Faint names and the heading at the source edge remain
localized candidates. PDF 541 begins a separate Microsoft postcard; its reverse
542 remains outside this checkpoint.

The advertising index preserves four panels with 36/36/36/32 rows: 140 records,
560 body cells, 558 nonblank cells, two explicit source blanks and sixteen headers.
The telephone and product cells for 금성테크노피아 remain empty. Printed references
such as 표4, 표3, 내지1 and 80-1~4, literal USRovotics and unusual telephone groupings
are retained. Advertisement targets and current contact validity remain unverified;
no automatic advertisement links are created.

Packages: `archive/pdf/1995-03/packages/batch-88-r01/`.
Current forum/shared-page status: `archive/pdf/1995-03/classifications/batch-88-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-88/`.
Ninety-seven final classification/accounting pins are retained. Totals: 52 readable,
zero partial, nineteen non-owning headings, seventeen references and
2 unresolved: FLC 0019 and humor 0089. Exact glyphs, encoded bytes, full proofreading
and human acceptance remain unverified.

Next restore humor 0089 on PDF 536 and perform bounded FLC 0019 lookup/accounting.
Introduction 0082 owns 458; special-feature 0045 and forum 0083 remain non-owning.
Library 0067 is complete for all fourteen canonical descendants across 180–207.
Keep publisher advertisements 202–203 and unlisted CD 194–195, public-software 186–189
and game-room 190–191 in final page accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses six mapped pages and five outside lookups.
The full March goal remains active through remaining outcomes, 545-page accounting,
cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March bulletin and reader card

Batch 87 completes bulletin 0085 on PDF 532 / printed 524 and reader-card 0086
on noncontiguous PDF 528–529 / printed 520–521 plus detached card 537–538, with
no folios on the card. Only the reader-form portion of shared page 538 belongs
to 0086. Canonical titles, parents, folios and absent bylines remain unchanged.
Forum 0083 remains non-owning, with three readable children 0084–0086 and three
unresolved children 0087–0089.

All 410 native files and two external status files reproduce independently and
in fresh processes. The 115 crops are pixel-exact; 93 OCR outcomes, 92 blocks,
207 physical rows, seven body paragraphs, 22 original images and 1,186 typed ranges
validate. There were 93 initial recognitions, zero retries, one source correction
pass, two maps and zero crop refinements or within/post-pass transcription changes.
Forty-two native and thirteen status faults reject; 53 frozen fields resolve
externally. All 72,797 prior March files and thirty core modules remain exact;
the unchanged 214-test baseline is reused.

The bulletin preserves eleven disk-content records in three groups of 1/8/2,
including printed article folios and literal paths. The HTML description crosses
columns with one LF join. No disk-content verification or automatic download/CD
link is inferred. Four price cells and four headers accompany the original grid.
Purchasing instructions and historical contact/payment numbers remain literal;
unbalanced postage parentheses and printed DCC remain unrepaired source context.

The reader pages retain three blank current-quiz boxes and the separate prior
answer 색인어. Fifteen product-photo/caption groups name sixteen current gifts.
The current PC-DIC quantity is missing in print; no numeral is inferred.
VOCABURARY remains as printed despite different product-box spelling. Fifteen
prior prize groups contain nineteen winners with source-linked names, printed
addresses and rows. Current and prior gift counts are not reconciled across periods.

Original card images preserve eleven blank response-field groups, six sender
postcode boxes and the printed recipient 137-073. Historical postage dates remain
unverified. Reverse 538 has an explicit clockwise 90° correction; page 537 retains
its original orientation and separately transcribed rotated brand. No form is
filled. The subscription panel on raw page 538 x=0.721–1 / upright y=0.721–1 is excluded
pending 0087 ownership. Separate giro 539 is inspected; reverse 540 is uninspected.
Earlier notice 533 observations no longer establish complete subscription scope.

Packages: `archive/pdf/1995-03/packages/batch-87-r01/`.
Current forum/card status: `archive/pdf/1995-03/classifications/batch-87-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-87/`.
Ninety-six final classification/accounting pins are retained. Totals: 50 readable,
zero partial, nineteen non-owning headings, seventeen references and
4 unresolved: 0019 and 0087–0089. Exact glyphs, encoded bytes, full proofreading
and human acceptance remain unverified.

Next restore subscriptions 0087 and advertising index 0088. Confirm the complete
subscription extent from 533, panel 538, giro 539 and uninspected reverse 540 with
independent boundaries before mapping. Index 0088 is observed on 534–535. Split
if the extent exceeds the checkpoint bounds. Then restore humor 0089 and perform
bounded FLC 0019 lookup/accounting. Introduction 0082 owns 458; special-feature 0045
and forum 0083 remain non-owning. Library 0067 is complete for all fourteen
canonical descendants across its observed physical extent 180–207.
Keep publisher advertisements 202–203 and unlisted CD 194–195, public-software 186–189
and game-room 190–191 in final page accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses five mapped pages and seven outside lookups.
The full March goal remains active through remaining outcomes, 545-page accounting,
cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March April-preview and prize notice

Batch 86 completes April preview0084 on PDF 258–259 / printed250–251 and
independent prize notice0090 on PDF257, with no visible folio. Canonical titles,
parents, folios and absent article bylines remain unchanged. Forum0083 remains
non-owning; prize0090 remains a root entry outside that group. Independent
advertisements256/260 establish the outer boundaries.

All 278 native files and two external status files reproduce independently and
in fresh processes. The 70 crops are pixel-exact; 64 OCR outcomes, 62 blocks,
225 physical rows, 20 body paragraphs, six original images and 1,253 typed ranges
validate. There were 64 initial recognitions, zero retries, one source correction
pass, two maps and zero crop refinements or within/post-pass transcription changes.
Forty native and twelve status faults reject; twelve frozen fields resolve
externally. All 71,960 prior March files and thirty core modules remain exact;
the unchanged 214-test baseline is reused.

The prize notice preserves 60 winner records across 65 physical list rows:
MSDN July10, MSDN April20 and TechNet30. Five addresses wrap. The line
대우통신(주) 연구지원실 continues 이갑상 rather than adding a winner; the preliminary
count concern is resolved and all printed totals match. Six columns read downward
independently. Each record retains its name, printed address, physical rows and
prize heading. The product photo and two original grids have no invented captions.
Approximate application wording and small locality/name glyph candidates remain;
no address normalization or historical identity verification is claimed.

The April preview preserves sixteen independent notices and nineteen body
paragraphs, four Internet-feature parts, a separate slogan and three colored
panels. P&P and About are preview material. Two within-page image-wrap joins
retain LF; no prose joins independent notices or pages. The printed39-digit
number keeps its21/18-digit physical wrap, checked against source pixels after
OCR omitted one zero. COMM.DRV, WM_COMMNOTIFICATION, Shell Account, ODBC,
67자모 and P&P remain literal. The araea logo is a Unicode approximation.
Consultant 이준희 belongs to the announced About column, not the article byline.
Future publication/broadcast and historical technical claims remain unverified.

Packages: `archive/pdf/1995-03/packages/batch-86-r01/`.
Current forum/prize status: `archive/pdf/1995-03/classifications/batch-86-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-86/`.
Ninety-five final classification/accounting pins are retained. Totals:48 readable,
zero partial, nineteen non-owning headings, seventeen references and
6 unresolved:0019 and0085–0089. Exact glyphs, encoded bytes, full proofreading
and human acceptance remain unverified.

Next restore bulletin0085 on532 and reader-card/winners0086 from528–529 and
detached card537. Inspect reverse538 and independent boundaries before mapping
its complete noncontiguous extent. Then restore subscriptions0087,index0088 and
humor0089. FLC0019 awaits bounded lookup/accounting. Introduction0082 owns458;
special-feature0045 and forum0083 remain non-owning. Library0067 is complete for
all fourteen canonical descendants across its observed physical extent180–207.
Keep publisher advertisements202–203 and unlisted CD194–195,public-software186–189
and game-room190–191 in final page accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses three mapped pages and three outside lookups.
The full March goal remains active through remaining outcomes,545-page accounting,
cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March CD-ROM introduction and forum ownership

Batch 85 completes CD-ROM introduction0082 on PDF 458 / observed printed450
and classifies forum0083 as non-owning. Cover1, contents5 and independent
boundaries457/459 establish the introduction's identity. Its missing canonical
folio, byline and root parent remain unchanged. Special-feature0045 remains
non-owning; its original editorial context is preserved as evidence. The existing
NT0046 and PC DOCS0047 bodies remain unchanged.

All35 batch49 crops,30 OCR outcomes and30 corrected texts are reused unchanged.
The original map/settings retain0045 execution identity; a private adapter binds
only the new owning package to0082, preserves original execution documents and
passes explicit field-change checks. There is no new mapping, OCR, correction
pass, crop change or transcription change. The137 native files and four external
classification/evidence files reproduce independently and in fresh processes.
All35 crops are pixel-exact;42 physical rows and182 typed ranges validate.

The introduction retains one six-line paragraph, three screenshots/captions,
an original whole-page reference image and a directory diagram with23 labels,
two roots and21 branches. Printed DEGUG, KNOWLDGE and I386 glyph candidates,
eight local uncertainties and the Share As / Display Settings caption-image
discrepancy remain. No verified disc contents or automatic CD association is claimed.
Thirty-four invalid identity, range, source-context and ownership cases reject.
A failed verifier path-base comparison is retained and corrected; no package
or source data changed. All71,601 prior March files and thirty core modules remain
exact; the unchanged214-test baseline is reused. Exact glyphs,bytes,historical
claims,full proofreading and human acceptance remain unverified.

Forum0083 organizes six independent child bodies, with no shared article body
or contiguous physical section. Located candidates are April preview258–259,
bulletin532, reader-card/winners528–529 plus detachable card537, subscriptions533,
advertising index534–535 and humor536. Reverse538 and the full noncontiguous card
extent remain unverified. Missing observed folios are not inferred. All six child
outcomes remain unresolved; canonical order and parentage stay unchanged.
Independent prize notice0090 is located on257, outside the forum group.

Package: `archive/pdf/1995-03/packages/batch-85-r01/cd-introduction/`.
Ownership/forum/accounting evidence: `archive/pdf/1995-03/classifications/batch-85-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-85/`.
Ninety-four final classification/accounting evidence pins are retained. Totals:
46 readable, zero partial, nineteen non-owning headings, seventeen references and
8 unresolved:0019 and0084–0090.

Next restore April preview0084 on258–259 and prize notice0090 on257, then the
remaining forum children. Inspect card537/538 before finalizing0086's extent.
FLC0019 awaits bounded lookup/accounting. Library0067 remains complete for all
fourteen canonical descendants; its physical extent is180–207. Keep publisher
advertisements202–203, unlisted CD194–195, public-software186–189 and game-room190–191
in final page accounting. All eighteen unlisted reviews and two advertisement
regions remain outside restored canonical bodies.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
This checkpoint uses one reused mapped page and nineteen outside lookups.
The full March goal remains active through remaining outcomes,545-page accounting,
cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March price guide and library extent

Batch 84 completes price-guide0081 on PDF 204–207 / printed 196–199.
Canonical title, parent, folio196 and absent article byline remain unchanged.
Library0067 remains non-owning. All fourteen canonical descendant outcomes are
complete: eleven readable articles and three subordinate groups. Its full physical
extent is now confirmed as PDF 180–207, closing before independent interview on 208.
This does not mean all physical library text has been restored.

All 501 native files and two external evidence/status files reproduce independently
and in fresh processes. All 130 crops are pixel-exact; 121 OCR outcomes, 121 blocks,
179 serialized reading rows, eight main paragraphs, nine original image assets,
five captions and 1,563 typed ranges validate. No prose joins are needed; the disk
product table continues on 206–207 with its repeated header. Chart-value reading rows
are not claims of shared physical baselines.

Eleven summary rows retain units, tolerances and controller exclusions. Forty
product rows preserve 164 printed body cells, including four merged storage
categories, and 17 header cells. Three charts preserve 27 visible values, 19 category
labels, nine ticks and three year labels. Missing historical values, axis units and
date assignments are not invented. Two modem photos retain their source captions.
Printed 12,400BPS/2,400BPS,4만원±5천원/4.5,560MB/540MB,HW-P144VF/HW-144VF
and GTM1496PC2/GTM-1496PC2 remain distinct. Five tax/price contexts preserve
recommended tax-inclusive prices, an unqualified market price and tax-exclusive
table values. Three small glyph candidates retain image-dependent uncertainty.

There were 121 initial recognitions, zero retries, one correction pass, two valid maps
and 42 pre-OCR crop refinements, with zero within/post-pass text repairs. An
unsupported table-kind constructor failure is retained before map export; the
fixed map preserves original grids and uses supported row regions. Thirty-four
native and sixteen status faults reject; seventeen frozen status fields resolve
externally. All 70,081 prior March files and thirty core modules remain exact;
the unchanged 214-test baseline is reused. Exact glyphs, bytes, historical claims,
full proofreading and human acceptance remain unverified.

Packages: `archive/pdf/1995-03/packages/batch-84-r01/`.
Current library completion/extent: `archive/pdf/1995-03/classifications/batch-84-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-84/`.
Ninety-one final classification/accounting evidence pins are retained. Totals:
45 readable, zero partial, eighteen non-owning headings, seventeen references and
10 unresolved.

Next inspect source ownership for nonfolio CD-ROM special0082 and forum heading0083
using contents and bounded physical lookups. Preserve missing canonical folios and
parentage; do not assume downloadable CD contents or owning section prose. Then
restore forum children0084–0089 and resolve nonfolio prize notice0090.
Keep publisher advertisements202–203, unlisted CD194–195, public-software186–189
and game-room190–191 in final page accounting. FLC0019 awaits bounded lookup or
accounting. All eighteen unlisted reviews and two advertisement regions remain
outside restored canonical bodies.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes, 545-page
accounting, cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March new books and reader recommendations

Batch 83 completes new-books0079 on PDF 200–201 / printed 192–193 and
chosen-books0080 on PDF 202–203 / printed 194–195. Canonical titles, parents,
folios and absent article bylines remain unchanged. Each canonical identity owns
its complete two-page bundle: seven independent new-book notices and two reader
recommendations. Library0067 stays non-owning; price0081 and the full library
extent remain pending. The independent price guide starts on 204.

All 252 native files and two external evidence/status files reproduce independently
and in fresh processes. All 68 crops are pixel-exact; 56 OCR outcomes, 47 blocks,
243 physical rows, 21 main paragraphs, twelve original image assets and 1,036
typed ranges validate. Nine continuation boundaries across eight groups retain LF.
OWL's two complete paragraphs remain separate; the Internet and AI recommendations
do not join across pages. Thirty-six bibliography fields and nine price contexts
preserve book authors, translators, publishers, page counts and prices as distinct
roles. No article byline is inferred from book credits or recommender identities.

Seven notice covers, an original five-cover collage, two portraits and two MS
ending marks retain their source pixels without invented captions. The collage
has no accompanying review text; no extra reviews or canonical IDs are created.
Each recommender's name, affiliation, portrait and independent pull quote remains
associated with the correct book. Two publisher advertisement regions beneath
202–203 are excluded from article text and retained for final page accounting.
Printed grammar, 높혔다, and the quote/body 곁들어져/곁들여져 distinction remain
literal. Four localized candidates retain source uncertainty.

There were 56 initial recognitions, zero retries, one correction pass, four maps,
two pre-OCR crop-margin refinements and one paragraph-layout refinement, with
zero within/post-pass text repairs. One map-constructor variable-shadowing failure
is retained with its repair; no OCR or source transcription was repeated.
Fifty-six native and sixteen status faults reject; twelve frozen status fields
resolve externally. All 69,297 prior March files and thirty core modules remain
exact; the unchanged 214-test baseline is reused. Exact glyphs, bytes, historical
claims, full proofreading and human acceptance remain unverified.

Packages: `archive/pdf/1995-03/packages/batch-83-r01/`.
Current book/library status: `archive/pdf/1995-03/classifications/batch-83-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-83/`.
Ninety final classification/accounting evidence pins are retained. Totals:
44 readable, zero partial, eighteen non-owning headings, seventeen references and
11 unresolved.

Next establish price-guide0081's complete extent from PDF 204 onward, using
contents 5 and boundaries 203/208. Review tables, charts, units, qualifiers and
printed discrepancies before mapping; finalize Library0067's extent only from
closing-boundary evidence. Keep publisher advertisements202–203, unlisted
CD194–195, public-software186–189 and game-room190–191 in final page accounting.
FLC0019 awaits bounded lookup or accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes, 545-page
accounting, cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March ShareVision and Courier hardware reviews

Batch 82 completes ShareVision0077 on PDF 196–197 / printed 188–189 and
Courier0078 on PDF 198–199 / printed 190–191. Canonical titles, parent links,
null child folios and absent bylines remain unchanged. Hardware0076 stays
non-owning; both canonical child bodies and its complete four-page physical
section are now restored. The next independent new-books section starts on 200.

All 295 native files and two external evidence/status files reproduce independently
and in fresh processes. All 75 crops are pixel-exact; 68 OCR outcomes, 54 blocks,
372 physical rows, 28 main paragraphs, seven original image assets, six captions,
twelve section headings and 1,373 typed ranges validate. Fourteen continuation
boundaries across thirteen groups retain LF, including both cross-page joins.
ShareVision's four photos/screenshots retain small original overlaps without
reconstructing occluded pixels or counting overlaps as additional figures.
Courier retains two photographs and its original uncaptioned MS ending mark.

Fifteen product fields, four price contexts, two contacts and twenty-one
specification occurrences retain historical source claims. ShareVision's
셰어비젼/쉐어비전 variants and Courier's printed terbo remain literal.
Prices remain 198만원 for ShareVision and 72만원 for Courier, excluding tax;
Courier's comparison prices retain their separate qualifications. Four localized
candidates remain explicit. There were 68 initial recognitions, zero retries,
one correction pass, three maps and four pre-OCR margin refinements, with zero
within/post-pass text repairs. Forty-five native and fourteen status faults
reject; eleven frozen status fields resolve externally. All 68,395 prior March
files and thirty core modules remain exact; the unchanged 214-test baseline is
reused. Exact glyphs, bytes, historical claims, full proofreading and human
acceptance remain unverified.

Packages: `archive/pdf/1995-03/packages/batch-82-r01/`.
Current hardware status: `archive/pdf/1995-03/classifications/batch-82-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-82/`.
Eighty-nine final classification/accounting evidence pins are retained. Totals:
42 readable, zero partial, eighteen non-owning headings, seventeen references and
13 unresolved.

Next review book entries0079/0080 using PDF 200 onward and contents 5. Establish
exact body extents, independent reviews, ownership and book/price boundaries
before mapping. Price0081 and Library0067's full extent remain pending.
Keep unlisted CD194–195, public-software186–189 and game-room190–191 outside
extraction with final page accounting. FLC0019 awaits bounded lookup or accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes, 545-page
accounting, cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March MSDN and Seorak tour reviews

Batch 81 completes MSDN0074 on PDF 192 / printed 184 and Seorak0075 on
PDF 193 / printed 185. Canonical titles, parent links, null child folios and absent
bylines remain unchanged. CD-title0073 stays non-owning; both canonical child
bodies are now readable. Its physical section continues through 195, with five
independent unlisted reviews on 194–195 excluded from canonical extraction and
retained for final page accounting. Full physical-section transcription is not claimed.

All 151 native files and two external evidence/status files reproduce independently
and in fresh processes. All 36 crops are pixel-exact; 33 OCR outcomes, 23 blocks,
193 physical rows, 11 main paragraphs, three image assets, four captions and
715 typed ranges validate. The assets contain five screenshots: two MSDN windows
and one original composite preserving the three overlapping Seorak windows.
The composite retains original caption pixels and triangles; three separate
caption blocks provide searchable text once. No occluded pixels are reconstructed,
and the lower MSDN screenshot has no invented caption. Ten continuation boundaries
across seven groups retain LF, including Seorak's shaped narrow columns.

Eight product fields, three price contexts, two contacts and twelve specification
occurrences retain source claims. Printed 정도, 천해, 에니메이티드 and the
아틀라스/아트라스 variant are not normalized. MSDN's printed level 1 price of
50만원 and level 2 price of 20만원 remain in that order, both excluding tax;
Seorak's price remains 미정. Six localized candidates retain source uncertainty.
There were 33 initial recognitions, zero retries, one correction pass, two maps
and no crop or within/post-pass repairs. Forty-three native and fourteen status
faults reject; eleven frozen status fields resolve externally. All 67,917 prior
March files and thirty core modules remain exact; the unchanged 214-test baseline
is reused. Exact glyphs, bytes, historical claims, full proofreading and human
acceptance remain unverified.

Packages: `archive/pdf/1995-03/packages/batch-81-r01/`.
Current CD-title status: `archive/pdf/1995-03/classifications/batch-81-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-81/`.
Eighty-eight final classification/accounting evidence pins are retained. Totals:
40 readable, zero partial, eighteen non-owning headings, seventeen references and
15 unresolved.

Next restore ShareVision0077 on PDF 196–197 / printed 188–189 and Courier0078 on
198–199 / 190–191. Preserve photos, screenshots, captions, product metadata and
source continuations. Use contents 5 and boundaries 195/200. Keep unlisted CD194–195,
public-software186–189 and game-room190–191 outside extraction with final page
accounting. Book/price extents remain pending; FLC0019 awaits bounded lookup or
issue accounting. Library0067's full extent remains unconfirmed.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes, 545-page
accounting, cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March CD-title and hardware headings

Batch 80 classifies CD-title0073 and hardware0076 as non-owning headings.
Their repeated source banners organize independently titled reviews; neither
heading owns a separate introduction, shared narrative or duplicate body.
Canonical titles, parent links and folios184/188 remain unchanged. Source banners
CD 타이틀 광장 and 하드웨어 are retained separately from canonical labels.

All eleven source pages (contents5 and191–200) were inspected. MSDN0074 is complete
on192 / printed184; Seorak-tour0075 on193 / printed185. ShareVision0077 spans196–197
/ printed188–189, and Courier0078 spans198–199 / printed190–191. These four children
remain unresolved until mapping/restoration; no child folios or bylines are inferred.
Five independent unlisted CD reviews occupy194–195: Computer Select, Gyeongju
Museum, Man Enough, Thumbelina and Izeum first album. Their own titles, bodies,
images, product metadata and separators establish independence. Keep both pages
outside canonical extraction and retain their evidence for final page accounting.

Five classification/evidence files reproduce independently and in a fresh process.
Twenty ownership/accounting faults reject; six library status fields resolve
externally. All 67,876 prior March files and thirty core modules remain exact;
the unchanged 214-test baseline is reused. No mapping, OCR or corrections occurred.
Library0067 and commercial0068 remain non-owning; the four commercial reviews
remain readable. Full library extent and book/price boundaries remain pending.

Current classifications: `archive/pdf/1995-03/classifications/batch-80-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-80/`.
Eighty-seven final classification/accounting evidence pins are retained. Totals:
38 readable, zero partial, eighteen non-owning headings, seventeen references and
17 unresolved. This checkpoint adds no restored article body.

Next restore MSDN0074 on192 and Seorak-tour0075 on193. Preserve title/deck variants,
product information, both MSDN screenshots and three overlapping Seorak screenshots
with their captions and shaped reading order. Then restore ShareVision196–197 and
Courier198–199. Keep unlisted CD194–195, public-software186–189 and game-room190–191
outside extraction with final page accounting. FLC0019 awaits bounded lookup or
issue accounting; book/price extents remain pending.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes, 545-page
accounting, cover and separate issue closeout before July. Exact glyphs, source
bytes, historical claims, full proofreading and human acceptance remain unverified.
No reader rebuild or deployment.

## 2026-11-06 — March SourceTong and Morph Studio reviews

Batch 79 completes SourceTong0071 on PDF184 / printed176 and Morph0072 on
PDF185 / printed177. Canonical titles, parent links, null child folios and absent
bylines remain unchanged. Commercial0068 now has all four independent reviews
readable across PDF180–185; public-software186 starts a separate unlisted section.
Library0067 and commercial0068 remain non-owning headings.

All 149 native files and two external status/evidence files reproduce independently
and in fresh processes. All 37 crops are pixel-exact; 32 OCR outcomes, 29 blocks,
168 physical rows, 11 main paragraphs, four screenshots/four captions, the original
MS ending mark, six headings, three LF joins and 596 typed ranges validate.
Printed 소스통/쏘스통 and 모프스튜디오/몰프 variants remain source-linked.
Eight product fields, four prices with distinct tax qualifications, two contacts
and nine specification occurrences preserve the historical source. Five localized
glyph/scan candidates remain explicit. The ending mark is not serialized as prose.

There were 32 initial recognitions, zero retries and one correction pass. Two
screenshot margins were widened before OCR; all three maps are retained. No
within/post-pass repairs occurred. Forty-three native and twelve status/ownership
faults reject; twenty-one frozen status fields resolve externally. All 67,376 prior
March files and thirty core modules remain exact; the unchanged 214-test baseline
is reused. Exact glyphs, encoded bytes, historical claims, full proofreading and
human acceptance remain unverified.

Packages: `archive/pdf/1995-03/packages/batch-79-r01/`.
Current commercial status: `archive/pdf/1995-03/classifications/batch-79-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-79/`.
Eighty-three final classification/accounting evidence pins are retained. Totals:
38 readable, zero partial, sixteen non-owning headings, seventeen references and
19 unresolved.

Next review CD-title0073 and hardware0076 ownership against contents5 and PDF191–200.
Inspect missing193/194/197/198 and all section/article boundaries before deciding
owning bundles versus non-owning groups. Preserve their canonical children; the
additional CD briefs195 are not automatically excluded. Keep public-software186–189
and game-room190–191 outside extraction with final page accounting. Book/price
extents remain pending. FLC0019 awaits bounded lookup or issue accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes, 545-page
accounting, cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March WordPerfect and Word reviews

Batch 78 completes WordPerfect0069 on PDF180–181 / printed172–173 and
Word0070 on PDF182–183 / printed174–175. Both canonical titles, parent links,
null child folios and absent bylines remain unchanged. Groups0067/0068 stay
non-owning;0071/0072 remain unresolved.

All296 native files and three external status/evidence files reproduce
independently and in fresh processes.76 pixel-exact crops,68 OCR outcomes,
63 blocks,339 physical text rows,21 main paragraphs,eight figures/eight captions,
eight headings,five LF joins and1,164 typed ranges validate. Eight news briefs
remain separate from review prose: C++ news spans181/183, followed by distinct
upgrade news on183. External links preserve context without duplicating text.
The Word calendar screenshot/caption composite retains original pixels.

There were68 initial recognitions,zero retries,one correction pass and33 pre-OCR
refinements across five maps;no within/post-pass text repairs.42 native and14
status/ownership faults reject. One verification-harness scope error was repaired
in a retained new script without changing exports. All66,276 prior March files
and thirty core modules remain exact;the unchanged214-test baseline is reused.
Literal disk-space discrepancies,source wording and historic Hangul-brand
approximation remain explicit. Exact glyphs,encoded bytes,historical claims,
full proofreading and human acceptance remain unverified.

Packages: `archive/pdf/1995-03/packages/batch-78-r01/`.
Current status/sidebar links: `archive/pdf/1995-03/classifications/batch-78-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-78/`.
Eighty-two final classification/accounting evidence pins are retained. Totals are
36 readable,zero partial,sixteen non-owning headings,seventeen references and
21 unresolved.

Next inspect185 and verify source-title 쏘스통2.0 / canonical 소스통0071 on184
and Morph0072 on185 against public-software186,then restore both if complete.
Keep public-software186–189 and game-room190–191 outside extraction,with final
page accounting retained. CD-title0073/hardware0076 ownership and book/price
extents remain pending;additional briefs195 are not automatically excluded.
FLC0019 awaits bounded lookup or issue accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes,545-page
accounting,cover and separate issue closeout before July.
No reader rebuild or deployment.

## 2026-11-06 — March library and commercial headings

Batch 77 classifies library0067 and commercial0068 as non-owning headings.
Contents and repeated source banners organize distinct product reviews; neither
heading owns a duplicate body. The canonical library folio remains null and
commercial remains172. All descendant outcomes, titles and hierarchy are preserved.

Twenty complete source pages were inspected without mapping, OCR or corrections.
Five evidence/classification files reproduce independently and in a fresh process;
twelve ownership and accounting faults reject. All 66,226 prior March files and
thirty core modules remain exact; the unchanged 214-test baseline is reused.
The external group0055 disposition now records library0067 as a group while
preserving domestic0056 and overseas0062 as readable. Original records remain exact.

Public-software186–189 contains eight unlisted reviews; game-room190–191 contains
five. Keep these outside the canonical extraction queue and retain their evidence
for final page accounting. Additional CD-title briefs195 await0073 ownership review.
The Word upgrade-news sidebar183 and bottom advertisement202 remain distinct.
Library banners continue through206; its final extent is not yet established.

Current classifications: `archive/pdf/1995-03/classifications/batch-77-r01/`.
Reproduction and validation: `archive/pdf/1995-03/restoration/batch-77/`.
Eighty final classification/accounting evidence pins are retained. Totals are
34 readable, zero partial, sixteen non-owning headings, seventeen references and
23 unresolved. No new article body is counted in this classification checkpoint.

Next inspect missing181 and verify WordPerfect0069 from180 before Word0070 on
182–183, then restore both within the two-task/six-page bounds if complete.
Preserve the separate upgrade sidebar and source title variants.185 remains
unreviewed for Morph0072; title0073, hardware0076 and book/price extents remain pending.
FLC0019 awaits bounded lookup or issue accounting.
Keep two canonical tasks / six mapped pages / twenty outside lookups per checkpoint.
The full March goal remains active through all remaining outcomes, 545-page
accounting, cover and separate issue closeout before July. Exact glyphs, source
bytes, historical claims, full proofreading and human acceptance remain unverified.
No reader rebuild or deployment.

## 2026-11-06 — March overseas family complete

- Batch 76 finalizes UnixWare0066 wholly175/167, completing all four overseas
  child references0063–0066. Headline, four paragraphs, contact and three literal
  token wraps remain; adjacent stories are excluded.
- Three classification files reproduce independently and in a fresh process.
  Eight typed ranges, three regions and three blocks validate; eighteen invalid
  cases reject. No new OCR or source correction.
- All 436 parent files, 66,197 prior March files and thirty core modules remain
  unchanged; the unchanged 214-test baseline is reused.
- Totals: 34 readable, zero partial, fourteen groups, seventeen references and 25 unresolved.
  Next establish library0067 and its review sections from180/172.
- FLC0019, 545-page accounting, cover and separate closeout remain pending.
  Full March goal active; July follows closeout. No reader rebuild/deployment.

## 2026-11-06 — March AMD and On Technology references

- Batch 75 finalizes AMD0064 across172–173, including its separate five-bullet
  sidebar, and On0065 wholly175 with its screenshot, caption and contact.
- Four classification files reproduce independently and in a fresh process.
  Forty typed ranges, seventeen regions, ten blocks and six boundaries validate;
  twenty-five invalid cases reject. No new OCR or source correction.
- All 436 parent files, 66,164 prior March files and thirty core modules remain
  unchanged; the unchanged 214-test baseline is reused.
- Totals: 34 readable, zero partial, fourteen groups, sixteen references and 26 unresolved.
  Next finalize UnixWare0066, then establish library0067 from180/172.
- FLC0019, 545-page accounting, cover and separate closeout remain pending.
  Full March goal active; July follows closeout. No reader rebuild/deployment.

## 2026-11-06 — March overseas assembly and IBM reference

- Batch 74 completes overseas0062 across172–179 and finalizes IBM0063 as a
  non-owning reference to its complete story on172. The section preserves twenty
  stories, the AMD–Intel sidebar, twelve images, eleven captions and fifteen contacts.
- All 436 assembly files and four classification files reproduce independently
  and in a fresh process. All 428 native files remain exact. Validation covers
  112 crops, 100 original OCR outcomes, 762 rows, 3,587 projected occurrences,
  7,174 current ranges and six child ranges; 54 invalid cases reject.
- No new OCR or source correction. All 65,676 prior March files and thirty core
  modules remain unchanged; the unchanged 214-test baseline is reused.
- Totals: 34 readable, zero partial, fourteen groups, fourteen references and 28 unresolved.
  Next finalize children0064/0065, then0066, before library0067 on180/172.
- FLC0019, 545-page accounting, cover and separate closeout remain pending.
  Full March goal active; July follows closeout. No reader rebuild/deployment.

## 2026-11-06 — March overseas news final pages

- Batch 73 preserves final overseas0062 pages 178–179. Nine briefs, five captioned
  images, nine contacts and the closing emblem retain their source contexts.
  Both ColorKey/CleanSweep cross-page image associations are explicit.
- All 166 files reproduce independently and in a fresh process: 44 exact crops,
  38 OCR outcomes, 33 blocks, 212 physical rows and 1,042 typed ranges.
  Thirty invalid context/range cases reject.
- One source correction pass, zero OCR retries or within/post-pass repairs.
  All 65,099 prior March files and thirty core modules remain unchanged;
  the unchanged 214-test baseline is reused.
- Totals: 33 readable, one partial, fourteen groups, thirteen references and 29 unresolved.
  Next assemble the complete overseas0062 section, then classify children0063–0066.
- FLC0019, 545-page accounting, cover and separate closeout remain pending.
  The full March goal stays active; July follows closeout. No reader rebuild/deployment.

## 2026-11-06 — March overseas news opening

- Batch 72 establishes overseas0062 across 172–179 and preserves opening 172–177.
  Eleven news items, the five-bullet AMD–Intel sidebar, six captioned images and
  six contacts retain separate source contexts.
- All 262 files reproduce independently and in a fresh process: 68 exact crops,
  62 OCR outcomes, 42 blocks, 550 rows and 2,545 typed ranges. Two ownership/status
  files also reproduce exactly; 42 combined invalid cases reject.
- One source correction pass, zero OCR retries. All 64,050 prior March files and
  thirty core modules remain unchanged; the unchanged 214-test baseline is reused.
- Totals: 33 readable, one partial, fourteen groups, thirteen references and 29 unresolved.
  Next restore final 178–179, preserving the cross-page ColorKey/CleanSweep image
  associations, then assemble overseas0062 and classify children0063–0066.
- FLC0019, 545-page accounting, cover and separate closeout remain pending.
  The full March goal stays active; July follows closeout. No reader rebuild/deployment.

## 2026-11-06 — March domestic family complete

- Batch 71 finalizes DataView0060 and PageJet0061, both wholly on169/161.
  Domestic0056 and all five child references0057–0061 are now complete.
- Four exact classification files retain thirteen typed ranges, nine source regions,
  eight blocks, two contacts and the printer image/caption. Nineteen invalid cases
  reject; source wording, expanded titles and the Hot Product label remain intact.
- No new OCR or source correction. All 64,018 prior March files and thirty core
  modules remain unchanged; the unchanged 214-test baseline is reused.
- Totals: 33 readable, zero partial, fourteen groups, thirteen references and 30 unresolved.
  Next establish overseas0062's extent from172/164 and restore at most172–177.
- FLC0019, 545-page accounting, cover and separate closeout remain pending.
  The full March goal stays active; July follows closeout. No reader rebuild/deployment.

## 2026-11-06 — March domestic internet and Moonbangsau references

- Batch 70 finalizes children 0058/0059 against complete domestic parent 0056.
  Their complete source scopes are PDF 162/154 and 166/158 respectively.
- Four exact classification files retain 26 typed ranges, seventeen source regions,
  fourteen blocks, reporter credit, contact, screenshot/caption and two continuations.
  Nineteen invalid cases reject; no new OCR or source correction.
- All 63,983 prior March files and thirty core modules remain unchanged.
- Totals: 33 readable, zero partial, fourteen groups, eleven references and 32 unresolved.
  Next finalize 0060/0061 on 169/161, then locate overseas 0062 from 172/164.
- FLC0019, 545-page accounting, cover and separate closeout remain pending.
  The full March goal stays active; July follows closeout. No reader rebuild/deployment.


## 2026-11-06 — March domestic assembly and first child

- Batch 69 completes Domestic Network0056 across160–171 and finalizes0057 as a
  non-owning reference to the New Media World story wholly on160.
- All786 assembled files and778 native files reproduce exactly;204 crops,990 rows,
  42 news items,18 figure regions and9436 current typed ranges validate.
- Four exact classification files retain19 child ranges;53 combined invalid cases
  reject. No new OCR or source correction;63146 prior files and30 core modules exact.
- Totals:33 readable,zero partial,14 groups,nine references and34 unresolved.
  Next classify0058/0059,then0060/0061 against complete domestic0056.
- FLC0019,545-page accounting,cover and separate issue closeout remain pending.
  Full March goal stays active; July follows closeout. No reader rebuild/deployment.

## 2026-11-06 — March domestic product news final native

- Batch 68 preserves domestic0056 New Products166–171 as immutable native b.
  Both natives now preserve all160–171 source pages; actual assembly remains pending.
- All401 files reproduce independently and in a fresh process;108 crops,95 OCR
  outcomes,475 physical rows and2,381 typed ranges validate. Twenty-two product
  announcements,12 captioned images andthe ending emblem retain source contexts.
  Twenty-six invalid cases reject. One source pass;zero retries. Fidelity limits remain.
- Totals unchanged:32 readable,one partial,14 groups,eight references and35 unresolved.
  Next assemble domestic0056,then finalize its five prospective child references.
  FLC0019,545-page accounting,cover andseparate closeout remain pending.
  Full March goal active. See [March progress](docs/progress/9503.md).

## 2026-11-06 — March domestic news opening and Information Radar group

- Batch 67 preserves domestic0056 Trends160–165 as partial native a and classifies
  Information Radar0055 as non-owning. Opener159 is a section opener, not an ad.
- All 377 files reproduce independently and in a fresh process; 96 crops, 91 OCR
  outcomes, 515 physical rows and 2,339 typed ranges validate. Twenty news items,
  four Q&A pairs, six captions and five original image regions retain their contexts.
  Eight classification files match; 41 invalid cases reject. Source fidelity limits remain.
- Totals: 32 readable, one partial, 14 groups, eight references and 35 unresolved.
  Next restore166–171, then assemble domestic0056 and classify its selected children.
  FLC0019, 545-page accounting, cover and separate closeout remain pending.
  Full March goal active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March hardware article and forum complete

- Batch 66 completes hardware0054 across 394–398. All 229 package files reproduce
  independently and in a fresh process; 56 crops, 55 OCR outcomes, 343 physical
  rows and 1,546 typed ranges validate. The final-page advertisement is excluded.
- Source wording, credits, six headings and historical claims remain preserved.
  Forty-four invalid cases reject; twelve frozen status pointers resolve externally.
  Forum0048 remains non-owning with all five owning descendants readable.
- Totals: 32 readable, zero partial, 13 groups, eight references and 37 unresolved.
  Next review information-radar0055 and domestic-network0056 from candidate PDF160.
  FLC0019, 545-page accounting, cover and separate closeout remain pending.
  Full March goal active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March LaTeX article complete

- Batch 65 completes LaTeX0053 across 518–524. All 548 assembly files and 539
  native files reproduce independently and in a fresh process; 146 crops, 472 rows,
  1,938 projected metadata occurrences and 3,898 current ranges validate.
- Twelve worked examples, three reference tables, two sidebars and all original
  typography and source uncertainties remain. No cross-native join is needed.
  Sixty-nine invalid cases reject; twenty-five frozen status pointers resolve
  externally. All 58,480 prior files and thirty core modules remain exact.
- Totals: 31 readable, zero partial, 13 groups, eight references and 38 unresolved.
  Next locate hardware0054 from PDF394 / canonical printed386 and restore at most
  six mapped pages. FLC0019, 545-page accounting, cover and separate closeout remain
  pending. Full March goal active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March LaTeX opening restored

- Batch 64 preserves LaTeX0053 opening 518–523 of the reviewed 518–524 extent.
  All 459 files reproduce independently and in a fresh process; 126 exact crops,
  424 physical rows, 1,726 typed ranges and 451 ZIP members validate.
- Ten worked examples, three reference tables, two sidebars and eighteen images
  retain their source contexts. Eight physical joins preserve the two code examples
  spanning page boundaries. Printed anomalies and delimiter uncertainties remain.
- Thirty-four invalid cases reject. All 56,803 prior files and thirty core modules
  remain exact. Totals: 30 readable, one partial, 13 groups, eight references and
  38 unresolved. Next restore final524 and assemble the article. FLC0019, 545-page
  accounting, cover and separate closeout remain pending. Full March goal active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March NeXTSTEP article complete

- Batch 63 completes NeXTSTEP0052 across 510–516. All 309 assembly files and 301
  native files reproduce independently and in a fresh process; 78 crops, 366 rows,
  1,045 projected metadata occurrences and 2,091 current ranges validate.
- The 515→516 prose join retains LF; eight screenshots, configuration contexts,
  original spellings and figure-reference mismatches remain distinct. Seventy-two
  invalid cases reject. All 56,328 prior files and thirty core modules remain exact.
- Totals: 30 readable, zero partial, 13 groups, eight references and 39 unresolved.
  Next locate LaTeX0053 from518 and restore at most518–523. FLC0019, 545-page
  accounting, cover and separate closeout remain pending. Full March goal active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March NeXTSTEP opening native

- Batch 62 establishes NeXTSTEP0052's full 510–516 extent and restores 510–515.
  All 263 native files reproduce independently and in a fresh process; 69 crops,
  347 rows and 978 typed ranges validate. Twenty-six invalid cases reject.
- Nine configuration contexts, seven LAN adapter rows, eight physical joins and
  seven screenshots/captions stay distinct. Printed spelling, path variants and
  figure-reference discrepancies remain. All 55,416 prior files and thirty core
  modules remain exact; the unchanged 214-test baseline is reused.
- Totals: 29 readable, one partial, 13 groups, eight references and 39 unresolved.
  Next restore final516 and assemble NeXTSTEP510–516. FLC0019, 545-page accounting,
  cover and separate closeout remain pending. Full March restoration remains active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March HTML article

- Batch 61 completes HTML0051 across 502–508. All 381 assembly files and 372
  native files reproduce exactly; 94 crops, 473 rows and 2,671 projected metadata
  ranges validate. Seventy-two invalid cases reject; 28 frozen status pointers resolve.
- Six screenshots, fifteen code contexts/192 rows, four listings, CGI outputs,
  table/math examples and the diskette table remain distinct. Printed errors and
  source uncertainties remain. All 54,760 prior files and thirty core modules are exact.
- Totals: 29 readable, zero partial, 13 groups, eight references and 40 unresolved.
  Next locate NeXTSTEP0052 from510 and restore at most510–515. FLC0019, 545-page
  accounting, cover and separate closeout remain pending. Full March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March HTML opening native

- Batch 60 establishes HTML0051's full 502–508 extent and restores 502–507.
  All 305 native files reproduce independently and in a fresh process; 77 crops,
  419 rows and 2,521 typed ranges validate. Thirty-two invalid cases reject.
- Four listings and other examples retain 192 code rows; malformed markup, printed
  references, source installment discrepancy and uncertain omission counts remain.
  Four screenshots/captions, CGI examples and thirteen physical joins stay distinct.
  All 53,727 prior files and thirty core modules remain exact.
- Totals: 28 readable, one partial, 13 groups, eight references and 40 unresolved.
  Next restore final508 and assemble HTML502–508. FLC0019, 545-page accounting,
  cover and separate closeout remain pending. Full March restoration remains active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Netscape article assembled

- Batch 59 restores final page 500 and assembles complete Netscape 0050 on 492–500.
  All 426 assembly files and 417 native files reproduce independently and in a
  fresh process. The 112 crops, 503 rows and 1,753 metadata occurrences validate.
- Both cross-page joins preserve original text and listing bytes. Eighteen numbered
  screenshots/captions, examples, menus, source discrepancies, ending emblem and
  editor credit remain distinct. Fifty-five invalid cases reject; 41 frozen status
  pointers resolve externally. All 53,080 prior files and thirty core modules remain exact.
- Totals: 28 readable, zero partial, 13 groups, eight references and 41 unresolved.
  Next locate HTML 0051's extent from 502 / 494 and restore at most 502–507.
  FLC0019, 545-page accounting, cover and separate closeout remain pending.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Netscape continuation restored

- Batch 58 preserves Netscape 0050 continuation 494–499 as immutable native b.
  Natives a/b cover 492–499; final 500 and complete article assembly remain pending.
- All 266 package files reproduce independently and in a fresh process. The 74
  crops, 353 physical rows, 1,173 typed ranges, five literal code contexts and
  thirteen screenshots/captions validate; 31 invalid cases reject. Source figure,
  menu and example-address discrepancies remain. All 52,258 prior files and thirty
  core modules are unchanged. One source pass, zero retries or later text changes.
- Totals remain 27 readable, one partial, 13 groups, eight references and 41 unresolved.
  Next restore final 500, then assemble 492–500. FLC0019, 545-page accounting,
  cover and separate closeout remain pending. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Netscape opening restored

- Batch 57 establishes Netscape0050's full nine-page extent492–500 and preserves
  opening492–493 as immutable native a. Remaining494–500 and assembly are pending;
  the sample license email continues on494 independently of main prose.
- All98 package files reproduce independently and in a fresh process. Twenty-three
  crops,107 physical rows,446 typed ranges and four literal code contexts validate;
  24 invalid cases reject. Printed address and spelling discrepancies remain.
  All51,933 earlier files and thirty core modules remain unchanged.
- Totals:27 readable,one partial,13 groups,eight references and41 unresolved.
  Next restore494–499,then final500 and assembly. FLC0019,545-page accounting,
  cover and separate closeout remain pending. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March OS/application and communications headings finalized

- Batch 56 classifies 0048/0049 as non-owning headings from contents and five
  independent article openings. Canonical hierarchy, order and null group folios
  remain unchanged; hardware's earlier physical position and HTML's differing
  series label remain explicit. No article body is inferred from an opening.
- Eleven evidence files reproduce independently and in a fresh process. Seven
  exact crops and seven hierarchy nodes validate; 28 invalid cases reject.
  All 51,886 earlier files and thirty core modules remain unchanged. No new OCR.
- Totals: 27 readable, zero partial, 13 groups, eight references and 42 unresolved.
  Next establish and restore Netscape0050 beginning on PDF 492 / printed 484.
  FLC0019, 545-page accounting, cover and separate closeout remain pending.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March PC DOCS OPEN restored

- Batch 55 completes PC DOCS OPEN0047 on PDF 485–489. All 494 package files
  match independent and fresh-process exports: 129 exact crops, 119 OCR outcomes,
  1,197 typed ranges, 346 reading rows and ten original images/eight captions.
- The LAN sidebar, two tables, installation tree/procedure, library options,
  search routes and historical contacts/coupon retain their own source contexts.
  One source pass, zero retries and two retained post-pass wording repairs.
  Thirty-nine invalid cases reject; 50,171 earlier files and thirty core modules
  remain unchanged. Both special-feature child bodies are now readable.
- Totals: 27 readable, zero partial, 11 groups, eight references and 44 unresolved.
  Next classify OS/application0048 and communications0049, then restore Netscape0050.
  FLC0019, 545-page accounting, cover and separate closeout remain pending.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March NT article assembled

- Batch 54 completes NT0046 on PDF 459–484 from five immutable natives. All 1,838
  assembly files match independent and fresh-process exports; 1,830 native files
  regenerate exactly. Four LF joins preserve all 393 original text intervals.
- Validation covers 470 crops, 440 OCR outcomes, 5,453 projected occurrences,
  10,901 current text ranges, 1,815 reading rows and thirty original images.
  All custom metadata and source discrepancies remain. Sixty-five invalid cases
  reject; 48,290 earlier files and thirty core modules remain unchanged.
- Totals: 26 readable, zero partial, 11 groups, eight references and 45 unresolved.
  Next establish and restore PC DOCS OPEN0047, starting on 485 / 477. FLC0019,
  545-page accounting, cover and separate closeout remain pending.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Final March NT pages preserved

- Batch 53 preserves NT0046 PDF 482–484. All 26 source pages, 459–484, are now
  retained across five natives; actual assembly remains pending. All 273 final
  native files reproduce; 70 crops, 65 OCR outcomes, 715 ranges and 266 ZIP
  members validate. Beta statement, portrait, three known issues and registration
  coupon remain separate from the main article ending.
- Source reference and caption/image discrepancies remain explicit. All 27 invalid
  cases reject; 47,394 earlier files and 30 core modules remain exact. Three frozen
  scope pointers are updated externally. One assistant transcription error was
  repaired with the earlier correction retained.
- Totals remain 25 readable, one partial, 11 groups, eight references and 45 unresolved.
  Next assemble the full NT article. FLC0019, 545-page accounting, cover and separate
  closeout remain pending. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March NT beta review and resource-kit continuation preserved

- Batch 52 preserves NT0046 PDF 476–481, extending retained pages to 459–481.
  All 338 native files reproduce; 87 crops, 81 OCR outcomes, 1,224 text ranges
  and 331 ZIP members validate. Seven guide categories retain 71 utilities;
  Access retains seven files. Five screenshots and a directory tree retain pixels.
- Source reference, caption/image and heading-count discrepancies remain explicit.
  All 34 invalid cases reject; 46,274 earlier files and 30 core modules remain exact.
  Three frozen scope pointers are updated in external status.
- Totals remain 25 readable, one partial, 11 groups, eight references and 45 unresolved.
  Next restore 482–484 and assemble the full article. FLC0019, 545-page accounting,
  cover and separate closeout remain pending. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March NT administration continuation preserved

- Batch 51 preserves NT0046 PDF470–475, extending retained pages to459–475.
  All384 native files reproduce;103 crops,91 OCR outcomes,1007 text ranges
  and377 ZIP members validate. The service table,driver andmonitor modes,
  eleven screenshots andprinted reference discrepancy retain their contexts.
- All30 invalid cases reject;45008 earlier March files and30 core modules
  remain exact. Three frozen scope statements are updated in external status.
- Totals remain25 readable,1partial,11groups,8references and45 unresolved.
  Next restore476–481,then482–484 andassemble the full article.
  FLC0019,545-page accounting,cover andseparate closeout remain pending.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March NT continuation preserved

- Batch 50 preserves NT0046 PDF464–469, extending retained pages to459–469.
  All609 native files reproduce;154 crops,149 OCR outcomes,1654 text ranges
  and602 ZIP members validate. The comparison table,14 installation steps,
  four screenshots and independent login sidebar retain source relationships.
- All31 invalid cases reject;43069 earlier March files and30 core modules
  remain exact. Three frozen scope statements are resolved in external status.
- Totals remain25 readable,1partial,11groups,8references and45 unresolved.
  Next restore470–475,then continue through484 and assemble the full article.
  FLC0019,545-page accounting,cover andseparate closeout remain pending.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March special-feature context and NT opening preserved

- Batch 49 classifies heading 0045 and restores NT0046's opening PDF 459–463.
  Divider 458 remains separate editorial context. All 226 native and 128 context
  files reproduce exactly; 91 crops, 853 article ranges and 78 context ranges validate.
- The history sidebar, architecture diagram, directory tree and caption/image
  discrepancy retain their source relationships. All 36 invalid cases reject;
  all 41,914 earlier March files and thirty core modules remain unchanged.
- Totals: twenty-five readable, one partial, eleven groups, eight references and
  45 unresolved. Next restore NT pages 464–469; full 459–484 assembly remains
  pending. FLC0019, 545-page accounting, cover and separate closeout remain open.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Borland C++ article completed

- Batch 48 restores final PDF pages 452–456 and assembles article 0044 across
  its complete 446–456 extent. All 465 assembly files reproduce exactly;
  117 crops, 4,643 text ranges and all 76 numbered listing rows validate.
- Two blank disk-table cells, code bracket shapes and caption/image discrepancies
  remain source-linked. A retained assembly revision fixes four figure-target IDs.
  All 72 invalid cases reject; all 40,256 prior March files remain unchanged.
- Totals: twenty-five readable, zero partial, ten groups, eight references and
  47 unresolved. Next classify feature 0045 on 458 and establish NT0046's extent
  beginning on 459, then restore a bounded opening. FLC0019, 545-page accounting,
  cover and separate closeout remain open. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Borland C++ opening restored

- Batch 47 preserves article 0044 on PDF 446–451 as a partial native. Its complete
  extent is 446–456; final five pages and assembly remain pending.
- All 254 files reproduce exactly. Validation covers 65 crops and 952 text ranges;
  all 42 invalid cases reject. All 39,298 prior March files remain unchanged.
  Two sidebars, two diagrams and a configuration line retain their source contexts.
- Totals: twenty-four readable, one partial, ten groups, eight references and
  47 unresolved. Next restore pages 452–456 and assemble the article.
  FLC0019, 545-page accounting, cover and separate closeout remain open.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Delphi article and tool-review group completed

- Batch 46 completes Delphi 0043 on PDF 440–444 and classifies non-owning group
  0042. Six screenshots, two independent quotes and four lists retain their source
  relationships, including printed caption/image discrepancies.
- All 260 article files and four selected classification files reproduce exactly.
  Validation covers 69 exact crops and 716 text ranges; all 33 invalid cases reject.
  All 38,251 prior March files remain unchanged. Ten frozen status pointers resolve.
- Totals: twenty-four readable, zero partial, ten groups, eight references and
  48 unresolved. Next establish Borland C++ 4.5 article 0044's extent from PDF 446.
  FLC0019, 545-page accounting, cover and separate closeout remain open.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Win32 article completed

- Batch 45 completes article 0041 across PDF 426–434. Ten code contexts, the
  memory tip, outline, parameter definitions and disk-file table retain their
  source relationships. The listing's missing line 036 remains unreconstructed.
- All 386 parent files reproduce independently and in a fresh process. Validation
  covers 92 exact crops and 6,826 current text ranges; all 67 invalid cases reject.
  All 37,409 prior March files remain unchanged. Forty status pointers resolve.
- Totals: twenty-three readable, zero partial, nine groups, eight references and
  50 unresolved. Next verify tool-review group 0042 and Delphi article 0043 from
  PDF 440 / printed 432. FLC0019, full-issue accounting, cover and closeout remain open.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Win32 opening native preserved

- Batch 44 preserves article 0041 on PDF 426–431 of its verified 426–434 extent.
  Eight code contexts, the screenshot, memory tip, outline and parameter definitions
  retain printed discrepancies and explicit glyph uncertainties.
- All 255 package files reproduce independently and in a fresh process. Validation
  covers 63 exact crops and 1,415 typed ranges; all 46 invalid cases reject.
  All 36,526 prior March files remain unchanged. Eighteen status pointers resolve.
- Totals: twenty-two readable, one partial, nine groups, eight references and
  50 unresolved. Next restore final 432–434 and assemble the nine-page article.
  FLC0019, full-issue accounting, cover and closeout remain open.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March exception-handling article completed

- Batch 43 completes article 0040 across PDF 416–425. Thirty code contexts,
  three labeled diagrams, two sidebars and the closing source gap retain their
  source relationships and explicit uncertainties.
- All 620 parent files reproduce independently and in a fresh process. Validation
  covers 152 exact crops and 6,073 current text ranges; all 68 invalid cases reject.
  All 35,079 prior March files remain unchanged. Twenty-nine status pointers resolve.
- Totals: twenty-two readable, zero partial, nine groups, eight references and
  51 unresolved. Next verify Win32 article 0041 from PDF 426 / printed 418.
  FLC0019, full-issue accounting, cover and closeout remain open.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March exception-handling opening pages restored

- Batch 42 preserves article 0040 on PDF 416–421 of its verified 416–425 extent.
  Three diagrams, sixteen labels, fourteen code contexts and the template sidebar
  retain their source relationships and literal anomalies.
- All 369 files reproduce independently and in a fresh process. Validation covers
  93 exact crops and 1,726 text ranges; all 46 invalid cases reject. All 33,856
  prior March files remain unchanged. Fourteen historical status pointers resolve.
- Totals: twenty-one readable, one partial, nine groups, eight references and
  51 unresolved. Next restore 422–425 and assemble the complete 416–425 article.
  No external prose/code join is required. FLC0019, full-issue accounting, cover
  and closeout remain open. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March DOC/VIEW article completed

- Batch 41 completes article 0039 on PDF 408–415, preserving thirteen code
  contexts, three tables, two screenshots and the independent manual sidebar.
- All 371 assembled files reproduce independently and in a fresh process.
  Validation covers 89 exact crops and 4,978 text ranges; all 66 invalid cases
  reject. All 33,108 prior files remain unchanged.
- One prose continuation retains physical LF. Printed code errors, seven absent
  closing braces and 53 count-unverified slash rules remain explicit.
  Twenty-four historical status pointers resolve externally.
- Totals: twenty-one readable, zero partial, nine groups, eight references and
  52 unresolved. Next verify exception-handling0040 from PDF 416 / printed 408.
  FLC0019, full-issue accounting, cover and closeout remain open.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March DOC/VIEW opening and code examples

- Batch 40 restores article 0039 on PDF 408–413. The complete observed extent
  is 408–415; remaining 414–415 and full assembly are pending.
- All 264 native files reproduce independently and in a fresh process.
  Validation covers 66 crops, 1,681 text ranges, two captioned screenshots,
  thirty table cells, 31 list items and seven code contexts. All 44 invalid
  cases reject; all 32,194 prior files remain exact.
- Printed code discrepancies, incomplete fragments and 29 count-unverified
  slash-rule rows remain explicit. Ten historical status pointers resolve
  externally; exact source bytes, execution and human acceptance are unverified.
- Totals: twenty readable, one partial, nine groups, eight references and
  52 unresolved. Next restore 414–415 and assemble full 408–415, retaining the
  incoming prose continuation and distinct code, editor and diskette contexts.
  FLC0019 and full-issue accounting remain open; the March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Visual FoxPro complete

- Batch 39 completes article 0038 on PDF 400–407 from two preserved segments.
  All 317 assembly files reproduce independently and in a fresh process.
- Validation covers 81 source crops, 2,131 current text ranges, eight captioned
  screenshots, the grouped table, biography, two boxes and three code contexts.
  All 62 invalid cases reject; all 31,424 prior files remain exact.
- Twenty-five frozen status pointers resolve externally. Source errors and code
  discrepancies remain literal; exact bytes, execution and human acceptance
  remain unverified.
- Totals: twenty readable, zero partial, nine groups, eight references and
  53 unresolved. Next verify DOC/VIEW0039 from PDF 408. FLC0019, 545-page accounting,
  cover and separate issue closeout remain open. No reader rebuild or deployment.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March Visual FoxPro opening and project-file table

- Batch 38 restores article 0038 on PDF 400–405. The complete observed extent
  is 400–407; remaining 406–407 and article assembly are pending.
- All 217 native files reproduce independently and in a fresh process.
  Validation covers 59 source crops, 726 text ranges, seven captioned screenshots,
  a thirteen-row grouped table with preserved blanks, and 47 invalid cases.
- All 30,650 prior files remain exact. Six historical status pointers resolve
  externally. Biography, boxed essay, source wording and inline expression remain
  distinct; exact source bytes, technical claims and human acceptance are unverified.
- Totals: nineteen readable, one partial, nine groups, eight references and
  53 unresolved. Next restore 406–407 and assemble full 400–407, preserving the
  code contexts, screen 8, editor credit and Hitel box. No external join is needed.
  FLC0019 and full-issue accounting remain open; the March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March serial groups classified

- Batch 37 records headings 0036/0037 as non-owning from contents and four distinct
  child openings. Canonical hierarchy, titles and null group folios remain unchanged.
- Twelve files reproduce in three exports; seven crops, six hierarchy nodes and
  ten external status dispositions validate. Thirty invalid cases reject.
  All 30,606 prior files and thirty core modules remain exact. No new OCR.
- Totals: nineteen readable, zero partial, nine groups, eight references and
  54 unresolved. Next verify article 0038 from PDF 400 / printed 392, establish
  its extent, then restore at most six mapped pages per checkpoint.
  FLC0019 and full-issue accounting remain open; the March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March protected-mode article completed

- Batch 36 restores final pages 370–373 and assembles the complete 364–373 article.
  Listing 1 preserves all 317 numbered rows, including 63 blank numbered rows.
- All 509 parent files reproduce independently and in a fresh process. Validation
  covers 134 source crops, 8,376 current text ranges, both distinct code contexts,
  eight diagrams with 173 label rows, and 76 invalid range/context/status cases.
- All 29,442 prior files remain exact. Thirty-eight historical status pointers
  resolve externally. Two damaged values and four dashed-rule placeholders remain
  explicit; source errors, glyph candidates and all fidelity limits remain.
- Totals: nineteen readable, zero partial, seven groups, eight references and
  56 unresolved. All DOS-group child articles are readable. Next review groups
  0036/0037, then article 0038 from PDF 400 in a later bounded checkpoint.
  FLC0019 and full-issue accounting remain open; the March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — March protected-mode opening and register diagrams

- Batch 35 restores article 0035 on PDF 364–369. The complete observed extent
  is 364–373; remaining 370–373 and article assembly are pending.
- All 330 native files reproduce independently and in a fresh process.
  Validation covers 87 source crops, 1,517 text ranges, eight captioned diagrams
  with 173 label rows, and 50 invalid range/context/status cases.
- All 28,300 prior files remain exact. Sixteen historical status pointers resolve
  externally. Source title variants, missing operands and diagram anomalies remain
  literal; exact source bytes, technical claims and human acceptance are unverified.
- Totals: eighteen readable, one partial, seven groups, eight references and
  56 unresolved. Next restore 370–373 and assemble full 364–373, preserving the
  closing prose and listing rows 001–317. No external prose/code join is needed.
  FLC0019 and full-issue accounting remain open; the March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March macro-language article

- Batch 34 restores final pages 358–363 and assembles article 0034 across 352–363.
  All 885 assembly files reproduce independently and in a fresh process.
- The prose join across Table 1 preserves all 197 original text blocks as exact
  intervals. Validation covers 216 crops, 7,592 current text ranges, 28 code
  examples, three tables with 108 rows, and 76 invalid range/context/status cases.
- All 25,577 prior files remain exact. Thirty-five frozen status pointers resolve
  externally. Source code and table mistakes remain literal; exact source bytes,
  technical claims and human acceptance remain unverified.
- Totals: eighteen readable, zero partial, seven groups, eight references and
  57 unresolved. Next verify article 0035 from PDF 364 and restore its first
  bounded segment. FLC0019 and full-issue accounting remain open; the March goal
  stays active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March macro-language opening and command table

- Batch 33 restores article 0034 on PDF 352–357. The complete observed extent
  is 352–363; remaining 358–363 and article assembly are pending.
- All 378 native files reproduce independently and in a fresh process.
  Validation covers 93 crops, 1,980 text ranges, nine code examples, a 47-row
  table with 188 cells, and 51 invalid range/context/status cases.
- All 24,205 prior files remain exact. Twelve historical status pointers resolve
  externally. Original code and table mistakes remain literal; exact source
  bytes, technical claims and human acceptance remain unverified.
- Totals: seventeen readable, one partial, seven groups, eight references and
  57 unresolved. Next restore 358–363 and assemble full 352–363, preserving the
  prose continuation around Table 1. FLC0019 and full-issue accounting remain
  open; the March goal stays active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March game-engine article

- Batch 32 restores final page 350 and assembles article 0033 across 338–350.
  All 472 assembly files reproduce independently and in a fresh process.
- The prose and code joins preserve all 80 native text blocks as exact intervals.
  Seven listings retain all 315 numbered rows. Validation covers 112 crops,
  7,787 current text ranges, 448 ZIP members and 60 negative cases.
- All 23,614 prior files remain exact. Fifty-eight historical status pointers
  resolve externally. Source caption discrepancies and code mistakes remain literal;
  exact source bytes, technical claims and human acceptance remain unverified.
- Totals: seventeen readable, zero partial, seven groups, eight references and
  58 unresolved. Next verify article 0034 from PDF 352 and restore its first
  bounded segment. FLC0019 and full-issue accounting remain open; the March goal
  stays active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March game-engine continuation and closing prose

- Batch 31 adds article 0033 pages 344–349. Twelve pages 338–349 are now
  preserved across two natives; final 350 and full assembly remain pending.
- All 246 native files and one cumulative-status file reproduce independently
  and in a fresh process. Validation covers 60 crops, 1,918 text ranges,
  128 numbered code rows, 39 table rows and 43 negative cases. All 22,708 prior
  files remain exact; four frozen coverage pointers resolve externally.
- One source pass, zero retries or regional text changes. Source code mistakes,
  table wording and technical claims remain literal. An external clarification
  corrects the preflight receipt's name for the crop review surfaces used.
- Totals remain sixteen readable, one partial, seven groups, eight references
  and 58 unresolved. Next restore 350 and assemble complete 338–350, preserving
  the incoming prose and final code joins. FLC0019 and issue accounting remain
  open; the full March goal stays active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — March DOS heading and partial game-engine article

- Batch 30 classifies non-owning DOS heading 0032 and restores article 0033
  across PDF 338–343. Remaining pages 344–350 and full assembly are pending.
- All 200 native and seven group/status files reproduce independently and in
  a fresh process. Validation covers 50 native crops, four group crops,
  1,287 text ranges, all 90 numbered listing rows and 40 negative cases.
  All 21,941 prior files remain exact; six frozen pointers resolve externally.
- One source pass, zero retries or regional text changes; two recorded paragraph
  separator decisions. Printed caption/image mismatch and code spelling remain.
- Totals: sixteen readable, one partial, seven groups, eight references and
  58 unresolved. Next restore 344–349, then 350 and full assembly.
  FLC0019 and issue accounting remain open; the full March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March GUI coordinator article

- Batch 29 assembles article 0031 across PDF 326–333, adding three final
  numbered listings with all 165 source rows and their numbered blank rows.
- All 349 parent files reproduce independently and in a fresh process.
  Validation covers 88 crops, 3,983 current text ranges, thirteen code contexts,
  four screenshots, four diagrams and 55 negative cases. All 21,369 prior files
  remain exact; twenty-eight frozen status pointers resolve externally.
- One source pass, zero retries or later text changes. Native text stays exact,
  with no cross-native join. Source banner, canonical hierarchy and printed
  spelling/code exceptions remain distinct and unrepaired.
- Totals: sixteen readable, zero partials, six groups, eight references and
  60 unresolved. Next verify DOS group0032 and game article0033 from PDF338.
  FLC0019 and issue accounting remain open; the full March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Restore March GUI coordinator opening segment

- Batch 28 preserves article 0031 on PDF 326–331. Final numbered listings on
  332–333 and the complete article assembly remain pending.
- All 291 native files reproduce independently and in a fresh process.
  Validation covers 78 crops, 869 ranges, four screenshots, four diagrams,
  ten code contexts and 38 negative cases. All 20,393 prior files stay exact.
- One source pass, zero retries or later text changes. Source banner and
  canonical hierarchy remain separate; eighteen status pointers resolve
  externally. Printed identifier wraps and rightBottomWidht are retained.
- Totals: fifteen readable, one partial, six groups, eight references and
  60 unresolved. Next restore 332–333 and assemble 0031. FLC0019 and issue
  accounting remain open; the full March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March curves article

- Batch 27 restores final PDF 324 and assembles the complete 318–324 article.
  All 353 parent files reproduce independently and in a fresh process,
  including both immutable natives (344 files).
- Validation covers 92 crops, 4,499 current ranges, two code contexts with
  195 numbered rows and 52 negative cases. All 19,894 prior files stay exact.
  Printed numbering gaps and missing final code delimiter remain explicit.
- Thirty historical status pointers resolve externally. Totals: fifteen
  readable, zero partials, six groups, eight references and 61 unresolved.
  Next verify 0031 from PDF 326. FLC0019 and whole-issue accounting remain open;
  the full March goal stays active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — Restore March curves opening segment

- Batch 26 preserves article 0030 on PDF 318–323. Final page 324 and actual
  complete-article assembly remain pending.
- All 315 native files reproduce independently and in a fresh process.
  Validation covers 87 crops, 1,790 ranges, six equation images, six diagrams,
  135 numbered code rows and 38 negative cases. All 18,852 prior files stay exact.
- One source correction pass, zero retries or later text changes. Printed
  defects and the unobserved row 136 remain explicit; fourteen earlier status
  pointers are resolved externally without rewriting frozen evidence.
- Totals: fourteen readable, one partial, six groups, eight references,
  61 unresolved. Next restore 324 and assemble 0030. FLC0019 and issue
  accounting remain open; the full March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March communications article

- Batch 25 restores final page 316 and assembles article 0029 across PDF 310–316.
  All 879 parent files reproduce independently and in a fresh process.
- Validation covers 217 crops, 4,501 current ranges, six tables / 129 cells,
  twelve code contexts / 143 code rows and 46 negative cases. All 17,701 prior
  files remain exact. One cross-page prose join preserves 71 independent items.
- One correction pass, zero OCR retries or later text changes. Printed defects
  and the missing example 6 reference remain explicit; 24 earlier status
  pointers are resolved externally without rewriting their source evidence.
- Totals: fourteen readable, zero partials, six groups, eight references,
  62 unresolved. Next verify curves0030 from PDF 318 and restore its first
  bounded segment. FLC0019 and issue accounting remain open; March stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Restore March communications opening segment

- Batch 24 preserves article 0029's first six pages, PDF 310–315. Its final
  page 316 and full-article assembly remain pending.
- All 801 native files reproduce independently and in a fresh process.
  Validation covers 201 crops, 2,147 ranges, 49 table rows / 125 cells,
  143 code rows and 40 negative cases. All 14,993 prior files remain exact.
- One source correction pass, zero retries or later text repairs. Printed
  errors and the missing example 6 reference remain explicit; ten earlier
  status pointers are resolved externally without rewriting their evidence.
- Totals: thirteen readable, one partial, six groups, eight references,
  62 unresolved. Next restore 316 and assemble 0029. FLC0019 and issue
  accounting remain open; the full March goal stays active.
  See [March progress](docs/progress/9503.md).

## 2026-11-05 — Complete March Visual C++ article

- Batch 23 preserves final PDF 304–308 and assembles article 0028 across all
  eleven pages, 298–308. The 485 parent files and 222 selected native files
  reproduce independently and in a fresh process.
- Validation checks 122 source crops, 3,072 projected native occurrences,
  fourteen code contexts / 283 rows, all 141 numbered listing rows, and 61
  negative cases. All 13,402 earlier files and thirty core modules remain exact.
- One source correction pass, zero retries or later text repairs. Printed code
  defects and glyph uncertainties remain explicit; human acceptance is pending.
  Sixteen frozen partial statuses are resolved externally without rewriting them.
- Totals: thirteen readable, zero partials, six groups, eight references,
  63 unresolved. Next verify article 0029 from PDF 310 before mapping its first
  bounded segment. FLC0019 and issue accounting remain open; the full March
  goal stays active. See [March progress](docs/progress/9503.md).

## 2026-11-05 — Restore first March Visual C++ segment

- Batch 22 classifies Windows group 0027 and preserves article 0028's opening
  six pages, PDF 298–303, as a partial native. Final 304–308 and assembly remain.
- The 254 native and eight group/status files reproduce independently and in
  a fresh process. Validation checks 65 mapped crops with declared exclusions,
  five group crops, 1,227 ranges, seven code contexts / 70 rows and 41 negative
  cases. All 12,539 prior files and thirty core modules remain exact.
- Printed spelling/code defects and the 0031 banner discrepancy are retained.
  One correction pass, zero retries; the 214-test baseline is reused. An initial
  pixel-check failure is explained by the tool's one-pixel exclusion boundary;
  the revised checker passes without changing source, OCR or packages.
- Totals: twelve readable, one partial, six groups, eight references, 63 unresolved.
  Next restore 304–308 and assemble 0028. FLC0019 and issue accounting remain
  open; the full March goal stays active. See [March progress](docs/progress/9503.md).

## 2026-11-04 — Classify March programming-forum headings

- Batch 21 finalizes0025/0026 as non-owning groups from original contents and
  repeated article banners. Direct child hierarchy and null folios remain;
  descendant openings do not imply restored bodies or article extents.
- Eleven exact evidence files,seven pixel-exact crops,twenty hierarchy nodes
  and24 rejected invalid cases validate. Nine source pages inspected;no OCR.
  All12,482 prior files/thirty core modules remain exact;214-test baseline reused.
- Totals: twelve readable,zero partial,five groups,eight references,65 unresolved.
  Next review subgroup0027 and restore0028,verified opening298/290,after extent
  review. FLC0019 and whole-issue accounting remain open;full March goal active.
  See [March progress](docs/progress/9503.md).

## 2026-11-04 — Restore March About column

- Batch 20 completes0024 on PDF250–251/242–243:five reader exchanges,independent
  invitation and masthead credit,and one four-row code example. Physical wraps,
  source ellipsis,glyph candidates and historical claims remain.
- 146 package files plus one external status file reproduce independently and
  in a fresh process. All35 crops,34 OCR outcomes,433 typed ranges and164 rows
  validate;33 invalid cases reject. All11,950 prior files/thirty core modules stay.
  One source pass,zero retries;the unchanged214-test baseline is reused.
- Totals: twelve readable,zero partial,three groups,eight references,67 unresolved.
  Next review groups0025/0026,then0027 and subsequent programming articles.
  FLC0019 and whole-issue accounting remain open. Full March goal remains active.
  See [March progress](docs/progress/9503.md).

## 2026-11-04 — Finalize March CD/FTP references

- Batch 19 finalizes0022/0023 into complete Q&A0017. CD247/239 retains nine bullets;
  FTP247–249 retains allanswer fragments around the independent Soundex tip.
  Reader credits andthe source/canonical FTP title variant remain distinct.
- Five exact files,42 typed ranges,fifteen current source regions andtwenty invalid
  cases validate. Five located children partition43 regions plus56 parent-only regions,
  covering all99 once. All396 parent files,11,905 prior files/thirty core modules stay.
  No new OCR/source correction;the214-test baseline is reused.
- Totals: eleven readable,zero partial,three groups,eight references,68 unresolved.
  FLC0019 remains unresolved. Next restore About0024,observed opening250,after
  extent/ownership review. Full March goal remains active through remaining bodies,
  545-page accounting,cover andseparate closeout. See [March progress](docs/progress/9503.md).

## 2026-11-04 — Finalize March backup and Soundex references

- Batch 18 finalizes0020/0021 into complete Q&A0017. Backup246/238 includes its
  batch example andscreenshot;Soundex248–249/240–241 includes allfive code contexts.
  Source/canonical comma variant remains;main Q&A bodies stay separate.
- Four reference/title/status files reproduce exactly;47 ranges,22 parent-owned
  regions and18 invalid cases validate. All396 parent files,11,859 earlier files
  andthirty core modules remain exact. No new OCR orsource correction.
- Totals: eleven readable,zero partial,three groups,six references,70 unresolved.
  Next0022/0023 CD/ftp references. FLC0019 remains unlocated in the observed bundle.
  Full March goal remains active through remaining restoration,545-page accounting,
  cover andseparate closeout before July. See [March progress](docs/progress/9503.md).

## 2026-11-04 — Complete March Q&A bundle and first child

- Batch 17 completes parent0017 on PDF244–249/printed236–241 and child0018's
  non-owning anchor across244–245. Eleven Q&A exchanges, eleven reader credits,
  three tips and six code contexts retain their source roles and printed defects.
- All396 package/two classification files reproduce exactly:99 crops,96 OCR
  outcomes,2,120 native ranges,six child ranges and581 reading rows. Seven range,
  21 context andsix child/status faults reject. All10,699 prior files/thirty core
  modules remain exact;214-test baseline reused. One source pass,zero OCR retries.
- Totals: eleven readable,zero partial,three groups,four references,72 unresolved.
  Next finalize tip children0020/0021,then0022/0023. Contents-only FLC child0019
  remains unresolved;it was not found in the observed parent bundle. Full March
  goal remains active through remaining restoration,545-page accounting,cover
  and separate closeout before July. See [March progress](docs/progress/9503.md).

## 2026-11-04 — Complete March execution-file protection article

- Batch 16 completes article0016 on PDF238–242/printed230–234:217 exact files,
  55 crops,51 OCR outcomes,2,391 typed ranges and404 reading rows. All199 numbered
  listing rows, four inline examples, two tables/84 cells and diagram contexts remain.
  Twenty-five dashed rules retain explicit uncertainty; printed code defects stay literal.
- Source 김창훈 versus canonical/contents 김창호 remains visible without identity
  rewrite. One external status sidecar resolves older opening-only status; originals stay.
  Seven range/25 context/four status faults reject. All9,634 prior files and30 core
  modules remain exact;214-test baseline reused. One source pass andzero OCR retries.
- Totals: ten readable,zero partial,three groups,three references,74 unresolved.
  Next review parent0017/nested0018–0023,starting with actual extent and ownership
  around observed opening244. Full March goal remains active through remaining
  restoration,545-page accounting,cover and separate closeout before July.
  See [March progress](docs/progress/9503.md). No reader build/deployment.

## 2026-11-04 — Complete March optimization article and group

- Batch 15 completes article0015 on PDF232–236/printed224–228 and non-owning
  group0014. Article exports match across178 files,44 crops,42 OCR outcomes,
  1,084 typed ranges and378 rows. Eleven sections, six comparison rows, independent
  pullquote and source credits remain distinct. Printed examples and typos stay literal.
- One source pass, zero retries or within/post-pass transcription changes; two
  pre-OCR maps retain42 margin adjustments. Six range/seventeen context/five group
  faults reject. All9,019 prior files and30 core modules remain exact;214-test baseline reused.
- Totals: nine readable, zero partial, three groups, three references,75 unresolved.
  Next article0016 opens onPDF238; verify 김창훈 source variant against canonical
  김창호 and actual extent before mapping. Full March goal remains active through
  remaining restoration,545-page accounting,cover and separate closeout before July.
  See [March progress](docs/progress/9503.md). No reader build/deployment.

## 2026-11-04 — Complete March patent/legal article

- Article0013 is complete on PDF220–223/printed212–215: 110 selected/independent/
  fresh-process files match, with 27 exact crops, 25 OCR outcomes, 646 typed ranges
  and 378 reading rows. Three quotations, author biography, headings, portrait/MS
  and editorial credit remain separate. Five patent-number occurrences stay literal.
- One source pass, zero retries or within/post-pass repairs; two pre-OCR maps retain
  seven margin adjustments. Six range/eighteen context/four status faults reject.
  All 8,621 earlier files and thirty core modules remain exact; 214-test baseline reused.
- One reproducible status sidecar resolves older child0013 unresolved statements
  while preserving originals, group membership/ownership and all fidelity limits.
  Totals: eight readable, zero partial, two groups, three references, 77 unresolved.
- Next review group0014 and locate/restore first child0015 (canonical224, 류한석),
  verifying actual extent before mapping. Full March work remains active through
  bodies/classifications, page accounting, cover and separate closeout before July.
  See [March progress](docs/progress/9503.md). No reader build/deployment.

## 2026-11-04 — Complete March multimedia-industry article

- Restored final 218 as a 29-file native, then actually assembled complete 212–218:
  227 selected/independent/fresh files match, consuming 219 regenerated native files.
  Preserve 53 exact crops, 50 original outcomes, three images, 39 original blocks and
  453 reading rows. One culture-prose join gives 38 current reading blocks.
- All 844 native typed occurrences, 1,678 current ranges and 8,661 scalar values
  verify. Biography, pullquote, similar final body, four lists/24 items and ending/credit
  remain distinct. Five new recognitions, one source pass, zero retries/crop changes
  or within/post-pass repairs. All 8,231 earlier files/core/private MUD adapter exact.
- Fourteen rehashed root, four native, four recipe and four source-status faults
  reject. ZIP audit count 205→211 repair retains the original failure and changes no
  package bytes. One reproducible status sidecar resolves frozen creation-time
  pending statements while retaining source evidence and all fidelity limits.
- Totals: seven readable, zero partial, two groups, three references, 78 unresolved.
  Next patent/legal 0013, observed opening 220/212; verify its actual extent before
  mapping. Full March goal remains active through bodies/classifications, page
  accounting, cover and separate closeout before July. See
  [March progress](docs/progress/9503.md). No reader build/deployment.

## 2026-11-04 — Preserve March multimedia-industry opening

- Article 0012's six-page native a covers 212–217 of verified extent 212–218:
  190 selected, independent and fresh-process files match. All 47 exact crops,
  45 outcomes, 760 typed occurrences and 404 reading rows validate. Biography,
  pull quote, two original portraits and four lists/24 items retain source roles.
- Ten joins retain LF; the dropcap folds once. One source pass, zero retries,
  three pre-OCR maps/24 margin events/23 regions, one within-pass vowel repair
  and zero post-pass changes. Six range/twenty context faults reject. Printed
  figures, product spellings and claims remain literal. All 7,527 earlier files,
  core modules and the private adapter remain exact.
- Totals: six readable, one partial, two groups, three references, 78 unresolved.
  Next restore final 218/210 above the independent book advertisement, then
  actually assemble 212–218 with all original metadata/ranges. Patent/legal 0013
  follows. Full March work remains active through bodies/classifications, page
  accounting, cover and standalone closeout before July. Fidelity/human acceptance
  limits remain. See [March progress](docs/progress/9503.md). No reader build/deployment.

## 2026-11-04 — Restore March computer-advertising interview

- Interview 0011 is complete on PDF 208–211/printed 200–203: 220 independently/
  fresh-process exact files, 56 exact crops, 52 selected outcomes, 713 typed
  occurrences and 366 reading rows. Two speakers retain thirteen independent
  Q&A pairs, two pull quotes, portraits/labels and editorial/photo credits.
- Three materially widened post-draft crops add three recognitions; 49 exact
  raw/TSV outcomes are reused. One source pass, zero unchanged-input retries or
  within/post-pass text repairs. Original attempts, three maps and a repaired
  metadata constructor remain. Six range/eighteen context/eight group faults reject.
- 나눔터 group 0010 is non-owning with three reproducible evidence files; siblings
  0012/0013 remain unresolved. All 6,401 earlier March files/core/adapter stay exact.
  Totals: six readable, zero partial, two groups, three references, 79 unresolved.
- Next multimedia-industry 0012, observed opening 212/204, then patent/legal 0013,
  observed 220/212; verify extents and split checkpoints to respect six mapped pages.
  Full March work remains active through bodies/classifications, page accounting,
  cover and separate closeout before July. Source fidelity/human acceptance limits
  remain. See [March progress](docs/progress/9503.md). No reader build or deployment.

## 2026-11-04 — Finalize March MUD child references

- Part 2/3 children 0005/0006 now reference final assembled headings on 273/265
  and 283/275 without duplicate bodies. Their complete 93/65-region scopes include
  their own opening art; canonical title/parent/order/null page references remain.
- Five sidecars match independent/fresh exports; eight typed occurrences and
  sixteen negative cases validate. Family accounting has one complete parent and
  three non-owning children. All 1,028 parent files/natives/core/adapter stay exact.
  Frozen pending-child notes resolve externally, with all fidelity limits retained.
- Totals: five readable, zero partial, one heading, three section references and
  81 unresolved. Next 나눔터 group 0010 and computer-advertising interview 0011,
  canonical reference 200. Source page 208 is a location probe, not an inferred map.
- Full March restoration remains active through bodies/classifications, page
  accounting, cover and standalone closeout before July.
  See [March progress](docs/progress/9503.md). No reader build or deployment.

## 2026-11-04 — Assemble complete March MUD feature

- Actually assembled all 28 source pages 262–289: 1,028 selected/independent/fresh
  files match, consuming five regenerated natives/1,019 unchanged files. Preserve
  264 regions, 238 outcomes, 26 originals/six captions and 2,068 reading rows.
- Three prose joins preserve physical LF and independent essays. All 7,526 native
  typed occurrences, 15,607 current ranges, 32,089 scalar values and literal
  directory/terminal download bytes validate. No new mapping, OCR or correction.
- All 214 PDF tests pass; sixteen rehashed root, six native, four recipe and four
  child ownership/anchor faults reject. Every original native/core file is exact.
- Parent 0003 is readable/assistant sample-reviewed. Child 0004 is a final non-owning
  Part 1 reference, including examples through 272 after main closes 270. Children
  0005/0006 classifications are next. Totals: five readable, zero partial, one heading,
  one section reference and 83 unresolved. Full March work remains active through
  bodies/classifications, page accounting, cover and separate closeout before July.
  See [March progress](docs/progress/9503.md). No reader build or deployment.

## 2026-11-04 — Preserve final March MUD source pages

- Restored PDF 286–289 as immutable native e: 151 independently/fresh-process exact
  files, 38 exact crops, 35 outcomes, 709 typed ranges and 325 reading rows.
  Preserve the independent conditions essay, twelve inline prose examples, final
  main ending and separate five-row disk-file table. No software association added.
- Seven continuations retain physical LF. One source pass, zero retries, five
  pre-OCR crop repairs, two within-pass spacing repairs and zero post-pass changes.
  A retained export constructor repair changes a wrapped metadata lookup while
  source/raw bytes remain exact. Six range and fifteen source-context faults reject.
  All 4,669 earlier March files/thirty core pins remain exact; the unchanged
  214-test baseline is reused.
- All 28 source pages 262–289 are preserved across a/b/c/d/e. Next actual complete
  parent assembly and final child anchors. Four readable, one partial, one heading
  and 84 unresolved remain. Full March work continues through remaining bodies,
  classifications, page accounting, cover and standalone closeout before July.
  See [March progress](docs/progress/9503.md). No reader build or deployment.

## 2026-11-04 — Preserve March parser guidance and Part 3 opening

- Restored PDF 280–285 as immutable native d: 193 independently/fresh-process exact
  files, 50 exact crops, 45 outcomes, 856 typed ranges and 453 serialized reading
  rows. Preserve the grammar matrix, MOB behavior table and independent boxed essay.
- Part 2 closes on 282 and Part 3 opens on 283 without a prose join. Eight internal
  continuations retain one new paragraph. Example 1 references remain unresolved.
  One source pass, zero retries, eleven pre-OCR repairs, three within-pass text
  repairs and zero post-pass changes. All 3,952 earlier March files/thirty core pins
  remain exact; the unchanged 214-test baseline is reused.
- Six range and fifteen source-context faults are rejected. Natives a/b/c/d now
  preserve 262–285. Next final 286–289, actual parent assembly and final child
  anchors. Four readable, one partial, one heading and 84 unresolved remain.
- The full March goal remains active through remaining bodies/classifications,
  545-page accounting, cover and standalone closeout before July.
  See [March progress](docs/progress/9503.md). No reader build or deployment.

## 2026-11-04 — Preserve March MUD equipment and scenario continuation

- Restored PDF 274–279 as immutable native c: 255 exact selected files, 64 exact
  crops, 61 OCR outcomes, 1,669 typed ranges and 487 reading rows. Preserve 94 table
  cells/ten headers, three original charts/65 printed labels, two English examples
  and the original map-photo. No curve values or photo-interior text are invented.
- Twelve continuations include one source paragraph break. One source pass, zero
  retries, 28 pre-OCR repairs, one within-pass layout correction and zero post-pass
  text changes. A retained caption-record revision changes four administrative
  JSON files while text/assets/raws remain exact. All 2,770 earlier March files
  and thirty core pins stay unchanged; the 214-test baseline is reused.
- Six range and fourteen source-context faults are rejected. Natives a/b/c now
  preserve 262–279 of the 28-page source extent. Next 280–285, final 286–289,
  complete assembly and final child anchors. Totals remain four readable articles,
  one partial, one heading and 84 unresolved identities.
- Full March goal remains active through remaining bodies/classifications, page
  accounting, cover and standalone closeout. No reader build or deployment.
  See [March progress](docs/progress/9503.md).

## 2026-11-04 — Preserve March MUD continuation and establish its extent

- Restored PDF 268–273 as immutable native b: 246 exact files, 66 exact crops,
  57 OCR outcomes and 3,606 typed ranges. The 418 reading rows include thirteen
  explicit printed-omission/rule markers. Preserve 97 directory rows/388 cells,
  thirty race cells, thirteen user rows/85 cells and twenty arrow annotations.
- Part 2 starts 273/265. Full source layout spans 262–289, with actual ending
  289/281 before advertisement 290. Two natives now preserve 262–273; later
  274–289 and full assembly remain required. Final child anchors stay pending.
- One source pass, zero retries/within/post-pass source changes. Two pre-OCR maps,
  twenty crop/coverage repairs and a serializer path failure/repair remain retained.
  All 1,870 earlier March files/thirty core pins remain exact; 214-test baseline reused.
  Six range faults and twelve source-context faults are rejected.
- Four readable articles, one partial, one non-owning heading and 84 unresolved
  identities. Next native 274–279; full March goal remains active through all bodies,
  page accounting, cover and standalone closeout. No reader build or deployment.
  See [March progress](docs/progress/9503.md).

## 2026-11-04 — Preserve the partial March MUD opening

- Restored feature 0003 opening PDF 262–267 as immutable native a: 174 exact
  independent/fresh-process files, 46 exact crops, forty OCR outcomes, 686 typed
  ranges and 385 physical rows. Three independent sidebars, six original assets,
  ten joins and outgoing continuation to 268 remain. The opening poster is unpaginated.
- One source pass, zero retries or within/post-pass source changes. Four pre-OCR
  map revisions and one administrative report-count correction remain documented.
  All 1,135 earlier March files/thirty core pins stay exact; 214-test baseline reused.
- The twenty outside-page limit leaves Part 2's opening and the actual final page
  unverified. Part 1 opens 263/255; Part 3 opens 283/275. Next native 268–273 plus
  boundary review of 289 against advertisement 290. Children 0004–0006 await full
  parent assembly. Six range and six invented-extent faults are rejected.
- Full March goal remains active: four readable, one partial, one heading and
  84 unresolved identities. Remaining bodies/classifications, full page accounting,
  cover and standalone closeout remain required. No reader build or deployment.
  See [March progress](docs/progress/9503.md).

## 2026-11-04 — Complete March developer column and classify its series heading

- Restored developer message 0009 on PDF 156–157/printed 148–149: 80 exact
  independent/fresh-process files, 21 exact crops, seventeen OCR outcomes,
  238 typed ranges and 137 physical rows. Independent quotation/question,
  biography, four section headings and three source boundaries remain literal.
- Classified pageless parent 0007 as non-owning from original contents and repeated
  banners; three evidence files reproduce exactly. Both child bodies remain
  separate. Six range faults and nine ownership faults are rejected.
- Seven pre-OCR margin repairs, one source pass, zero retries/within/post-pass
  changes. All 845 earlier March files/thirty core pins remain exact; unchanged
  214-test baseline reused. No reader rebuild or deployment.
- Full March goal remains active: four readable articles, one heading and 85
  unresolved identities. Next verify feature 0003's actual extent and preserve
  its bounded opening, followed by remaining natives/assembly and final child anchors.
  See [March progress](docs/progress/9503.md).

## 2026-11-04 — Complete March 1995 reader voices and user column

- Restored canonical 0002 on PDF 152–153/144–145 and 0008 on 154–155/146–147.
  All 219 files match independent/fresh-process exports; 56 crops, 49 OCR outcomes,
  586 typed ranges and 327 physical text rows validate. Six letters, independent
  notice/reply, original layouts/cover crop, separate quotation and biography remain.
- One damaged source extent stays explicitly marked. Seven pre-OCR margin repairs,
  one source pass, zero retries and one post-pass duplicated-word artifact repair
  remain documented. A no-op negative fixture was corrected without package changes;
  original attempts retained. All earlier files/thirty core modules remain exact;
  unchanged 214-test baseline reused. No reader rebuild or deployment.
- Full March goal remains active: three readable articles/87 unresolved identities.
  Next developer message 0009 and column group 0007, then remaining bodies, complete
  page accounting, cover and standalone issue closeout. See [March progress](docs/progress/9503.md).

## 2026-11-04 — Restore the first March 1995 article

- Initialized all ninety canonical identities and verified the 545-page source
  and pinned OCR runtime. Editorial0001 is complete on PDF151/printed143; source
  title and editor credit remain separate from the canonical TOC label/null byline.
- The 25-file JSON/assets package matches independent/fresh-process exports.
  Five crops, four OCR outcomes, 64 typed range occurrences and seven paragraphs/
  thirty body rows validate; six semantic range faults are rejected. One source
  pass, zero retries/crop changes. All 214 PDF tests pass. Existing issue ledgers,
  selected input manifests and CD reference manifests remain exact.
- March remains active: one readable article and 89 unresolved identities. Next
  verify/restore reader voices0002 on PDF152–153/printed144–145. No reader rebuild
  or deployment. See [March progress](docs/progress/9503.md).

## 2026-11-04 — Bind new PDF recipes to their expanded inventory

- Added an optional pair of pinned source/queue inventory files to the article
  builder. New 1995 recipes can use the expanded inventory while old recipes
  retain their original cover-only exclusions and provenance. Both file pins,
  shared inventory directory and canonical membership are checked.
- All 214 PDF tests pass, including a synthetic case that rejects legacy
  cover-only scope, accepts the explicitly expanded inventory, and rejects stale
  or consistently rehashed missing-membership inputs. No existing package was rebuilt.

## 2026-11-04 — Import expanded TOCs and queue the remaining PDFs

- Imported the source-reviewed 1994–1995 addition: 146 issues/7,110 entries,
  preserving all 5,299 existing identities and allocators and adding 1,811 IDs.
  Repeated import and historical CD1 replay are byte-identical; historical
  catalogs and explicit association decisions remain preserved.
- Expanded PDF scope to all 21 supplied sources/1,021 TOC identities. All 828
  outcomes from nineteen completed issue passes remain exact. March 1995 adds
  ninety unresolved identities and July 1995 adds 103; restoration continues in
  that order before collection aggregation. All source bytes and page evidence
  remain unchanged. See [PDF plan](PLAN-PDF.md).
- All 22 TOC and 213 PDF tests pass. Existing CD packages and reader outputs
  remain unchanged; no reader rebuild or deployment. See the
  [migration receipt](metadata/catalog/toc-imports/2026-11-04.json) and
  [campaign record](docs/progress/campaign.md).

## 2026-11-03 — Deploy the complete volunteer reader with a new share token

- Published the verified 4,066-record reader to the existing dedicated Cloudflare
  Worker and R2 bucket. The final upload pass verified 232,149 files: 129,365
  uploaded and 102,784 unchanged. Earlier verified uploads were reused; no remote
  objects were deleted and no restoration data was rebuilt or edited.
- Rotated the random share token after all uploads completed. The new link is
  stored privately; the prior token, missing token and incorrect token return
  404. The public Git record contains no access token or credential values.
- Verified fourteen hosted resource hashes, including the frontend, catalog,
  March data, original scan, cover, literal text/listing downloads and all three
  CD sources. HEAD and ranged downloads pass. Hosted review counts/outcomes and
  the complete original-scan/corrected-text comparison load in a real browser.
  Some transfers were slow or timed out during verification; retries completed.
- Updated the deploy default to `dist/reading-room-volunteer`, added a tested
  128-connection limit and byte progress, and identified live-check requests
  explicitly. The original HTTP client received 403; the identified client
  passed. Transient transfer timeouts now retry. All fourteen uploader tests
  and nine unchanged Worker tests pass.
- Private deployment evidence is under
  `archive/operations/reading-room-deploy/deployment-2026-11-03/`.
  Retrieve the current private URL with
  `.venv/bin/python tools/reading_room/deploy_cloudflare.py --show-link`.

## 2026-11-03 — Rebuild the complete volunteer reading room

- Built `dist/reading-room-volunteer/` directly from preserved inputs: all 19
  completed PDF passes/680 articles and all three CDs/3,386 records, 4,066 total.
  The 828 eligible PDF TOC identities retain 680 body owners, 125 groups,
  17 section references, five unresolved eligibility outcomes and one eligible
  unlocated body. The owned bodies include 677 readable articles and three partials.
- Added a pinned full rebuild command with staging-space checks and finalization
  resume. No prior reader snapshot is required. Approximately 47 GB of generated
  data is staged once, then moved into `dist/` after validation. The owner paused
  the first build for disk space; the resumed build reused all copied issue data.
- Verified every frozen file/package inventory, schema, resource, projection,
  download, accounting report and section anchor. A receipt from an independently
  reconstructed CD baseline checks original CD files and TOC associations.
  PDF/CD versions coexist; original package bytes and outcome notes remain.
  Two explicit September title mappings preserve current TOC and source forms.
- Reading-room Python tests pass: 80 run, three existing skips. All 26 frontend
  tests and TypeScript/production compilation pass. Browser checks cover queues,
  the unlocated-body notice, source/reading comparison, section links, partials,
  exact downloaded text/listing bytes, local note export, 360px mobile layout,
  all three CD routes, metadata search and nested static hosting/refresh.
- The [November 3 build receipt](metadata/catalog/reading-room-volunteer-2026-11-03.json) survives the November 26 integration QA cleanup.
  Local review: `http://127.0.0.1:4189/#/review`. No OCR, source correction,
  human acceptance or deployment. PLAN-PDF collection delivery remains separate.

## 2026-10-22 — Build the volunteer reader with all restorations

- Built `dist/reading-room-volunteer/`: all11 completed PDF issues/407 scan articles
  plus all3 CDs/3,386 records,3,793 total. Added December1984 and February1985 to
  the verified nine-issue baseline; canonical TOCs, known partial states and
  original restoration packages remain unchanged.
- Preserved the old reader in a named129,411-file release. Both issue exports
  validate full inventories, article projections, ownership and source assets.
  All 129,400 inherited files outside the six updated indexes
  remain byte-identical; the78 new package copies match their standalone inputs.
- Extended the volunteer wrapper to route the pinned February private formats
  alongside August's exact adapters and ordinary literal assemblers. Added
  dispatcher-integrity/routing/restoration tests.13 focused Python tests,25 frontend
  tests,TypeScript and production compilation pass. Browser review covers the
  new issue pages,scan/code/text access,review-note export and mobile layout.
- Saved `reading-room-2026-10-22-all-restorations` with an independently checked
  file/hash receipt. The [October 22 build record](metadata/catalog/reading-room-volunteer-2026-10-22.json)
  survives the November 26 retirement of the local QA files. Historical preview:
  `http://127.0.0.1:4189/#/review`. No deployment or new restoration/human acceptance.


## 2026-10-08 — Review all completed PDF issues in the reading room

- At the owner's request, staged March and May onto the validated November/
  February reader. `build/reading-room-restored/` now includes 146 scan-derived
  articles across four issues alongside the existing 3,386 CD candidates.
  All 152 navigation groups and 5,299 canonical TOC entries remain.
- November has 35 readable articles, February 37, March 37 readable and one
  missing-source partial, and May 36 readable. All 146 are sample-reviewed.
  March's absent printed pages 250–251 remain explicit. June has not started.
- Both staged exports passed complete inventory, asset, projection and ownership
  checks while preserving previous reader files and immutable article packages.
  Source ledgers and the PDF tooling baseline are unchanged. No new OCR.
- Replaced the scan article's unavailable standalone HTML link with its preserved
  restoration record. Long uncertainty notes are expandable so article content
  remains easy to reach; their complete original wording is retained.
- Validation: 16 frontend tests, four PDF reader adapter tests, four issue adapter
  tests and TypeScript/production build pass. Browser checks cover all four issue
  pages/covers, article/code display, byte-identical listing download, source scan
  images, March's partial state and mobile layout without horizontal overflow.
  Final checks report no browser exceptions or failed HTTP responses. An initial
  check retained the earlier bundle after rebuilding; restart/reload resolved it.
- Preview left running at `http://127.0.0.1:4184/archive/`, with May open.
  See `docs/READING-ROOM.md` for repeat commands. Private validation:
  `private/reading-room-restored-review-2026-10-08/validation.json`; screenshots
  and browser logs: `output/playwright/restored-issues/`. Generated/private data
  are ignored by Git; this is a separate rendering/review task after PDF closeout.

## 2026-09-18 — Source inspection and scope

- Read the shared project discussion and inspected `TOC.md` and all three ISOs.
- Confirmed 86 monthly TOC headings from 1983-11 through 1990-12 and 3,811 nested
  entries. Calculated ISO SHA-256 hashes and inspected disc directory listings.
- Recorded findings in `docs/SOURCE-INVENTORY.md`. The owner will arrange
  1983–1987 scans later; those 50 issues initially have TOC metadata only.
- Validation: no missing or duplicate issue headings in the working TOC.
- Limitation: inventory does not establish complete original-page coverage.

## 2026-09-18 — Implementation plan

- Created `PLAN.md` covering preservation, TOC import, CD extraction, data
  contracts, reconciliation, review, publication boundaries, and searchable UI.
- Planned CD1 enrichment for the 36 target issues from 1988–1990, with later
  scans handled through the same provenance and review workflow.
- Validation: checked local document links and confirmed scope against the TOC.
- Status: planning complete; catalog import and site implementation not started.

## 2026-09-18 — CD1 extraction feasibility

- The owner ran CD1 in DOSBox-X and supplied the extracted `masocd-1/` directory.
  Verified that setup installs the viewer/runtime and links to content on CD.
- Built HELPDECO at revision `b9c187a20d83a3e738d8fe073eb924a8b7264c5c`.
  The default build failed on legacy pointer assignments; a documented compiler
  compatibility flag allowed the probe build. An absolute input path printed
  usage; using a relative input path produced the extraction.
- Recovered 7,372 files, including a 74,157,536-byte RTF, image resources, and
  three Korean indexes. Preserved outputs, logs, and a checksummed manifest in
  `private/cd1-probe/`. Added Git exclusions for source media and private files.
- Confirmed the CD's declared coverage as 1988-01 through 1993-12. The indexes
  contain 1,038 distinct numeric references, including 360 for 1988–1990.
- Validation: readable Korean article samples; strict CP949 decoding of the
  indexes; successful decoding of one DIB and one BMP; output counts and local
  document links checked. Runtime log scan found no reported decoder errors.
- Limitations: mixed character/font handling requires an RTF parser; article
  matching, complete image validation, and viewer comparison remain pending.
  Compiler warnings remain. Reference/topic counts are not final article counts.
- Details: `docs/CD1-EXTRACTION.md`. This completes the feasibility experiment,
  not the entire extraction/reconciliation milestone.

## 2026-09-18 — Progress and commit workflow

- Added the standing rule to log each step here and commit its changes with the
  progress entry. Interpreted the request's “base url” as “base rule”; no website
  base URL was supplied or configured.
- Included the owner's existing README description and three TOC issue-heading
  corrections in the initial planning/probe commit, along with the new documents
  and storage exclusions.
- Validation: whitespace checks, document links, TOC date continuity, and staged
  file review; confirmed that extracted content and VM files are ignored.
- Next: implement the TOC importer and a small RTF normalization/topic-mapping
  pilot, then reconcile recovered CD1 articles with the TOC.

## 2026-09-18 — TOC importer and persistent identities

- Implemented `python3 -m maso_archive import-toc`, exposed through
  `make import-toc`, with JSON Schema validation and documented dependencies.
- Preserved every TOC bullet, hierarchy, original order, raw source line, and
  source checksum. Parsed title/byline/page candidates conservatively, retaining
  multiple page references and flagging incomplete or ambiguous fields.
- Added a versioned identity map in `data/identities/toc.json`. Insertions and
  moves preserve existing IDs; corrections, ambiguous duplicates, and removals
  use explicit decisions bound to the source checksum. Retired IDs are not
  reused, and rejected imports leave successful outputs and identities intact.
- Generated issue records, all TOC entries, article candidates, a validation and
  coverage report, local search metadata, and a checksummed run manifest under
  the ignored `build/toc/` directory. No source bodies or public-site assets are
  included. Recorded usage and correction procedures in `docs/TOC-IMPORT.md`.
- Result: 86 issues, 3,811 preserved entries, and 2,975 article candidates,
  including 199 possible feature bundles. The 2,068 review notices include nine
  empty bylines and 12 multiple-page references; notices are not import failures.
- Validation: all 15 tests passed with `make check`, including the real TOC,
  nested/synthetic edge cases, failure preservation, identity changes, and schema
  rejection. A second complete real-TOC import left all output and identity-map
  hashes unchanged. Documentation links and whitespace checks passed.
- Limitations: records remain unreviewed; article candidates include editorial
  matter and bundles. No end-page inference, normalized author identities,
  summaries, or CD article matching has been performed. Full durable disc
  inventories and backup verification are still outstanding in Milestone 1.
- Next: finish durable disc inventory manifests, then normalize and reconcile a
  small CD1 RTF/topic sample against the imported TOC records.

## 2026-09-18 — Plan revised into smaller tasks

- Replaced the broad milestone queue in `PLAN.md` with one bounded step per
  task, an explicit deliverable/completion check, and the existing log-and-commit
  rule. Preserved the earlier detail in `docs/DESIGN-REFERENCE.md`; the new plan
  takes precedence over its historical ordering and earlier “Next” entries here.
- Set the first milestone to one CD1 article linked to the TOC and verified
  against the original viewer, using sources already available. Missing scans
  are not a prerequisite. Separated index import, one metadata match, topic
  location, paragraph decoding, article text, images, and viewer comparison.
- Defined the immediate next task as importing the three extracted CD1 indexes
  with provenance and validation. Deferred RTF parsing and bulk matching from
  that task; no new extraction/import implementation was started in this revision.
- Retained completed work, the full 86-issue objective, the later-scan agreement,
  preservation/backup follow-up, and private/public data boundaries. Later issue,
  website, and expansion checkpoints will be decomposed when their inputs are known.
- Validation: checked local Markdown links and whitespace, matched completion
  statuses against prior progress, and confirmed the provisional sample's title
  and page occur in `TOC.md`. Documentation-only change; no code tests required.
- Next: **step 1 — CD1 reference-index importer**. Finish, validate, log, and
  commit that step before taking on the next numbered task.

## 2026-09-18 — Offline work checklist

- Added `docs/OFFLINE-TASKS.md` for the owner's parallel work: open the provisional
  CD1 article, record its boundaries and illustrations, and try copying a short
  text sample for comparison. Specified a private evidence folder and note format.
- Listed optional preservation of the working Windows environment, independent
  ISO backup verification, and information gathering for later scans. Missing
  future scans do not block the pilot; immediate index import needs no viewer
  evidence, while the eventual verification step does.
- Validation: checked local document links and confirmed that the proposed
  reference-evidence path is ignored by Git. No code changes or tests required.
- Next development task remains **step 1 — CD1 reference-index importer**.

## 2026-09-18 — Step 1 complete: CD1 reference-index importer

- Added `make import-cd1-index` and the corresponding CLI command. The importer
  verifies each of the three `.lst` files against the extraction manifest and
  decodes CP949 strictly. It reads no RTF, image, or article-body files.
- Preserved all 3,032 source lines with raw labels/targets, category paths,
  parent relationships, line numbers, byte spans, and input hashes. Retained
  category markers and terminators as records. Grouped references link to every
  original occurrence rather than losing repeated categories or title variants.
- Generated local entries, reference groups, validation report, and a checksummed
  run manifest in `build/cd1-index/`. Added JSON Schema validation and documented
  use and failure behavior in `docs/CD1-INDEX.md`.
- Result: 567 categories, 2,462 reference occurrences, and three terminators.
  The 1,080 distinct targets comprise 1,038 seven-digit references, 41 references
  with letter suffixes, and the `mscdmenu` navigation target. The historical
  baseline of 360 seven-digit references in 1988–1990 matches exactly.
- Review notices: nine padded category markers and three occurrences of
  `9311000`, whose page-like component is `000`. All were retained; no page zero
  or final article count was inferred. No input lines remain unparsed.
- Validation: eight new focused tests and the existing 15 tests all passed with
  `make check`. Tests cover the actual private sources plus synthetic malformed
  syntax, duplicate references, encoding/manifest rejection, byte provenance,
  deterministic output, and CLI operation with only indexes and their manifest.
  Reimporting the real files produced identical hashes for all four outputs;
  manifest hashes, documentation links, and whitespace checks passed.
- Limitations: reference dates are candidates based on native identifier syntax.
  No TOC matches, RTF topic mapping, body conversion, or viewer verification was
  performed. The first-article milestone remains incomplete.
- Next: **step 2 — one explicit CD-to-TOC metadata match**, starting with native
  reference `8802065`. Stop after that bounded task and its validation/log/commit.

## 2026-09-18 — Step 2 complete: one CD-to-TOC metadata match

- Recorded `8802065` → `maso-1988-02-toc-0035` in
  `data/catalog/source-matches/cd1-8802065.json`. The decision is supported by
  metadata only; existing TOC IDs, source labels, and import review states are
  unchanged. No collection-wide matching or RTF/body processing was performed.
- Preserved both CD occurrences: `column.lst` line 3 and `panecmds.lst` line 112,
  with their original labels, category paths, source hashes, and byte locations.
  The TOC evidence is the `88.02` heading at line 2451 and feature at line 2487.
- Exactly one entry in that issue matches after removing the explicitly recorded
  `특집 : ` prefix and final question mark. Both CD labels explicitly name 88.02.
  The TOC reports page 65; the CD target suffix `065` is consistent with it, but
  its reference-to-page interpretation remains unverified.
- The TOC has a single leaf feature entry with no byline or ending page. Whether
  the CD feature spans multiple topics or fully represents the print article is
  unresolved. Both CD occurrences come from the same disc, not independent sources.
- Added `tools/verify_cd1_match.py` to check this one record against actual input
  bytes, generated-output hashes, persistent identity, occurrence completeness,
  title/issue agreement, and the limits on page/content claims. Documented the
  decision and recheck command in `docs/CD1-MATCH-8802065.md`.
- Validation: the recorded match passed. Five deliberately invalid in-memory
  revisions were rejected: omitted occurrence, incorrect TOC identity, incorrect
  page, unsupported body-verification claim, and stale source hash. Documentation
  links and whitespace checks passed. Importer code and source files were unchanged.
- Next: **step 3 — map reference `8802065` to its raw topic/context records and
  byte locations**, before attempting paragraph decoding. The first-article
  milestone remains incomplete pending content recovery and viewer comparison.

## 2026-09-18 — Step 3 complete: pilot raw topic/context map

- Resolved native reference `8802065` through hash `0x0e688271` in the MVB
  `|CONTEXT` table to topic ordinal 149, represented by generated RTF alias
  `2PES_R6`. The native topic title is “유닉스란 무엇인가?”. This relationship
  is supported by context records, not just matching title text.
- Recorded the separate linked introduction (ordinal 148, `3M4UMD`) and body
  as the provisional recovery scope. Preserved native logical addresses, physical
  MVB header/context locations, exact raw RTF byte spans, and input/slice hashes
  in `data/catalog/topic-maps/cd1-8802065.json`. No article body is committed.
- Identified a nine-byte untitled RTF separator (native ordinal 150), followed
  by the introduction and body of “스펠링 체커” (151–152). The pilot's native
  browse-forward pointer reaches that neighboring body; it is not evidence of
  feature continuation. All three following topics are explicitly excluded.
- Located the explicit CD body label `88.2.  65p` at RTF byte 378317, supporting
  page 65 for this pilot without establishing a collection-wide suffix rule.
  Preserved the step 2 match unchanged as its historical metadata-only decision.
- Added `tools/map_cd1_topic.py`, a bounded stdlib generator/verifier requiring
  the exact preserved MVB/RTF hashes. It checks native links against RTF topic
  ordinals/context hashes and rejects unsupported source/layout changes. It
  requires no temporary HELPDECO installation. Documented usage and format
  evidence in `docs/CD1-TOPIC-8802065.md`.
- Format investigation found that HELPDECO's implementation uses a 16,384-wide
  logical TOPICPOS stride for this uncompressed MVB's 4,096-byte physical blocks;
  using the general prose's uncompressed-size formula would mislocate records.
  Native block headers and logical address gaps are handled separately.
- Validation: all 27 tests passed with `make check`, including four focused
  tests for context hashing, cross-block reads/truncation, unsupported layouts,
  and reproduction of the map from actual private sources. The map's default
  read-only verification and the existing step 2 metadata checker both passed.
- Limitations: intro/body roles and article completeness await original viewer
  comparison; other viewer navigation or decoder omissions have not been ruled
  out. Only title/page metadata was decoded, not an article paragraph. Image
  handling, body normalization, and collection-wide mapping remain deferred.
- Investigated the owner's JOHAB observation before committing. On the three
  preserved `.lst` snapshots, strict Python JOHAB and `iconv -f JOHAB -t UTF-8`
  both fail: `column.lst` at byte 74, `language.lst` at byte 7, `panecmds.lst` at
  byte 0. All three decode strictly as EUC-KR identically to CP949, with readable
  Korean labels. Recorded the failed conversion evidence in `docs/CD1-INDEX.md`;
  retained the existing importer encoding. RTF font encodings remain a separate
  step 4 investigation.
- Next: **step 4 — decode one paragraph inside the mapped body**, preserving
  raw bytes and recording font/encoding decisions. The milestone is incomplete.

## 2026-09-18 — Step 4 complete: one strictly decoded body paragraph

- Selected the first prose paragraph under section I within body ordinal 149:
  raw RTF bytes `[378665, 379785)`, including its formatting reset and ending
  paragraph control. No introduction or neighboring article text is included.
- Added `python3 -m tools.decode_cd1_paragraph`, with exact RTF/topic-map/sample
  hash checks. It preserves the raw slice and writes tokenized CP949 bytes,
  UTF-8 text, and provenance to ignored `build/cd1-paragraph/8802065/`.
  Only the metadata record in `data/catalog/paragraph-samples/` is committed.
- Result: 182 text characters (128 Hangul syllables, 54 ASCII), 310 CP949 bytes,
  no replacement characters. Korean, English, parentheses, periods, question
  mark, and original spacing are preserved. No spelling or Unicode normalization
  is applied. The output adds one LF for the terminal paragraph control.
- Font evidence: the sample's `plain` reset selects document default font 4,
  Arial, at 9 points. There are no font changes inside the sample. The RTF header
  lacks explicit code-page/font-charset declarations, so CP949 is a documented
  source-specific interpretation rather than an inference from Arial. Strict
  EUC-KR produces identical text for this paragraph.
- The bounded decoder rejects unsupported controls/groups instead of dropping
  them. It tokenizes byte escapes before decoding, preserves escaped literal
  RTF syntax, and requires exact CP949 round-trip equality. Hidden destinations,
  font switches, symbol glyphs, Unicode escapes, tables, and images remain outside
  its supported subset. No full article conversion was attempted.
- Validation: all 32 tests passed with `make check`, including five new tests
  covering mixed Korean/ASCII and spacing, escaped syntax, malformed/incomplete
  bytes, unsupported controls/groups, and the real private sample's provenance.
  Independent `iconv -f CP949 -t UTF-8` output exactly matches the decoded text
  before its terminal LF; all generated artifact hashes match the record. A
  rerun reproduced all four artifacts byte-for-byte; local documentation links
  and Git exclusion of the decoded output were checked.
- Documented the result in `docs/CD1-PARAGRAPH-8802065.md`. Updated the plan to
  split full-text recovery into **5a — control/font/structure inventory** and
  **5b — ordered full-text recovery**, because this sample alone does not exercise
  the remaining RTF features. Step 5a is the next bounded task.
- Limitations: original viewer glyph/text comparison and article completeness
  remain unverified. The first milestone is not complete.

## 2026-09-18 — Step 5a complete: RTF feature inventory

- Recorded the owner's clarification: full-text extraction/preparation is
  required independently of publication. Possible future access for paper/CD
  owners remains a separate product decision; eligibility and verification are
  unresolved and do not block private recovery. Added that boundary to PLAN.md.
- Added `python3 -m tools.inventory_cd1_rtf`, a byte-preserving lexical inventory
  for introduction 148 and body 149. All 149,579 source bytes are accounted for.
  Detailed token/control/group/font locations stay under ignored
  `build/cd1-rtf-inventory/8802065/`; a compact metadata record is tracked in
  `data/catalog/rtf-inventories/cd1-8802065.json`. No full body text was decoded.
- Classified six metadata footnotes, twelve marker groups, one hidden context
  link, and 21 embedded-object markers. The introduction/body contain 4/319
  paragraph controls, including empty paragraphs. No explicit table, tab, or
  Unicode controls were observed; table/code semantics cannot be inferred from
  that absence, particularly where content is represented by image resources.
- Traced visible text to Arial and 굴림체, with Times selected only for an empty
  introductory paragraph. Group-scoped font resets/restoration and inter-topic
  inheritance are represented. Explicit code-page/font-charset declarations
  remain absent; strict full-text decoding and viewer glyph checks are pending.
- Initial inventory reported five unsupported `\-` symbols in example text.
  Pinned HELPDECO source confirms that its emitter inserts this sequence after
  literal opening braces to prevent sample code from becoming help commands.
  Recorded all five byte positions as literal-brace guards; no unclassified
  constructs remain. Full-text recovery must remove these guards explicitly
  with provenance instead of inserting hyphens or deleting example braces.
- Validation: all 37 tests passed with `make check`, including five new tests
  for byte coverage/binary payloads, scoped font restoration/metadata, object
  versus literal-brace handling, unknown/malformed syntax, and the private-source
  inventory. Reruns reproduced both outputs byte-for-byte; independently joining
  all token spans reproduced both source-slice hashes. Documentation links and
  Git exclusion of the detailed inventory passed. No image conversion, bulk
  extraction, access control, or UI changes
  were performed. The owner's pre-existing untracked `PRD-reading-room.md` was
  read for context and left unchanged and outside this commit.
- Next: **step 5b — recover the complete available text of the two mapped topics
  privately**, preserving structure/provenance and all 21 object placeholders.
  Full-text fidelity and article completeness still require subsequent review.

## 2026-09-18 — Step 5b complete: private full available topic text

- Added `python3 -m tools.recover_cd1_text`. It validates the pinned sources and
  reviewed inventory/sample, then writes separate `introduction.txt`, `body.txt`,
  structured `article.json`, and `provenance.json` under ignored
  `build/cd1-text/8802065/`. Only metadata/hashes are committed in
  `data/catalog/text-recoveries/cd1-8802065.json`.
- Recovered all 268 available text runs using strict CP949, with exact byte
  round trips and zero undecoded runs/replacement characters. Preserved all 4
  introduction and 319 body paragraphs, including blank paragraphs and code-like
  line spacing. Text output has 192/27,686 characters respectively, including
  line endings and generated object placeholders.
- Preserved observed paragraph/run formatting and raw source spans. Kept
  footnote/navigation metadata separate from visible prose without leaking its
  font resets. All 21 object placeholders remain in source order with resource
  names and paragraph/run locations; no image-contained text was transcribed.
- Recorded removal of the five HELPDECO literal-brace guards; example braces
  survive without added hyphens. No spelling corrections, Unicode normalization,
  whitespace collapsing, or inferred table/heading semantics were applied.
- Every one of the 40,351 tokens / 149,579 source bytes has a contiguous ledger
  entry describing its treatment. Undecodable runs would preserve their raw bytes,
  location, and issue placeholder; unreviewed visible controls are rejected.
- Validation: all 42 tests passed with `make check`, including five new tests for
  metadata/font isolation, paragraph formatting/spacing, escapes and objects,
  explicit decoding failures, and private-source recovery. The original step 4
  paragraph matches exactly. An independent source-span scanner and `iconv`
  conversion matched all 268 decoded runs; both ledgers cover their full spans.
  All four generated artifacts reproduced byte-for-byte on rerun.
- Documented the result in `docs/CD1-TEXT-8802065.md` and marked step 5b complete
  in PLAN.md. Private full-text preparation is independent of publication/access
  decisions; no ownership verification or reader UI was added.
- Next: **step 6 — map the 21 object occurrences to their extracted image
  resources and viewable derivatives or explicit unsupported statuses**. Viewer
  comparison and article completeness remain pending; text in images is outside
  the recovered text layer. The first milestone is not complete.

## 2026-09-18 — Structural-fidelity review and Markdown plan

- Investigated the owner's concern that plain text flattens code, figures,
  sections, and other blocks. Clarified that step 5b recovered the text layer and
  formatting evidence, not a finished reading edition. Raw RTF and structured
  paragraph/run output remain preserved and unchanged.
- Found three bold 12-point, seven bold 10-point, and eighteen bold 9-point
  heading candidates. Direct comparison also proved that prose, code, captions,
  and image-marker paragraphs can have identical paragraph/run formatting.
  Style alone therefore cannot identify all block types reliably.
- Located code examples at body paragraphs 182–202 (`.PS`–`.PE`) and 212–217
  (`.EQ`–`.EN`), preserving their source ranges and internal blank lines. Figure
  captions can label code examples as well as rendered images; an automatic
  caption-to-next-image rule would misrepresent this article.
- Recommended Markdown as a derived reading/export format in response to the
  owner's question. Keep preservation data and semantic decisions separately;
  use heading hierarchy, fenced code, captions/images, and supported simple
  tables, with explicit unresolved/complex-layout handling.
- Added `docs/CD1-BLOCK-STRUCTURE-8802065.md` and revised PLAN.md: next is
  **5c — block identification**, followed by **5d — private Markdown preview**,
  then image mapping and viewer comparison. Structural decisions need evidence,
  source references, and uncertainty; no speculative classifications were applied
  to the recovered article in this review.
- Validation: checked the actual private article hash, asserted identical styles
  across representative prose/code/caption/object paragraphs, confirmed both
  code-boundary pairs and heading candidate counts. This is a documentation/plan
  change; recovery code and generated article content were not modified.

## 2026-09-18 — Step 5c complete: semantic block map

- Added `python3 -m tools.map_cd1_blocks`, scoped to the checksummed pilot
  recovery. It combines numbered-label/format evidence with explicit reviewed
  paragraph ranges for code, captions, figures, and opening metadata. It does
  not claim to classify arbitrary articles automatically.
- Produced 271 blocks covering all 323 paragraphs, 289 runs, and 21 objects.
  Identified 28 headings with three-level parent relationships, 17 code/example
  blocks, and 13 explicit caption links. Retained fallback paragraphs and spacing
  blocks. All decisions remain source-supported candidates pending viewer review.
- Preserved four formatting-language examples, twelve isolated commands, and
  one terminal transcript. Internal blank paragraphs and indentation remain
  inside their example blocks. Figure captions can link to code or images.
- Found ten inline WMF objects within the `tbl` example (paragraphs 156–173),
  recorded as mixed text/object content. Kept the following `bm54.wmf` (174)
  unresolved until image inspection. The table image and rendered-table figure
  retain explicit cell-reconstruction limitations; no cell geometry was invented.
- Generated private `blocks.json`/`provenance.json` under
  `build/cd1-blocks/8802065/`, with a tracked metadata summary in
  `data/catalog/block-maps/cd1-8802065.json`. Original paragraph/run recovery is
  unchanged. Each block has source membership, byte spans, evidence, review
  concerns, and a hash of its exact content projection.
- Validation: all 47 tests passed with `make check`, including five new tests
  covering heading evidence, changed-source rejection, mixed-content examples,
  omission/duplication/invalid-link rejection, and code-spacing changes. Exact
  ordered coverage checks include every paragraph, run, and object occurrence.
  Independent projection from block member runs reproduced both text files
  byte-for-byte. Both map artifacts reproduced identically on rerun; the original
  recovery hash, documentation links, and Git exclusion checks passed.
- Recorded the owner's conversion guidance for step 6: BMP/DIB → PNG using
  `convert`, WMF → SVG using `inkscape`. Both commands (and `magick`) are present.
  No images were converted in this step; actual rendering/fidelity checks remain.
- Next: **step 5d — private Markdown preview** from the block map. Preserve mixed
  example placeholders and unresolved attachments explicitly; retain structured
  preservation data. Viewer verification and the first milestone remain pending.

## 2026-09-18 — Step 5d complete: private Markdown preview

- Added `python3 -m tools.render_cd1_markdown`, consuming the checksummed recovery
  and reviewed block map without changing either. Generated separate private
  `introduction.md`/`body.md` and `provenance.json` under
  `build/cd1-markdown/8802065/`; tracked only the renderer, tests, documentation,
  and metadata summary in `data/catalog/markdown-previews/cd1-8802065.json`.
- Represented all 271 blocks, 323 paragraphs, 289 runs, and 21 object occurrences
  in order. Kept 28 headings in three levels below topic titles, 17 verbatim
  code/example fences, and 13 caption links to stable content anchors. Preserved
  source spacing with explicit comments; Markdown does not reproduce RTF layout.
- Escaped prose syntax and retained bold/underline through inline HTML. Fences
  exceed any embedded backtick sequence. Provenance maps every block to UTF-8
  output/content byte ranges and records input/output hashes and source content
  hashes; preservation inputs remain separate from the reading representation.
- Kept the ten inline WMFs in the `tbl` example as ordered placeholders with a
  mixed-content limitation note. Retained `bm54.wmf` as an unresolved attachment,
  image-backed table limitations, and the title icon's uncertain role. No images
  were converted and no resource was silently discarded.
- Initial independent rendering checks exposed Markdown trimming trailing spaces
  from two prose paragraphs. Boundary-space entities fixed the loss; comparisons
  now retain every block's text and all code whitespace. The first build also
  rejected the assumed short topic-role names; the renderer now explicitly maps
  the recovery's `linked_introduction` / `reference_target_body` roles.
- Validation: `make check` passed all 55 tests, including eight new Markdown
  tests. Available `markdown-it-py` independently rendered every content block
  and the complete documents, checking text, fence/heading counts, 271 unique
  anchors, and 13 valid caption targets. Renderer checks skip explicitly where
  that optional test package is unavailable. Deterministic regeneration, input
  hashes, and Git exclusion checks passed; generated content stays private.
- Next: **step 6 — image map and viewable derivatives**. Original-viewer comparison
  is still pending in step 7; this preview does not complete the first milestone.

## 2026-09-18 — Refocus plan on CD1 content preparation

- Read the owner's separate `PRD-reading-room.md` and included it unchanged as
  the viewer/UI reference. Revised PLAN.md around CD1 extraction and organizing
  static content for that reading room; linked both documents from README.md.
- Defined the handoff as pregenerated issue/TOC/article/media data, ordered
  semantic blocks, Markdown previews, converted assets, provenance, and explicit
  coverage/review status. The PRD owns the client-side SPA and UI; the extraction
  plan adds no runtime server, database, or backend requirement.
- Kept step 6 image mapping and step 7 original-viewer comparison next. Added
  subsequent checkpoints for a versioned content contract, one-article package,
  a second structural sample, preservation readiness, one issue, and remaining
  CD1 coverage in bounded tasks. Exact schemas and batch sizes remain to be
  specified from evidence when those steps are reached.
- Distinguished CD1's observed 1988–1993 source coverage from the archive's
  initial 1983-11–1990-12 selection. Later CD1 extraction preserves sources
  outside that selection without inventing TOC records or changing archive scope.
- Removed UI, publication, and access implementation from this plan's future
  queue. Kept full-text preparation independent of publication and eligibility
  decisions; CD2/CD3 and later scans belong to separate future scopes.
- Validation: checked local documentation links and the staged diff; confirmed
  the supplied PRD is byte-for-byte unchanged. Documentation-only revision; no
  extraction output or code changed, so no test rerun was needed. The initial
  combined edit was rejected on a mismatched context line and reapplied in smaller
  patches. Git's whitespace check reports the supplied PRD's existing final blank
  line; retained it to preserve the owner's file and checked its other whitespace
  separately. Next implementation task remains **step 6**.

## 2026-09-18 — Extend archive target and separate disc plans

- Extended the archive target to **1983-11–1995-12: 146 monthly issues**, based
  on the owner's official CD holdings. The existing TOC remains a source for
  86 issues through 1990-12; the additional 60 months require source-supported
  metadata, not invented TOC entries or presumed complete CD coverage.
- Renamed `PLAN.md` to `PLAN-CD1.md` and updated active documentation links.
  Added deferred `PLAN-CD2.md` and `PLAN-CD3.md`, each with its own source/format
  inspection task and subsequent sample-first checkpoints. Their apparent 1994
  and 1995 coverage and decoder compatibility still need verification. CD1's
  active task remains **step 6 — image mapping and conversion**.
- Updated README.md with the expanded scope and three plans. Marked the old
  design reference's 86-issue scope as historical; retained historical progress
  entries as written. Documented that the TOC importer's default expected range
  describes the supplied file and therefore still ends at 1990-12.
- Updated CD1 index importer 0.2.0 to classify target-period candidates through
  1995-12 and record the target range in generated reports/manifests. All 1,038
  numeric references are now in range; the historical 360 references for
  1988–1990 remain independently checked. Original index occurrences, native
  references, TOC identities, recovered article content, and the reading-room
  PRD are unchanged.
- Validation: all **56 tests** passed with `make check`, including a new test for
  inclusive period boundaries, later years, invalid months, and named references.
  Regenerated the private CD1 index and rechecked the pilot metadata match.
  Verified documentation links, absence of stale active `PLAN.md` references,
  source-period/target-period distinction, and staged whitespace/diff checks.
  No CD2/CD3 extraction was started.

## 2026-09-18 — CD1 step 6 complete: image map and conversion report

- Added `python3 -m tools.map_cd1_images`, verifying the pilot's article/block
  hashes and every image against the extraction manifest before conversion.
  Mapped all 21 occurrences to topic, paragraph, run, block, caption relationships,
  source filename/hash, and private derivatives. There are 21 names but 16 distinct
  source hashes; six pointing-hand WMFs are byte-identical and retain all positions.
- Followed the owner's conversion suggestions: ImageMagick `convert` produced
  nine PNGs from one BMP and eight DIB-named BMP files; Inkscape produced twelve
  SVGs from WMFs. Added twelve white-background PNG inspection renders at 384 dpi.
  Recorded tool versions, commands/logs, dimensions, source/output hashes, and
  font resolution. Pillow independently checks decoded RGBA pixels and is now an
  explicit dependency. All nine bitmap conversions preserve dimensions/pixels.
- Generated `images.json`, `provenance.json`, and an ordered `review.html` under
  ignored `build/cd1-images/8802065/`. Only a compact metadata summary is tracked
  in `data/catalog/image-maps/cd1-8802065.json`; originals and media stay private.
  Prior recovery, semantic blocks, and Markdown previews remain unchanged.
- Inspected private raster/vector contact sheets. The title contains a section
  badge whose navigation behavior remains unverified. Inline WMFs contain six
  pointing hands and four overlined numerals. Table images remain images; no
  OCR, cell geometry, or transcription was invented.
- Found two explicit exceptions: `bm54.wmf` yields an SVG with no drawing
  elements and an entirely white preview; its intended content/attachment remains
  unresolved. Figure 11's `bm55.wmf` loses Symbol-font mathematical glyphs, showing
  incorrect summation/infinity characters. A `wmf2svg --inline` fallback produced
  invalid encoding and replacement glyphs, so it was not adopted. Font lookup
  also substitutes Liberation Serif for Times New Roman in text-bearing SVGs.
- Recorded 19 resources as `converted_pending_viewer` and two as `needs_review`.
  No image is fidelity-verified. Added targeted original-viewer comparison items
  to the offline checklist and detailed step 7's scope in PLAN-CD1.md. The blank
  object and damaged equation must be addressed before the sample can pass.
- Validation: all **63 tests** passed, including seven new image tests covering
  manifest integrity, missing/unsafe inputs, converter failure, empty SVG content,
  exact occurrence order, duplicate-resource preservation, source/output hashes,
  pixel equivalence, and review flags. Full conversion reruns reproduced identical
  outputs; final PNGs match the visually inspected probe images pixel-for-pixel.
  Documentation links, Git exclusions, and whitespace checks passed.
- Next: **step 7 — original-viewer comparison**. The first milestone remains
  pending; no reading-room packaging, bulk recovery, or CD2/CD3 work was started.

## 2026-09-18 — Defer broken-media repair at the owner's request

- Changed the current priority: record broken conversions and continue content
  preparation without investigating their repair now. This supersedes step 6's
  earlier requirement to resolve the blank object/equation before proceeding.
- Added `data/catalog/deferred-media/cd1-8802065.json` for `bm54.wmf` and
  `bm55.wmf`, preserving source hashes, exact occurrences, block/caption links,
  observed problems, and references to recorded conversion attempts. Both are
  unresolved, explicitly deferred, and nonblocking for current progress.
- Updated PLAN-CD1.md and the image findings: step 7 can accept the usable
  article content with deferred media recorded, then proceed to packaging and
  later extraction. Full image fidelity stays unverified. Missing evidence for
  other comparison checks still needs to be collected; no comparison is claimed
  to have happened in this revision.
- Future reading exports retain unavailable-media placeholders and captions at
  the original positions instead of presenting suspect derivatives as recovered
  images. Originals and existing private diagnostic outputs remain preserved.
  Changed the two problem-image captures in the offline checklist to optional
  later work. Further conversion failures should use the same record-and-defer
  approach rather than trigger immediate investigation.
- Validation: checked the deferred records against the existing image map and
  source hashes/occurrences, verified local documentation links and the staged
  diff. No code, recovery, or generated media changed; no conversion or test
  suite rerun was needed. Next task remains **step 7**, with these exceptions
  excluded from its required repair work.

## 2026-09-18 — Use physical magazines for content verification

- Removed original CD1 viewer comparison as a required task at the owner's
  request. Physical magazine pages, or legible scans/photos of them, are now
  the reference for content accuracy. Technical extraction checks still compare
  decoded content and converted media with preserved CD sources.
- Replaced step 7 with a deferred physical-magazine comparison: record the issue,
  edition/page evidence, extent compared, and metadata/text/structure/media
  differences. Preserve CD-derived text and document any print-based correction
  separately; a difference may originate in the CD edition, not extraction.
- Made **step 8 — reading-room content contract** the next active task. The
  preparation milestone now ends with step 9's reproducible sample package;
  pending print verification and registered broken-media exceptions do not block
  content preparation. No physical-page comparison has yet been claimed complete.
- Rewrote the offline checklist around locating the February 1988 printed
  article, establishing its actual page range, and keeping scans/photos with
  provenance when convenient. Removed required viewer screenshots, copy/export
  experiments, and navigation-behavior checks. Partial pages support only partial
  comparison; no full scan set is required before development continues.
- Updated image documentation to explain that existing `converted_pending_viewer`
  and false `viewer_compared` fields are historical conversion metadata, not
  current workflow requirements. Kept those checksummed artifacts and the deferred
  image records unchanged; the upcoming contract will distinguish extraction
  integrity from physical-magazine verification.
- Validation: checked documentation links, the revised active/deferred step
  sequence, and the staged diff. This changes planning and offline guidance only;
  no code, extraction output, or media changed, so no test rerun was needed.

## 2026-09-18 — CD1 step 8 complete: reading-room content contract v1

- Added a versioned JSON Schema and documented static catalog, issue, article,
  media, and package-manifest documents. Stable identities reuse native CD
  references and existing TOC/block/occurrence IDs. Explicit manifest lookups and
  package-relative paths support a configurable base URL without local paths.
- Defined ordered sections, blocks, paragraphs, and text/media runs, preserving
  bold/underline, code indentation, empty paragraphs, trailing spaces, inline
  images, heading hierarchy, and caption relationships. Image-backed tables and
  unresolved blocks remain explicit; Markdown is a derived preview rather than
  the required runtime representation of mixed code/media content.
- Added a synthetic public fixture and a deterministic private pilot exporter,
  invoked with `make reading-room-example`. The pilot contains all 39 February
  1988 TOC entries, with one established match and 38 unmatched entries, plus
  two sections, 271 blocks, 323 paragraphs, 289 runs, 21 media occurrences, and
  13 caption relationships. Unknown cover/end page and original TOC order remain.
- The 19 accepted media derivatives have checked hashes and planned package
  paths. Deferred `bm54.wmf` and `bm55.wmf` retain occurrence/caption links and
  problem IDs, with null display assets. Suspect derivatives are not exposed as
  article images. No repair, asset copying, or full package build occurred here.
- Separated source extraction checks from pending physical-magazine verification.
  Runtime data contains source identities and statuses; a private provenance
  sidecar holds input/schema hashes, source spans, metadata evidence, and local
  asset bindings. Publisher text and all generated outputs stay ignored/private;
  only the schema, code, synthetic example, and metadata summary are tracked.
- Validation: all **77 tests passed**, including 14 contract tests for exact
  source-run/text/format preservation, repeatable output, independent document
  schemas, many-to-many TOC links, mixed media, unavailable placeholders,
  manifest inventory/preview ownership, unsafe paths, duplicate/dangling
  identities, stale catalog projections, and independent print-review metadata.
  Two command-line rebuilds reproduced the recorded output hashes; documentation
  links, generated-output exclusions, and staged whitespace checks passed.
- Updated PLAN-CD1.md: **step 9 — one-article content package** is next, with
  explicit file/hash/reference and deterministic-rebuild checks. The first
  preparation milestone remains pending until that package passes. Deferred
  physical-magazine comparison, UI work, and CD2/CD3 extraction remain separate.

## 2026-09-18 — CD1 step 9 complete: private one-article package

- Assembled the approved v1 contract example into
  `build/reading-room-packages/cd1-8802065/content/`: catalog, issue, article,
  media index, manifest, two Markdown previews, and 19 accepted images. The
  **26 runtime files** total 376,531 bytes; separate private provenance records
  source/input fingerprints, asset bindings, preview content ranges, and hashes.
  The approved schema and existing source/recovery outputs remain unchanged.
- Added `make reading-room-package` and standalone `--verify CONTENT_DIRECTORY`.
  The latter needs only package files, validator code/dependencies, and the schema;
  it does not read extraction inputs. Validation checks individual schemas, the
  complete relationship graph, manifest identities, actual hashes/sizes, exact
  file inventory, generated caption anchors, and SVG resource dependencies.
- Preserved all 39 TOC entries, two sections, 271 blocks, 323 paragraphs, 289 runs,
  21 media occurrences, and 13 caption relationships. Package JSON round-trips
  exactly to the approved example; source text projections match recovered
  introduction/body bytes. Unknown cover/end page and 38 unmatched TOC entries
  remain explicit. Print verification remains pending.
- Copied nine PNGs and ten SVGs byte-for-byte. Deferred `bm54.wmf`/`bm55.wmf`
  retain null display assets, occurrences/captions, and problem IDs. Suspect
  derivatives and diagnostic previews are absent. Four SVGs retain recorded
  font-substitution concerns; package integrity does not establish image fidelity.
- Adapted generated Markdown notes to the current media/physical-magazine status
  only in package copies. All 271 protected block-content ranges are unchanged,
  including code whitespace and mixed image placeholders; caption links resolve.
  Original step 5d previews and their checksummed provenance remain intact.
- Builds validate a staging directory before replacing the generated package.
  Failed staging leaves the previous result intact; successful rebuilds remove
  stale files. Added a tracked metadata-only summary, reproduction/handoff docs,
  and 11 package tests. All publisher content remains ignored/private.
- Validation: all **88 tests passed**. Two command-line rebuilds reproduced the
  reviewed hashes; standalone validation and relocated-package tests passed.
  A temporary localhost static server served all 26 files beneath `/archive/data/`,
  with each response matching its recorded bytes/hash. Missing/corrupt files,
  unexpected derivatives, unsafe paths, symlinks, mislabeled documents, broken
  caption anchors, and external/dangling SVG resources are rejected. Documentation
  links, Git exclusions, and staged whitespace checks passed.
- The **first CD1 preparation milestone is complete**. PLAN-CD1.md now advances
  to **step 10 — second-article check**. Deferred physical-magazine comparison,
  media repair, UI implementation, publication/access policy, and CD2/CD3 remain
  separate; none is claimed complete by this package.

## 2026-09-18 — CD1 step 10 complete: second article verifies schema v1

- Selected **스펠링 체커**, CD reference `8802114`, February 1988 page 114.
  Three index occurrences agree with one exact TOC title under the utility
  section (`maso-1988-02-toc-0021`). Native context/hash and RTF aliases confirm
  introduction/body topics 151–152, the hidden introduction link, and the following
  separator/browse boundary. The CD page label independently agrees with the TOC.
- Inspected a different structure: unnumbered headings, one usage command,
  three captioned Pascal listings, and one bitmap title badge. The first decoder
  probe rejected 417 font-15 runs; the header identifies Fixedsys and all 12,608
  encoded bytes are ASCII. Added an opt-in strict-ASCII font policy, retaining
  the original decoder default and explicit failures for other fonts/non-ASCII
  Fixedsys data. No source spelling or code errors were repaired or executed.
- Recovered all 27,624 source bytes with contiguous accounting: 485 paragraphs,
  439 runs, and 34 decompiler brace guards handled explicitly. Mapped 39 blocks,
  including three listing ranges of 317/36/96 paragraphs and three caption links.
  Unnumbered headings use inspected formatting/context; the original pilot's
  numbered-heading decisions remain unchanged.
- Converted `bm40.bmp` to a 32 × 25 PNG with identical decoded RGBA pixels and
  visually inspected the title badge. Its navigation behavior remains unresolved.
  Reused Markdown rendering with article-specific labels/anchors, preserving
  original first-pilot output hashes and every new block's content bytes.
- Added `make check-second-article`. It creates private recovery, inventory,
  block map, text projections, provenance, an 8-file standalone package, and a
  30-file combined package under `build/cd1-second-article/8802114/`. The combined
  package has two articles, four sections, 310 blocks, 808 paragraphs, 22 media
  occurrences, 20 accepted assets, and four previews. Two TOC entries are matched;
  37 remain unmatched. The original two deferred media remain unavailable.
- **No schema change was needed.** Long preformatted blocks, unnumbered headings,
  listing captions, media occurrences, shared issue metadata, and stable IDs all
  fit v1. The approved schema hash remains unchanged. This verifies the two
  inspected cases; it does not establish support for all remaining CD structures.
- Validation: all **95 tests passed**, including seven new tests for opt-in
  decoding/failures, native boundaries/accounting, every source run/mark, long
  listing ranges, heading classification, bitmap pixels, preview content, and
  relocated standalone/combined packages. Two command-line rebuilds reproduced
  all reviewed hashes; standalone package verification passed. First-pilot
  recovery, Markdown, contract, and package regressions remain byte-identical.
  Documentation links, generated-output exclusions, and staged whitespace checks
  passed. The initial synthetic font-policy test had an unescaped RTF brace;
  correcting that fixture produced the intended literal-brace preservation check.
- Updated PLAN-CD1.md and offline guidance: **step 11 — CD1 preservation
  readiness** is next, with separate inventory and backup/restore evidence.
  Physical-magazine verification stays pending. Publisher content remains private;
  only code, tests, documentation, and the metadata summary are tracked.

## 2026-09-18 — CD1 step 11a complete; independent backup/restore pending

- Rechecked the 351,090,688-byte original CD1 ISO against its initial SHA-256.
  Compared a fresh temporary ISO extraction with `masocd-1/`: all **5,828 files**
  (343,516,641 bytes) and **375 directories** match, with no missing/extra files,
  symlinks, or content differences. The MVB hash matches the preserved probe's
  source fingerprint. Source files were not modified.
- Verified all **7,374 probe-manifest entries** (7,372 decoder outputs plus two
  process logs), and inventoried the manifest, build log, and internal-directory
  listing. The complete probe tree is **7,377 files / 272,378,566 bytes**.
  Detailed file/directory records remain private in
  `build/cd1-preservation/inventory.json`; a tracked metadata summary pins its
  3,111,986 bytes and SHA-256. Observed source timestamps and tool/decoder evidence
  are retained without treating them as publication dates.
- Added `make inventory-cd1-sources` and an optional independent-ISO restore check.
  The latter requires a supplied backup location/storage description, creates a
  fresh temporary restore, verifies the copied ISO and every extracted disc file,
  and records actual evidence privately with a sanitized tracked summary. It
  rejects the working image/workspace-local copies, corrupt input, unsafe paths,
  and restored-tree differences. Device IDs do not prove physical independence.
- The first inventory attempt exposed a path-ordering comparison mismatch between
  component-sorted paths and relative strings. Using consistent relative-string
  ordering fixed it; a regression test covers the case. No source discrepancy
  was found after full hash comparison.
- The owner explicitly confirmed **no independent backup yet**. No real backup
  copy or independent restore test was performed. Recorded step **11a complete**
  and **11b deferred**, with `ready_for_bulk_processing: false` in the readiness
  record. Synthetic restore tests validate mechanics only, not actual preservation.
- Documented the preservation set: original ISO, whole probe tree, inventory,
  repository/canonical metadata, and prepared private artifacts/toolchain evidence.
  ISO plus probe is 623,469,254 bytes; including the reconstructable disc tree is
  966,985,895 bytes. Machine-specific backup locations stay private when supplied.
- Validation: all **104 tests passed**, including nine new inventory/restore
  tests covering tampering, missing/extra files, empty directories, manifest
  coverage, symlinks, unsafe archive paths, tool failure, working-copy rejection,
  temporary cleanup, and restoration mismatch. Two command-line inventories
  reproduced the reviewed output hash. Documentation links, Git exclusions, and
  staged whitespace checks passed.
- Next non-deferred task: **12a — read-only February 1988 TOC/CD coverage audit**.
  Split issue work into coverage first and later bounded article batches. Those
  batches and bulk processing remain gated on step 11b's real preservation
  evidence. Print comparison, media repair, CD2/CD3, and UI work remain separate.

## 2026-09-18 — CD1 step 12a: February 1988 coverage audit complete

- Added `make audit-cd1-issue` and a read-only `--check` mode. The tracked
  metadata report retains all **39 TOC entries** in source order, with persistent
  IDs, hierarchy, original source locators, and explicit relationship/preparation
  status. It includes all **five indexed CD references / 11 occurrences**
  attributed to February 1988 by the three indexes.
- Reproduced the TOC entries from the reviewed source snapshot and identity
  registry, and all CD index entries/groups from the checksummed CP949 originals.
  All five target hashes resolve in the original MVB context table; their native
  offsets are retained. Context resolution does not establish article boundaries,
  printed page numbers, or complete printed-issue coverage.
- Retained two existing matches (`8802065`, `8802114`), added two supported
  metadata relationships (`8802030`, `8802184`), and recorded `8802180` as an
  unresolved candidate: TOC `그래픽스 툴` versus CD `그래픽 툴`. The interview
  comparison removes its specific series prefix; no general fuzzy-title rule or
  page-suffix-only matching was introduced. New matches remain audit metadata.
- The TOC has four section headings and 35 article candidates. Four candidates
  are matched, one is unresolved, and **30 article candidates have no index
  match**. The latter status does not assert that their bodies are absent from
  the CD. Unindexed native targets and physical print completeness remain outside
  this audit's established coverage.
- Verified the existing combined package against its tracked hashes and v1
  standalone validator: two prepared articles, four sections, 39 TOC entries,
  and 30 runtime files. Three indexed targets remain unprepared. No new article
  recovery, runtime package/schema changes, image repair, or publication occurred.
  Local inventory evidence still verifies; independent backup/restore is pending.
- The owner's working `TOC.md` now appends 1991–1993 entries. Its reviewed prefix,
  including February 1988, is byte-identical. The audit verifies the historical
  SHA-256 using the preserved Git blob and additionally compares the live issue
  section; it does not overwrite/reimport the expanded TOC. Those user changes
  remain unstaged and outside this commit.
- Validation: all **nine new coverage tests pass** with the expanded working TOC;
  repeated report checks reproduce identical metadata. Tests exercise duplicate
  titles/references, missing index evidence, issue-label/reference conflicts,
  named targets, unresolved variants, prepared identity mismatches, and source
  order/snapshot checks. Documentation links and whitespace checks pass.
- The working-tree full suite reports one failure and two errors caused by the
  expanded TOC: changed second-article provenance, the pilot's old source hash,
  and the original TOC importer range/validation. In a temporary copy using the
  reviewed TOC snapshot, **all 113 tests pass**. The first temporary harness used
  symlinked source directories, which the existing validators correctly rejected;
  rerunning with real file copies passed. No user source was replaced to run tests.
- Updated PLAN-CD1.md and offline guidance. Next is **12a.1: validate/import the
  expanded TOC**, resolving duplicate `93.10` / missing `93.09` headings from
  source evidence and preserving historical provenance when imports grow. The
  first later article batch is **12b.1: `8802030` only**, explicitly gated on
  step 11b's independent backup/restore evidence. Subsequent targets `8802184`
  and `8802180`, print comparison, and remaining CD1 coverage stay separate.

## 2026-09-18 — CD1 step 12a.1: expanded TOC import and historical provenance

- Accepted the owner's corrected September 1993 heading. The source now has
  **122 consecutive, unique issues from 1983-11 through 1993-12**. Removed one
  empty trailing `-` formatting artifact; all substantive supplied text is
  retained. The corrected expanded TOC is committed with its identity map.
- Updated the importer/CLI default end month to `1993-12`. Imported **5,497 TOC
  entries and 4,078 article candidates**, with no validation/identity errors.
  The archive target still ends in 1995-12; no unsupported 1994–1995 TOC entries
  were invented. Source SHA-256 is
  `15d932cf6a34f14981b07ff875d1b5be4f43a525063c303d2d99f54169987727`.
- Preserved all **3,811 existing identities**, their issue allocators, and all
  earlier entry fields except the source-wide fingerprint. Added **1,686 new
  identities**; none were retired. All 3,608 review notices are retained,
  including seven suspicious indentation cases in the additions. Candidate
  counts are not a verified article census or publication approval.
- Added a tracked expansion record containing source/output hashes, counts,
  and migration checks. Current output remains in ignored `build/toc/`; the
  durable identity registry is versioned. Repeated imports preserve every output
  byte and identity allocation.
- Added an explicit historical TOC snapshot descriptor and
  `make restore-toc-snapshot`. Source and identity blobs from Git reconstruct the
  old import in a separate ignored cache; every output is checked against its
  reviewed hash. The recorded old manifest is retained verbatim, including its
  historical runtime versions. Restoration does not overwrite current inputs;
  missing/corrupt historical data cannot silently fall back to the current TOC.
- Updated the pilot match checker, contract/package builders, second-article
  checker, and February coverage audit to read those historical inputs explicitly.
  Their original logical paths and fingerprints retain their historical meaning.
  **No prepared article, provenance file, package summary, coverage report, or
  approved runtime schema was rewritten.** The coverage audit still verifies
  that February's current source section agrees with the historical snapshot.
- Validation: **all 116 tests pass in the expanded working tree**. Three new
  tests cover snapshot restoration, corruption/missing-cache rejection, current
  input isolation, complete identity/field preservation, and deterministic expanded
  reimports. The first full run found one remaining package-builder dependency
  on the live manifest; moving that historical read to the snapshot resolved it.
  The final snapshot test also runs from Git inputs without requiring a preexisting
  cache. Command-line import, historical restore, pilot match verification, and
  coverage reproduction passed; documentation links and whitespace checks passed.
- Marked step **12a.1 complete**. Next article task **12b.1: `8802030` only** is
  fully scoped in PLAN-CD1.md and remains gated on step 11b's real independent
  backup/restore evidence. Physical comparison, unresolved title/media cases,
  later article batches, CD2/CD3, and the reading-room UI remain separate.

## 2026-09-18 — CD1 preservation handoff prepared; recovery sources clarified

- Continued the pending preservation checkpoint by preparing a portable local
  transfer archive. It contains the original ISO, entire probe tree, current build
  artifacts/inventories/historical TOC cache, and committed Git refs/history through
  `a0cf9971227092f0d372591db1d0a723a266fbb1`. The reconstructable extracted disc
  tree is omitted. Uncommitted files and ignored material outside the named source
  sets are explicitly outside this snapshot; the new transfer tool is committed
  after the captured content revision.
- The private archive is **673,433,600 bytes**, with **7,581 payload files** totaling
  666,343,528 bytes. SHA-256:
  `a18c40ba44c5be68316d60ccdd2210e236ff290b7d5b51149b972602151bed3a`.
  A `.sha256` sidecar and private receipt sit alongside it; the tracked transfer
  receipt records its relative path/hash. `MANIFEST.json` retains all payload
  hashes and directories, and `RESTORE.txt` provides recovery instructions.
- Added `make prepare-cd1-transfer`. It first checks the ISO/probe against the
  preserved inventory, stages a Git bundle, writes a fresh private archive, and
  verifies every archived payload byte without extracting. Source changes,
  unsafe paths, links, duplicate members, missing files, and corrupt content are
  rejected. Names include commit/content hashes so newer sets retain older ones.
- Verified the real archive and Git bundle. Cloned the archived bundle into a
  temporary mirror, ran `git fsck --full`, checked the captured HEAD, and verified
  the historical TOC blob. These checks were local; no independent copy or
  physical-disc read was performed, and readiness remains false.
- The owner clarified that a **local copy and physical CD are available**.
  Updated readiness from unavailable to unverified, recording the physical CD as
  an owner-reported independent recovery source. Its readability has not been
  tested here. No optical drive is visible in the machine's block-device listing;
  the local copy's accessible path and storage independence remain unspecified.
  Requested a copy/device location to perform the next verification.
- Validation: **all 120 tests pass**, including four new transfer tests for exact
  round trips, deterministic bytes, source preservation, payload/manifest
  corruption, missing/duplicate members, unsafe paths, and archive/source links.
  Documentation links, private-output exclusions, and whitespace checks pass.
- Updated PLAN-CD1, preservation/offline guidance, and the readiness record.
  The transfer set is ready to copy. Step 11b still needs accessible recovery-source
  and preservation evidence before article task 12b.1 (`8802030`) begins. No new
  article text, media conversion, publication, or external-storage write occurred.

### Owner clarification: working image and retained physical CD

- The reported local copy is the existing `masocd-1.iso`, extracted from the
  owner's retained physical CD. It is not an additional independent digital copy.
  The owner confirms no optical drive is currently available.
- The source location question is resolved. Recorded the physical original and
  unavailable drive explicitly; step 11b remains deferred until independent
  storage or an optical drive is available. The prepared local transfer archive
  remains verified and ready to copy. No independent restore test or further
  article recovery was performed.

## 2026-09-18 — Separate preservation verification from extraction progress

- Corrected the overly strict backup prerequisite after clarifying its purpose
  with the owner. Step 11b concerns recoverability and file integrity; it does
  not verify legal ownership or publication rights. It remains deferred without
  blocking extraction that reads checksummed originals and writes separate outputs.
- Updated PLAN-CD1, current guidance, and readiness metadata. Replaced the
  ambiguous bulk-readiness flag with separate independent-restore verification,
  extraction-permission, and backup-blocking fields. No backup or physical-CD
  read is newly claimed, and no extraction source has been modified.
- Kept the reviewed February coverage report byte-identical. Its historical
  next-batch prerequisite is explicitly superseded by the current plan; coverage
  findings and prepared-article provenance are unchanged.
- Next is **12b.1: `8802030` (CP/M의 게리 킬달)**. Then prepare the other February
  targets, assemble the issue package with explicit missing/unmatched content,
  and expand across CD1. The pilot/tooling phase is largely complete, but only
  two articles are packaged so far; the final numbered stages still contain
  substantial content-recovery work. CD2/CD3 and the reading-room UI remain separate.
- Validation: checked readiness JSON, documentation links, remaining gate wording,
  and whitespace. No code, schema, or article output changed; tests were not rerun
  for this planning/metadata correction.

## 2026-09-18 — CD1 step 12b.1: Gary Kildall interview prepared

- Mapped reference **`8802030` / CP/M의 게리 킬달** to native body topic 146
  (hash `0x0e6881f5`, alias `6SRE0ZE`) and linked introduction 145 (`3M4UJI`).
  Both CD index occurrences agree with February 1988 and the specific TOC series
  prefix comparison for `maso-1988-02-toc-0031`. The CD explicitly reports page
  30 and credits `글/ 편집부`; end page and print comparison remain unknown/pending.
- Verified both RTF aliases against native context offsets, the introduction
  link, adjacent separators 144/147, and previous/next browse boundaries. The
  two selected spans total **71,443 bytes**. An initial adjacent-topic probe hit
  unsupported `tab` controls in the preceding article; its text was excluded
  from this bounded task. The actual interview topics need no decoder extension.
- Recovered **107 paragraphs / 85 runs / one media occurrence**, with strict
  font 4/5 CP949 decoding and complete byte/token accounting. Every paragraph,
  run, mark, and spacing block survives projection into the unchanged v1 contract.
- Identified **27 interview prompts and 40 answer paragraphs** using reviewed
  positions, bold/plain runs, indentation, spacing, and source order. Prompts
  remain bold paragraph blocks; no artificial headings or visible speaker labels
  were introduced. Private block/provenance metadata preserves explicit turn
  associations and interview-question/answer subtypes. Dedicated runtime Q/A
  roles would require a future contract extension; they are not claimed here.
- Converted the 32 × 25 title-linked `bm42.bmp` to PNG and confirmed decoded
  RGBA equality. The small marker is not an interview photograph. Source object
  position and emphasis remain intact; no other media occurs in these topics.
- Preserved the owner's *Programmers at Work* attribution as an owner-provided
  bibliographic note, unverified against the book. No book credit was observed
  in the recovered text; the CD's editorial byline remains unchanged. The TOC
  series label `(5)` and introduction's fourth-programmer wording are retained
  without harmonization. No book/print completeness or publication rights are
  inferred, and publisher text/assets stay in ignored build output.
- Added `make prepare-cd1-interview`, an **8-file standalone package**, and a
  **34-file combined three-article package** under `build/cd1-articles/8802030/`.
  Standalone validation precedes composition. The combined package has six
  sections, 417 blocks, 915 paragraphs, 23 media occurrences, and six previews.
  All 39 TOC entries remain; three link to prepared articles. Earlier article
  documents/previews remain byte-identical, including both deferred media states.
- Reused the second-article assembler and parameterized its section projection
  with defaults preserving the earlier result. No schema or general decoder
  changes were needed. The historical two-article package and coverage report
  remain unchanged; the new preparation summary records the newer status.
- Validation: **all 128 tests pass**, including eight new interview checks for
  native boundaries, complete byte accounting, every run/mark, multi-paragraph
  answers, rejected style drift, bitmap pixels, preview content ranges, relocated
  standalone/combined packages, old article preservation, and attribution limits.
  A second command-line build reproduced the reviewed record. Documentation links,
  private-output exclusions, and whitespace checks pass.
- Updated PLAN-CD1 and current guidance: **12b.1 complete; 12b.2 (`8802184`,
  터보 C로 작성한 에디터) is next**. Three of February's five indexed targets are
  prepared; `8802184` and `8802180` remain. Backup/restore and physical comparison
  remain independently deferred and do not block extraction.

## 2026-09-18 — CD1 step 12b.2: Turbo C editor prepared

- Mapped **`8802184` / 터보 C로 작성한 에디터** to body topic 161 (`1KN6LK`,
  hash `0x0e6841c5`) and introduction 160 (`3M4LOC`). Native context offsets,
  the introduction link, adjacent separators 159/162, and browse boundaries
  agree. The selected RTF spans total **62,315 bytes**. Both index occurrences
  match TOC entry `maso-1988-02-toc-0027`, February 1988, and page 184. The CD
  credits `글/ 우원식`; end page and physical comparison remain unknown/pending.
- Recovered **1,206 paragraphs / 1,117 runs / five media occurrences** with
  strict CP949 for fonts 4/5 and ASCII for explicitly identified Fixedsys font 15.
  Every source byte is accounted for; no unsupported runs remain.
- Added explicit RTF `\tab` support: all **30 tabs** survive as U+0009 with
  source spans and transformation records. They are not expanded to spaces.
  Parameterized tabs and unsupported controls still fail. The existing 175
  HELPDECO brace-guard removals remain separately recorded.
- Mapped **85 blocks**, including a **1,121-line C listing**, a two-line example
  in the prose font, 14 headings, three figures, and four caption relationships.
  Code text, blank lines, tabs, and apparent source spelling errors remain exact
  in JSON and Markdown. Closing-heading placement is explicitly an interpretation
  pending physical review. No historical program was compiled or executed.
- Converted all five bitmaps to PNG with identical decoded RGBA pixels and
  visually inspected the three diagrams. The shared `bm40.bmp` icon keeps its
  existing identity and bytes; it appears once in the combined media index.
  No deferred WMF repair was attempted, and their existing records remain intact.
- Added `make prepare-cd1-editor`, a **12-file standalone package**, and a
  **41-file combined four-article package** under `build/cd1-articles/8802184/`.
  Standalone validation precedes composition. The combined package has eight
  sections, 502 blocks, 2,121 paragraphs, 27 media records, 28 media occurrences,
  and eight previews. All previous article documents, previews, media records,
  and image assets remain identical. Schema v1 is unchanged.
- Validation: **138 tests pass**, including eight editor integration checks and
  two tab-decoder checks. Coverage includes complete byte accounting, every run
  and mark, exact fenced code, tab transformations, heading/caption relationships,
  rejected evidence drift, bitmap pixels, relocated packages, and shared media.
  Earlier recovery/package records still reproduce under the extended decoder.
  A second command-line build reproduced the reviewed record. Local documentation
  links, readiness JSON, private-output exclusions, and whitespace checks pass.
- Updated current guidance: **12b.2 complete; 12b.3 (`8802180`) is next**, starting
  with its TOC/CD title variation. Four of February's five indexed targets are
  prepared; 35 of 39 TOC entries remain unmatched in the runtime package.
  Historical packages and the earlier coverage audit stay unchanged. Publisher
  text and assets remain ignored private output; print comparison, backup/restore,
  and publication decisions remain separate from this extraction checkpoint.

## 2026-09-18 — CD1 step 12b.3: Turbo Pascal graphics prepared

- Resolved the metadata candidate **`8802180`** using new source evidence:
  the native, introduction, and body titles exactly match TOC entry
  `maso-1988-02-toc-0026` (`터보 파스칼 한글 그래픽스 툴`). Both CD index occurrences
  retain the shorter `그래픽` spelling. The body confirms February 1988/page 180
  and byline `글/ 신상돈`. No global title normalization or TOC edit was made.
- Verified native body 158 (`1KN6LQ`, hash `0x0e6841cb`), introduction 157
  (`3M4LOI`), separators 156/159, and browse boundaries. Recovered all selected
  **26,283 RTF bytes**, producing **397 paragraphs / 362 runs / seven media
  occurrences** with complete token accounting.
- Preserved **80 blocks**, including three Pascal listings of **18/210/91
  paragraphs**, an isolated formula and call, eight headings, six captions, and
  three figures. Code whitespace, source punctuation, blank lines, and all
  inline media positions remain intact. No program was compiled or corrected.
- Seven font-15 runs contain non-ASCII strings. The article explicitly uses
  strict CP949 for that font; prior articles keep their ASCII policies. One demo
  string remains a possible mixed-encoding case: two `88 74` pairs decode as
  `늯` in CP949 and `값` in Johab. Recorded both interpretations, exact source
  span and pending status; the alternative is not applied. A generated preview
  note points out the review question without altering source content.
- Kept figure 3's text header and bitmap as two ordered paragraphs in one figure
  block. Extended Markdown rendering for multi-paragraph figures; v1 already
  supports the structure. Historical article/previews still reproduce exactly.
- Converted five bitmaps with identical RGBA pixels and visually inspected the
  three figures. Deferred inline `bm57.wmf` and `bm58.wmf` after conversion lost
  their Symbol font. Tracked their source hashes, positions, problem IDs, and
  null runtime assets; retained diagnostic SVG/PNG files privately. No repair
  was attempted. Identical source bytes retain the two distinct resource IDs.
- Added `make prepare-cd1-graphics`, a **12-file standalone** package, and a
  **48-file combined five-article** package under `build/cd1-articles/8802180/`.
  Standalone validation precedes composition. The combined package has ten
  sections, 582 blocks, 2,518 paragraphs, 33 media records, 35 occurrences, and
  ten previews. Its shared icon and every prior article/media output remain
  identical. Four WMFs are now explicitly deferred across the five articles.
- Validation: **148 tests passed**, including ten new graphics checks covering
  byte/run preservation, native boundaries, Korean strings and review evidence,
  exact listings, mixed figures, captions, rejected evidence drift, bitmap pixels,
  deferred-asset exclusion, title matching, relocation, and predecessor preservation.
  After recording the unapplied Johab alternative, all ten graphics checks passed
  again. A normal command-line rebuild reproduced both tracked records. Local
  documentation links, readiness JSON, private-output exclusions, and whitespace
  checks also pass.
- Updated PLAN-CD1/current guidance: **12b.3 complete; 12c is next**, to reconcile
  coverage and build the February issue handoff. All five indexed targets are
  prepared; 34 of 39 runtime TOC entries remain unmatched (four sections and
  30 other article candidates). Historical coverage records stay unchanged.
  This does not establish complete print coverage; physical comparison and
  independent backup/restore remain separately deferred.

## 2026-09-18 — CD1 step 12c: February issue handoff completed

- Added `make prepare-cd1-issue` and the private handoff at
  `build/cd1-issues/1988-02/`. All **48 runtime files / 1,291,810 bytes** remain
  identical to the validated five-article predecessor. Each article, preview,
  asset, and media record is also checked against its standalone package.
  All five article provenance documents are preserved in separate handoff evidence.
- Revalidated the original two-article coverage audit without rewriting it.
  Added a new current report accounting for **39 TOC entries, five indexed
  references, and 11 index occurrences**: five prepared articles, 30 unmatched
  article candidates, and four section entries where preparation is not applicable.
  Unindexed native content remains unattributed; no absence or print-completeness
  claim is inferred from an index gap.
- Reproduced the current TOC entry import from the checked source and identity
  registry and compared February with the historical snapshot. February's source
  text, identities, order, hierarchy, titles, and pages agree. Recorded the **39
  changed entry source IDs** caused by the expanded whole-document fingerprint;
  no runtime metadata changed. Unrelated pre-1988 scan-availability annotations
  are outside this February comparison.
- Incorporated `8802180`'s later native/body-title and page evidence into the new
  coverage record. The historical audit keeps its original ambiguous decision.
  No global title normalization or reference-page-suffix matching was introduced.
- Preserved four deferred WMFs and the pending CP949/Johab string question,
  including exact source references, problem IDs, and the unapplied alternative.
  Checked that deferred runtime IDs resolve to unresolved records and that the
  text-review target still contains the preserved characters. Cover availability,
  end pages, and physical verification remain unknown/pending as before.
- The unchanged v1 handoff contains five articles, ten sections, 582 blocks,
  2,518 paragraphs, 33 media records, 29 assets, 35 media occurrences, and ten
  previews. Catalog search remains metadata-only (`title`, `byline`, `issue_id`).
  Documented the configurable package base URL and manifest-based path lookup.
  This step recovered no new topics and converted or repaired no images.
- Validation: **156 tests passed**, including eight new handoff checks for TOC
  drift, complete population accounting, historical/new evidence separation,
  every runtime byte, all five provenance documents, missing/resolved review
  records, failed-staging preservation, and relocated static loading. All 48 files
  were fetched with exact hash checks under two nested HTTP base URLs. The eight
  handoff checks passed again after strengthening missing-text-review validation.
  A normal command-line rebuild reproduced both reviewed records. Documentation
  links, readiness JSON, private-output exclusions, and whitespace checks pass.
- Updated current guidance: **12c complete; 13a is next**, a CD1 metadata inventory
  to account for remaining references/issues and select the next bounded issue
  task. The first issue preparation checkpoint is complete; remaining CD1 coverage
  is still ahead. Physical comparison and independent recovery verification remain
  separate deferred tasks; CD2/CD3 and reading-room UI remain separately planned.

## 2026-09-18 — CD1 step 12d: February native coverage closed out

- Followed the owner's explicit request to focus on February 1988 before the
  previously queued step 13a. Reviewed every one of the **3,099 native/RTF topics**
  for native titles and issue-keyword metadata. Accounted for 1,088 dated article
  topics, ten titled navigation topics, and 2,001 untitled topics. Native and RTF
  article titles agree. Issue keywords and an independent opening date/page scan
  both identify **six February bodies**, bounded by January/March browse neighbors.
- Discovered **KEYBOARD LOCK**, page 162, omitted from all three indexes. Matched
  TOC `maso-1988-02-toc-0023` using exact title, explicit issue/page, native context
  `0x0e68416d`, exported alias `1KN6JI`, and linked introduction `3M4LMA`. Retained
  zero index occurrences. The five indexed references and 11 occurrences remain
  distinct from the six native/prepared articles; prior reports are unchanged.
- Added `make prepare-cd1-keyboard`: recovered topics 154/155 and all **53,683 source
  bytes, 303 paragraphs, 315 runs, and 95 blocks**. Preserved 37-paragraph BASIC and
  173-paragraph assembly listings without execution or correction, ten headings,
  six caption relationships, three image-backed tables, and one diagram. Five
  bitmap resources convert to PNG with identical decoded pixels. Table cells are
  explicitly unreconstructed; code whitespace and image-adjacent spaces survive.
- Added `make close-cd1-february` and the current private handoff at
  `build/cd1-issues/1988-02-native/`: **56 runtime files / 1,484,924 bytes**, six
  articles, twelve sections, 677 blocks, 2,821 paragraphs, 38 media records,
  34 assets, 40 media occurrences, and twelve previews. The approved v1 schema is
  unchanged. All earlier article/preview/asset bytes and media records survive;
  all six article provenance documents and the complete metadata inventory remain
  in private handoff evidence. The historical five-article handoff still reproduces.
- Current coverage accounts for **six prepared articles, 29 unmatched article
  candidates, and four section entries**. All observed native February bodies are
  prepared. Absence of mislabeled content elsewhere and printed completeness are
  not proven; scans or another source can address the remaining candidates.
  Eleven other-issue context/header-offset differences discovered during the scan
  are recorded for later review, without expanding into their extraction/repair.
- Preserved all four deferred WMFs, the existing CP949/Johab string question,
  missing cover/end pages, and pending physical comparison. Independent recovery
  remains deferred and non-blocking. No publication or UI work was performed.
- Validation: **167 tests passed**, including eleven new checks for native/index
  population accounting, rejected issue-keyword drift, complete byte/run/mark
  preservation, exact listings, table/caption structure, bitmap pixels, prior
  content preservation, relocation, and failed-staging recovery. All 56 runtime
  files were fetched and hash-checked under two nested HTTP base URLs. After
  strengthening the unchanged-issue-metadata guard, all five closeout checks passed
  again. Both normal build commands reproduced the reviewed records. Local
  documentation links, readiness JSON, private-output exclusions, and whitespace
  checks pass. Updated the plan, current handoff documentation, and owner task list;
  step 13a remains a separate future task.

## 2026-09-18 — Revised step 13 for the first complete CD1 extraction pass

- Applied the owner's approval to move from article-specific preparation toward
  a shared batch pipeline. Revised PLAN-CD1 around four checkpoints: **13a processing
  inventory → 13b shared extraction/packaging pipeline → 13c regression and sample
  validation → 13d resumable full-CD1 pass**. Step 13a remains the next implementation
  task; this change implements the plan revision, not the pipeline or batch run.
- Made native-topic accounting, unindexed articles, linked introductions, stable
  identities, and unresolved context relationships part of the processing queue.
  The existing 3,099-topic scan and six February preparations are reusable inputs;
  native article-topic and index-reference populations remain distinct.
- Specified reusable stages with source-bound exception data, complete byte/run
  preservation, explicit uncertain structures, deferred media, compatible cache
  reuse, staged package validation, interruption recovery, and per-job failure
  isolation. Issue packages will compose independent article outputs.
- Defined the expansion check: preserve all six February articles and validate a
  fixed sample of 6–10 candidates across at least three other issues. Full-disc
  processing starts after fidelity and batch-operation checks pass. Source-specific
  exceptions can remain recorded; general preservation defects require correction.
- Defined full-pass completion as accounting for every candidate's outcome, with
  validated successful packages and explicit failed/blocked cases. Issue boundaries
  serve as resume/reporting points within the pass. Missing scans, physical review,
  independent backup, deferred repairs, access/publication, CD2/CD3, and UI work
  retain their separate scopes.
- Updated README, current coverage/handoff/preservation guidance, the offline task
  list, and readiness next-scope text. Historical extraction records and outputs
  remain unchanged; the owner's existing PRD-reading-room edits are left untouched.
- Validation: local documentation links, the new milestone anchor, unique checkpoint
  headings, readiness JSON, and whitespace checks pass. Only `allowed_next_scope`
  changed in the readiness record. No runtime code changed, so extraction tests
  were not rerun.

## 2026-09-20 — CD1 step 13a: processing inventory completed

- Added `make inventory-cd1-processing`, the private metadata artifacts under
  `build/cd1-processing-inventory/`, and a tracked inventory record. Reused the
  February native scan, checked original MVB/RTF hashes, reproduced all three
  index imports/grouping and current TOC entries, and verified February's runtime
  files and source-topic evidence. No new article text or media was prepared.
- Accounted for **3,099 topics, 2,103 contexts, 3,032 index entries, 1,080 distinct
  index targets, 2,462 reference occurrences, and 5,497 TOC entries**. All index
  targets resolve to native/exported aliases: 1,079 dated bodies and one navigation
  topic. All 41 suffixed references remain distinct. Nine dated candidates are
  unindexed, including already-prepared KEYBOARD LOCK; no numeric reference was
  invented from a page label.
- Built **1,088 article-candidate jobs across 72 months**: six already prepared,
  **1,074 ready for runner validation**, and **eight blocked on ownership**. Ready
  is a metadata state, not a claim of successful extraction or complete boundaries.
  The eight blockers preserve three substantial unaliased topics following bodies
  and five possible introductions without the expected direct link. Their content
  is not discarded or merged solely from adjacency.
- Classified the other sources as 883 linked introduction candidates, 993
  formatting-only separators, 114 linked auxiliary topics, three application
  resource topics, and ten navigation topics. Retained all aliases, incoming and
  outgoing links, native locations, and RTF spans/hashes. All 31 context/header
  differences (eleven dated bodies) lie inside the corresponding ordered native
  topic intervals; association evidence is recorded without treating those offsets
  as article-header addresses. Actual recovery boundaries remain a runner check.
- Preserved the six prepared identities, TOC links, exact source spans, extraction
  status, and pending physical comparison. Conservative new TOC matching requires
  exact titles, explicit issues, and observed pages: 66 entries matched, 185 need
  review, 2,780 have no exact-title match, 1,909 are outside observed CD1 months,
  and 557 are sections. Unmatched TOC metadata does not block body preparation.
- Froze a **nine-candidate validation sample spanning 1988–1993**, including
  unindexed/suffixed references, additional fonts, long code-bearing topics,
  bitmap/vector variety, interior context offsets, and a supplement without a
  numeric page label. Selection uses lexical hints only; complete RTF/semantic
  inspection is still required in the shared pipeline.
- Documented the versioned batch input contract and added a standalone inventory
  reader. It checks hashes, unique ownership, complete source populations, job
  states, context intervals, links, and TOC/job relationships after relocation.
  Staging validates before replacement; failed validation preserves the previous
  inventory. Normal builds must reproduce the reviewed record.
- Updated PLAN-CD1 and current guidance: **13a complete; 13b, the shared extraction
  and packaging runner, is next**. Full-disc processing follows 13c validation.
  Historical extraction records and packages remain unchanged; physical review,
  deferred repairs, backup/restore, CD2/CD3, access/publication, and UI remain
  separate. The owner's PRD-reading-room edits remain untouched.
- Validation: **179 tests passed**, including twelve new inventory checks covering
  complete populations, unindexed/suffixed identities, context bounds, explicit
  page matching, retained ownership blockers, February evidence, fixed sample,
  rejection of missing/duplicate/falsely-ready jobs, relocation, and failed staging.
  The initial restricted run blocked two localhost HTTP tests and changed Inkscape
  diagnostics used by a historical reproducibility assertion; an authorized
  unrestricted `make check` passed the full suite without source/record changes.
  Normal inventory rebuild and standalone verification pass, as do documentation
  links, metadata totals, private-output exclusions, readiness JSON, and whitespace.

### 2026-09-20 — Step 13b: shared CD1 batch runner and February regression

- Implemented one article/issue/whole-disc runner with seven recorded stages:
  association, RTF inventory, recovery, semantic mapping, media, Markdown, and
  package assembly. `make batch-cd1 BATCH_ARGS="--issue 1988-02"` prepares the
  February baseline; article selectors accept source references and stable IDs.
  Actual-source work in this checkpoint covered only February's six articles.
- Rechecked queue inputs and original MVB/RTF/probe hashes; preserved raw selected
  topic evidence and native/context/TOC links. Added scoped inherited formatting
  snapshots across RTF pages, including group restoration and opaque binary data.
  Unsupported inherited/visible controls, unknown codecs, undecoded spans and
  unresolved external content ownership cannot silently become successful text.
- Exported **168 source-bound exceptional block decisions** from the six reviewed
  maps into metadata-only profiles. Ordinary paragraph/spacing blocks use shared
  rules; font policies preserve February's different Fixedsys requirements.
  Recovery reads the original RTF again, retaining byte accounting, paragraphs,
  runs, formatting, objects and source spans. Unreviewed generic semantics remain
  explicit; broader font/structure evidence belongs to the frozen 13c sample.
- Added immutable stage generations, staged validation, atomic successful-output
  publication, compatible-cache checks, corruption quarantine, retained failure
  evidence, and per-article failure isolation. Fingerprints include source/config,
  upstream output hashes, schema/profile/code, runtime/converter versions and
  installed font-file hashes. Media checkpoints are shared; reviewed derivatives
  and known deferred cases are reused without retrying broken WMFs.
- Composed the February issue from independent article packages. **All six article
  JSON documents and all twelve Markdown previews match the baseline byte for
  byte; media records and accepted assets are unchanged.** The resulting v1
  package contains **56 runtime files, 6 articles, 12 sections, 677 blocks, 2,821
  paragraphs, 38 media records, 34 available assets, and 40 occurrences**. Four
  WMFs remain deferred. Existing coverage, the graphics decoding ambiguity, and
  Gary Kildall bibliographic context remain in private provenance. Combined
  catalog/media/manifest ordering reflects independent composition; source order
  and historical artifacts remain unchanged.
- Recorded the validated output in `data/catalog/batch-runs/cd1-february.json`.
  A second full February run verified and reused **all 83 stage calls** from cache.
  All 58 recorded issue-stage files (runtime, provenance and checkpoint) pass
  checksum verification. Publisher text/media/intermediates remain ignored under
  private/build paths; only tools, tests, metadata and documentation are tracked.
- Added **15 tests**, including actual-source interruption after one recovered
  topic, retained partial evidence, successful resume, isolated decoder failure
  followed by a successful article, independent issue composition, exact baseline
  regression, source-bound decision drift, unknown fonts/controls, binary/group
  inheritance, stale/corrupt caches, failed staging and symlink rejection.
  **194 tests passed** in the unrestricted full suite. The restricted attempt hit
  the previously observed two localhost socket restrictions and one historical
  Inkscape-diagnostics mismatch; unrestricted verification passed without changing
  historical records. The final runner-specific suite also passes (15 tests), as
  do profile reproduction, documentation links, private-output exclusions and
  `git diff --check`.
- Updated PLAN-CD1, current guidance and readiness metadata: **13b complete;
  13c is next**, using the already frozen nine candidates beyond February. Full
  CD1 extraction follows that checkpoint. Physical comparison, missing scans,
  deferred image repair, independent backup/restore, access/publication, CD2/CD3
  and reading-room UI remain separate. The owner's concurrent changes to
  `PRD-reading-room.md` were left untouched and excluded from this commit.

### 2026-09-20 — Step 13c: frozen sample, preservation audit and batch validation

- Ran the nine candidates frozen in 13a, together with all six February regression
  articles. The first sample-only attempt prepared **three of nine**; six stopped
  explicitly on missing font policies, an unsupported `fi` control, or auxiliary
  topic ownership. Its report remains in `build/cd1-sample-initial/`. The first
  expanded attempt prepared **14 of 15** and exposed an automatic heading rule
  assigning level two without a level-one parent. Retained that attempt report,
  fixed the shared rule, and added a regression test; no missing heading was
  invented to force the package to validate.
- Added source-bound shared policy: CP949 for inspected Fixedsys runs (including
  Korean comments), with February's reviewed policies preserved. Additional font
  26 in `9105358` and font 95 in `9304310` contain only spaces; their ASCII policies
  are bound to exact article-topic hashes. Unknown fonts still fail with encoded
  source evidence. Preserved first-line indentation, tab-stop positions, double
  underline, resets and inherited state in structured RTF recovery.
- Added conservative common structure rules for explicit titles/bylines, supported
  numbered headings, and contiguous Fixedsys passages. Preformatted candidates
  retain code whitespace, internal blank paragraphs and tabs; language and
  code/table/terminal interpretation remain unverified. Unclassified paragraphs
  and missing-parent heading cases remain explicit. No per-article preparation
  scripts or runtime schema changes were introduced.
- Inspected links to **two author biographies and one series navigation topic**.
  Recovered their **21 paragraphs** separately with raw RTF, source/run accounting,
  source links and dispositions. Verified all eight auxiliary media references;
  their rendering remains deferred. These topics are not merged into the article
  body or followed recursively into other articles. Other unreviewed linked
  content still requires an ownership decision.
- **All 15 articles now prepare across ten issues:** **8,110 paragraphs, 2,388
  blocks, 213 media occurrences and 200 distinct media records**. Nine new articles
  contribute 5,289 paragraphs. Preserved the unindexed native identity/source
  alias, both suffixed identities, interior context offsets and the supplement's
  null page number. February's article JSON/Markdown bytes, media records and
  accepted assets remain unchanged; its historical artifacts/13b record survive.
- Independently reconstructed **7,431 text runs from 992,844 original RTF bytes**,
  checking codec round trips and encoded hashes, complete contiguous topic byte
  accounting, paragraph projections, boundaries and identities. Audited auxiliary
  recovery separately. All **95 available bitmap resources** match decoded source
  pixels. Of the 200 article media records, **168 are available and 32 deferred**:
  February's four existing exceptions plus 28 math-library vectors whose Symbol
  font/glyphs are suspect after conversion. Kept diagnostics and source positions;
  no broken-image repair was attempted.
- Added `make validate-cd1-batch`. A fresh run in an empty temporary root reproduced
  **every recorded stage output hash**, including conversion diagnostics and
  preservation intermediates. Compatible resume reused **all 328 stage calls**.
  All **524 HTTP file fetches** beneath `/archive/cd1/sample/` and
  `/reader/data/magazines/cd1/` matched the composed package files. This verifies
  the current sample's source preparation and static loading, not print fidelity
  or universal support for all remaining disc constructs.
- Recorded the frozen selection, per-article/topic counts, source hashes, media
  dispositions/diagnostics, issue package locations and validation results in
  `data/catalog/batch-runs/cd1-validation-sample.json`. Full text, images, source
  spans and auxiliary recovery remain private under `build/`; tracked material
  contains tools, tests, policy/validation metadata and documentation.
- **202 tests pass**, including eight new checks covering formatting/reset rules,
  fixed-pitch preservation, heading-parent constraints, independent run-byte
  reconstruction, ledger gaps, frozen identities, auxiliary accounting and all
  retained issue/media artifacts. Existing actual-source interruption/resume,
  failure isolation and February regressions pass. The finite validation command,
  full suite, tracked/private report comparison, local documentation links and
  whitespace checks all pass. Validation ran with the converter and localhost
  access required by these checks.
- Updated PLAN-CD1 and current guidance: **13c complete; 13d, the first full CD1
  pass, is next**. Every remaining candidate will receive a prepared, blocked or
  failed outcome with evidence. Semantic/physical review, missing scans, deferred
  image repair, independent backup/restore, access/publication, CD2/CD3 and UI remain
  separate. The owner's concurrent `PRD-reading-room.md` edits remain untouched
  and are excluded from this commit.

### 2026-09-20 — Step 13d started: durable full-queue execution

- Started all 1,088 candidates across 72 issues using the exact extraction identity
  validated in 13c. The new outer driver records its own code hash separately,
  checks the sample gate, and leaves compatible extraction/media caches reusable.
- Added durable per-job outcomes, source evidence, successful-stage references,
  copied failure-stage evidence, retry arguments, progress totals, and issue
  checkpoints. Resume verifies completed records and keeps original first-pass
  failures rather than automatically retrying them. Issues without successful
  articles can receive valid metadata-only TOC packages.
- The execution process is live; final counts, full source/TOC/media reconciliation,
  all-package verification and the final commit remain pending. Original media,
  historical records and the owner's PRD edits are unchanged. No content is
  published and no broken images are repaired.
- Added the coverage/report builder and targeted tests for explicit unavailable
  states, omission/duplication rejection, TOC-link consistency, retained failure
  evidence and metadata-only issue packages. Seven targeted checks pass; the
  full-pass artifact test waits for the completed run. Full-suite validation and
  the requirement-by-requirement completion audit follow execution.

### 2026-09-20 — Step 13d completed: first complete CD1 pass and reconciliation

- Executed the complete frozen queue, issue by issue, using the unchanged 13c
  extraction identity: **1,088 candidates in 72 issues**. Outcomes are **four
  prepared**, **533 prepared with review exceptions**, **543 failed**, and **eight
  blocked**. No candidate is silently unattempted, and failed/blocked cases are
  never counted as extracted. All 15 prior sample articles reuse compatible stages.
- Validated **537 standalone article packages and all 72 combined issue packages**,
  including exact article populations and unchanged standalone content. The
  packages contain **179,356 paragraphs and 96,399 blocks**. Independently checked
  **30,038,307 original RTF bytes and 167,611 text runs** across 915 article topics;
  audited the three recovered auxiliary topics separately.
- Reconciled **3,099 native topics, 2,103 contexts, 1,080 index references, 2,462
  index occurrences, 3,032 index rows and all 5,497 TOC entries**. Of 66 confirmed
  TOC metadata matches, 51 now link to prepared articles and 15 remain unavailable.
  Another 486 prepared articles retain source identities without guessed TOC
  links. Seven of nine unindexed candidates prepare; two fail. All eight
  unattributed topics retain source evidence and explicit unresolved ownership.
- Verified every one of **6,165 referenced source media resources**. Runtime
  disposition is **2,174 available, 393 deferred and 3,598 not packaged**. All
  **1,479 available bitmap derivatives** preserve decoded source pixels. Retained
  vector diagnostics and original resources without attempting image repair.
- Retained source-job records for all candidates and **2,168 copied failure
  evidence files** for all 543 failures. The consolidated retry queue includes
  all 551 failed/blocked candidates. Failure classes are 470 unreviewed linked
  content, 45 font/decoding policies, 20 unsupported RTF constructs, six inherited
  formatting cases, one unterminated paragraph and the final article's unmatched
  closing brace. Eight queue blockers concern source-topic ownership.
- Completed a real full resume: all 1,088 outcomes and 72 issue checkpoints
  reproduce the original 4,416-output execution manifest byte for byte, SHA-256
  `1c2cca1566ebaefd952eac7a878c148bf65e796ff60942ffd01429a15ec23907`.
  Known failures remain stable first-pass outcomes rather than being retried by
  resume. Earlier preparation records, original sources and schema v1 remain intact.
- Added `make run-cd1-full-pass`, `make report-cd1-full-pass`, the tracked
  `data/catalog/batch-runs/cd1-full-pass.json` summary and 11 private coverage
  tables. Reporting validates every source/package/evidence population and
  compares newly generated coverage bytes with cached output. Tools and metadata
  are tracked; article text, images, previews and detailed recovery stay private.
- Repeated the complete source/package/media audit independently. Both runs
  produced identical counts, issue records and byte hashes for all 11 coverage
  tables. The final reporter identity and every coverage output hash verify;
  the execution manifest remains unchanged. The second audit includes the
  strengthened freshly-generated-versus-cached coverage check.
- **211 tests pass**, including nine first-pass checks and the existing actual-source
  interruption/resume, failure containment, February regression and static loading
  tests. Local documentation links, metadata JSON and whitespace checks pass.
- Updated PLAN-CD1, README, preservation readiness and current checkpoint guidance:
  **13a–13d are complete**. Subsequent bounded work should begin with linked-content
  ownership and explicit TOC review; recorded first-pass failures remain history.
  This does not establish complete printed coverage. Physical comparison, scans,
  deferred image repair, independent backup/restore, access/publication, CD2/CD3
  and reading-room UI remain separate. The owner's PRD edits are unchanged and
  excluded from the commit.

### 2026-09-20 — Step 14a started: linked auxiliary recovery and bounded retry validation

- Audited all 470 first-pass linked-content failures: their 587 blocking links
  target exactly 111 unowned auxiliary topics, including 31 leaf topics and 80
  topics with outgoing links. All 308 outgoing links remain source references.
- Added a separate auxiliary audit/policy and an extension of the existing runner
  with its own identity and output root. Original root-level pipeline code, shared
  policy and first-pass packages remain unchanged. Two unsupported auxiliary
  formatting cases retain raw RTF and state evidence.
- Fixed the six-article sample before execution: `9308449`, `9103252`, `9010234`,
  `9201335`, `9008224`, and `9004200`. These cover leaf, series, mixed, shared and
  both deferred auxiliary cases. PLAN-CD1 now distinguishes this validation step
  from 14b's remaining 464 retries and combined availability reconciliation.

### 2026-09-20 — Step 14a completed: auxiliary policy and six successful retries

- Accounted for every one of the 470 association failures, 587 blocking links and
  111 auxiliary destinations. The source-bound policy requires an unowned,
  undated auxiliary with a resolved native context, an alias and consistent
  incoming links. Other/ambiguous destinations remain blocked. Auxiliary links
  stay separate from article bodies; no recursive article import is performed.
- Recovered **109 auxiliary topics**, comprising **774 paragraphs, 85,274 source
  RTF bytes and 1,176 text runs**, with independent byte accounting and codec
  round-trip verification. Topics 18 and 19 remain deferred with exact raw RTF,
  native metadata and inherited-formatting state. Preserved all 308 outgoing links
  and verified 28 distinct media resources in recovered auxiliaries; their
  rendering remains deferred.
- All **six fixed article retries prepare with review exceptions**: **791
  paragraphs, 284 blocks, 128,520 audited RTF bytes and 718 text runs** across ten
  article topics. Auxiliary paragraphs are not merged into article bodies, and
  auxiliary recovery matches the separate audit, including both deferred cases.
  All ten available bitmap resources preserve original decoded pixels.
- Validated six standalone and six partial sample issue packages. These add six
  prepared articles beyond the historical 537. Sample issue packages do not
  replace the complete first-pass handoffs. First-pass outcomes and all original
  sources remain unchanged; article/auxiliary semantic and physical review remain
  pending. No publisher content is committed or published, and no media is repaired.
- Added `make review-cd1-associations` and `make retry-cd1-association-sample`, with
  separate tracked audit/sample summaries and private source/package/checkpoint
  artifacts. Both normal commands reproduce their records exactly. The extension
  fingerprints its reviewed policy, implementation and checkpoint helper, and
  refuses output inside the original first-pass root. A fresh dependency-identified
  rebuild reproduces **all 57 article runtime files** byte for byte; final resume
  and the six focused regression/artifact checks pass.
- **217 full-suite tests pass**, covering existing source/package/HTTP regressions
  and six new ownership, source-integrity, deferred-recovery, output-isolation and
  actual-artifact checks. Documentation links, JSON metadata, original pipeline
  preservation and whitespace checks also pass.
- PLAN-CD1 now records **14a complete; 14b next**: retry the remaining 464 members
  of this exception class, retain any newly exposed decoder/formatting failures,
  carry the six sample results forward, and reconcile combined packages/current
  availability without rewriting 13d history. Other exception classes and TOC
  review remain separate bounded work. The owner's `PRD-reading-room.md` changes
  and new `PRD-local-web.md` remain outside this commit.

### 2026-09-20 — Step 14b started: full association retry and combined issue pass

- Started all 464 remaining association candidates using the unchanged 14a
  pipeline/policy. Six verified sample outcomes carry forward from their existing
  checkpoints. Each new attempt records source/stage evidence and a durable
  outcome; resume retains completed failures instead of repeatedly retrying them.
- Compose each current issue from verified first-pass successes plus verified
  association-retry successes, rejecting duplicate identities or conflicting
  shared media. New combined packages live separately from historical handoffs.
- The pass is in progress. Newly exposed decoder/font/formatting failures remain
  explicit; they do not stop unrelated articles. Final gains, complete coverage
  reconciliation, repeatability checks and the completion commit follow execution.

- Execution completed: **401 new preparations and 63 failures** from 464 new
  attempts, plus six carried sample successes. All 72 combined issue checkpoints
  validate, with 944 prepared articles in total. New failures comprise 41 decoding/
  font cases, 15 unsupported RTF cases and seven inherited-formatting cases; all
  retain diagnostics (182 copied failure-evidence files). Complete resume and
  consolidated coverage verification remain in progress.
- Complete resume verified all 470 outcomes and 72 combined issue checkpoints.
  The 1,652-file execution manifest reproduces byte for byte (SHA-256
  `6b8778e606b08503023e672c5b33d3d9c97bbb27250db4aba95a5a7d01c427b4`).
  The consolidated source/package/media audit is running separately.
- The complete audit passed and produced the separate tracked 14b summary plus
  12 private coverage tables. All 944 standalone articles and 72 combined issue
  packages validate; article JSON, Markdown previews and media bytes are preserved.
  Current article accounting totals 359,284 paragraphs, 202,527 blocks, 61,491,911
  RTF bytes and 330,177 text runs. All 3,171 available bitmap derivatives preserve
  source pixels. Independent report reproduction and full regressions are running.

### 2026-09-20 — Step 14b completed: all association retries and current CD1 handoff

- All **470 original association failures** have subsequent outcomes: six carried
  sample successes plus **401 new preparations and 63 new failures**. The latter
  are 41 font/decoding cases, 15 unsupported RTF constructs and seven inherited-
  formatting cases, with 182 copied failure-evidence files. No association check
  fails under the reviewed policy; unsupported later stages remain explicit.
- All **72 current issue packages validate**, combining 537 first-pass successes
  with 407 successful association retries. Current availability is **944 articles**
  (four prepared and 940 prepared with review exceptions), **136 failures and
  eight blockers**. Duplicate articles, changed standalone content and conflicting
  shared media are rejected. Historical 13d/14a outcomes and packages remain intact.
- The separate current report accounts for all 3,099 topics, 2,103 contexts,
  1,080 index references, 2,462 occurrences, 3,032 index rows, 5,497 TOC rows and
  6,165 media resources. It retains before/after retry history and qualified evidence
  paths. New failures require bounded auxiliary-aware follow-up in a new output
  root; historical generic retry commands are identified as historical evidence.
- Current article source accounting covers **359,284 paragraphs, 202,527 blocks,
  61,491,911 RTF bytes and 330,177 text runs**. Every new successful source run and
  auxiliary disposition is checked; the unchanged 537 first-pass source audits
  carry forward with verified hashes. All combined article JSON, Markdown previews
  and available media preserve standalone bytes.
- Media availability is **4,312 available, 771 deferred and 1,082 not packaged**.
  All **3,171 available bitmaps** preserve source dimensions and decoded RGBA pixels.
  Deferred images remain recorded for later repair. Only 62 TOC entries currently
  link to available text; 882 prepared articles lack reviewed TOC links and remain
  available under native identities. TOC matching does not invent new body coverage.
- Complete resume reproduces the 1,652-file execution manifest exactly. A second
  independent source/package/media audit reproduces the tracked summary and all
  **12 private coverage tables** byte for byte. **223 regression tests pass**,
  including six new merge/reconciliation/artifact tests and existing historical,
  source, interruption/resume, failure-isolation and static-loading checks.
- PLAN-CD1 marks **14b done**; current README, handoff guidance and preservation
  readiness point to the completed report. The next bounded extraction class is
  86 font/decoding failures; TOC matching remains separate metadata work. Physical
  comparison, scans, image repair, backup/restore, CD2/CD3, publication/access and
  reading-room UI remain separate. Original pipeline/policy/schema and historical
  tracked records are unchanged. The owner's two PRD files are excluded.

### 2026-09-20 — Step 15a started: font failure audit and fixed ASCII-only sample

- Auditing all 86 retained font/decoding failures against every associated source
  topic, including topics not reached before the historical first failure.
- Freeze six representative retries before execution: `8803110`, `8804096`,
  `8910268`, `9012137`, `9106274`, and `9205208`. Review only ordinary-font ASCII
  mappings tied to exact source topics; non-ASCII, symbol glyphs and malformed
  byte sequences remain deferred. Original decoder/policy/history stay unchanged.
- Audit completed: 163 full source topics versus 150 historically recovered,
  with 4,682 undecoded runs explicitly classified. 33 candidates qualify for the
  narrow ASCII policy; 53 remain deferred. Historical recovery prefixes reproduce
  exactly; every undecoded run is independently reconstructed from source bytes.
- All six fixed samples prepare in separate standalone and partial issue packages.
  Source accounting covers 2,927 paragraphs, 1,839 blocks, 548,953 RTF bytes and
  3,488 text runs. All 35 available bitmaps preserve source pixels; six WMFs stay
  deferred. Normal audit/sample commands reproduce their records, and a fresh
  isolated rebuild preserves all 84 article runtime files byte for byte. Full
  regression checks are running; broader 27-candidate execution is deferred to 15b.

### 2026-09-20 — Step 15a completed: source-bound ASCII policy and six successful retries

- Audited **all 86 font/decoding failures** across **163 source topics**, including
  13 topics beyond the historical 150-topic recovery prefixes. Historical prefixes
  reproduce exactly. Every source byte and undecoded run retains evidence.
- Classified **4,682 unsupported runs**: 3,667 reviewed ordinary-font ASCII runs,
  813 unreviewed-font/symbol runs, 184 existing codec failures and 18 non-ASCII/
  control-byte runs in additional ordinary fonts. **33 candidates** contain only
  reviewed ASCII failures; **53 remain deferred**. Mixed articles are not declared
  ready merely because some of their runs can be decoded.
- Added a separate audit and runner extension. ASCII mappings for six explicitly
  reviewed ordinary font declarations are tied to exact source-topic records and
  hashes. Symbol fonts, non-ASCII bytes, control characters and existing codec
  failures remain unsupported. No fallback, replacement text or global mapping
  change is introduced. The unchanged source decoder and schema remain in use.
- All **six fixed retries prepare with review exceptions**, validating six
  standalone and six partial sample issue packages. Independent checks cover
  **2,927 paragraphs, 1,839 blocks, 548,953 RTF bytes and 3,488 text runs**, with
  50 object occurrences. Only reviewed unsupported-to-ASCII runs and their derived
  paragraph/issue fields change; existing text, formatting, spans and accounting
  remain exact. Auxiliary recovery retains the reviewed 14a dispositions/text.
- All **35 available bitmaps preserve source pixels**; six WMFs in `8910268`
  remain deferred with diagnostics. Existing semantic and physical-review limits
  remain explicit. The six samples add standalone content; 14b's 72 combined
  packages and its historical 944-article coverage record remain unchanged.
- Normal audit and sample reruns reproduce both tracked summaries exactly. A
  fresh isolated rebuild reproduces **all 84 article runtime files byte for byte**.
  **230 regression tests pass**, including seven new font-policy/artifact checks
  and existing source, history, schema, preservation, resume and static-loading
  regressions. Local documentation links, catalog JSON and whitespace validate.
- PLAN-CD1 marks **15a done; 15b next**: process the remaining 27 eligible
  candidates, carry the six successes forward, and audit combined availability.
  The 53 other font cases need separate bounded investigations. Full text, images
  and per-run diagnostics remain private; original pipeline/policy/schema and
  historical records are unchanged. The owner's PRD edits are excluded.

### 2026-09-20 — Step 15b started: remaining ASCII retries and combined handoff

- Process the remaining 27 eligible candidates under the unchanged 15a policy;
  carry forward six sample outcomes and preserve the other 53 deferred font cases.
- Compose all 72 current issue packages from verified 14b handoffs plus successful
  font retries. Preserve durable outcomes and any newly exposed later-stage failures.
  Audit exact content/source/media preservation and current coverage before closeout.
- Execution completed: **all 27 new attempts prepare with review exceptions**,
  plus six carried 15a successes. All 72 issue checkpoints prepare, containing
  **977 articles**. The current exception population is 103 failures and eight
  unchanged blockers; no new article failure occurred. The 159-file execution
  manifest is preserved for exact resume comparison (SHA-256
  `04375a76b766e4c3ebb76f1b04210d493788a78d9a12c7a2bb1074f033e64273`).
  Consolidated fidelity/coverage verification is in progress.
- The complete source/package/media audit passed. All 72 historical and 72 current
  issue packages validate; existing article JSON, previews and available media
  retain exact bytes. All 33 font-success recoveries match the audited source with
  only approved ASCII substitutions. Historical source audits carry forward under
  verified hashes and the unchanged pipeline; the new coverage record has 13 tables.
- Current source accounting totals **380,996 paragraphs, 213,319 blocks,
  64,394,136 RTF bytes and 353,753 text runs**. All 3,330 available bitmaps preserve
  decoded pixels; media counts are 4,526 available, 811 deferred and 828 not packaged.
  Resume verification and full regressions are running before the repeat audit.
- Complete resume verifies all 33 outcomes and 72 issue checkpoints, reproducing
  the exact 159-file execution manifest. **236 full-suite tests pass**, including
  six new scope/merge/preservation/artifact checks and all historical/source/static
  loading regressions. The second complete coverage audit is running to compare
  every regenerated table and the tracked summary with the recorded results.

### 2026-09-20 — Step 15b completed: all eligible ASCII retries and current CD1 handoff

- All **27 new retries prepare with review exceptions**, carrying six verified
  15a successes forward. All **33 eligible font candidates** now have successful
  subsequent outcomes. The other 53 font/decoding cases remain deferred; no new
  article failure occurred. Original decoder, policy, schema and 13d/14a/14b/15a
  records and packages remain unchanged.
- All **72 current combined issue packages validate**, containing **977 articles**
  (four prepared and 973 prepared with review exceptions). Current exceptions are
  **103 failures and eight blockers**: 53 font/decoding cases, 35 unsupported RTF
  constructs, 13 inherited-formatting cases, one unterminated paragraph, one
  document-envelope case, and eight source-topic ownership blockers.
- The audit validates all 72 historical and 72 current handoffs plus every successful
  font standalone package. Existing article JSON, previews and available media
  preserve exact bytes; all 33 recoveries permit only the reviewed ASCII changes.
  New source runs and auxiliary recovery are independently checked. The unchanged
  944 historical source audits carry forward under verified hashes; intermediate
  historical stage audits remain historical evidence rather than claimed fresh work.
- Current accounting covers **380,996 paragraphs, 213,319 blocks, 64,394,136 RTF
  bytes and 353,753 text runs**. The font successes add 21,712 paragraphs beyond
  14b. All 6,165 referenced media are accounted for: **4,526 available, 811 deferred
  and 828 not packaged**. All **3,330 available bitmaps** preserve source pixels.
  Broken images remain recorded for later repair.
- The **13 private coverage tables** reconcile every native topic, context, index
  occurrence/reference, TOC row and candidate. They preserve the 470-entry historical
  association retry table separately from the 33 font outcomes. **64 TOC entries**
  link to available content; **913 prepared articles** still need reviewed TOC links
  and remain available through native identities. No printed coverage is invented.
- Complete resume reproduces the **159-file execution manifest** byte for byte.
  A second complete source/package/media audit reproduces all **13 tables and the
  tracked summary exactly**. **236 regression tests pass**, including six new
  retry-scope/merge/preservation/artifact checks and all existing source, history,
  decoding, preservation, failure-isolation, resume and static-loading regressions.
- PLAN-CD1 marks **15b done**. The next bounded extraction checkpoint should review
  one remaining font/decoding subtype from the 15a evidence; TOC matching remains
  separate metadata work. Physical review, scans, media repair, backup/restore,
  CD2/CD3, reading-room UI and publication/access remain separate scopes. Full text
  and detailed diagnostics remain private. Documentation links, catalog JSON and
  whitespace validate; the owner's two PRD files are excluded from this commit.

### 2026-09-20 — Step 16a started: five ordinary-font non-ASCII cases

- Review the five source associations left by 15a with non-ASCII bytes in Courier
  New, Helv and MS Sans Serif: `8905226`, `9201260`, `9202208`, `9203182`, `9207134`.
  The 18 non-ASCII runs contain Korean prose/captions/code comments or contiguous
  box-drawing rows. CP949 and EUC-KR interpretations agree and round-trip exactly;
  surrounding headings, listings and figure positions support those readings.
- Bind the additional mappings to exact source topics; independently recheck all
  ten topics against the original recovery. Validate four fixed sample articles
  spanning each font and both Korean/box-drawing concerns, leaving `9207134` for
  the subsequent pass. Preserve the 977-article combined handoff and all history.
- Full text and competing-decoding/context evidence stay private. No global
  decoding, semantic, schema or media-repair change is included.
- Audit and sample execution passed: all ten topics reproduce the old recovery;
  3,425 previously unsupported runs (18 non-ASCII) recover under the reviewed
  source-bound policy. All four sample articles prepare with review exceptions.
  They preserve 6,181 paragraphs, 4,654 blocks, 401,251 RTF bytes, 5,708 text runs
  and 106 object occurrences. All 40 available bitmap resources preserve pixels;
  62 deferred media references remain recorded.
- Normal audit/sample reruns reproduce both summaries. An isolated fresh rebuild
  reproduces all 72 article runtime files byte for byte, with identical source
  checks and outcomes. All seven new tests pass against completed artifacts.
  Full historical/source/schema/static-loading regressions are running.

### 2026-09-20 — Step 16a completed: ordinary-font non-ASCII policy and four samples

- All five reviewed associations support the exact-source CP949 policy. Their ten
  topics reproduce the original 15a recovery, with only the reviewed replacements
  in 3,425 unsupported runs (3,407 ASCII and 18 non-ASCII). Strict CP949 and EUC-KR
  byte reproduction, contextual review and independent RTF span reconstruction
  support the decisions; private evidence preserves alternatives and neighboring
  paragraphs. No global font mapping or original decoding code changes.
- All four fixed samples prepare with review exceptions under unchanged schema v1.
  Four standalone and four partial sample issue packages validate, preserving
  **6,181 paragraphs, 4,654 blocks, 401,251 RTF bytes, 5,708 text runs and 106
  object occurrences**. Existing text, formatting, metadata, source accounting,
  article boundaries, object positions and auxiliary decisions remain exact.
- All 106 media references have dispositions: **44 available and 62 deferred**.
  All **40 available bitmap resources** preserve source pixels. Failed conversions
  retain their diagnostics, and semantic/physical review remains explicit.
- Normal audit/sample reruns reproduce both tracked summaries exactly. A fresh
  isolated rebuild reproduces **all 72 article runtime files byte for byte** and
  identical source checks/outcomes. **243 regression tests pass without skips**,
  including seven new policy/artifact checks and all historical source, package,
  schema, Markdown, resume and static-loading regressions. Catalog JSON, report
  links and whitespace validate.
- PLAN-CD1 marks **16a done; 16b next**. The current 15b combined handoff remains
  977 articles across 72 issues; four additional successes are standalone samples.
  `9207134` is source-audited but awaits packaging. Step 16b processes that remaining
  case, carries the four samples and reconciles combined coverage. The other 48
  font cases and TOC matching remain separate work. Historical records are preserved,
  all full text/context evidence remains private, and the owner's PRD edits are
  excluded from this commit.

### 2026-09-20 — Step 16b started: ordinary-font retry and combined handoff

- Process the remaining reviewed candidate `9207134` with the unchanged 16a
  source-bound policy, carrying its four verified sample outcomes forward.
- Compose current issue packages from the 15b handoffs plus successful retries;
  preserve historical records and all existing article, preview and media bytes.
  Audit source fidelity, current coverage, resume and repeated report generation
  before counting the five outcomes in combined availability.
- `9207134` prepares with review exceptions, and all four 16a samples carry
  forward successfully. All five reviewed candidates now have successful outcomes;
  final issue composition, coverage/source auditing and reproducibility checks
  remain in progress before the combined total is updated.
- Execution completed with all **72 combined packages prepared**, containing
  **982 articles**. The five outcomes comprise four carried 16a successes and one
  new 16b success. The 79-file execution manifest has SHA-256
  `59f51ba083ad162deb631e6a52700ba2fa69a518f5547f58e3d0d83e57c67af0`.
  Complete resume verification is running before the consolidated audit.
- Complete resume verifies all five outcomes and all 72 issue checkpoints,
  reproducing the exact **79-file execution manifest** byte for byte. The
  consolidated source, package, media and coverage audit is now running.
- The complete source/package/media audit passes: **982 articles across 72 issues**,
  **98 failures and eight blockers**. All five new recoveries match the exact
  reviewed substitutions; prior article/preview/media payloads retain their bytes.
  Current accounting covers 387,726 paragraphs, 218,163 blocks, 64,893,349 RTF bytes
  and 359,954 text runs. All 3,366 available bitmaps preserve source pixels.
- The 14 coverage tables preserve separate five-entry ordinary-font, 33-entry
  ASCII-font and 470-entry association histories. Media counts are 4,562 available,
  873 deferred and 730 not packaged. There are 918 prepared articles awaiting
  reviewed TOC links; the 64 linked available TOC entries remain unchanged.
  Full regressions and a second complete audit are running before closeout.
- The second complete source/package/media audit reproduces all **14 private
  coverage tables and the tracked summary exactly**. Execution manifest bytes
  remain unchanged after resume and both audits. Historical/font regressions
  have passed so far; the full suite is finishing before the checkpoint commit.

### 2026-09-20 — Step 16b completed: ordinary-font retries and combined CD1 coverage

- The remaining candidate `9207134` prepares with review exceptions; all four
  verified 16a samples carry forward. All **five reviewed candidates** now have
  successful subsequent outcomes. All **72 current combined packages validate**
  with **982 articles** (four prepared and 978 prepared with review exceptions).
- **98 failures and eight blockers** remain: 48 font/decoding cases, 35 unsupported
  RTF constructs, 13 inherited-formatting cases, one unterminated paragraph, one
  document-envelope case and eight source-topic ownership blockers. No new failure
  occurred. Original decoder, policy, schema and historical records remain unchanged.
- Both complete audits validate all 72 previous and all 72 current packages plus
  the five successful standalones. Existing article JSON, Markdown previews and
  available media retain exact bytes. The five recoveries match only the reviewed
  source substitutions; new text runs, topic accounting and auxiliaries are checked
  independently. The 977 historical source audits carry forward under verified
  hashes, rather than being represented as newly decoded content.
- Current accounting covers **387,726 paragraphs, 218,163 blocks, 64,893,349 RTF
  bytes and 359,954 text runs**. All 6,165 source media are accounted for:
  **4,562 available, 873 deferred and 730 not packaged**. All **3,366 available
  bitmap resources** preserve source pixels. Broken conversions remain deferred.
- The **14 coverage tables** reconcile all native/index/TOC populations and preserve
  separate histories for five ordinary-font, 33 ASCII-font and 470 association
  retries. Unretried exception instructions and font-review annotations survive.
  **64 TOC entries** link to available content; **918 prepared articles** still
  need reviewed TOC links and remain accessible through native identities.
- Complete resume reproduces the **79-file execution manifest** exactly; the second
  complete audit reproduces all **14 tables and the tracked summary byte for byte**.
  **248 regression tests pass without skips**, including five new scope/gate/source/
  history/artifact tests and all existing source, package, schema, Markdown, resume
  and static base-URL checks. Documentation links, catalog JSON and whitespace pass.
- PLAN-CD1 marks **16b done; 17a next**: review the seven remaining non-Symbol font
  candidates before selecting a supported source-bound policy and fixed sample.
  Four Symbol-font cases and 37 existing-codec failures remain separate groups.
  TOC matching, physical review, scans, image repair, backup/restore, CD2/CD3, UI and
  publication/access remain separate scopes. Full text and detailed evidence stay
  private, and the owner's two PRD files are excluded from this commit.

### 2026-09-20 — Step 17a started: seven non-Symbol font declarations

- Review all associated topics for `8910172`, `9010204`, `9107124`, `9108302`,
  `9304171`, `9306300` and `9309201`, preserving the 16b combined handoff.
- Initial byte/context inspection supports six candidates. `9309201` contains
  an ambiguous code-listing sequence: CP949 round-trips but consumes the ASCII
  `G` after byte `a4` as part of an extended Hangul character. Preserve competing
  interpretations and leave the entire article outside the accepted policy.
- Validate five fixed samples covering Tms Rmn spacing, two Fixedsys declarations,
  the vertical Korean-font parenthesis and Helvetica text. Keep the remaining
  supported Helvetica candidate for the subsequent pass, with source, packaging,
  pixel-preservation and isolated-rebuild checks before closeout.
- The complete audit reproduces all 14 original topic recoveries and independently
  checks 799 unsupported runs. Six candidates qualify for source-bound policies
  covering 703 runs, including 222 non-ASCII runs. The entire original recovery for
  `9309201` remains unchanged; all 96 unsupported runs stay outside the policy.
- All five sample articles prepare with review exceptions, preserving 2,159
  paragraphs, 1,350 blocks, 380,446 RTF bytes, 1,842 text runs and 67 object
  occurrences. All 56 available bitmap resources preserve pixels; nine distinct
  media remain deferred. Eight new policy/artifact tests pass. Full regressions,
  normal audit/sample reruns and an isolated fresh rebuild are running.
- Normal audit/sample reruns reproduce both tracked summaries exactly. An
  isolated rebuild reproduces **all 93 article runtime files byte for byte**,
  with identical source checks and outcomes. Full historical/source/package
  regressions are still running before checkpoint closeout.

### 2026-09-20 — Step 17a completed: font declarations and ambiguous-byte preservation

- All seven candidates and their 14 associated topics are audited against the
  original recovery. Six supported policies cover **703 unsupported runs**,
  including **222 non-ASCII runs**, from the 799 runs inspected. Each policy is
  bound to the exact source, article, topic associations and font declarations.
- `9309201` remains deferred: strict CP949 round-trips an ambiguous listing
  sequence but consumes an apparent ASCII `G` into extended Hangul. All **96
  unsupported runs** and the complete original recovery remain unchanged; no
  policy or runtime package is approved. Raw bytes, competing interpretations and
  context stay private, with independent byte accounting explicitly distinguished
  from decoded text. No guessed glyph or source repair is introduced.
- All **five fixed samples prepare with review exceptions**. Five standalone and
  five partial issue packages validate, preserving **2,159 paragraphs, 1,350
  blocks, 380,446 RTF bytes, 1,842 text runs and 67 object occurrences**. All
  **56 available bitmap resources** preserve source pixels; nine distinct media
  remain deferred. Formatting, source boundaries and auxiliary decisions survive.
- Normal audit/sample reruns reproduce both tracked summaries exactly. An isolated
  rebuild reproduces **all 93 article runtime files byte for byte**, with identical
  source checks and outcomes. **256 regression tests pass without skips**,
  including eight new policy/artifact tests. Documentation links, catalog JSON
  and whitespace checks pass.
- PLAN-CD1 marks **17a done; 17b next**: process the remaining supported candidate
  `9306300`, carry the five samples forward and reconcile combined packages against
  16b. Current combined coverage remains **982 articles across 72 issues, 98
  failures and eight blockers** until that integration is audited. Four Symbol
  cases, 37 existing-codec failures and the ambiguous article remain outside the
  supported retry scope.
- Original decoder, shared policies, schema and historical records remain
  unchanged. Full text, previews, media and detailed evidence stay private. TOC
  matching, physical review, scans, image repair, backup/restore, CD2/CD3, UI and
  publication/access remain separate work. The owner's two PRD files are excluded
  from this commit.

### 2026-09-20 — Step 17b started: supported declaration retries and combined coverage

- Process only `9306300` under the unchanged 17a policy and carry the five validated
  sample successes forward. Preserve the 16b combined handoff and all earlier
  source, policy and retry evidence.
- Reconcile all 72 combined issue packages, retain separate histories for the
  declaration, ordinary-font, ASCII-font and association passes, and explicitly
  carry the ambiguous `9309201` decision without approving a decoding policy.
- Complete source/media preservation, execution resume, repeated coverage audit
  and regression checks before updating availability and committing the checkpoint.
- Scope tests pass, including refusal to promote the ambiguous article or accept
  changed source associations/codecs. The combined pass has carried four 17a
  successes and prepared issue checkpoints through January 1992; execution and
  the remaining source/package audit continue before availability is updated.
- `9306300` prepares with review exceptions, and all five 17a samples carry
  forward successfully. All six supported candidates now have subsequent prepared
  outcomes. The remaining issue checkpoints, complete resume and coverage audit
  are pending before the new combined total is accepted.
- Execution completes with all 72 issue packages prepared and six successful
  retries (five carried, one new). The 80-file execution manifest has SHA-256
  `16cd2b493c2ce49488280c56b29fae7b9b9fe2709710b9f72aea0340d3e66003`.
  Complete resume verification is running before the consolidated audit.
- Complete resume verifies all six retry outcomes and all 72 issue checkpoints,
  reproducing the exact **80-file execution manifest byte for byte**. The complete
  source/package/media/coverage audit is now running.
- The complete source/package/media audit passes: **988 articles across 72
  issues**, with **92 failures and eight blockers** retained. All six recoveries
  match only the reviewed substitutions, and existing article/preview/media bytes
  remain exact. Current accounting covers **390,366 paragraphs, 219,994 blocks,
  65,353,264 RTF bytes and 362,186 text runs**.
- All 6,165 source media are accounted for: **4,617 available, 882 deferred and
  666 not packaged**. All **3,419 available bitmaps** preserve source pixels.
  Fifteen coverage tables preserve four separate retry histories and the explicit
  ambiguous-article decision. **64 TOC entries** link to content; **924 prepared
  articles** still lack reviewed TOC links. Full regressions and a second complete
  audit are running before closeout.
- The second complete audit reproduces all **15 private coverage tables and the
  tracked summary exactly**. The execution manifest remains byte-identical after
  resume and both audits. All six new 17b tests pass, including complete combined
  package preservation and all four retry histories. The remaining historical
  regression suite is still running before closeout.

### 2026-09-20 — Step 17b completed: declaration retries and combined CD1 coverage

- `9306300` prepares with review exceptions, and all five verified 17a samples
  carry forward. All **six supported declaration candidates** have successful
  subsequent outcomes. All **72 current combined packages validate with 988
  articles** (four prepared and 984 prepared with review exceptions).
- **92 failures and eight blockers** remain: 42 font/decoding cases, 35 unsupported
  RTF constructs, 13 inherited-formatting cases, one unterminated paragraph, one
  document-envelope case and eight source-topic ownership blockers. No new failure
  occurs. `9309201` remains deferred with its exact source evidence and no approved
  decoding policy; its explicit 17a decision is linked from the current exception.
- Both complete audits validate all 72 previous and all 72 current issue packages
  plus six successful standalones. Existing article JSON, Markdown previews and
  media retain exact bytes. The six recoveries match only the reviewed source
  substitutions; new text-run bytes, complete topic accounting and auxiliary
  content are independently checked. The 982 historical article source audits
  carry forward under verified hashes and are not presented as newly decoded.
- Current accounting covers **390,366 paragraphs, 219,994 blocks, 65,353,264 RTF
  bytes and 362,186 text runs**. The six successes add 2,640 paragraphs. All 6,165
  source media are accounted for: **4,617 available, 882 deferred and 666 not
  packaged**. All **3,419 available bitmap resources** preserve source pixels.
  Deferred conversions remain recorded for later resolution.
- The **15 private coverage tables** reconcile all native/index/TOC populations
  and preserve separate histories for six declaration, five ordinary-font,
  33 ASCII-font and 470 association retries. Other exception instructions and
  annotations survive. **64 TOC entries** link to content; **924 prepared
  articles** lack reviewed TOC links and remain available under native identities.
- Complete resume reproduces the **80-file execution manifest byte for byte**.
  The second complete audit reproduces all **15 coverage tables and the tracked
  summary exactly**. **262 regression tests pass without skips**, including six
  new scope/gate/deferral/history/package tests and all existing source, schema,
  Markdown, resume and static base-URL checks. Documentation links, catalog JSON
  and whitespace checks pass.
- PLAN-CD1 marks **17b done; 18a next**: review the four Symbol-font candidates
  (`9205400a`, `9205403`, `9208198`, `9210202`) and their 15 retained font-2 runs
  before selecting any glyph mapping or validation sample. The ambiguous article
  and 37 existing-codec failures remain separate investigations.
- Original decoder, shared policies, schema and historical records remain
  unchanged. Full text, previews, media and detailed evidence remain private.
  TOC matching, physical review, scans, image repair, backup/restore, CD2/CD3, UI
  and publication/access remain separate work. The owner's two PRD files are
  excluded from this commit.

### 2026-09-20 — Step 18a started: four Symbol-font cases

- Inspect all six associated topics and 15 unsupported font-2 runs while preserving
  the 17b combined handoff. Pin Unicode's published Adobe Symbol mapping, including
  its redistribution notice, and compare the actual declaration and source context.
- `9210202` contains only digits, commas and a semicolon whose mappings agree with
  ASCII. `9208198` contains directional arrows requiring a distinct reversible
  glyph decoder. `9205400a` and `9205403` have code-letter bytes that conflict with
  the Symbol declaration; retain both interpretations without repairing code.
- Validate the supported digit/punctuation sample under the unchanged decoder and
  schema. Keep the arrow implementation limitation separate from the two source
  ambiguities, with complete original byte/context evidence for each.
- The complete audit reproduces all six original recoveries and checks **15 runs,
  125 encoded bytes**. Only `9210202` receives a policy: four runs/nine bytes of
  invariant digits and punctuation. The other 11 runs retain original unsupported
  evidence, distinguished as two font/context conflicts and one decoder limitation.
- The sample prepares with review exceptions: **424 paragraphs, 424 blocks,
  90,389 RTF bytes, 380 text runs and three object occurrences**. All three bitmap
  resources preserve pixels; standalone and partial issue packages validate.
  Normal reruns, an isolated 10-file rebuild and full regressions are running.
- Normal audit/sample reruns reproduce both tracked records exactly. The isolated
  fresh rebuild reproduces **all 10 runtime files byte for byte**, with identical
  source checks and outcomes. Full historical/package regressions remain running.

### 2026-09-20 — Step 18a completed: Symbol decisions and invariant-punctuation sample

- All **four Symbol-font articles, six source topics, 15 unsupported runs and
  125 encoded bytes** are audited. Original recoveries reproduce exactly. The
  Unicode-hosted Adobe Symbol reference is pinned with its original notice and
  SHA-256 `deb78ca840a429311939b9d165890873f71fb23ef223ceeb144a6c6d641a7e52`.
  Reference applicability is explicitly distinguished from physical verification.
- A file-specific Git attribute preserves the pinned mapping's upstream comment
  whitespace and disables text normalization; project source checks remain active.
- `9210202` receives the sole source-bound policy: four runs/nine bytes containing
  only invariant digits 1/2/3, comma and semicolon. It prepares with review
  exceptions, preserving **424 paragraphs, 424 blocks, 90,389 RTF bytes, 380 text
  runs and three object occurrences**. Its standalone and partial issue packages
  validate, and all three available bitmap resources preserve source pixels.
- `9205400a` and `9205403` remain deferred because apparent programming text
  conflicts with the declared Symbol glyphs. No keyword, identifier or missing
  operator is repaired. `9208198` retains nine directional-arrow candidates and
  95 space bytes across eight runs; a reversible Symbol decoder is required.
  Space-mapping alternatives remain explicit. This implementation limitation is
  recorded separately from the two source ambiguities.
- All 11 deferred runs and complete original recoveries remain unchanged, with
  raw bytes, context and competing interpretations retained privately. Independent
  accounting identifies byte transport as `retained_bytes_not_decoded_text` and
  does not approve glyphs. Original decoder, shared policy, schema and history
  remain unchanged; no global font-2 mapping is introduced.
- Normal audit/sample reruns reproduce both tracked records exactly. An isolated
  fresh rebuild reproduces **all 10 runtime files byte for byte**, with identical
  source checks and outcomes. **269 regression tests pass without skips**,
  including seven new Symbol policy/reference/artifact tests. Documentation links,
  catalog JSON and whitespace checks pass.
- PLAN-CD1 marks **18a done; 18b next**: implement and validate isolated reversible
  arrow recovery for `9208198`, then plan a separate integration carrying this
  punctuation sample forward. Combined 17b coverage remains **988 articles across
  72 issues, 92 failures and eight blockers**. The two Symbol source conflicts,
  `9309201` and 37 existing-codec failures remain separate investigations.
- Full text, media and per-run evidence remain private. TOC matching, physical
  review, scans, image repair, backup/restore, CD2/CD3, UI and publication/access
  remain separate work. The owner's two PRD files are excluded from this commit.

### 2026-09-20 — Step 18b started: reversible Symbol arrows in 9208198

- Implement a separate source-bound glyph adapter for the eight reviewed runs:
  six right arrows, one up arrow, two left arrows and 95 literal source spaces.
  Map literal RTF byte 20 to U+0020 without changing spacing or reflowing text.
- Keep the frozen parser, historical pipeline and schema unchanged. A separate
  article pipeline invokes the adapter only for the exact reviewed job; auxiliary
  handling and subsequent structure/media/Markdown/package stages retain behavior.
- Name the new glyph encoding explicitly and preserve original encoded bytes.
  Independent checks reconstruct RTF spans and verify the pinned glyph mapping
  plus reverse bytes. Validate policy boundaries, full article preservation and
  an isolated rebuild before planning combined integration.

### 2026-09-20 — Step 18b sample verified; full regressions running

- `9208198` prepares with review exceptions: **1,696 paragraphs, 535 blocks,
  181,856 RTF bytes, 1,346 text runs and 24 object occurrences**. All eight Symbol
  runs preserve six right arrows, one up arrow, two left arrows and 95 spaces.
- Both article topics retain complete source accounting and formatting. All 15
  available bitmaps preserve source pixels; nine WMFs remain explicitly deferred.
  Both linked auxiliaries preserve their earlier separate recovery/dispositions.
- Corrected an initial draft assumption about source-span fields: associations
  store offset and length, so the adapter derives the end position. Its failed
  draft checkpoint remains private under the earlier implementation identity.
- Normal reruns reproduce the tracked sample record exactly. An isolated fresh
  rebuild reproduces **all 22 runtime files byte for byte**, with identical source
  checks and outcomes. All seven new tests pass, including the Markdown edge-space
  representation (`&#32;`) and exact source/policy rejection checks.
- Full regressions are running. Combined 17b coverage remains unchanged; 18c will
  integrate the two validated Symbol samples in a separately audited checkpoint.

### 2026-09-20 — Step 18b completed: reversible Symbol-arrow article

- The source-bound `cd1_symbol_arrows_v1` adapter prepares `9208198` with its
  **nine arrows and 95 literal spaces across eight runs / 104 encoded bytes**.
  It preserves original bytes, spans, hashes, font/paragraph formatting, object
  order and complete neighboring source text. It introduces no global font codec.
- Independent source checks reconstruct every text run from RTF, validate the
  pinned glyph reference and inverse bytes, and account for both complete topics.
  The article retains **1,696 paragraphs, 535 blocks, 181,856 RTF bytes, 1,346 text
  runs and 24 object occurrences**. All 15 available bitmaps preserve pixels;
  nine WMFs remain deferred. Both auxiliary recoveries retain prior dispositions.
- Standalone and partial August 1992 issue packages validate. Normal reruns
  reproduce the record; an isolated rebuild reproduces **all 22 runtime files
  byte for byte**, including Markdown with preserved edge-space entities.
- **276 regression tests pass without skips** (seven new tests), including all
  historical source/package/schema/Markdown/base-URL checks. Documentation links,
  catalog JSON and whitespace checks pass. The frozen stage comparison confirms
  only the exact-job gate, recorded glyph policy and article recovery call differ.
- PLAN-CD1 marks **18b done; 18c next**: carry both supported Symbol samples into
  combined issue packages, preserve earlier histories and audit all coverage.
  Current 17b coverage remains **988 prepared articles across 72 issues, 92 failures
  and eight blockers**. The two Symbol conflicts, `9309201` and 37 existing-codec
  failures remain separate investigations.
- The report is `docs/CD1-SYMBOL-ARROWS.md`; the tracked sample summary is
  `data/catalog/batch-runs/cd1-symbol-arrow-sample.json`. Full text, media and
  detailed evidence remain private. Shared decoder, schema, policies and earlier
  records remain unchanged. The owner's two PRD files are excluded from this commit.
- Final staged whitespace review removed one extra EOF blank line from the new
  pipeline. Its implementation-bound record was regenerated; all runtime hashes,
  source checks, outcomes and glyph-policy hash remain identical. No behavior or
  historical implementation changed.

### 2026-09-20 — Step 18c started: integrate both validated Symbol samples

- Carry `9210202` from 18a and `9208198` from 18b, verifying each distinct
  pipeline identity, source-bound checkpoint and complete runtime inventory.
  Do not re-extract other candidates or broaden either decoding policy.
- Preserve 17b's 988 prepared articles, all four earlier retry histories and all
  unresolved outcomes. Keep the two Symbol font/context conflicts explicit.
- Build isolated combined issue handoffs, then independently audit source runs,
  article/preview/media preservation, all original populations and coverage.
  Verify complete resume and repeat the coverage report before committing.

### 2026-09-20 — Step 18c execution and resume verified

- Carried both successful sample checkpoints under their distinct 18a/18b
  identities. All 72 combined issue handoffs are prepared in the isolated
  `build/cd1-symbol-pass/` root. Seventy unchanged handoffs copy prior content
  exactly; August and October 1992 merge only the two reviewed sample articles.
- Complete resume reproduces the **74-file execution manifest** exactly, SHA-256
  `6699c36150411a3c43b05b5be59885a4560e216210a53e7903d364a48e97b8ca`.
  Run identity: `2400eb4ff7a9d5be64e2229d0d0e785298b98b58395929f0f360729295e0a5b7`.
- New policy tests reject wrong pipelines, changed source associations, altered
  sample inventories, unrelated failures and attempted promotion of either Symbol
  conflict. The independent full coverage audit is running before coverage changes.

### 2026-09-21 — Step 18c coverage audit passed; repeat and regressions running

- All 72 prior and 72 current issue packages validate, preserving every earlier
  article payload, Markdown preview and available media file. Both carried samples
  reproduce their independent source checks under their distinct decoding policies.
- Combined coverage is **990 prepared articles across 72 issues**, with 90 failed
  candidates and eight ownership blockers. The two samples are the only newly
  available candidates; no new extraction was attempted. All 1,088 candidates,
  3,099 topics, 2,103 contexts, 1,080 references, 2,462 index occurrences, 3,032
  index rows and 5,497 TOC entries reconcile.
- Current content preserves **392,486 paragraphs, 220,953 blocks, 65,625,509 RTF
  bytes and 363,912 text runs**. All 6,165 source media are accounted for:
  **4,630 available, 891 deferred and 644 not packaged**. All **3,432 available
  bitmap resources** preserve source pixels. Shared resources count only once.
- The 16 coverage tables preserve all five retry histories, 988 prior source
  audits, the ambiguous `9309201` annotation and both explicit Symbol conflicts.
  Forty font/decoding exceptions remain: two Symbol conflicts, one ambiguous
  declaration and 37 existing-codec failures. Physical/semantic review and image
  repair remain separate. TOC availability stays at 64 entries; 926 prepared
  articles lack reviewed TOC links.
- Repeated coverage reporting and regressions are running. Checkpoint 19a is
  planned as a bounded source-byte review of the 37 existing-codec failures;
  unsupported or ambiguous interpretations must retain their original evidence.

### 2026-09-21 — Step 18c repeated coverage verified

- A second complete audit reproduces **all 16 coverage tables and the tracked
  summary exactly**, including both independent sample source checks, every
  historical/current package and all available bitmap pixels.
- Coverage summary SHA-256: `8dfc45c16e0d773c2ffb04147e8099cb728e46d1777b356fe64d253f6c5b148e`.
- All six new integration tests pass without skips, covering exact eligibility,
  distinct sample identities, runtime inventory/policy rejection, all 72 handoffs,
  both added article payloads, preserved histories and deferred decisions.
  Full historical regressions remain running.

### 2026-09-21 — Step 18c completed: combined Symbol coverage

- Both validated Symbol samples are integrated into the 72 current issue handoffs.
  Coverage is **990 prepared articles, 90 failures and eight blockers** out of
  1,088 candidates. All earlier article, preview and media bytes remain exact;
  both new source audits reproduce the samples. No new extraction was attempted.
- Complete resume reproduces the 74-file manifest. Repeated full reporting
  reproduces all 16 tables and the tracked summary exactly. Five separate retry
  histories preserve the two Symbol samples and the earlier 6/5/33/470 retries.
  The two Symbol conflicts, `9309201` and all other unresolved outcomes survive.
- **282 regression tests pass without skips**, including six new integration
  tests and all historical source/package/schema/Markdown/base-URL checks.
  Changed-document links, catalog JSON and staged whitespace checks pass.
- PLAN-CD1 marks **18c done; 19a next**: audit retained source bytes for the 37
  existing-codec failures and validate a bounded sample only where supported.
  Forty font/decoding failures remain in total. Other exception classes, physical
  review, TOC matching, scans, media repair, backup/restore, CD2/CD3, UI and
  publication/access remain separate work.
- The current report is `docs/CD1-SYMBOL-PASS.md`, backed by
  `data/catalog/batch-runs/cd1-symbol-pass.json`. Full text, media and detailed
  evidence remain private. Frozen decoder, shared policy, schema and historical
  records remain unchanged. The owner's two PRD files are excluded from the commit.

### 2026-09-25 — Step 19a started: existing-codec failure review

- Inspect all 37 remaining existing-codec failures without changing defaults or
  combined 18c coverage. The retained recoveries contain 184 CP949 failures plus
  one additional unsupported Courier New run in an otherwise failing article.
- Separate exact DOS box-drawing literals, characters split across font changes,
  and mixed or ambiguous bytes. Preserve whole recoveries, original run bytes,
  font/formatting, context and competing interpretations for every decision.
- Verify a pinned Microsoft CP437 mapping from Unicode with its distribution
  license; any approval must be tied to exact reviewed runs, not a font-wide
  fallback. Select a small sample only after source-bound policies validate.

### 2026-09-25 — Step 19a audit and fixed samples verified

- All **37 articles, 70 topics, 185 unsupported runs and 10,504 encoded bytes**
  retain exact original recoveries. Independent byte checks cover every topic/run.
  The review groups 184 CP949 errors (164 illegal, 20 incomplete sequences) and
  one additional unsupported Courier New space run in an otherwise failing article.
- Five source-bound OEM policies cover **30 literal runs / 1,073 bytes / 37 box
  glyphs**. Programming context supports exact Pascal frame, assembly border and
  printf-marker interpretations; no font-wide fallback or source repair is allowed.
- `8901110` and `9103202` retain split multibyte characters (Hangul `를` and
  fullwidth `！`) across Arial/Fixedsys boundaries. Candidate concatenation
  round-trips, but formatting representation remains unresolved. Thirty other
  articles retain mixed or ambiguous source evidence and all original issues.
- Three samples (`8901200`, `8911214`, `9206396`) prepare with review exceptions,
  preserving **3,767 paragraphs, 634 blocks, 332,886 RTF bytes, 3,209 text runs
  and 27 object occurrences**. Only 14 approved runs change (609 bytes / 21 glyphs).
  All 24 distinct available bitmaps preserve source pixels; `bm1829.wmf` remains
  deferred. All auxiliary dispositions and earlier content remain unchanged.
- Normal audit/sample reruns reproduce both records exactly. An isolated fresh
  rebuild reproduces **all 46 runtime files byte for byte**, with identical
  source checks and outcomes. Nine new tests pass without skips. The separate
  process method differs only at the job gate, recorded policy and recovery call.
- The reference and license are pinned byte for byte; the mapping parser handles
  the upstream DOS EOF marker without changing the file. Full historical
  regressions are running. Combined 18c coverage remains 990 articles / 72 issues;
  the two additional approved candidates are reserved for checkpoint 19b.

### 2026-09-25 — Step 19a completed: codec review and OEM samples

- All 37 existing-codec failures have recorded decisions and complete source-byte
  evidence. Five articles support exact OEM literal policies; three fixed samples
  prepare successfully. Two cross-font character cases and 30 mixed/ambiguous
  articles remain deferred with their original bytes and formatting.
- Normal review/sample reruns reproduce both records exactly, and an isolated
  fresh rebuild reproduces all 46 runtime files byte for byte. **291 regression
  tests pass without skips** in `make check`, including the nine new tests and
  all historical source/package/Markdown/schema/base-URL checks.
- PLAN-CD1 marks **19a done; 19b next**: prepare `8902178` and `8903170`, carry
  the three validated samples, then audit combined packages and coverage against
  18c. Current combined coverage remains **990 prepared articles across 72 issues,
  90 failures and eight blockers** until that integration is verified.
- The report is `docs/CD1-CODEC-REVIEW.md`, backed by `cd1-codec-review.json`
  and `cd1-oem-sample.json` in `data/catalog/batch-runs/`. Full article text,
  media and detailed evidence remain private. Shared decoders, schema, earlier
  policies and historical records remain unchanged. The owner's two PRD files
  are excluded from this commit.

### 2026-09-25 — Step 19b started: exact-run OEM integration

- Carry the three verified 19a samples and process `8902178` and `8903170` under
  their existing exact-run policies. The reviewed decoder and earlier artifacts
  remain frozen; integration uses a separate output directory and new drivers.
- Audit all five full articles, source bytes, formatting, Markdown and media;
  compare all combined packages with 18c and preserve every retry history.
  Verify resume and repeated coverage before counting any additional articles.

### 2026-09-25 — Step 19b execution completed; coverage audit started

- `8902178` and `8903170` both prepare with review exceptions. The three 19a
  samples are carried unchanged; all five outcomes are durable and all 72 combined
  issue packages compose successfully in `build/cd1-oem-pass/`.
- The execution manifest covers 81 files, SHA-256
  `52765a24a05ee6f266b2acc1a3381a6f56de1c9ada81fa4b9acf7f8290931f78`.
  Independent source/package/coverage validation is running before the expected
  five-article gain is counted. Four selection and sample-provenance tests pass.
- Plan 20a as the next bounded source/representation review for the two cross-font
  characters. Preserve both original fragments and formats; allow isolated full
  samples only if reversible representation is supported, before later integration.

### 2026-09-25 — Step 19b combined coverage verified

- All 72 previous/current issue packages validate, preserving earlier article,
  preview and media bytes. All five complete source checks pass; the three carried
  checks equal the 19a sample record. The additions preserve 9,242 paragraphs,
  978 blocks, 665,446 RTF bytes and 8,234 text runs across nine source topics.
- Coverage is **995 prepared articles, 85 failures and eight blockers** out of
  1,088 candidates. All 6,165 media resources reconcile: 4,651 available, 893
  deferred and 621 not packaged; 3,453 bitmap conversions match source pixels.
- Seventeen coverage tables preserve all six retry histories and the 32 deferred
  codec-review decisions. Earlier Symbol and declaration annotations remain exact.
  Summary SHA-256: `a687459e798d89e5c5de22aedb0cda4885446e3d093dc2f0252f0e96b7344ec4`.
  Complete resume and repeated reporting remain to be verified.

### 2026-09-25 — Step 19b resume and integration tests verified

- Complete resume reproduces the 81-file execution manifest exactly. The two new
  outcomes resume from their checkpoints; all three carried sample pointers and
  all 72 composed issue records remain unchanged.
- All seven new integration tests pass without skips, including exact eligibility,
  sample provenance and runtime inventory, all 72 preserved issue payloads, six
  retry histories, deferred decisions, independent source-byte reconstruction and
  literal box-drawing text/spacing in Markdown. Full regressions and a second
  complete coverage audit are running.

### 2026-09-25 — Step 19b repeated coverage verified

- A second complete audit reproduces all **17 coverage tables and the tracked
  summary exactly**, including all five full source checks, every historical/current
  package, previous payload bytes and all available bitmap pixels. The tracked
  summary's bytes also match the copy saved before the repeat.
- Complete resume and repeated reporting are verified; all seven new integration
  tests pass. Full historical regressions remain running before final closeout.

### 2026-09-25 — Step 19b completed: combined OEM coverage

- All five reviewed articles are integrated into the 72 current issue handoffs:
  **995 prepared articles, 85 failures and eight blockers** out of 1,088 candidates.
  The two new full articles and three carried samples preserve every reviewed
  byte/run/format; earlier article, preview and media bytes remain exact.
- Complete resume reproduces the 81-file execution manifest. Repeated complete
  reporting reproduces all 17 coverage tables and the tracked summary exactly.
  Six retry histories and all deferred source decisions remain traceable.
- **298 regression tests pass without skips** in `make check`, including seven
  new integration tests and all historical source/package/schema/Markdown/base-URL
  and TOC checks. Changed-document links, catalog JSON and staged whitespace
  checks pass. No shared decoder, source policy, schema or historical record changed.
- PLAN-CD1 marks **19b done; 20a next**: review reversible representation for the
  two characters split across fonts, preserving both fragments and formats before
  isolated complete-article samples. The other remaining exception classes,
  metadata matching, physical review, scans, media repair, backup/restore, CD2/CD3,
  UI and publication/access remain separate work.
- The current report is `docs/CD1-OEM-PASS.md`, backed by
  `data/catalog/batch-runs/cd1-oem-pass.json`. Full text, media and detailed evidence
  stay private. The owner's two PRD files are excluded from the commit.

### 2026-09-25 — Source authority and typography priorities clarified

- The owner identifies original paper magazines as the primary source and CDs as
  a secondary extraction source, and will revalidate every restored article/issue
  against paper. CD byte/package checks establish reproducibility, not printed
  accuracy. Paper-supported corrections take precedence while retaining CD evidence.
- Revise PLAN-CD1 to prioritize readable text, code whitespace, meaningful emphasis,
  structure and figures. Exact ordinary RTF typefaces and font-run boundaries are
  not acceptance gates. Preserve raw RTF/provenance; permit documented normalization
  in reading content. Font-dependent glyph/encoding ambiguity remains a text concern.
- Replace 20a's lossless display-font representation requirement with optional,
  bounded recovery of `를` and `！` across ordinary-font boundaries. Preserve both
  byte fragments in provenance and validate the joined text; no schema redesign
  is required merely to represent the cosmetic transition. No extraction occurs
  in this plan revision, and no additional article is counted as prepared.
- The existing 995-article handoff can support the personal archive and paper review
  now. Remaining extraction cleanup is not a prerequisite. Historical results and
  the owner's PRD edits remain unchanged. This documentation-only revision is
  checked for links and whitespace; extraction regressions need no rerun.

### 2026-09-25 — Close CD1 extraction milestone; prioritize paper restoration

- The owner clarifies the purpose of CD recovery: convenient text/media to help
  restore paper magazines, including comparison with OCR. Continuing to perfect
  CD-specific details has displaced that goal. Treat the existing 19b handoff as
  the completed CD1 extraction milestone with known exceptions: 995 prepared
  articles across 72 issues, 85 failed candidates and eight blockers retained.
- Defer 20a and further exception cleanup. Preserve all outputs and evidence;
  reopen a case for a concrete paper/OCR restoration need or clear practical
  recovery benefit. No new recovery, coverage increase or paper-verification claim
  accompanies this scope decision.
- Document CD text as an OCR comparison aid. Differences require paper/scan review;
  CD agreement alone is not proof, and CD text must not automatically override OCR.
  Keep source versions and paper-supported corrections distinguishable. No OCR
  tooling or additional extraction checkpoint is introduced by this revision.
- Update PLAN-CD1's goal, stopping point and task status accordingly. This is a
  documentation-only change, checked for links and whitespace. The owner's PRD
  edits and all historical extraction records remain untouched.

### 2026-09-25 — Step 20 started: usable text, code and image reference

- The owner asks to finish around readable, OCR-comparable text/code and images,
  accepting inconsistent human-entered formatting and library TOC metadata. Reopen
  the usability deliverable; the extraction-baseline closeout does not finish it.
- Build a private plain-HTML reference following the local-web PRD, with UTF-8
  article/listing downloads, image links and paragraph positions. Keep CD article
  navigation independent of uncertain TOC matching. Preserve both owner PRD files.
- A recovery pass over the 85 failed candidates finds 52 without text-gap markers,
  including both cross-font characters; 33 retain readable surrounding text with
  explicit unknown-byte/glyph markers. Eight ownership-blocked candidates remain
  unassigned. These reference recoveries do not change historical 19b counts or
  imply paper verification.
- The first export stopped when Pillow rejected a bitmap. Update image handling
  to try the available ImageMagick decoder once and retain an explicit deferred
  record if it also fails; do not make an image exception block the text export.

### 2026-09-25 — Step 20 completed: readable CD1 reference delivered

- Deliver `build/cd1-reference/index.html`: a portable private folder of plain HTML,
  UTF-8 text, listing downloads, paragraph/image positions and original/converted
  image links. It opens directly from disk, with no server or framework. The 72
  issues containing CD text appear first; 50 earlier TOC-only issues remain
  accessible. Inconsistent TOC titles do not hide CD articles or force matches.
- All 1,088 candidates have pages. **1,080 have article text**: 995 existing
  preparations plus **52 newly readable references and 33 with marked text gaps**.
  The eight ownership-blocked candidates retain explicit notices. Both cross-font
  characters recover through ordinary formatting normalization. There are 371
  localized unknown-byte/Symbol records in the 33 marked references; no code repair
  or paper-verification claim is made.
- The handoff has **458,678 paragraphs, 3,125 listing/preformatted-text downloads,
  7,738 image occurrences and 6,090 distinct referenced images**. Of those images,
  4,979 have viewable derivatives and 1,111 are deferred with original-file links.
  ImageMagick decoded nine DIBs rejected by Pillow; each has a conversion note.
  Deferred WMFs were not retried. The folder occupies about 1.07 GB.
- All **12 focused tests pass without skips**, covering split characters, code
  whitespace/operators, table/line controls, hidden metadata, image positions,
  explicit gaps, document boundaries, HTML escaping and blocked source ownership.
  An initially malformed synthetic test literal was corrected before the passing
  runs. The full export check verifies **26,828 files, 7,994 HTML pages and 81,086
  local links**, all article text/paragraph positions and every listing's exact
  characters in HTML and TXT.
- A complete final rebuild reproduces the manifest and every output file exactly.
  Manifest SHA-256: `f0c60ec00065a744922f42beaad83386b7eb1bf7fb5edc934e423ae6e1e533c6`.
  Chrome checks through the Playwright skill confirm direct-file browsing, readable
  Korean text, code text links, the recovered fullwidth character and image pages.
  The Turbo C HTML and TXT listing both contain 30,624 characters and 30 tabs;
  its diagram loads at 467×258 with its original available. Initial browser defaults
  blocked file URLs; the isolated local-file configuration and installed Chrome
  completed the checks without a runtime server or browser installation.
- Update README, PLAN-CD1 and `docs/CD1-READABLE-REFERENCE.md` around the actual
  usable handoff. Historical decoder/policy/schema/package records remain unchanged;
  their 298-test baseline was not needlessly rerun for this isolated export.
  Source text, images, snapshots and browser screenshots stay ignored/private.
  The owner's PRD files remain untouched and outside this commit. CD1's reference
  deliverable is complete with visible exceptions; paper/OCR work, CD2/CD3 and the
  richer reading room remain separate scopes.

### 2026-09-26 — Successor handoff and stopping point

- At the owner's request, stop active work and leave the remaining tasks to a
  successor. Add `docs/SUCCESSOR-NOTES.md`, linked from README, with the usable
  reference path, completed validation, remaining work and source/owner-file care.
- Emphasize readable text, code and images for paper/OCR restoration; cosmetic RTF
  fidelity and elimination of every exception must not become acceptance gates.
  Clarify that the eight source-assignment blockers do not concern legal ownership.
- This is a documentation-only handoff. Check whitespace and relative document
  links; do not rerun extraction or change the private export. Preserve both owner
  PRD files outside the handoff commit. No next workstream is started.

### 2026-09-26 — Reading-room SPA implementation planned

- Read the owner's current `PRD-reading-room.md`, `docs/SUCCESSOR-NOTES.md`,
  reference guide, current CD1 status, historical content contract and exporter.
  Inspect the completed JSON sidecars and confirm the adjacent issue/TOC files
  match the reference manifest's recorded hashes. `PRD-local-web.md`, mentioned
  by the handoff, is absent from this working tree.
- Add `PLAN-reading-room.md` and a README link. Scope the SPA to 1983-11–1993-12
  and the completed reference: 122 issues, 5,497 TOC entries, 1,080 article texts,
  eight blocked candidates, and existing media/downloads. Preserve the CD1
  deliverable and its historical records; further extraction is not a prerequisite.
- Plan a deterministic static-data adapter, a first usable February reader, full
  archive/media navigation, metadata search, and focused production/browser checks.
  Document responsive layout, missing-content states, theme behavior, hash routes,
  static hosting, source fidelity, private output and the synthetic demo path.
- This is planning only: no frontend scaffold, extraction, export modification or
  dependency installation. Validate document links and whitespace; historical
  extraction tests do not need rerunning. Next action is adapter/fixture step 1.

### 2026-09-26 — Reading-room SPA delivered

- Implement the static adapter in `tools/reading_room/`, the Vite/React/TypeScript
  client in `web/`, and the build/use guide in `docs/READING-ROOM.md`. Use the
  pinned completed CD1 reference and matching TOC inputs; preserve existing
  article identities, reviewed links, ordered TOCs, literal text/listings and
  media availability. No extraction or historical package records changed.
- Export the full private `build/reading-room/` site: 122 issues, 5,497 TOC
  entries, 1,088 article records, 1,080 text downloads, 3,125 listings and 6,783
  issue/media records. The output is about 1.3 GB, including original and
  converted media. Eight blocked articles, 33 gap-bearing references and the
  earlier TOC-only issues remain explicit. `make check-reading-room` verifies
  generated file inventory/hashes, counts and cross-links.
- Deliver bookshelf, issue/TOC/article/media/search routes, responsive TOC,
  same-issue context, downloads, System/Light/Dark theme, keyboard skip link,
  missing-cover/deferred-media states and Korean interface copy. Use hash routes
  for static hosting and load article bodies only when visited. A separate
  `build/reading-room-demo/` works from a checkout without private content and
  includes prepared/recovered/gap/blocked/unmatched/deferred examples.
- Focused Python tests (2) and Vitest tests (3) pass; TypeScript and production
  build pass. Independent full-data check reconciles all expected counts and
  checksums. Browser checks covered February browsing, Gary Kildall, Turbo C,
  metadata search, deferred media, 360 px mobile layout, synthetic demo and
  `/archive/` nested-base serving. A recovered article initially crashed because
  its text runs omitted optional `marks`; fix rendering, add a regression test
  and confirm the gap-bearing article displays in the browser. The Turbo C first
  listing remains 30,624 bytes with its recorded SHA-256. A production-dependency
  `npm audit --omit=dev --audit-level=moderate` reports zero vulnerabilities.
- Keep owner edits to `PRD-reading-room.md` outside the implementation commit.
  Static hosting is required for the SPA; the older reference still opens
  directly as a local file. Paper verification and any public-access decision
  remain separate.

### 2026-09-26 — CD2 checkpoint 1: source map and one candidate

- Input: the supplied CD2 ISO, its initial SHA-256, and the extracted tree.
  Verify all 1,956 ISO files and 102 directories against a fresh extraction;
  preserve the full checksummed inventory privately and a compact tracked
  summary in `data/catalog/preservation/cd2-inventory.json`.
- Test CD1's pinned HELPDECO revision against `DATA/MASO2.M12`. It emits a
  24,741,045-byte RTF, three CD-native indexes, and image resources. Record the
  decoder path and disc viewer entry point in `docs/CD2-SOURCE-MAP.md`.
- Select native reference `940116300`, `한글 TeX을 이용하려면`, from `book.lst` line
  467. Map its 77,248-byte RTF topic, context, source-copy action, `TEX.ZIP`,
  and 22 image markers. All marker names occur in the private decoded output.
  The disc's label includes `94.`, `1`, `163p`, and unresolved dynamic fields;
  issue and page attribution remains provisional. No independent paper or
  library TOC match is claimed.
- Validation: `python3 -m tools.inventory_cd2_sources --write-record` succeeded.
  Run the command without the flag to reproduce and compare the record. Limits:
  text, media conversion, topic/article boundaries, and paper agreement are not
  yet verified. Next: one readable article and portable private reference.

### 2026-09-26 — CD2 checkpoint 2: readable pilot article

- Input: the checksummed CD2 source tree, M12 decoder probe, and candidate
  `940116300`. Correct the checkpoint 1 issue-label wording after finding four
  dynamic `vfld` fields in the article's label and byline; keep them unresolved.
- Build `build/cd2-reference-pilot/` with `tools/build_cd2_pilot.py`: UTF-8 text,
  207 ordered source-backed paragraphs, four explicit field markers, 22 original
  bitmap files and pixel-equivalent PNGs, plus the original `TEX.ZIP` attachment.
  All recovered content remains private and excluded from Git.
- Validate source checksums, exact RTF token coverage, image pixel conversions,
  output links and two identical builds. The text SHA-256 is
  `59c20be8a67421ec9251d267ddf2db90884c1561e5932f76c166c9f1c2189ec4`.
  Chromium displayed Korean text and all 22 images loaded; the only console
  error was a missing favicon. Details are in `docs/CD2-PILOT-ARTICLE.md`.
- Limits: dynamic fields, paper agreement, article boundaries, and general CD2
  topic compatibility remain unresolved. Next: one CD-native issue slice and a
  second structurally different article before a complete reference pass.

### 2026-09-26 — CD2 checkpoint 3: native queue and 9401 slice

- Input: the checked M12 RTF and three CD-native indexes. Map every index
  reference to its unique RTF context hash and record ordered media and native
  `SrcCopy`/`ListView` actions. The private candidate map covers 1,326 indexed
  references and four additional titled topics; 58 untitled topics remain for
  classification. Track 69 index/RTF title differences and two unavailable
  `SrcCopy` targets without dropping their article candidates.
- Build a private `9401` CD-native list with 93 entries in RTF order. Export the
  first article and independent second case `940121800`, which has two source
  ZIPs and a CP949 code listing. The second export preserves its original TXT
  and a UTF-8 listing with the same whitespace; 91 entries stay visibly pending.
- Validate independent parsing of both article topics, original attachment and
  media checksums, PNG pixel equality, and two identical issue builds. Chromium
  navigation opened the second case, showed Korean text and listing code, loaded
  both images, and exposed the attachment/listing/text links. See
  `docs/CD2-ISSUE-SLICE.md` for counts and reproduction.
- Limits: CD-native group labels are not independent paper issue metadata. Most
  candidates remain unprocessed, and untitled RTF topics need classification.
  Next: resumable complete reference pass with explicit per-candidate outcomes.

### 2026-09-26 — CD2 checkpoint 4: complete private reference pass

- Input: the checked ISO/extracted tree, pinned M12 decoder probe, and mapped
  queue of 1,330 article candidates in 12 provisional CD-native groups. Build
  `build/cd2-reference/` by group with `tools/build_cd2_reference.py`; keep
  original media, recovered bodies, and ZIP/TXT attachments outside Git.
- Deliver a portable HTML/text/code/image reference, `coverage.json`, issue
  manifests, and 58 classified supplemental topic records. Every candidate has
  an explicit outcome: 220 success, 1,110 partial, none failed or blocked. The
  reference accounts for 2,661 ordered media occurrences and 2,139 per-group
  media records: 2,008 direct previews, 130 fallback previews flagged for paper
  review, and one visibly deferred WMF preview with its original available.
  Preserve 284 additional decoded image resources with no article marker on a
  separate unassigned-media shelf; do not invent their placements.
  Two `SrcCopy` targets have no matching external attachment; their article
  text remains readable. The 69 native index/RTF title differences retain both
  source strings.
- Localized uncertainty remains visible: 5,434 dynamic-field occurrences,
  639 undecodable byte runs, and 124 unsupported RTF controls. The 58 untitled
  topics have source spans and supplementary text/classifications, separate
  from article candidates. Preserve source bold and underline emphasis in
  ordered runs and HTML. No CD text is marked paper-verified.
- Validate all 12 batches and an independent `--verify-existing` full rebuild.
  `tools/verify_cd2_reference.py` reconciles source hashes, every candidate,
  ordered media relationship, original and UTF-8 code listing whitespace,
  attachments, 10,792 output files, supplemental topics, and all generated
  links. Chromium displayed the root/issue navigation, Korean text, 22 images
  in the TeX pilot, the JPEG article's code listing and three attachments, and
  the deferred WMF state. See `docs/CD2-READABLE-REFERENCE.md` and the tracked
  `data/catalog/preservation/cd2-readable-reference.json` for reproduction.
- The reference fulfills the CD2 offline extraction queue with honest gaps.
  Paper/OCR comparison, verified corrections, CD2-to-SPA integration, backup,
  and any publication/access decision remain separate work.

### 2026-09-26 — CD3 checkpoint 1: checked source map and candidate

- Input: the owner-supplied `masocd-3.iso`, extracted `masocd-3/` tree, initial
  SHA-256 record, and the pinned HELPDECO revision used for CD1/CD2. The owner
  clarified that CD3 setup installs no software; it creates only a shortcut to
  the viewer on the CD.
- Deliverable: `tools/inventory_cd3_sources.py` verifies the 327,081,984-byte
  ISO, all 137 extracted files and 14 directories against fresh extraction,
  both M14 decoder probes, and member listings for 105 CABs containing 2,130
  entries. `tools/map_cd3_candidates.py` binds 967 titled article candidates
  and one reviewed untitled body to exact RTF topic spans, preserving 1,368
  other topic classifications.
  `LIST.M14` yields a small baggage text file, not an article list.
- Check: the ISO hash matches the recorded
  `7c269df8479c72919863f27b68dceb6fe8b567a18f27eb9481655e15e4ae17d0`;
  source and decoded trees have tracked checksums. The main M14 decodes to a
  25,222,941-byte RTF and 1,570 BMPs. The private queue retains native aliases,
  date labels, image occurrences, and CAB actions. See
  `docs/CD3-SOURCE-MAP.md`.
- Limits and next task: native labels include 1994 and 1996 anomalies and do not
  prove printed issues. Recover a source-bound article with inline code before
  expanding to a group.

### 2026-09-26 — CD3 checkpoint 2: readable article and code

- Input: the checked topic map and `topic-0036` (`FLI, FLC 파일 분석`), whose native
  label reads 1994-12. Use exact RTF byte spans and the CD3 parser configuration
  in `tools/cd3_text.py`.
- Deliverable: a private HTML article, UTF-8 text download, and source-backed
  blocks in `build/cd3-reference/groups/9412/articles/topic-0036/`. Its 10,924
  text characters and 254 paragraphs retain inline C and assembly spacing.
- Check: the parser accounts for every RTF token in the selected span, the
  source hash binds the article, and the group export reproduces identically.
  The generated article text and blocks reconstruct byte-identically under the
  independent reference checker. Browser navigation opened the article page.
- Limits and next task: CD text and the 1994 date label are not paper-verified.
  Test a second structural case with a linked figure and an actual 1995 label.

### 2026-09-26 — CD3 checkpoint 3: native group and linked figure

- Input: the candidate queue and the linked-figure pattern in `topic-0037`
  (`애니메이션 플레이어 제작`). The article stores a viewer Click icon followed by a
  native context alias; the alias resolves to a separate single-image topic.
- Deliverable: a browsable 9501 native group with all 53 candidates, plus
  article pages that place linked figure previews beside their source captions.
  The second case shows the original `T01311.BMP` and its 313×132 PNG rather
  than only the Click icon. The map retains both icon and target identities.
- Check: group links and source media order validate, repeat builds agree, and
  Chromium loaded Korean text and the figure at its expected dimensions.
  Across CD3, 969 of 971 figure links resolve; two `CKX.TC` targets remain
  explicit unresolved aliases. Eight resolved figures refer to missing BMPs.
- Limits and next task: CD-native grouping is not a supplied-library TOC match.
  Continue through all candidate groups while retaining missing-media states.

### 2026-09-26 — CD3 checkpoint 4: complete private reference

- Input: the checked ISO, M14 probes, CAB inventory, and full candidate queue.
  Build all 18 native groups with `tools/build_cd3_reference.py`, retaining
  original attachments, media, and recovered bodies in ignored private paths.
- Deliverable: `build/cd3-reference/index.html` and a coverage catalog for all
  968 article candidates: 792 success, 176 partial, none failed or blocked.
  The reference has 1,139 article image markers, 969 resolved figure links,
  79 copied CAB actions, 1,368 classified nonarticle topics, and 511 unassigned
  original BMPs. A missing CAB in `topic-0104`, two unresolved figure aliases,
  and unavailable figure sources remain visible without hiding readable text.
  Localized source markers retain 1,869 undecodable byte runs and 17 unsupported
  RTF controls. The complete output has 11,346 checked files.
- Check: the full `--verify-existing` rebuild matched all group manifests.
  `make check-cd3-reference` reconciles source/output hashes, every candidate,
  text and code whitespace, figure and attachment bytes, auxiliary topics,
  unassigned media, and all HTML links. Chromium checked root/group navigation,
  Korean pages, a resolved figure, a CAB link, and the missing-CAB notice.
  The only observed console error was a missing favicon. See
  `docs/CD3-READABLE-REFERENCE.md` and the tracked coverage summary.
- The offline CD3 extraction queue is complete with honest gaps. Paper/OCR
  comparison, verified corrections, independent backup, CD3-to-SPA integration,
  and any publication/access decision remain separate work.

### 2026-09-26 — CD3 completion audit: linked text and untitled body

- Audited all 1,712 article actions against native context aliases after the
  initial reference pass. The figure links were already placed, but 115 linked
  text-only sidebars and 12 author biographies also carry readable source text.
  Export all 1,368 nonarticle topics as private pages and UTF-8 text downloads,
  retaining their source positions and article links. A supplemental shelf makes
  three longer unlinked auxiliary texts discoverable. All 1,570 decoded BMP
  originals are now retained in a global media shelf as well.
- Reviewed `topic-0859`, a full 1995-06 article body between neighboring Q&A
  articles without a native title footnote or context alias. Retain it as the
  one provisional-title candidate using its visible lead phrase, with a clear
  review note. The final candidate count is 968; the other 1,368 topics are
  separately classified. The terminal RTF closing brace in the final image
  topic is accounted for by the parser rather than reported as a failed body.
- The expanded reference has 792 success and 176 partial article outcomes,
  1,118 success and 250 partial supplemental outcomes, and zero failed pages.
  The `--verify-existing` group rebuild and complete source/output checker cover
  11,346 files and every HTML link. Chromium followed the sidebar from
  `topic-0004` to readable `topic-1052` and opened `topic-0859` with its
  missing-title note. The CD2 pilot still rebuilds identically after the
  shared parser's opt-in CD3 terminal-brace handling.

### 2026-09-26 — Aggregate completed CD1/CD2/CD3 references for the reading room

- At the owner's request, extended the completed reader to consume all three
  completed extraction plans. `make export-reading-room` now uses the version 2
  adapter in `tools/reading_room/aggregate.py`. Existing CD1/demo documents and
  CD1 URLs remain supported. Extraction and the original references are unchanged.
- The combined private catalog has 3,386 candidates and 3,378 readable texts,
  5,497 library TOC entries, 3,212 UTF-8 listings and 9,990 group/media records.
  Navigation contains 122 library issues, 12 CD2 groups and 18 CD3 groups;
  overlapping native dates, CD3's 1996 label and seven undated candidates stay
  separate. Native groups have no guessed library TOC associations.
- Preserve CD2's 220 success/1,110 partial outcomes and CD3's 792 success/176
  partial outcomes. Project exact paragraphs, whitespace, emphasis and CD3
  figure targets; expose missing originals without broken download links.
  Include 1,837 CD2/CD3 attachment links with unchanged bytes. Complete copied
  references keep supplemental texts, biographies and unassigned-media shelves
  reachable; these are not added to article/search counts.
- Verify native reference inventories before copying; stage and validate the
  aggregate before replacing existing reader data. The manifest pins all three
  input manifests and inventories 44,672 files (about 3.43 GB before the root
  manifest). The independent checker reconciles memberships, text reconstruction,
  download hashes, media, search coverage and source manifests.
- Validation: five focused Python adapter tests and six Vitest tests pass;
  TypeScript and production build pass. `make check-reading-room` validates the
  real aggregate. Chromium checks covered CD1 `8802184`, CD2 `940121800`, CD3
  `topic-0037`, `topic-0104`, `topic-0004`, and `topic-0095`, including download
  links, literal text, the 313-pixel linked figure, source-topic links, missing
  media, refresh, native-reference search and the undated selector. The 360px
  dark-mode reader and mobile TOC have no viewport overflow. Browser console:
  zero errors or warnings. Production assets: 319.59 kB JS (101.63 kB gzip),
  20.60 kB CSS (5.31 kB gzip). Native-label header controls also fit within
  the mobile viewport after a screenshot caught and resolved clipping.
- Updated the reading-room guide, README and plan handoffs. Paper verification,
  corrected transcriptions, printed-issue completeness and publication remain
  outside this aggregation task. Outputs and browser artifacts remain ignored.

### 2026-09-26 — Correct pervasive CD3 display underlining

- Investigated the owner's report against the decoder RTF and preserved runs:
  4,463,116 of 4,478,600 article characters carry underline flags, affecting
  all 968 articles. The reading adapter had rendered those flags literally.
- Added CD3-only display normalization shared by the reading-room adapter and
  the standalone article/supplement HTML renderer. Original RTF and source
  block flags remain intact; bold, italic, other marks, text and download bytes
  are preserved. CD1/CD2 underline handling is unchanged.
- Rebuilt the CD3 reference, verified it and updated its manifest hash record;
  rebuilt and validated the complete aggregate. All 8,971 non-page/non-manifest
  file hashes match the earlier reference. All 2,336 current article/supplement
  pages and all 968 CD3 reader documents have no blanket underline markup.
  Counts and extraction outcomes are unchanged.
- Six focused adapter tests pass, including source-flag preservation, literal
  text, bold/italic retention and unchanged CD2 underline behavior. Chromium
  checked three CD3 articles and the linked topic-1052 supplement; the reading
  body has no underline elements or computed underline decoration. The local
  reading room is updated; reload an already-open article to load its new data.

### 2026-09-26 — Record HELPDECO root cause and close implementation handoff

- Recorded `docs/CD3-HELPDECO-UNDERLINE-BUG.md` with the pinned decoder revision,
  source-code links, the 5,292-byte FONT stream hash, descriptor offsets and a
  reproducible private inspection command. HELPDECO labels descriptor byte 35
  `DoubleUnderline`; CD3 stores character-set values there (53 Hangul 0x81,
  seven ANSI 0x00 and four Symbol 0x02 records). A normal Korean descriptor has
  its actual underline byte at offset 33 set to zero. The nonzero character-set
  value incorrectly becomes RTF `uldb`. The owner confirms no blanket underline
  in the Windows viewer.
- Clarified that generated RTF and parsed flags are decoder evidence, not
  authoritative original typography. The delivered display workaround also
  suppresses genuine underline. Decoder correction, pinned-probe migration and
  any upstream report are deferred; no new extraction campaign was started.
- Rewrote README around the completed combined reader, real build/demo commands,
  per-disc coverage, private inputs and known limits. Updated the successor
  handoff, offline tasks, reference/source guides and plan handoffs; removed
  stale claims that CD2/CD3 were absent from the SPA or that viewer/batch
  implementation was the next task. Historical checkpoint records and the
  owner's original PRD remain intact.
- Validation: all 152 local Markdown link targets across the 15 changed/new
  documents resolve; documented totals and the CD3 manifest pin match current
  private manifests, and README make targets exist. Whitespace checks pass.
  This documentation-only closeout relies on the already completed six adapter
  tests, six Vitest tests, production build, private-data validation and browser
  checks recorded above; it does not rerun the historical recovery suite.
- Implementation is complete with retained exceptions. Future work is limited
  to a new owner request: the decoder correction, specific recovery/paper review,
  scans/TOCs, independent backup or a publication decision. Commit the completed
  aggregation, display workaround and documentation handoff together; private
  source/generated content remains excluded.

### 2026-09-26 — Add optional owner-supplied issue covers

- Added date-based cover input from private `covers/masoYYMM.jpg`, `.jpeg`,
  `.png` or `.webp` files. The exporter validates images, rejects duplicate dates,
  preserves original bytes and records dimensions and hashes. Missing covers
  remain optional. Date matches illustrate native CD groups without changing
  their identities or asserting a verified printed-issue association.
- Attached all eight supplied samples, including September and October 1995
  CD3 groups. The aggregate retains its 152 groups and 3,386 articles; its file
  inventory is now 44,680. Copied cover hashes match the originals.
- Bookshelf and issue pages display covers without cropping, with placeholders
  for absent or failed images. Documented naming, replacement and rebuild steps
  in README and the reading-room guide; updated the successor handoff. Source
  images, generated output and browser artifacts remain excluded from Git.
- Validation: eight Python adapter tests, six Vitest tests, TypeScript checking
  and the production build pass. Full aggregate export validation passes.
  Chromium decoded all eight bookshelf covers and checked JPEG/PNG issue pages,
  missing covers, deliberate image-load failure and a 360px mobile viewport
  without horizontal overflow. No page errors occurred; the deliberately
  aborted image request produced the expected console network error. Local
  documentation links and whitespace checks pass.


### 2026-09-30 — Donated cover thumbnail migration

- Implemented `PLAN-covers.md`: donated `YYMM.jpg` images take priority over
  reviewed PDF front-cover artifacts; unverified legacy inputs are ignored.
  Both sources produce metadata-free RGB JPEG thumbnails bounded by 480 × 640,
  with EXIF orientation and embedded-profile conversion, no upscaling/cropping,
  content-sensitive names, and private source/transform provenance.
- Preparation and CD1/aggregate export use validated staging and preserve prior
  usable outputs on failure. All reader exports use derivatives; scan refresh
  narrowly allows replaced/removed covers and cover fields while protecting CD
  sources and article data. Legacy no-refresh scan baselines remain supported
  without claiming a completed thumbnail migration.
- Generated 145 thumbnails totaling 9,541,138 bytes (65.8 KB average) from
  1,258,032,347 bytes of unchanged donations. The largest, February 1993, is
  112,833 bytes due to its detailed textured artwork; visual inspection supported
  retaining quality 80. Aggregate coverage is 149 groups sharing 145 assets;
  all 152 groups and 3,386 articles remain. June 1991 has no eligible source.
- Added explicit dry-run/apply cleanup with reader validation, prepared source
  and derivative pins, legacy file identity checks, stale-report rejection and
  per-report deletion logs. Removed exactly 20 paired legacy JPEGs, then reapplied
  the same report safely. All 145 donations, seven legacy PNGs and private PDF
  review/candidate files retain their pre-migration hashes.
- Validation: `make test-reading-room` passes 40 Python and 13 Vitest tests,
  TypeScript and production build; all 58 PDF tests pass. Full private preparation,
  export, strict checker and build pass. Separate CD1-only export and scan refresh
  pass; scan output contains the reviewed pilot plus unchanged CD material.
- Chromium inspection at desktop 1440 × 1000 and mobile 390 × 844 passed for
  bookshelf and issue covers, missing-image and forced failed-load placeholders,
  PDF-only fallback under `/archive/`, and donation replacement of that PDF URL.
  No horizontal overflow; cover requests use bounded derivative paths. The one
  deliberately aborted image request produced the expected network error.
- Updated README and `docs/READING-ROOM.md` with regeneration, priority, private
  provenance, strict versus legacy validation and cleanup commands. Existing
  user `.gitignore` changes are preserved; originals, derivatives, migration
  evidence and screenshots remain untracked under ignored directories. No deployment.
- Final post-cleanup checks pass for all four refreshed reader outputs. Rebuilding
  fallback thumbnails from the retained checkpoint alone still yields 21 verified
  PDF covers. Results are recorded privately in `build/cover-final-checks.json`.

## 2026-09-30 — TOC restoration completed

- Added read-only OCR comparison tooling, inventories, source-preserving rename
  journals/rollback, reviewed image preparation, reader TOC image/gallery support,
  and focused tests. `TOC.md`, imported identities, and article associations remain
  unchanged; baseline hashes are recorded in ignored private evidence.
- Inventory confirms 240 JPEGs/145 issue sets and missing June 1991. Visual
  identity/order inspection covered all 20 contact sheets. This inspection does
  not establish completed page-by-page transcription comparison.
- Found a full-page Jakarta advertisement among July 1995 donations. It remains
  preserved and accounted for but is excluded from the TOC viewer. The remaining
  July page appears incomplete as a TOC set and has no independently visible
  printed month; the gallery explains the donor-supplied date and coverage gap.
- Prepared 239 accepted TOC images in preview/readable sizes (478 derivatives).
  Full local OCR covers all 240 originals; colored-heading and column-order
  limitations remain recorded. All originals are normalized with a reversible
  journal, and independent name/hash checks pass. No catalog correction was applied.
- Isolated aggregate, CD1-only and PDF scan exports and their checkers pass.
  Reader validation passed 54 Python tests, 15 frontend tests and the build;
  all 58 PDF tests passed. The 14 focused TOC tests also pass after adding review
  invalidation checks for changed catalog/OCR evidence.
- Active reader export, strict checker, build and preservation of 44,818 prior
  data files pass. Real-data desktop/mobile browser checks cover zoom/scrolling,
  lazy requests, missing/failed images, gallery ordering and uncertainty notes,
  focus restoration and preserved article navigation, under `/archive/` and `/`.
- Detailed visual comparison covers donated catalog pages from November 1983 through
  December 1993, with 420 findings including unreadable regions in August 1984 and
  April 1986 and clipped page digits in July 1992. Findings include missing entries, shifted page numbers, split titles
  and the internally conflicting February 1987 masthead year. Later findings
  include September 1988's shifted page assignments, September 1989's missing
  SPSS Q&A entry and displaced contributor, and November 1989's displaced pages.
  The 1990 comparisons add merged/split titles, contributor differences, July
  and August's swapped page assignments, and October's missing readers-section page.
  The 1991 comparisons add March's conflicting colophon date, November's omitted
  news section, December's omitted competition notice, and title/byline differences.
  June 1991 remains a catalog-only coverage gap because no scan was donated.
  The 1992 comparisons add January's four omitted articles, May's missing news
  page and AUTOEXEC.BAT spelling, July/August contributor differences, and
  December's displaced feature page (289 versus 298), hierarchy differences,
  omitted news sidebar and missing printer troubleshooting item.
  The 1993 comparisons add installment/title/byline differences, an omitted
  readers-section entry, hierarchy differences, and split utility titles.
  All 24 later issue sets were reviewed as image-only evidence, without catalog
  additions. July 1995's donor-only date and incomplete contents remain unresolved;
  its advertisement has a separate excluded disposition. All 240 file reviews are
  pinned to unchanged originals, current OCR evidence and unchanged `TOC.md`;
  all catalog/identity baseline hashes still match. The regenerated versioned
  report is selected by `private/toc-restoration/reports/latest.json`.
  No page reviews remain pending or stale. Delivered the full mismatch report
  selected by `reports/latest.json` (version
  `bb5cd0a4d210d66a52f4a3e188329b93a4070c923a9e1f0f9d187bc4bdcf7cbe`).
  See `PLAN-tocs.md` and `docs/TOC-RESTORATION.md` for commands and limitations.
- Final validation passes 56 reader Python tests, 15 frontend tests, 58 PDF tests,
  18 TOC/snapshot tests and TypeScript/production build. The new full-issue PDF
  export test preserves inherited issue images, the gallery and every derivative.
  Both historical article witnesses and February coverage reproduce their reviewed
  records without writing catalog or historical artifacts.
- Independent completion audit confirms all 240 unchanged original hashes,
  current OCR/review pins, 420 report findings, 478 derivatives, four strict reader
  checks and eight historical snapshot files. All 44,818 prior reader files and
  the original manifest reproduce after removing only intended TOC presentation
  additions; the 479 added files are derivatives plus the gallery. Evidence is
  saved in `private/toc-restoration/completion-audit.json`. No catalog corrections,
  commits or publication were performed; unresolved readings remain for the owner.

## 2026-11-07 — July 1995 controls opening mapping/OCR stage

July batch 61 is in progress at a saved mapping/OCR stage. Direct source review
verifies controls0054, Win32를 뛰어넘자[마지막회] : 컨트롤의 사용, by 김종원,
across PDF431–441/printed420–430. Prose ends438; three numbered listings end441.
The lower441 magazine-name notice and advertisements430/442 are excluded; the next
article opens443/432. Opening431–436 now has95 pixel-exact regions,including six
original visuals,four literal-caption regions and six code regions. Three retained
pre-OCR maps record36 margin adjustments. All89 raw Tesseract outcomes are pinned
and nonempty; six code regions use eng and83 others use kor+eng,with zero retries.
All50,479 earlier July files,thirty core modules,sixteen frozen adapters and source
pins remain exact. This is not a completed native or batch: no source correction
pass or package export has started,and availability totals remain unchanged.
Next: read all89 drafts,start one prospective source correction pass,validate the
immutable opening native and close batch61. Reuse the saved OCR. Later437–441 and
actual assembly remain separate. Whole-issue accounting,cover and standalone
closeout remain pending. Evidence: `archive/pdf/1995-07/restoration/batch-61/ocr-stage-audit.json`.

## 2026-11-07 — July controls opening native complete

July batch 61 preserves controls0054, Win32를 뛰어넘자[마지막회] : 컨트롤의 사용, opening PDF 431–436 /
printed 420–425 as an immutable partial native. Full extent 431–441 is verified: prose ends
438 and three numbered listings end 441. The independent lower-441 magazine notice and
advertisements 430/442 are excluded.

All 371 selected, independent and fresh-process files match. All 95 pixel-exact crops, 89
raw OCR outcomes, 78 text blocks, 379 reading rows, 380 regional fragments and 1,997 typed
ranges validate. Six original visuals retain four literal captions. Three control lists
retain 18 items, including the 432→433 continuation; six actions and three function roles
remain. Five code blocks retain 17 physical rows and one blank. Ten join groups retain
eleven boundaries, including the opening dropcap and 435→436 code continuation.

Eight source candidates and printed SendMesage, WM_VSCRO, bracket-like delimiters and
control-category claims remain explicit. Two historical Hangul glyph markers retain their
source occurrences. Three pre-OCR maps preserve 36 margin adjustments. One prospectively
timed source pass, zero retries, zero within-pass refinements and zero post-pass changes.
All 47 invalid cases reject; all 50,479 earlier July files, thirty core modules, sixteen
frozen adapters and 72 classification pins remain exact. The unchanged 214-test batch-60
baseline is reused.

Totals: 26 readable articles, one partial, ten groups, seventeen references and 49
unresolved identities. Next: restore final controls pages 437–441, preserving the incoming
WM_INITDIALOG paragraph, final prose/editor, four-file directory and three numbered
listings; then actually assemble 431–441. Canonical groups 0051/0052 and ancestor 0043
remain incomplete. Whole-issue 560-page accounting, cover and standalone JSON/assets
closeout remain pending. Incomplete donated TOCs, full proofreading, human acceptance, exact
source bytes and execution remain explicit limits.

## 2026-11-07 — July controls final native complete

July batch 62 preserves controls0054 final PDF 437–441 / printed 426–430 as a second
immutable partial native. All eleven source pages 431–441 now exist across two natives;
actual article assembly remains required. The incoming WM_INITDIALOG paragraph needs one LF
after the opening native's WM_INITDIALOG에서는. Prose ends 438 with separate editor 박은숙;
listings end 441. The independent lower-441 magazine-name notice and 442 advertisement
remain excluded.

All 233 selected r03, independent and fresh-process files match: 62 pixel-exact crops, 54
raw OCR outcomes, 45 blocks, 377 reading rows and 5,305 typed ranges validate. Eight
original visuals retain three unique literal listing captions. The file directory retains
four rows, eight filename/description cells and two headers. Five code blocks retain 255
physical rows: two inline SendMessage calls and 253 numbered rows across taskman.c,
taskman.rc and taskman.mak. All 34 blank numbered payloads, three listing join groups and
nine boundaries remain.

Eighty-three candidate occurrences preserve bracket-like delimiters, broken bars, narrow
identifier glyphs, uncertain 01/0l suffixes and small ink marks. Printed repeated WS_BORDER
remains. One within-pass refinement resolves the resource comment's distinct 49/50 asterisk
runs using enlarged source evidence. Two pre-OCR maps retain 55 margin adjustments. One
prospectively timed source pass, zero retries, zero post-OCR crop changes and zero post-pass
text changes. Two metadata revisions retain earlier r01/r02 packages: correct an inherited
page-range note, anchor the uncertain suffix rather than row101, and use actual LF for the
incoming prose join. Source text and raw OCR are identical across all three versions.

All 50 invalid cases reject; all 51,795 earlier July files, thirty core modules, sixteen
frozen adapters and 72 classification pins remain exact. The unchanged 214-test batch-60
baseline is reused. Totals remain 26 readable articles, one partial, ten groups, seventeen
references and 49 unresolved identities. Next: actually assemble controls0054 across PDF
431–441 from immutable controls-a batch61-r01 and controls-b batch62-r03. Preserve all 604
native files, fourteen original visuals, seven unique captions, 272 code rows and 91
candidate occurrences. Keep earlier-native ranges in their original namespace and verify the
cross-native prose join before marking the article readable. Canonical groups 0051/0052 and
ancestor 0043 remain incomplete. Whole-issue 560-page accounting, cover and standalone
JSON/assets closeout remain pending; incomplete donated TOCs, full proofreading, human
acceptance, exact source bytes and execution remain explicit limits.


## 2026-11-07 — July PDF batch 63

July batch 63 actually assembles complete controls0054, Win32를 뛰어넘자[마지막회] :
컨트롤의 사용, across PDF 431–441 / printed 420–430. Source author 김종원 and separate
editor 박은숙 retain their original contexts. Prose ends 438 and listings end 441;
the independent lower-441 magazine-name notice and advertisements 430/442 remain excluded.
The WM_INITDIALOG paragraph joins across 436–437 with one LF. No word or code row is spliced.

All 613 selected r02, independent and fresh-process files match, retaining all 604 original
native files. The assembly preserves 157 pixel-exact crops, 143 raw OCR outcomes, 123 native
blocks in 122 assembled blocks, 756 reading rows, 757 regional fragments and 76 prose
paragraphs. All 7,308 native typed occurrences project with their original source owners;
14,743 current ranges and 69,818 scalar values validate. Six earlier-native
ranges retain the opening native's namespace. Fourteen original visuals retain seven unique
literal captions. Fourteen internal join groups and 21 boundaries preserve source order.

Ten separate code blocks retain 272 physical rows, one unnumbered blank and all literal
printed syntax. The three numbered listings preserve 253 rows and 34 blank payloads.
The file directory retains four rows, eight data cells and two headers. Eighteen control
items, six task actions, three function roles and eight message contexts remain distinct.
All 91 glyph candidates, historical Hangul product markers, printed SendMesage, WM_VSCRO,
repeated WS_BORDER, bracket shapes, broken bars and uncertain 01/0l suffixes remain.
No code repair, execution claim or automatic CD3 association is made.

One metadata revision retains the first assembly and its adapter: a stale native
WM_INITDIALOG continuation note is resolved at the root. Article text, listing download,
images, raw OCR and embedded native files remain exact. All 66 invalid cases reject;
214 fresh PDF tests pass. All 53,060 earlier July files, thirty core modules, sixteen
prior selected adapters and 72 classification pins remain unchanged. The selected controls
adapter is the seventeenth frozen adapter. One canonical task, zero newly mapped pages,
seven outside lookups, zero new OCR and zero source-correction passes.

Totals: 27 readable articles, zero partials, ten groups, seventeen references and
49 unresolved identities. Next: verify0055, 윈도우즈용 워드프로세서 제작[3] : 블록 설정과
편집 기능, from PDF 443 / printed 432, source heading 블럭 설정과 편집 기능 and author
최권택. Establish the full extent before mapping at most six opening pages. Canonical
groups 0051/0052 and ancestor 0043 remain incomplete. Whole-issue 560-page accounting,
cover and standalone JSON/assets closeout remain pending; incomplete donated TOCs,
full proofreading, human acceptance, exact source bytes and execution remain explicit limits.

## 2026-11-07 — July 1995 word-processor opening mapping/OCR stage

July batch 64 is in progress at a saved mapping/OCR stage. Direct review of thirteen
source pages verifies wordprocessor0055, 윈도우즈용 워드프로세서 제작[3] : 블록 설정과
편집 기능, by 최권택, across PDF 443–452 / printed 432–441. The printed heading uses
블럭; canonical TOC wording remains unchanged. Final prose, editor credit and the three-file
WORD.HPP/WORD.CPP/WORD.RC directory end 452. The preceding book advertisement 442 and
following PowerBuilder article opening 453 are excluded; 454 confirms that next article.

Opening 443–448 now has 88 pixel-exact regions: three original visuals, five series-schedule
rows, thirteen code regions forming twelve code blocks, and the prose and numbered
clipboard/tab/delete procedures. Twelve planned regional join groups include the dropcap,
column/page continuations and a code fragment. Outgoing 448 ends with Draw; 449 starts
Caret처럼. That physical wrap remains for later source-preserving assembly.

Three retained pre-OCR maps record 67 margin adjustments. An overly broad repeated-header
exclusion was narrowed after validation rejected overlap, before any revised map export or
recognition. All 85 raw Tesseract outcomes are pinned and nonempty: thirteen code regions
use eng and 72 others use kor+eng, with zero retries. All 54,341 earlier July files,
thirty core modules, seventeen selected frozen adapters and source pins remain exact.
This is not a completed native or batch: source correction and package export have not
started. Totals remain 27 readable articles, zero partials, ten groups, seventeen references
and 49 unresolved identities. Next: read all85 drafts, start one prospective source
correction pass, validate the immutable opening native and close batch64. Reuse saved OCR.
Later 449–452 and actual assembly remain separate. Whole-issue 560-page accounting, cover
and standalone JSON/assets closeout remain pending; incomplete donated TOCs, full
proofreading, human acceptance, exact source bytes and execution remain explicit limits.
Evidence: `archive/pdf/1995-07/restoration/batch-64/ocr-stage-audit.json`.

## 2026-11-07 — July wordprocessor opening native complete

July batch 64 preserves wordprocessor0055, 윈도우즈용 워드프로세서 제작[3] : 블록 설정과 편집 기능, opening PDF
443–448 / printed 432–437 as an immutable partial native. Source author 최권택 and printed
heading 블럭 설정과 편집 기능 remain distinct from canonical metadata. Full extent 443–452 is
verified; final four pages and actual assembly remain separate.

All 352 selected, independent and fresh-process files match: 88 pixel-exact crops, 85 raw
OCR outcomes, 71 text blocks, 433 reading rows, 434 regional fragments and 2,678 typed
ranges. Three original visuals retain no invented captions. Five series rows highlight
installment three. Three clipboard rules, six tab steps and five deletion steps retain their
numbered contexts. Twelve code examples retain thirteen regions, 82 physical rows and one
blank. Twelve join groups preserve fourteen boundaries, including the dropcap and code
continuation.

Thirty source candidates and 35 printed anomalies remain explicit. The historical Hangul
product glyph, square-like delimiters, broken bars, literal EV_TEGISTERED,
END_RESOPONSE_TABLE, EK_NEXTOWRD, 0x4000000 and inconsistent identifiers are preserved
without program repair. Three pre-OCR maps retain 67 margin adjustments. One paused/resumed
prospectively timed source pass, zero OCR retries, zero post-OCR crop changes, zero
within-pass refinements after first serialization and zero post-pass source changes. Two
source-pass bookkeeping attempts and one verifier count correction are retained; no package
bytes changed.

All 40 invalid cases reject. All 54,341 earlier July files, thirty core modules, seventeen
selected frozen adapters and 72 classification pins remain exact. The unchanged fresh
214-test batch-63 baseline is reused. Totals: 27 readable articles, one partial, ten groups,
seventeen references and 48 unresolved identities.

Next: restore final wordprocessor pages 449–452 / printed 438–441 as a separate native,
preserving the incoming PaintStatus = Draw / Caret처럼 physical wrap, remaining editing and
block-selection sections, final prose, editor credit, ending emblem and
WORD.HPP/WORD.CPP/WORD.RC directory. Then actually assemble 443–452. Exclude advertisement
442 and distinct PowerBuilder opening 453. Groups 0051/0052 and ancestor 0043 remain
incomplete. Whole-issue 560-page accounting, cover and standalone JSON/assets closeout
remain pending. Incomplete donated TOCs, full proofreading, human acceptance, exact source
bytes and execution remain explicit limits.

July batch 65 preserves wordprocessor0055 final PDF 449–452 / printed 438–441 as a
second immutable native. All ten source pages 443–452 are now preserved across two
segments; actual article assembly remains pending. The batch-64 opening is unchanged.

All 440 selected, independent and fresh-process files match: 110 pixel-exact crops,
107 raw OCR outcomes, 100 text blocks, 321 reading rows, 321 regional fragments and
1,902 current typed ranges. Earlier-native title, author, group and incoming paragraph
ranges validate against their original package. Three original visuals retain one literal
caption. The caret table preserves 21 rows and 42 cells; the file directory preserves
three rows and six cells. Ten code blocks retain eight prototypes, two examples,
eleven source regions and 21 physical rows. Seven joins preserve seven boundaries,
including the search example on 450–451. Editor 박재곤 remains separate from author 최권택.

Twelve source candidates and seventeen printed anomalies remain explicit, including
endPMULTI_BLOCK], EK_NPREWORD, TDC::ExtTExtOut and the table's pso spelling. The search
example's English note remains without an invented comment prefix. Two pre-OCR maps
retain 107 margin adjustments. One timed source pass, zero OCR retries, zero post-OCR
crop changes and zero within/post-pass text changes. The mapping prototype-count correction
and failed verifier-preparation attempt are retained; neither changes package bytes.

All 44 invalid cases reject. All 55,596 earlier July files, thirty core modules,
seventeen selected frozen adapters and 72 classification pins remain exact. The unchanged
fresh 214-test batch-63 baseline is reused. Totals: 27 readable articles, one partial,
ten groups, seventeen references and 48 unresolved identities.

Next: actually assemble wordprocessor0055 across PDF 443–452 / printed 432–441 from
its two immutable natives. Preserve the PaintStatus = Draw / Caret처럼 physical wrap
with one LF, all original code, table cells, source uncertainties, credit and directory.
Groups 0051/0052 and ancestor 0043 remain incomplete. Whole-issue 560-page accounting,
cover and standalone JSON/assets closeout remain pending. Incomplete donated TOCs,
full proofreading, human acceptance, exact source bytes and execution remain explicit limits.

July batch 66 actually assembles complete wordprocessor0055 across PDF 443–452 /
printed 432–441. All 801 selected, independent and fresh-process files match,
including all 792 independently regenerated native files. Both original packages
and their creation-time metadata remain unchanged. The Draw / Caret처럼 identifier
wrap joins once with its physical LF; all other native text and reading order remain.

All 198 pixel-exact crops, 192 raw OCR outcomes, 171 source blocks and 170 current
blocks validate. The article retains 754 reading rows, 755 regional fragments,
71 prose paragraphs, six original visuals and one literal caption. All 4,586 projected
native occurrences include six earlier-native context ranges assigned to their original
owner; 9,291 current ranges and 42,090 scalar metadata values validate. Twenty-two code
blocks retain 24 regions, 103 physical rows, one blank, eight prototypes and fourteen
examples. Twenty join groups preserve 22 boundaries, including the original dropcap.

The 21-row caret table preserves 42 cells and two headers; the three-row directory
preserves six cells and two headers. Five schedule rows, three clipboard rules, six
tab steps and five deletion steps retain their contexts. Source author 최권택 remains
distinct from editor 박재곤. Forty-two source candidates and 52 printed anomalies remain
explicit. No source spelling, program syntax, omitted code or historical glyph is repaired.

All 67 invalid cases reject; 214 fresh PDF tests pass. All 56,981 earlier July files,
thirty core modules, seventeen prior selected adapters and 72 classification pins remain
exact. The new wordprocessor adapter is the eighteenth frozen adapter. One canonical task,
zero newly mapped pages, seven outside lookups, zero new OCR and zero source-correction
passes. No package revision was needed.

Totals: 28 readable articles, zero partials, ten groups, seventeen references and
48 unresolved identities. Groups 0051/0052 and ancestor 0043 remain incomplete.

Next: verify0056, 파워빌더로 인사관리 프로그램을[2] : 인사관리 프로그램 반석 다지기,
from its observed PDF 453 / printed 442 opening and source author 장태원. Establish
its complete extent before mapping at most six source pages. Preserve complete article0055,
its two immutable natives, all source uncertainty records and eighteen frozen adapters.
Whole-issue 560-page accounting, cover and standalone JSON/assets closeout remain pending.
Incomplete donated TOCs, full proofreading, human acceptance, exact source bytes and
execution remain explicit limits. No automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July 1995 PowerBuilder mapping/OCR stage

July batch 67 is in progress at a saved mapping/OCR stage. Direct source review verifies
PowerBuilder0056, 파워빌더로 인사관리 프로그램을[2] : 인사관리 프로그램 반석 다지기,
by 장태원, across PDF 453–458 / printed 442–447. The previous wordprocessor ending452
and next coordinator article459–460 are excluded. All six article pages fit one native;
source correction and package export have not started.

The selected map has 278 pixel-exact regions and 263 pinned raw Tesseract outcomes.
Fifteen original visuals include seven screenshots, four tables, title artwork, series
schedule, sidebar and ending emblem. Eleven literal captions are mapped separately.
Four tables retain 49 data rows, 173 cells including six explicit blank length cells,
and thirteen headers. Five schedule rows, five rules, seven position values, an independent
data-file essay and one Close(Parent) code row retain distinct contexts. Ten planned
join groups preserve thirteen boundaries. Author and editor credits remain separate.

Two retained pre-OCR maps record 262 margin adjustments and a table-order correction.
All 263 outcomes use pinned Tesseract OEM1/PSM6, one thread and 3000-pixel source rendering;
one code region uses eng and 262 other regions use kor+eng. Zero retries. Empty raw drafts:
table1-01-type, table3-head-description, table3-10-type. Raw drafts are unreviewed and do not establish transcription fidelity.
All 57,818 earlier July files, thirty core modules, eighteen frozen adapters,
source, canonical queue, runtime and original ledger pins remain exact.

This is not a completed native or batch. Totals remain 28 readable articles, zero partials,
ten groups, seventeen references and 48 unresolved identities. Next: read all 263 drafts,
start one prospective source correction pass, validate the complete immutable native and
close batch67. Reuse saved OCR. Canonical0057 starts459 and needs its own extent review.
Groups0051/0052 and ancestor0043 remain incomplete. Whole-issue 560-page accounting,
cover and standalone JSON/assets closeout remain pending; incomplete donated TOCs,
full proofreading, human acceptance, exact source bytes and execution remain explicit limits.
Evidence: `archive/pdf/1995-07/restoration/batch-67/ocr-stage-audit.json`.

## 2026-11-07 — July PowerBuilder native complete

July batch 67 completes PowerBuilder0056, 파워빌더로 인사관리 프로그램을[2] : 인사관리 프로그램 반석 다지기, across PDF
453–458 / printed 442–447 as one immutable native. Source author 장태원, affiliation 한국토코넷트
SI팀장 and separate editor 박재곤 retain their printed roles. The previous wordprocessor
ending452 and next coordinator article459–460 remain excluded. No separate article assembly
is required.

All 1,076 selected, independent and fresh-process files match. The complete native preserves
278 pixel-exact crops, 263 original OCR outcomes, 250 text blocks, 485 reading rows, 486
regional fragments, 35 prose paragraphs and 2,718 typed ranges. Fifteen original visuals
retain eleven literal captions. Four tables retain 49 data rows, 173 cells including six
explicit blank length cells, and thirteen headers. Repeated fields and values retain their
own source occurrences.

Seven screenshots, an independent data-file essay, five series rows highlighting installment
two, five input rules and seven position/value pairs retain their contexts. The sole
Close(Parent) example has one physical code row and no added semicolon. Ten regional join
groups preserve thirteen boundaries, including the zero-separator introductory dropcap. The
conclusion, historical HiTEL ID:minpro contact, ending emblem and editor remain distinct.

Ten source candidates and ten printed anomalies remain explicit. Table1 토사일 and table3 퇴사일
stay distinct; printed DEPR_CODE, SCHOOL_NAMF, grammatical particles and the prose
attribution SQL are not repaired. Three empty OCR drafts were transcribed directly from
preserved scan crops. Two pre-OCR maps retain 262 margin adjustments and a table-order
correction. One prospectively timed source pass, zero OCR retries, zero post-OCR crop
changes, zero text refinements after first serialization and zero post-pass changes. One
failed verifier attempt used the wrong comment-list key; its corrected verifier and original
attempt are retained without package changes.

All 45 invalid cases reject. All 57,818 earlier July files, the 1,958 saved OCR-stage files,
thirty core modules, eighteen frozen adapters and 72 classification pins remain exact. The
unchanged fresh 214-test batch66 baseline is reused. Totals: 29 readable articles, zero
partials, ten groups, seventeen references and 47 unresolved identities. Groups0051/0052 and
ancestor0043 remain incomplete.

Next: verify0057, 코디네이터 '창사랑' 제작[4] : 문서 이미지의 마무리, by 박재홍, from the observed PDF459 /
printed448 opening. Establish its actual complete extent before mapping at most six pages.
Preserve the complete PowerBuilder native and all earlier evidence. Whole-issue 560-page
accounting, cover and standalone JSON/assets closeout remain pending. Incomplete donated
TOCs, full proofreading, human acceptance, exact encoded source bytes and execution remain
explicit limits. No automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July 1995 coordinator opening mapping/OCR stage

July batch 68 is in progress at a saved mapping/OCR stage. The saved source review
verifies coordinator0057, 코디네이터 '창사랑' 제작[4] : 문서 이미지의 마무리,
by 박재홍, across PDF 459–469 / printed 448–458. This bounded opening covers
459–464 only; final 465–469 and actual assembly remain separate. Previous 458,
the lower 469 advertisement, full-page 470 advertisement and next xBase 471–472
remain outside the selected article scope. Nine outside-map pages were inspected.

All six revised opening overlays and enlarged code/diagram crops were reviewed
before recognition. Two retained maps record 132 pre-OCR margin adjustments.
All 140 selected region crops are pixel-exact; 133 raw Tesseract outcomes and their
settings are pinned. Twenty-three code regions use eng; 110 other text regions use
kor+eng, with OEM1/PSM6, one thread and 3000-pixel source rendering. Zero retries.
Empty raw drafts: diagram1-a-last, diagram2-left-first, diagram2-right-last. Source correction and package export have not started.

Seven original visuals retain title artwork, schedule, two class hierarchies,
one screenshot and two numbered diagrams. Three literal captions, 34 diagram labels,
five schedule rows and 23 declaration/prototype/structure/macro regions remain
separate. Eight planned prose groups retain eleven local boundaries. The outgoing
endCursorPosition paragraph continues 464→465 and awaits actual assembly.
Printed tapSize, structure punctuation, identifiers and physical wraps must be
reviewed literally; raw drafts do not establish transcription fidelity.

All 61,146 earlier July files, thirty core modules, eighteen frozen
adapters, source, canonical queue, runtime and original ledger pins remain exact.
This is not a completed native or batch. Totals remain 29 readable articles, zero
partials, ten groups, seventeen references and 47 unresolved identities.
Next: read all 133 drafts, start one prospective source correction pass, export and
validate the opening partial native, then finish batch 68. Reuse saved OCR.
Remaining 465–469, actual assembly, remaining canonical work, whole-issue 560-page
accounting, cover and standalone JSON/assets closeout are pending. Incomplete
donated TOCs, full proofreading, human acceptance, original encoded bytes and
execution remain explicit limits. No automatic CD3 association or reader work.
Evidence: `archive/pdf/1995-07/restoration/batch-68/ocr-stage-audit.json`.

## 2026-11-07 — July coordinator opening native complete

July batch 68 completes the opening partial native for coordinator0057, 코디네이터 '창사랑' 제작[4] :
문서 이미지의 마무리, across PDF 459–464 / printed 448–453. Source author 박재홍 and affiliation 서강대학교
전자계산학과 retain their printed roles. Full extent 459–469 is verified, but final 465–469 and
actual assembly remain separate. Previous PowerBuilder458, the lower469 advertisement,
full-page470 advertisement and next xBase471–472 are excluded from the selected article
scope.

All 548 selected, independent and fresh-process files match. The opening preserves 140
pixel-exact crops, 133 original OCR outcomes, 122 text blocks, 405 reading rows, 406
regional fragments, 51 prose paragraphs and 2,458 typed ranges. Seven original visuals
retain title artwork, schedule, two class hierarchies, one screenshot and two numbered
diagrams; three literal captions remain separate. Thirty-four diagram labels retain
individual source occurrences, including repeated text fragments. Graphic dotted guide lines
remain in the original diagrams.

Twenty-three code regions retain 30 physical rows and zero blank rows, with individual
declaration/prototype/structure/macro contexts and explanatory prose links. Five schedule
rows highlight installment four. Eight regional groups preserve eleven boundaries, including
the zero-separator introductory dropcap. TextImage's printed cursor-range examples,
three-way text partition, two-column document, test-program scroll keys, source file
references and proposed Hangul writer retain their contexts. The outgoing endCursorPosition
paragraph remains incomplete at464 and awaits its465 continuation.

Fourteen source candidates and ten anomalies remain explicit. Printed tapSize,
ByteFrameTableImage, TEXIMAGE.HPP, the classTypeIs comma and the right/bottom versus
width/height discrepancy remain literal. The three square-looking structure delimiter pairs
retain bracket readings with explicit brace alternatives; expected C++ syntax does not
resolve the scan. Source macro wrapping has no added continuation backslash. Three empty OCR
drafts were transcribed directly from scan labels. Two retained pre-OCR maps record132
margin adjustments. One prospectively timed source pass, zero OCR retries, zero post-OCR
crop changes, zero text refinements after first serialization and zero post-pass changes.

All 44 invalid cases reject. All 61,146 earlier July files, 1,030 saved OCR-stage files,
thirty core modules, eighteen frozen adapters and72 classification pins remain exact. The
unchanged fresh214-test batch66 baseline is reused. Totals:29 readable articles, one
partial, ten groups, seventeen references and46 unresolved identities. Groups0051/0052 and
ancestor0043 remain incomplete.

Next: restore coordinator0057 final PDF465–469 / printed454–458 as a separate immutable
native, then actually assemble459–469. Reuse verified full-extent evidence and preserve
opening batch68-r01/coordinator-a. Retain the incoming464→465 prose boundary after
endCursorPosition이 실제의 값 and before 과 항상 일치하는 것은 아니다.; join only during actual assembly with
one LF. Final source includes the TextImage continuation, TextMap section, editor 박준상
and15-row file directory; exclude the lower469 book advertisement. Preserve72 classification
pins and18 frozen adapters. Then continue0058 and remaining July identities,560-page
accounting,cover and standalone JSON/assets closeout. Incomplete donated TOCs,full
proofreading,human acceptance,exact encoded source bytes and execution remain explicit
limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July 1995 coordinator final mapping/OCR stage

July batch 69 is in progress at a saved mapping/OCR stage for coordinator0057,
코디네이터 '창사랑' 제작[4] : 문서 이미지의 마무리, by 박재홍.
Full extent PDF 459–469 / printed 448–458 is verified. This final native covers
465–469 only; opening batch68-r01/coordinator-a remains immutable and actual
assembly is pending. Three outside-map views 464,470,471 retain the incoming
boundary, following advertisement and next xBase opening. The lower 469 book
advertisement is excluded.

All five original and revised overlays were reviewed before the first render.
Two maps retain 127 pre-OCR margin adjustments. The first process exited 143 during
rendering, before regional recognition; its page-only output and original preflight
record remain preserved. The enlarged target images in that combined tool result
were truncated and were inspected after termination, before recovery recognition;
interruption-recovery.json explicitly corrects the original preflight wording.
One render restart and zero OCR retries. All 129 selected crops are pixel-exact;
124 original Tesseract outcomes and settings are pinned. Twenty-five code regions
use eng and 99 other text regions use kor+eng, OEM1/PSM6, one thread and 3000-pixel
source rendering. Empty raw drafts: none. Source correction has not started.

Five original visuals retain a class hierarchy, diagram 3, screenshot 2, ending
emblem and 15-row file directory. Two literal captions, 14 diagram labels, 30 data
cells,two column headers and editor 박준상 remain separate. Seven planned local
prose groups retain seven boundaries. The incoming endCursorPosition paragraph
continues 464→465 and joins only during actual assembly. Literal code punctuation,
identifier spelling,physical wraps and directory rows require direct source review.

All 62,884 earlier July files, thirty core modules,eighteen frozen
adapters,source,canonical queue,runtime and original ledger pins remain exact.
This is not a completed native or batch. Totals remain 29 readable articles,one
partial,ten groups,seventeen references and46 unresolved identities.
Next: read all 124 drafts,start one prospective source correction pass,export and
validate the final partial native,then finish batch 69 and actually assemble 459–469.
Reuse saved OCR. Remaining July identities,560-page accounting,cover and standalone
JSON/assets closeout remain pending. Incomplete donated TOCs,full proofreading,
human acceptance,original encoded bytes and execution remain explicit limits.
No automatic CD3 association or reader work.
Evidence: `archive/pdf/1995-07/restoration/batch-69/ocr-stage-audit.json`.

## 2026-11-07 — July coordinator final native complete

July batch 69 preserves coordinator0057 final PDF 465–469 / printed 454–458 as a second
immutable native. The complete source extent 459–469 is now preserved across two packages;
actual assembly remains required. Opening batch68-r01/coordinator-a is unchanged. The lower
469 book advertisement, full-page 470 advertisement and next xBase opening 471 remain
excluded.

All 510 selected, independent and fresh-process files match. The final native retains 129
pixel-exact crops, 124 original OCR outcomes, 117 blocks, 343 reading/regional rows, 41
prose paragraphs and 2,400 typed ranges. Five original visuals preserve the TextMap class
hierarchy, three-column diagram, TESTTEXT screenshot, ending emblem and file directory. Two
captions and fourteen diagram labels retain their distinct occurrences, including the
repeated 92 and 152 dimensions.

Twenty-five code regions retain 37 physical rows and zero blank rows. Every declaration,
prototype and overload example keeps its explanation. Seven local prose groups retain seven
boundaries. The fifteen directory rows retain thirty cells and two headers; the disk/service
heading stays literal without a CD3 association. Source author 박재홍 remains in the earlier
native; final editor 박준상 is separately indexed. The incoming endCursorPosition paragraph
remains unjoined until assembly.

Fourteen source candidates and ten anomalies remain explicit, including Is/ls and filename
glyphs, printed declaration commas, const destination qualifiers, CURSOR _POSITION spacing,
메지지, directory WriteTextOn capitalization and TXTIMAGE.HPP versus the opening TEXIMAGE.HPP.
No program syntax or source wording was repaired. Two pre-OCR maps retain 127 margin
adjustments. The terminated first render and its timing clarification remain preserved; one
render restart preceded all recognition. Zero OCR retries, one prospectively timed source
pass, zero post-OCR crop changes, zero text refinements after first serialization and zero
post-pass changes.

All 45 invalid cases reject. All 62,884 earlier July files, 952 saved OCR-stage files,
thirty core modules, eighteen frozen adapters and 72 classification pins remain exact. The
unchanged fresh 214-test batch66 baseline is reused. Totals: 29 readable articles, one
partial, ten groups, seventeen references and 46 unresolved identities. Groups0051/0052 and
ancestor0043 remain incomplete.

Next: actually assemble coordinator0057 across PDF 459–469 / printed 448–458 from immutable
coordinator-a(batch68-r01) and coordinator-b(batch69-r01). Independently regenerate and
preserve all 1,058 native files. Join a.invalid-explain-a to b.invalid-explain-b with one LF
after endCursorPosition이 실제의 값 and before 과 항상 일치하는 것은 아니다. Retain all 269 crops,257 raw OCR
outcomes,239 native blocks,748 reading rows,749 regional fragments,4,858 native typed
ranges,twelve original visuals,five captions,48 diagram labels,48 code regions and67
physical code rows. Preserve five schedule rows,15 directory rows/30 cells/two headers,15
local groups/18 boundaries,28 source candidates and20 anomalies. Earlier-native
title/author/group/incoming ranges in b belong to a and must not project as b current text.
Author 박재홍 and editor 박준상 remain distinct. Exclude lower469 book advertisement and470 full
advertisement;next0058 opens471. Validate actual assembly before marking0057 readable.
Groups0051/0052 and ancestor0043 remain incomplete. Preserve72 classification pins and18
frozen adapters. Then continue0058 and remaining July identities,560-page accounting,cover
and standalone JSON/assets closeout. Incomplete donated TOCs,full proofreading,human
acceptance,exact encoded source bytes and execution remain explicit limits. No automatic CD3
association,reader rebuild or deployment.

July batch 70 actually assembles complete coordinator0057, 코디네이터 '창사랑' 제작[4] :
문서 이미지의 마무리, across PDF 459–469 / printed 448–458. All 1,067 selected,
independent and fresh-process files match, including all 1,058 independently regenerated
files from the two immutable natives. The endCursorPosition explanation joins 464→465
with one LF; no source text, raw OCR or correction changes.

All 269 pixel-exact crops, 257 OCR outcomes, 239 original blocks in 238 assembled blocks,
twelve original visuals, five captions, 748 reading rows and 749 regional fragments
validate. All 4,865 native typed occurrences project, including seven earlier-native
ranges in the final package that belong to the opening package. The assembly validates
9,889 current ranges and 45,100 scalar values. Original native metadata and historical
partial flags remain preserved with external complete-article dispositions.

Forty-eight literal code regions retain 67 physical rows and zero blank rows. Three
section contexts, six diagram contexts, three class hierarchies and 48 diagram labels
retain source order and roles. Five schedule rows, two test-program screenshot contexts,
fifteen directory rows, thirty data cells and two headers remain. Sixteen prose groups
retain nineteen boundaries, including the actual cross-native join. All 28 source
candidates and twenty anomalies remain explicit; printed commas, square-looking
delimiters, filename differences and macro line wrapping are not repaired. Source author
박재홍 and editor 박준상 remain distinct. The lower469 book advertisement, full-page470
advertisement and next article opening471 are excluded.

All sixty invalid cases reject; 214 fresh PDF tests pass. All 64,494 earlier July files,
thirty core modules, eighteen prior frozen adapters and 72 classification pins remain
exact. The new coordinator adapter is the nineteenth frozen adapter. One canonical task,
zero mapped pages, six outside lookups, zero new OCR and zero source correction passes.
Totals: 30 readable articles, zero partials, ten groups, seventeen
references and 46 unresolved identities. Groups0051/0052 and ancestor0043 remain incomplete.

Next: verify0058, 임지열의 xBase 랩 : 패러독스, 비주얼 폭스프로, 비주얼 오브젝트 분석[2] :
폼과 테이블 처리, from observed PDF471 / printed460, source author 임지열. Establish the full
extent from its opening, continuities and ending before mapping at most six pages in the
next native. Then continue remaining July identities, 560-page accounting, cover and
standalone JSON/assets closeout. Incomplete donated TOCs, full proofreading, human
acceptance, exact original encoded bytes and execution remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July 1995 xBase opening mapping/OCR stage

July batch 71 is in progress at a saved mapping/OCR stage for xBase0058,
임지열의 xBase 랩 : 패러독스, 비주얼 폭스프로, 비주얼 오브젝트 분석[2] : 폼과 테이블 처리.
The source title is 폼과 테이블 처리; the source subtitle orders the products differently
from the canonical title. Author 임지열 has a separate portrait and biography.
All fifteen source views470–484 were directly reviewed. Full article extent471–479 /
printed460–468 is verified, ending with separate editor 홍동선 and an ending emblem.
Previous470 and following480 are advertisements. The distinct CCC/Manager article
opensPDF481/printed472; the earlier PDF-minus11 offset must not be extrapolated.
Current opening471–476 is six pages; final477–479 and actual assembly remain separate.
Nine outside-map pages were inspected.

All six original and revised overlays, both enlarged tables and both enlarged code
crops were reviewed before OCR. Two retained maps record105 pre-OCR margin adjustments.
All177 selected crops are pixel-exact;166 raw Tesseract outcomes and settings are pinned.
Two code regions use eng;164 other regions use kor+eng, OEM1/PSM6, one thread and
3000-pixel source rendering. Zero retries. Empty raw drafts: table2-label-01.
Source correction and package export have not started; raw outcomes do not establish fidelity.

Eleven original images retain title artwork, author portrait, seven screenshots and two
comparison panels. Nine captions remain separate. The tables retain73 nonblank cell
occurrences, including merged labels and eight headers, plus one explicit blank cell.
Their physical row order is recorded without duplicating merged labels. Seventeen task
items, three integrity rules and the independent pullquote retain their separate scopes.
Nine planned prose groups retain eleven boundaries; the opening dropcap joins without
an inserted separator. Two code examples require literal physical-row and blank-row
review. Table2's printed UINQUE and code spacing must not be repaired from syntax.
Page477 starts the CA-VO subsection; no prose join is required across476→477.

All 65,599 earlier July files, thirty core modules, nineteen frozen
adapters, source, canonical queue, runtime and original ledger pins remain exact.
All72 classification pins remain unchanged; the fresh214-test batch70 baseline is reused.
This is not a completed native or batch. Totals remain30 readable articles, zero partials,
ten groups, seventeen references and46 unresolved identities.
Next: read all 166 drafts, start one prospective source correction pass, export and
validate the opening partial native, then finish batch71. Reuse saved OCR.
Remaining477–479, actual assembly, remaining canonical work, whole-issue560-page accounting,
cover and standalone JSON/assets closeout remain pending. Incomplete donated TOCs,
full proofreading, human acceptance, original encoded bytes and execution remain explicit
limits. No automatic CD3 association, reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-71/ocr-stage-audit.json`.

## 2026-11-07 — July xBase opening native complete

July batch 71 completes the opening partial native for xBase0058, 임지열의 xBase 랩 : 패러독스, 비주얼
폭스프로, 비주얼 오브젝트 분석[2] : 폼과 테이블 처리, across PDF471–476 / printed460–465. The source subtitle
orders the products differently from the canonical title. Source author 임지열 and affiliation
임지열 Xbase 연구소 retain their printed roles. Full extent471–479 / printed460–468 is verified;
final477–479 and actual assembly remain separate.

All684 selected, independent and fresh-process files match. The opening preserves177
pixel-exact crops,166 original OCR outcomes,155 text blocks,426 reading rows,427 regional
fragments,35 main-prose paragraphs and 2,186 typed ranges. Eleven original visuals retain
title artwork, author portrait, seven screenshots and two comparison panels; nine literal
captions remain separate. The independent biography, four book-title occurrences and
two-paragraph pullquote remain outside main prose.

Two comparison tables preserve73 nonblank cell occurrences, including eight headers and six
merged group labels, plus one explicit blank cell. Fifteen data rows retain45 product-value
cells; repeated circle/cross glyphs stay attached to their individual source cells, without
inferred booleans. Physical reading order prints each merged label once. Seventeen product
tasks and three integrity rules retain their separate list contexts. Nine regional groups
preserve eleven boundaries, including the zero-separator introductory dropcap. Twelve
section contexts and seven screenshot/explanation associations remain.

Two code examples retain12 physical rows, including two blank rows, with literal tokens,
listing offsets and explanatory prose links. Printed UINQUE, 가이즈, 없는, 그림에 떡이다. and 한 레코드로
스킵한다. remain unrepaired; five uncertain readings are explicitly recorded. Two retained
pre-OCR maps record105 margin adjustments. One prospectively timed source pass, zero OCR
retries, zero post-OCR crop changes, zero text refinements after first serialization and
zero post-pass changes.

The original export built two matching packages before its metrics recorder failed because a
table row-span variable shadowed the regional-row list. A separate recovery script validated
those existing outputs and recorded the correct427 regional fragments without changing
source, OCR, corrections, recipe or packages. The failed script and failure evidence remain.
A retained first verifier used the first matching quoted label instead of its actual
repeated occurrence; only the verifier was corrected. All52 invalid cases now reject.

All65,599 earlier July files,1,272 saved OCR-stage files,thirty core modules,nineteen frozen
adapters and72 classification pins remain exact. The unchanged fresh214-test batch70
baseline is reused. Totals:30 readable articles, one partial, ten groups, seventeen
references and45 unresolved identities. Parent forum0043 remains incomplete.

Next: restore xBase0058 final PDF477–479 / printed466–468 as a separate immutable native,
then actually assemble471–479. Preserve opening batch71-r01/xbase-a and reuse verified
full-extent evidence. Page477 starts the CA-VO subsection; no prose join is required
across476→477. Final source includes the remaining code and screenshots, two concluding
sections, ending emblem and separate editor 홍동선. Exclude following480 advertisement. The
next distinct CCC/Manager article opensPDF481/printed472; do not extrapolate the earlier
PDF-minus11 offset. Preserve72 classification pins and19 frozen adapters. Then continue the
remaining July identities,560-page accounting,cover and standalone JSON/assets closeout.
Incomplete donated TOCs,full proofreading,human acceptance,exact encoded source bytes and
execution remain explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July xBase final native complete

July batch 72 preserves xBase0058 final PDF 477–479 / printed 466–468 as a second immutable
native. The complete source extent 471–479 is now preserved across two packages; actual
assembly remains required. Opening batch71-r01/xbase-a is unchanged. The full-page 480
advertisement and next CCC/Manager opening 481 / printed 472 remain excluded. No prose join
is needed at 476→477, where the CA-VO subsection starts.

All 185 selected, independent and fresh-process files match. The final native retains 47
pixel-exact crops, 43 original OCR outcomes, 39 blocks, 189 reading/regional rows, 26 prose
paragraphs and 1,203 current typed ranges, plus eleven earlier-native context occurrences.
Four original visuals preserve screenshots 8–10 and the ending emblem; three literal
captions remain separate. Earlier screenshot references 4/5 point to the opening native. The
final editor 홍동선 remains distinct from source author 임지열.

Seven physical code regions retain six examples, 32 physical rows and zero blank rows. The
VFP append example joins 477→478 with one LF, preserving its five Korean identifier
occurrences and complete ordered listing. Three additional prose joins retain the Paradox
column continuation, closing discussion and final sentence. Code/explanation associations
preserve the assignment that the author explicitly describes as erroneous. Four section
contexts retain the earlier SKIP heading, table-reference section and two conclusions.

Four source candidates and four anomalies remain explicit, including 1/l shapes,
proportional spacing, printed PreformValidations, the kNotiifyName/kNotifyName mismatch, 필드에
값이 and 갖/을 wrapping. The OCR-omitted RETURN .F. line was restored from the scan; code syntax
and historical spelling were not repaired. Two pre-OCR maps retain 43 margin/ownership
refinements. The first map attempt rejected a header exclusion overlapping eligible code
before any map or OCR output was written; its failed script/evidence remain. A pinned local
OCR adapter changes only the language setting for two VFP code fragments containing Korean
identifiers; the other five code regions use eng, and all 36 other text regions use kor+eng.
Zero OCR retries, one prospectively timed source pass, zero post-OCR crop changes, zero
refinements after first serialization and zero post-pass changes.

All 47 invalid cases reject. All 67,754 earlier July files, thirty core modules, nineteen
frozen assembly adapters and 72 classification pins remain exact. The unchanged fresh
214-test batch70 baseline is reused; the local language override was checked against the
unmodified core implementation and its recorded settings. Totals: 30 readable articles, one
partial, ten groups, seventeen references and 45 unresolved identities. Parent forum0043
remains incomplete.

Next: actually assemble xBase0058 across PDF 471–479 / printed 460–468 from immutable
xbase-a(batch71-r01) and xbase-b(batch72-r01). Independently regenerate and preserve all 869
native files. No cross-native prose join is required. Retain all 224 crops, 209 raw OCR
outcomes, 194 native blocks, 615 reading rows, 616 regional fragments and 3,389 native
current typed ranges. The eleven earlier-native context occurrences in b belong to a and
must project against a. Preserve fifteen original visuals, twelve captions, ten numbered
screenshots, two tables with 73 nonblank cells and one blank cell, author
biography/portrait, independent pullquote, seventeen product tasks and three integrity
rules. Retain eight code examples across nine regions and 44 physical code rows including
two blank rows, thirteen local groups/fifteen boundaries, nine source candidates and nine
anomalies. Preserve the erroneous example context, Korean identifiers, code continuation,
printed identifier mismatch, source author 임지열 and separate editor 홍동선. Validate actual
assembly before marking0058 readable. Parent forum0043 remains incomplete. Preserve 72
classification pins, nineteen frozen assembly adapters and the batch72 local OCR adapter.
Then continue the remaining July identities, 560-page accounting, cover and standalone
JSON/assets closeout. Incomplete donated TOCs, full proofreading, human acceptance, exact
encoded source bytes and execution remain explicit limits. No automatic CD3 association,
reader rebuild or deployment.

July batch 73 actually assembles complete xBase0058, 임지열의 xBase 랩 : 패러독스, 비주얼
폭스프로, 비주얼 오브젝트 분석[2] : 폼과 테이블 처리, across PDF 471–479 / printed
460–468. Source author 임지열, affiliation 임지열 Xbase 연구소 and separate editor 홍동선
retain their roles. Both immutable natives remain unchanged. No cross-native join is
required: PDF477 begins the CA-VO subsection. Following advertisement480 and distinct
CCC/Manager opening481/printed472 remain excluded; pagination is verified locally.

All 878 selected, independent and fresh-process files match, including all 869 files from
two independently regenerated natives. All 224 pixel-exact crops, 209 raw OCR outcomes,
194 original/current blocks, 615 reading rows, 616 regional fragments and 61 main-prose
paragraphs validate. All 3,400 projected native metadata occurrences retain source owners,
including eleven earlier-native context occurrences from the final native that refer to the
opening native. All 6,878 current ranges and 30,887 scalar values validate. References from
the final pages to earlier screenshots 4/5 resolve to their original opening-native captions.

Fifteen original visuals retain twelve literal captions, ten numbered screenshots, title
artwork, author portrait, two tables and the ending emblem. The biography and independent
pullquote remain distinct. Two tables preserve 73 nonblank cells and one explicit blank,
eight headers, fifteen data rows, 45 product values and six merged labels. Repeated circle
and cross glyphs retain their individual cell occurrences. Seventeen product tasks and
three integrity rules remain. Thirteen local join groups preserve fifteen boundaries.

Eight code examples across nine physical regions retain 44 physical rows and two blank
rows. The existing VFP continuation across477–478 retains one LF and five Korean identifier
occurrences. The deliberately erroneous example, printed identifier mismatch, nine source
candidates and nine anomalies remain literal. All fifteen assembled section contexts are
complete; original native creation-time partial flags remain historical evidence.

All 69 invalid cases reject and all 214 fresh PDF tests pass. All 68,368 earlier July files,
thirty core modules, nineteen prior assembly adapters, the batch72 local OCR adapter and
72 classification pins remain exact. The xBase assembly adapter is the twentieth frozen
assembly adapter. One canonical task, zero newly mapped pages, six reused source lookups,
zero new OCR, zero source correction passes and zero metadata revisions.

Totals: 31 readable articles, zero partials, ten groups, seventeen references and 45
unresolved identities. Parent forum0043 and groups0051/0052 remain incomplete; no family
completion is inferred from this article assembly.

Next: review canonical headings0059 OS·애플리케이션 포럼 and0060 툴리뷰 as two bounded classification tasks, retaining their canonical hierarchy and verifying source evidence before assigning ownership. Then verify0061 CCC/Manager from its observed PDF481/printed472 opening and establish its actual extent before mapping at most six pages. Preserve complete xBase0058 article-xbase-r01 and both immutable natives. Groups0051/0052 and forum0043 remain incomplete pending separate family reconciliation. Retain72 classification pins,20 frozen assembly adapters and the batch72 local OCR adapter. Continue remaining July identities,560-page accounting,cover and standalone JSON/assets closeout. Incomplete donated TOCs,full proofreading,human acceptance,exact original encoded bytes and execution remain explicit limits. No automatic CD3 association,reader rebuild or deployment.

July batch 74 classifies OS·애플리케이션 포럼0059 and 툴리뷰0060 as non-owning
canonical groups. Heading0059 retains five direct children and 33 descendants;0060
retains its two article children0061/0062. Neither heading receives a body, article
package, source author or inherited folio. The other 32 descendant outcomes under0059
remain unresolved, including uncertain bundle/subtopic kinds. Classification does not
complete either family, and all original canonical titles and parent links remain.

The directly reviewed CCC/Manager opening is PDF481/printed472, with source author
박진성;CodeView opens489/480, with source author 이상훈. Both carry 툴리뷰. The CCC/Manager
continuation482/473 instead carries 프로그래밍포럼. This printed banner differs from the
canonical OS·애플리케이션 포럼 label and remains literal without reparenting either article.
No standalone canonical OS banner was observed in these five reviewed pages;this is not
a whole-issue absence claim. Prior xBase ending479 and advertisement480 remain excluded.
Neither article's full extent is established by the later opening.

All fifteen selected r02, independent and fresh-process classification files match.
Twelve classification crops are pixel-exact across three mapped evidence pages;two
additional boundary pages are lookups. A retained pre-export map revision widens the
CCC title's right margin and records bracket spacing after visual review. One retained
metadata revision clarifies that the two tool-review articles are included in the 32
unresolved descendants, not additional to them. All source readings, pixels, structured
hierarchy and group semantics remain unchanged between exports. Original r01 is retained.
No OCR, recognition retries, body transcription or source correction pass was required.

All 54 invalid cases reject. All 69,283 earlier July files, thirty core modules, twenty
frozen assembly adapters, the local batch72 OCR adapter and 72 earlier classification
pins remain exact. The unchanged fresh 214-test batch73 baseline is reused. Three new
classification pins bring the issue requirement to 75. Totals: 31 readable articles,
zero partials, twelve groups, seventeen references and 43 unresolved identities.

Next: verify article0061 CCC/Manager complete source extent from observed PDF481/printed472 opening and482/473 continuation. CodeView0062 opens489/480,but that alone does not establish0061 ending. Review the boundary and interior continuity,then restore an opening native of at most six newly mapped pages. Preserve source author 박진성,the literal 프로그래밍포럼 continuation banner and canonical OS·애플리케이션 포럼 hierarchy. Retain75 classification pins,20 frozen assembly adapters and the batch72 local OCR adapter. Groups0051/0052,forum0043 and the new0059/0060 families require separate reconciliation. Continue remaining July identities,560-page accounting,cover and standalone JSON/assets closeout. Incomplete donated TOCs,full proofreading,human acceptance and exact source bytes remain explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July 1995 CCC/Manager opening mapping/OCR stage

July batch 75 is in progress at a saved mapping/OCR stage for CCC/Manager0061,
해외 인기 툴을 만난다[4] : PVCS와 겨루는 버전 컨트롤 시스템 CCC/Manager.
Full extent PDF481–487 / printed472–478 is verified from ten reviewed source pages.
Source author 박진성 remains distinct from ending editor 정인성. The conclusion ends
above an unrelated recruitment advertisement on487;488 is a full-page advertisement,
and distinct CodeView opens489/480. Previous480 is also an advertisement. The printed
프로그래밍포럼 continuation banner remains literal;canonical OS·애플리케이션 포럼 hierarchy
is unchanged. Current opening481–486 is six pages;final487 and assembly remain separate.
Four outside-map pages were inspected. Prose continues486→487 with a physical newline;
no word splicing is authorized.

The six original and second-map overlays,three enlarged example crops and all twelve
third-map changed regions were directly inspected. Three retained maps record112
pre-OCR region adjustments,including a new fragment to isolate market prose from the
pullquote and top-margin repairs to retain complete first-line strokes. The first
refinement attempt stopped on a new-region lookup error before writing the selected
map;its script and failure record remain. Selected map is `ccc-a/map-r03.json`;
`map-original.json` and `map.json` remain earlier versions. All100 selected crops are
pixel-exact;94 original Tesseract outcomes and settings validate. Three example regions
use eng;91 other text regions use kor+eng,OEM1/PSM6,one thread and3000-pixel rendering.
Zero retries and no empty raw drafts. No source correction or package export has started.

Six original screenshots retain five numbered captions and one uncaptioned opening
screen. Nine workflow steps,an independent pullquote and product/contact box remain
separate. The three examples have16 visible physical rows,including eleven circled
explanatory markers in the delta listing;these require literal review without syntax
repair. Ten planned local groups retain thirteen boundaries,including a zero-separator
dropcap join and workflow continuations across columns/pages.

All 69,354 earlier July files,thirty core modules,twenty frozen assembly
adapters,the batch72 local OCR adapter,75 classification pins and source/TOC/queue/runtime
pins remain unchanged. The unchanged fresh214-test batch73 baseline is reused.
This is an in-progress stage,not a completed native or checkpoint. Totals remain31
readable articles,zero partials,twelve groups,seventeen references and43 unresolved.

Next: read all 94 drafts,then start one prospective source correction pass,export and
validate the opening partial native and finish batch75. Reuse the saved OCR and selected
third map. Final487,actual assembly,remaining canonical work,family reconciliation,
whole-issue560-page accounting,cover and standalone JSON/assets closeout remain pending.
Incomplete donated TOCs,full proofreading,human acceptance,original encoded bytes and
execution remain explicit limits. No automatic CD3 association,reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-75/ocr-stage-audit.json`.

## 2026-11-07 — July CCC/Manager opening native complete

July batch 75 completes the opening partial native for CCC/Manager0061, 해외 인기 툴을 만난다[4] :
PVCS와 겨루는 버전 컨트롤 시스템 CCC/Manager, across PDF481–486 / printed472–477. Full extent481–487 /
printed472–478 is verified; final487 and actual assembly remain separate. Source author 박진성
and affiliation 미국 에듀케이셔널 소프트웨어 대표 remain distinct from ending editor 정인성 on487. The literal
프로그래밍포럼 continuation banner differs from canonical ancestor OS·애플리케이션 포럼; canonical identity
and hierarchy remain unchanged.

All391 selected, independent and fresh-process files match. The opening preserves100
pixel-exact crops,94 original OCR outcomes,81 text blocks,369 reading rows,370 regional
fragments,40 main-prose paragraphs and2,192 typed ranges. Six original screenshots retain
five literal numbered captions and one uncaptioned opening screen. The independent four-line
pullquote and five-field product box retain their contexts, including historical vendor,
telephone, fax, address and495-dollar price.

Nine workflow steps retain their circled markers and physical order. Step2 crosses columns,
step8 crosses pages, and step7 retains two paragraphs. Five feature contexts, nine main
sections and406 source fields validate. Ten local groups preserve thirteen boundaries,
including a zero-separator dropcap. The three literal examples retain16 physical rows
without blank rows. Eleven circled delta markers remain explanatory annotations separate
from command payloads; twelve prose references and nine numbered sample rows link to their
exact occurrences.

Printed forward/reverse-delta terminology, mixed-case filenames and awkward operational
wording remain unrepaired. Nine uncertainty occurrences retain ambiguous command glyphs,
narrow spaces, quotation marks, a vowel and an extra dot; original scans remain
authoritative. Three retained pre-OCR maps record112 adjustments. One prospectively timed
source pass includes the interruption and status inquiry in elapsed wall time. Zero OCR
retries, post-OCR crop changes, refinements after first text serialization or post-pass
changes. The earlier failed map-refinement attempt remains unchanged.

All54 invalid cases reject. All69,354 earlier July files,863 saved OCR-stage files,thirty
core modules,twenty frozen assembly adapters,the batch72 local OCR adapter and75
classification pins remain exact. The unchanged fresh214-test batch73 baseline is reused.
Totals:31 readable articles, one partial, twelve groups, seventeen references and42
unresolved identities. Groups0059/0060 remain incomplete.

Next: restore CCC/Manager0061 final PDF487 / printed478 as a separate immutable native, then
actually assemble481–487. Preserve opening batch75-r01/ccc-a and reuse verified full-extent
evidence. Join the outgoing components-engine paragraph across486→487 with one LF and no
word splice: current text ends 소스 and the next fragment starts 를 원하는 방향으로 변경시켰지만,. Preserve
the conclusion, author disclosure, contact details, ending emblem and separate editor 정인성;
exclude the lower-page recruitment advertisement and full-page advertisement488.
CodeView0062 opens489/480. Retain75 classification pins,20 frozen assembly adapters and the
batch72 local OCR adapter. Continue remaining July identities, family
reconciliation,560-page accounting,cover and standalone JSON/assets closeout. Incomplete
donated TOCs,full proofreading,human acceptance,exact encoded source bytes and execution
remain explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July CCC/Manager final native complete

July batch 76 preserves CCC/Manager0061 final PDF487 / printed478 as a second immutable
native. Full481–487 extent is now preserved across two packages; actual assembly remains
required. Opening batch75-r01/ccc-a remains unchanged. The incoming components-engine
paragraph continues486→487 with one LF, without word splicing. The lower487 recruitment
advertisement,488 full-page advertisement and489 CodeView opening remain excluded.

All52 selected, independent and fresh-process files match. The final native retains eleven
pixel-exact crops, ten original OCR outcomes, eight text blocks,38 reading/regional rows,
six prose paragraphs and212 current typed ranges, plus seven earlier-native context
occurrences. Two local groups preserve the conclusion's column continuation and the
disclosure's separately cropped final email row. The source author's former development
role, departure, independence and endorsement qualification retain their distinct ranges.
Historical telephone,fax,email and30-day trial claims remain literal and unverified.
Separate editor 정인성 remains distinct from source author 박진성 in the opening native.

An enlarged review found the ending emblem's left edge clipped. One figure-only crop repair
during the source pass expands its rectangle; the original crop,map and OCR evidence remain.
All ten text crops,raw text,TSV and original settings are byte-identical. A pinned local
builder accepts the changed map only after proving the single figure change and unchanged
text-region/OCR evidence; it retains the original recognition-map hash in every setting and
exports the original map,repair evidence and builder. Thirteen invalid map/provenance
variants reject. The thirty core modules remain unchanged.

Two pre-OCR maps record eleven top-margin adjustments; one post-OCR map records the single
figure repair. One prospectively timed source pass, zero recognition retries, zero text-crop
changes, zero refinements after text serialization and zero post-pass changes. Printed
소프툴사를/소프트툴사로 and 혼돈 remain unrepaired. Two export attempts failed on private metadata paths
before publishing any package; both scripts and logs remain. The selected metadata revision
changes only raw-review references to the copied bundle. A retained negative-test fixture
initially used the wrong count-field name; correcting the fixture required no builder or
package change.

All35 native semantic invalid cases and13 figure-repair invalid cases reject. All70,730
earlier July files,thirty core modules,twenty frozen assembly adapters,the batch72 local OCR
adapter and75 classification pins remain exact. The unchanged fresh214-test batch73 baseline
is reused, with targeted verification of the new local builder. Totals:31 readable articles,
one partial, twelve groups, seventeen references and42 unresolved identities.
Groups0059/0060 remain incomplete.

Next: actually assemble CCC/Manager0061 across PDF481–487 / printed472–478 from immutable
ccc-a(batch75-r01) and ccc-b(batch76-r01). Regenerate a with the core builder and b with the
pinned batch76 figure_repair_build.py using ccc-b/package-recipe-r02.json;preserve all443
native files and original OCR settings. Perform exactly one cross-native prose join from
a:components-engine-a to b:components-engine-b with LF and no word splice. Preserve111
crops,104 OCR outcomes,89 native text blocks,407 reading rows,408 regional fragments,2,404
native current typed ranges and seven earlier-native occurrences in b that belong to a.
Retain six screenshots,five captions,ending emblem,four-line pullquote,product/contact
box,nine workflow steps,three examples with16 physical rows and eleven circled
annotations,twelve prose annotation references,nine source candidates and eight source
anomalies. Preserve the author disclosure,contact details and separate editor;validate every
projected range and the repaired figure's provenance before marking0061 readable. Retain75
classification pins,20 frozen assembly adapters,the batch72 OCR adapter and batch76
figure-repair builder. Continue remaining identities including CodeView0062 on489/480,family
reconciliation,560-page accounting,cover and standalone JSON/assets closeout. Incomplete
donated TOCs,full proofreading,human acceptance,original encoded bytes and execution remain
explicit limits. No automatic CD3 association,reader rebuild or deployment.

July batch 77 actually assembles complete CCC/Manager0061, 해외 인기 툴을 만난다[4] :
PVCS와 겨루는 버전 컨트롤 시스템 CCC/Manager, across PDF481–487 / printed472–478.
All452 selected, independent and fresh-process files match, including all443 files
from the two independently regenerated immutable natives. Exactly one LF joins
components-engine prose across486–487, after 소스 and before 를 원하는 방향으로 변경시켰지만,.
No word or code-row splice occurs. Lower487 recruitment advertising,488 full-page
advertising and the distinct CodeView opening489/480 remain excluded.

All111 pixel-exact crops,104 original OCR outcomes,89 native blocks projected into88
assembled blocks,407 reading rows and408 regional fragments validate. All2,411 native
metadata occurrences, including seven earlier-native ranges held in b but belonging
to a, project into4,885 current ranges;21,950 scalar values are independently checked.
Forty-five prose paragraphs,ten complete sections and thirteen join groups retain
sixteen boundaries. Original source text and immutable creation-time flags remain.

Six original screenshots,five literal captions,the ending emblem,four-line independent
pullquote,product box,five feature contexts and two historical contact contexts retain
their roles. Nine circled workflow steps preserve the step2 column continuation,
step8 page continuation and step7's two paragraphs. Three separate examples retain16
physical rows and zero blank rows. Eleven circled delta annotations remain explanatory,
with twelve prose-marker occurrences and nine numbered sample rows. Printed terminology,
case and syntax remain unrepaired; nine source candidates and eight anomalies remain.
Source author 박진성 and affiliation remain distinct from editor 정인성. The author's
former role,departure,independence and endorsement qualification retain their ranges;
the historical contact details and30-day trial remain literal and unverified.

The final native's figure-only crop repair remains explicit. The first assembly attempt
stopped before publication because the standard segment reader required the current map
hash in original OCR settings. A frozen private reader retains all standard checks and
permits only the pinned final-native manifest, after the original guarded builder proves
the single emblem change,unchanged text crops/recognitions and original settings. Both
maps,repair evidence and builder remain among the52 final-native files. The earlier
thirteen invalid repair/provenance checks remain preserved. No core module was changed.
The second assembly export succeeds; its source adapter is required for reexport/check.
Three retained audit failures corrected fixture assumptions about ancestor order and the
source-backed trial-days field; neither adapter,source nor selected package changed.

All64 assembly invalid cases reject. All70,992 earlier July files,thirty core modules,
twenty frozen prior assembly adapters,the batch72 OCR adapter,the batch76 figure-repair
builder and75 classification pins remain exact. The new CCC adapter brings the assembly
adapter requirement to21. All214 fresh PDF regression tests pass. One canonical task,
zero newly mapped pages and five outside lookup pages remain within limits. No new OCR,
source correction or native metadata revision. Totals:32 readable articles,zero partials,
twelve groups,seventeen references and42 unresolved identities. Groups0059/0060 remain
incomplete; the overall July restoration goal is active.

Next: verify CodeView0062 from its observed PDF489/printed480 opening, source author
이상훈. Establish its actual ending and intervening continuity before mapping at most
six pages. Preserve article-ccc-r01,both immutable natives and all adapters/provenance.
Groups0059/0060,0051/0052 and forum0043 require separate family reconciliation. Continue
remaining identities,560-page accounting,cover and standalone JSON/assets closeout.
Incomplete donated TOCs,full proofreading,human acceptance,exact original encoded bytes
and execution remain explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July CodeView complete native

July batch 78 completes CodeView0062, 디버깅 툴 탐사[1] : 비주얼 C++가 선택한 디버거 코드뷰, across PDF489–494
/ printed480–485. All six pages are preserved in one complete native; no article assembly
remains. Source author 이상훈 and affiliation 휴먼컴퓨터 연구원 remain distinct from editor 박재곤. The
literal even-page 프로그래밍포럼 banner differs from canonical ancestor OS·애플리케이션 포럼; canonical
identity and hierarchy remain unchanged.

All 346 selected, independent and fresh-process files match. The article preserves 88
pixel-exact crops, 83 original OCR outcomes, 70 text blocks, 334 reading rows, 335 regional
fragments, 36 main-prose paragraphs and 1,591 typed ranges. Four original screenshots retain
four literal numbered captions. The ending emblem is a separate uncaptioned image. An
independent six-line pullquote and eight-field product box retain their contexts, including
five feature statements and historical vendor/telephone details.

The three broad diagnostic categories remain separate from five detailed circled categories.
Their markers and payloads retain exact occurrences, including four summary-marker
references. Eight section contexts, seven debugger commands, two keyboard shortcuts,
compiler options, window and run-mode descriptions retain their source roles. Ten local
groups preserve thirteen boundaries, including the zero-separator opening dropcap. The
literal C preprocessor/inline-assembly example retains three physical rows without blank
rows, plus separate prose explanations. Optio/ns, Win/Main and /D/_DEBUG physical line
breaks remain unchanged.

Printed Restore and 코드가 실행된다. remain unrepaired. Two independent __asm occurrences retain
underscore and spacing candidates; indentation and Unicode glyph representations do not
certify original encoded bytes. Three retained pre-OCR maps record 86 adjustments. One
prospectively timed source pass, zero OCR retries, post-OCR crop changes, refinements after
first serialization or post-pass changes. The conclusion and separate editor end on494 above
excluded advertising; PDF488 is advertising and495 opens a distinct VRML article.

All 56 invalid cases reject. All 71,490 earlier July files, thirty core modules, twenty-one
frozen assembly adapters, the batch72 local OCR adapter, batch76 figure-repair builder and
75 classification pins remain exact. The unchanged fresh 214-test batch77 baseline is
reused. One canonical task, six newly mapped pages and two outside lookup pages remain
within limits. Totals: 33 readable articles, zero partials, twelve groups, seventeen
references and 41 unresolved identities. Groups0059/0060,0051/0052 and forum0043 remain
incomplete.

Next: verify VRML0063 from its observed PDF495/printed486 opening, source author 최희창.
Establish the actual ending and intervening continuity before mapping at most six pages.
Preserve complete CodeView0062 batch-78-r01/codeview, CCC/Manager0061 article-ccc-r01 and
all immutable natives/adapters. Reconcile pending group families separately. Continue
remaining July identities,560-page accounting,cover and standalone JSON/assets closeout.
Incomplete donated TOCs,full proofreading,human acceptance,exact original encoded bytes and
execution remain explicit limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July VRML opening partial native

July batch 79 preserves the opening of VRML0063, 통신 : VRML과 함께 3차원 인터넷의 세계로, by 최희창(삼성전자
멀티미디어 연구소 네트워크 그룹), across PDF495–500 / printed486–491. Direct source review establishes the
complete article at495–501 /486–492, ending with editor 정인성. Final501 and actual seven-page
assembly remain separate checkpoints; the selected native is partial. Canonical parent0059
remains unchanged;0060 is not this article's parent.

All 481 selected, independent and fresh-process files match. The native preserves127
pixel-exact crops,115 original OCR outcomes,103 text blocks,357 reading rows,358 regional
fragments,32 main-prose paragraphs,five separate sidebar paragraphs and2,446 typed ranges.
Seven main screenshots and two sidebar screenshots retain separate numbering and literal
captions. Two original tables and the annotated WWWAnchor panel bring the total to twelve
original visuals and twelve captions.

The proposal table retains seven one-column rows. The site table retains six entries,twelve
semantic name/address cells and ten physical rows. Five requirements,four node
properties,twelve SF types,four MF types and four node categories retain exact source
occurrences. Fourteen historical URLs,one mailing-list address,filenames,three keyboard
commands and viewer/figure associations remain literal and unvisited. Ten local groups
retain twelve boundaries,including the opening dropcap and the sidebar VRweb column
continuation.

Three code regions retain34 physical rows without invented blank rows:the one-row node
grammar,28-row scene example and five-row WWWAnchor defaults. Two enum explanations and
three field/type associations remain separate. The complete page500 sidebar preserves three
browser sections,three authoring products and two screenshots without a new canonical child.
Printed Open Inventer,Applicaion,OrthograhicCamera,homespce.htm and the conflicting
prose/code shape descriptions remain unrepaired. Thirty-three occurrence-specific candidate
records expose filename,delimiter,numeric-spacing and quote uncertainty. Physical URL and
Texture2/Transform wraps remain unchanged.

Three retained pre-OCR maps record124 adjustments. All115 raw drafts preceded one source
pass;the prospective wall interval includes interruption and handoff time,not active effort.
Zero OCR retries,post-OCR crop changes,refinements after first serialization or post-pass
changes. Main page500 ends with a complete WWWInline paragraph before the independent
box;501 begins a new main paragraph,so no cross-native word or paragraph splice is needed.
PDF502 is advertising;503 opens a distinct article whose source byline 김효준 differs from the
canonical byline. Neither identity is rewritten.

All65 invalid cases reject. All72,618 earlier July files,thirty core modules,twenty-one
frozen assembly adapters,the batch72 local OCR adapter,batch76 figure-repair builder and75
classification pins remain exact. The unchanged fresh214-test batch77 baseline is reused.
One canonical task,six mapped pages and four outside lookup pages remain within limits.
Totals:33 readable articles,one partial,twelve groups,seventeen references and40 unresolved
identities. Groups0059/0060,0051/0052 and forum0043 remain incomplete.

Next: restore VRML0063 final PDF501 / printed492 as a separate immutable native, preserving
its WWWInline continuation,example2,concluding section,ending emblem and separate editor
정인성. Preserve opening batch-79-r01/vrml-a exactly. No incoming paragraph splice is required.
Then actually assemble495–501 in a separate checkpoint before marking0063 readable.
Reconcile pending group families separately;continue remaining July identities,560-page
accounting,cover and standalone JSON/assets closeout. Incomplete donated TOCs,full
proofreading,human acceptance,exact original encoded bytes and execution remain explicit
limits. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July VRML final native complete

July batch 80 preserves VRML0063 final PDF501 / printed492 as a second immutable native. The
full PDF495–501 / printed486–492 extent is now preserved across two packages; actual
assembly remains required. Opening batch-79-r01/vrml-a remains unchanged. Page501 starts a
new WWWInline paragraph, so no cross-native paragraph or word splice is needed. The
independent page500 sidebar is complete. Advertising on502 and the distinct Windows95
opening on503 remain excluded.

All 75 selected, independent and fresh-process files match. The final native retains 18
pixel-exact crops, 16 original OCR outcomes, 14 text blocks, 73 reading/regional rows, nine
prose paragraphs and 440 current typed ranges, plus eight earlier-native context
occurrences. The title, source author 최희창, affiliation, group/category labels, structure
heading and preceding main paragraph retain their original opening-package ownership. Two
local LF joins preserve the conclusion performance paragraph across columns and its
separately cropped final sentence row.

The original WWWInline format panel retains its literal example2 caption, separate format
heading and searchable five-row code. Three distinct field/type/default associations
preserve name, bboxSize and bboxCenter; repeated SFVec3f and zero defaults resolve to their
own source occurrences. Six candidate records expose delimiter, quote, zero-spacing and
specification-URL 1/l ambiguity. Physical URL and 렌더모픽/스 wraps remain unchanged. Historical
CD-ROM and VRML1.1/2.0 proposals, the quoted DOOM meets Home Shopping description, hardware
performance observations and corporate claims remain literal and unverified. The original
ending emblem and editor 정인성 remain separate from the source author.

One pre-OCR map required no adjustments. All 16 drafts were read before one prospectively
timed source pass. An initial transcription-script syntax error stopped before execution and
created no transcript files; that attempt remains preserved. The corrected script serialized
the 16 reviewed regions once. Zero recognition retries, crop changes, refinements after
serialization or post-pass changes. All 43 invalid cases reject. All 74,162 earlier July
files, thirty core modules, twenty-one frozen assembly adapters, the batch72 OCR adapter,
batch76 figure-repair builder and 75 classification pins remain exact. The unchanged fresh
214-test batch77 baseline is reused.

One canonical task, one newly mapped page and three outside lookup pages remain within
limits. Totals remain 33 readable articles, one partial, twelve groups, seventeen references
and 40 unresolved identities. Groups0059/0060,0051/0052 and forum0043 remain incomplete. The
next article’s source byline 김효준 differs from its canonical byline; this lookup does not
rewrite either identity.

Next: actually assemble VRML0063 across PDF495–501 / printed486–492 from immutable
batch-79-r01/vrml-a and batch-80-r01/vrml-b. Regenerate both with the standard builder and
their package-recipe.json files. Preserve all 556 native files, 145 crops, 131 OCR outcomes,
117 text blocks, 430 reading rows, 431 regional fragments and 2,886 current native typed
ranges. The eight inherited occurrences in b belong to a and must not project as b current
text. No cross-native paragraph merge is required. Preserve nine screenshots, two tables,
two annotated format panels, the ending emblem, thirteen captions, four code blocks with 39
physical rows, the complete sidebar, distinct list/table/field contexts, 39 candidate
records and seven source anomalies. Validate all projected ranges and source ownership
before marking0063 readable. Then review canonical operating-system heading0064 and
Windows95 article0065 from observed PDF503 / printed494, verifying actual extent and the
byline discrepancy. Continue remaining July identities, family reconciliation, 560-page
accounting, cover and standalone JSON/assets closeout. Incomplete donated TOCs, full
proofreading, human acceptance, original encoded bytes and execution remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.

July batch 81 actually assembles complete VRML0063, 통신 : VRML과 함께 3차원 인터넷의 세계로,
across PDF495–501 / printed486–492. Source author 최희창 and affiliation 삼성전자 멀티미디어
연구소 네트워크 그룹 remain distinct from editor 정인성. Canonical parent0059 and all original
identities remain unchanged. Both immutable natives are preserved exactly. No cross-native
paragraph or word merge is performed: the main paragraph and independent sidebar on500 are
complete, and501 begins a new WWWInline paragraph.

Both natives independently regenerate to all 556 original files. Selected, independent and
fresh-process assemblies match across 565 files. The complete article preserves 145 exact
crops, 131 OCR outcomes, 117 text blocks, 430 reading rows, 431 regional fragments, 41 main
prose paragraphs and five separate sidebar paragraphs. All 2,894 projected occurrences,
including eight earlier-native ranges held in b but owned by a, retain their source context.
The audit verifies 5,840 current ranges and 26,875 scalar metadata values. Original native
metadata and historical scope declarations remain unchanged, with explicit complete-assembly
dispositions.

Nine screenshots retain seven main numbers and restarted sidebar numbers1/2. Two tables,
two annotated format panels and the ending emblem bring the total to fourteen visuals and
thirteen literal captions. The proposal table retains seven rows; the site table retains six
entries, twelve semantic cells and ten physical rows. Five system requirements, four node
properties, twelve SF types, four MF types and four node categories retain their contexts.
Table, list and figure references resolve to their namespaced targets. Fifteen historical
URLs and one mailing-list address remain literal and unvisited.

Four code blocks retain39 physical rows with no invented blanks: node grammar, scene example,
WWWAnchor defaults and WWWInline defaults. Both format panels preserve distinct field/type
occurrences; repeated SFVec3f and zero defaults are not conflated. Twelve local join groups
retain fourteen boundaries, including the zero-separator opening dropcap. The complete
browser/authoring sidebar retains its three browser sections, three products, two screenshots
and VRweb column continuation. Thirty-nine candidate records and seven source anomalies
remain explicit; printed spelling, shape-description conflicts and physical URL/identifier
wraps are not repaired. Historical forecasts, hardware claims, source encoding and execution
remain unverified.

All72 invalid cases reject, including altered ownership, repeated field/default substitution,
wrong table/list references, sidebar renumbering, lost rows, invented joins and changed native
inputs. All214 fresh PDF tests pass. All74,402 earlier July files, thirty core modules,
twenty-one prior frozen assembly adapters, the batch72 OCR adapter, batch76 figure-repair
builder and75 classification pins remain exact. The new frozen VRML adapter brings the total
to twenty-two. One canonical task, zero newly mapped pages and five outside lookup pages
remain within limits. No new OCR, rendering or source correction was performed.

Totals:34 readable articles, zero partials, twelve groups, seventeen references and40 unresolved
identities. Groups0059/0060,0051/0052 and forum0043 remain incomplete; no family completion is
inferred from this article. PDF502 remains excluded advertising, and503 opens a distinct
Windows95 article. Its source byline 김효준 differs from the canonical byline and remains a
separate verification task.

Next: review canonical operating-system heading0064 against source evidence, preserving its
hierarchy and descendants. Then verify Windows95 article0065 from observed PDF503 / printed494,
including the source/canonical byline discrepancy; establish its actual ending and continuity
before mapping at most six pages. Preserve complete article-vrml-r01, both immutable VRML
natives and all twenty-two frozen assembly adapters. Reconcile pending families separately.
Continue remaining July identities, 560-page accounting, cover and standalone JSON/assets
closeout. Incomplete donated TOCs, full proofreading, human acceptance, exact original encoded
bytes and execution remain explicit limits. No automatic CD3 association, reader rebuild or
deployment.

July batch 82 classifies operating-system heading0064, 운영체제, as a non-owning group
under0059. Both distinct children0065 Windows95 and0066 Windows NT remain pending.
Their openings at PDF503/printed494 and511/502 carry the same operating-system and
forum headings; continuation504/495 repeats 운영체제. The group inherits no child
folio, author, pages or article body. VRML0063 remains a direct child of0059.

Fifteen selected, independent and fresh-process classification files match exactly.
Thirteen original crops retain the headings, titles, series, credits and folios.
All38 invalid ownership, hierarchy, discrepancy and coverage cases reject. All75,005
earlier July files, thirty core modules, twenty-two frozen assembly adapters,
the batch72 OCR adapter, batch76 figure builder and75 classification pins remain
unchanged. The unchanged214-test batch81 baseline is reused. One canonical task,
three mapped classification pages and three outside lookups stay within limits.
No OCR or source correction. One contact-sheet helper failed before producing an
image because it called a size tuple; the retained corrected helper succeeded
without changing the map or readings. All thirteen crops were directly inspected.

Source Windows95 credit 김효준 remains distinct from canonical 김훈. Its source
series says 프로그램 개발 환경, while the canonical series says 프로그래밍 환경.
Windows NT retains source authors 이기활, 이기황, 채윤호 and canonical 이기활 외 2인.
Neither canonical metadata nor source text is rewritten. PDF501 remains the VRML
ending and502 excluded advertising. Windows95's ending is observed on PDF510 /
printed501, with the independent 태스크와 프로세스 box, ending emblem and editor
박은숙. Endpoints alone do not prove the unreviewed505–509 interior continuity.

Totals:34 readable articles, zero partials, thirteen groups, seventeen references and39 unresolved
identities. Both0064 children and its family reconciliation remain pending, as do
families0059/0060,0051/0052 and forum0043. No family completion is inferred here.

Next: verify Windows95 article0065 interior continuity across PDF505–509 and recheck
its observed503/494 opening and510/501 ending, then restore an opening native of
at most six pages. Preserve the source/canonical byline and series distinctions,
the independent final-page box, complete article-vrml-r01, both VRML natives and
all twenty-two frozen assembly adapters. Reconcile pending families separately.
Continue remaining July identities, 560-page accounting, cover and standalone
JSON/assets closeout. Incomplete donated TOCs, full proofreading, human acceptance,
exact original encoded bytes and execution remain explicit limits. No automatic
CD3 association, reader rebuild or deployment.

## 2026-11-07 — July Windows95 opening partial native

July batch 83 preserves Windows95 article0065 opening PDF503–508 / printed494–499 as an
immutable partial native. Direct review of all eight source pages establishes the complete
extent at PDF503–510 / printed494–501. Final509–510 and actual assembly remain separate
checkpoints. The source title 개발자 긴급명령, 윈도우즈 95를 쫓아라, source author 김효준 and affiliation
remain distinct from canonical author 김훈. Source series 프로그램 개발 환경 remains distinct from
canonical 프로그래밍 환경; neither is rewritten.

All 343 selected, independent and fresh-process files match. The native preserves 85
pixel-exact crops, 83 original OCR outcomes, 72 text blocks, 436 reading rows, 437 regional
fragments and 2,517 typed ranges. Thirty-one main paragraphs and eleven sidebar paragraphs
retain separate ownership. Two original visuals preserve the decorative title artwork and
the technical diagram, with one literal caption and nine searchable diagram labels. Three
diagram connections retain the observed labels and direction without invented arrows.

The independent 도스에서 윈도우즈로 sidebar on505 and C++를 배워라 sidebar on506 remain complete within
the native, without new canonical children. Ten local joins preserve eleven boundaries,
including prose across the intervening full-page505 sidebar and the lower506 box. The
opening dropcap joins without added whitespace; all other local continuations use LF. Eight
main sections retain developer/user changes, mixed-bitness constraints, thunk types, API
migration and the printed Win32s<Win32c<Win32 relation.

Three separate C examples preserve four mapped regions and42 physical rows, with no invented
blank rows. The first example retains three Korean comment rows, three preprocessor
directives and its column continuation; the 16-bit and32-bit fragments remain independent.
Three omission rows remain literal. Printed swich(message), uParam, unmatched outer
parentheses, SendMes sage and Indepen dent remain unrepaired. Seven source-anomaly records
and21 occurrence-specific glyph candidates retain l/1, zero/O, delimiters, pause dots and
diagram-label uncertainty. No execution or character-perfect source-byte claim is made.

Two retained pre-OCR maps record83 adjustments. All83 raw drafts preceded one prospectively
timed source pass; zero OCR retries, post-OCR crop changes, refinements after first
serialization or post-pass changes. A new private OCR adapter changes only the
Korean-comment code allowlist from pinned batch72: dosbox-code-a uses kor+eng, the other
three code regions use eng, and79 other text regions use kor+eng. Original batch72 and all
core modules remain unchanged.

All53 invalid semantic cases reject. Two verification-script assumptions were corrected
against existing evidence: section headings use section-label, and draft count/read evidence
resides in separate records. Both failed verifier versions are retained; source text, OCR,
map and selected export were unchanged. All75,057 earlier July files, thirty core modules,
twenty-two frozen assembly adapters, the batch72 OCR adapter, batch76 figure builder and77
classification pins remain exact. The unchanged fresh214-test batch81 baseline is reused.
One canonical task, six mapped pages and four outside lookup pages remain within limits.

Totals:34 readable articles, one partial, thirteen groups, seventeen references and38
unresolved identities. Article0065 remains partial;0066 and family reconciliation remain
pending. Families0059/0060,0051/0052 and forum0043 also remain incomplete. Whole
July560-page accounting, cover and standalone JSON/assets closeout are still required.

Next: restore Windows95 article0065 final PDF509–510 / printed500–501 as a separate
immutable native. Preserve the incoming Win32 paragraph from508, the thread/critical-section
discussion, the independent 태스크와 프로세스 box, final 확장 완성형 지원에 대한 한 마디 section, ending emblem
and editor 박은숙. Then actually assemble503–510 with one explicit508→509 paragraph join before
marking0065 readable. Preserve batch-83-r01/win95-a and both local OCR adapters, all22
frozen assembly adapters and earlier evidence. Continue0066 from511, reconcile pending
families separately, then complete remaining July identities and issue closeout. Incomplete
donated TOCs, full proofreading, human acceptance, exact encoded source bytes and execution
remain explicit limits. No automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July Windows95 final native complete

July batch 84 preserves Windows950065 final PDF509–510 / printed500–501 as a second
immutable native. All eight source pages503–510 /494–501 now exist across two packages;
actual assembly remains required. Opening batch-83-r01/win95-a is unchanged. Page509
completes the previous Win32-standard paragraph, requiring one explicit LF join at assembly.
Page511 opens the distinct Windows NT article0066.

All129 selected, independent and fresh-process files match. The final native preserves31
pixel-exact crops,30 original OCR outcomes,27 text blocks,157 physical reading/regional
rows,19 main paragraphs,three sidebar paragraphs and754 current typed ranges, plus eight
earlier-native occurrences. Source title, series, author, affiliation, forum/category labels
and preceding paragraph retain their opening-package ownership. Source/canonical byline and
series discrepancies remain unresolved.

Three local LF joins retain the thread definition across509 columns, the synchronization
paragraph across510 columns around the sidebar, and the final Hangul paragraph with its
narrowly mapped last row. The whole shaded 태스크와 프로세스 box retains three paragraphs, including
its closing next-installment remarks. It remains independent without a new canonical
identity. The ending emblem and editor 박은숙 remain separate from prose and source author.

Four main section contexts retain Win32/OS2 comparisons, preemption and thread examples,
critical sections and synchronization, and the final Hangul-support opinion. Three
wordprocessor tasks, four synchronization objects, six critical-section terms, five deferred
topics and old/new API references resolve to exact occurrences. Printed MUTual EXclusion
capitalization, PM(Pre/sentation Manager), GetCurr/entTask() and 이/야기 physical wraps remain
literal. Five candidate records retain pause-dot,1/l,parentheses/zero and product-name vowel
uncertainty; printed 끔직한 and 멀지 감치 remain unrepaired. Historical technical claims,standards
and author predictions are not certified.

One pre-OCR map required no adjustments. All30 drafts preceded one prospectively timed
source pass;30 readings serialized once. Zero recognition retries,crop changes,refinements
after serialization or post-pass changes. All43 invalid semantic cases reject. All76,171
earlier July files,thirty core modules,twenty-two frozen assembly adapters,both local OCR
adapters,batch76 figure builder and77 classification pins remain exact. The unchanged
fresh214-test batch81 baseline is reused. No new local OCR adapter or pipeline change was
required.

One canonical task,two newly mapped pages and two outside lookup pages remain within limits.
Totals remain34 readable articles,one partial,thirteen groups,seventeen references and38
unresolved identities. Article0065 is still partial pending actual assembly;0066 and pending
family reconciliations remain unchanged. Whole July560-page accounting,cover and standalone
JSON/assets closeout remain required.

Next: actually assemble Windows950065 across PDF503–510 / printed494–501 from immutable
batch-83-r01/win95-a and batch-84-r01/win95-b. Regenerate both using the standard builder
and their package-recipe.json files. Preserve all472 native files,116 crops,113 OCR
outcomes,99 native blocks,593 reading rows,594 regional fragments and3,271 current native
typed ranges. Eight inherited ranges in b belong to a and must not project as current b
text. Join only a win32-standard-a to b win32-standard-b with LF;retain every other block
boundary,three independent sidebars,three original visuals,one caption,three code blocks/42
physical code rows,26 glyph candidates andnine source anomalies. Validate all projected
source ownership before marking0065 readable. Retain both local OCR adapters andall22 frozen
assembly adapters. Then verify0066 fromPDF511/printed502 and establish its actual extent.
Continue pending families,remaining July identities,560-page accounting,cover and standalone
JSON/assets closeout. Incomplete donated TOCs,full proofreading,human acceptance,exact
encoded source bytes andexecution remain explicit limits. No automatic CD3
association,reader rebuild ordeployment.

July batch 85 actually assembles complete Windows95 article0065 across PDF503–510 /
printed494–501. Both immutable natives remain unchanged. Source author 김효준 and source
series 프로그램 개발 환경 remain distinct from canonical 김훈 and 프로그래밍 환경. Editor 박은숙
retains a separate role. The only cross-native paragraph merge joins the Win32-standard
paragraph from508 to509 with one LF; no word or code-row splice is introduced.

All 472 native files regenerate exactly. Selected, independent and fresh-process assemblies
match across 481 files, preserving 116 pixel-exact crops, 113 original OCR outcomes, 99
source blocks in 98 assembled blocks, 593 reading rows and 594 regional fragments. All
3,279 projected native occurrences, including eight earlier-native ranges held in b but
owned by a, retain their source ownership. The audit checks 6,705 current ranges and
29,395 scalar metadata values. Historical native scope declarations remain unchanged with
explicit complete-assembly dispositions.

Three independent sidebars retain fourteen paragraphs, alongside 49 main prose paragraphs.
The decorative title artwork, technical diagram and ending emblem remain original images;
the diagram retains its literal caption, nine labels and three observed connections.
Three code examples preserve four mapped regions and 42 physical rows with no invented
blank rows, including three Korean comments, three preprocessor directives and three
omission rows. Fourteen join groups retain fifteen boundaries. The opening dropcap uses
an empty separator; other joins use LF. Eleven main sections retain their source order.
Twenty-six glyph candidates and nine source anomalies remain explicit and unrepaired.
Historical claims, source encoding and code execution remain unverified.

All 74 invalid cases reject. All 214 fresh PDF tests pass. All 76,569 earlier July files,
thirty core modules, twenty-two prior frozen assembly adapters, both local OCR adapters,
the batch76 figure builder and 77 classification pins remain exact. The new frozen Windows95
assembly adapter brings the total to twenty-three. One canonical task, zero newly mapped
pages and five outside lookup pages remain within limits. No new OCR, rendering, source
correction or metadata revision was required. Both original natives and all three assembly
exports pass; the first complete assembly audit passes.

Totals:35 readable articles, zero partials, thirteen groups, seventeen references and 38
unresolved identities. Article0066 and families0059/0064,0059/0060,0051/0052 and forum0043
remain pending; this assembly does not complete those families. Whole July560-page
accounting, cover verification and standalone JSON/assets closeout remain required.

Next: verify Windows NT article0066 from PDF511 / printed502, establish its actual ending
and interior continuity, then restore an opening native of at most six pages. Preserve
source authors 이기활, 이기황, 채윤호 and canonical 이기활 외 2인 without rewriting either.
Retain complete article-win95-r01, both immutable Windows95 natives, all twenty-three
frozen assembly adapters and both local OCR adapters. Reconcile pending families separately,
then continue remaining July identities, page accounting, cover and standalone closeout.
Incomplete donated TOCs, full proofreading, human acceptance, exact original encoded bytes
and execution remain explicit limits. No automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July 1995 Windows NT opening mapping/OCR stage

July batch 86 is in progress at a saved mapping/OCR stage for Windows NT article0066,
Win32의 전진기지 윈도우즈 NT. Direct review of PDF510–522 establishes the complete extent at
PDF511–519 / printed502–510. Source authors 이기활, 이기황, 채윤호 retain their affiliation,
연세대학교 한국어사전편찬실 기술개발부; canonical 이기활 외 2인 remains unchanged. Main prose ends
on517 with a separate ending emblem and editor 정인성. Its references, disk-file table and
OpenGL listing remain article-owned. The listing continues through519, where an original
illustration shares the page. PDF510 is the Windows95 ending,520 is advertising and521–522
show the distinct PnP article under 하드웨어. Current mapping covers511–516; seven other pages
are outside-map lookups. Final517–519 and actual article assembly remain separate stages.

All six initial overlays,131 text-crop margin strips,the complete title/dropcap and all
three original figures were directly inspected. Three retained maps record139 pre-OCR
adjustments:133 margin/frame changes followed by six top-edge corrections to exclude
neighboring-row fragments. All134 selected crops are pixel-exact. All131 original Tesseract
outcomes and settings validate, using kor+eng, OEM1/PSM6, one thread and3000-pixel rendering.
There is no code region in this opening native. Zero retries; 0 empty raw drafts.
No source correction or package export has started. One audit assertion incorrectly
expected the additional-adapter inventory to exclude the separately listed original.
The failed checker is retained; the corrected check verifies both distinct adapters.
Maps, OCR and source text were unchanged.

Two comparison tables retain original images and34 searchable physical rows, comprising
32 data rows and two header rows. Their116 data cells,seven header cells and two footnotes
require occurrence-specific source review. Three numbered development tasks retain their
separate explanations. The original OpenGL screenshot keeps its literal caption and title.
Ten planned local groups preserve eleven boundaries, including the zero-separator dropcap.
The conclusion continues516→517. Later listing pages518–519 repeat printed lines136–140;
that source repetition and all omission markers must remain, without inferred missing code.

All 77,087 earlier July files, thirty core modules, twenty-three frozen assembly
adapters, both local OCR adapters, the batch76 figure builder and77 classification pins
remain exact. The unchanged fresh214-test batch85 baseline is reused. This saved stage
changes no completed article outcome and does not close batch86. Totals remain35 readable
articles, zero partials, thirteen groups, seventeen references and38 unresolved identities.

Next: read all 131 drafts, then start one prospective source correction pass, export and
validate the opening partial native and finish batch86. Reuse the selected third map and
successful OCR. Preserve source table values, O/X marks, long double80/64, physical wraps,
all captions and source/canonical credits. Restore final517–519 separately, then assemble
the complete article. Pending family reconciliation, remaining identities, whole July
560-page accounting, cover and standalone JSON/assets closeout remain required. Incomplete
donated TOCs, full proofreading, human acceptance, original encoded bytes and execution
remain explicit limits. No automatic CD3 association, reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-86/ocr-stage-audit.json`.

## 2026-11-07 — July Windows NT opening native complete

July batch 86 now preserves Windows NT article0066 opening PDF511–516 / printed502–507 as an
immutable partial native. The verified full extent remains511–519 /502–510. Final517–519 and
actual article assembly are separate required checkpoints. The earlier saved mapping/OCR
stage remains unchanged.

All535 selected,independent and fresh-process files match. The package retains134
pixel-exact crops,131 original OCR outcomes,120 text blocks,417 reading rows,418 regional
row fragments and2,803 typed range occurrences. Fifty-one main prose paragraphs retain eight
main sections and thirteen subsections. Ten local join groups preserve eleven
boundaries,including the zero-separator opening dropcap. The conclusion remains explicitly
unfinished at516→517.

Two original table images retain34 searchable physical rows:32 data rows,116 data cells and
seven header cells. Every cell has its own source range. Six ruled support groups,two
footnote markers/bodies and current-table versus future-prose claims remain distinct.
Printed O/X marks andlong double80/64 remain literal. Three numbered development tasks
retain separate discussions;eleven control types and three NT adoption reasons resolve to
exact occurrences. The original OpenGL screenshot retains its literal caption and searchable
OpenGL 마소! title. All three figures have literal captions and explicit source associations.

Source title,authors 이기활,이기황,채윤호 and affiliation 연세대학교 한국어사전편찬실 기술개발부 remain separate from
unchanged canonical 이기활 외 2인. Forum/category labels and canonical0059/0064 hierarchy remain
unchanged. Eighty-one source-local candidates preserve repeated O/X,1/l/I and zero/O
occurrences. Seven literal anomaly notes retain printed particles,type sizes,product
capitalization and historical compatibility/support claims. PIXELFORMATDES/CRIPTOR and other
physical word wraps are not spliced. No historical claim,execution or original encoded bytes
are certified.

All131 drafts were read before one prospective source pass. Its wall interval spans an
interruption/status turn and is not active-review effort. First87 regions preceded the
interruption;remaining44 were appended after direct source review. All131 regional readings
were serialized once. Three pre-OCR maps retain139 adjustments. Zero recognition
retries,post-OCR crop changes,refinements after serialization or post-pass text changes.
All44 invalid semantic cases reject. One checker-only repair excluded captions from the
expected section heading/prose list;the failed script/log remain. Source text and package
were unchanged.

All77,087 earlier July files,1,154 saved mapping/OCR-stage files,thirty core
modules,twenty-three frozen assembly adapters,both local OCR adapters,batch76 figure builder
and 77 classification pins remain exact. The unchanged fresh214-test batch85 baseline is
reused. One canonical task,six newly mapped pages and seven outside lookup pages remain
within limits. Totals are35 readable articles,one partial,thirteen groups,seventeen
references and 37 unresolved identities. Only0066 changes outcome;pending families remain
incomplete.

Next: restore NT0066 final PDF517–519 / printed508–510 as a separate immutable native. Reuse
the saved whole-page source views and verified extent. Preserve the incoming conclusion with
an LF after 커맨드 라인,its separate final prose paragraph,ending emblem/editor 정인성,reference
box,disk-file table,OpenGL listing and original illustration. The listing repeats
printed136–140 across518→519;retain every physical occurrence,omission marker and literal
error without deduplication or syntax repair. Then actually assemble511–519 with the
explicit516→517 paragraph join. Preserve opening batch-86-r01/nt-a,77 classification pins,23
frozen assembly adapters,both local OCR adapters and the batch76 figure builder. Continue
remaining July identities,pending family reconciliation,560-page accounting,cover and
standalone JSON/assets closeout. Incomplete donated TOCs,full proofreading,human
acceptance,exact encoded bytes and execution remain explicit limits. No automatic CD3
association,reader rebuild or deployment.

## 2026-11-07 — July Windows NT final native complete

July batch 87 preserves Windows NT article 0066 final PDF517–519 / printed508–510 as a
second immutable native. All nine source pages 511–519 /502–510 now exist across two
packages; actual assembly remains required. Opening batch-86-r01/nt-a is unchanged. Page517
completes its incoming conclusion with a required LF join after 커맨드 라인. A separate final
paragraph, ending emblem and editor 정인성 conclude the prose; the listing continues through
519.

All 160 selected, independent and fresh-process files match. The final package retains 40
pixel-exact crops, 37 original OCR outcomes, 36 text blocks, 256 reading/regional rows and
5,327 current typed range occurrences, plus ten earlier-native occurrences. Two main prose
paragraphs remain separate from the disk table and reference box. One local LF join
preserves the final paragraph around its narrowly mapped ending row; the emblem is excluded
from prose.

The four-file disk table retains its original image, literal caption, four data rows, eight
data cells and two header cells. GLTEST.C, GLTEST.EXE, GLTEST.MAK and MAKEFILE retain their
exact roles. Historical disk number 3, 천리안, 나우누리 and go MASO do not establish a CD3
association or recovered file bytes. The independent 참고 자료 box retains eight books, two
CD-ROM references, three newsgroups and two URLs in four categories. Printed Jeffery, Hellen
and Osbourne McGrow-Hill remain literal. Historical addresses were not visited or certified.

One OpenGL example spans six physical code columns with 218 numbered rows and 213 distinct
printed numbers. Printed 136–140 occur twice across 518→519 and both occurrences remain.
Twenty-nine numbered blank rows, six single-dot omission rows, the empty comment 192, Korean
comments, source author 채윤호/Dr.Hare, printed date 95.6.4 and source filename gltest.c remain
indexed. The lowercase filename differs from GLTEST.C in the disk table. Nineteen array
declarations retain 61 literal values, including two negative-zero occurrences. Line 090
retains its missing opening parenthesis; no syntax repair or omitted code reconstruction
occurred. The final original cartoon has no invented caption.

All 37 drafts preceded one prospectively timed source pass. All 37 readings were serialized
once. Two pre-OCR maps retain one right-margin extension for code05 punctuation. Zero OCR
retries, post-OCR crop changes, within-pass refinements after serialization or post-pass
source changes. All 104 glyph candidates and eight literal anomaly occurrences remain
source-linked. The new private OCR adapter changes only the six-column Korean-comment
allowlist from the frozen batch83 adapter; all 37 executions use kor+eng, OEM1/PSM6, one
thread and 3000-pixel rendering. There are now three immutable local OCR adapters.

All 52 invalid semantic cases reject. All 78,939 earlier July files, thirty core modules,
twenty-three frozen assembly adapters, both prior local OCR adapters, batch76 figure builder
and 77 classification pins remain exact. The unchanged fresh 214-test batch85 baseline is
reused. One canonical task, three mapped pages and three outside lookups remain within
limits. Totals remain 35 readable articles, one partial, thirteen groups, seventeen
references and 37 unresolved identities. Only 0066 restoration evidence advances;
availability remains partial pending assembly.

Next: actually assemble NT0066 across PDF511–519 / printed502–510 from immutable
batch-86-r01/nt-a and batch-87-r01/nt-b. Independently regenerate both standard package
recipes and preserve all 695 native files, 174 crops, 168 OCR outcomes, 156 native blocks,
673 reading rows, 674 regional fragments and 8,130 current native typed occurrences. The ten
inherited ranges in b belong to a and must not project as current b text. Join only a
conclusion-a to b conclusion-b with LF; retain the separate final paragraph, all six
originals, four figure captions and separate listing caption, three searchable tables,
fifteen reference items, all 218 listing rows with duplicate 136–140, 29 numbered blanks and
six omission dots, 19 arrays/61 values, 185 glyph candidates and 15 source anomalies.
Preserve source/canonical credits and all source-local versus parent download offsets.
Verify complete ownership before marking0066 readable. Retain 77 classification pins, 23
frozen assembly adapters, three local OCR adapters and the batch76 figure builder. Then
reconcile operating-system group 0064 from its two complete children, and review hardware
heading 0067 against source evidence before article 0068. Continue pending families,
remaining July identities, 560-page accounting, cover and standalone JSON/assets closeout.
Incomplete donated TOCs, full proofreading, human acceptance, original encoded bytes and
execution remain explicit limits. No automatic CD3 association, reader rebuild or
deployment.

July batch 88 actually assembles complete Windows NT article0066, Win32의 전진기지
윈도우즈 NT, across PDF511–519 / printed502–510 from immutable batch86 nt-a and
batch87 nt-b. All 704 selected, independent and fresh-process parent files match;
all 695 independently regenerated native files remain embedded byte-for-byte.
All 174 exact crops, 168 original OCR outcomes, 156 native blocks, 673 reading rows,
674 regional fragments and 8,130 current native typed occurrences retain their
source contexts. The ten earlier-native ranges held by b project with a ownership:
8,140 projected occurrences, 16,491 current ranges and 80,850 metadata scalar values
validate. Only conclusion-a and conclusion-b join across516–517 with LF, yielding
155 parent blocks; the final paragraph, editor 정인성 and ending emblem remain separate.
Twelve join groups cover thirteen boundaries. No new mapping, OCR or source correction.

Eight main sections, thirteen subsections and 52 main prose paragraphs retain their
reading order. Six originals retain four figure captions and a separate listing caption;
the OpenGL screenshot and final cartoon remain in their original contexts. Three
searchable tables preserve36 data rows,124 data cells,nine headers,two footnotes and
six ruled comparison groups. Three numbered development tasks,eleven control types,
three adoption reasons andthe independent reference box's fifteen items/four categories
remain. Source authors 이기활,이기황,채윤호 andaffiliation remain distinct from the
unchanged canonical credit 이기활 외 2인. The disk table's #3 andgo MASO are historical
references;no automatic CD3 association or recovered original disk bytes are claimed.

One OpenGL example retains six columns,218 physical numbered rows,213 distinct numbers,
duplicate136–140,29 numbered blanks andsix omission dots. Nineteen arrays retain61
literal float values,including two negative-zero occurrences. Printed syntax,source
spelling,Korean comments,all185 glyph candidates and15 anomaly occurrences remain
unchanged. Source-local andparent article/listing offsets validate independently;
no code repair,omission expansion or execution certification. The prose ends517;
listing andcartoon end519;520 advertising andthe distinct521 hardware/PnP opening
remain excluded. All70 invalid cases reject andall214 fresh PDF tests pass.

All79,477 earlier July files,thirty core modules,23 prior assembly adapters,three local
OCR adapters,batch76 figure builder and77 classification pins remain exact. The new
NT assembly adapter brings the frozen assembly inventory to24. One canonical task,
zero mapped pages andsix reused outside lookups stay within limits. Totals:36 readable
articles,zero partials,thirteen groups,seventeen references and37 unresolved identities.
Only0066 changes availability;pending family dispositions remain unchanged.

Next: reconcile operating-system group0064 from its complete Windows950065 andNT0066
children,andreview hardware heading0067 against source evidence as two bounded
classification tasks. Then verify article0068 from its observed PDF521 / printed512
PnP opening,source author 박현철,andestablish its full extent before mapping at most
six pages. Preserve complete article-nt-r01,both immutable natives,77 classification
pins,24 frozen assembly adapters,three local OCR adapters andthe batch76 figure builder.
Groups0059/0060,0051/0052 andforum0043 require separate family reconciliation. Continue
remaining July identities,560-page accounting,cover andstandalone JSON/assets closeout.
Incomplete donated TOCs,full proofreading,human acceptance,exact original encoded bytes
andexecution remain explicit limits. No automatic CD3 association,reader rebuild or
deployment.

July batch 89 reconciles operating-system group 0064 and classifies hardware heading
0067 as two bounded canonical tasks. Operating-system children Windows95 0065 and
Windows NT 0066 are complete and readable across PDF 503–519 / printed 494–510.
Their 17 distinct pages retain 290 regions, 253 blocks, nine original figures and
281 OCR outcomes. All 1,185 package files remain unchanged. Forty-two package-local
source ranges preserve the separate titles, credits, opening and ending contexts.
Source 김효준 and 프로그램 개발 환경 remain distinct from canonical 김훈 and
프로그래밍 환경; the NT authors and separate editors retain their original roles.

A new family-ownership record and 38 external status resolutions complete group 0064's
descendant outcomes. Original batch82 classification and immutable article metadata
retain their historical pending flags. The group still owns no body, folio or article
package. Forum 0059 and the other pending families are not completed by this decision.

Hardware 0067 is a non-owning, pageless group under 0059 with two pending children.
PnP 0068 opens at PDF 521 / printed 512, source author 박현철(미국 와이즈 넷 연구원),
and continues on 522 / 513 under 하드웨어. CD-ROM 0069 opens at 529 / 520, source author
정용주(기아시스템), under the same hardware and forum headings. The later opening does
not establish the PnP ending or either article's full extent. NT's listing and cartoon
end on 519; the full-page advertisement on 520 remains outside both families.

All 17 selected, independent and fresh-process classification files match. Thirteen
classification crops are pixel-exact across three mapped pages; four additional pages
are source lookups. All 53 invalid cases reject. One map, no crop revisions, no OCR,
no article-body transcription and no source correction. The unchanged fresh 214-test
batch88 baseline is reused. All 80,223 earlier July files, thirty core modules,
24 assembly adapters, three local OCR adapters, the batch76 figure builder and 77
prior classification pins remain exact. Four new classification pins bring the total
to 81. Only group entries 0064 and 0067 change; all article outcomes remain unchanged.
Totals: 36 readable articles, zero partials, fourteen groups, seventeen references and
36 unresolved identities. Whole July restoration remains in progress.

Next: verify PnP article 0068 from its observed PDF 521 / printed 512 opening and
522 / 513 continuation. Establish its actual ending and interior continuity before
mapping an opening native of at most six pages. CD-ROM 0069 opens at 529 / 520, but
this boundary alone does not prove the PnP extent. Preserve source author 박현철,
the PC 95[1] series and the canonical hardware/forum hierarchy. Reuse the seven saved
classification views and retain 81 classification pins, 24 frozen assembly adapters,
three local OCR adapters and the batch76 figure builder. Hardware 0067, forum 0059,
tool-review 0060, groups 0051/0052 and forum 0043 still need their appropriate family
reconciliation. Continue the remaining July identities, 560-page accounting, cover
and standalone JSON/assets closeout. Incomplete donated TOCs, full proofreading,
human acceptance, exact original encoded bytes and execution remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July 1995 PnP opening mapping/OCR stage

July batch 90 is in progress at a saved mapping/OCR stage for PnP article 0068,
윈도우즈 하드웨어 시대를 예고하는 PC 95[1] : PnP 아키텍처 분석. Direct review of all eleven source
views PDF 520–530 establishes the complete extent at PDF 521–527 / printed 512–518.
Source author 박현철 and affiliation 미국 와이즈 넷 연구원 retain their printed roles. The
article ends on 527 with an emblem and separate editor 박은숙. Pages 520 and 528 are
advertisements; 529 opens the distinct CD-ROM article 0069, which continues on 530.
Current mapping covers 521–526, with five outside-map lookups. Final 527 and actual
assembly remain separate checkpoints.

All six initial overlays and every initial and revised text-crop edge were directly
inspected. The complete title, category, dropcap, narrow column, split paragraph,
four tables and two diagrams were also reviewed. Three retained maps record 78
pre-OCR adjustments, including a paragraph split where the column narrows beside
diagram 1 and five final margin changes. The selected map has 156 regions, including
six original figures and 150 text regions. All selected and earlier-version crops
are pixel-exact. All 150 original Tesseract outputs and settings validate: kor+eng,
OEM 1 / PSM 6, one thread and 3000-pixel rendering. Zero retries; the category-label draft is empty and requires direct scan transcription.
No source correction or package export has started; recognition is not restoration.

Four tables retain 31 searchable regions spanning 34 physical rows. Two diagrams
retain 37 individually located labels, including repeated device, peripheral, bus
and RAM labels. Their original connectors remain authoritative: diagram 2 shows
FDD without a connecting line, while its ISA/SCSI branch connects to the local bus.
Four numbered requirements retain their source numbering. Six literal captions
have explicit figure associations. Ten planned local joins preserve eleven boundaries,
including the zero-separator dropcap and the paragraph split beside diagram 1.
Expansion-card prose continues from 526 to 527. There is no code listing in this article.

All 80,280 earlier July files, thirty core modules, twenty-four frozen assembly
adapters, three local OCR adapters, the batch76 figure builder and 81 classification
pins remain exact. The unchanged fresh 214-test batch88 baseline is reused. This saved
stage changes no completed outcome and does not close batch90. Totals remain 36 readable
articles, zero partials, fourteen groups, seventeen references and 36 unresolved identities.

Next: read all 150 drafts, then start one prospective source correction pass, export and
validate the opening partial native and finish batch90. Reuse the selected third map
and successful OCR. Preserve all table rows, diagram labels and printed connections,
numbered requirements, captions, physical wraps and source credits. Restore final527
separately, then actually assemble the complete article. Hardware0067, forum0059,
tool-review0060, groups0051/0052 and forum0043 need their appropriate family reconciliation.
Remaining identities, whole July 560-page accounting, cover and standalone JSON/assets
closeout remain required. Incomplete donated TOCs, full proofreading, human acceptance,
original encoded bytes and historical technical claims remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-90/ocr-stage-audit.json`.

## 2026-11-07 — July PnP opening native complete

July batch 90 now preserves PnP article 0068 opening PDF 521–526 / printed 512–517 as an
immutable partial native. The verified full extent remains PDF 521–527 / printed 512–518.
Final page 527 and actual article assembly remain separate required checkpoints. The earlier
saved mapping/OCR stage is unchanged.

All 614 selected, independent and fresh-process files match. The package retains 156
pixel-exact crops, 150 original OCR outcomes, 139 text blocks, 461 reading rows, 462
regional row fragments and 2,993 typed range occurrences. Forty-six main prose paragraphs
retain nine section contexts. Ten local join groups preserve eleven boundaries, including
the zero-separator opening dropcap and the paragraph narrowed beside diagram 1.
Expansion-card prose remains unfinished at 526→527.

Four original table images retain 31 searchable regions spanning 34 physical rows and 38
serialized fields. Configuration rows preserve eight expansion slots, seven IRQ fields and
the two ISA-3 subrows. Six minimum requirements, five PnP specifications and three related
documents retain their physical wraps. Two original diagrams retain 37 separately located
labels, 30 connector relationships and four PC-contained labels. Diagram 2 preserves the
disconnected FDD box and the local-bus connection to the ISA/SCSI branch. Four numbered
requirements retain all fifteen physical rows. Six literal captions have explicit figure
associations. No code listing occurs in the article.

Source title, series, author 박현철 and affiliation 미국 와이즈 넷 연구원 remain separate from unchanged
canonical metadata. Three zero/O identifier candidates and thirteen anomaly notes preserve
source-local uncertainties and printed wording. IBM PC/5250, DMA(Direct Memory Address),
읽어버리면, AutoMatically, the unmatched table-4 parenthesis and 드라이브 remain literal. Physical
Per/sonal wrapping remains intact. Historical technical claims, exact encoded bytes, full
proofreading and human acceptance remain unverified.

All 150 drafts were read before one prospective source correction pass. All six source pages
and regional readings were compared; selected uncertain details were checked at crop scale.
One retained within-pass refinement removes a decorative square outside the mapped author
crop. All 150 regional readings were serialized once; no later text changes occurred. Three
pre-OCR maps retain 78 adjustments. Zero OCR retries, post-OCR crop changes or post-pass
changes. All 49 invalid semantic cases reject, including a falsely connected FDD, omitted
bus branch, collapsed repeated label, misplaced table cells and premature article
completion.

All 80,280 earlier July files, 1,336 saved mapping/OCR-stage files, thirty core modules,
twenty-four frozen assembly adapters, three local OCR adapters, the batch76 figure builder
and 81 classification pins remain exact. The unchanged fresh 214-test batch88 baseline is
reused. One canonical task, six newly mapped pages and five outside lookup pages remain
within limits. Totals are 36 readable articles, one partial, fourteen groups, seventeen
references and 35 unresolved identities. Only article 0068 changes outcome; pending families
remain incomplete.

Next: restore PnP 0068 final PDF 527 / printed 518 as a separate immutable native. Reuse the
saved source view and verified extent. Preserve the incoming expansion-card paragraph with
an LF after 버스용, the peripheral/device-driver/operating-system sections, conclusion, ending
emblem and separate editor 박은숙. Then actually assemble PDF 521–527 with the explicit 526→527
paragraph join. Preserve opening batch-90-r01/pnp-a, all 81 classification pins, 24 frozen
assembly adapters, three local OCR adapters and the batch76 figure builder. Continue
hardware 0069, pending hardware0067/forum0059/tool-review0060/groups0051–0052/forum0043
reconciliation, remaining July identities, whole 560-page accounting, cover and standalone
JSON/assets closeout. Incomplete donated TOCs remain an explicit verification limit. No
automatic CD3 association, reader rebuild or deployment.

## 2026-11-07 — July PnP final native complete

July batch 91 preserves PnP article 0068 final PDF 527 / printed 518 as a second immutable
native. All seven source pages 521–527 / printed 512–518 are now retained across two
packages; actual assembly remains required. Opening batch-90-r01/pnp-a is unchanged. The
first paragraph continues the expansion-card discussion after 버스용 with one required LF. A
separate concluding paragraph, original ending emblem and editor 박은숙 establish the article
ending. Page 528 is advertising; 529 opens distinct CD-ROM article 0069.

All 113 selected, independent and fresh-process files match. The final package retains 27
pixel-exact crops, 26 original OCR outcomes, 25 text blocks, 73 reading/regional rows and
419 current typed range occurrences, plus eight earlier-native occurrences. Twelve main
prose paragraphs retain four sections and four subsections. Four bulleted operating-system
items span the two columns and remain linked to their respective discussions. One local LF
join preserves the last paragraph while excluding the ending emblem from its text crop. The
emblem has no invented caption; no code, table or sidebar occurs on this final page.

The source title, series, author 박현철, affiliation, group/category labels, preceding
expansion heading and incoming paragraph retain eight exact references to the unchanged
opening package. Separate editor role 정리 and name 박은숙 are source-linked. Five anomaly notes
preserve Rsource Arbitrator versus the list’s Resource Arbitrator, the printed particle 장치에,
디바이스 드라이브, historical price 99.00달러 and the reported publication opinion. Plural
Bus/Enumerators keeps its physical wrap and remains distinct from singular Bus Enumerator.
No technical or historical claim is certified.

All 26 drafts preceded one prospectively timed source correction pass. All 26 readings were
serialized once. Two retained pre-OCR maps record 26 refinement events: clear ink margins
and a split closing paragraph around the emblem. Both original and revised crops were
directly inspected. Zero OCR retries, post-OCR crop changes, within-pass source refinements
or post-pass changes. All 37 invalid semantic cases reject, including a lost list item,
wrong column, collapsed repeated PCMCIA occurrence, repaired source spelling, merged emblem,
editor-as-author and premature completion.

All 82,417 earlier July files, thirty core modules, twenty-four frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and 81 classification pins remain
exact. The unchanged fresh 214-test batch88 baseline is reused. One canonical task, one
mapped page and three outside lookup pages remain within limits. Totals remain 36 readable
articles, one partial, fourteen groups, seventeen references and 35 unresolved identities.
Only 0068 restoration evidence advances; availability stays partial pending assembly.

Next: actually assemble PnP 0068 across PDF 521–527 / printed 512–518 from immutable
batch-90-r01/pnp-a and batch-91-r01/pnp-b. Independently regenerate both recipes and
preserve all 727 native files, 183 crops, 176 original OCR outcomes, 164 native text blocks,
534 reading rows, 535 regional fragments and 3,412 current native typed occurrences. The
eight inherited ranges in b belong to a and must not project as current b text. Join only a
expansion-a to b expansion-b with LF, preserving the paragraph break before
expansion-control. Retain seven originals, six literal captions, four searchable tables with
31 regions/34 physical rows/38 fields, two diagrams with 37 labels/30 connector
relationships/four containment relationships and disconnected FDD, four numbered
requirements, four final-page operating-system list items, source author and separate
editor, three identifier candidates and eighteen anomaly notes. Verify complete ownership
before marking 0068 readable. Preserve all 81 classification pins, 24 frozen assembly
adapters, three local OCR adapters and the batch76 figure builder. Then restore hardware
article 0069 and reconcile appropriate pending families. Whole July’s remaining identities,
560-page accounting, cover and standalone JSON/assets closeout remain required. Incomplete
donated TOCs, full proofreading, human acceptance and original encoded bytes remain explicit
limits. No automatic CD3 association, reader rebuild or deployment.

July batch 92 actually assembles complete PnP article 0068 across PDF 521–527 /
printed 512–518. Both immutable batch90/91 natives reproduce independently and remain
unchanged. The 735-file selected, independent and fresh-process assemblies match,
including all 727 original native files. Only the expansion-card paragraph joins across
526–527 with one LF; the following expansion-control paragraph stays separate.

All 183 pixel-exact crops, 176 original OCR outcomes and 164 native text blocks survive
in 163 current blocks. All 3,420 native metadata range occurrences project correctly,
including eight earlier-native references held by b but owned by a. The independent
audit verifies 7,057 current ranges, 30,563 scalar values, 534 reading rows and 535
regional fragments. Fifty-seven main prose paragraphs retain thirteen section contexts
and four final-page subsections. Twelve join groups cover thirteen boundaries, including
the original drop cap and the single new cross-native paragraph join.

Seven original images and six literal captions retain their source associations. Four
searchable tables preserve 31 regions, 34 physical rows and 38 serialized fields. Two
diagrams preserve 37 labels, thirty connector relationships, four containment relationships
and the disconnected FDD. Four numbered requirements remain separate from the final page's
four operating-system bullets. Source author 박현철 and editor 박은숙 retain distinct roles.
Three identifier candidates and eighteen source anomaly notes remain unresolved and literal;
no historical or technical claim is certified.

All 58 invalid cases reject, including lost table cells, diagram edges, containment,
requirements and OS bullets; an invented FDD connection; wrong earlier-native ownership;
collapsed repeated PCMCIA occurrences; changed source text; and premature group completion.
All 214 fresh PDF tests pass. All 82,813 earlier July files, thirty core modules,
twenty-four prior assembly adapters, three local OCR adapters, the batch76 figure builder
and 81 classification pins remain exact. The new private assembly adapter becomes the
25th frozen adapter. One pre-export adapter repair distinguishes a Boolean emblem-presence
flag from an image identifier; the failed script/log remain retained. No selected package
revision, new OCR, source correction, mapping or core change occurred.

Only 0068 advances from partial to readable/sample-reviewed. Totals are 37 readable,
zero partials, fourteen groups, seventeen references and 35 unresolved identities. One
canonical task, zero newly mapped pages and five outside lookup pages stay within limits.
Human acceptance and full proofreading remain pending.

Next: verify CD-ROM article 0069 from PDF 529 / printed 520, source author 정용주,
and establish its full extent and adjacent boundaries before mapping at most six pages.
Preserve all existing packages, raw OCR, corrections, adapters and classification evidence.
Use batch92/frozen-adapters-complete.json (25 assembly adapters) and the unchanged batch87
local OCR inventory (three adapters). Hardware0067 remains pending until 0069 is resolved;
forum0059, tool-review0060, groups0051–0052 and forum0043 still need appropriate reconciliation.
Whole July's remaining identities, 560-page accounting, cover and standalone JSON/assets
closeout remain required. Incomplete donated TOCs, original encoded bytes, full proofreading
and human acceptance remain explicit limits. No automatic CD3 association, reader rebuild
or deployment. The whole July goal remains active.

## 2026-11-07 — July CD-ROM opening native complete

July batch 93 preserves CD-ROM article 0069 opening PDF 529–534 / printed 520–525 as an
immutable partial native. The full source extent is verified as PDF 529–535 / printed
520–526, with author 정용주 and affiliation 기아시스템. Final page 535, its ending emblem and
separate editor 박은숙 remain for the next native, followed by actual article assembly. The
opening native ends a complete paragraph; no outgoing 534→535 prose join is required.

All 605 selected, independent and fresh-process files match. The package retains 153
pixel-exact crops, 148 original OCR outcomes, 136 text blocks, 461 reading rows, 462
regional row fragments and 2,953 typed range occurrences. Fifty-five main prose paragraphs
retain seven section contexts. Eleven local join groups preserve twelve boundaries,
including the zero-separator dropcap, narrow text beside both illustrations, and the
rotation and dust paragraphs crossing source pages. Canonical identity and hierarchy remain
unchanged.

Three original tables retain 58 searchable fields: nine header fields and 49 data fields
representing 39 logical data cells. Twenty-six physical table rows retain the header rows,
four wrapped table-3 labels and all fifteen separately indexed MB variants. Seven displayed
formulas/methods retain three ordered calculation contexts and their physical prose
boundaries. Repeated values remain linked to their own source occurrence. Five original
images include an illustration, a book/disc photograph and the three tables; all three
literal captions have explicit associations. No code listing occurs.

Twenty source anomaly notes preserve printed wording and discrepancies. Table 1 prints
330,000 blocks while the formulas use 333,000; table 2 prints Video CD form 1 while table 3
prints form 2. The prose prints 1MB = 1000바이트, the duplicate 있는 있는, CD-Recoder, 또아리 and the
1983/10-year claim. These stay literal. Circled method markers, multiplication signs, wave
dashes, quotes and physical wraps use documented Unicode representations; original encoded
bytes and historical technical claims remain unverified.

All 148 drafts were read before one prospective source correction pass. All selected
readings were compared with source crops; one serialization, zero source refinements, zero
OCR retries and zero post-OCR crop changes. Three retained pre-OCR maps contain 156
adjustment events. All 42 invalid semantic cases reject, including lost wrapped labels,
swapped repeated capacity values, reordered MB variants, detached formula context, invented
captions and premature article completion. All 83,595 earlier July files, thirty core
modules, twenty-five frozen assembly adapters, three local OCR adapters, the batch76 figure
builder and 81 classification pins remain exact. The unchanged fresh 214-test batch92
baseline is reused.

One canonical task, six newly mapped pages and five outside lookup pages stay within limits.
Only 0069 changes from unresolved to partial/sample-reviewed. Totals are 37 readable
articles, one partial, fourteen groups, seventeen references and 34 unresolved identities.
Whole July restoration remains in progress; full proofreading and human acceptance remain
pending.

Next: restore CD-ROM 0069 final PDF 535 / printed 526 as a separate immutable native,
reusing its saved source view and verified extent. Preserve the final capacity discussion,
conclusion, ending emblem and separate editor 박은숙; exclude the lower modem advertisement.
Then actually assemble PDF 529–535 from immutable natives without an inter-native prose
join. Reconcile hardware0067 only after0069 is complete; forum0059, tool-review0060,
groups0051–0052 and forum0043 still need appropriate family reconciliation. Preserve all
existing packages,81 classification pins,25 frozen assembly adapters in
batch92/frozen-adapters-complete.json andthree local OCR adapters in
batch87/frozen-local-ocr-adapters-complete.json. Continue remaining July identities,560-page
accounting,cover and standalone JSON/assets closeout. Incomplete donated TOCs remain an
explicit verification limit. No automatic CD3 association,reader rebuild or deployment.

## 2026-11-07 — July CD-ROM final native complete

July batch 94 preserves CD-ROM article 0069 final PDF 535 / printed 526 as a second
immutable native. All seven source pages 529–535 / printed 520–526 are now retained across
two packages; actual assembly remains required. Opening batch-93-r01/cdrom-a is unchanged.
The first paragraph is distinct from the preceding page, so no inter-native prose join is
required. Two final capacity paragraphs and a new writable-CD conclusion end beside an
original emblem and separate editor 박은숙. The lower modem advertisement and full-page
advertisement on 536 remain excluded.

All 37 selected, independent and fresh-process files match. The final package retains eight
pixel-exact crops, seven original OCR outcomes, five text blocks, 28 reading/regional rows
and 207 current typed range occurrences, plus eight earlier-native occurrences. Three main
prose paragraphs retain one new section and explicit continuation of the earlier capacity
section. One local join group preserves two boundaries in the conclusion, including its
cross-column 소/식 wrap. The original emblem has no invented caption; no code, table or
sidebar occurs on this final page.

Eight exact earlier-native ranges retain source title, author 정용주, affiliation 기아시스템,
group/category labels, previous paragraph and heading, and table-3 caption. The original
table-3 image remains linked to its opening package. Both 15MB overhead occurrences and both
775불 price occurrences retain their distinct source positions. Eight source anomaly notes
preserve TOC(Table of Contentes), the 333,000 block count, printed availability/prices, WORM
capitalization and physical wrapping, and 못차릴 spacing. Separate editor role 정리 and name 박은숙
remain source-linked. Historical claims and original encoded bytes are unverified.

All seven raw drafts preceded one prospectively timed source correction pass. One reviewed
map, one serialization, zero crop changes, zero OCR retries and zero within-pass or
post-pass source refinements. All 35 invalid semantic cases reject, including a substituted
earlier table, missing caption context, invented incoming join, collapsed repeated price,
merged emblem, editor-as-author and absorbed advertisement. All 85,675 earlier July files,
thirty core modules, twenty-five frozen assembly adapters, three local OCR adapters, the
batch76 figure builder and 81 classification pins remain exact. The unchanged fresh 214-test
batch92 baseline is reused.

One canonical task, one newly mapped page and two outside lookup pages remain within limits.
Totals remain 37 readable articles, one partial, fourteen groups, seventeen references and
34 unresolved identities. Only 0069 restoration evidence advances; availability stays
partial pending assembly. Whole July restoration remains active, with full proofreading and
human acceptance pending.

Next: actually assemble CD-ROM 0069 across PDF 529–535 / printed 520–526 from immutable
batch-93-r01/cdrom-a and batch-94-r01/cdrom-b. Independently regenerate both recipes and
preserve all 642 native files, 161 crops, 155 original OCR outcomes, 141 text blocks, 489
reading rows, 490 regional fragments and 3,160 current native typed occurrences. The eight
inherited ranges in b belong to a and must project from that owner. No inter-native
paragraph join is required. Preserve 58 main paragraphs, eight section contexts, twelve
local join groups/fourteen boundaries, six original images, three literal captions, three
searchable tables with 58 fields/26 physical rows, seven displayed calculations and all
repeated MB variants, source author and separate editor, and 28 literal anomaly notes.
Verify complete ownership before marking 0069 readable. Then reconcile hardware0067 and the
appropriate pending families; preserve all 81 classification pins, 25 frozen assembly
adapters from batch92 and three local OCR adapters from batch87. Continue remaining July
identities, 560-page accounting, cover and standalone JSON/assets closeout. Incomplete
donated TOCs, full proofreading, human acceptance and original encoded bytes remain explicit
limits. No automatic CD3 association, reader rebuild or deployment.

July batch 95 actually assembles complete CD-ROM article 0069, CD-ROM아 드라이브야, 내가 간다,
across PDF 529–535 / printed 520–526. Source author 정용주, affiliation 기아시스템 and separate
editor 박은숙 retain their original roles. Both immutable natives remain unchanged. The first
paragraph on 535 is distinct from the preceding page, so no cross-native prose join occurs.
The final two capacity paragraphs complete the preceding section; the writable-CD conclusion
retains its own heading, physical column wrap and separate ending emblem. The lower-535 modem
advertisement and full-page advertisement on 536 remain excluded.

All 650 selected, independent and fresh-process assembly files match, including all 642 files
from two independently regenerated natives. The complete package preserves 161 pixel-exact
crops, 155 original OCR outcomes, 141 unchanged text blocks, 489 reading rows, 490 regional
fragments, 124 prose paragraphs and 58 main prose paragraphs. All 3,168 projected native typed
occurrences validate, including eight earlier-native occurrences owned by the opening segment;
6,547 current ranges and 29,342 scalar values retain their source positions and provenance.
Twelve local join groups and fourteen boundaries remain; no text is joined between natives.

Six original images retain three literal captions. Three searchable tables preserve 58 fields,
nine header fields, 49 data fields, 39 logical data cells and 26 physical rows. Seven displayed
calculations, three calculation contexts and three capacity methods remain independent. The
final page's table-3 reference points to the original image and caption on 534, and the capacity
section now includes both concluding paragraphs. All eight section contexts are complete.
Repeated 15MB and 775불 occurrences stay distinct. All 28 literal anomaly notes remain,
including 330,000 versus 333,000, the form-1/form-2 discrepancy, TOC(Table of Contentes),
physical word wraps and historical prices. No source syntax or technical claim is repaired.
No code or automatic CD3 association is introduced.

All 60 invalid cases reject, including a false incoming join, missing native content, changed
source count, substituted table image/caption, collapsed repeated values, premature group
completion and editor-as-author. All 214 fresh PDF tests pass. All 85,826 earlier July files,
thirty core modules, twenty-five frozen prior assembly adapters, three local OCR adapters,
the batch76 figure builder and 81 classification pins remain exact. No new mapping, OCR,
source correction, metadata revision or pre-export adapter repair. One canonical task and
four reused outside lookup pages remain within limits.

Only 0069 changes from partial to readable/sample-reviewed. Totals are 38 readable articles,
zero partials, fourteen groups, seventeen references and 34 unresolved identities. Original
native partial flags remain historical evidence with explicit assembly dispositions. Hardware
0067 and ancestor0059 are not marked complete by this article assembly. Whole July restoration
remains active; assistant sample review does not establish full proofreading or human acceptance.

Next: reconcile hardware group0067 from complete PnP0068 and CD-ROM0069, then the appropriate
pending families under0059/0060,0051/0052 and forum0043 in bounded classification checkpoints.
Preserve all original group evidence, canonical hierarchy and the 81 classification pins.
Retain all 26 frozen assembly adapters in batch95/frozen-adapters-complete.json and three local
OCR adapters in batch87/frozen-local-ocr-adapters-complete.json. Continue remaining July
identities, 560-page accounting, cover verification and standalone JSON/assets closeout.
Incomplete donated TOCs, full proofreading, human acceptance and original encoded bytes remain
explicit limits. No automatic CD3 association, reader rebuild or deployment.

July batch 96 reconciles hardware 0067 and tool-review 0060 as two complete non-owning
families. PnP 0068 and CD-ROM 0069 own PDF 521–527 and 529–535; CCC/Manager 0061 and
CodeView 0062 own PDF 481–487 and 489–494. The four complete article packages retain
27 distinct source pages, 543 regions, 462 blocks, 25 original figures and 518 OCR
outcomes. All 2,183 package files remain unchanged. Neither group receives an article
body, source author, inherited folio or restoration package. PDF 488 and 528 remain
outside these article extents; whole-issue page accounting is still separate.

Four selected classification files reproduce independently and in a fresh process.
Seventy package-local ranges preserve the titles, authors, opening, ending, editor
and series contexts: 37 hardware and 33 tool-review occurrences. Sixty-two external
status resolutions complete the two families while preserving original pending flags:
33 hardware and 29 tool-review resolutions. The original classification crops remain
pixel-exact, with 25 reused crops across the two evidence sets. Source authors 박현철,
정용주, 박진성 and 이상훈 remain distinct from their editors. The tool articles' literal
프로그래밍포럼 continuation banner does not rewrite their canonical OS·애플리케이션 포럼
ancestry. Historical claims, glyph uncertainties and assistant-review limits remain.

All 64 invalid ownership, hierarchy, source-range, completion and disposition cases
reject. All 86,530 prior July files, thirty core modules, 26 frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and 81 previous classification
pins remain exact. The unchanged fresh 214-test batch 95 baseline is reused. Two canonical
tasks, zero new mapped pages, zero outside source lookups, zero OCR and zero source
correction passes stay within limits. Four new classification pins bring the required
closeout inventory to 85. Only group entries 0060/0067 receive completion dispositions;
all article outcomes and ancestor 0059 remain unchanged.

Totals remain 38 readable articles, zero partials, fourteen groups, seventeen references
and 34 unresolved identities. Forum 0059 still includes unresolved library family 0070–0092;
this checkpoint does not complete that forum or the July issue.

Next: reconcile Windows subgroup 0052 and its serials ancestor 0051 from the five complete
articles 0053–0057, as two bounded classification tasks. Then reconcile programming forum 0043
from its completed children and inspect the remaining library heading 0070 with source evidence
before deciding bundle/subtopic ownership. Preserve 85 classification pins, 26 frozen assembly
adapters from batch 95 and three local OCR adapters from batch 87. Continue remaining July
identities, 560-page accounting, cover verification and standalone JSON/assets closeout.
Incomplete donated TOCs, full proofreading, human acceptance and original encoded bytes remain
explicit limits. No automatic CD3 association, reader rebuild or deployment.

July batch 97 completes Windows subgroup 0052 and serials ancestor 0051 through
external family reconciliation. The five immutable article owners are VB/SDK 0053
on PDF 419–429, controls 0054 on 431–441, wordprocessor 0055 on 443–452,
PowerBuilder 0056 on 453–458 and coordinator 0057 on 459–469. Their 49 distinct
pages retain all original article bodies. PDF 430 and 442 remain outside these
extents. Subgroup 0052 owns no body; ancestor 0051 references that subgroup and
the same five leaf owners without inheriting pages, authors, folios or article text.
Programming forum 0043 remains pending its separate reconciliation.

Four selected classification files reproduce independently and in a fresh process.
All 4,090 files in the five article packages remain byte-identical. Ninety-four
package-local source ranges preserve titles, authors, opening, ending, editor and
series contexts. Sixty-three subgroup and six ancestor status resolutions complete
the families while preserving historical pending fields in the original evidence.
The ancestor's five article references match the subgroup's owners exactly; they
do not add five more restored articles or duplicate their source coverage.

Ten reused classification crops remain pixel-exact. Canonical 연재 stays distinct
from the source banner 연재강좌; canonical 윈도우즈 is not claimed as a standalone
printed banner. The original limited absence observation remains limited to its
reviewed pages. Article 0054's historical product-name glyph and Unicode approximation
remain explicitly uncertain beside the original credit crop. Source authors 전성욱,
김종원, 최권택, 장태원 and 박재홍 retain their separate editor and affiliation contexts.
Printed code, diagrams, tables, source discrepancies and review limits are unchanged.

All 56 invalid ownership, hierarchy, range, duplicate-body and status cases reject.
All 86,563 earlier July files, thirty core modules, 26 frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and 85 previous classification
pins remain exact. The unchanged fresh 214-test batch95 baseline is reused. Two
canonical tasks, zero new mapped pages, zero outside source lookups, zero OCR and
zero source correction passes stay within limits. Four new classification pins
bring the issue requirement to 89. Only group entries 0051 and 0052 change; all
article outcomes and forum 0043 remain unchanged. Totals remain 38 readable articles,
zero partials, fourteen groups, seventeen references and 34 unresolved identities.

Next: reconcile programming forum 0043 from complete direct article children 0050/0058,
complete ancestor 0044 and complete serials family 0051. Preserve all four nested groups
and eleven distinct article owners without duplicating their bodies. Then inspect
library heading 0070 and its descendants against source evidence before deciding
bundle/subtopic ownership. Preserve 89 classification pins, 26 frozen assembly adapters
from batch95 and three local OCR adapters from batch87. Continue remaining July identities,
560-page accounting, cover verification and standalone JSON/assets closeout. Incomplete
donated TOCs, full proofreading, human acceptance and original encoded bytes remain
explicit limits. No automatic CD3 association, reader rebuild or deployment.

July batch 98 completes programming forum 0043 through external family reconciliation.
Its four direct children are non-owning groups 0044/0051 and distinct articles 0050/0058.
All fifteen descendants are final: four nested groups 0044/0046/0051/0052 and eleven
readable article owners 0045/0047–0050/0053–0058. The original canonical hierarchy,
pageless forum and subgroup identities remain unchanged. No group inherits article
text, source authors, folios or body pages; no cross-article join is introduced.

The eleven immutable packages preserve 111 distinct source pages, 2,159 regions,
1,799 blocks, 142 original figures and 2,017 OCR outcomes. All 8,506 package files
remain byte-identical. Thirty-six pages between the article extents remain outside
this family's ownership: PDF 366, 374–404, 418, 430, 442 and 470. This checkpoint does not
classify those pages or substitute for systematic whole-issue accounting.

Two selected classification files reproduce independently and in a fresh process.
All 214 package-local context ranges validate against their named article bytes and
source regions. The 153 external status resolutions complete the forum while retaining
original pending flags and all historical original-value snapshots. Earlier subgroup
completion records and article family-gap notes receive explicit current dispositions;
original classifications, packages and source/canonical distinctions remain unchanged.
The five original forum classification crops remain pixel-exact. The canonical label
프로그래밍 포럼 and printed 프로그래밍포럼 retain their separate source contexts.

All 39 invalid ownership, hierarchy, range, duplicate-body, source-pointer and completion
cases reject. All 86,596 earlier July files, thirty core modules, 26 frozen assembly
adapters, three local OCR adapters, the batch76 figure builder and 89 previous classification
pins remain exact. The unchanged fresh 214-test batch95 baseline is reused. One canonical
task, zero new mapped pages, zero outside source lookups, zero OCR and zero source correction
passes stay within limits. Two new classification pins bring the issue requirement to 91.
Only entry 0043 receives a completion disposition; all descendant entries and article outcomes
remain unchanged. Totals remain 38 readable articles, zero partials, fourteen groups,
seventeen references and 34 unresolved identities. Whole July restoration remains active.

Next: inspect library heading 0070, 마소 열람실, and its commercial-software child 0071
against source evidence before deciding body/bundle ownership. Canonical 0071 starts at
printed 174; PDF 185 is a lookup candidate from the preceding overseas ending 184/173,
not a verified opening or extent. Confirm the actual opening, ending and interior continuity
before mapping at most six new pages. Preserve child identities 0072–0076 and defer any
reference classifications until the owning body is established and complete. Keep the
checkpoint within two canonical tasks and twenty outside lookup pages. Retain 91 classification
pins, 26 frozen assembly adapters from batch95 and three local OCR adapters from batch87.
Continue remaining July identities, 560-page accounting, cover verification and standalone
JSON/assets closeout. Incomplete donated TOCs, full proofreading, human acceptance and original
encoded bytes remain explicit limits. No automatic CD3 association, reader rebuild or deployment.

## 2026-11-08 — July 1995 commercial-software opening mapping/OCR stage

July batch 99 is in progress at a saved mapping/OCR stage for library heading 0070,
마소 열람실, and commercial-software bundle 0071, 상용 소프트웨어. Direct review of all
eleven source views PDF 184–194 establishes commercial software at PDF 185–192 /
printed 174–181. Overseas coverage ends on 184; public software opens on 193 and
continues on 194. The repeated library banner is an umbrella heading. Its formal
non-owning classification export remains pending; no completed outcome changes yet.

The commercial bundle contains five independent reviews. Source order is Hangul
185–186, Geulteo 187–188, PC/TCP 189–190, finance software 191 and WordChange 192.
This differs from canonical child order 0072–0076; both orders and all identities remain.
Current mapping covers only 185–190, three complete review contexts within an incomplete
parent. Final 191–192 and actual parent assembly remain separate checkpoints. There is
no outgoing paragraph join from 190 to 191. No byline was observed in the five reviews.

All six initial overlays and all 99 revised text-crop edges were directly inspected.
All twelve complete captions, titles, decks, descriptors, two banners and twelve logical
product fields were inspected in full. Three retained maps record 101 pre-OCR margin
adjustments, including a final descriptor crop that excludes neighboring title ink and
a security-paragraph crop that preserves the drifting left edge. All 111 selected crops
and both earlier crop versions are pixel-exact. Twelve original screenshots retain
twelve explicit caption associations; fourteen local joins preserve paragraph boundaries.
Three product-information boxes retain type, environment, price and contact fields.

All 99 original Tesseract outputs and settings validate: kor+eng, OEM 1 / PSM 6,
one thread and 3000-pixel rendering. Zero retries; the spelling-section heading
`h-spelling-head` has an empty raw draft and requires direct scan transcription.
No source correction or package export has started; raw OCR is not restored content.
The historical Hangul product lettering, printed software identifiers, spelling, physical
wraps and historical claims must remain source-linked without technical repair.

All 86,627 earlier July files, thirty core modules, 26 frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and 91 classification pins remain
exact. The unchanged fresh 214-test batch95 baseline is reused. This saved stage leaves
all 98 completed checkpoints and all completed outcomes unchanged. Totals remain
38 readable articles, zero partials, fourteen groups, seventeen references and 34
unresolved identities. Batch99 and the whole July restoration remain in progress.

Next: read all 99 drafts, then start one prospective source correction pass, export and
validate the opening partial native and finish the library0070 classification. Reuse the
selected third map and successful OCR. Restore final191–192 separately, then actually
assemble commercial0071 before resolving child references0072–0076. Remaining July
identities, family reconciliation, 560-page accounting, cover verification and standalone
JSON/assets closeout remain required. Incomplete donated TOCs, full proofreading,
human acceptance and original encoded bytes remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-99/ocr-stage-audit.json`.

## 2026-11-08 — July library classification and commercial opening complete

July batch 99 completes the non-owning library heading 0070, 마소 열람실, and preserves
commercial-software bundle 0071, 상용 소프트웨어, opening PDF 185–190 / printed 174–179 as an
immutable partial native. The verified full bundle spans PDF 185–192 / printed 174–181.
Final 191–192 and actual parent assembly remain separate checkpoints. The saved
mapping/OCR-stage record above is historical; source correction and opening export are now
complete.

All 416 selected, independent and fresh-process native files match. The package retains 111
pixel-exact crops, 99 original OCR outcomes, 85 blocks, 544 physical reading rows and 2,453
typed range occurrences. Thirty-seven main prose paragraphs retain thirteen section contexts
and fourteen local joins. Three complete independent review contexts cover Hangul 185–186,
Geulteo 187–188 and PC/TCP 189–190. Twelve original screenshots retain twelve literal
captions; three product boxes retain twelve type, environment, price and contact fields. No
byline was observed. No code listing or table occurs.

Source review order 0072, 0073, 0076, 0074, 0075 remains distinct from canonical order
0072–0076. All child references remain pending complete parent restoration. Nineteen
historical Hangul-lettering occurrences use a documented Unicode approximation; fourteen
source anomaly notes and seven physical word wraps retain literal wording and identifiers
without technical repair. All 99 drafts were read before one prospective source correction
pass covering all 111 crops. Zero OCR retries, source refinements or post-OCR crop changes.
Three retained pre-OCR maps record 101 margin adjustments.

Seven classification files reproduce independently and in a fresh process. Five already
mapped source crops establish the library heading without adding source pages. Its seven
direct children and 22 descendants retain their canonical identities; the heading owns no
body or inherited folio, and family completion remains pending. Only entries 0070 and 0071
change. Totals are 38 readable articles, one partial, fifteen groups, seventeen references
and 32 unresolved identities; 99 checkpoints are complete.

All 34 native and eight classification invalid cases reject. The first verifier incorrectly
expected twelve section contexts; its script and failure log are retained. Correcting the
expectation to thirteen required no package or transcription change. All 86,627 earlier July
files, 934 saved OCR-stage files, thirty core modules, 26 frozen assembly adapters, three
local OCR adapters and the batch76 figure builder remain exact. The unchanged fresh 214-test
batch95 baseline is reused. The previous 91 classification pins remain exact and two new
pins bring the total to 93. Two canonical tasks, six mapped pages and five outside lookup
pages stay within checkpoint limits.

Next: restore commercial-software 0071 final PDF 191–192 / printed 180–181 as a separate
immutable native, reusing the saved full-page views and verified extent. Preserve the
independent finance-software and WordChange review contexts, literal product fields,
screenshots and captions. Then actually assemble PDF 185–192 from immutable natives; no
paragraph join is required across 190→191. Finalize child references 0072–0076 only after
complete parent assembly. Continue remaining library and July identities, family
reconciliation, 560-page accounting, cover verification and standalone JSON/assets closeout.
Preserve all 93 classification pins, 26 frozen assembly adapters in
batch95/frozen-adapters-complete.json and three local OCR adapters in
batch87/frozen-local-ocr-adapters-complete.json. Incomplete donated TOCs, full proofreading,
human acceptance and original encoded bytes remain explicit limits. No automatic CD3
association, reader rebuild or deployment.

## 2026-11-08 — July commercial-software final native complete

July batch 100 preserves commercial-software bundle 0071 final PDF 191–192 / printed 180–181
as a second immutable native. All eight source pages 185–192 / printed 174–181 are now
retained across two packages; actual parent assembly remains required. Opening
batch-99-r01/commercial-a is unchanged. Finance software 메타크릭 95 for Money and 워드체인지 '95
retain independent review contexts. No paragraph joins across 190→191 or between the two
final reviews. Public software opens independently on 193.

All 168 selected, independent and fresh-process files match. The final native retains 43
pixel-exact crops, 39 original OCR outcomes, 37 blocks, 164 physical reading rows and 767
current typed range occurrences. Four earlier-native ranges retain the commercial title,
library/category banners and previous PC/TCP conclusion in their original package namespace.
Fourteen main paragraphs retain five section contexts. Two local joins preserve WordChange
column continuations, including the physical 번/역 split with LF. Four original screenshots
retain four literal captions, and two product boxes retain eight type, environment, price
and contact fields. No byline, code listing or table occurs.

Ten source notes retain printed 회기 마감, 흘림 계정, 카드 결재, the historical revision promise, 피씨딕,
블럭, physical wrapping and the original contact number. Roman numeral III and two apostrophes
use documented representations; four regional word wraps and one column word wrap remain
explicit. All 39 raw drafts preceded one prospectively timed source pass. All 43 crops were
compared on four complete contact sheets, with the finance interface crop also inspected
separately. Two pre-OCR maps retain one descriptor-margin adjustment to exclude neighboring
title ink. One serialization, zero OCR retries and zero source refinements or post-OCR crop
changes.

All 38 invalid semantic cases reject, including swapped product contacts/captions, omitted
review paragraphs, wrong child identities, invented incoming joins, lost column-wrap
provenance, incorrect earlier-native ownership and premature parent or reference completion.
All 88,133 earlier July files, thirty core modules, 26 frozen assembly adapters, three local
OCR adapters, the batch76 figure builder and 93 classification pins remain exact. The
unchanged fresh 214-test batch95 baseline is reused.

One canonical task, two mapped pages and two outside lookup pages stay within checkpoint
limits. Only 0071 restoration evidence advances; availability stays partial pending
assembly. Totals remain 38 readable articles, one partial, fifteen groups, seventeen
references and 32 unresolved identities. One hundred checkpoints are complete, while the
whole July restoration remains active.

Next: actually assemble commercial-software 0071 across PDF 185–192 / printed 174–181 from
immutable batch-99-r01/commercial-a and batch-100-r01/commercial-b. Independently regenerate
both recipes and preserve all 584 native files, 154 crops, 138 OCR outcomes, 122 blocks, 708
reading rows and 3,220 current native typed occurrences. Four inherited ranges in b belong
to a and must project from that owner. No inter-native paragraph join is required. Preserve
all five independent reviews in source order 0072, 0073, 0076, 0074, 0075 while retaining
canonical order 0072–0076; keep 51 main paragraphs, eighteen section contexts, sixteen local
joins, sixteen screenshots/captions, twenty product fields, 24 literal source notes,
documented glyph representations and physical wraps. Verify full ownership before marking
0071 readable, then finalize child references 0072–0076 in bounded checkpoints. Continue the
remaining library and July identities, family reconciliation, 560-page accounting, cover
verification and standalone JSON/assets closeout. Preserve 93 classification pins, 26 frozen
assembly adapters from batch95 and three local OCR adapters from batch87. Incomplete donated
TOCs, full proofreading, human acceptance and original encoded bytes remain explicit limits.
No automatic CD3 association, reader rebuild or deployment.

July batch 101 actually assembles complete commercial-software bundle 0071 across PDF
185–192 / printed 174–181. The 592-file parent includes all 584 independently regenerated
native files, unchanged. All 154 crops, 138 original OCR outcomes, 122 text blocks and 708
physical reading rows retain their provenance. No inter-native paragraph join, new mapping,
OCR or source correction occurs.

Five complete independent reviews retain source order Hangul, Geulteo, PC/TCP, finance
software and WordChange: canonical children 0072, 0073, 0076, 0074, 0075. Canonical order
0072–0076 remains unchanged. The assembly retains 51 main paragraphs, eighteen section
contexts, sixteen local joins, sixteen original screenshots with literal captions and twenty
product fields. Every review preserves its descriptor, title, deck, prose, sections, images,
caption associations and product box; no byline is invented. Library 0070 remains
non-owning.

All 3,224 native metadata occurrences project, including four earlier-native ranges held by
b that correctly belong to a. All 6,601 current ranges and 28,430 scalar values validate.
Review identities, prose and caption lists are namespaced while canonical child metadata
stays unchanged. Original native status flags remain historical; current parent completion
explicitly leaves all five child references pending separate classification. Twenty-four
source notes, seventeen glyph-candidate records covering 22 occurrences, eleven regional
word wraps and the WordChange column word wrap retain literal evidence. Historical claims,
original encoded bytes, full proofreading and human acceptance remain unverified.

The selected, independent and fresh-process assemblies match byte-for-byte. The independent
build consumes both regenerated natives. All 55 invalid cases reject, including altered
canonical child identities, wrong review/field/caption ownership, lost column-wrap
provenance, invented paragraph joins, incorrect earlier-native ownership and premature child
or group completion. All 214 fresh PDF tests pass. All 88,698 earlier July files, thirty
core modules, 26 previous frozen assembly adapters, three local OCR adapters, the batch76
figure builder and 93 classification pins remain exact. The new guarded commercial adapter
brings the frozen assembly inventory to 27 without changing core code or prior adapters.

One canonical task, zero mapped pages and five outside source-view lookups remain within
limits. Only 0071 becomes readable/sample-reviewed. Totals are 39 readable articles, zero
partials, fifteen groups, seventeen references and 32 unresolved identities, with 101
completed checkpoints. Whole July restoration remains active.

Next: finalize commercial child references 0072 and 0073 into the complete parent at
archive/pdf/1995-07/packages/article-commercial-r01. Use source anchors a-hangul-title on
PDF185 and a-geulteo-title on187; verify complete respective scopes185–186 and187–188,
including each review's four screenshots/captions and four product fields. Keep
library/category banners and neighboring reviews outside each child scope; preserve
historical Hangul lettering and canonical titles separately. Do not create duplicate child
bodies or rerun successful OCR/source correction. Then resolve remaining children0074–0076
in bounded checkpoints, preserving their distinct source order and contexts. Library0070 and
forum0059 family reconciliation, remaining July identities,560-page accounting,cover
verification and standalone JSON/assets closeout remain required. Retain all93
classification pins,27 frozen assembly adapters in batch101/frozen-adapters-complete.json
andthree local OCR adapters in batch87. Incomplete donated TOCs remain an explicit
verification limit. No automatic CD3 association,reader rebuild or deployment.

July batch 102 finalizes Hangul 0072 and Geulteo 0073 as non-owning references into
complete commercial-software parent 0071. Their source scopes are PDF 185–186 / printed
174–175 and PDF 187–188 / printed 176–177, with final anchors a-hangul-title and
a-geulteo-title. Canonical identities, titles, hierarchy, order, missing folios and bylines
remain unchanged. No duplicate article bodies are created.

The two references retain 73 source regions, 56 text blocks, 25 main paragraphs, nine
section contexts and nine local continuation boundaries. Eight original screenshots retain
eight literal captions, and two product boxes retain eight type, environment, price and
contact fields. All 363 physical rows and 672 typed range occurrences validate against
both the complete parent and the original native. The library/category banners and other
product reviews are excluded from each child scope. The separate PC/TCP opening on PDF 189
confirms Geulteo's ending on 188.

Six literal source notes, fourteen glyph-candidate records covering nineteen occurrences,
and three physical word wraps remain explicit. Historical Hangul/HanNet lettering stays
separate from canonical modern spelling. Geulteo's manual-index limitation in prose and
automatic-index caption remain distinct source claims. No byline is invented; product
claims, original encoded bytes, full proofreading and human acceptance remain unverified.

Four classification files match independent and fresh-process exports. All 42 invalid cases
reject, including wrong ownership, omitted paragraphs/figures/captions/fields, swapped
contacts, lost native ranges or glyph evidence, and premature child/family completion.
An initial verifier comparison omitted the root product-field source_segment annotation;
the failed verifier and log are retained, and only the checker was repaired. No source text
or selected package changed. All 89,334 earlier July files, 592 parent files, thirty core
modules, 27 frozen assembly adapters, three local OCR adapters and 93 prior classification
pins remain exact. The unchanged fresh 214-test batch101 baseline is reused.

An external status disposition finalizes only 0072/0073 while preserving immutable
assembly-time pending flags. Children 0074–0076 and library/forum family reconciliation
remain pending. Three new required classification pins bring the issue total to 96.
Two canonical tasks, zero mapped pages, five source lookup pages and zero OCR/correction
passes stay within limits. Totals are 39 readable articles, zero partials, fifteen groups,
nineteen references and 30 unresolved identities across 102 completed checkpoints.
Whole July restoration remains active.

Next: finalize commercial child references 0074 and 0075 into article-commercial-r01.
Verify finance software on PDF 191 / printed 180 at b-metacrick-title and WordChange on
PDF 192 / printed 181 at b-wordchange-title, preserving their distinct review scopes,
product fields, screenshots/captions, literal notes and physical wraps. Retain final
0072/0073 references and leave PC/TCP 0076 pending until its own bounded classification.
Then reconcile the complete commercial family, continue remaining library and July
identities, reconcile library0070/forum0059, and complete 560-page accounting, cover
verification and standalone JSON/assets closeout. Preserve all 96 classification pins,
27 frozen assembly adapters from batch101 and three local OCR adapters from batch87.
Incomplete donated TOCs remain an explicit verification limit. No automatic CD3 association,
reader rebuild or deployment.

July batch 103 finalizes finance software 0074 and WordChange 0075 as non-owning references
into complete commercial-software parent 0071. Their complete source scopes are PDF 191 /
printed 180 and PDF 192 / printed 181, anchored at b-metacrick-title and b-wordchange-title.
Canonical identities, titles, order, hierarchy, missing folios and bylines remain unchanged.
No duplicate article bodies are created. Final Hangul 0072 and Geulteo 0073 references remain
unchanged and are carried forward in the external parent status disposition.

The two references retain 43 regions, 37 text blocks, fourteen main paragraphs, five section
contexts, four original screenshots with four literal captions and eight product fields.
All 164 physical rows and 324 typed range occurrences validate against both the assembled
parent and original native. WordChange's two local column joins retain physical LF,
including the split 번/역 with both source pieces. Four regional word wraps, ten literal
source notes and three glyph-candidate occurrences remain explicit. Source wording,
Roman numeral and apostrophe representations, historical contacts and the promised October
revision are preserved without certifying claims or original encoded bytes.

Four classification files match independent and fresh-process exports. All 46 invalid cases
reject, including wrong owners/anchors, lost product fields or captions, swapped contacts,
wrong native ranges, omitted column-wrap provenance, incorrect external boundary and lost
prior references. Full-page reviews of 190–193 confirm the separate PC/TCP ending, both
complete current reviews and the public-software opening on 193. That opening remains
outside the commercial parent and is not restored in this checkpoint. No new mapping, OCR,
source correction or verification repair occurs.

All 89,372 earlier July files, 592 parent files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters and 96 prior classification pins remain exact. The
unchanged fresh 214-test batch101 baseline is reused. Three new required pins bring the
issue classification evidence total to 99. The external disposition finalizes only 0072–0075;
PC/TCP 0076 and commercial/library/forum family reconciliation remain pending. Immutable
creation-time flags remain historical evidence.

Two canonical tasks, zero mapped pages and four source lookup pages stay within limits.
Totals are 39 readable articles, zero partials, fifteen groups, twenty-one references and
28 unresolved identities across 103 completed checkpoints. Whole July restoration remains
active; full proofreading, human acceptance and original encoded bytes remain unverified.

Next: finalize PC/TCP child 0076 at a-onnet-title across PDF 189–190 / printed 178–179,
then reconcile commercial parent 0071 and its five final references as the second bounded
canonical task. Preserve source order 0072, 0073, 0076, 0074, 0075 separately from canonical
order 0072–0076. Prove a disjoint family partition of all 154 parent regions, 122 text blocks,
sixteen screenshots/captions and twenty product fields, with library/category umbrella
regions remaining parent-only. Retain final 0072–0075 sidecars and resolve frozen pending
flags externally. Then verify public-software 0077 from its observed PDF 193 / printed 182
opening before mapping its actual extent in bounded natives. Remaining library and July
identities, library0070/forum0059 reconciliation, 560-page accounting, cover verification and
standalone JSON/assets closeout remain required. Preserve all 99 classification pins,
27 frozen assembly adapters from batch101 and three local OCR adapters from batch87.
Incomplete donated TOCs remain an explicit verification limit. No automatic CD3 association,
reader rebuild or deployment.

July batch 104 finalizes PC/TCP 0076 as a non-owning reference and reconciles complete
commercial-software parent 0071 with all five child references. PC/TCP spans PDF 189–190 /
printed 178–179 at a-onnet-title, preserving its descriptor, title, deck, twelve main
paragraphs, four section headings, five local joins, four screenshots/captions and four
product fields. Its 36 regions, 27 text blocks, 179 physical rows and 414 typed ranges
validate against the assembled parent and original native. Geulteo ends188 and finance
software opens191 independently; neither is included in this child scope.

Eight literal source notes and four physical word wraps preserve the printed VxD period,
tftpm/rcp list, TN3277/3279 and VT340 IBM5150 identifiers, kdestory, split6./5MB, mixed-script
price and caption spacing. These are retained source statements, not corrected technical
claims. Canonical identity, title, hierarchy, order, missing folio and byline remain unchanged.
No duplicate article body or new byline is created.

The six-member family has one owning parent and five final non-owning references. Its
validated disjoint partition accounts for all 154 regions, 122 text blocks, sixteen
screenshots with sixteen captions, twenty product fields, 51 main paragraphs, eighteen
section headings, 708 physical rows and sixteen local joins. The library/category headings
remain two parent-only regions and text blocks. Source order 0072, 0073, 0076, 0074, 0075
remains distinct from canonical order 0072–0076. All 1,410 typed ranges across the five
references validate, and the four earlier child sidecars remain byte-identical.

Four classification/family files match independent and fresh-process exports. All 56 invalid
cases reject, including missing or overlapping family content, an extra body owner, changed
identities/order, lost prior references, omitted native ranges and premature ancestor or
whole-issue completion. Four direct source-page reviews reuse188–191; earlier complete
reviews remain pinned. No new mapping, OCR, source correction or verification repair occurs.
All 89,407 earlier July files, 592 parent files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters and 99 prior classification pins remain exact. The
unchanged fresh 214-test batch101 baseline is reused.

External status now records all five commercial references and their family complete with
no pending children, while retaining immutable assembly-time flags as historical evidence.
Library0070, forum0059 and whole July remain incomplete. Three new required pins bring the
issue classification evidence total to 102. Two canonical tasks, zero mapped pages and four
source lookup pages stay within limits. Totals are 39 readable articles, zero partials,
fifteen groups, twenty-two references and 27 unresolved identities across 104 completed
checkpoints. Full proofreading, human acceptance and original encoded bytes remain unverified.

Next: verify public-software bundle 0077 from its observed PDF 193 / printed 182 opening.
Establish the actual ending and interior continuity before mapping an opening native of at
most six pages. Preserve distinct product notices, their titles, prose, screenshots, literal
file names, file sizes and download locations; do not infer a CD3 association from a matching
name. Keep canonical children and their source ordering separate, and defer final child
references until complete parent restoration/assembly. Preserve the complete commercial
family, all 102 classification pins, 27 frozen assembly adapters from batch101 and three
local OCR adapters from batch87. Remaining library and July identities, library0070/forum0059
reconciliation, 560-page accounting, cover verification and standalone JSON/assets closeout
remain required. Incomplete donated TOCs remain an explicit verification limit. No reader
rebuild or deployment.

## 2026-11-08 — July 1995 public-software mapping/OCR stage

July batch 105 is in progress at a saved mapping/OCR stage for public-software
bundle 0077, 공개 소프트웨어. Direct review of PDF 192–198 establishes its complete
extent as PDF 193–196 / printed 182–185. Commercial software ends on 192; the game
section begins on 197 and continues on 198. All four public-software pages fit one
complete native. Source correction and package export have not started.

Eight independent notices remain separate: METZ Task Manager and magazine management
on 193, 4B and JAPY on 194, QuickPlay and Newton on 195, WinLabel and SHCopyStar on 196.
The first three are parent-owned contexts without separate canonical child identities.
Children 0078–0082 retain their canonical order and remain pending complete parent
restoration. No byline or standalone screenshot caption was observed. Thirteen original
screenshot rectangles retain their printed overlaps; no obscured pixels are reconstructed.
Twenty-four file-name, file-size and download fields retain their separate notice owners.

Three retained maps document 108 pre-OCR region changes. The initial 112-region map
was refined to 114 regions, including two splits where text wraps around screenshots.
The magazine notice now separates list, input/search and deletion paragraphs at the
printed boundaries. Direct review covered all original and refined crop sheets, seven
final edge trims and all four final overlays. All 114 selected crops and both earlier
crop versions are pixel-exact. Sixteen joined paragraphs retain 23 local boundaries;
there are no incoming, outgoing or cross-page prose joins.

All 101 original Tesseract outputs and settings validate: kor+eng, OEM 1 / PSM 6,
one thread and 3000-pixel rendering. No empty drafts and zero retries. Raw OCR is not
yet restored text. The next source pass must preserve literal product spelling, file
identifiers, sizes, download locations, physical wraps and historical claims without
technical repair or an inferred CD3 association.

All 89,442 earlier July files, thirty core modules, 27 frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and 102 classification pins remain
exact. The unchanged fresh 214-test batch101 baseline is reused. All 104 completed
checkpoints and completed outcomes remain unchanged: 39 readable articles, zero partials,
fifteen groups, twenty-two references and 27 unresolved identities. Batch105 and the
whole July restoration remain in progress.

Next: read all 101 drafts, then start one prospective source correction pass, export and
independently reproduce the complete public0077 native. Reuse the selected third map
and successful OCR. Finalize child references0078–0082 afterward in bounded checkpoints.
Remaining July identities, library0070/forum0059 reconciliation, 560-page accounting,
cover verification and standalone JSON/assets closeout remain required. Incomplete donated
TOCs, full proofreading, human acceptance and original encoded bytes remain explicit limits.
No reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-105/ocr-stage-audit.json`.

## 2026-11-08 — July public-software native complete

July batch 105 completes public-software bundle 0077, 공개 소프트웨어, across PDF 193–196 / printed
182–185 as one immutable native. This completed checkpoint supersedes the saved mapping/OCR
stage above. All four pages are restored; no separate assembly is required. Commercial
software ends on 192, and the game section opens independently on 197.

Eight independent notices remain distinct: METZ Task Manager, magazine management, 4B, JAPY,
QuickPlay, Newton, WinLabel and SHCopyStar. The first three remain parent-owned contexts
without invented canonical identities. Children 0078–0082 remain unresolved pending separate
reference classification. Thirteen original screenshots retain printed overlaps, with no
reconstructed pixels or invented captions. Twenty-four file-name, file-size and download
fields preserve their notice ownership, including both physical download rows for 4B.

All 425 selected, independent and fresh-process files match byte for byte. The complete
native retains 114 pixel-exact crops, 101 original OCR outcomes, 78 text blocks, 337
physical reading rows and 1,823 typed range occurrences. Thirty-six main prose paragraphs
and sixteen joins across 23 local boundaries validate. Six word wraps and eleven column
wraps retain their source provenance. There are no incoming, outgoing or cross-page prose
joins.

All 101 raw drafts preceded one prospectively timed source correction pass. Twelve complete
contact sheets and four additional full-size prose crops were reviewed. Three retained
pre-OCR maps document 108 adjustments; zero OCR retries, post-OCR crop changes or source
refinements after serialization. One transcription-helper failure occurred before any
output, was retained and corrected without repeating OCR or restarting the source pass.
Seventeen literal source notes and five glyph/mark records preserve spelling, identifiers,
sizes, historical claims and the uncertain baseline dot in 사용할. 수도. Original scans remain
authoritative; encoded bytes and technical claims are unverified.

All 42 invalid semantic cases reject, including lost notice content, swapped fields, omitted
download rows, invented captions, reconstructed screenshot pixels, lost physical-wrap
provenance and premature child or family completion. All 89,442 earlier July files, 969
saved-stage files, thirty core modules, 27 frozen assembly adapters, three local OCR
adapters, the batch76 figure builder and 102 classification pins remain exact. The unchanged
fresh 214-test batch101 baseline is reused.

One canonical task, four mapped pages and three outside lookup pages (192, 197 and 198) stay
within checkpoint limits. Only 0077 advances to readable/sample-reviewed. Totals are 40
readable articles, zero partials, fifteen groups, twenty-two references and 26 unresolved
identities across 105 completed checkpoints. The public-software child family, library0070,
forum0059 and whole July restoration remain incomplete.

Next: finalize JAPY0078 on PDF194 / printed183 at japy-title and QUICKPLAY0079 on PDF195 /
printed184 at quick-title as non-owning references into complete public0077. Preserve their
distinct prose, screenshots, file fields, literal titles and physical wraps; do not
duplicate bodies or change canonical metadata. Then finalize children0080–0082 in bounded
checkpoints and reconcile the public family, retaining three unlisted parent-owned notices
and the library/public banners. Continue game0083 from PDF197, CD0084 and the remaining July
identities, library0070/forum0059 reconciliation, 560-page accounting, cover verification
and standalone JSON/assets closeout. Preserve all 102 classification pins, 27 frozen
assembly adapters from batch101 and three local OCR adapters from batch87. Incomplete
donated TOCs, full proofreading, human acceptance and original encoded bytes remain explicit
limits. No inferred CD3 association, reader rebuild or deployment.

July batch 106 finalizes JAPY 0078 and QUICKPLAY 0079 as non-owning references into complete
public-software parent 0077. Their complete source scopes are PDF 194 / printed 183 and PDF
195 / printed 184, anchored at japy-title and quick-title. Canonical identities, titles,
order, hierarchy, missing folios and bylines remain unchanged. No duplicate article bodies
are created.

The two references retain 29 regions, 18 text blocks, eight main prose paragraphs, four
original uncaptained screenshots and six filename, size and download fields. All 71 physical
rows and 217 typed range occurrences validate against the complete immutable native. Four
local paragraph joins preserve seven boundaries. One physical word wrap and three column
wraps retain their LF and source pieces, including JAPY 하/다 and QuickPlay 퓨/터 and 우/즈. Five
source notes and two glyph-candidate records remain explicit. JAPY remains distinct from
JSTUDY.ARJ; source QUICK PLAY remains distinct from canonical QUICKPLAY. Historical product
claims and original encoded bytes are unverified.

Four classification files match independent and fresh-process exports. All 47 invalid cases
reject, including incorrect owners/anchors, missing prose, swapped filenames, lost fields or
physical rows, invented captions, reconstructed overlap pixels, lost column provenance and
premature child/family completion. Full-page reviews of 194–195 confirm JAPY below 4B and
QuickPlay above Newton with complete endings and separate notice boundaries. No new mapping,
OCR, source correction or verification repair occurs.

All 90,978 earlier July files, 425 parent files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters and 102 prior classification pins remain exact. The
unchanged fresh 214-test batch 101 baseline is reused. Three new required pins bring
classification evidence to 105. External status finalizes only 0078/0079 and keeps 0080–0082
pending. The three parent-owned unlisted notices and two library/public banners remain
unchanged. Frozen native creation-time flags remain historical evidence;
public/library/forum family reconciliation remains incomplete.

Two canonical tasks, zero mapped pages and two source lookup pages stay within limits.
Totals are 40 readable articles, zero partials, fifteen groups, twenty-four references and
24 unresolved identities across 106 completed checkpoints. Whole July restoration remains
active; full proofreading, human acceptance and original encoded bytes remain unverified.

Next: finalize NEWTON 0080 on PDF 195 / printed 184 at newton-title and WinLabel 0081 on PDF
196 / printed 185 at winlabel-title as non-owning references into public 0077. Preserve
their independent prose, screenshots, file fields, literal claims and physical wraps. Then
finalize SHCopyStar 0082 and reconcile the public family as two bounded canonical tasks,
preserving all eight notice contexts, three unlisted parent-owned notices and two umbrella
banners. Continue game 0083 from PDF 197, CD 0084 and the remaining July identities, library
0070/forum 0059 reconciliation, 560-page accounting, cover verification and standalone
JSON/assets closeout. Preserve all 105 classification pins, 27 frozen assembly adapters from
batch 101 and three local OCR adapters from batch 87. Incomplete donated TOCs remain an
explicit verification limit. No automatic CD3 association, reader rebuild or deployment.

July batch 107 finalizes NEWTON 0080 and WinLabel 0081 as non-owning references into
complete public-software parent 0077. Their complete source scopes are PDF 195 / printed 184
and PDF 196 / printed 185, anchored at newton-title and winlabel-title. Canonical
identities, titles, order, hierarchy, missing folios and bylines remain unchanged. No
duplicate article bodies are created. Final JAPY 0078 and QUICKPLAY 0079 sidecars remain
unchanged and are carried forward in the external parent status disposition.

The two references retain 30 regions, 19 text blocks, nine main prose paragraphs, three
original uncaptained screenshots and six filename, size and download fields. All 88 physical
rows and 243 typed range occurrences validate against the complete immutable native. Five
local paragraph joins preserve eight boundaries. Two physical word wraps and five WinLabel
column wraps retain their LF and source pieces. Four source notes and one selected glyph
record retain Newton’s printed capacity and summation claims, WinLabel’s 액셀 and 변화 아이콘
wording, and the selected 괘선 reading. Historical product claims and original encoded bytes
remain unverified.

Four classification files match independent and fresh-process exports. All 49 invalid cases
reject, including wrong owners/anchors, missing prose or fields, swapped filenames, invented
captions, reconstructed screenshot overlap pixels, lost physical-wrap provenance, altered
earlier references and premature family completion. Full-page reviews of 195–196 confirm
Newton below QuickPlay and WinLabel above SHCopyStar with complete endings and separate
notice boundaries. No new mapping, OCR, source correction or verification repair occurs.

All 91,013 earlier July files, 425 parent files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters and 105 prior classification pins remain exact. The
unchanged fresh 214-test batch101 baseline is reused. Three new required pins bring
classification evidence to 108. External status now finalizes 0078–0081 and keeps SHCopyStar
0082 pending. The three parent-owned unlisted notices and two library/public banners remain
unchanged. Frozen native creation-time flags remain historical evidence;
public/library/forum family reconciliation remains incomplete.

Two canonical tasks, zero mapped pages and two source lookup pages stay within limits.
Totals are 40 readable articles, zero partials, fifteen groups, twenty-six references and 22
unresolved identities across 107 completed checkpoints. Whole July restoration remains
active; full proofreading, human acceptance and original encoded bytes remain unverified.

Next: finalize SHCopyStar 0082 on PDF 196 / printed 185 at shcopy-title, then reconcile
public parent 0077 and its five final references as the second bounded canonical task. Prove
a disjoint partition of all 114 regions, 78 text blocks, thirteen screenshots, 24 file
fields, 36 main paragraphs, 337 physical rows and sixteen joins across eight independent
notice contexts. Keep METZ, magazine management and 4B parent-owned without invented child
identities, and retain the two library/public banners as parent-only. Preserve all four
earlier child sidecars and resolve frozen pending flags externally. Then verify game 0083
from its observed PDF 197 opening before mapping its actual extent. Continue CD 0084 and the
remaining July identities, library0070/forum0059 reconciliation, 560-page accounting, cover
verification and standalone JSON/assets closeout. Preserve all 108 classification pins, 27
frozen assembly adapters from batch101 and three local OCR adapters from batch87. Incomplete
donated TOCs remain an explicit verification limit. No automatic CD3 association, reader
rebuild or deployment.

July batch 108 finalizes SHCopyStar 0082 as a non-owning reference into complete
public-software parent 0077 and reconciles that public family. Its complete source scope is
PDF 196 / printed 185 at shcopy-title. Canonical identity, title, order, hierarchy, missing
folio and byline remain unchanged. No duplicate body is created. Earlier JAPY, QUICKPLAY,
NEWTON and WinLabel references remain byte-identical and are carried forward in the final
external status disposition.

SHCopyStar retains eleven regions, ten text blocks, five main prose paragraphs, one
uncaptained interface screenshot and three filename, size and download fields. All 45
physical rows and 112 typed range occurrences validate. Four source notes and one selected
mark record retain the printed 1,722KB capacity, <F8>/<F9> language toggles and uncertain
period in 사용할. 수도. Its 드/래그 physical word wrap remains explicit. No local, incoming or
outgoing paragraph join is introduced. The game section opens independently on PDF 197 and
is excluded.

The six canonical family members have one owning parent and five final non-owning
references. Eight independent notice contexts form a disjoint partition: METZ, magazine
management and 4B remain parent-owned without invented canonical identities; JAPY,
QuickPlay, Newton, WinLabel and SHCopyStar have final references. The two selected
library/public banners remain parent-only. All 114 regions, 78 text blocks, thirteen
original screenshots with no captions, 24 file fields, 36 main paragraphs, 337 physical
rows, sixteen local joins and 23 continuation boundaries are accounted for exactly once. All
572 typed range occurrences across the five references and 57 ranges in the three
parent-owned review contexts validate.

Four classification/family files match independent and fresh-process exports. All 66 invalid
cases reject, including lost or overlapping family content, invented unlisted
identities/references, duplicate owners, lost earlier references, altered file fields,
omitted source uncertainties, invented image pixels and premature ancestor or whole-issue
completion. Five full-page source reviews reuse PDF 193–197; earlier full source correction
and child reviews remain pinned. No new mapping, OCR, source correction or verification
repair occurs.

All 91,043 earlier July files, 425 parent files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters and 108 prior classification pins remain exact. The
unchanged fresh 214-test batch101 baseline is reused. Three new required pins bring
classification evidence to 111. External status records all five public references and their
family complete, while immutable native creation-time flags remain historical evidence.
Library0070, forum0059 and whole July remain incomplete.

Two canonical tasks, zero mapped pages and five source lookup pages stay within limits.
Totals are 40 readable articles, zero partials, fifteen groups, twenty-seven references and
21 unresolved identities across 108 completed checkpoints. Full proofreading, human
acceptance and original encoded bytes remain unverified.

Next: verify game bundle 0083, 게임방, from its observed PDF 197 / printed 186 opening.
Establish the actual ending and interior continuity before mapping a native of at most six
pages. Preserve each distinct game notice, boxed context, title, prose, screenshot and
literal filename, size and download location; carry any true continuations across pages
without merging independent games. Reuse saved PDF 196–198 boundary renders where
applicable. Then continue CD 0084 and the remaining July identities, library0070/forum0059
reconciliation, 560-page accounting, cover verification and standalone JSON/assets closeout.
Preserve all 111 classification pins, 27 frozen assembly adapters from batch101 and three
local OCR adapters from batch87. Incomplete donated TOCs remain an explicit verification
limit. No automatic CD3 association, reader rebuild or deployment.

## 2026-11-08 — July 1995 game-bundle mapping/OCR stage

July batch 109 is in progress at a saved mapping/OCR stage for game bundle
0083, 게임방. Direct review of PDF 196–202 establishes its complete extent as PDF
197–198 / printed 186–187. Public software ends on 196; CD-title reviews begin on
199. Both game pages fit one complete native. Source correction and package export
have not started.

Seven independent notices remain separate: F1, 판타지 핀볼, boxed 파이어 앤 아이스,
사일런트 3, 하이웨이 헌터, 브레이크 머신 and SH3. All are parent-owned contexts
without separate canonical child identities. Eight original screenshots and one
publication ending mark retain their source roles. No byline or printed screenshot
captions were observed. Twenty-one filename, file-size and download fields retain
separate notice owners. Five paragraph groups preserve five boundaries; Pinball's
introduction alone crosses from 197 to 198. There is no incoming or outgoing prose join.

Two retained maps document fifteen pre-OCR crop changes. The revised Fire and Ice
crops separate the five-row companion paragraph, four-row key paragraph and final
left-column gesture line. Other changes recover clipped field/paragraph edges and
retain screenshot borders. All five revised crop sheets and two final overlays were
directly reviewed; both sets of 67 crops are pixel-exact and remain preserved.

All 58 original Tesseract outputs and settings validate: kor+eng, OEM 1 / PSM 6,
one thread and 3000-pixel rendering. No empty drafts and zero retries. Raw OCR is
not yet restored text. The next source pass must preserve literal spelling, file
identifiers, sizes, download locations, physical wraps and historical claims.

All 91,073 earlier July files, thirty core modules, 27 frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and 111 classification pins
remain exact. The unchanged fresh 214-test batch101 baseline is reused. All 108
completed checkpoints and outcomes remain unchanged: 40 readable articles, zero
partials, fifteen groups, twenty-seven references and 21 unresolved identities.
Batch109 and the whole July restoration remain in progress.

Next: read all 58 drafts, then start one prospective source correction pass, export
and independently reproduce the complete game0083 native. Reuse the selected second
map and successful OCR. Then verify CD0084 from PDF199 and continue remaining July
identities, library0070/forum0059 reconciliation, 560-page accounting, cover verification
and standalone JSON/assets closeout. Incomplete donated TOCs, full proofreading,
human acceptance and original encoded bytes remain explicit limits. No automatic
CD3 association, reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-109/ocr-stage-audit.json`.

## 2026-11-08 — July game-bundle native complete

July batch 109 completes game bundle 0083, 게임방, across PDF 197–198 / printed 186–187 as one
immutable native. This completed checkpoint supersedes the saved mapping/OCR stage above.
Both pages are restored; no separate assembly is required. Public software ends on 196, and
CD 타이틀 광장 opens independently on 199.

Seven independent notices remain distinct: F1, 판타지 핀볼, boxed 파이어 앤 아이스, 사일런트 3, 하이웨이 헌터,
브레이크 머신 and SH3. All seven are parent-owned contexts without invented canonical child
identities. Eight original screenshots and one publication ending mark retain their source
roles, with no reconstructed pixels or invented captions. Twenty-one filename, file-size and
download fields retain their notice ownership.

All 249 selected, independent and fresh-process files match byte for byte. The complete
native retains 67 pixel-exact crops, 58 original OCR outcomes, 53 text blocks, 126 physical
reading rows and 851 typed range occurrences. Sixteen main prose paragraphs and five joins
across five boundaries validate. Pinball alone continues across 197 to 198; Fire and Ice
remains boxed. Six word wraps and three column wraps retain source provenance. There are no
incoming or outgoing prose joins.

All 58 raw drafts preceded one prospectively timed source correction pass. Five complete
contact sheets and six additional full-size text crops were reviewed. Two retained pre-OCR
maps document fifteen crop adjustments; zero OCR retries, post-OCR crop changes, helper
failures or source refinements after serialization. Twelve literal source notes and four
candidate records covering five occurrences preserve spelling, identifiers, sizes and
historical claims. The selected compact vowel in 나뉘 remains uncertain against 나눠 and is
explicitly linked to the F1 source crop for manual review. The selected spelling 팽귄 remains
unchanged. Original scans remain authoritative; encoded bytes and technical claims are
unverified.

All 48 invalid semantic cases reject, including lost notice content, swapped fields, omitted
field rows, invented captions or child identities, reconstructed screenshot pixels, lost
wraps or page continuations, an unboxed Fire and Ice notice and an ending mark mislabeled as
a screenshot. All 91,073 earlier July files, 496 saved-stage files, thirty core modules, 27
frozen assembly adapters, three local OCR adapters, the batch76 figure builder and 111
classification pins remain exact. The unchanged fresh 214-test batch101 baseline is reused.
One precommit audit-helper assertion used an incorrect expected file count; its failed
script and log are retained. Correcting that expectation to249 required no package,
source-text or OCR change.

One canonical task, two mapped pages and five outside lookup pages (196 and 199–202) stay
within checkpoint limits. Only 0083 advances to readable/sample-reviewed. Totals are 41
readable articles, zero partials, fifteen groups, twenty-seven references and twenty
unresolved identities across 109 completed checkpoints. Library0070, forum0059 and the whole
July restoration remain incomplete.

Next: verify CD bundle0084, CD 타이틀 광장, from its observed PDF199 / printed188 opening. Reuse
saved199–202 views, establish the actual ending and interior continuity, then map at most
six pages per native. Preserve independent reviews, titles, screenshots, captions and
literal product details without inventing child identities. Continue the remaining July
identities, library0070/forum0059 reconciliation, 560-page accounting, cover verification
and standalone JSON/assets closeout. Preserve all 111 classification pins, 27 frozen
assembly adapters from batch101 and three local OCR adapters from batch87. Incomplete
donated TOCs, full proofreading, human acceptance and original encoded bytes remain explicit
limits. No inferred CD3 association, reader rebuild or deployment.

## 2026-11-08 — July 1995 CD-bundle mapping/OCR stage

July batch 110 is in progress at a saved mapping/OCR stage for CD bundle
0084, CD 타이틀 광장. Direct review of PDF 198–203 establishes its complete extent
as PDF 199–202 / printed 188–191. Games end on 198; hardware begins independently
on 203. All four pages fit one complete native. Source correction and package
export have not started.

Seven independent reviews remain separate: PC 어드벤처, 배낭메고 유럽으로, 마술가게,
인텔리시크, 리틀 에디슨 III, 로얄 토익 L.C and 미녀와 야수. The first three correspond
to canonical children 0085–0087, whose reference classification remains pending
complete parent restoration. Four unlisted reviews remain parent-owned. Twelve
original screenshots, one publication ending mark and seven literal captions retain
separate source roles. Twenty-eight product-detail fields and eight highlight bullets
retain their review owners. Twelve paragraph groups preserve fifteen boundaries;
no paragraph joins cross pages or enter or leave the complete bundle. No byline
was observed.

Two retained maps document 103 pre-OCR crop adjustments. Wider text margins recover
clipped edges; the lower heading and final subscription row on 201 are complete,
and the final prose on 202 is separated from the publication mark. Ten original
and ten revised crop sheets plus four final overlays were directly reviewed.
Both sets of 115 crops are pixel-exact and remain preserved.

All 102 original Tesseract outputs and settings validate: kor+eng, OEM 1 / PSM 6,
one thread and 3000-pixel rendering. No empty drafts and zero retries. Raw OCR is
not yet restored text. The next source pass must preserve literal spelling,
product details, physical wraps, caption associations and historical claims.

All 91,917 earlier July files, thirty core modules, 27 frozen assembly adapters,
three local OCR adapters, the batch 76 figure builder and 111 classification pins
remain exact. The unchanged fresh 214-test batch 101 baseline is reused. All 109
completed checkpoints and outcomes remain unchanged: 41 readable articles, zero
partials, fifteen groups, twenty-seven references and twenty unresolved identities.
Batch 110 and the whole July restoration remain in progress.

Next: read all 102 drafts, then start one prospective source correction pass, export
and independently reproduce the complete CD 0084 native. Reuse the selected second
map and successful OCR. Then classify children 0085–0087 in bounded checkpoints,
verify hardware 0088 from PDF 203, and continue remaining July identities,
library 0070/forum 0059 reconciliation, 560-page accounting, cover verification and
standalone JSON/assets closeout. Incomplete donated TOCs, full proofreading, human
acceptance and original encoded bytes remain explicit limits. No automatic CD3
association, reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-110/ocr-stage-audit.json`.

## 2026-11-08 — July CD-bundle native complete

July batch 110 completes CD bundle 0084, CD 타이틀 광장, across PDF 199–202 / printed 188–191 as
one immutable native. This completed checkpoint supersedes the saved mapping/OCR stage
above. All four pages are restored; no separate assembly is required. Games end on 198, and
hardware begins independently on 203.

Seven independent reviews remain distinct: PC 어드벤처, 배낭메고 유럽으로, 마술가게, 인텔리시크, 리틀 에디슨 III, 로얄
토익 L.C and 미녀와 야수. The first three retain canonical children 0085–0087 pending separate
reference classification. Four unlisted reviews remain parent-owned. Twelve original
screenshots and one publication ending mark retain their source roles. Seven literal
captions, 28 product-detail fields and eight highlight bullets retain their review
ownership.

All 429 selected, independent and fresh-process files match byte for byte. The complete
native retains 115 pixel-exact crops, 102 original OCR outcomes, 87 text blocks, 334
physical reading rows and 1,869 typed range occurrences. Twenty-eight main prose paragraphs
and twelve joins across fifteen boundaries validate. Six within-region word wraps and seven
word continuations across columns retain physical source boundaries. There are no incoming,
outgoing or cross-page prose joins.

All 102 raw drafts preceded one prospectively timed source correction pass. Ten complete
contact sheets and six additional full-size text crops were reviewed. Two retained pre-OCR
maps document 103 crop adjustments; zero OCR retries, post-OCR crop changes, helper failures
or source refinements after serialization. Twelve literal source notes and five candidate
records preserve spelling, wordmark representations, prices and historical claims. The
compact vowels selected as 나눠 and 나눠져 retain alternatives 나뉘 and 나뉘져 for manual review. The
historical araea wordmark uses ᄒᆞᆫ글, and the three title strokes use Latin III; original
encoded forms remain unverified. The printed particle 주인공은 and numeric wrap 80 / 0MB remain
unchanged. Original scans remain authoritative.

All 52 invalid semantic cases reject, including lost review content, swapped product fields,
omitted environment rows, incorrect or invented captions, premature child classification,
reconstructed screenshot pixels, lost highlights or wraps, and an ending mark mislabeled as
a screenshot. All 91,917 earlier July files, 837 saved-stage files, thirty core modules, 27
frozen assembly adapters, three local OCR adapters, the batch 76 figure builder and 111
classification pins remain exact. The unchanged fresh 214-test batch 101 baseline is reused.

One canonical task, four mapped pages and two outside lookup pages (198 and 203) stay within
checkpoint limits. Only 0084 advances to readable/sample-reviewed. Totals are 42 readable
articles, zero partials, fifteen groups, twenty-seven references and nineteen unresolved
identities across 110 completed checkpoints. CD child classification, library 0070, forum
0059 and whole July restoration remain incomplete.

Next: classify canonical CD children 0085 and 0086 as two bounded reference tasks against
the complete batch-110-r01/cd native, preserving their source scopes, captions, highlights
and product fields. Then classify 0087 and reconcile the CD family in a separate bounded
checkpoint. Keep the four unlisted reviews parent-owned and retain the immutable native
unchanged. Continue hardware 0088 from PDF 203 / printed 192, remaining July identities,
library 0070/forum 0059 reconciliation, 560-page accounting, cover verification and
standalone JSON/assets closeout. Preserve all 111 classification pins, 27 frozen assembly
adapters from batch 101 and three local OCR adapters from batch 87. Incomplete donated TOCs,
full proofreading, human acceptance and original encoded bytes remain explicit limits. No
inferred CD3 association, reader rebuild or deployment.

July batch 111 finalizes CD children 0085, 컴퓨터를 이용한 컴퓨터 학습 타이틀, PC 어드벤처,
and 0086, 최초의 해외 여행 관련 CD, 배낭메고 유럽으로, as non-owning references into
complete CD bundle 0084. Their complete source scopes are PDF 199 / printed 188 and
PDF 200 / printed 189. Canonical identities, hierarchy and absent canonical folios
remain unchanged; no duplicate article bodies are created.

Direct review of PDF 198–201 confirms the independent game ending, PC review,
travel review and following Magic opening. PC retains six main paragraphs, three
screenshots with captions, two highlights and four product fields. Europe retains
seven main paragraphs, four screenshots with captions, two highlights and four
product fields, including the final CD-ROM usability limitation. Five paragraph
joins retain five same-page boundaries; neither reference includes a cross-page
prose join or the parent-only library/category banners.

All four classification files reproduce independently and in a fresh process.
All 399 typed ranges, 48 regions, 36 blocks, thirteen main paragraphs, 165 physical
rows, seven original images/captions, eight product fields and four highlights
validate. Three within-region word wraps and one column word continuation retain
source bytes. Five source notes and two candidate records preserve the historical
araea wordmarks, independently printed numeric forms, the travel program's 베낭
spelling and the 80 / 0MB wrap. No new mapping, rendering, OCR or source correction.

All 52 invalid cases reject, including duplicated body ownership, incorrect bounds,
neighbor inclusion, missing captions or highlights, swapped product details, lost
physical rows or wordmark representation, and premature family completion. All
93,327 earlier July files, 429 complete parent files, thirty core modules, 27 frozen
assembly adapters, three local OCR adapters and 111 prior classification pins remain
exact. The unchanged fresh 214-test batch 101 baseline is reused. Three new required
pins bring classification evidence to 114. External status records 0085/0086 as final;
immutable creation-time pending flags remain unchanged. Child 0087 and CD, library
0070 and forum 0059 family reconciliation remain pending.

Two canonical tasks, zero mapped pages and four source lookup pages stay within
checkpoint limits. Totals are 42 readable articles, zero partials, fifteen groups,
twenty-nine references and seventeen unresolved identities across 111 completed
checkpoints. Full proofreading, human acceptance and original encoded bytes remain
unverified. Whole July restoration is still in progress.

Next: classify CD child 0087, 영어 학습 타이틀, 마술가게, from PDF 201 / printed 190
against the complete batch-110-r01/cd native, then reconcile the CD 0084 family as
a second bounded task. Preserve final 0085/0086 references and all seven review
contexts, keeping four unlisted reviews parent-owned. Then verify hardware 0088
from PDF 203 / printed 192 and continue remaining July identities, library 0070/forum
0059 reconciliation, 560-page accounting, cover verification and standalone JSON/assets
closeout. Preserve all 114 classification pins, 27 frozen assembly adapters from batch
101 and three local OCR adapters from batch 87. Incomplete donated TOCs remain an
explicit verification limit. No automatic CD3 association, reader rebuild or deployment.

July batch 112 finalizes CD child 0087, 영어 학습 타이틀, 마술가게, as a non-owning
reference into complete CD bundle 0084, and reconciles that family. Magic occupies
the upper part of PDF 201 / printed 190; Inteliseek begins below the divider.
Direct review of PDF 199–203 confirms all seven review contexts and the independent
hardware opening on 203. Canonical identities, hierarchy and absent canonical
folios remain unchanged; the immutable parent remains the sole body owner.

Magic retains sixteen regions, thirteen blocks, five main paragraphs, one original
screenshot without a caption, four product fields, two highlights and 46 physical
rows. Its two paragraph joins and two same-page boundaries preserve source bytes.
One within-region word wrap and two column word continuations remain explicit.
Two source notes and two candidate records retain selected 나눠 and 나눠져 with
alternatives 나뉘 and 나뉘져. Original encoded bytes and product claims remain
unverified. No new mapping, rendering, OCR or source correction was performed.

All four classification files reproduce independently and in a fresh process.
All 142 new child typed ranges, 541 ranges across the three final references and
88 parent-owned review ranges validate. The complete disjoint family partition
covers 115 regions, 87 blocks, thirteen original figures, seven captions, 28 main
paragraphs, 28 product fields, eight highlights, 334 physical rows, twelve joins
and fifteen boundaries. Library and CD banners remain parent-only. Inteliseek,
Edison, TOEIC and Beauty remain four unlisted parent-owned reviews; no canonical
identities are invented. The ending mark stays with Beauty on PDF 202.

All 71 invalid cases reject, including duplicate ownership, omitted or overlapping
regions, lost captions/highlights/product fields, changed rows or glyph evidence,
invented unlisted references and premature ancestor/issue completion. All 93,361
earlier July files, 429 complete parent files, thirty core modules, 27 frozen
assembly adapters, three local OCR adapters and 114 prior classification pins
remain exact. The unchanged fresh 214-test batch 101 baseline is reused. Three
new pins bring required classification evidence to 117. External status finalizes
0085–0087 and CD 0084 while retaining immutable creation-time pending flags.
Library 0070 and forum 0059 reconciliation remain incomplete.

Two canonical tasks, zero mapped pages and five source lookup pages stay within
checkpoint limits. Totals are 42 readable articles, zero partials, fifteen groups,
thirty references and sixteen unresolved identities across 112 completed
checkpoints. Full proofreading, human acceptance and original encoded bytes remain
unverified. Whole July restoration is still in progress.

Next: verify hardware 0088 from PDF 203 / printed 192. Establish its complete source
extent and body ownership before mapping at most six pages. Source order places
RISC child 0090 before HP child 0089; preserve both canonical identities and source
order. Then continue remaining July identities, library 0070/forum 0059 family
reconciliation, 560-page accounting, cover verification and standalone JSON/assets
closeout. Preserve all 117 classification pins, 27 frozen assembly adapters from
batch 101 and three local OCR adapters from batch 87. Incomplete donated TOCs remain
an explicit verification limit. No automatic CD3 association, reader rebuild or deployment.

## 2026-11-08 — July 1995 hardware mapping/OCR stage

July batch 113 is in progress at a saved mapping/OCR stage for hardware bundle
0088, 하드웨어 열람실. Direct review of PDF 202–207 establishes its complete extent
as PDF 203–206 / printed 192–195. CD reviews end on 202; books begin independently
on 207. All four pages fit one complete native. Source correction and package
export have not started.

Two independent reviews remain separate: RISC 기반 PC 파워스택 on 203–204 and
HP 스캔젯 3P on 205–206. Source order 0090/0089 differs from canonical child order
0089/0090; both identities and their hierarchy remain unchanged. Child reference
classification remains pending complete parent restoration. Six original photos
and screenshots, one publication ending mark and six captions retain separate
source roles. Ten product/specification fields and six highlight rows retain their
review owners. Twelve paragraph groups preserve thirteen boundaries, including
the two cross-page continuations p-opengl and h-size. No incoming, outgoing or
inter-review prose join is required. No byline was observed.

Three retained maps document 97 pre-OCR crop adjustments. Wider text margins
recover edge glyphs; final trims exclude adjacent title/field fragments and recover
the scanner editor paragraph's final right-edge glyph. The warranty line remains
part of the final accessories paragraph. Ten original and eleven second-map crop
sheets, seven final adjusted crops and four final overlays were directly reviewed.
All three sets of 97 crops are pixel-exact and remain preserved.

All 90 original Tesseract outputs and settings validate: kor+eng, OEM 1 / PSM 6,
one thread and 3000-pixel rendering. No empty drafts and zero retries. Raw OCR is
not yet restored text. The next source pass must preserve literal spelling,
product specifications, physical wraps, caption associations and historical claims.

All 93,396 earlier July files, thirty core modules, 27 frozen assembly adapters,
three local OCR adapters, the batch 76 figure builder and 117 classification pins
remain exact. The unchanged fresh 214-test batch 101 baseline is reused. All 112
completed checkpoints and outcomes remain unchanged: 42 readable articles, zero
partials, fifteen groups, thirty references and sixteen unresolved identities.
Batch 113 and the whole July restoration remain in progress.

Next: read all 90 drafts, then start one prospective source correction pass, export
and independently reproduce the complete hardware 0088 native. Reuse the selected
third map and successful OCR. Then classify children 0089/0090 and reconcile hardware
in bounded checkpoints. Continue books 0091 from PDF 207, remaining July identities,
library 0070/forum 0059 reconciliation, 560-page accounting, cover verification and
standalone JSON/assets closeout. Incomplete donated TOCs, full proofreading, human
acceptance and original encoded bytes remain explicit limits. No automatic CD3
association, reader rebuild or deployment.
Evidence: `archive/pdf/1995-07/restoration/batch-113/ocr-stage-audit.json`.

## 2026-11-08 — July hardware native complete

July batch 113 completes hardware bundle 0088, 하드웨어 열람실, across PDF 203–206 / printed
192–195 as one immutable native. This completed checkpoint supersedes the saved mapping/OCR
stage above. All four pages are restored; no separate assembly is required. CD reviews end
on 202, and books begin independently on 207.

Two independent reviews retain their own prose and assets: RISC 기반 PC 파워스택 on 203–204 and HP
스캔젯 3P on 205–206. Source child order 0090/0089 remains distinct from canonical order
0089/0090. Both children await separate reference classification; the complete parent is the
sole body owner. Five original hardware photos, one software screenshot and one publication
ending mark retain six literal captions. Ten product/specification fields and six highlight
rows retain their review owners. No byline was observed.

All 375 selected, independent and fresh-process files match byte for byte. The complete
native retains 97 pixel-exact crops, 90 original OCR outcomes, 77 text blocks, 392 physical
reading rows and 2,006 typed range occurrences. Forty main prose paragraphs and twelve joins
across thirteen boundaries validate. Two cross-page paragraphs, p-opengl and h-size, remain
intact. Four within-region word/path wraps and nine word continuations across columns or
pages retain physical source boundaries. The final warranty row stays in the accessories
paragraph. No incoming, outgoing or inter-review join is required.

All 90 raw drafts preceded one prospectively timed source correction pass. Eleven complete
contact sheets and nine additional full-size text crops were reviewed. The pass elapsed time
includes pauses and the intervening status turn. Three retained pre-OCR maps document 97
crop adjustments. Zero OCR retries, post-OCR crop changes, helper failures or source
refinements after serialization. Twelve source notes preserve printed technical claims and
literal wording, including Rise, 네가티보, 당연의, 편이성 and an unmatched opening quotation mark.
Three glyph records retain two multiplication signs and SCSI-II; original encoded forms
remain unverified. The physical C: path wrap remains. Original scans remain authoritative.

All 60 invalid semantic cases reject, including missing review content, swapped
specifications, lost captions/highlights, premature child classification, changed
source/canonical order, reconstructed image pixels, missing cross-page sources and a lost
warranty continuation. All 93,396 earlier July files, 841 saved-stage files, thirty core
modules, 27 frozen assembly adapters, three local OCR adapters, the batch 76 figure builder
and 117 classification pins remain exact. The unchanged fresh 214-test batch 101 baseline is
reused.

One canonical task, four mapped pages and two outside lookup pages (202 and 207) stay within
checkpoint limits. Only 0088 advances to readable/sample-reviewed. Totals are 43 readable
articles, zero partials, fifteen groups, thirty references and fifteen unresolved identities
across 113 completed checkpoints. Hardware child classification, library 0070, forum 0059
and whole July restoration remain incomplete.

Next: classify hardware children 0089 and 0090 as two bounded reference tasks against
complete batch-113-r01/hardware. Preserve source order PowerStack then ScanJet, both
cross-page paragraphs, captions, product fields, highlights and the final warranty/ending
mark. Then reconcile the hardware family in a separate checkpoint. Continue books 0091 from
PDF 207, remaining July identities, library 0070/forum 0059 reconciliation, 560-page
accounting, cover verification and standalone JSON/assets closeout. Preserve all 117
classification pins, 27 frozen assembly adapters from batch 101 and three local OCR adapters
from batch 87. Incomplete donated TOCs, full proofreading, human acceptance and original
encoded bytes remain explicit limits. No inferred CD3 association, reader rebuild or
deployment.

July batch 114 finalizes hardware children 0089, 복사기 기능 갖춘 HP 스캔젯 3P, and 0090, RISC 기반 PC
파워스택, as non-owning references into complete hardware bundle 0088. ScanJet is complete on
PDF 205–206 / printed 194–195; PowerStack is complete on PDF 203–204 / printed 192–193.
Direct review of PDF 202–207 confirms both review boundaries and the separate CD ending and
books opening. Canonical identities, hierarchy and absent canonical folios remain unchanged.
Source order 0090/0089 remains distinct from canonical 0089/0090.

The two references retain 95 regions, 75 blocks, forty main paragraphs, seven original
figures, six captions, ten product fields, six highlight rows and 390 physical rows. ScanJet
retains 21 paragraphs, two photos and the publication ending mark; PowerStack retains
nineteen paragraphs, three photos and one software screenshot. Twelve paragraph joins
preserve thirteen boundaries. The OpenGL/Viewfinder and scanner sizing paragraphs each cross
one page boundary. Four within-region word/path wraps and nine word continuations retain
their physical rows. ScanJet ends with the accessories paragraph and its warranty
continuation. Library and hardware banners remain parent-only.

Twelve source notes and three glyph records preserve printed wording, technical claims,
multiplication signs and SCSI-II. Original encoded bytes and product claims remain
unverified. All four classification files reproduce independently and in a fresh process;
all 993 child typed ranges validate, 455 for ScanJet and 538 for PowerStack. All 61 invalid
cases reject, including lost cross-page source pieces, wrong source/canonical order, missing
warranty, invented ending-mark captions, duplicate ownership, lost highlights and premature
family completion. No new mapping, rendering, OCR or source correction was performed.

All 94,744 earlier July files, 375 complete parent files, thirty core modules, 27 frozen
assembly adapters, three local OCR adapters and 117 prior classification pins remain exact.
The unchanged fresh 214-test batch 101 baseline is reused. Three new pins bring required
classification evidence to 120. External status finalizes both children while preserving
immutable native creation-time flags. Hardware family reconciliation remains pending;
library 0070 and forum 0059 remain incomplete.

Two canonical tasks, zero mapped pages and six source lookup pages remain within checkpoint
limits. Totals are 43 readable articles, zero partials, fifteen groups, 32 references and
thirteen unresolved identities across 114 completed checkpoints. Whole July restoration
remains in progress.

Next: reconcile the hardware 0088 family against both final child references and the
complete immutable batch-113-r01/hardware native. Prove the disjoint review scopes,
parent-only banners, both cross-page continuations and final warranty/ending mark. Then
verify books 0091 from the observed PDF 207 / printed 196 opening before mapping its
complete extent, followed by remaining July identities. Continue library 0070/forum 0059
reconciliation, 560-page accounting, cover verification and standalone JSON/assets closeout.
Preserve all 120 classification pins, 27 frozen assembly adapters from batch 101 and three
local OCR adapters from batch 87. Incomplete donated TOCs, full proofreading, human
acceptance and original encoded bytes remain explicit limits. No inferred CD3 association,
reader rebuild or deployment.

July batch 115 reconciles the complete hardware 0088 family across PDF 203–206 / printed
192–195. The immutable batch-113-r01/hardware native remains the sole body owner, and final
ScanJet 0089 and PowerStack 0090 references remain unchanged. Direct review of the four
source pages confirms two distinct complete reviews. Source order 0090/0089 and canonical
order 0089/0090 both remain explicit.

The disjoint partition accounts for all 97 regions, 77 blocks, seven original figures, six
captions, forty main paragraphs, ten product fields, six highlights, 392 physical rows,
twelve paragraph groups, thirteen boundaries and two cross-page paragraphs. The references
cover 95 regions and 75 blocks; the two library/hardware banners remain parent-only.
PowerStack retains OpenGL/Viewfinder across 203–204. ScanJet retains its sizing paragraph
across 205–206 and its final warranty within the accessories paragraph. The publication
ending mark belongs to ScanJet. No unlisted review, duplicate body or inter-review join is
invented.

Three family files reproduce independently and in a fresh process. All 993 existing child
typed ranges and one new title-discrepancy range validate. The printed PowerStack title
includes PC while canonical RISC 기반 파워스택 omits it; both remain unchanged. All 57 invalid
cases reject, including omitted or overlapping regions, blocks, captions, fields,
highlights, rows, joins, boundaries or cross-page paragraphs; reordered children; lost
warranty/ending mark; duplicate ownership; and premature ancestor or issue completion.

All 94,778 earlier July files, 375 parent files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters and 120 prior classification pins remain exact. The
unchanged fresh 214-test batch 101 baseline is reused. Two new family pins bring required
classification evidence to 122. External status completes hardware 0088 while preserving
native and earlier disposition flags as immutable historical evidence. Library 0070 and
forum 0059 remain incomplete. No new mapping, rendering, OCR or source correction was
performed.

One canonical family task, zero mapped pages and four source lookup pages stay within
checkpoint limits. Availability totals remain 43 readable articles, zero partials, fifteen
groups, 32 references and thirteen unresolved identities across 115 completed checkpoints.
Whole July restoration remains in progress.

Next: verify books 0091, 새로 나온 책, from the observed PDF 207 / printed 196 opening. Establish
its complete source extent and separate book-notice contexts before mapping at most six
pages. Canonical next article 0092, 내가 선택한 책, starts at printed 198; confirm its actual
source boundary independently. Then continue remaining July identities, library 0070/forum
0059 reconciliation, 560-page accounting, cover verification and standalone JSON/assets
closeout. Preserve all 122 classification pins, 27 frozen assembly adapters from batch 101
and three local OCR adapters from batch 87. Incomplete donated TOCs, full proofreading,
human acceptance and original encoded bytes remain explicit limits. No inferred CD3
association, reader rebuild or deployment.

## 2026-11-08 — July new-books native complete

July batch 116 completes new-books 0091, 새로 나온 책, across PDF 207–208 / printed 196–197 as
one immutable native. Seven independent notices retain their own descriptions, bibliographic
lines and cover images. Hardware ends on 206; 내가 선택한 책 begins independently on 209. No
separate assembly is required.

The notices cover VBX/API multimedia, virtual reality, PC communications, 3D animation,
Windows 95, information retrieval and Korean TeX. Seven author credits, one translator
credit, seven publishers, seven page counts and seven prices remain literal source fields.
These book credits are not article bylines. Seven individual covers, a separate five-cover
collage and a publication ending mark retain their original pixels and null captions. The
collage creates no additional notices or canonical identities.

All 177 selected, independent and fresh-process files match byte for byte. The native
retains 49 pixel-exact crops, 40 original OCR outcomes, 33 text blocks, 113 physical rows
and 666 typed range occurrences. Seventeen main prose paragraphs, 29 bibliographic fields,
six paragraph groups and seven continuation boundaries validate. Four word wraps within
regions and four word continuations across columns retain their physical source boundaries.
No incoming, outgoing, cross-page or inter-notice prose join is required.

All 40 raw drafts were read before one prospectively timed source correction pass over five
complete contact sheets and two additional text crops. Two retained pre-OCR maps document
the final TeX paragraph split: the last prose row is separated from its adjacent ending
mark. The original 48 crops remain preserved. Zero OCR retries, post-OCR crop changes,
source refinements after serialization or restoration helper failures. Six source notes
preserve printed wording and historical claims, including 한몫에, 익숙치, 어원이나 and the
announcement of three TeX sections followed by descriptions of only two. No missing
description was invented. Original encoded forms and historical claims remain unverified.

All 49 invalid semantic cases reject, including lost notices, paragraphs, rows, fields,
translator credits, covers and continuation sources; swapped publishers; invented article
bylines, captions or collage notices; duplicate bodies; changed source wording; and
premature ancestor completion. All 94,811 earlier July files, thirty core modules, 27 frozen
assembly adapters, three local OCR adapters, the batch 76 figure builder and 122
classification pins remain exact. The unchanged fresh 214-test batch 101 baseline is reused.

One canonical task, two mapped pages and two outside lookup pages (206 and 209) stay within
checkpoint limits. Only 0091 advances to readable/sample-reviewed. Totals are 44 readable
articles, zero partials, fifteen groups, 32 references and twelve unresolved identities
across 116 completed checkpoints. Library 0070, forum 0059 and whole July restoration remain
incomplete.

Next: verify the complete extent of 내가 선택한 책 0092 from its observed PDF 209 / printed 198
opening. Keep its Annotated C++ Reference Manual review and lower-page publisher
advertisement separate, and confirm its ending independently before mapping. Then continue
remaining July identities, library 0070/forum 0059 reconciliation, 560-page accounting,
cover verification and standalone JSON/assets closeout. Preserve all 122 classification
pins, 27 frozen assembly adapters from batch 101 and three local OCR adapters from batch 87.
Incomplete donated TOCs, full proofreading, human acceptance and original encoded bytes
remain explicit limits. No inferred CD3 association, reader rebuild or deployment.

## 2026-11-08 — July chosen-book native complete

July batch 117 completes 내가 선택한 책 0092 across PDF 209–210 / printed 198–199 as one immutable
native. The section contains two independent reader-selected book reviews: The Annotated C++
Reference Manual on 209 and CODE COMPLETE on 210. New-books ends on 208; the independent
Korean-code interview begins on 211. Both lower-page publisher advertisements remain
excluded. No separate assembly is required.

The two photographed readers, 박재현 (현대전자 S/W연구소 연구원) and 신승근 (핸디소프트 SI 사업부 연구원), retain
distinct recommendation quotes and identification captions. They are not assigned article
bylines or book authorship. Eight bibliographic fields preserve each book publisher, printed
author credit, page count and price. The first book is priced at 45.95달러 and the second at
30,000원; no conversion or external verification is implied. Two original portraits include
the books being held; no standalone cover image or additional canonical identity is
invented. The publication ending mark has no caption.

All 151 selected, independent and fresh-process files match byte for byte. The native
retains 38 pixel-exact crops, 35 original OCR outcomes, 28 text blocks, 132 physical rows
and 682 typed range occurrences. Twelve main prose paragraphs, eight bibliographic fields,
two independent quote contexts, two caption associations and seven continuation boundaries
validate. Five prose joins and two portrait-credit joins preserve source order. Four
within-region word or symbol wraps, including Lan/guage and C+/+, remain physical rows. One
word continuation across columns retains 권/의. No incoming, outgoing, cross-page or
inter-review prose join is required.

All 35 raw drafts preceded one prospectively timed source correction pass over four complete
contact sheets. Two retained pre-OCR maps preserve eleven crop refinements that recover
clipped lower glyphs and remove stray text above the ending mark. Both sets of 38 crops
remain preserved. One preflight diagnostic failed because a colored heading had no dark rows
at its threshold; the empty-row check was corrected before OCR, with the failure retained.
Zero recognition retries, post-OCR crop changes or source refinements after serialization.
Eight source notes preserve printed wording and claims, including The Revolution of C++
Programming Language, 함수 이름 로딩, the ANSI approval claim, 템플리트, 망했다(?) and 팀웍. Original scans
remain authoritative.

All 56 invalid semantic cases reject, including missing review content, lost caption or
continuation sources, swapped reader or quote attribution, book credits treated as article
bylines, publisher advertisements included as body content, invented child identities,
repaired source wording and premature ancestor completion. All 95,426 earlier July files,
thirty core modules, 27 frozen assembly adapters, three local OCR adapters, the batch 76
figure builder and 122 classification pins remain exact. The unchanged fresh 214-test batch
101 baseline is reused.

One canonical task, two mapped pages and two outside lookup pages (208 and 211) stay within
checkpoint limits. Only 0092 advances to readable/sample-reviewed. Totals are 45 readable
articles, zero partials, fifteen groups, 32 references and eleven unresolved identities
across 117 completed checkpoints. All seven direct library article owners now have readable
outcomes, but library 0070 and forum 0059 still require explicit family reconciliation.
Whole July restoration remains incomplete.

Next: reconcile library 0070 against its seven complete direct article owners and final
nested references, preserving all immutable packages and historical pending flags. Then
reconcile forum 0059 in a bounded checkpoint. Continue unresolved reader-board 0093 and
children 0094–0098, survey 0099 and children 0100–0102, and video appendix 0103. Verify each
source extent and eligibility independently. Whole 560-page accounting, cover verification
and standalone JSON/assets closeout remain required. Preserve all 122 classification pins,
27 frozen assembly adapters from batch 101 and three local OCR adapters from batch 87.
Incomplete donated TOCs, full proofreading, human acceptance and original encoded bytes
remain explicit limits. No inferred CD3 association, reader rebuild or deployment.

July batch 118 completes library 0070 (마소 열람실) reconciliation under forum 0059.
Its seven direct article owners 0071,0077,0083,0084,0088,0091,0092 are readable across
26 distinct PDF pages 185–210 / printed 174–199. All twenty-two descendants are final:
seven articles and fifteen non-owning references. Library0070 remains a pageless heading
with no separate body, inherited folio, byline or cross-article join. Forum0059 completion
is not inferred from this subgroup checkpoint.

Two classification files reproduce independently and in a fresh process. All 2,398 files
in seven immutable article packages remain exact: 634 regions, 478 blocks, 70 figures and
564 original OCR outcomes. The audit checks 34 leaf-context ranges and 3,516 reference
range occurrences against the correct parent text, blocks, regional bounds and scans.
Four completed article partitions account exhaustively for their regions, blocks and
figures. Seven uncatalogued notices remain parent-owned within public software and CD
articles; no additional canonical identities or duplicate bodies are created. Commercial
source order 0072,0073,0076,0074,0075 and hardware source order 0090,0089 remain distinct
from canonical child order. All fifteen anchors and parent manifests validate.

Seventy-one external resolutions record current library completion while preserving every
original pending flag, source value and package. Original group 0070's child outcomes and
pending descendants, historical article gap notes, commercial native-status summaries and
the four article families' library flags receive exact source-file/JSON-pointer dispositions.
Forum0059 and whole July remain incomplete; original uncertainty and source/canonical
wording distinctions remain active. Five original heading-evidence crops remain pixel exact.
All 41 invalid cases reject, including duplicate bodies, wrong anchors or owner ranges,
missing partitions, altered historical values and premature ancestor completion.

One canonical task, zero new mapped pages, zero outside lookups, zero OCR and zero source
correction passes. All 95,959 earlier July files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters, the batch 76 figure builder and 122 prior classification
pins remain exact. The unchanged fresh 214-test batch 101 baseline is reused. Two new
required classification pins bring the total to 124. Totals remain 45 readable articles,
zero partials, fifteen groups,32 references and eleven unresolved identities across 118
completed checkpoints. Whole July restoration remains incomplete.

Next: reconcile forum 0059 against its completed direct children, nested groups, article
owners and final references in a bounded checkpoint,including library 0070's batch 118
completion records. Preserve immutable packages and historical flags. Then continue
unresolved reader-board 0093 and children 0094–0098, survey 0099 and children 0100–0102, and
video appendix 0103. Verify source extent and eligibility independently. Whole 560-page
accounting, cover verification and standalone JSON/assets closeout remain required.
Preserve all 124 classification pins, 27 frozen assembly adapters from batch 101 and three
local OCR adapters from batch 87. Incomplete donated TOCs, full proofreading, human
acceptance and original encoded bytes remain explicit limits. No inferred CD3 association,
reader rebuild or deployment.

July batch 119 completes forum 0059 (OS·애플리케이션 포럼) reconciliation.
Its five direct children are tool-review group 0060, VRML article 0063, operating-system
group 0064, hardware group 0067 and library group 0070. All thirty-three descendants
have final outcomes: four non-owning subgroups, fourteen readable article owners and
fifteen non-owning references. The forum remains a pageless heading with no separate
body, inherited folio or byline. All canonical parents and source distinctions remain.

Two classification files reproduce independently and in a fresh process. The fourteen
immutable article packages retain all 6,331 files, 1,612 regions, 1,310 blocks, 118 figures
and 1,494 original OCR outcomes. Their 77 distinct PDF pages are 185–210, 481–487,
489–501, 503–519, 521–527 and 529–535. The 274 intervening pages outside these article
extents are explicitly unassigned by this checkpoint; no whole-issue accounting is inferred.
The later source folios differ from the earlier library offset and remain package-local.

The audit validates 163 leaf-context ranges and 3,516 reference range occurrences against
the named package text, blocks, regional bounds and scans. Four completed article partitions
preserve every region, block and figure, including seven uncatalogued parent-owned notices.
Commercial and hardware review order remain distinct from canonical child order. All four
subgroups match their completed leaf packages; the library's fifteen references and four
article partitions match batch 118 exactly. No additional identity or duplicate body is created.

One hundred seventy-nine external resolutions record forum completion against exact source
files and JSON pointers. Original group membership, pending outcomes, article gap notes,
native-status summaries, latest subgroup statements and article-family ancestor flags remain
immutable. Current completion is recorded separately. Twelve original classification crops
remain pixel exact. The tool-review continuation banner 프로그래밍포럼 remains distinct from
the canonical forum title; its original absence observation is scoped to five reviewed pages,
not the whole issue. Later OS/application running headers remain in their article contexts.
All 48 invalid cases reject, including changed ownership, source ranges, subgroup records,
reference anchors, historical values, folio offsets and premature whole-issue completion.

One canonical task, zero new mapped pages, zero outside lookups, zero OCR and zero source
correction passes. All 95,992 earlier July files, thirty core modules, 27 frozen assembly
adapters, three local OCR adapters, the batch 76 figure builder and 124 prior classification
pins remain exact. The unchanged fresh 214-test batch 101 baseline is reused. Two new
required classification pins bring the total to 126. Totals remain 45 readable articles,
zero partials, fifteen groups, 32 references and eleven unresolved identities across 119
completed checkpoints. Whole July restoration remains incomplete.

Next: inspect reader-board heading 0093 and locate its first child 0094, 8월호 주요 기사 안내,
listed at printed page 282. Verify source folios, eligibility and complete extent directly
before mapping; do not infer a global PDF offset. Use a bounded checkpoint, preserving
unresolved outcomes if the lookup ceiling is reached. Then continue children 0095–0098,
survey 0099 and children 0100–0102, and video appendix 0103. Whole 560-page accounting,
cover verification and standalone JSON/assets closeout remain required. Preserve all 126
classification pins, 27 frozen assembly adapters from batch 101 and three local OCR adapters
from batch 87. Incomplete donated TOCs, full proofreading, human acceptance and original
encoded bytes remain explicit limits. No inferred CD3 association, reader rebuild or deployment.

July batch 120 classifies reader-board 0093 (애독자 포럼·게시판) as a non-owning
pageless heading and completes August-preview 0094 across PDF 293–294 / printed
282–283. The source title 8월호 기사 예고 remains distinct from canonical
8월호 주요 기사 안내. Fourteen future-issue topics belong to this single article;
no announced article, supplement, software or current survey body is claimed restored.
The preceding Unix CD event report and following 3M advertisement are excluded.

All 242 selected, independent and fresh-process article files match. The native
retains 60 pixel-exact crops, 58 original OCR outcomes, 54 text blocks, 141 physical
rows, eighteen main prose paragraphs and 770 typed range occurrences. Four local
paragraph joins preserve physical breaks; two word continuations retain their
column-boundary source ranges. The chip illustration interrupts one paragraph.
Two original illustrations have no captions. Three graphics part headings, ten
category contexts, the separate P&P box, four mentioned people and a survey teaser
retain their roles. Mentioned people are not assigned article bylines. No incoming,
outgoing or cross-page prose join or separate article assembly is required.

All 58 raw drafts preceded one prospectively timed source correction pass. Two
retained pre-OCR maps preserve fifteen crop adjustments and both sets of sixty
crops. Two empty colored-label drafts were recovered directly from source. No OCR
retry, post-OCR crop change, within-pass refinement or post-pass source change.
Thirteen source notes preserve printed wording and claims, including 초점해,
Undocument, 천혜 정보, 날/날이 across physical rows, 술잎(?), 갖자기,
생존자격인, 안바이러스연구소, 테크닉을 궁금하다구요 and 일하는 있는.
One new validation-helper failure used the first occurrence of a repeated character
instead of the final character at a column boundary. Its script and log are retained;
the checker now verifies the exact boundary position. Source text, OCR and packages
were unchanged. No source-processing helper failed.

Two classification files also reproduce independently and in a fresh process.
Reader-board0093 retains all five canonical children without an inherited folio or
owned body. Only0094 is readable;0095–0098 and family reconciliation remain pending.
The subscription title 정기구독 안내 and content are observed on PDF538, but no
printed folio is visible there. Canonical page529 is not a verified source folio;
subscription extent and eligibility remain undecided. Absence of an umbrella banner
is scoped to the five reviewed source views, not the whole issue. The survey teaser
on294 does not classify current survey0099 or its children.

All 55 article and sixteen classification invalid cases reject, including missing
topics, paragraphs, source rows or joins, misassigned illustrations, invented captions,
bylines or child identities, survey teaser misclassification, repaired source wording,
inherited folios and premature family or issue completion. All 96,027 earlier July
files, thirty core modules, 27 frozen assembly adapters, three local OCR adapters,
the batch76 figure builder and 126 prior classification pins remain exact. The
unchanged fresh 214-test batch101 baseline is reused. Two new classification pins
bring the issue requirement to128.

Two canonical tasks, two mapped pages and three outside lookup pages (292,295,538)
stay within checkpoint limits. Totals are 46 readable articles, zero partials,
sixteen groups,32 references and nine unresolved identities across120 completed
checkpoints. Whole July restoration remains incomplete.

Next: verify subscription0095 from the observed PDF538 title/content match and locate
advertisement-index0096 listed at canonical printed530. Establish each source folio,
eligibility and complete extent independently; do not assume a global PDF offset.
Continue reader-board children0097–0098 and explicitly reconcile0093, then survey0099
and children0100–0102 and video appendix0103. Whole560-page accounting, cover
verification and standalone JSON/assets closeout remain required. Preserve all128
classification pins,27 frozen assembly adapters from batch101 and three local OCR
adapters from batch87. Incomplete donated TOCs, full proofreading, human acceptance
and original encoded bytes remain explicit limits. No inferred CD3 association,
reader rebuild or deployment.

July batch 121 completes subscription notice 0095 on PDF538 and advertisement
index 0096 on PDF539–540. Their source titles are 정기구독 안내 and 광고색인.
No printed folio is visible on these pages; canonical references529 and530 remain
separate from observed null folios. Adjacent PDF537 is advertising; PDF541 contains
distinct reader-prize/video-CD material with visible folio532. That observation
does not establish the complete extent or eligibility of the next canonical item.

All 209 selected, independent and fresh-process files match:157 subscription files
and52 index files. The natives preserve55 pixel-exact crops,46 original OCR
outcomes,46 text blocks,296 physical reading rows,4,125 typed range occurrences
and nine original table/directory images with null captions. Searchable text
overlapping the original images remains separately source-linked. No byline,
caption, code, prose join or separate assembly is invented.

Subscription retains22 literal rate cells,57 nationwide dealer records in eleven
geographic groups, and44 CD-dealer mentions in fifteen cities. Two geographic
groups cross panel boundaries. Its six tables retain65 logical rows,205 data
cells and13 header cells. The final overseas region occupies two physical lines;
three neighboring empty slots are continuation padding, not new records or blank
data. Three printed header blanks remain explicit. Vertical labels, the printed
sister title 마이트로소프트웨어 CD, header 위도우세계,마소 and dealer 청용사
remain unchanged. Historical prices, accounts and contacts are not certified.

The four advertiser panels retain134 records,536 data cells, sixteen repeated
header cells and68 printed blank phone/product cells. Values are never inherited
into missing cells. Literal page references, including insertion-style48-1,2,3
and64-4, remain strings without assigned PDF destinations or new article identities.
ITEMSCANNER's overflow beyond its table rule remains captured and source-linked.
Fourteen source notes preserve spelling, punctuation and numeric anomalies.
One unresolved y9/99 candidate remains attached to the original 한국3M page-reference
cell. The advertising department contact is not an article byline.

All46 raw drafts preceded one prospectively timed source correction pass.
Two preserved pre-OCR maps contain four crop adjustments and110 original/selected
crops. Two empty label drafts were recovered directly from scans. No OCR retry,
post-OCR crop change, within-pass refinement, post-pass source change or helper
failure occurred. All111 invalid cases reject, including lost cells or records,
filled blanks, false page destinations, wrong source occurrences, lost wrapped
cells, invented captions/bylines and premature family or issue completion.

All96,841 earlier July files, thirty core modules,27 frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and128 classification pins
remain exact. The unchanged fresh214-test batch101 baseline is reused. Two canonical
tasks, three mapped pages and two outside lookup pages537/541 stay within limits.
Totals are48 readable articles, zero partials, sixteen groups,32 references and
seven unresolved identities across121 completed checkpoints. Reader-board0093's
immutable prior disposition remains historical; explicit family reconciliation
still awaits0097–0098. Whole July restoration remains incomplete.

Next: verify reader-card/prize item0097 from the observed PDF541/printed532 and
locate diskette item0098, establishing their eligibility and complete extents
independently within the two-task/six-page/twenty-lookup limits. Then explicitly
reconcile reader-board0093, restore/classify survey0099 and children0100–0102,
and resolve video appendix0103. Whole560-page accounting, cover verification and
standalone JSON/assets closeout remain required. Preserve all128 classification
pins,27 frozen assembly adapters from batch101 and three local OCR adapters from
batch87. Incomplete donated TOCs, full proofreading, human acceptance and original
encoded bytes remain explicit limits. No inferred CD3 association, reader rebuild
or deployment.

July batch 122 preserves reader-card/prize item 0097 on PDF541–544/printed532–535
as an immutable partial native and completes diskette item 0098 on PDF545/printed536.
The independently observed full reader-card extent is541–544 plus the detached
lower postcard reverse/front on546–547. Those two form regions are deferred;
the upper subscription applications and separate giro form on548 are outside
this native. Seven combined source pages exceed the six-page checkpoint ceiling,
so reader-card completion requires a later native and actual assembly.

All347 selected, independent and fresh-process files match:234 reader files and
113 diskette files. The natives retain103 pixel-exact crops,76 original OCR
outcomes,76 blocks,238 physical reading rows,1,698 typed range occurrences,
27 original images and24 literal captions. Nine main reader prose paragraphs
and four diskette paragraphs retain explicit physical-row membership. No prose
join, code, byline or original encoded bytes are inferred.

Reader prizes retain24 photographed offers and35 printed recipient slots, with
source-linked products, providers and telephones. The separate video-CD service
offer retains three requested fields and its own image; it is not appendix0103.
Previous winners retain25 product groups and37 names/localities across all62
heading/member rows. Current and previous recipient counts remain independent.
The current sound-card caption3.8III, photographed box2.8 and previous winner2.8
remain distinct. Two archaic-vowel ᄒᆞᆫ글 occurrences retain explicit Unicode
representation notes. Three quiz boxes stay empty; previous answer 포스피드백 is
not applied to the new quiz. Printed 논산국 and other source wording remain.

Diskette contents retain three disks and eleven entries across34 physical rows,
including the wrapped WinG title. Every section, literal printed page reference,
path and file-description field remains source-linked. No PDF destination,
canonical child identity, software file recovery or CD3 association is inferred.
Four purchase methods preserve seven rows and the literal postal account
014167-31-1059715. The price table retains two logical rows/six data cells, three
header cells and five physical rows/fifteen cells. One printed blank and three
continuation-padding slots remain distinct; wrapped price/postage cells are not
new records. The prose discount claim is not reconciled with the table. The
postponement notice does not establish recovery of an August article.

One prospectively timed source pass follows all76 raw drafts. Three reader maps
and two diskette maps preserve282 original/intermediate/selected crops and15
pre-OCR adjustments. No OCR retry, post-OCR crop change, within-pass source revision
or post-pass source change occurred. One initial mapping helper failure and two
validation helper failures are retained: validation initially selected earlier
matching digits/provider names instead of their caption-field occurrences. The
packages were correct; only the verifier changed. All98 invalid cases reject,
including lost records, wrong source occurrences, filled quiz/table blanks,
false destinations, normalized glyphs and premature card/family completion.

All97,561 earlier July files, thirty core modules,27 frozen assembly adapters,
three local OCR adapters, the batch76 figure builder and128 classification pins
remain exact. The unchanged fresh214-test batch101 baseline is reused. Two
canonical tasks, five mapped pages and four outside lookups540/546/547/548 stay
within limits. Totals are49 readable articles, one partial, sixteen groups,
32 references and five unresolved identities across122 completed checkpoints.
Reader-board0093's prior disposition remains historical and unchanged. Whole
July restoration is incomplete.

Next: restore only the lower reader-card reverse/front on PDF546–547 as the final
0097 native, reusing the saved whole-page views and retaining the separate upper
subscription forms as exclusions. Then actually assemble0097 across541–544 and
546–547 and explicitly reconcile reader-board0093. Restore/classify survey0099
and children0100–0102, then resolve video appendix0103. Whole560-page accounting,
cover verification and standalone JSON/assets closeout remain required. Preserve
all128 classification pins,27 frozen assembly adapters from batch101 and three
local OCR adapters from batch87. Incomplete donated TOCs, full proofreading,
human acceptance and original encoded bytes remain explicit limits. No inferred
CD3 association, reader rebuild or deployment.

July batch 123 preserves the final detached reader-card0097 reverse/front on
PDF546–547 as reader-b. The lower reader-card regions are separate from the upper
subscription application and adjacent subscription-instruction strip. Three
explicit mixed-page exclusions retain that distinction. Neither page has a
visible folio. Page547 uses an evidenced clockwise90 raster transpose without
interpolation; PDF geometry and the original source remain unchanged.

All70 selected, independent and fresh-process native files match. Seventeen
pixel-exact crops retain15 original OCR outcomes,15 text blocks,26 physical rows,
171 current typed range occurrences and two original card images without captions.
Earlier title, instructions and quiz context remain exact in the original
reader-a namespace. No cross-native prose join is required. All98,842 earlier July
files, thirty core modules,27 frozen assembly adapters, three local OCR adapters,
the batch76 figure builder and128 classification pins remain exact. The unchanged
fresh214-test batch101 baseline is reused; all53 invalid cases reject.

The reverse preserves sender/recipient labels, two distinct brand occurrences,
the postal approval seal and boxed recipient postcode137-073. Printed validity
1995.2.1–1997.1.31 and approval 제6호 remain historical, unverified claims. Four
sender fields and six empty sender-postcode slots remain blank. The front retains
마소 카드/1995.7, three survey prompts, an empty quiz oval and an empty reader-voice
rectangle: five blank response areas, without inferred answers or personal data.
Its survey does not classify the separate developer-survey0099 identity.

The supplied front scan clips the left strokes of ordinals1/2/3. Those readable
partial forms are represented with explicit source limitations; complete glyphs,
missing margin width and absent pixels are not reconstructed. The isolated red
mark near the postal approval is preserved in the image without assigning it a
punctuation meaning. Box borders, graphic rules and response-space geometry stay
in the original images; exact historical fonts, whitespace and bytes are unverified.

All15 raw drafts were read before one prospectively timed source correction pass.
Two complete sheets and five source details were checked. The empty red survey
label draft and poorly recognized vertical branding/permit were corrected directly
from scans. One map, zero pre/post-OCR crop changes, retries, within/post-pass source
revisions or helper failures. One canonical task, two mapped pages and two outside
lookups545/548 remain within limits; saved whole-page views were reused.

Both immutable reader natives now preserve all available pages541–544 and546–547,
with diskette0098 on545 remaining a separate body. Actual article assembly is still
required. Totals remain49 readable articles, one partial, sixteen groups,32 references
and five unresolved identities across123 completed checkpoints. Reader-board0093's
historical pending disposition remains unchanged. Whole July restoration is incomplete.

Next: actually assemble reader-card/prize0097 from immutable reader-a(batch122)
and reader-b(batch123) across541–544 and546–547. Preserve all original metadata,
card blanks, clipped source-edge limitations and earlier-native context ranges;
no prose join or new OCR/source correction is required. Then explicitly reconcile
reader-board0093, restore/classify survey0099 and children0100–0102, and resolve
video appendix0103. Whole560-page accounting, cover verification and standalone
JSON/assets closeout remain required. Preserve128 classification pins,27 frozen
assembly adapters from batch101 and three local OCR adapters from batch87. Incomplete
donated TOCs, full proofreading, human acceptance and original encoded bytes remain
explicit limits. No inferred CD3 association, reader rebuild or deployment.

July batch 124 actually assembles reader-card/prize article 0097 across PDF 541–544
and 546–547. The separate diskette guide 0098 on PDF 545 remains excluded. All 312
selected, independent and fresh-process files match, including all 304 files from
both regenerated immutable natives. Original creation-time partial/deferred flags
remain historical; current article coverage is complete, while reader-board 0093
still requires its separate family reconciliation.

All 93 pixel-exact crops, 65 original OCR outcomes, 65 text blocks, 200 physical rows,
28 original images and 24 captions validate. Every custom native metadata field is
projected: 1,380 native typed occurrences, including sixteen earlier-native ranges
owned by reader-a, yield 2,741 current range occurrences and 13,466 checked scalar
values. No cross-native prose join, new OCR, mapping or source correction is required.

The assembly retains nine main prose paragraphs, 24 prize offers, 25 previous-winner
groups and 37 winners with separate source roles. Current offers and earlier winner
counts remain distinct. Both detached card sides retain blank sender fields, six
empty sender-postcode slots and five empty response areas. The clipped left edges
of ordinals 1/2/3 remain explicit source limitations. Page 547 retains its evidenced
clockwise 90-degree orientation and all three subscription-region exclusions.
Canonical metadata, historical wording, glyph candidates and original images remain
unchanged; no answers, absent pixels or CD3 associations are inferred.

All 52 invalid cases reject, and all 214 fresh PDF tests pass. The first validation
helper attempt is retained: its rejection harness omitted StopIteration for a
removed-block test. Only that harness was corrected; source, adapter and exported
package files were unchanged. All 99,101 earlier July files, thirty core modules,
27 previous assembly adapters, three local OCR adapters, the batch 76 figure builder
and 128 classification pins remain exact. The new frozen adapter brings the required
assembly-adapter inventory to 28. One canonical task, zero mapped pages and six
outside lookups (541, 544, 545, 546, 547, 548) remain within checkpoint limits.

Totals are 50 readable articles, zero partials, sixteen groups, 32 references and
five unresolved identities across 124 completed checkpoints. Whole July restoration
remains incomplete.

Next: explicitly reconcile reader-board 0093 against its five completed children
0094–0098, preserving its original group evidence and all native creation-time flags.
Then restore/classify developer survey 0099 and children 0100–0102, and resolve video
appendix 0103. Whole 560-page accounting, cover verification and standalone JSON/assets
closeout remain required. Preserve 128 classification pins, all 28 frozen assembly
adapters in batch124/frozen-adapters-complete.json and three local OCR adapters from
batch87. Incomplete donated TOCs, full proofreading, human acceptance and original
encoded bytes remain explicit limits. No reader rebuild or deployment.

July batch 125 completes reader-board 0093's explicit family reconciliation.
Its five direct children 0094–0098 are distinct readable article owners: next-issue
preview on PDF 293–294, subscription information on 538, advertisement index on
539–540, reader prizes/cards on 541–544 and 546–547, and diskette guide on 545.
The pageless group retains its canonical title and hierarchy, owns no body and
inherits no child folio. Canonical child order remains separate from physical page
order; the intervening diskette never becomes reader-card content.

Two classification files reproduce independently and in a fresh process. All 876
files from the five complete packages remain exact, retaining twelve distinct source
pages, 235 regions, 191 text blocks, 40 original figures and 195 OCR outcomes. Nineteen
package-local context ranges and the original pixel-exact group-classification crop
validate. Fifty-eight external status dispositions resolve original group/member
pending fields, the subscription opening observation and current child ancestor notes.
All original classifications, package metadata and native partial flags remain unchanged.

Absent folios, the advertisement-index y9/99 glyph candidates, card blanks and clipped
ordinal edges remain source limitations. The next-issue survey teaser and reader-card
questions do not classify developer survey 0099. Original banner-absence evidence
remains limited to five reviewed pages, without a whole-issue absence claim. Pages
295–537 are merely outside this family's extents; their other owners and source
categories are not changed or inferred by this checkpoint.

All 42 invalid cases reject, including duplicate bodies, wrong owners, lost source
contexts, invented folios, absorbed diskette content, altered historical flags and
premature issue completion. All 99,458 earlier July files, thirty core modules,
28 frozen assembly adapters, three local OCR adapters, the batch 76 figure builder
and 128 earlier classification pins remain exact. The fresh 214-test batch 124 baseline
is reused. No new mapping, outside source lookup, OCR or source correction was needed.

Only group 0093 gains a current completion disposition. Totals remain 50 readable
articles, zero partials, sixteen groups, 32 references and five unresolved identities
across 125 completed checkpoints. The required classification inventory now contains
130 pins. Whole July restoration remains incomplete.

Next: locate and establish the source scope of pageless developer survey 0099,
'95 개발도구/개발환경 설문조사, within a bounded checkpoint. Determine its own body
and the source roles of children 0100–0102 from scans, without treating the next-issue
teaser or blank reader-card questions as the survey. Restore and classify those
identities in bounded checkpoints, then resolve video appendix 0103. Whole 560-page
accounting, cover verification and standalone JSON/assets closeout remain required.
Preserve 130 classification pins, all 28 assembly adapters from batch124 and three
local OCR adapters from batch87. Incomplete donated TOCs, full proofreading, human
acceptance and original encoded bytes remain explicit limits. No inferred CD3
association, reader rebuild or deployment.

July batch 126 preserves developer survey 0099 opening PDF 550–555 as an immutable
partial native. Direct source review establishes the full extent as 550–557: an
introduction/prize page, five questionnaire pages with independent folios 1–5,
and the separate reply-form reverse/front on 556–557. Those final forms and actual
article assembly remain pending. The earlier reader-card questions and next-issue
teaser do not supply this survey's body. Canonical pageless title and hierarchy stay
unchanged; the printed title is 개발도구 / 개발환경 선호도 조사.

All 450 selected, independent and fresh-process files match. All 115 pixel-exact
crops, 109 OCR outcomes, 109 blocks, 396 serialized rows and 4,541 typed ranges
validate. Six original visuals retain the vertical title/sponsors and five complete
questionnaire layouts; none has a printed caption. All 113 question positions have
source-linked prompts and ordinals. Fifty-six option groups retain 296 alternatives;
567 circled-number occurrences include 270 choices across thirty nine-point rating
rows and one repeated branch-choice marker. Three reference panels retain 39 tools,
six vendor criteria and ten product criteria. Twenty-six serialized tables preserve
407 cells, including shared rank labels and sparse physical rows. No answers are inferred.

The manufacturer subsection heading precedes question54. Eight shared-choice links,
printed question cross-references, the72→78 branch, nine free-response prompts,
three respondent gifts and six-volume manual-set detail retain their source roles.
Prize children0100–0102 remain unclassified. Printed interval overlaps, missing
opening parenthesis in tool37, combined21.22./31,32 labels, differing option counts
and source녀 remain. A small stroke between20 and세트 in the first prize line is
explicitly uncertain; no glyph identity or original character count is invented.
Vertical title/sponsors serialize as two logical lines; original typography remains
in the image. Full proofreading, human acceptance and original bytes remain unverified.

Three pre-OCR maps retain108 crop adjustments and one ordering-only refinement.
All109 drafts were read before one prospectively timed source pass; zero retries,
within-pass revisions after serialization, post-pass changes or post-OCR crop changes.
Two mapping-helper failures and one export-parser failure are retained. The export
parser was adjusted to accept printed31,32 without a following period; source text,
OCR and crop pixels were unchanged. All54 invalid cases reject. All99,489 earlier
July files, thirty core modules,28 frozen assembly adapters, three local OCR adapters
and130 classification pins remain exact. The fresh214-test batch124 baseline is reused.
One canonical task, six mapped pages and ten outside lookup pages remain within limits.

Totals are50 readable articles, one partial, sixteen groups,32 references and four
unresolved identities across126 completed checkpoints. Whole July remains incomplete.

Next: restore only survey0099 reply-form pages556–557 as a separate immutable native,
then actually assemble550–557 while preserving every question/choice/reference range,
original visual and source uncertainty. Reuse successful opening OCR and the closed
source pass. Classify prize children0100–0102 in bounded reference checkpoints after
assembly, then resolve video appendix0103. Whole560-page accounting, cover verification
and standalone JSON/assets closeout remain required. Preserve130 classification pins,
all28 frozen assembly adapters from batch124 and three local OCR adapters from batch87.
Incomplete donated TOCs remain an explicit verification limit. No inferred CD3
association, reader rebuild or deployment.

July batch 127 preserves developer survey 0099 reply-form reverse/front on PDF
556–557 as a second immutable native. All eight source pages550–557 are now
preserved across two natives; actual article assembly remains a separate checkpoint.
Both final pages have no printed folio. The following Haitai RISCstation
advertisement558 remains outside the survey. Canonical identity and hierarchy stay
unchanged; prize children0100–0102 remain unclassified.

All502 selected, independent and fresh-process files match. All125 pixel-exact
crops,123 OCR outcomes,123 blocks,178 nonempty reading rows and2,005 current typed
ranges validate. Two complete original page images retain the mixed-orientation
postal reverse and the23-row response grid, including its dotted cut line. There
are113 numbered blank response fields, with227 earlier-native ranges retaining
the opening title and all113 question ordinals/prompts in their original namespace.
No answers, participant, ranks or ratings are inferred. Uneven field widths and
all labels remain, including31's separate instruction cell,73's unusual header
position and88's absent direct-entry instruction. Phone/FAX parentheses and separator
strokes remain punctuation, with no inferred blank-character count.

The reverse retains its two introduction paragraphs, sponsors, magazine brand,
six-line postal permit, two blank sender lines and six empty sender postcode boxes.
The historical Microsoft recipient address,11th floor and boxed135-090 postcode
remain distinct from respondent fields. No current postal validity is asserted.
A small raised circular mark after Microsoft is explicitly unresolved; its interior
symbol and original character count are not invented. Four lossless source-only
quarter-turn details support reading sideways text; original pages and OCR inputs
remain unrotated. Full proofreading, human acceptance and source bytes remain
unverified.

Two pre-OCR maps retain four crop adjustments. All123 drafts were read before
one prospectively started source pass, resumed without restarting; zero OCR retries,
source revisions after first serialization, post-pass changes or post-OCR crop changes.
One retained metadata revision restricts the main-prose index to the two introduction
paragraphs; the first exact export remains saved, with text/OCR/images unchanged.
One retained verifier failure corrects an overly strict touching-boundary assumption:
independently measured fields36→37 retain a thin rule-width gap. No source geometry
was changed. All55 invalid cases reject; all100,976 earlier July files, thirty core
modules,28 frozen assembly adapters, three local OCR adapters and130 classification
pins remain exact. The fresh214-test batch124 baseline is reused. One canonical
task, two mapped pages and three outside lookups remain within the checkpoint limits.

Totals remain50 readable articles, one partial, sixteen groups,32 references and
four unresolved identities across127 completed checkpoints. Whole July remains
incomplete.

Next: actually assemble survey0099 PDF550–557 from the exact batch126 opening
and selected batch127-r02 reply-form natives. Preserve every question, choice,
reference, blank form field, postal role, original visual and source uncertainty;
resolve creation-time pending flags externally without changing either native.
No prose join, new OCR or source correction is needed. Classify prize children
0100–0102 after assembly, then resolve video appendix0103. Whole560-page accounting,
cover verification and standalone JSON/assets closeout remain required. Preserve
130 classification pins,28 frozen assembly adapters from batch124 and three local
OCR adapters from batch87. Incomplete donated TOCs remain an explicit verification
limit. No inferred CD3 association, reader rebuild or deployment.

July batch 128 actually assembles developer survey 0099 across PDF 550–557 from
its two immutable native packages. The complete survey is now readable and
sample-reviewed. The opening introduction/prizes, five questionnaire pages and
reply-form reverse/front remain in source order, with no cross-native prose join.
Only the questionnaire has independent printed folios 1–5; no folio or global
page offset is inferred for the other pages. Advertisement 558 remains outside
the survey, and prize children 0100–0102 remain pending separate classifications.

All 960 selected, independent and fresh-process assembly files match, including
all 952 native files independently regenerated from their original recipes. All
240 source crops, 232 original OCR outcomes, 232 unchanged text blocks, eight
original visuals and 574 reading rows validate. There are no printed captions.
All 6,773 native typed occurrences project correctly, including 227 earlier-native
ranges held by the reply-form package. All 13,995 current ranges and 68,549
metadata scalar values validate against original content and owning namespaces.
Original corrections, scope flags and partial states remain unchanged inside the
embedded natives; current dispositions resolve their completed source-pass,
reply-form and assembly deferrals.

All 113 questions pair with their 113 blank response fields through explicit
source ranges. The assembly retains 56 option groups with 296 alternatives,
567 circled-number occurrences, thirty nine-point rating rows, three reference
panels, eight shared-choice associations, the 72→78 branch, nine free-response
prompts and three respondent prizes. The 139 serialized tables retain 777 cells,
including empty response cells. The form preserves its 23 physical grid rows,
uneven cell widths, special headers and phone/FAX punctuation. No participant,
answer, rank, rating or survey result is inferred.

The postal reverse retains two introduction paragraphs, its historical permit,
two blank sender lines, six empty sender postcode boxes and the distinct Microsoft
recipient address with boxed 135-090. Four sideways text regions retain original
unrotated OCR and source-only reading details. Both unresolved small marks remain
explicit: the stroke in the first prize line and the raised mark after Microsoft.
Source anomalies, original typography, blank-character uncertainty and historical
claims remain unchanged; no original bytes or current postal validity are asserted.

All 214 fresh PDF tests pass, and 57 invalid cases reject. All 103,077 earlier
July files, thirty core modules, 28 prior frozen assembly adapters, three local
OCR adapters and 130 classification pins remain exact. The new survey adapter
brings the required frozen inventory to 29 files. One report-only amendment replaces
an inherited native-file total of 304 with the verified 450+502=952; the initial
report is retained and no exported content changed. No mapping, new rendering,
OCR or source correction was needed. One canonical task and five reused source
lookups remain within the checkpoint limits.

Totals are 51 readable articles, zero partials, sixteen groups, 32 references and
four unresolved identities across 128 completed checkpoints. Whole July remains
incomplete.

Next: classify prize children 0100 and 0101 as bounded source-linked references
into the complete survey, then classify 0102. Preserve their canonical identities,
source wording, quantities and the first prize's explicit uncertain mark. Resolve
video appendix 0103 separately. Whole 560-page accounting, cover verification and
standalone JSON/assets closeout remain required. Preserve all 130 classification
pins, the 29 frozen assembly adapters from batch 128 and three local OCR adapters
from batch 87. Incomplete donated TOCs, full proofreading, human acceptance and
original encoded bytes remain explicit limits. No inferred CD3 association,
reader rebuild or deployment.

July batch 129 finalizes survey prize children 0100 and 0101 as separate non-owning
references into complete developer survey 0099. Both offers are single printed
lines on PDF 550, without printed folios. Their anchors are a-prize-1 and a-prize-2;
the parent owns the body once. Canonical titles, identities, hierarchy and null
page references remain unchanged. The invitation, title and sponsors are retained
as parent context, while neighboring offers, questionnaire and reply forms remain
outside each child's intrinsic scope.

The first offer retains Visual C++ 2.0, printed quantity 20 sets and its explicit
uncertain stroke before 세트. The second retains 20 manual sets, each described
as six volumes in one set. No symbol or original character count is invented;
no software/manual files, fulfillment, participant or CD3 association is inferred.
The original sponsor remains distinct from an author. Prize child 0102 and video
appendix 0103 remain unresolved.

Four classification files reproduce independently and in a fresh process. All
18 typed range occurrences validate, nine per child, covering two distinct source
regions/blocks and three shared parent-context regions. Nineteen frozen child-status
fields receive external dispositions while all original parent/native records stay
unchanged. Only 0100 and 0101 are final; aggregate child completion remains false
until 0102 is classified. All 37 invalid cases reject. All 104,082 earlier July
files, 960 complete survey files, thirty core modules, 29 frozen assembly adapter
files, three local OCR adapters and 130 earlier classification pins remain exact.
The unchanged 214-test batch 128 baseline is reused. No new OCR, source correction,
mapping or rendering was needed; two canonical tasks and one reused source-page
lookup remain within limits.

The first preparation process terminated with exit 143 before writing checkpoint
inputs. Two dependent helpers then failed on the missing inputs. All three outcomes
are retained; successful preparation completed before those helpers were rerun.
No package, ledger, source text or OCR changed during the failed attempts.

Totals are 51 readable articles, zero partials, sixteen groups, 34 references and
two unresolved identities across 129 completed checkpoints. The required final
classification inventory now contains 133 pins. Whole July remains incomplete.

Next: classify prize child 0102 from the third offer on PDF 550, retaining printed
wording and quantity 150 while preserving its different canonical title order.
Then resolve video appendix 0103 separately. Whole 560-page accounting, cover
verification and standalone JSON/assets closeout remain required. Preserve all
133 classification pins, 29 frozen assembly adapter files from batch 128 and three
local OCR adapters from batch 87. Incomplete donated TOCs, full proofreading,
human acceptance and original encoded bytes remain explicit limits. No inferred
CD3 association, reader rebuild or deployment.

July batch 130 finalizes survey prize child 0102 as a non-owning reference to
anchor a-prize-3 in complete developer survey 0099. Its entire intrinsic scope is
one printed offer line on PDF 550, without a folio. Printed 개발자용 레퍼런스
CD-ROM (150개) retains its different word order and spacing from canonical
개발자용 CD-ROM 레퍼런스(150개). The quantity remains 150, with unit 개. No CD-ROM
contents, fulfillment, participant or CD3 association is inferred. The title,
sponsors and invitation remain parent context, not an additional child body.

All three survey prize children 0100–0102 are now final at three distinct anchors,
with no duplicate bodies. The two earlier references remain unchanged, including
the first offer's uncertain mark and the second offer's six-volume set detail.
An external disposition supersedes batch 129's pending-child state and resolves
all nineteen frozen child-status fields. Original native/parent flags and the
previous disposition remain immutable historical evidence.

Three classification files reproduce independently and in a fresh process. All
eight current child typed ranges validate; all 26 ranges across the three child
references also validate in the assembled parent and original native namespaces.
All 35 invalid cases reject. All 104,120 earlier July files, 960 survey package
files, thirty core modules, 29 frozen assembly adapter files, three local OCR
adapters and 133 previous classification pins remain exact. The unchanged
214-test batch 128 baseline is reused. No new OCR, source correction, mapping
or rendering was needed. One canonical task and one reused source-page lookup
remain within the checkpoint limits; no helper failure occurred.

Totals are 51 readable articles, zero partials, sixteen groups, 35 references and
one unresolved identity across 130 completed checkpoints. The required final
classification inventory now contains 135 pins. Whole July remains incomplete.

Next: establish the source scope and eligibility of video appendix 0103,
7월 부록 : 윈도우즈 95 교육용 비디오 테이프. Inspect evidence before deciding whether
it has an extractable printed body or represents non-PDF media; do not infer
absence from its title. Keep the earlier reader-card video offer distinct unless
source evidence proves a relationship. Then complete whole 560-page accounting,
cover verification and standalone JSON/assets closeout. Preserve all 135
classification pins, 29 frozen assembly adapter files from batch 128 and three
local OCR adapters from batch 87. Incomplete donated TOCs, full proofreading,
human acceptance and original encoded bytes remain explicit limits. No inferred
CD3 association, reader rebuild or deployment.

July batch 131 establishes bounded source evidence for video appendix 0103,
7월 부록 : 윈도우즈 95 교육용 비디오 테이프. PDF 6's separate yellow contents
panel explicitly names the educational videotape as the July appendix, with
no page locator; PDF 1's Windows 95 videotape-gift badge corroborates it.
The printed promotional lines remain historical source claims. Neither notice
supplies the videotape contents or establishes a complete printed companion.

Direct structural review covers fourteen PDF pages: 1, 4–15 and 541. The two
donated TOC images match advertisement 4 and first contents page 5, leaving
the relevant notice on 6 outside that donated pair. Eight later pages 8–15
are Office, Hangul, printer and notebook advertisements. Page 541's existing
reader-card offer converts personal-event tapes to video CDs; it remains
separate from the Windows 95 educational videotape. Its 60-minute CD detail
is not an appendix duration. The supplied PDF directory contains only its
21 PDFs, and July's PDF reports zero embedded files. These bounded checks
make no claim about media elsewhere or the absence of a scanned body.

Seven classification-evidence files reproduce independently and in a fresh
process. Two notice crops match their retained source pixels exactly; six
current/native byte ranges verify three unchanged reader-offer fields.
All eighteen unsupported-claim cases reject, including offer conflation,
borrowed duration, invented VHS format, recovered media, a synthetic body,
whole-PDF absence and premature final eligibility. All 104,152 earlier July
files, thirty core modules, 29 frozen assembly adapter files, three local OCR
adapters and 135 prior classification pins remain exact. The unchanged
214-test batch 128 baseline is reused. One canonical task, zero mapped pages,
fourteen PDF lookups plus two donated images stay within checkpoint limits.
No OCR, article source correction or existing package modification occurred.
Initial discovery views were not prospectively timed; subsequent contents and
reader-page review has a recorded start, without invented earlier chronology.

0103 retains unresolved classification/availability and no restored body;
its announced videotape medium is now evidenced, while final printed-body
eligibility awaits whole-page accounting. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved identity across
131 completed checkpoints. Two new required evidence pins bring the total to
137. This completes the bounded investigation, not the July restoration pass.

Next: initialize the complete 560-page accounting ledger from the 51 selected
body owners, retained region-map exclusions and source-review records. Reuse
these fourteen structural observations, then inspect unaccounted pages in
batches of at most twenty. Finalize 0103's eligibility/media-gap outcome only
from the resulting evidence; do not substitute the reader-card service or
invent a printed body. Cover verification and standalone JSON/assets
export, reproduction and issue closeout remain required. Preserve all 137
classification pins, 29 frozen assembly adapter files from batch 128 and
three local OCR adapters from batch 87. Incomplete donated TOCs, full
proofreading, human acceptance and original encoded bytes remain explicit
limits. No inferred CD3 association, reader rebuild or deployment.

July batch 132 initializes the complete 560-slot source-page accounting ledger.
The 51 readable canonical body owners occupy 324 distinct PDF pages with
324 owner/page assignments and no shared body pages. Every selected source-map
region, page geometry and original folio stays attached to its existing owner.
All 540 original excluded regions across 308 pages are retained verbatim and
remain pending explicit reconciliation; none is automatically labeled an
advertisement, page furniture, blank space or another article's content.

Fourteen structural observations from batch 131 are reused without new page
lookups. Thirteen non-body pages are fully accounted at this stage: cover 1,
advertisement 4, contents 5–6, contents/imprint 7 and advertisements 8–15.
Reader page 541 retains both its original article ownership and the separate
structural observation; that observation does not silently complete its excluded
regions. Primary material is known on 337 pages, with 223 primary classifications
pending. Whole-page accounting is complete on thirteen pages and pending on
547, including already restored article pages whose remaining areas still need
explicit reconciliation. These are accounting limits, not newly missing bodies.

A discovery index pins 360 earlier review, preflight, mapping and correction
records and retained renders for 388 distinct pages. Every indexed record remains
pending interpretation: planned extents, render existence and OCR completion
are not treated as evidence of whole-page review. Prior observations can be
reused after their actual scope and original source context are verified.

Six accounting files reproduce independently and in a fresh process. Validation
checks every physical slot, all selected owners/regions, original map exclusions,
source geometry and recorded folios against the retained maps. All 26 invalid
accounting models reject, including a dropped reader owner, invented video body,
donor image counted as an extra PDF page, unknown areas assumed blank, automatic
exclusion classification and premature whole-issue completion. All 104,204 earlier
July files, thirty core modules, 29 frozen assembly adapter files, three local
OCR adapters and 137 previous classification pins remain exact. The unchanged
214-test batch 128 baseline is reused. No new source lookup, mapping, OCR, source
correction or canonical outcome change occurred.

All 103 canonical entries and their totals remain unchanged: 51 readable,
zero partials, sixteen groups, 35 references and one unresolved video appendix.
Checkpoint count is 132; the required evidence inventory now has 138 pins,
including the accounting manifest. July's restoration goal remains active.

Next: reconcile the indexed prior source reviews and all original map exclusions,
retaining explicit evidence for actual page coverage and material classes. Review
up to twenty unaccounted pages in the next bounded checkpoint; the initial
candidates are 2, 3 and 16–33, subject to qualifying retained evidence. Preserve
all 560 slots and the existing article ownership. Finalize video 0103's eligibility
and media-gap outcome after accounting, then verify the cover and build/reproduce
the standalone JSON/assets collection and issue closeout. Preserve all 138 required
evidence pins, 29 assembly adapter files and three local OCR adapters. Incomplete
donated TOCs, full proofreading, human acceptance and original encoded bytes
remain explicit limits. No inferred CD3 association, reader rebuild or deployment.

July batch 133 advances complete structural page accounting to 355 of 560 pages.
Twenty new declared lookups, PDF 2–3 and 16–33, are independent advertisements.
Their complete page layouts were inspected in five labeled structural sheets;
the original 2200-pixel renders remain preserved. Product, corporate and service
advertisements stay outside article extraction. Stargate CD-ROM on 24 and
Words Change95 on 29 are distinct from the Windows 95 videotape appendix.
No instructional appendix body was observed in this bounded set; no whole-PDF
absence or fine-print transcription claim is made.

All 324 selected body pages now have explicit retained full-page/source-review
bindings from 58 original review records. Nine bindings follow original
render-input pins to reused source images. Thirty-eight early page bindings also
carry explicit saved full-page/overlay preflight attestations, avoiding reliance
on article page lists alone. The initial 315-page index, nine-image bridge version
and stronger final binding version remain preserved. No prior source pass was
reopened and no earlier review chronology was invented.

All 83 distinct original exclusion notes were read and reconciled against the
retained maps and review evidence. Of 540 regions, 537 now have explicit outcomes:
525 page-furniture regions, nine independent advertisements, one publisher notice
and two publisher promotions. All original rectangles, coordinate systems and
source notes remain unchanged. Three subscription-form regions on 546–547 remain
pending: the upper postcard reverse, subscription application and instructions/
photograph strip. Their exclusion from reader0097 does not establish whether
they belong to subscription0095, whose selected package covers 538. No new owner
or complete related-body coverage is inferred; separate scope review is required.

The 51 selected owners and 324 body/page assignments remain unchanged. Structural
accounting is complete for 322 body pages and 33 non-body pages. Primary material
is known on 357 pages; 203 primary classifications and 205 whole-page accounting
outcomes remain pending, including the two subscription-form pages. The original
360-record discovery index keeps its historical pending flags; final body
bindings provide external dispositions, while non-body evidence still needs
reconciliation. Unreviewed areas are not assumed blank or advertising.

Seven accounting files reproduce independently and in a fresh process. All 31
invalid accounting/provenance cases reject, including lost owners, invented video
content, changed source geometry, weak page-list-only review, incorrect retained
render bridges, automatic subscription ownership and premature completion.
All 104,244 earlier July files, thirty core modules, 29 frozen assembly adapter
files, three local OCR adapters and 138 prior evidence pins remain exact. The
unchanged 214-test batch 128 baseline is reused. One accounting task, twenty
outside page lookups, zero mapped article pages, zero OCR and zero source
correction passes stay within checkpoint limits. All 103 canonical entries and
their totals remain unchanged; checkpoint count is 133 and required evidence
pins total 139. July's restoration goal remains active.

Next: resolve the three subscription-form exclusions using subscription538,
reader-card546–547 and separate giro548 source context before deciding whether
additional canonical body restoration is required. Reconcile qualifying retained
non-body reviews, then continue bounded review of remaining pages; the next
untouched contiguous candidates are 34–53. Preserve all 560 slots and existing
body owners. Final video0103 eligibility/media-gap disposition, cover verification
and standalone JSON/assets export, reproduction and issue closeout remain required.
Preserve all 139 evidence pins, 29 assembly adapter files and three local OCR
adapters. Incomplete donated TOCs, full proofreading, human acceptance and original
encoded bytes remain explicit limits. No inferred CD3 association, reader rebuild
or deployment.

July batch 134 resolves the three subscription-form scope questions through direct
review of PDF 538, 546, 547 and 548. Subscription entry 0095 includes the upper
postcard reverse on 546, the application and both instruction/benefit strips on
547, and the complete three-panel publisher giro form on 548. The explicit
subscription headings, matching six-month/annual prices and repeated giro number
3000696 connect these portions to the preserved notice on 538. The multipurpose
giro also lists other publications and purchase uses; those remain form options,
not additional canonical articles. Reader0097's existing card portions stay separate.

The selected 157-file subscription notice remains unchanged, but its current
article availability is now partial: pages 546–548 require restoration and actual
assembly with 538. All 312 reader assembly files remain unchanged. The dependent
reader-board0093 completion disposition is reopened for subscription0095 only;
its identity, hierarchy, other children and original batch125 evidence are preserved.
No original package completion flags or prior source reviews are overwritten.

Four scope evidence files reproduce byte for byte in three separate process
exports. The clockwise547 review image is an exact pixel transpose of the retained
source. All 22 invalid scope cases reject, including omitted forms, changed reader
ownership, invented folios, altered exclusion rectangles, stale ancestor completion
and premature restoration/accounting claims. All 104,327 earlier July files,
thirty core modules, 29 assembly adapter files and three local OCR adapters remain
exact. The unchanged 214-test batch128 baseline is reused. Three optional template
reads returned missing-file errors; neither changed source or export processing.
There were no OCR, mapping, transcription correction or export failures.

This checkpoint uses two canonical scope tasks, four source lookups and zero
mapped pages. The ancestor change is a derived dependency status, not a new group
classification. Totals are 50 readable articles, one partial, sixteen groups,
35 references and one unresolved video appendix, across 134 completed checkpoints.
The required evidence inventory now has 140 pins. Batch133's accounting remains
a frozen snapshot of 355 complete pages and 205 pending; the new scope disposition
supersedes its three undecided form labels without pretending the forms have been
restored. Selected ownership and page totals must be rebased after restoration.

No printed folios are inferred for these four pages. Form blanks, photographs,
printed payment options and the instruction strip's supplied-edge limit must be
preserved. No absent text, historical account validity, exact fonts or encoded
bytes are inferred. Structural scope review is not full transcription proofreading.

Next: restore subscription0095 portions on PDF546–548 in a new bounded native,
using reviewed maps and the default Tesseract pipeline. Preserve the original538
notice and reader0097 assembly. Then actually assemble subscription538/546–548,
reconcile dependent group0093 and rebase source-page/exclusion accounting. Continue
qualifying retained non-body reviews and bounded outside-page review, with34–53
the next untouched contiguous candidates. Final video0103 eligibility/media-gap
disposition, cover verification and standalone JSON/assets export, reproduction
and issue closeout remain required. Preserve140 evidence pins,29 assembly adapters
and three local OCR adapters. Incomplete donated TOCs, full proofreading, human
acceptance and original encoded bytes remain explicit limits. No inferred CD3
association, reader rebuild or deployment.

July batch 135 preserves subscription0095 forms on PDF546–548 as a separate
immutable partial native. Upper546 is the subscription postcard reverse;lower546
and the response card on547 remain reader0097 material. The application, benefit
and instruction strips, two separate photograph occurrences and three-panel giro
form are preserved. A direct boundary lookup also finds subscription rates on the
reverse549, beside a distinct publisher-information panel. That newly identified
subscription portion is deferred to a later native;assembly with538 is not yet due.

All163 selected, independent and fresh-process package files match. The native
retains44 pixel-exact crops,37 original OCR outcomes,37 text blocks,97 serialized
reading rows,552 typed range occurrences and seven original images without captions.
Four sender fields, six sender-postcode slots, four empty application checkboxes,
blank payment date and the three giro panels retain unfilled values. Each panel's
printed3000696 occurrence has its own source range;amounts,subscriber data,seals,
message and subscription interval are not filled from printed examples or rates.
Multipurpose publication/book options remain source fields,not new article identities.

All37 raw drafts were read before one prospectively timed source correction pass.
Five pre-OCR crop repairs retain both original map/crop sets. The first OCR-stage
audit found one figure's boundary overlapping the reader exclusion by one rounded
pixel column. A separate revised stage trims only that figure's left margin;
all37 text crops,raw drafts and TSVs are reused exactly without recognition reruns.
Derived compatibility settings explicitly pin the original execution settings/map.
The failed audit and original stage remain preserved. No text crop changes after
OCR,no retries,and no within-pass or post-pass transcription refinements occurred.

The source instruction sentence ends at the supplied scan edge after 그리고 주소 변경;
no following words are invented. Three MICR control-mark groups use scan-linked
placeholders with unknown glyph identities and encoded-character counts. Visible
digit groups300 and0696 remain distinct. Literal 정풍,아래난이,전 은행99번 and the
인터넷/인터네트 variation remain. Curved slogans,logos and printed square markers
have explicit serialization conventions;97 reading rows do not imply97 straight
physical typeset rows. Historical prices,payment validity,exact fonts/bytes,full
proofreading and human acceptance remain unverified.

All39 invalid semantic cases reject. All104,365 earlier July files,thirty core
modules,29 assembly adapter files,three local OCR adapters and140 classification
pins remain exact. The unchanged214-test batch128 baseline is reused. One canonical
task,three mapped pages and two outside lookups538/549 stay within limits. Totals
remain50 readable articles,one partial,sixteen groups,35 references and one unresolved
video appendix across135 completed checkpoints. Four subscription source pages now
exist across the unchanged538 notice and this native;549 and actual assembly remain.
Batch133 accounting is still a frozen355-complete/205-pending snapshot with an
explicit current scope override;it must be rebased after the subscription assembly.

Next: verify the final subscription portion on PDF549 and its following boundary,
then restore that portion in a separate bounded native,with explicit treatment of
the neighboring publisher-information panel. Preserve both existing subscription
natives and reader0097. Actually assemble subscription538/546–549 only after all
eligible portions are preserved,then reconcile reader-board0093 and rebase page/
exclusion accounting. Continue remaining non-body review,starting with untouched
34–53 where retained evidence does not already qualify. Final video0103 eligibility/
media-gap disposition,cover verification and standalone JSON/assets export,
reproduction and issue closeout remain required. Preserve140 classification pins,
29 assembly adapters and three local OCR adapters. No inferred CD3 association,
reader rebuild or deployment.

July batch 136 preserves the final subscription0095 column on PDF549 as a separate
immutable native. Direct review of548–550 confirms the giro reverse's four magazine
rate blocks and two-line book-remittance note, the distinct excluded corporate
purpose/business/shareholder panel, and the independent survey0099 opening550.
No printed folio or prose join is inferred. All five known subscription pages
538/546–549 are now preserved across three natives; actual assembly remains required.

All29 selected, independent and fresh-process package files match. The native
retains six pixel-exact crops, five original OCR outcomes, five text blocks,
fourteen physical reading rows,114 typed range occurrences and one original image
without a caption. Eight duration/price pairs preserve their separate source
occurrences, including repeated65,000/33,000 rates. Five filled square list markers
are not response checkboxes. Literal 인터네트, corner quotation marks and the complete
book-remittance sentence remain. Publication options do not become new identities.

All five drafts were read before one prospectively timed source correction pass.
One map required no crop repairs, recognition retries, within-pass refinements or
post-pass source changes. The contact sheet's canvas clipped the last remittance
row; the complete original column and separate complete crop were directly viewed.
The underlying source crop was complete and unchanged. All27 invalid semantic cases
reject. Historical rates and claims, exact glyph bytes, full proofreading and human
acceptance remain unverified; original images retain the printed typography.

All105,205 earlier July files, thirty core modules,29 assembly adapter files,
three local OCR adapters and140 classification pins remain exact. The unchanged
214-test batch128 baseline is reused. One canonical task, one mapped page and two
outside lookups548/550 stay within limits. Totals remain50 readable articles,
one partial, sixteen groups,35 references and one unresolved video appendix across
136 completed checkpoints. Subscription0095 stays partial until actual assembly;
reader-board0093 stays incomplete. Batch133 accounting remains a frozen
355-complete/205-pending snapshot with an explicit current scope override.

Next: actually assemble subscription538/546–549 from the three immutable natives,
projecting all source ranges, rate occurrences, blank form fields, original OCR
execution provenance, the scan-edge instruction limit and unresolved MICR marks.
Keep reader0097 ownership distinct. Then reconcile reader-board0093 and rebase
selected ownership and page/exclusion accounting. Continue remaining non-body
review, starting with untouched34–53 where retained evidence does not already
qualify. Final video0103 eligibility/media-gap disposition, cover verification,
standalone JSON/assets export, reproduction and issue closeout remain required.
Preserve140 classification pins,29 assembly adapters and three local OCR adapters.
No inferred CD3 association, reader rebuild or deployment.

July batch 137 actually assembles subscription0095 across PDF538/546–549 from
three immutable natives. The notice, shared postcard/application portions, giro
form and final rate/remittance column now form one readable article. No cross-native
prose join, new page lookup, recognition or source correction was performed.
Three closed source passes, scope decision134 and final extent review136 remain
pinned evidence; no new visual review is claimed. Reader0097 and following
survey0099 retain separate ownership. Reader-board0093 reconciliation is still pending.

All357 selected, independent and fresh-process assembly files match, including
all349 original native files. The independent assembly consumes three independently
regenerated natives. All91 crops match the original oriented page pixels;78 source
blocks and78 OCR outcomes retain their bytes. Thirteen original images, zero
captions and262 serialized reading rows remain. Some form/logo rows are logical
serializations, so262 does not certify straight physical typeset rows.

All2,249 native metadata ranges project into4,496 current range occurrences;
28,608 metadata scalar values and three earlier-native context links validate.
Six notice tables retain65 logical rows,205 data cells,13 header cells, three
printed blanks and three continuation-padding slots. The wrapped overseas cell
stays one record. All22 notice rate cells,57 national dealer records in eleven
groups and44 CD-dealer mentions in fifteen cities remain. The final column's
eight price/duration pairs preserve repeated amounts as separate source occurrences.

Four sender fields, six postcode slots, four application checkboxes, payment
date, three giro panels, seals, amounts, subscriber fields, message and subscription
period stay unfilled. Both photograph occurrences remain distinct. All table,
image and form references point into the correct native namespace. The supplied
instruction edge still ends after 그리고 주소 변경. Three MICR control-mark groups
retain unknown glyph identities and encoded-character counts; visible300/0696
remain separate. No omitted words, current payment validity or machine encoding
is invented. Literal source wording, source-edge limits and glyph policies remain.

The37 batch135 recognition outcomes retain their original execution pins and
explicitly derived compatibility settings. Assembly performs no additional OCR.
All59 invalid cases reject, including swapped repeated rates/giro occurrences,
lost tables/dealers, filled blanks, stale image/table references, false physical-row
claims, erased source limits and premature ancestor completion. All214 fresh PDF
tests pass. All105,336 earlier July files, thirty core modules,29 prior assembly
adapter files, three local OCR adapters and140 classification pins remain exact.
The new frozen subscription adapter raises the required adapter inventory to30.
No processing, export, validation-helper or reproduction-report failure occurred.

One canonical assembly task uses zero mapped pages and zero new outside lookups.
Totals are51 readable articles, zero partials, sixteen groups,35 references and
one unresolved video appendix across137 completed checkpoints. Batch133's frozen
355-complete/205-pending accounting snapshot remains unchanged, with an explicit
scope override pointing to the completed assembly. Whole July restoration remains
in progress. Full proofreading, human acceptance, historical claims and exact
source glyph/encoded bytes remain unverified; no CD3 association is inferred.

Next: reconcile reader-board0093 against the completed subscription assembly,
then rebase selected ownership and page/exclusion accounting for538/546–549,
including shared reader material and the excluded corporate-information panel.
Preserve prior accounting snapshots and original classifications. Continue bounded
non-body review, starting with untouched34–53 where retained evidence does not
already qualify. Final video0103 eligibility/media-gap disposition, cover verification,
standalone JSON/assets export, reproduction and issue closeout remain required.
Preserve140 classification pins,30 frozen assembly adapters and three local OCR
adapters. No reader rebuild or deployment.

July batch 138 reconciles reader-board0093 and rebases source-page accounting
against the completed subscription0095 assembly. The non-owning reader-board now
has five complete readable children0094–0098, with sixteen owner/page occurrences
on fourteen distinct pages. Subscription and reader0097 share546/547, but every
cross-owner region pair is disjoint in the same oriented coordinate system.
The group inherits no body or folio. All original group and article files remain
unchanged;63 explicit external status resolutions preserve their historical values.

All ten selected, independent and fresh-process group/accounting files match.
All1,076 files in the five group article packages remain exact; twenty package-local
context ranges validate. The original heading-classification crops remain pixel-exact.
Whole-issue selected ownership now has51 packages,326 body pages and328 owner/page
records. The additional body pages are548/549;546/547 retain both separate owners.
Only subscription0095's selected-package record changes from the prior snapshot.

All545 selected-map exclusions are now accounted:537 prior dispositions remain
exact, three former subscription-scope exclusions point to the complete subscription
assembly, and five added exclusions cover reciprocal reader ownership, separate
publisher information, blank paper and scan exterior. Five reciprocal article
exclusions do not create duplicate body ownership. The corporate-information panel
on549 remains unlisted. All original rectangles, notes and source geometry remain.

All326 body pages have explicit retained whole-page review bindings. Existing
reviews remain pinned; five subscription/shared-page bindings use direct scope
reviews134/136. No render is substituted for review evidence. Physical slots remain
560. Whole-page accounting advances from355 to359 complete, leaving201 unclassified
pages. The newly complete pages are546–549. All unrelated page decisions and the
historical prior-review discovery index remain unchanged; earlier355/205 and scope
override snapshots remain preserved. No new source-page inspection is claimed.

One configuration helper assertion compared complete orientation dictionaries,
including different explanatory notes. Both rotations and numeric transforms were
identical. The failed attempt and successful earlier configuration files remain;
a separate continuation compares geometric values and retains both original notes.
No source, article, map, OCR or export repair occurred. All71 invalid group/accounting
cases reject, including lost owners, stale bindings, changed original rectangles,
false review/completion claims, missing unknown pages and premature video decisions.

All105,737 earlier July files, thirty core modules,30 frozen assembly adapter files,
three local OCR adapters and140 prior classification pins remain exact. The unchanged
214-test batch137 baseline is reused. Two canonical reconciliation tasks use zero
mapped pages, zero new outside lookups, zero OCR and zero source correction passes.
Totals remain51 readable articles, zero partials, sixteen groups,35 references and
one unresolved video appendix across138 completed checkpoints. Required classification
pins now total143. Full proofreading, human acceptance, historical claims and exact
source glyph/encoded bytes remain unverified. July restoration is still in progress.

Next: reconcile qualifying retained non-body source reviews against the201 pending
physical pages, preserving explicit review scope and source pins. Then inspect
remaining pages in bounded groups of at most twenty;34–53 are the next untouched
contiguous candidates. Final video0103 eligibility/media-gap disposition requires
complete structural accounting. Cover verification, standalone JSON/assets export,
independent reproduction and issue closeout remain required. Preserve143 classification
pins,30 frozen assembly adapters and three local OCR adapters. No inferred CD3
association, reader rebuild or deployment.

July batch 139 advances whole-page structural accounting from 359 to 402 of the
560 physical PDF pages, leaving 158 pending. Twenty newly inspected pages 34–53
are advertisements. Pages 51–53 contain overlapping LG Science Hall advertising
scans; all three physical slots remain distinct. The entertainment Video-CD offer
on 38 and educational CD-ROM offers on 47/49 do not establish the Windows 95
videotape appendix. No printed folio or missing edge text is inferred.

Twenty-three additional pending pages qualify from explicit retained whole-page
reviews: 277, 295, 331–332, 366, 374–376, 404, 418, 430, 442, 470, 480, 488, 502,
520, 528, 536–537 and 558–560. Each decision binds its original review statement,
review scope, saved image inventory and original PDF provenance. Twenty-two are
advertisements; 560 is a cover/spine detail, which does not complete cover verification.
These are reused reviews, not new inspections. Boundary-only observations and
explicitly unreviewed renders remain pending; render existence is not review proof.

All twelve selected, independent and fresh-process accounting files match. All
517 other physical-page records remain exact, including 326 selected body pages,
328 owner/page records and the shared reader/subscription portions on 546/547.
All 545 map exclusions, 51 selected packages, group completion records and canonical
outcomes remain unchanged. The historical discovery index remains preserved.
Twenty-seven invalid cases reject lost pages, collapsed overlapping scans, invented
folios/body ownership, unreviewed-page classifications, lost exclusions and premature
cover/video/source-wide completion claims.

Three helper failures remain preserved: the retained-review binder initially looked
for page 295 in the primary rather than additional batch-120 image inventory; the
first validation replay used a different thumbnail filter; the second expected
pytest wording in the saved unittest log. The final checks use the original additional
inventory, original resize call and actual test-log format. No source, image, OCR,
article or accounting export was repaired. The prospective review interval includes
rendering and a turn interruption; it is not an active-review throughput measurement.

All 105,789 earlier July files, thirty core modules, thirty frozen assembly adapters,
three local OCR adapters and 143 prior classification pins remain exact. The unchanged
214-test batch-137 baseline is reused. One accounting task uses zero mapped pages,
twenty newly inspected outside pages, zero OCR and zero source correction passes.
Totals remain 51 readable articles, zero partials, sixteen groups, 35 references
and one unresolved video appendix across 139 completed checkpoints. Required
classification pins now total 144. July restoration remains in progress; full
proofreading, exact glyph bytes and human acceptance remain unverified.

Next: continue structural review of the 158 pending physical pages in bounded
sets of at most twenty, starting with 54–73. Preserve all earlier review records,
144 classification pins, thirty frozen assembly adapters and three local OCR
adapters. Final video0103 eligibility/media-gap disposition requires complete
structural accounting. Cover verification, standalone JSON/assets export,
independent reproduction and issue closeout remain required. No inferred CD3
association, reader rebuild or deployment.

July batch 140 advances whole-page structural accounting from 402 to 422 of the
560 physical PDF pages, leaving 138 pending. All twenty newly inspected pages
54–73 contain advertisements. Page 54 retains portions of the LG Science Hall
and Pinnacle Micro ads; 55 retains the CD-recorder ad with neighboring artwork
at its left edge. Quest computer57–58, BIT training59–60 and Compaq72–73 are
advertising spreads. Every physical slot remains distinct. Training, network
software and recording-device offers do not establish the Windows 95 videotape
appendix. No editorial body, printed folio or missing edge text is inferred.

Each decision binds the saved complete-page review and original source render.
All twenty review derivatives reproduce pixel-exactly from their retained renders.
Structural inspection does not certify fine-print transcription or full proofreading.
No earlier review is counted as a new lookup, and no render substitutes for review.
All 540 other physical-page records remain exact, including the earlier overlapping
scans, 326 body pages, 328 owner/page records and shared reader/subscription portions.
All 545 map exclusions, 51 selected packages, canonical outcomes, group completion
records and retained-review bindings remain unchanged.

All twelve selected, independent and fresh-process accounting files match.
Twenty-seven invalid cases reject lost physical pages, changed image/review bindings,
invented body ownership or folios, unreviewed-page classifications, lost exclusions,
and premature cover/video/source-wide completion. All 105,892 earlier July files,
thirty core modules, thirty frozen assembly adapters, three local OCR adapters and
144 prior classification pins remain exact. The unchanged 214-test batch-137 baseline
is reused. No processing, export or validation-helper failure occurred.

One accounting task uses zero mapped pages, twenty newly inspected outside pages,
zero OCR and zero source correction passes. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved video appendix
across 140 completed checkpoints. Required classification pins now total 145.
July restoration remains in progress; full proofreading, exact glyph bytes,
historical claims and human acceptance remain unverified.

Next: continue structural review of the 138 pending physical pages in bounded
sets of at most twenty, starting with 74–93. Preserve 145 classification pins,
thirty frozen assembly adapters, three local OCR adapters and all prior evidence.
Final video0103 eligibility/media-gap disposition requires complete structural
accounting. Cover verification, standalone JSON/assets export, independent
reproduction and issue closeout remain required. No inferred CD3 association,
reader rebuild or deployment.

July batch 141 advances whole-page structural accounting from 422 to 442 of the
560 physical PDF pages, leaving 118 pending. All twenty newly inspected pages
74–93 contain advertisements. The Compaq/E-filter boundary retains neighboring
advertising fragments and print show-through. Sound Blaster77–78, Video Blaster79–80
and Olivetti81–82 are advertising spreads. The Qnix printer ads on88/90/92 retain
three distinct layouts and physical occurrences. Windows95 support and video/VCR
capability claims do not establish the educational videotape appendix. No editorial
body, printed folio or missing edge text is inferred.

Each decision binds an explicit complete-page observation and the original source
render; all twenty review derivatives reproduce pixel-exactly. Structural review
does not certify fine-print transcription, full proofreading or historical claims.
All 540 other physical-page records remain exact. All 326 selected body pages,
328 owner/page records, 545 exclusions, 51 selected packages, canonical outcomes,
group completion records and retained-review bindings remain unchanged.

All twelve selected, independent and fresh-process accounting files match.
Twenty-seven invalid cases reject lost pages, changed image/review bindings,
invented body ownership or folios, unreviewed-page classifications, lost exclusions,
and premature cover/video/source-wide completion. All 105,981 earlier July files,
thirty core modules, thirty frozen assembly adapters, three local OCR adapters and
145 prior classification pins remain exact. The unchanged 214-test batch-137 baseline
is reused. No processing, export or validation-helper failure occurred.

One accounting task uses zero mapped pages, twenty newly inspected outside pages,
zero OCR and zero source correction passes. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved video appendix
across 141 completed checkpoints. Required classification pins now total 146.
July restoration remains in progress; exact glyph bytes, full proofreading and
human acceptance remain unverified.

Next: continue structural review of the 118 pending physical pages in bounded
sets of at most twenty, starting with 94–113. Preserve 146 classification pins,
thirty frozen assembly adapters, three local OCR adapters and all prior evidence.
Final video0103 eligibility/media-gap disposition requires complete structural
accounting. Cover verification, standalone JSON/assets export, independent
reproduction and issue closeout remain required. No inferred CD3 association,
reader rebuild or deployment.

July batch 142 advances whole-page structural accounting from 442 to 462 of the
560 physical PDF pages, leaving 98 pending. All twenty newly inspected pages
94–113 contain advertisements. The YES QUICK modem layouts on 103–104 are sideways;
WindowsMAKER/RoboHELP 97–98, WinX mach64 105–106 and CD시네마 II 111–112 are
advertising spreads. HP/3M pages 108 and 110 retain distinct campaign occurrences.
Video-CD products, WinHelp Video Kit and computer backup tape do not establish
the Windows95 educational videotape appendix. No editorial body, printed folio
or missing edge text is inferred.

Each decision binds an explicit complete-page observation and the original source
render; all twenty review derivatives reproduce pixel-exactly. A truncated display
attempt for pages 102–105 was not counted; all four pages were displayed again and
inspected. Structural review does not certify fine-print transcription, full
proofreading or historical claims. All 540 other physical-page records remain
exact. All 326 selected body pages, 328 owner/page records, 545 exclusions,
51 selected packages, canonical outcomes, group completion records and
retained-review bindings remain unchanged.

All twelve selected, independent and fresh-process accounting files match.
Twenty-seven invalid cases reject lost pages, changed image/review bindings,
invented body ownership or folios, unreviewed-page classifications, lost exclusions,
and premature cover/video/source-wide completion. All 106,070 earlier July files,
thirty core modules, thirty frozen assembly adapters, three local OCR adapters and
146 prior classification pins remain exact. The unchanged 214-test batch-137
baseline is reused. No processing, export or validation-helper failure occurred.

One accounting task uses zero mapped pages, twenty newly inspected outside pages,
zero OCR and zero source correction passes. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved video appendix
across 142 completed checkpoints. Required classification pins now total 147.
July restoration remains in progress; exact glyph bytes, full proofreading and
human acceptance remain unverified.

Next: continue structural review of the 98 pending physical pages in bounded
sets of at most twenty, starting with 114–133. Preserve 147 classification pins,
thirty frozen assembly adapters, three local OCR adapters and all prior evidence.
Final video0103 eligibility/media-gap disposition requires complete structural
accounting. Cover verification, standalone JSON/assets export, independent
reproduction and issue closeout remain required. No inferred CD3 association,
reader rebuild or deployment.

July batch 143 advances whole-page structural accounting from 462 to 482 of the
560 physical PDF pages, leaving 78 pending. All twenty newly inspected pages
114–133 contain advertisements. The 2 the Max 115–116, LG 윈시트 119–120,
Pantech 비디오드림 121–122, 깜보 DSP 125–126 and CD-PRO 127–128 layouts retain
both physical pages of each advertising spread. The LG product-naming prize
announcement is part of its promotion. Page 133 explicitly prints 광고120;
that advertisement label is preserved verbatim without conversion to an article
folio. Commercial video playback and recording features do not establish the
Windows95 educational videotape appendix. No editorial body or missing edge
text is inferred.

Each decision binds an explicit complete-page observation and the original source
render; all twenty review derivatives reproduce pixel-exactly. Structural review
does not certify fine-print transcription, full proofreading or historical claims.
All 540 other physical-page records remain exact. All 326 selected body pages,
328 owner/page records, 545 exclusions, 51 selected packages, canonical outcomes,
group completion records and retained-review bindings remain unchanged.

All twelve selected, independent and fresh-process accounting files match.
Twenty-nine invalid cases reject lost pages, changed image/review bindings,
invented body ownership or folios, loss or coercion of the explicit advertisement
label, unreviewed-page classifications, lost exclusions, and premature
cover/video/source-wide completion. All 106,159 earlier July files, thirty core
modules, thirty frozen assembly adapters, three local OCR adapters and 147 prior
classification pins remain exact. The unchanged 214-test batch-137 baseline is
reused. No processing, export or validation-helper failure occurred.

One accounting task uses zero mapped pages, twenty newly inspected outside pages,
zero OCR and zero source correction passes. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved video appendix
across 143 completed checkpoints. Required classification pins now total 148.
July restoration remains in progress; exact glyph bytes, full proofreading and
human acceptance remain unverified.

Next: continue structural review of the 78 pending physical pages in bounded
sets of at most twenty, starting with 134–153. Preserve 148 classification pins,
thirty frozen assembly adapters, three local OCR adapters and all prior evidence.
Final video0103 eligibility/media-gap disposition requires complete structural
accounting. Cover verification, standalone JSON/assets export, independent
reproduction and issue closeout remain required. No inferred CD3 association,
reader rebuild or deployment.

July batch 144 advances whole-page structural accounting from 482 to 502 of the
560 physical PDF pages, leaving 58 pending. All twenty newly inspected pages
134–153 contain advertisements. Hanwha modem 135–136, MISSION computer 137–138,
씨앤티 network services 147–148 and 옥소리 sound-card 149–150 layouts retain
both physical pages of each spread. The 옥소리 title catalog on 151 and product
panels on 152 remain distinct advertisements. Complete-page inspection of the
EasyPhoto Reader advertisement on 153 now provides evidence beyond its earlier
boundary-only observation. No printed folio is observed on these twenty pages;
the earlier explicit 광고120 label on 133 remains unchanged. Commercial CD,
video and training offers do not establish the Windows95 videotape appendix.

Each decision binds an explicit complete-page observation and the original source
render; all twenty review derivatives reproduce pixel-exactly. Structural review
does not certify fine-print transcription, full proofreading or historical claims.
All 540 other physical-page records remain exact. All 326 selected body pages,
328 owner/page records, 545 exclusions, 51 selected packages, canonical outcomes,
group completion records and retained-review bindings remain unchanged.

All twelve selected, independent and fresh-process accounting files match.
Twenty-nine invalid cases reject lost pages, changed image/review bindings,
invented body ownership or folios, loss or coercion of the earlier advertisement
label, unreviewed-page classifications, lost exclusions, and premature
cover/video/source-wide completion. All 106,248 earlier July files, thirty core
modules, thirty frozen assembly adapters, three local OCR adapters and 148 prior
classification pins remain exact. The unchanged 214-test batch-137 baseline is
reused. No processing, export or validation-helper failure occurred.

One accounting task uses zero mapped pages, twenty newly inspected outside pages,
zero OCR and zero source correction passes. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved video appendix
across 144 completed checkpoints. Required classification pins now total 149.
July restoration remains in progress; exact glyph bytes, full proofreading and
human acceptance remain unverified.

Next: continue structural review of the 58 pending physical pages in bounded
sets of at most twenty, starting with 161–164, 218, 228–236, 248 and 278–282.
Preserve 149 classification pins, thirty frozen assembly adapters, three local
OCR adapters and all prior evidence. Final video0103 eligibility/media-gap
disposition requires complete structural accounting. Cover verification,
standalone JSON/assets export, independent reproduction and issue closeout
remain required. No inferred CD3 association, reader rebuild or deployment.

July batch 145 advances whole-page structural accounting from 502 to 522 of the
560 physical PDF pages, leaving 38 pending. All twenty newly inspected pages
161–164, 218, 228–236, 248 and 278–282 contain advertisements. Publisher book
catalogs on 161–162 and 236 remain promotional material. The 월간 internet launch
on 163 offers an Internet Boarding Pass CD for that other magazine; it does not
establish July's Windows95 videotape appendix. The PC Adventure advertisement
on 228 remains separate from the restored canonical review/reference. Software
technical descriptions, CD-authoring diagrams and training schedules are part of
advertisements. The paired product pages and spread fragments retain separate
physical records. Complete-page observations now support pages previously known
only from boundary checks. No printed folio is observed on these twenty pages.

Each decision binds an explicit complete-page observation and the original source
render; all twenty review derivatives reproduce pixel-exactly. Structural review
does not certify fine-print transcription, full proofreading or historical claims.
All 540 other physical-page records remain exact. All 326 selected body pages,
328 owner/page records, 545 exclusions, 51 selected packages, canonical outcomes,
group completion records and retained-review bindings remain unchanged.

All twelve selected, independent and fresh-process accounting files match.
Twenty-nine invalid cases reject lost pages, changed image/review bindings,
invented body ownership or folios, loss or coercion of the earlier advertisement
label, unreviewed-page classifications, lost exclusions, and premature
cover/video/source-wide completion. All 106,337 earlier July files, thirty core
modules, thirty frozen assembly adapters, three local OCR adapters and 149 prior
classification pins remain exact. The unchanged 214-test batch-137 baseline is
reused. No processing, export or validation-helper failure occurred.

One accounting task uses zero mapped pages, twenty newly inspected outside pages,
zero OCR and zero source correction passes. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved video appendix
across 145 completed checkpoints. Required classification pins now total 150.
July restoration remains in progress; exact glyph bytes, full proofreading and
human acceptance remain unverified.

Next: continue structural review of the 38 pending physical pages in bounded
sets of at most twenty, starting with 283–292, 296 and 377–385. Preserve 150
classification pins, thirty frozen assembly adapters, three local OCR adapters
and all prior evidence. Final video0103 eligibility/media-gap disposition requires
complete structural accounting. Cover verification, standalone JSON/assets
export, independent reproduction and issue closeout remain required. No inferred
CD3 association, reader rebuild or deployment.

July batch 146 advances whole-page structural accounting from 522 to 542 of the
560 physical PDF pages, leaving 18 pending. The twenty newly inspected pages
283–292, 296 and 377–385 contain nineteen advertisements and one unlisted
publisher event report. Page 292 reports the magazine's Unix CD giveaway and
June 10 training event, retaining three captioned photographs, a remaining-CD
offer and visible printed folio 281. It is classified as publisher-event-report,
without adding a canonical article or inferring a CD3 association. The Unix CD
event does not establish the Windows95 educational videotape appendix. Likewise,
the Trans Media Video-CD production advertisement on 385 and its advertised
72-minute capacity do not establish the appendix's duration or availability.
Book catalogs, training offers, hardware and software advertisements remain
outside the extraction queue; related advertising pages retain distinct records.

Each decision binds an explicit complete-page observation and original source
render; all twenty review derivatives reproduce pixel-exactly. Pages 283–288
were inspected before interruption. A truncated display of 289–290 did not count
as review; successful full-page views on resumption support those two decisions.
Prospective timing spans that interruption and a status-only turn, so elapsed
time does not represent uninterrupted review throughput. No printed folio is
observed on the nineteen advertisements. Structural review does not certify
fine-print transcription, full proofreading or historical claims. All 540 other
physical-page records remain exact, including the earlier advertisement label
on 133. All 326 selected body pages, 328 owner/page records, 545 exclusions,
51 selected packages, canonical outcomes and retained-review bindings remain.

All twelve selected, independent and fresh-process accounting files match.
Thirty invalid cases reject lost pages, changed image/review bindings, invented
ownership or folios, loss of observed folios, misclassification of the publisher
event report as an advertisement, unreviewed-page classifications, lost exclusions
and premature cover/video/source-wide completion. All 106,426 earlier July files,
thirty core modules, thirty frozen assembly adapters, three local OCR adapters
and 150 prior classification pins remain exact. The unchanged 214-test batch-137
baseline is reused. No processing, export or validation-helper failure occurred.

One accounting task uses zero mapped pages, twenty newly inspected outside pages,
zero OCR and zero source correction passes. Totals remain 51 readable articles,
zero partials, sixteen groups, 35 references and one unresolved video appendix
across 146 completed checkpoints. Required classification pins now total 151.
July restoration remains in progress; exact glyph bytes, full proofreading and
human acceptance remain unverified.

Next: review the remaining eighteen physical pages 386–403 in one bounded
checkpoint. Preserve 151 classification pins, thirty frozen assembly adapters,
three local OCR adapters and all prior evidence. Final video0103 eligibility and
media-gap disposition requires complete structural accounting. Cover verification,
standalone JSON/assets export, independent reproduction and issue closeout remain
required. No inferred CD3 association, reader rebuild or deployment.

July batch 147 advances whole-page structural accounting from 542 to all 560
physical PDF pages, leaving zero pending pages or exclusions. The final eighteen
newly inspected pages 386–403 are advertisements. Serome campaign pages 386/388
retain their distinct numeral3/numeral4 layouts; hardware, software, service and
book-catalog pages remain outside canonical extraction. The Windows Developer
magazine launch/subscription advertisement on 403 concerns another publication.
Windows95 product-driver and upgrade claims on 396–397 do not establish the
educational videotape appendix. No printed folio is observed on these eighteen
pages. The earlier publisher event report on 292 and its observed folio281 remain
unchanged, as does the advertisement label on 133.

Each new decision binds a complete-page observation and original source render;
all eighteen review derivatives reproduce pixel-exactly. All 542 other physical
records remain exact. The complete ledger now contains 326 selected body pages,
228 advertisements, two contents pages, one contents/imprint page, one publisher
event report, one front cover and one cover/spine detail. These material labels
do not complete the separate cover-verification workflow. All 328 owner/page
records, 545 mapped exclusions, 51 selected packages, canonical outcomes and
retained-review bindings remain unchanged.

All twelve selected, independent and fresh-process accounting files match.
A whole-ledger audit resolves review bindings for all560 physical pages against
pinned source images and geometry. All326 body-page bindings resolve their saved
review page/scope pointers; all545 mapped exclusions resolve their decisions.
Nonbody classifications resolve to the matching physical page, material and
source image. No unknown portion is assumed blank. Thirty invalid cases reject
lost or changed pages, sources, review pointers, ownership, observed folios,
exclusions, totals and completeness flags, plus premature video/cover decisions.
All 106,515 earlier July files, thirty core modules, thirty frozen assembly
adapters, three local OCR adapters and 151 prior classification pins remain exact.
The unchanged 214-test batch-137 baseline is reused. No processing, export or
validation-helper failure occurred.

One accounting task uses zero mapped pages, eighteen newly inspected outside
pages, zero OCR and zero source correction passes. Totals remain 51 readable
articles, zero partials, sixteen groups, 35 references and one unresolved video
appendix across 147 completed checkpoints. Required classification pins now
total152. Structural accounting is complete; July restoration remains in progress.
This checkpoint does not make a source-wide appendix-absence or physical-media
availability claim. Exact glyph bytes, full proofreading and human acceptance
remain unverified.

Next: finalize video0103 eligibility and media-gap disposition using the completed
560-page accounting, announcement evidence and an explicitly bounded inventory of
supplied media. Preserve152 classification pins, thirty frozen assembly adapters,
three local OCR adapters and all prior evidence. Verify covers, export the standalone
JSON/assets issue collection, reproduce it independently and complete issue closeout.
No inferred CD3 association, reader rebuild or deployment.

July batch 148 finalizes the supplied-PDF-pass disposition of canonical0103,
7월 부록 : 윈도우즈 95 교육용 비디오 테이프. The retained cover badge on PDF1
and yellow contents notice on PDF6 establish a canonical announced videotape
supplement. Its content remains unrecovered, and no printed instructional body
is located in the completed 560-page structural accounting. Final eligibility
is recorded as canonical-announced-media-supplement; the existing classification
and availability remain unresolved, with no body owner or restoration package.
This is a final documented gap for the current PDF pass, not recovered media.

The refreshed, explicitly bounded inventory pins all21 files in maso-pdf, all
PDFs; July again reports zero embedded files. No separate media file is identified
within that directory or embedded-file list. Other directories, disc images,
external media and physical tapes are outside this inventory; availability
elsewhere remains unverified. No absolute absence, original printed omission,
missing-page count, tape format, duration, physical fulfillment or CD3 association
is inferred. The reader-card personal-event conversion offer on541, Unix CD event
report292, Video-CD advertisement385, product claims396–397 and other-magazine
offer403 remain distinct. Earlier bounded and structural disposition files retain
their creation-time flags; this final gap record supplies the current decision.

Five classification files reproduce independently and in a fresh process.
Two retained announcement crops match their original pixels, and six current/native
reader-offer byte ranges remain exact. Twenty-eight invalid cases reject inflated
availability/review, invented tape properties or media files, unrelated-offer
substitution, synthetic bodies, unsupported absence/omission and missing-page
claims, lost final accounting and advanced ownership. All106,600 earlier July
files, thirty core modules, thirty frozen assembly adapters, three local OCR
adapters and152 prior classification pins remain exact. The unchanged214-test
batch-137 baseline is reused. No processing, export or validation-helper failure
occurred. No new page inspection, mapping, OCR or source correction occurred.

Only0103 gains final gap evidence; its original fields and the other102 canonical
entries remain unchanged. All560 source-page records,545 exclusions and51 selected
packages remain unchanged. Totals remain51 readable articles, zero partials,
sixteen groups,35 references and one unresolved media/body outcome across148
completed checkpoints. All current PDF-pass gap dispositions are final, with no
pending gap-decision task; this does not change unresolved media availability.
Required classification pins now total153. July restoration remains in progress;
full proofreading, exact original glyph bytes and human acceptance remain unverified.

Next: verify the July cover using the owner-image-first workflow and preserve all
existing cover bytes. Then independently rebuild selected native/assembled
packages, export and reproduce the standalone JSON/assets issue collection, audit
every closeout requirement and update the issue closeout records. Preserve153
classification pins, thirty frozen assembly adapters, three local OCR adapters
and all prior evidence. Reopen0103 only if new source evidence identifies the
videotape or a printed instructional companion; no further blind PDF search is
queued. No inferred CD3 association, reader rebuild or deployment.

July batch 149 verifies the preferred owner-supplied front cover covers/9507.jpg.
Direct visual inspection confirms the large 1995.7 date and publication line
1995년 7월 1일, upright text, consistent proportions and complete front composition.
The GNU headline, Windows95 videotape badge, lower barcode, survey line and
programmer-tool-guide inset remain visible. Narrow spine edge, worn corners and
surface wear are preserved without cropping or retouching. The saved PDF1 front-cover
observation is explicitly reused; no additional PDF page was inspected.

The original2552x3461 RGB JPEG remains unchanged. The bounded472x640 JPEG is
byte-identical to the existing global thumbnail. The original, existing thumbnail
and newly exported derivative were visually inspected; the date and composition
remain legible and intact. Three cover files reproduce independently and in a
fresh process through the unchanged thumbnail-v1 transformation. Metadata records
source and output hashes, dimensions, settings, original evidence and the
owner-image / verified-PDF / placeholder priority. The full-resolution original
is referenced privately and is not bundled in the issue cover artifact.

Twenty invalid cases reject incorrect issue/date/source selection, missing visual
gates, invented source changes, lost original/review references, distorted
proportions, incorrect hashes, missing assets and article-package changes.
All106,638 earlier July files and all336 files across the original/global-cover
inventories remain exact, as do thirty core modules, thirty frozen assembly
adapters, three local OCR adapters and153 classification pins. The unchanged
214-test batch-137 baseline is reused. No processing, export or validation-helper
failure occurred. No OCR, source correction or new article mapping occurred.

One cover task and zero canonical article tasks complete this checkpoint. All103
canonical entries,51 selected packages,560 source-page records,545 exclusions and
the final videotape gap disposition remain unchanged. Totals remain51 readable
articles, zero partials, sixteen groups,35 references and one unresolved media/body
outcome across149 completed checkpoints. July restoration remains in progress;
cover verification does not certify full proofreading, original glyph bytes,
human acceptance or availability of the announced videotape.

Next: resolve and independently rebuild every selected native and assembly through
the unchanged original private adapters. Export and reproduce the standalone
JSON/assets issue collection with the verified cover and final media-gap evidence;
validate local provenance, assets, typed ranges, identities and CD3 preservation.
Then run fresh focused regressions, audit every closeout requirement and record
July issue closeout. Preserve153 classification pins, thirty frozen assembly
adapters, three local OCR adapters, the cover evidence and all prior files.
No inferred CD3 association, reader rebuild or deployment.

### Source listing index coverage pass

The archive-only build accounted for 7,756 export candidates across 43 dated volumes. The reviewed catalog contains 59 printed listings and 65 paper witnesses, including two image-only listings. It associates 71 exports with listings. The other 7,685 exports await disposition. Run `python3 tools/source_listing_index.py` to regenerate the volume breakdown in `work/source-listing-index/coverage.json`. The offline pilot test reproduced the coverage report byte for byte.

The September 1991 caption review added 12 listings across articles 0007, 0010, 0014, 0017, and 0024. The four C files of 한글 내장 통신 에뮬레이터의 제작(마지막회) retain their printed filenames and order across the continuation pages. The Windows and Clipper articles have additional uncaptioned examples awaiting disposition. The offline pilot test checked the four emulator labels and reproduced both builds.

The September 1991 review linked six further exports in articles 0014, 0017, 0021, and 0026. The Clipper article prints the RTLINK command and annotated FillMenu call above the first numbered listing on page 293. The index preserves both examples in column reading order. The volume now has 51 associated exports and 81 pending exports.

September 1991 article 0019 accounts for all eight export recipes. Seven exports belong to six listings, including the two batch files printed together as Listing 2. The page 346 shell prompt documents runtime output. Its candidate record retains the source region, explanatory paragraph reference, and disposition as supporting material. Volume coverage now counts supporting exports separately.

September 1991 article 0011, 베이직 인터프리터를 구현해 보자(마지막회), accounts for 24 export recipes under 22 listing identities. Figure 1 presents three stages of the same IF translation. Both C source listings retain all continuation regions and related figures. For RUN.C, the final region identifier is c-p263-run-right and the article page map gives its printed page as 261. The index preserves both references.

The September 1991 export review accounts for all 132 logical-line recipes. Article 0008 links the constructor/destructor run transcript to its C++ example. Article 0012 preserves SAMPLE.PRJ, the B+ tree function references, and six command examples. The volume has 126 reviewed listing identities, 131 associated exports, and one article-level supporting export. The offline pilot build reproduces the volume counts. Figure-only candidate discovery remains part of the collection-wide pass.

The April 1984 single-program review added twelve BASIC listings in articles 0003–0007, 0009–0014, and 0016. Entries use the restored printed article headings as lookup labels and retain each reviewed logical-line unit's region sequence. The offline test checks all four panels of 태양계 and its printed FC-100 machine designation. April now has 23 associated exports and 70 pending candidates.

April 1984 article 0023, 기초 테크닉 코너, accounts for twelve exports. The first five numbered figures present Apple II screen-clearing programs and the next five give FC-100/SPC-1000 versions. Two separately labeled initialization examples follow. The offline build verifies all twelve labels in printed order. April now has 35 associated exports and 58 pending candidates.

April 1984 articles 0020, 0025, 0036, and 0037 add eighteen listings covering keyboard practice, data structures, string storage, and relay control. The STK entry preserves the stack declaration and PUSH and POP procedure regions together. POSTFIX retains both PL/I regions. The garbage-collector algorithm follows the author's description of PL/I-like pseudocode. The offline test verifies the four data-structure identities and STK region order. April now has 53 associated exports and 40 pending.

April 1984 articles 0001, 0027, 0029, 0031, 0039–0041, and 0048 add eight listings. The SPC-1000 graphics example is embedded in prose on page 21. Its export uses reading item p21-left-4 and retains region p21-left as the page anchor. The offline test verifies the reading-item identifier and filename. April now has 61 associated exports and 32 pending.

The April 1984 review linked fifteen exports in articles 0019, 0021, and 0030 to ten entries. The score-sorting program includes its sample run and printed results, and the database program includes its displayed menu. Each form now retains its own scan regions. The Z80 article links Figure 1 to the listing named in its caption and keeps both ASCII table segments together. April now has 76 associated exports and 17 pending.

The April 1984 export review accounts for all 93 recipes across 86 entries. The final seventeen exports include the save/load modifications for 황홀경, an explicitly incorrect dBASE query example, and the six numbered scroll listings in 기계어 테크닉. LIST 5 is separately printed as an addressed dump. The offline test checks that no April export is pending. Discovery of additional figure-only candidates remains open.

October 1984 article 0027, 마이컴 설계강좌, has an image-only assembler printout for the memory test. Its three panels share a caption in the correction record. Their reviewed printed row ranges are 4–9, 10–64, and 65–119. The index verifies both the panel sequence and its article ownership and links the accompanying flowchart. The offline test rebuilds this entry without the panel images.

September 1984 articles 0032 and 0033 add three listings from existing figure-panel transcriptions. The 애플 한글 dump retains all 21 ordered region references and both unverified transcription notes from its export recipe. Its BASIC variable example and the six-panel 로미티이 program have separate entries. The offline test verifies the dump's panel and uncertainty-note counts.

September 1984 articles 0028, 0030, 0034, 0040, and 0043 add fifteen entries covering nineteen figure-panel exports. Four assembler printouts share identities with their source forms. The offline test confirms that both exports for article 0034 Listing 3 reference the same seven panels in order. The mini-monitor program spans 24 panels.

September 1984 articles 0006–0011, 0015, 0017, 0019, and 0024 add 23 listings from restored article blocks. In 의용 소방대원 the printed captions establish three identities for the BASIC program, shape data, and object code. The offline test checks all three captions in printed order. September now has 45 associated exports and 95 pending.

September 1984 article 0020, CP/M 입문, accounts for 51 exports in 49 example entries. The article pairs its first CHAIN example with the equivalent Applesoft RUN statement and illustrates WRITE with a run transcript. Single-block excerpts carry zero-based, half-open character ranges into the original restored block. The offline test locates both CHAIN and RUN inside their shared prose block. September now has 96 associated exports and 44 pending.

September 1984 article 0018, 기계어 강좌, has four numbered Z80 listings. Each has an assembler printout, a source-only export from the same blocks, and a separately printed dump. Figures 2 and 3 show sample output for the first two listings. Figure 3 identifies Listing 2 by number. The offline test verifies the shared source blocks and distinct dump blocks for all four entries. September now has 108 associated exports and 32 pending.

The September 1984 export review now accounts for all 140 recipes. The final 32 include three row-range BASIC examples in article 0013 and the two export forms of TAJA.OBJ in article 0014. Each row-range entry preserves its block and inclusive row numbers. The offline test reproduced the indexes and verified zero pending September exports. Figure-only discovery remains open.

The December 1983 single-program recipe review linked 21 BASIC exports. Each entry points to its article map and the ordered item identifiers in reading.json. The offline test traces 라이프 게임 through five reading items, from input-49 to evolve-56. Multi-recipe articles and additional image-only candidates remain for review.

December 1983 articles 0014, 0015, 0035, 0038, 0040, and 0053 add nineteen entries covering twenty exports. The three 황금풍뎅이의 비밀 versions retain their printed platform headings. The parking-management program links its optional receipts-total modification. The offline test verifies the four numbered captions in article 0015, including the Tootle disassembly and Tune dump.

The December 1983 export review accounts for all 91 recipes. The final 50 exports include the Pascal examples in article 0034 and the bilingual screen in article 0049. The screen entry links the English and Korean BASIC forms and the full interactive session to caption item screen-116. The offline build test verifies all three references and zero pending December exports. Figure-only discovery remains open.

November 1983 has eleven single-recipe articles with BASIC listings in restored PDF article blocks. The 잠수함 게임 entry retains all seventeen blocks in recipe order. The offline build verifies its printed heading and block count. November has 11 associated exports and 96 pending.

November 1983 articles 0013, 0016, 0021, 0024, 0026, 0028, and 0037 account for 37 further exports. The library-management article has seven numbered listings. The seventh contains ten sequence programs, each with its own recipe. The three sorting programs in article 0037 each retain their sample output. The offline test verifies the library captions and the ten forms under Listing 7.

November 1983 article 0029, 파스칼 프로그램 1(연재), adds twenty separately printed programs and examples. The loop comparison preserves Pascal, Fortran, and BASIC syntax in reading order. The offline build verifies the language sequence. November has 68 associated exports and 39 pending.

The November 1983 export review accounts for all 107 recipes. The final 39 include spreadsheet keystroke sequences and graphics examples. The program-generator main menu and robot article's PIO mode reference have article-level supporting dispositions. The offline test verifies 105 associated exports, two supporting exports, and zero pending. Figure-only candidate discovery remains open.

March 1984 adds eleven BASIC listings matched across PDF and scan witnesses. Three pairs have identical concatenated restored block text. Eight entries record differences in transcription or extent. In article 0035 the PDF export ends within the word-processor listing and the scan export continues to line 4150. Both export references remain independently accessible. The offline test verifies 34 March witnesses across the seventeen reviewed entries.

The human-readable source listing index now displays March 1984 witness differences beside each affected listing. The offline test checks that the partial PDF transcription and longer scan transcription note appears in the section for article 0035.

March 1984 articles 0003 and 0004 add nine listings across eighteen paper witnesses. The platform captions identify four 추리력테스트 versions and five 모래시계 versions. Eight pairs have identical concatenated restored text. The PET version retains a documented disagreement over the GET line number. The offline test verifies the five hourglass captions in each witness.

March 1984 articles 0018, 0041, and 0042 add eight paired entries. Figures 14 and 15 have separate printed captions for assembly source and assembler output. The errata and Q&A entries retain each witness's recipe identifiers, including the two distinct placeholders in corrected line 870. The offline test verifies the erratum lookup across both recipe names.

March 1984 article 0030, 기계어 테크닉, has three numbered listings and two shorter assembly examples on pages 206–209. All five entries retain separate PDF and scan recipes. The short examples are prose excerpts in the PDF and standalone blocks in the scan. The offline build verifies their interleaved printed order.

March 1984 articles 0032 and 0033 account for fifteen exports across two program entries. SHAPE MANIPULATE retains its optional error handler and four sample-session excerpts in each witness. The ADC routine links the annotated PDF listing and source export with the scan instruction listing. The offline build verifies the two PDF forms and one scan form for the ADC routine.

March 1984 article 0009, 사냥게임, accounts for twelve exports in two paper witnesses. The game source, initial screen example, line 1200 example, and annotated program excerpts share a listing identity. The two general conditional examples have independent entries. The offline test verifies all four game form identifiers for each witness.

March 1984 article 0021, 기계어 강좌, accounts for ten exports across three entries. The assembly syntax diagram supplies an instruction and comment, the program at 8000H includes an addressed dump, and the BASIC caller is printed separately. The offline test checks that the syntax example resolves to one PDF region and two scan text blocks. The DEC A address discrepancy is recorded at the program entry.

March 1984 article 0015, 베이직 강좌, accounts for thirty exports under eleven entries across both paper witnesses. The conversion program retains its two printed line 110 variants. The password example includes its line 30 extension and the SPC-1000 character example includes its position and display statements. The offline test verifies both conversion-program recipe groups.

March 1984 article 0019, 자동실행 테이프의 전모, accounts for 26 exports under seven entries. Each automatic-loading example retains its keyboard-code and screen-code forms. The main program also identifies its monitor input and sample run. The offline test verifies the screen form's separate figure-panel and text-block recipes across the two witnesses.

March 1984 article 0023, 심층적 회귀분석, accounts for fifty exports. Each paper witness supplies the regression program, seventeen sample screens, and seven BASIC input examples. The screen exports are associated with the program, while each input example has its own entry. The offline test verifies eighteen forms for each program witness.

The March 1984 export review accounts for all 261 recipes. Article 0001 includes both paper witnesses for the Korean-command interpreter, including the table formats, support dump, and demonstration session. Article 0026 associates the GUEST.DBF creation and structure report from the scan. The offline test verifies 175 listing witnesses and zero pending March exports. Figure-only discovery remains open.

December 1987 articles 0003, 0007, 0008, 0022, and 0026–0028 account for 38 export recipes. The index retains row selections where a reading item contains portions of different files. AutoCAD Listing 6 groups OLD.SCR and NEW.SCR under their shared caption. The offline test verifies their separate row intervals within the same reading item.

The December 1987 export review accounts for all 78 recipes. The final forty include seven numbered listings and eight inline examples in the MSX RAM-card article. Exports from prose retain their inclusive reading-item row ranges. The offline build verifies zero pending December exports and locates the Pascal sine function in rows 11–14 of its restored item. Figure-only discovery remains open.

November 1987 articles 0002, 0003, 0005, 0025, 0030, 0032, and 0035 account for thirty exports. The C tutorial identifies PHONE.H and PHONE.C as programs 4-1 and 4-2, each with its own caption. The HTRANS.C entry links the sample conversion session. The offline build checks the two phone filenames in printed order.

The archive index now resolves cataloged figure relationships by export filename or restored block. November 1987 article 0003 links its BASIC polynomial program to the annotated sample-run region exec, with the catalog's output role. The offline build verifies that the region resolves in the scan map. The figure remains supporting material for the existing entry.

The November 1987 export review accounts for all 82 recipes. For article 0036 the corrected CONVERT.PRO export points to the original recipe and the December 1987 replacement item. The offline build verifies the cross-volume reference and zero pending November exports. Figure-only discovery remains open.

September 1985 article 0001, 특집 : MSX의 모든 것, adds eight numbered listings and the CALL LCOPY example. The catalog associates each of Listings 4–8 with its own printed results. The offline build checks all five output figure IDs against the numbered entries. The remaining article recipes include figure-based code and dumps.

September 1985 article 0001 now accounts for all 26 exports. Figure 8 explains Listing 1, Figure 9 includes a two-panel dump and two disassembled excerpts, and Figure 16 describes the loader bytes starting at 8FE0H. The offline build verifies the ordered Figure 9 dump panels and the article's export count. The volume has 88 pending exports.

Eleven further September 1985 articles account for 21 exports, including PICTURE, the ROM writer, and the separately captioned joystick tests. The checksum article retains the 6502 and Z80 printouts and the Apple, SPC-1000, and MSX versions under their printed headings. The offline build checks both joystick captions in order. September has 47 associated exports and 67 pending.

September 1985 articles 0020 and 0040 add twenty-one entries. The competition supplement has five Apple/MSX pairs and five further BASIC solutions. 생명 II separately labels both BASIC programs, the two addressed dumps, the assembly source, and the BASIC algorithm. The offline test verifies its six printed listing numbers in order. September now has 68 associated exports and 46 pending.

The September 1985 source listing index now covers all eleven exports in numerical-analysis article 0006. Eight programs retain their printed sequence, including the second use of 리스트 5 and 리스트 6 for the iteration examples. The inverse-matrix Fortran listing takes its number from the article prose. Three sample outputs accompany the BASIC programs. The offline index test, collection index generation, and whitespace check passed.

September 1985 articles 0008 and 0018 account for six more exports. The MSX music article explicitly inserts three optional settings lines after line 180 of UNION. The SPC-1000 article prints the interrupt routine as assembly and addressed bytes, then gives a separate BASIC demonstration. The human-readable index now displays an untitled listing by its identifier while preserving the absent caption in JSON. The offline build test and collection build passed.

September 1985 articles 0005 and 0009 account for sixteen more exports. The Apple monitor byte-entry command and its disassembly share a listing. In the MSX article the short relocated dump accompanies Program 3. Both separately captioned dumps retain their printed identifiers. The offline fixture test and collection build passed.

The September 1985 export reconciliation pass covers all 114 paper export candidates across 99 listing entries. Article 0012 links editor command syntax to its worked replacement session. Article 0026 preserves the printed correction examples, including separate left- and right-column rows at F602. The generated coverage report shows zero pending exports for this volume. The offline index test, collection build and whitespace check passed. Collection-wide listing discovery, including figure-only material, continues.

The February 1984 index now covers the sixteen articles with a single PDF export recipe, including fifteen BASIC programs and the Z80 jump example. Entries retain the article's platform wording where available and the ordered source blocks across columns and pages. The offline build test and collection build passed. Coverage is 16 of 126 paper export candidates.

February 1984 articles 0018, 0025, 0028, 0030, 0039 and 0040 add seventeen listing entries accounting for twenty-two exports. The calendar's three compatibility changes accompany its program. The loader's two high-resolution relocation examples share the printed Table 2 caption. The Q&A program and disassembly retain their separate printed labels. The offline test and collection build passed with 38 of 126 exports associated.

The February 1984 BASIC dictionary supplement (article 0036) contributes 42 separately printed source examples. Each entry resolves to a unique character range in its restored prose block. The order follows the blocks and the position of each excerpt within them, including the two FIX examples. The offline build test and collection build passed, with 80 of 126 February exports associated.

February 1984 export reconciliation covers all 126 candidates. Of these, 119 belong to 101 listings and seven document supporting material (the APA startup menu, five Pascal editor prompts and a text-page layout). The FC-100 monitor load example retains the printed W command next to its R syntax. The offline test and collection index build passed.

May 1984 reconciliation covers the thirteen articles with one export each. Twelve are listings, including the Lisp factorial example and the BASIC amendment for 6502 MUSIC. The VisiCalc player instructions are supporting material. The generator now applies the existing default BASIC extension when a legacy export recipe omits its format. The offline test and collection build passed with 183 exports pending for May.

May 1984 articles 0009, 0017, 0020, 0025, 0026, 0027, 0029, 0031 and 0032 add 44 listing entries accounting for 46 exports. The terminal article keeps all fourteen numbered listings and associates the COPY.SUB editor session with the command file. The offline build test and collection build passed. May coverage is 58 associated exports and one supporting export out of 196.

May 1984 contest article 0033 accounts for all 74 of its exports. The index follows the archived block order across divisions and the character order of the separately printed answer choices within a question. The shared middle-school questions 36 and 37 point to one program. The offline index test and collection build passed, with 63 of 196 May exports still pending.

May 1984 export reconciliation covers all 196 candidates across 183 listings and six supporting exports. The four instruction comparisons under Listing 3 share its caption. The Q&A article retains the printed 리스트 8 caption for the BASIC example whose export recipe is qa-list3. Listing 4 links its bytes and disassembly. The offline index test, collection build and whitespace check passed.

June 1984 articles 0005, 0006, 0008, 0028, 0033 and 0034 account for five BASIC programs and one supporting table of step-switch display readings. The generator now reuses up to sixteen parsed records within each build. The two-build offline test passed in 1.43 seconds and the collection build reported 146 June exports pending.

Twelve more June 1984 articles account for 48 exports across 33 new entries. In article 0029 each of the four numbered examples and the relocator program links its assembly printout and source-only export. The English and Korean BASIC programs in article 0011 retain their respective headings and listing commands. The offline test and collection build passed with 98 June exports pending.

June 1984 articles 0010, 0012, 0017, 0018, 0019, 0020 and 0032 add 48 entries accounting for 60 exports. The Logo tutorial associates the POLYSPI procedure with its invocation and expanded commands. The graphics tutorial retains the eight printed list captions. The offline test and collection build passed with 38 exports pending for June.

June 1984 export reconciliation covers all 152 candidates. There are 151 exports associated with 112 listings and one supporting export. The graphics editor entry links five numbered examples to the BASIC program they explain. The Q&A article keeps the printed SAVE example with its syntax, including the filename spelling in the paper witness. The offline test, collection build and whitespace check passed.

July 1984 reconciliation links 43 exports to 41 listings. The data structures article preserves the ten PL/I procedure names and their printed order. The 윷 놀이 dump includes its monitor range command. The Q&A article keeps the paper captions even where a BASIC REM names a different test number. The offline test and collection build passed, with 73 July exports pending.

July 1984 export reconciliation covers all 116 candidates. The Apple sound programs retain their table captions. The Fortran tutorial links its source, editor input display, and unsuccessful and successful compilation listings. Nine separately captioned prompt screens have supporting dispositions. The offline test and collection build passed with 107 exports associated with 99 listings.

August 1984 reconciliation accounts for 46 paper exports across 38 listings. The SPC-1000 graphics routine links its assembly printout, source-only export and F000 dump. The 청소 shape data retains its monitor entry and save command. The offline index test and collection build passed with 253 August exports pending.

August 1984 articles 0012, 0015, 0019, 0038 and 0041 account for 51 more exports. The circle and polygon entries link their respective edits. The shape tutorial retains all ten printed table numbers and identifies two relative-address tables as supporting evidence. The offline index test and collection build passed with 202 August exports pending.

August 1984 articles 0011 and 0018 account for 87 more exports. The Logo procedure entries include worked invocations and sample dialogue where the text establishes the relationship. The Z80 examples retain separate SPC and CP/M versions, with printouts, source-only forms and available dumps. The offline index test and collection build passed with 115 exports pending for August.

August 1984 articles 0013 and 0043 add twelve listings covering 25 exports. The English-learning article's line 197 example belongs to LIST 2, and the line 300 and 650 examples correspond to LIST 1. The Q&A article links its instruction examples to the numbered disassemblies identified by the prose. The offline index test and collection build passed with 90 August exports pending.

August 1984 export reconciliation covers all 299 candidates. The Fortran WORKS entry links the triangle-area source and its instructional excerpts to the compiler listing, symbol table, linker output and displayed run result. Disk inventories and tool prompts have separate supporting records. The offline test and collection build passed with 249 exports associated with 174 listings and 50 supporting exports.

October 1984 now has 26 associated exports and one separately indexed image-only memory-test listing. The generator resolves ordered panel regions in the whole article package, including segment-qualified identifiers for multi-part programs. All indexed panel references validated in the offline test and collection build. There are 95 October exports pending.

October 1984 articles 0015, 0018, 0019, 0023, 0028 and 0037 account for 33 additional exports. The Fortran demonstrations link to their printed output. The SPC-1000 editor printout and source-only export share the panel sequence identified by the source recipe. The offline test and collection build passed with 59 October exports associated and 62 pending.

October 1984 articles 0003, 0004 and 0014 account for 28 more exports. The introductory 6502 example links its monitor byte entry, disassembly and annotated assembly. The Z80 instruction tables sorted by mnemonic and opcode have supporting records. The offline test and collection build passed with 34 October exports pending.

October 1984 export reconciliation accounts for all 121 candidates. Article 0017 links the BASIC test program to its compiler listing and translated HOME calls. In article 0029, Figures 9 through 11 document P4's execution and its memory before and after the run. The offline test and collection build passed with 115 associated exports, six supporting exports and one additional image-only listing among the 88 entries.

November 1984 review accounts for 41 more exports across seventeen articles. The 아기펭귄 article keeps all three numbered listings, and the SPC-CLOCK assembler printout and source export share an entry. The ISAM diagram has a supporting record. The offline test and collection build passed with 128 November exports pending.

November 1984 articles 0015, 0018, 0027, 0031 and 0037 add 45 exports. The MAX-PRINT panel containing BASIC lines 250–300 has its own entry with its attribution explicitly uncertain. Each of the six errata links the previous printing to the replacement. The Fortran SINCO entry includes its compiler printout and numeric output. The offline test and collection build passed with 83 November exports pending.

November 1984 articles 0023 and 0024 account for 39 exports. The index distinguishes the VisiCalc commands and BASIC text-file examples from the thirteen worksheet tables and two sample address-record displays. The offline test and collection build passed with 44 November exports pending.

November 1984 export reconciliation covers all 184 candidates. The pilot article now includes its unnumbered graphics examples in printed order alongside Listings 1–8. The music article pairs the assembler printouts with their source exports. The offline test and collection build passed with 159 associated exports, 25 supporting exports and 120 listing entries. The attribution of the MAX-PRINT panel remains open.

December 1984 reconciliation accounts for 39 exports across 36 listings. The Monte Carlo example includes its printed run, and the 64-column assembler printout and source-only export share one entry. The three separately captioned relocator dumps retain their printed order. The offline test and collection build passed with 135 December exports pending.

December 1984 articles 0011, 0017 and 0027 account for 37 more exports. The Applesoft memory example links to all six groups of replacement lines. The SPC-CLOCK BASIC listing links to the POKE statements quoted in the article. The offline test and collection build passed with 98 December exports pending.

December 1984 articles 0004 and 0035 account for 33 additional exports. The offline test and collection build passed. The volume now has 84 indexed listings and 109 associated exports. Article 0012 accounts for the remaining 65 export candidates.

December 1984 article 0012 reconciles the final 65 export candidates in the volume. The index preserves the separately captioned debugger and editor command examples. TEST1, TEST2 and TEST3 each link their source and assembler report, and the DDT version banner is supporting material. The offline regeneration test, collection build and whitespace check passed.

January 1985 export reconciliation covers 36 exports across 30 listings. The synthesizer assembly source links to the reading items of its 441-row assembler printout. The two SEARCH listings retain their own printed captions, and the hidden-word puzzle entry links the four printed variations to the program. The collection build and offline regeneration test passed with 122 January exports pending.

January 1985 export reconciliation covers all 158 paper exports across 113 listing entries. The one-line contest entries link to restored submission headings where identified. The Star Trek puzzle retains its four numbered listings, including its separately captioned disassembly. CP/M examples link their source to the archived commands and output used to demonstrate it. The offline test, collection build and whitespace check passed.

February 1985 export reconciliation covers 42 exports in 30 listings across fourteen articles. The MAT article preserves the separate 5(a) and 5(b) captions. Both A/D converter test programs link to their own output. The printer master entry links its assembler printout, source and invocation. The collection build and offline regeneration test passed with 206 February exports pending.

February 1985 review reconciled 99 more exports across fifteen articles. The Apple BASIC line editor entry links its source and printout to the printed entry and usage examples. The occam operator table and the CP/M field layout have supporting records. The offline regeneration test and collection build passed with 92 listing entries, 137 associated exports, four supporting exports and 107 pending exports in articles 0038 and 0039.

February 1985 export reconciliation covers all 248 candidates. Articles 0038 and 0039 account for the final 107. The Pascal/MT+ tutorial preserves the main and external module under Listing 9, the Pascal caller and assembly routine under Listing 10, and three assembly routines under Listing 12. Its two directory displays document the compilation setup. The collection build and offline regeneration test passed with 176 entries, 242 associated exports and six supporting exports.

March 1985 reconciliation covers 76 exports across eighteen articles. The random-number article retains separate 6502 and Z80 listings, both with source and printout forms. The 6502 entry references the figure captioned as its execution result. The interpreter entry-point table and character-pattern address reference have supporting records. The collection build and offline regeneration test passed with 61 listings and 270 March exports pending.

March 1985 articles 0019, 0025, 0027, 0029, 0042 and 0044 account for 92 additional exports. In the numerical analysis article the printed output headings match the Secant program to Figure 5 and the Newton-Raphson program to Figure 7. The collection build and offline regeneration test passed with 130 listings, 165 associated exports, three supporting exports and 178 pending March exports.

March 1985 articles 0001 and 0046 account for 28 more exports. The MAT examples retain the printed markers ① through ⑰ and the recipe row ranges that distinguish examples sharing a block. The low-score game entry records the source reference to a second shape-data listing whose panel the archive review could not locate. The collection build and offline regeneration test passed with 150 March candidates pending in articles 0026 and 0028.

March 1985 export reconciliation covers all 346 candidates. Article 0026 links the MAT package's filename extraction programs with the printed display commands and test results. Article 0028 links the BDS C Hanoi and sorting examples to their run transcripts. Its three lists of library functions are supporting material. The collection build and offline regeneration test passed with 247 listing entries, 338 associated exports and eight supporting exports.

April 1985 review accounts for 99 of 262 exports. The system monitor article links four BASIC demonstrations to their printed runs, and article 0029 pairs each assembler listing with its register trace. The bitwise AND calculation in article 0021 has a supporting record pointing to the archived reading item. The collection build and offline regeneration test passed with 87 listings and 163 pending exports across articles 0026 and 0047.

April 1985 export reconciliation covers all 262 candidates. Article 0026 links the completed CIRCLE program to its identical cassette-loaded listing. In article 0047 the exam entries retain their question text, code and associated choices. Open division question 21 has two programs and a printed divider, with answer choices attached to the second program's blank statement. The offline regeneration test and collection build passed with 178 entries, 259 associated exports and three supporting exports.

May 1985 export review accounts for 60 exports across 50 entries. Article 0026 distinguishes the original and modified keyboard definition tables by their printed figure labels. Article 0029 links the two corrected BASIC exports to their original printed listings and July correction records. The collection build and offline regeneration test passed with 131 May exports pending.

May 1985 articles 0023, 0027 and 0034 account for 127 additional exports. The C tutorial links the prime-number source, its TYPE command and its printed run. The BASIC tutorial preserves successive versions of the slot machine, and the assembler tutorial links relocation commands to their resulting listings. The collection build and offline regeneration test passed with 108 entries, 182 associated exports and five supporting exports. Four exports remain in article 0025, including a disassembly spanning four separately captioned listings.

May 1985 export reconciliation covers all 191 candidates. In article 0025 the initialization, POKE, PRINT and LIST disassemblies each retain their caption and own reading items. The shared disassembly export counts once and names all four listing keys. The collection build checks that the sections reproduce the complete recipe item sequence in order. The offline test and collection build passed with 115 entries, 186 associated exports and five supporting exports.

June 1985 reconciliation accounts for 83 of 154 exports. The three platform-specific listings of 생명 retain their separate printed captions, and the ALEⅡ HELLO entry links the original BASIC export and its corrected form. The collection build and offline regeneration test passed with 73 entries, 80 associated exports and three supporting exports. Articles 0031, 0032, 0037 and 0039 contain the remaining 71 exports.

June 1985 export reconciliation covers all 154 candidates. Article 0031 groups the two interdependent Modula-2 definitions and their implementations under the printed library-module caption. Article 0037 links the corrected MSX loader and transfer routine to their respective printed listings. The collection build and offline regeneration test passed with 125 entries, 149 associated exports and five supporting exports.

July 1985 reconciliation accounts for 93 exports across 83 listings. Article 0025 pairs five assembly examples with their respective reports. In article 0040 the BASIC program, machine code and enemy pattern data retain their three printed titles. The collection build and offline regeneration test passed with 61 July exports pending in articles 0001 and 0004.

July 1985 export reconciliation covers all 154 candidates across 137 listings. Article 0001 links the BBB program to its cassette commands, reloaded listing and run transcript. Article 0004 keeps the MSX, Apple and SPC-1000 solutions individually traceable for each of five problems. The collection build and offline regeneration test passed.

August 1985 reconciliation accounts for 60 exports across 48 listings. The numerical analysis article keeps the BASIC and Fortran LINEQ implementations separately identifiable and links each to its own two sample inputs and printed results. The WALKUN game article retains five separately captioned listings. The collection build and offline regeneration test passed with 89 August candidates pending.

August 1985 export reconciliation covers all 149 candidates. Article 0002 retains the 24 numbered BASIC listings and links seven exported runs to their programs. In article 0008 each of the four debugger-entered assembly listings links its commands and closing address prompt. The collection build and offline regeneration test passed with 114 entries, 148 associated exports and one supporting directory display.

October 1985 review accounts for 91 of 261 export candidates. The BASIC and Fortran CURFIT listings each link to their quadratic and cubic fit outputs. The PLAY article retains separate captions for the music data editor, player and “What a feeling” data. The collection build and offline regeneration test passed with 69 entries, 90 associated exports, one supporting export and 170 pending.

October 1985 articles 0001, 0002, 0007 and 0011 account for 57 more exports. FORMAT II's first five examples link to their own run transcripts. The Mockingboard dump and source retain their separate printed captions. In the MSX disk tutorial, sectors 12 and 13 share Table 10 and the disk directory has a supporting record. The collection build and offline regeneration test passed with 113 exports pending in articles 0014 and 0016.

October 1985 export reconciliation covers all 261 candidates. Article 0014 links Prolog definitions to the queries and responses printed with them. Article 0016 preserves the repeated caption 리스트 2 - 1 for two distinct listings, the reset routine and the BASIC circle example. The collection build and offline regeneration test passed with 201 entries, 259 associated exports and two supporting exports.

November 1985 review accounts for 82 of 151 exports. The character editor entry keeps the handwritten annotations distinct from program text, and its assembly routine links to the symbol table. CRUSH CIRCLES retains separate BASIC and machine-code listings. The collection build and offline regeneration test passed with 61 listing entries, 80 associated exports, two supporting exports and 69 pending.

November 1985 export reconciliation covers all 151 candidates. The index contains 112 listings with 149 associated exports and two supporting exports. Article 0008 links nine screen transcripts to the ALGⅢ program. Article 0041 pairs the numerical methods programs with their run outputs and the two Fortran compiler reports. Article 0045 preserves both printed uses of the List 1-8 label for the graphic editor and hardcopy disassembly. The collection build and offline regeneration test passed.

December 1985 export reconciliation covers all 118 recipes across 108 entries. The MOVE DATA entry includes its worked session. The Pascal circle example includes its two printed modifications. Article 0047 links Lists 6 and 7 to their separate caption items and facsimile regions, using the rows already preserved in the logical-line recipes. The collection build and offline regeneration test passed.

January 1987 export reconciliation covers all 206 candidates across 163 listing entries. DirectoryDemo has six separately captioned entries that locate each printed section within the shared Pascal export. Each of the five Apple-to-IBM BASIC conversion listings links its Apple source to the corresponding IBM-PC replacement lines. The collection build and offline regeneration test passed.

February 1987 export reconciliation covers all 170 candidates across 143 entries. NEWCLOCK links its assembler report and retains a separate entry for the MAKEASM batch file. The printer spooler entry links the symbol table and cross-reference. The Q&A article preserves the reader's submitted test and the corrected program under their distinct printed list numbers. The collection build and offline regeneration test passed.

March 1987 export reconciliation covers all 310 recipes across 280 entries. The Bank DOS and MTSE entries each link the printed source to its erratum. The Hercules article preserves all sixteen listing captions, including separate Roman and Korean font dumps. Program 2 in the Turbo Prolog article links the C module, Prolog module and link command. The collection build and offline regeneration test passed.

April 1987 export reconciliation covers all 255 recipes across 221 listing entries. The ADBUG article preserves all five printed list numbers, including the execution trace. The DOS tutorial links each file entered with COPY CON to its rows in the printed session. In the shared session on page 117, DIRPRT.BAT occupies rows 2–3 and DISPRT.BAT occupies rows 7–8. The collection build and offline regeneration test passed.

June 1987 export reconciliation covers all 205 recipes across 158 entries. The RAMED article retains five separately captioned listings, including the binary dump and two BASIC loaders. The D.BUG entry links the printed session and its three-line LIST output to the caption preserved with Figure 7. The resident calculator source links to its erratum. The collection build and offline regeneration test passed.

July 1987 export reconciliation covers all 174 recipes across 131 listing entries. Article 0039 preserves the repeated printed List 1 label for the MEMO library and main program. The AFTER.BAS entry links its corrected source. The PLAY article indexes STING.DAT as music data with its playback command. The collection build and offline regeneration test passed.

August 1987 export reconciliation covers all 116 recipes across 93 entries. The resident hardcopy dump links to all five September correction items in order and to the October correction for its save command. The benchmark article keeps QBMAIN and QBSUB together under the printed List 4 caption. The collection build and offline regeneration test passed.

September 1987 export reconciliation covers all 141 recipes across 138 listing entries. The WATFOR debugger example links its Fortran source to the compiler and debugger transcripts. The BIOS article preserves its eleven numbered captions, including the data file BIOS.DTA and both binary dumps. The September hardcopy correction retains its own printed List 4 entry. The collection build and offline regeneration test passed.

October 1987 export reconciliation covers all 258 recipes across 242 entries. The TL/1 article preserves the October captions for Lists 14 and 15 and attaches the November corrected files to the corresponding original source. The November notice exchanges their listing numbers and moves one statement in the program printed as List 14. The collection build and offline regeneration test passed.

January 1988 export reconciliation covers all 206 recipes across 150 entries. The command reference pairs 28 syntax entries with their usage examples, including both examples for Sleep. HASH.PAS and its separately captioned formatter output HASH.FMT have distinct entries. The latter links its cross-reference and totals. The collection build and offline regeneration test passed.

August 1991 export reconciliation covers all 116 recipes across 107 entries. The B+ tree article links the printed InsKey and DelKey listings to their respective declarations. The extended memory article retains separate entries for HITEST.ASM, the C header, HITEST.C and the makefile. The collection build and offline regeneration test passed.

December 1992 export reconciliation covers all 237 recipes across 221 entries. Article 0015 pairs the header and implementation for each of clrctrl, sspace and sobject under the corresponding printed caption. The AUTOPATH article keeps the hex and ASCII columns of Figure 4 together. The collection build and offline regeneration test passed.

March 1993 export reconciliation covers all 185 recipes across 173 entries. Each of the two numbered interprocess communication listings links its source, display command and execution transcript. The DOSINFO.ASM entry includes its MASM and TASM build commands. The collection build and offline regeneration test passed.

March 1995 export reconciliation covers all 197 recipes. There are 183 listing entries with 190 associated exports, plus seven supporting exports for directories, platform information and status displays. The Soundex source links to its command and output. The Windows communications article keeps the source and annotated reference for Example 3 together. The collection build and offline regeneration test passed.

July 1995 export reconciliation covers all 322 recipes, with 319 associated exports across 297 entries and three supporting exports. The cone and pyramid routines share the OpenGL article's List 2 entry. Across the 43 dated volumes, the collection build now accounts for all 7,756 paper export candidates, including 7,606 associated exports and 150 supporting exports. The offline regeneration test passed. Figure-only discovery and the collection completion audit remain open.

The collection-wide offline regeneration check now covers all 43 dated volumes. Two builds from empty output directories using only archive and catalog JSON produced byte-identical Markdown, machine-readable indexes, coverage and export inventories. The previous offline test used a subset of volumes. All 43 figure regions explicitly registered in the six figure_code_regions catalogs resolve to the owning volume, article and paper witness. Discovery of additional listings from the archive outside those explicit records remains open.

The collection-wide code-region audit checked 13,950 distinct regions marked code in the numbered paper article packages, resolving duplicate article/map references by witness and region ID. Four regions outside the index and supporting export records were inspected: the October 1984 Apple Fortran ASCII table, the June 1985 Lara sample document, and two November 1985 BANK PANIC regions containing handwriting and screen labels. All other code regions have a listing or supporting export reference. The full offline regeneration test now checks these dispositions. Listings under figure or other region types remain under review.

May 1984 figure review for articles 0025, 0026 and 0041 linked 31 printed panels to 25 existing listing entries, including the uncaptained continuations of the transmit and receive programs. The light-pen article's printed List 1 caption belongs to the application following the test program. The corrected index links each program to its own facsimile panel and assigns the caption to the application. The collection build and offline regeneration test passed.

The August 1984 panel review linked 29 printed panels to 14 existing listings in articles 0018, 0023, 0027, 0030 and 0032. The medical insurance program's first listing spans four pages. Recalc's main listing spans nine panels on pages 241–245. Each continuation now leads back to the same listing entry. The Fortran compiler listing on page 110 and the CP/M panels on pages 126–127 still need separate review.

August 1984 article 0018 now links the CP/M support routine and Lists 1–4 to their shared printed panels on pages 126–127. The archived banners and instruction blocks identify where each example starts and continues. In article 0016, the complete source on page 109 and the numbered compiler printout on page 110 belong to the existing WORKS program entry.

December 1984 articles 0004, 0008, 0009 and 0011 now link the numbered listings to their printed panels, including the BASIC driver accompanying SPECIAL, the SPIN object dumps and the 24 panels of the CROWDED SPEEDWAY dump on pages 90–97. Figure review continues in the remaining articles.

December 1984 articles 0015, 0021, 0024, 0027 and 0028 gained 34 panel references across 17 entries. October 1985 article 0016 gained references for two assembly listings and both memory dumps. January 1988 article 0002 links the Hangul editor's 38 assembly panels, 11 object dump panels and one BASIC panel to the three entries named in their respective printed captions.

August 1991 article 0007 uses numbered listing captions for the CompuServe menu on pages 159–161 and the forum directory on pages 161–162. All five panels are service reference material. The printed labels alone do not establish a source listing.

Caption and continuation review linked 257 printed panels to 122 existing listings across January 1988, August and September 1991, March 1993, and March and July 1995. For 169 panels the archived caption matched the listing's cited caption block within its article. The other 88 carry the same article-local listing number in the archive's panel identifiers. For example, the March 1993 article 0015 listing begins on page 226 and continues through both columns on page 236. Existing panel associations were retained.

September 1991 article 0018 now links all 21 printed MAYONET files to their 24 frames in article order. Lists 1, 10 and 12 each continue in a second frame. List 18 (JAMING.C) already had its frame reference in the logical-line catalog. The index uses that existing reference once. An article-level comparison verified the complete ordered sequence.

A collection-wide check also found three redundant panel links in September 1991 article 0015. The index now uses the existing logical-line figure references for those three entries.

The figure-identifier review linked 303 PDF panels to 129 entries in 14 dated volumes. Each panel has a listing or dump identifier and encloses at least 90 percent of a code region belonging to a single indexed listing on that PDF page. March 1984 scan articles 0019, 0035 and 0036 supplied 19 further panel references using the scan page indices and the archived dump and program records. This check covers figures identified as listings or dumps. Other figure identifiers and panels containing several listings remain under review.

July 1984 article 0024 identifies four stack and queue procedures as one printed List 4. The index groups ADDS, DELETES, ADDQ and DELETEQ under that caption and retains each procedure's export. This corrects the collection count from 6,194 to 6,191 entries. November 1985 article 0017 has the reverse arrangement: one preserved panel contains two separately captioned listings, each with its own indexed source.

February 1985 article 0026 describes Lists 3 and 4 as explanations of the INPUT routine's structure and variables. Both implementations now link those supporting figures. March 1985 article 0039 explicitly identifies List 2 as List 1's printer output. All six output panels now link to List 1, and the entry-point table remains a supporting export.

November 1985 article 0019, 리스트 조작, instructs the reader to enter handwritten List 1 on page 40. The index now records that source as image only, links the memory diagram labeled List 2, and associates the before- and after-patch LIST output on page 41 as two supporting text forms. The archive's figure record and restored article text establish these roles. The collection now has 6,190 entries. August 1984 article 0018 also links its List 4 flowchart, and September 1984 article 0018 links the sample output for List 1.

Across 13 volumes, the program, source, code, assembly, BASIC and hex figure-identifier review linked 244 panels with a single matching listing and two October 1985 output figures with the BASIC curve-fitting program. In March 1985 article 0001 three additional panels each contain multiple numbered examples. The entries for examples 1–2, 3–7 and 14–15 now point to the respective shared panels.

September 1984 article 0041, 디버깅룸, contains three image-only BASIC corrections on printed page 252. Each has its own program heading and source panel. March 1993 article 0044 identifies an image-only C++ example in its review of The World of C++ on printed page 122. These four entries trace directly to their article records and bring the collection to 6,194 entries. The May 1984 adult exam question 29 alternatives share one panel across their four existing entries. The August 1984 MSX lander entry now links its graphic-definition and title panels.

July 1985 article 0028 links the special-character BASIC example to Figure 1-2 and its displayed result to Figure 1-3. December 1985 article 0042 links SAMPLE to the linker and directory sessions in Figures 9 and 10 and its execution in Figure 11. These scan packages declare their figures in the reading records. The generator now resolves those figure identifiers against their mapped page regions. The fp-source panel in December 1985 article 0047 belongs to the third method's explanation alongside its two indexed listings, and June 1985 article 0039's source-concept figure describes the editing and compilation process.

The human-readable collection index now includes listing kind, documented language and machine, and printed filenames omitted by the heading. The November 1985 handwritten SPC-1000 source remains explicitly marked image only alongside its transcribed LIST output. Volume coverage separately lists the entry keys for recorded open identity questions, including the unassigned November 1984 BASIC panel and the March 1985 shape data mentioned in the article.

The printed-order check found 37 places where the next indexed listing in an article began on an earlier numbered page. Both generated indexes now use the primary article package's page sequence and retain editorial order for entries beginning on the same page. This also accommodates the February 1984 PDF whose page indices descend as the printed folios increase. The regenerated collection has no backward steps between numbered starting pages within an article.

September 1984 article 0014 identifies separate flowcharts for the typing program's BASIC listing and its assembly routine. Article 0019 labels Lists 2 and 4 as the runs of the BASIC and Fortran multiplication programs in Lists 1 and 3. Each program now links to both panels of its own output. The following DO and FOR diagrams explain loop syntax.

Matching article-local captions beyond numbered List labels linked 92 panels to 73 entries in December 1984, October 1985 and January 1988. These include the December debugger examples and the January disassembly that continues across four panels. The added references point to figures with distinct regions from the existing transcription anchors.

An additional 42 article-local caption matches linked 42 panels to existing entries in March, May and June 1984, August and September 1991, March 1993, and March and July 1995. The March 1995 article 0053 table places LaTeX commands in the first column and their meanings in the second. The panel links to the existing command entry. July 1995 article 0063 has distinct VRML examples for WWWAnchor and WWWInline, each with its own printed panel.

The collection-wide offline test now checks numbered figure captions in the paper article packages and scan reading records. A figure must resolve through a listing, its related figures, or a documented supporting export. The three captioned CompuServe menu and forum directory panels in August 1991 article 0007 have explicit reference-material dispositions. This check covers numbered List, Listing and 리스트 captions and complements the code-region audit.

The March 1984 PDF and scan witnesses for article 0033 now both trace the 8080 ADC example to Figure 28. May 1984 article 0027 links the loader to Table 2. June 1987 article 0044 names ISR.PAS, RES1.PAS and UNDO.PAS and identifies Figure 2 as the RES1 compiler run. December 1987 articles 0002 and 0028 link the DEMO compile session and the CPS2 selection and dump screens to their sources. Article 0027 now records four filenames explicitly printed in its captions. The February 1987 Palantir screen in article 0034 accompanies a discussion of licensing the word processor's source for localization.

Caption review recorded 106 printed filenames for 103 existing listings across 14 volumes. December 1992 article 0015 prints three C++ header and implementation pairs under three captions. Both printed names now resolve to each pair's existing listing. The machine-readable index exposes an ordered printed_filenames array for every entry, while retaining the existing single-name field where available.

The human-readable index now cites an archive scan or PDF index wherever a listing page has no recorded printed folio. This supplies locations for 2,750 witnesses with no folios and retains the missing-folio pages of 58 witnesses with mixed coverage. The December 1983 dog listing and the September 1991 dBASE program exercise both locator types in the offline test. The index plan includes the build command and the generated file locations.

July 1987 article 0011 preserves the window command in the figure caption for Example 2. A new index entry identifies its exact character range within the scan reading record, bringing the collection to 6,195 entries. The command has restored text and no export recipe. Figure 4 shows the modification of the MHG2.0 loader. March 1987 article 0004 uses two before-and-after BASIC diagrams to explain the insertion routine. Those three figures now link to the respective listings.

April 1987 article 0023 prints five numbered disk-sector examples. Its scan reading record preserves the drive, track and sector headings, offset rows and display columns in the figure captions. All five dumps now have entries referencing those complete captions. The collection contains 6,200 listings. The numbered figure audit now also checks Example, 예제 and 예시 captions. June 1985 article 0006 illustrates Game of Life generations, and January 1988 article 0037 illustrates manuscript preparation.

The July 1985 interpreter article preserves the AUTO keyword's addressed bytes in the auto figure caption. That example now has a restored-text entry. The variable representation and pointer displays link to their BASIC examples. Across the March, April, August, September and December 1987 volumes, the index also associates disk-editor screens, debugger output and the floating-point register trace with their listings. July 1987 article 0037's numeric panels show student scores and grade reports.

February 1987 articles 0001 and 0005 contain seven examples in figure captions, including two pairs of assembly sequences printed side by side. The index traces each alternative to its own character ranges in the archived caption. July 1987 article 0002 adds a Pascal program skeleton illustrating nested procedures. The collection now contains 6,209 listings. March 1987 article 0004 and April 1987 article 0001 also link four explanatory and debugger figures to their corresponding listings.

March 1984 article 0030 now links both witnesses of the 6502 string-output listing to its flowchart. July 1984 articles 0024 and 0028 link the shared GETNODE/RET panel and the five-line KEY listing, its input timing and its flowchart. December 1984 article 0002 links Figures 12–19 to the robot program, covering movement, sensor processing and the second run. September 1985 article 0010 and March 1995 article 0041 now connect the assembly routine's flowchart and the window-output program's example screen to their listings.

The collection figure-reference audit now checks each referenced region against its original figure and archive page. Related diagrams and output panels expose their region identifiers alongside listing panels. The offline test also checks for duplicate figure links within each witness. It caught a repeated sample-output link in September 1984 article 0018, which has been corrected.

July 1985 article 0017, 화면 프린트, prints two BASIC examples inside Figures 1 and 2. The index now resolves each example to the numbered PRINT statement in its figure-label transcription. Both references end before the separately printed execution output and preserve the archived line breaks. The collection now has 6,211 listings. Related figures also trace the July assembly flowcharts and pointer reset display, and the December 1985 SAMPLE editing session and shared CONCAT1/CONCAT2 link session.

The collection-wide offline regeneration test now checks the paths and SHA-256 digests of the archive and metadata inputs after each of two clean builds. Both builds passed the preservation and reproducibility checks.

The numbered figure audit now recognizes 리스팅, 프로그램 리스트, 소스 리스트 and punctuation before the number. Across 43 volumes the expanded check found no additional unassigned figures. The offline test passed. The current index has 6,298 paper witnesses for 6,211 listings, including eight image-only listings. Of 7,756 exports, 7,606 are associated with listings and 150 are supporting material.

October 1987 article 0017 now indexes the Pascal WINDOW usage outline in Figure 2 and traces its full 72-character text to the archived reading. The collection has 6,212 entries. February 1987 article 0008 links the compile and execution displays for Listings 1–3 and the factorial results to their respective Forth listings. August 1987 article 0016 links the equipment report to EQUIP.PAS. The offline rebuild test passed.

June 1987 article 0012, 인터프리터로의 접근 ⑤, now indexes both BASIC programs in Figure 3 before the dump comparison. Their exact ranges in the archived caption preserve the MSX numeric literal suffix and end before the execution results. October 1987 article 0017 now follows the archived reading order for the three examples beginning on scan 112. The collection has 6,214 listings and the offline regeneration test passed.

January 1987 article 0015, 캐리를 이용한 덧셈과 뺄셈, prints an accumulator addition routine in two parts within a diagram. One index entry traces both instruction sequences to their exact positions in the restored caption. Eleven existing listings now link to their arithmetic and carry diagrams. The offline test checks both source fragments and passed with 6,215 collection entries.

The human-readable index now identifies all 49 regions of the eight image-only listings in witness order. The September 1984 SAM and RECITER entries give the reviewed row addresses for each panel, and the October 1984 memory test gives the printed row ranges. All 49 region identifiers matched the machine-readable sequence, and the offline rebuild test passed.

April 1987 article 0011 indexes the assembly POP example in Figure 4 and links the two JSR/RTS diagrams to the HOME example. June 1987 article 0042 indexes the one-line CPMXFER loader saved under that name in Figure 11. Its source range excludes the prompt and the transfer session. The resident calculator source and dump now reference eight supporting figures. The offline regeneration test passed with 6,217 entries.

July 1987 article 0002 prints main.c and func.c inside Figure 10 to illustrate the scope of an external variable. Each named excerpt now resolves to its own character range in the figure. October 1987 article 0005 similarly indexes program.c in the automatic linking diagram. Four additional diagrams reference existing examples of argument passing, preprocessing, comparison and function pointers. The offline regeneration test passed with 6,220 listings.

The numbered figure audit now includes Korean and English captions for programs, routines, dumps and code. A review of references within captions linked 16 figures to 15 listings across nine volumes, including the two GRAPH.PAS sales charts in September 1987 and the PostScript output in July 1995. In March 1995 article 0051, screen 3 explicitly shows Listing 3. Screen 4 cites Listing 5 while the archived HTML+ example is labeled Listing 4, so the screen 4 association remains unverified. The offline regeneration test passed.

The August 1985 article 0001 flowcharts carry listing numbers one lower than their matching source headings. Comparing the operations corrected the earlier Figure 2 association and established Figure 1 as the PSG program and Figure 2 as the UFO sprite program. November 1987 article 0032 identifies GRAFDEMO.PAS in the instructions and source header despite a different listing number in the demonstration caption. November 1984 article 0002 identifies the organ performance flowchart in the introduction to its second organ listing. The March 1995 Arena caption discrepancy is now an open identity question in both indexes and the volume coverage report. The offline regeneration test passed.

The collection test now checks references to numbered listings throughout figure captions. March 1987 article 0004 preserves the complete one-line MSX RAM disk program in a screen panel, including its REM payload. The program now has an image-only entry alongside the machine dump and assembly listing. January 1987 article 0034 identifies PRCD1, PRCD2, PRCD3 and MAIN in the printed RUN commands and links each to the shared overlay diagram. February and November 1987 figures now reference the corresponding keyboard utilities, polynomial calculation, output handler and graphics demonstration. The offline regeneration test passed with 6,221 listings.

The offline test now reconciles every volume coverage row with the generated listing records and export dispositions, including image-only counts and the exact keys of open questions. November 1987 article 0002 indexes the two C statements in the standard input/output redirection diagram with separate character ranges. The 43-volume rebuild passed with 6,222 listings, 6,309 paper witnesses and three open identity questions.

June 1987 article 0008 now indexes the BELL preprocessing example, the SUM macro and the three named source files in Figure 4. The file entries cite only the C fragments preserved verbatim in the figure description. A note records the differing header definitions in Figures 4 and 5. Five control-flow diagrams now link to six existing switch, loop and branch examples. The offline regeneration test passed with 6,227 collection entries.

April 1987 article 0001 now indexes the two-instruction target shared by the two tracing diagrams once. Figure 4 has separate text references for the five-row INITBL template and its four-row branch example. The debugger and relocation listings now identify six more supporting figures. The human-readable index displays related figure identifiers under 113 witness records. The offline regeneration test passed with 6,230 entries.

The Markdown index now displays each recorded figure role, including printed listing panels, flowcharts and output. A collection-wide comparison found all 1,410 JSON figure references within their respective Markdown listing sections. The November 1984 Listing 4 flowchart and the November 1987 polynomial output exercise the role labels in the offline regeneration test, which passed.

March 1987 article 0005 now indexes both illustrated program-converter commands and the SEARCH loader. The loader entry identifies its partial glyph-string transcription and the accompanying byte evidence. July 1987 article 0006 indexes the three separately marked GOTO examples from the table and links them to the search-direction diagram. Both clean offline builds passed with 6,236 listings.

February 1985 article 0055, 부메랑 소년, now identifies all nine printed panels alongside its BASIC transcription. The generator recognizes a code region’s same-page companion when the figure and region both use its exact identifier plus -original and the crop covers at least 90 percent of the code region. The collection now exposes 1,594 figure references. The offline test verified the nine panels in order and both clean builds passed.

August 1984 article 0016 identifies TEST1.TEXT as the saved source of the Fortran program works. Its listing now includes the triangle assignment panel, format diagram, linker display and sample output screen. March 1985 article 0001 links its six-column MAT dump to the two original print panels. The offline regeneration test passed.

March 1987 article 0004 now identifies the 한글 모듈 loader, its partial text and the 120-byte string documented in the adjacent dump. Its demonstration listing links to the printed output. March 1984 articles 0023 and 0025 now trace the regression flowcharts and the northwest corner program screens and diagrams in each paper witness. The collection has 6,237 listings and passed the offline regeneration test.

The source listing index pass is complete for the 43 paper volumes in the logical-line inventory. Its 6,237 distinct entries represent 6,324 paper witnesses, including nine listings with image-only source. All 7,756 export candidates have a disposition, with 7,606 associated with listings and 150 retained as supporting material. The volume coverage report reconciles these counts individually. All 6,237 Markdown sections resolve to the same witness packages as the JSON entries and include their 1,616 figure references.

The figure audit checks code regions, declared figure-backed code, numbered captions, references within captions and listing-like panel identifiers. Twelve unmatched identifiers in the last check describe reference tables, illustrations or compiler prompts. Two clean offline builds produced byte-identical outputs, preserved the input records and passed the four pilot lookups. The index records three open questions for future evidence: the November 1984 BASIC panel, the March 1985 shape-data listing mentioned in the instructions, and the March 1995 Arena screen caption. Coverage reflects the restored archive at this pass.
