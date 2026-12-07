# November 1984 — donated scan restoration

[Campaign plan](../../PLAN-SCAN-RESTORATION.md) · [Progress](../../PROGRESS-SCAN-RESTORATION.md)

## Current outcome

Forty canonical TOC identities are queued: five articles have reproducible
JSON/assets packages in the project's schema, six are non-owning group headings,
and 29 await disposition. All completed records are assistant sample-reviewed.
Restoration preserves logical
structure, content/assets and source evidence independently of presentation;
the web reading room is a sample consumer. The existing `readable` availability
value is separate from the exact package rebuild checks recorded below.
The complete editorial `maso-1984-11-toc-0034` is
restored from printed/source page 17, between
an advertisement (16) and the separate Apple machine-language feature (18).
All three boundary views were inspected; no global filename/folio offset follows.

## R00 — JPEG input integration, 2026-11-14

Pinned all 246 November masters and preserved cleanup order and provenance.
Selected `archive/scans/1984-11/restoration/input-01/inventory-r02/` freezes the
TOC source, identity map and current snapshot inputs. Its forty-entry queue is
unclassified; no new article IDs or inferred bodies were created. The first
inventory is retained as an earlier input attempt.

The shared package validator, mapped Tesseract command and native JSON/assets
exporter accept version-2 JPEG maps with source indices, image hashes, native
pixels, reviewed reading positions and separately observed printed folios.
The existing engine, exclusions, region crops, correction and export flow are
reused. All 214 PDF tests and three new JPEG tests pass; the latest focused run
passes 23 tests. The initial missing-PYTHONPATH test invocation is recorded.
`PLAN-OCR.md`, `PLAN-PDF.md` and archived PDF/CD packages remain unchanged.

Real-source checks confirm July 1987's reordered 025–030 block and two damaged
extras, and decode February 1984's intact wide source 011. No July/February OCR
or article restoration ran. Synthetic checks cover all four orientations,
exclusion masking, coordinate round trips, source mutation and deterministic
native export. Source bytes are preserved.

Evidence: `archive/scans/1984-11/restoration/input-01/{checkpoint,source-checks,validation}.json`.
Tracked result: [1984-11-input.json](../../metadata/catalog/scan-restoration/1984-11-input.json).

R00 supports OCR and native article exports. JPEG segment assembly and whole-issue
export remain future integration tasks before those operations are needed.
Next: R01, one short editorial, one mapped page, two adjacent lookup pages already
inspected; preserve raw OCR, review every mapped region and rebuild the export.

## R01 — complete editorial pilot, 2026-11-14

Used the R00 input integration committed as `f74c4884`. One article, one mapped
source image and two previously inspected boundary lookups stay within the saved
batch scope. The initial OCR invocation selected the wrong source index (22
instead of 20) and was rejected before output or engine execution; its record is
retained. The correct invocation completed five Tesseract tasks in 3.117 engine
seconds, with zero failed regions, crop repairs, OCR retries or engine switches.

Compared all pilot reading text and six mapped regions with the full source and
exact exported crops in one source-correction pass. The orange heading/deck were
not recovered by raw OCR and were transcribed visually. Historical spelling and
source claims remain unchanged. Three reading blocks include twelve body
paragraphs. Five regional byte ranges and two joins preserve the left/right
column split inside 베이직 and the final line before the emblem. The original
emblem is an image with no invented caption or encoded-character interpretation.

The 29-file native at `archive/scans/1984-11/packages/editorial-r01/` is
assistant sample-reviewed and matches a separate fresh-process export exactly,
without rerunning OCR. All six crops match independent source pixels; all text
range bytes and reading joins validate. The original JPEG, cleanup metadata,
R00 implementation and shared OCR/PDF plans remain exact. A small external note
clarifies an overbroad pronoun-correction example in the free-text review notes;
no reading text or native package was changed.

Evidence and reproduction scripts are under
`archive/scans/1984-11/restoration/batch-01/`; the exact build/check commands and
file inventory are in `validation.json`. Raw OCR, maps, corrections, attempts and
original crops are preserved. Checkpoint elapsed time includes mapping, review,
exports and tool waits; active review time was not separately measured. A session
cleanup preview is saved; no broad deletion of other session work was applied.

Tracked result: [1984-11-editorial.json](../../metadata/catalog/scan-restoration/1984-11-editorial.json).
Issue ledger: [1984-11-progress.json](../../metadata/catalog/scan-restoration/1984-11-progress.json).
Human acceptance, character-perfect proofreading, source encoded bytes and
historical claims remain unverified. Listing/table handling, JPEG segment
assembly, whole-issue export and the remaining November identities are pending.
Next: R02; locate a bounded listing/table/figure example, with 비트 패턴 at canonical
reference 116 as a candidate, then record its exact source extent and batch scope.

## R02 — Bit Pattern, 2026-11-15

`maso-1984-11-toc-0014` has a complete, reproducible schema-based package from printed
116–117. Confirmed the visible folios, previous mathematics ending on 115 and
separate FORTRAN opening on 118. The lower-page 117 bookstore advertisement,
repeated running headers and folios are excluded. Two mapped images and two
boundary lookups stay inside the saved batch limit.

The existing mapped Tesseract pipeline processed thirteen text/code regions at
6000-pixel bounded scale, with 8.282 summed engine seconds. There were no failed
regions, OCR retries, crop repairs or engine switches. Its small listing font
produced many draft errors; one source-comparison pass covers all fourteen
eligible regions, including every text-bearing code row and table cell.

The native retains nine reading blocks, one original ending emblem, three source
listing panels, 79 physical rows and 41 numbered entries (1000–1400). Physical
wraps remain intact, including the continuation of 1090 at the top of 117.
Two unruled reference tables contain eighteen rows/thirty-six indexed cells;
row-local construction prevents repeated text from pointing to another cell.
The printed reversed range 1180~1120 and literal PROGRAMER, ADRESS, DELET and
THENWDELSE1390 remain unchanged. Quoted blanks and a 1220 unclear-tail marker have
source-linked ranges; original glyph/count and encoded bytes remain unverified.
No source code was repaired by syntax expectations or executed.

All 62 files in `archive/scans/1984-11/packages/bit-pattern-r01/` match a separate
fresh-process export without new OCR. Independent decoding/cropping proves all
fourteen source-region pixels; exact regional text, table cells, physical and
logical rows, quoted fields and the cross-page wrap validate. Six rejection
cases cover dropped rows, reused cells, wrong scans, lost continuation, altered
quoted blanks and wrong printed line numbers. Prior editorial evidence, source
masters, cleanup metadata, implementation and shared plans remain exact.
The unchanged 214-PDF/three-JPEG test baseline is retained for this data-only work.

Maps, raw OCR, correction/index records, original crops, listing-review scripts,
validation and the session-cleanup preview are preserved under
`archive/scans/1984-11/restoration/batch-02/`. No broad session deletion ran.
Elapsed time includes review, tool/conversation waits and interruption; active
review time was not separately measured.

Tracked result: [1984-11-bit-pattern.json](../../metadata/catalog/scan-restoration/1984-11-bit-pattern.json).
Native reproduction and validation commands are in the private `validation.json`.
The small ending emblem has no caption; complex illustrations, captions and ruled
tables are not certified by this sample. Human acceptance, character-perfect
proofreading and execution remain unverified. November is incomplete: two
reproducible article packages and 38 canonical identities awaiting disposition.

Next: R03, verify the actual ending and neighboring boundary of 애플 포트란
(`maso-1984-11-toc-0015`), whose opening is confirmed on printed/source 118.
Map at most six source views after that location check. JPEG segment assembly
and whole-issue export remain pending before they are required.

## R03 — final Apple FORTRAN installment, 2026-11-15

`maso-1984-11-toc-0015` has a complete, reproducible schema-based package from visibly
printed 118–121. The final-installment heading, closing text/emblem, Bit Pattern
ending on 117 and different article opening on 122 establish its scope. Four
mapped views and two outside lookups stay within the saved batch limit.

The pre-OCR crop review caught narrow wrapped-column bounds and a clipped S in
the subroutine form. The first map and two example crops are retained; the final
bounds were widened before recognition. All 55 Tesseract tasks finished in
17.333 summed engine seconds, with zero failed regions, OCR retries or engine
switches. All 57 eligible regions were compared with source in one review pass.

The native preserves fifty reading blocks, nine code blocks/78 text-bearing
rows, 33 compiler-index rows, 27 symbol rows and 100 literal numeric-output
cells. Eight field tables retain 90 rows/355 cells, including 56 blanks.
Compiler indices, offsets, labels and A continuation are distinct fields;
repeated RAD records remain separate. Twelve argument-mapping rows preserve
independent calling contexts. The output plot is a source crop with its literal
caption and an explicit shared numeric-table association; its coordinates and
asterisk counts were not inferred. The ending emblem remains uncaptioned.

Printed SUBROURINE, EP/EPS differences, Suroutine, repeated LOGICAL and I/IY/Y
references are retained. Decorative marks, ellipsis counts, faint relation
marks, slash/1 references and compiler-format blank counts have 27 local markers.
Numerical values and the compiler's 33-lines/0-errors report are historical print,
not new arithmetic or execution validation. Source encoding, exact typesetting
whitespace, program correctness and human acceptance remain unverified.

The first export inherited code-font OCR tags for numeric/symbol/output data.
That candidate and a reproducible input snapshot are retained. The selected
`archive/scans/1984-11/packages/apple-fortran-r02/` corrects only classification;
no source reading or OCR changed. All 231 selected files reproduce identically
in a fresh process. Ten rejection cases include collapsed RAD records, filled
blanks, altered output values, swapped compiler fields, caption IDs, lost prose,
wrong scans, missing uncertainty and the actual first classification candidate.
All 57 crops match separately decoded source pixels. Prior packages/evidence,
cleanup records, implementation and shared plans remain unchanged.

Private maps, OCR, source readings, corrections, attempts, candidate snapshot,
validators and cleanup preview are under `archive/scans/1984-11/restoration/batch-03/`.
Its evidence manifest pins every retained file; validation.json has reproduction
commands and limits. No broad session cleanup ran. Checkpoint wall time includes
mapping, review, tool/conversation waits and exports; active review time is not
separately measured. The unchanged PDF/JPEG test baseline is reused.

Tracked result: [1984-11-apple-fortran.json](../../metadata/catalog/scan-restoration/1984-11-apple-fortran.json).
November now has three reproducible article packages and 37 identities awaiting disposition.
Next: R04, locate and bound the 공모총평 candidate at canonical reference 210.

## R04 — contest commentary and entrants, 2026-11-15

`maso-1984-11-toc-0029`, 공모총평 / 성의와 자세, has a complete,
reproducible schema-based package from actual folios 210–211. Page 209 is the separate
contest notice; 212 opens SPC-CLOCK. Two mapped source images and two boundary
lookups stay within the saved scope. The top-right 편집부 credit is associated
with this article and read before its body.

Before OCR, the map review split the closing line from the emblem so that its
rectangular text crop contains only text. The first map and views are retained.
The page-210 wrapper exited 143 after producing draft files but before saving
the body completion record and timings. Its cause is unknown. The complete
heading/title outputs and settings were reused byte for byte; only the
unconfirmed body task was retried once from the same frozen crop. All interrupted
files and the explicit recovery manifest are retained. Measured durations cover
the successful retry and six page-211 tasks; a complete OCR total is unavailable.
The shared pipeline, runtime and map were not changed during recovery.

One source-comparison pass covers all ten regions and nine reading outcomes.
Six reading blocks retain the section heading, title, byline, complete body,
entrant-table heading and table. Three exact joins preserve 자신/의 at the page
break, 주석이/하나도 across columns and 계/속 at the closing line. Six submission
examples and three requirements have independent list indexes. The original
ending emblem remains an uncaptioned image.

All four headers and 36 data cells in the nine-entrant table are indexed to their
own text ranges. The two 헬리콥터 submissions remain separate by name/platform.
Printed 돐 forms, 테크니컬한. punctuation and the historical 84. 10월 / 212페이지
reference are retained. A visible dot after 황 종 태 is preserved with an explicit
punctuation-versus-incidental-mark uncertainty; no external name lookup ran.

All 45 files at `archive/scans/1984-11/packages/contest-review-r01/` match a
fresh-process export exactly. Independent source decoding verifies ten exact
crops. All regional reading bytes, the inserted column separator, table cells,
list items and joins validate. Eight invalid cases reject dropped entrants,
merged lists, lost word fragments, altered references, removed uncertainty,
invented captions, table-as-code classification and a wrong source hash.
The previous three packages/evidence, original masters, cleanup metadata,
implementation and shared OCR/PDF plans remain exact. The unchanged PDF/JPEG
test baseline is reused for this data-only checkpoint.

Private source readings, map, raw/partial OCR, recovery, correction/index records,
reproduction scripts, validation and cleanup preview are under
`archive/scans/1984-11/restoration/batch-04/`. Its evidence manifest pins every
retained batch file except itself. No broad session deletion ran. Checkpoint
wall time includes review, tool waits, recovery and export; active review time
was not separately measured. Original encoded bytes, exact typesetting
whitespace, historical claims, character-perfect certification and human
acceptance remain unverified.

Tracked result: [1984-11-contest-review.json](../../metadata/catalog/scan-restoration/1984-11-contest-review.json).
November now has four reproducible article packages and 36 canonical identities awaiting
disposition. Next: R05, verify the ending and neighbors of 기초 테크닉 코너
(`maso-1984-11-toc-0016`, reference 122) before mapping at most six source views.
JPEG segment assembly and whole-issue export still need integration before use.

## R05 — final Basic Techniques installment, 2026-11-15

The goal now covers every November article. `maso-1984-11-toc-0016`, 기초 테크닉
코너 / —시작과 끝—, is complete on actual folios 122–124, with 마지막회 and
끝내면서 confirming its final-installment scope. The preceding FORTRAN ending
on 121 and advertisement on 125 establish boundaries. Three mapped source images
and two boundary lookups remain within the checkpoint limit. Views 126/127 were
prepared during location work but not inspected or used to infer article extent.

All 27 mapped Tesseract tasks completed successfully in 13.812 summed engine
seconds. No OCR retry, map refinement or engine switch occurred. One source
comparison pass covers all 28 eligible regions, every text-bearing code row,
caption and history cell. Twenty-five schema-based blocks retain six independent
listing contexts. Their repeated numbers remain local to each example: 58
numbered entries, 64 text-bearing physical rows and two visible blank rows.
The quotation wraps and the wrapped zero under listing 1-1 line 70 remain
continuations. Six caption associations and three SPC-1000 variant associations
preserve source relationships. Seven history rows retain 21 indexed cells.

The prose joins preserve 위/치에 across columns and 성원/해준 before the final
emblem. Source 쉽상이다, 깨끗히, 스윗치/스위치, 지우고저, 게제, the history's
에니메이션 and comma/period date differences remain unchanged. The historical
Matt.2:5-7 attribution is retained without external correction. Two large
quotation blank runs have unknown counts; eight dot-matrix LO occurrences carry
local O/0 candidates. Other original bytes, spacing widths, historical claims,
execution and human acceptance remain unverified. The ending emblem is an
original image without interpreted text or caption.

An index guard caught substring LO matches inside COLOR before writing the
recipe. That failed generator and two rejected recipe-missing export invocations
are recorded; neither produced a native package. The independent verifier's
boundary list then needed newline/comma cases for actual standalone identifiers.
Both earlier verifiers are retained. These repairs changed index construction
or checking only; no source reading, OCR or selected export was replaced.

All 118 files at `archive/scans/1984-11/packages/basic-techniques-r01/` match a
fresh-process export from frozen reviewed inputs, without a presentation build.
All 28 source crops are pixel-exact. Complete regional ranges, six listing byte
partitions, physical/logical rows, captions, variant links, twelve quoted fields,
21 history cells and ten local uncertainty records validate. Twelve rejection
cases include context collapse, a fabricated wrapped-zero number, lost wraps,
wrong captions/variants, altered history cells, inferred blank counts, truncation,
invented emblem captions, wrong source pins and LO redirected inside COLOR.
The prior four packages/evidence, cleanup metadata, original scans, shared tools
and OCR/PDF plans remain exact. The existing PDF/JPEG test baseline is reused.

Raw OCR, source readings, maps, retained preflights, reproduction scripts,
validation and cleanup preview are preserved under
`archive/scans/1984-11/restoration/batch-05/`; its evidence manifest pins every
retained batch file except itself. No broad deletion ran. Checkpoint wall time
includes review, tool waits, verification and exports; active review time was
not separately measured.

Tracked result: [1984-11-basic-techniques.json](../../metadata/catalog/scan-restoration/1984-11-basic-techniques.json).
Five reproducible article packages are complete; 35 canonical identities await
disposition. Next: R06, inspect the original contents pages to classify apparent
section headings and establish feature ownership/location before further mapping.
JPEG segment assembly and whole-issue export remain pending before their use.

## R06 — source contents and group ownership, 2026-11-15

The original contents source 015 confirms six pageless section headings with
their separately titled/page-referenced children: 취미생활 (0003), 교육입문
(0012), 비지니스 (0017), 테크니컬 (0025), 공모입선작 (0028) and 정보모음
(0033). Six immutable group references retain all canonical IDs, titles, parent
links and child identities. They own no article bodies. The existing issue
workflow's `group-heading`, `body_owner: false`, `restoration: null` and
`availability: not-applicable` conventions are reused. Source 065 is an additional
취미생활 divider/navigation view. No visible folio is assigned to source 015/065.

The selected `archive/scans/1984-11/classifications/contents-r02/` contains six
JSON records, six original context crops, source evidence and a manifest.
All fourteen files match a fresh-process build. Independent decoding verifies
the six crop pixels; seven invalid ownership/reference/source cases reject.
Visual crop review caught clipped heading tops in the first candidate; it and
an executable input snapshot remain preserved. Selected bounds were widened
before acceptance. No article OCR or native body export ran in this checkpoint.

Fifteen early source pages located the contents. Five feature probes and one
additional transition probe bring the total to one selected contents source and
twenty distinct outside views. Feature I's complete opening on actual 18 reads
애플 베이직에서 기계어로(2); matching headers are visible on probes 30 and 36.
Its ending and uninterrupted interior coverage remain unverified. Feature II
has a matching 기계어로 음악 구현 running title on actual 42, establishing a body
candidate but not its start/end. The dense source-054 listing is not assigned to
an article from that probe. The two feature identities keep unclassified status
with explicit location findings; no page reference or completed extent is invented.

The five prior article packages/evidence, source masters, cleanup records and
shared implementation/OCR/PDF plans remain exact. Six group outcomes bring the
ledger to five reproducible article packages, six non-owning headings and 29
pending identities. No prior article entry or canonical identity field changed.
The source-only checkpoint reuses the established test baseline. All evidence,
lookup receipts, retained crop candidate inputs, reproduction scripts, validation
and cleanup preview are under `archive/scans/1984-11/restoration/batch-06/`.
The evidence manifest pins every retained batch file except itself. No broad
session deletion ran; wall time includes lookups, review, rebuilds and tool waits.

Tracked result: [1984-11-contents-classification.json](../../metadata/catalog/scan-restoration/1984-11-contents-classification.json).
Next: R07, verify the feature transition using sources 037–041 and relevant
neighbors, then restore at most six opening views of feature I. JPEG segment
assembly needs integration before its first use; issue export remains pending.

### Logical-line export · 비트 패턴 · printed pages 116–117

Run `python3 tools/export_november_1984_bit_pattern.py` to generate
`work/logical-lines/1984-11/0014/bit-pattern.bas`. The exporter uses the
archived batch-02 listing review. Its region and regional row fields locate
both sides of every boundary in panels code-a, code-b and code-c.

The 79 physical rows yield 41 numbered statements, with 38 zero-character
joins and 40 retained statement boundaries. Line 1090 continues directly
from the final asterisk on page 116 to the digit 2 on page 117. A comparison
against all three reviewed panel text files reproduced every exported character,
including the quoted spaces on line 1370 and the unclear mark recorded in
the comment on line 1220. Export SHA-256 is
`9e1d60cdcdd1ec33addf1312bdb8414ac5cce79af08e2c063016fe18dc4cc1c1`.
November reader clipboard verification and the remaining listing inventory are pending.

### November 1984 selected code-block inventory

The [inventory](../../metadata/catalog/scan-restoration/1984-11/code-block-inventory.json)
indexes 103 native code blocks across 25 of the 34 selected articles. Each block
has ordered region IDs and page-image references. All 34 article inputs matched
their selected descriptor hashes, and all 25 native listing downloads matched
their recorded lengths and SHA-256 hashes. The other nine articles have no
native code block or listing download. The 103 blocks are candidates for
listing-level review. Some blocks contain several examples and others may
continue across blocks. Embedded examples in prose still need screening.

The volunteer reader build now projects 비트 패턴 from the selected native
article. The recipe records the exact text on both sides of each of the 38
joins. At a 320-pixel viewport, Chromium Ctrl+C, the rendered code block and
the download payload all matched the independently generated 41-line BASIC file.

### 기초 테크닉 코너 · November 1984 · six BASIC examples

The three original examples and their three SPC-1000 adaptations now export
separately. Their 58 numbered statements use the archived physical-row links.
Six joins reconstruct the split quotations and control statements. The original
listing 1 drops four columns of continuation indentation at each join. Its
SPC-1000 counterpart retains the space before the zero in COLOR 0. Listing 2
omits two rows explicitly indexed as visual blanks. Both quotation attribution
markers remain in the output. All six reader projection strings matched the
corresponding BASIC exports. Browser clipboard and runtime checks remain open
for these examples.

### 애플 포트란 · November 1984 · pages 118–121

Seven forms and examples export as separate text excerpts. Their printed
ellipses remain visible. The SINCO compiler printout spans three blocks and
has two exports. The transcript preserves the banner, indices and offsets.
The fixed-form source places statement labels in columns 1–5 and the printed
continuation A in column 6 on compiler row 18. The newline after row 17 is
therefore Keep. Every statement body matched its compiler field across all
33 rows. The unresolved blanks in FORMAT remain marked. The reader projection
built successfully. Clipboard and compilation were not checked in this pass.

### 디버깅 룸 · November 1984 · page 225

The five 인베이더-84 errata and the U보트를 격침하라 erratum each have separate
old and replacement BASIC exports. Six joins recover the indexed line readings.
The old 1940 retains the space before SUB and the replacement joins GO to SUB.
All twelve files and reader projection strings matched their archived logical
readings exactly. The original O/0 qualification and printed quotation marks
are retained. Browser clipboard checks are pending for these variants.

### November 1984 · archived logical-row replay

37 additional exports reproduce 4,314 archived logical rows, including 844
joins. For each group the exporter checks the ordered physical row IDs,
the exact byte slices of the native listing download, the complete reader
block text, and every recorded logical reading. The retained regions and
byte offsets identify both sides of each join. This covers BASIC programs
as well as monitor, assembly and hexadecimal examples. All 65 November
export files now match their reader projection strings. Additional listing
groups, embedded examples and browser clipboard checks remain open.

### November 1984 · 아기펭귄 data tables and 메아리 Hangul sort

Both 아기펭귄 hex tables keep one row per printed address. Decoding each
row verified contiguous coverage from 554A through 5615 and ED00 through
EEEF, including the four-byte final shape row. The Hangul sort in 메아리
uses 20 joins across 119 physical rows. Each join consumes one column of
continuation indentation and uses the separator recorded for that boundary.
All 99 exported statements matched the archived logical readings, including
the split value 12 in DATA line 2040.

### SPC-CLOCK · November 1984 · Z80 assembler listing

The 305-row compiler-style printout and its 288 numbered assembly source
rows now have separate exports. Seventeen rows carry additional object bytes
for the preceding source row. Each was checked for an empty source field.
All label, opcode, operand and comment fields matched the printout, including
the spaces inside quoted DEFM operands. The reader projection matched both
downloads. Assembly and clipboard verification were not run in this pass.

### November 1984 Apple machine-language feature · short examples

Eight exports cover the two short graphics BASIC examples and six monitor
examples. Line 30 of the triangle program retains both coordinate pairs after
the first point on one HPLOT line. Three joins restore the Korean annotations
on monitor commands. The printed 44 in the fill loop, monitor prompts, return
marks and the three omission dots in the shifted-data example remain visible.
All eight reader projection strings matched the export files. The longer
numbered listings and the annotated carry example still require review.

### November Apple machine-language feature · Listing 3

The BASIC bird drawing now exports as 18 numbered statements. The 27 joins
remove the recorded continuation indents. Two indexed visual blanks fall
between statements. In line 100 the split O/F reads OF, while O/FF in line
140 reads OFF. The DATA row preserves all 36 values, including the wrapped
71 and 69 and the final 255,255. All line numbers, the DATA sequence, both
offset spellings and agreement with the reader projection were checked.

### Apple machine-language feature · November assembly Listings 1, 2 and 4–8

The seven assembler printouts carry 387 sequentially numbered source rows.
Each now has a source export and a companion printout. Fourteen report
headers and 20 object-byte continuation rows appear only in the printouts.
All source labels, opcodes, operands and comments matched their printed
fields. Every file matched its reader projection. Assembly and clipboard
verification were not run for these exports.

### November Apple machine-language feature · annotated carry example, page 24

Visual comparison with region b-p024-carry-example confirms four annotation
joins across the first six instructions. The repeated SKIP LDA (SHPL,X)
appears a second time in print. Below it, vertical omission marks sit in two
instruction columns while the Korean annotation continues in a third. The
last four rows are exported together as a diagram, preserving that alignment.
Both text exports matched the reader projection. All 17 native code blocks
of the feature now have a reader disposition.

### November machine-music feature · six native code blocks

Eleven exports cover the BASIC demo, five assembly sources and their five
printouts. All eight BASIC statements matched the indexed logical readings
after eleven joins. Source extraction preserved 1,111 assembly rows,
including the numbered blank in the speaker routine. The two timing tables
retain both cycle columns and the Korean loop annotations in their printouts.
The two organ programs contain 503 and 421 source rows. All source fields
were compared with the printouts and all eleven files matched the reader
projection. Assembly, runtime and clipboard checks were not run in this pass.

### 리스즈트 · November 1984 · MAKE LISZT and LISZTER, pages 145–153

The author explains that LISZT omits colons and LET, separates remarks and
indents loops. LISZTER itself was printed in that format. Both downloads
therefore preserve the formatted statements as text. Original executable
separators, remark tokens and control bytes remain uncertain. The 17
numbered MAKE LISZT groups cover 30 physical rows. The 170 LISZTER groups
cover 613 rows across 16 blocks, including ten bracketed continuations.
The ordered row IDs, archived group texts, downloads and reader projection
agreed throughout. The original rows remain linked to their scan regions.

### November 1984 · volunteer reader clipboard verification

The rebuilt volunteer reader exposes 108 logical-text and companion downloads
across 25 articles. Their source anchors cover all 103 native code blocks.
At a 320-pixel viewport, Chromium selected each complete code element and
copied it with Ctrl+C. All 108 clipboard strings, rendered texts and decoded
download payloads matched the corresponding UTF-8 export files. This check
covers the native code-block inventory. Examples embedded in prose and
other page regions still need screening.

### November 1984 prose screen · music, sound keyboard and Q&A

Eleven additional text exports recover displayed examples from prose blocks.
On page 47 the organ save command wraps between 8H and 9000. The join keeps
the transcription's 8H prefix and quotation marks. Six sound-keyboard
examples retain the printed prompt, return and omission marks where present.
The SPC-1000 question and answer keep CALL 0 and CALL 0000 as separate
readings. All eleven files matched the reader projection. Their clipboard
checks and screening of further embedded examples are pending.

### November Q&A · GraFORTH, Lode Runner, Apple Pascal and MSX

Eighteen additional exports distinguish displayed commands from their screen
responses. The GraFORTH catalog keeps 41 rows and the menu keeps all 18,
including its aligned columns. The two demonstration prompts retain their
different printed spellings. The Pascal example preserves the displayed
input SYSTEM WRK TEXT even though the following prose spells it with dots.
All 20 Q&A exports matched their reader projection. Browser checks for the
new embedded examples are pending.

### 텍스트 화일이란? · November 1984 · command formats on pages 187–192

Sixteen command-format exports cover sequential and random access. The read
and write alternatives are separate. Five joins restore parameter strings
split after a comma, including R3, B13 and B0. The printed FILEANAME and
FILENAMQ spellings remain. Two companion exports show the same sample record
with blocked and delimited fields. All 19 exports for this article, including
the previously restored menu program, matched their reader projection.

### November 1984 · clipboard check after embedded-example additions

The rebuilt volunteer reader passed the 320-pixel Chromium Ctrl+C check for
all 155 current exports across 26 articles. Each rendered code block, decoded
download payload and clipboard string matched its UTF-8 file. This includes
all 47 additions since the earlier browser pass, including the prose-anchored
Q&A and text-file examples. Further embedded-region screening remains open.

### 비지캘크 한계의 극복 · November 1984 · pages 181–184

Seven command sequences preserve the keystrokes for DIF save/load, formula
entry and block transfer. List bullets are removed from command starts.
Return-key marks and Korean annotations remain. Thirteen companion figures
preserve the input data, worksheet formulas and screen results row for row,
including the fifteen addition formulas and fifteen subtraction formulas.
All 20 exports matched their reader projections. The figure exports were
also checked against every row of the original native transcription.

### 애플 포트란 · November 1984 · compiler and program output, pages 119–121

Seven companion downloads preserve the two argument mappings, three symbol
tables, compiler diagnostic and numeric output. The printed diagnostic
reports 33 lines and zero errors. It belongs to the historical compiler run.
The numeric table preserves the printed precision and tabs between columns.
All seven files matched their complete archived blocks, including the final
newlines and uncertainty markers, and matched their reader text.

### ISAM · November 1984 · page 176

Figure 1 is a worked record lookup. The text download keeps the four memory
index entries and four disk records on separate rows, followed by the sample
program input and the description of the returned record. Each index number
and name matched its corresponding disk record. All 19 rows matched the
archived figure transcription and the reader projection. The adjacent numbered
operation steps describe the algorithm in prose.

### Logical listing clipboard verification · 1984-11

At a 320-pixel viewport, Chromium opened all 27 articles with configured
logical listings and copied each of their 183 exports using keyboard selection
and Ctrl+C. The clipboard text matched the displayed code, the decoded download
matched the display, and its UTF-8 digest matched the local export in every case.
