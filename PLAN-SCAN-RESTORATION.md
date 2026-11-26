# Restore articles from the donated scans

Created 2026-11-14. This is the next campaign after [scan cleanup](PLAN-SCANS.md).
R00–R61 are complete. The November restoration campaign is complete within its
documented native-structure, source-accounting and reproducibility scope.
All **40 canonical identities** now have evidenced outcomes: **34 complete
article packages, no partial articles, six non-owning headings and no
unclassified identities**. The latest is **광고색인**, the lower index on actual
**240**: 25 advertiser rows, 50 cells, 28 printed references and an original tree.
The four original cover faces now form a separate checked native cover set.
Complete source accounting records 205 selected article-source images, four
covers and 37 visually classified other scans, with **no pending dispositions**.
The other scans retain advertisements, contents/credits/colophon, notices,
non-owning section dividers and intact wide forms; this is not a claim of full
transcription of every printed region. **R61** qualifies whole-issue native
export/standalone checking: all 34 selected articles freshly reproduce **6,237
native files**, and two independent issue exports reproduce **6,306 files**.
The full completion audit and **275 fresh tests** pass. Preserve the original
161 gap/limitation notes in 18 articles; complete does not mean local unknowns
are resolved. See the [reproduction handoff](docs/SCAN-RESTORATION-1984-11.md).
The reading room was a one-time human visual sanity check. Do not change its
implementation or schedule further reader work during restoration.

**March 1984 whole-issue scan restoration is complete at M83.** All **44 canonical
identities** have accepted outcomes: **38 complete JPEG-backed articles and six
non-owning headings**, with no partial articles or pending identities. All **273
supplied scans** have dispositions: 239 article-source images, four covers and
30 other retained scans. All 38 articles freshly reproduce **7,878 native files**;
two independent whole-issue builds reproduce **7,940 files** exactly. The completion
audit, standalone check, 32 damaged actual accounting cases and **318 fresh tests**
pass. Preserve all 318 original article gap/limitation notes and source-local
qualifications. See the [whole-issue handoff](docs/SCAN-RESTORATION-1984-03-WHOLE.md).
When an article can only be restored in part, preserve the available material,
record the affected pages and the reason for the gap, mark the article partial
and continue with the next article. A documented partial counts as an outcome
when closing the volume’s restoration pass.

The December 1983 restoration pass is complete. Its export includes 50 readable articles, one partial article,
five directory headings and four covers. The partial reading is article 0028 on
pages 120–121. The source ledger accounts for all 236 scans, including shared
page 232 and the separately supplied payment slips. Two builds reproduced all
5,620 files. The [December issue record](metadata/catalog/scan-restoration/1983-12-whole-issue.json)
pins the selection, recipe and verification receipt.

To reproduce the issue, materialize its components under `work/`, build into a
fresh output directory, then verify that directory independently.

```sh
export PYTHONPATH=.:src
python3 -m tools.pdf_restore.page_issue archive/scans/1983-12/packages/issue-r18/selection.json
python3 -m tools.pdf_restore.image_issue --recipe archive/scans/1983-12/packages/issue-r18/recipe.json \
  --output work/scan-restoration/1983-12-whole/fresh-issue
python3 -m tools.pdf_restore.image_issue --check --output work/scan-restoration/1983-12-whole/fresh-issue
```

Use the cleaned issue JPEGs as the single reference set. Preserve new maps,
readings, observations and crop recipes in `archive/scans/1983-12/restoration/whole-issue/`.
The compact article manifests are in `archive/scans/1983-12/packages/whole-issue/`.
Materialize new article exports and crops under `work/` with the shared page
store command, for example

```sh
env PYTHONPATH=.:src python3 -m tools.pdf_restore.page_store build \
  archive/scans/1983-12/restoration/whole-issue/articles/0001 \
  work/scan-restoration/1983-12-whole/fresh/0001
```

For a checked page-store article, rebuild from the compact manifest to verify
every archived input, including supplemental diagram labels and table readings.
The command compares the finished native manifest before publishing the export.

```sh
env PYTHONPATH=.:src python3 -m tools.pdf_restore.page_store rebuild \
  archive/scans/1983-12/packages/whole-issue/0004.json \
  work/scan-restoration/1983-12-whole/verified/0004
```

A separate
[storage pilot](docs/progress/archive-storage-pilots.md#second-trial-results) reproduced native
packages for 편집자 노트 and 광고 색인. Both passed the production checker from a
separate local copy of the compact store. The issue selection reuses their maps,
OCR and source-compared readings.

The owner clarified that
the requested scope is the whole March issue, not the M01–M04 supplement-only
campaign. Those checkpoints preserve useful work on actual 250–251, a mixed
PDF/JPEG article revision and four original cover faces. Their 7,016-file export
reused the other 37 PDF article packages; it does not establish restoration of
the whole donated-scan issue. At that checkpoint, 262 page images still required
source-backed review and disposition. Every eligible article requires
JPEG-backed content, structure, continuity and reproduction evidence before
whole-issue closeout. Preserve the
[supplement handoff](docs/SCAN-RESTORATION-1984-03.md) as historical evidence.
M05 starts the whole-issue queue and completes the editorial. M06 restores the
feature's opening on actual 14–19 as a checked native segment. M07 adds actual
20–25: 146 exact files, 435 physical code rows, seven typed tables, the
512-slot source glyph grid and two native flow graphs. M08 adds actual 26–31:
162 exact files, 500 physical code rows, 196 typed table cells, 84 component
slots and four native flow graphs. M09 completes source coverage on actual
32–37: 122 exact files, 899 physical code/session rows, 12,288 dump byte fields,
the native command table and all four bibliography entries. M10 completes the
whole-feature assembly: 598 exact native files, including all 589 original
segment files, 150 exact source crops and 282 fresh passing restoration tests.
Its explicit source-scoped native indexes preserve every original record,
typed reference and byte range; the two split-word joins are source-compared.
M11 restores the opening of 추리력 테스트 게임 on actual40–45: 91 exact native
files, four independent source versions, 391 physical BASIC rows, 66 table cells
and the complete source flowchart. M12 adds the final Apple listing on actual46:
17 exact native files, 144 physical rows and 110 numbered statements. It also
classifies heading39 as non-owning, retaining eleven child entries and the
original printed navigation references in six reproducible files. M13 completes
the reasoning-game article on 40–46: 117 exact native files, all 108 original
segment files retained, four independent source programs and an explicit Apple
1390/1400 continuation. All 24 source crops, every native source value and 286 fresh
restoration tests pass. M14 completes 모래시계 on 47–50: 78 exact native files,
five independent source listings, 376 physical rows / 372 numbered units and
the original illustration. All 18 source crops pass separate pixel checks.
M15 completes 기초 공작실 게임패들의 제작 on 51–53: 100 exact native files,
all eight captioned drawings, 102 drawing labels, 16 socket-pin rows, two circuit
panels and 12 source dimensions. All 29 original-master crops and the separate
source/native audit pass. M16 completes 맛있는 사과가 들어 있어요 on 54–55:
50 exact native files, all 80 source BASIC units, seven variable definitions,
five source range descriptions and the original photograph. All 11 source crops
and the separate native audit pass. M17 completes canonical 올 인원 (printed 홀 인 원)
on 56–60: 75 exact native files, 360 physical code rows / 113 numbered units,
109 table cells, twelve paragraphs and both original figures. All 18 source crops
and the separate native audit pass; the printed 1770 range endpoint remains
explicitly unresolved. M18 completes 팽이 놀이 on 61–63: 50 exact native files,
117 physical rows / 116 numbered units, four source rule definitions, eight CHR$
constructors, nine composite strings and the original screen. All 11 original
source crops and the separate native audit pass. M19 completes 사냥게임 on 64–69:
189 exact native files, the complete 189-row main listing, four independent examples,
267 DATA values, two tables, mixed annotated explanations and both original figures.
Its native flowchart retains sixteen nodes, nineteen routes and 39 labels.
All 45 original-master crops and the separate native audit pass. M20 completes
received 영어 단어 퍼즐 게임 on 70–73: 55 exact native files, 133 source BASIC units,
76 table cells, all 289 photographed screen-grid cells and five outlined word runs.
All thirteen source crops and the separate native audit pass. M21 completes
매직 스퀘어 on 74–76: 54 exact native files, 182 physical BASIC rows / 86 numbered
units, eight signed DATA fields, fifteen drawing routines / 63 commands and the
original sixteen-cell screen. Four screen glyph identities remain unresolved.
All twelve original-master crops and the separate native audit pass. M22 completes
당신도 암산왕 on 77–78: 62 exact native files, 64 physical BASIC rows / 63 numbered
units, five variable definitions, nine routine ranges and the original photograph.
All fourteen source crops and the separate native audit pass. M23 completes
received 불꽃 놀이 on 79: 31 exact native files, 33 physical BASIC rows / 21 numbered
units, five HPLOT commands, two original photographs and two source pen marks.
All seven source crops and the separate native audit pass. M24 classifies
교육입문 on 81 as a non-owning divider: six exact native files, seven navigation
rows and three original crops, with the separate BASIC article opening on 82.
M25 completes 베이직 강좌 on 82–87: 158 exact native files, the complete converter
and seventeen independent inline examples, 107 physical code rows, 118 table cells,
249 diagram cells and all five original figures. All 41 original-master crops and
the separate source/native audit pass. Printed errors and local qualifications
remain explicit. M26 completes 소프트웨어 복사 방지 기술 on 88–91: 158 exact
native files, 21 ordered diagram fields, 57 labels including twelve marker tokens,
106 printed bit positions, five monitor commands and all six original figures.
All 42 original-master crops and the separate source/native audit pass. M27
restores 컴퓨터와 수 on 92–97 as a partial native opening: 248 exact files,
68 table cells, sixteen division rows, twenty grouped-conversion alignments,
seventeen arithmetic examples and all 24 original figures. All 78 original-master
crops and the separate source/native audit pass. M28 restores final 98–99 in
88 exact native files: twelve original figures, twenty arithmetic phases,
58 numeric rows, sixteen signed-decimal table cells and the closing star.
All 29 original-master crops and the separate source/native audit pass. M29
completes the 92–99 article assembly: 344 exact files retain all 336 original
segment files, 3,759 native index records and the explicit 97/98 sentence join.
The original intervening illustration and overprinted text remain intact.
All 107 master crops, 71 OCR bindings and 291 fresh restoration tests pass;
the opt-in observation contract preserves literal arithmetic and typed source
references without changing historical modes. The whole issue
remains active: seventeen complete articles, no partial articles, 21 pending article
candidates, two completed headings and four pending headings. There are 164 source
images still awaiting full-page disposition. M30 restores the bounded opening
100–105 of 마이크로 컴퓨터 시스템 입문 in 199 exact native files; the complete
source extent is 100–108, followed by the separate tape article on 109. All 44
mapped OCR tasks, 59 original-master crops and 1,779 native observations pass.
The opening retains thirteen tables/302 physical cells, 371 fields, 103 labels,
285 paths, 32 drawing bit positions and five embedded assembly examples. The
single Figure 6 caption owns all three original components. Source comparison
corrects the draft's operation-cell spans without changing its printed lines;
the standalone DAA instruction has its own exact range. All 36 damaged-data
checks reject, and the unchanged 291-test baseline remains qualified. Continue
with M31, final 106–108 and the explicit so-/urce continuation, then assemble and
validate the complete article before continuing the whole issue. See
[the accepted opening](metadata/catalog/scan-restoration/1984-03-systems-opening.json).
M31 completes final 106–108 in 155 exact native files. All 35 text contexts,
six original figures, 29 listing rows and 146 listing fields have enlarged
source comparison. Eight native structures retain 176 fields, twelve labels,
55 paths, all six captions, four references and the closing star. All 41
master crops, 35 OCR bindings, 934 native records and 26 damaged-data checks
pass; the unchanged 291-test baseline remains qualified. Initial exports and
the correction that adds the exact `STORE : DS 20H` directive occurrence are
preserved. At that checkpoint the complete 100–108 article still required M32
assembly and independent validation. See
[the accepted ending](metadata/catalog/scan-restoration/1984-03-systems-ending.json).
M32 now completes the whole 100–108 article in 363 exact files, retaining all
354 original segment files and 2,713 native index records. The enlarged
105/106 source comparison verifies the no-space so-/urce join; the original
intervening Figure 9 and caption remain intact. All 100 master crops, 79 OCR
bindings, 12,889 typed references, 3,631 source/active byte spans and 46
damaged-data checks pass. All 34 local source qualifications remain explicit.
The unchanged 291-test baseline remains qualified. Continue M33 with
자동실행 테이프의 전모, candidate actual 109–112, and the remaining whole-issue
queue. See [the complete systems article](metadata/catalog/scan-restoration/1984-03-systems.json).
M33 completes **자동실행 테이프의 전모**, verified actual **109–112**, in
**280 exact native files**. All 53 prose/title/caption contexts, thirteen
independent code/display contexts and seven original figure groups have enlarged
source comparison. Native observations retain all 85 table slots, 515 code
fields, sixteen inline placeholder boxes, original legends/return marks, five
captions, three source joins and the closing star. Two independent builds,
73 original-master crops, 66 OCR bindings, 2,147 native records and thirty
damaged-data checks pass. All 24 local source qualifications remain explicit;
no instruction execution or encoded-byte reconstruction is claimed. M33 freezes
795 evidence files and leaves shared implementation unchanged. Whole March
remains active: **eighteen complete articles, twenty pending article candidates,
two completed headings, four pending headings and 160 pending full-page
dispositions**. Following 113 is visually located as the separate **자료 구조**
opening; its native restoration remains pending. Continue M34 with its candidate
113–117 extent and the remaining whole issue. See
[the complete tape result](metadata/catalog/scan-restoration/1984-03-tape.json).
M34 completes **자료 구조**, verified actual **113–117**, in **169 exact native
files**. All 39 text contexts and four original figures have enlarged source
comparison. Its native flowchart retains thirteen nodes, sixteen routes and ten
branch labels; six independent listings retain 137 physical rows, 136 logical
source units and 796 lexical fields. Twenty-five formula occurrences, six source
lists/32 items, six references and the closing star remain explicit. Both builds,
43 original-master crops, 39 OCR bindings, 1,883 native records and 29 damaged-data
checks pass. All 26 local qualifications remain; shared implementation is
unchanged. M34 freezes 494 evidence files. Whole March remains active with
**nineteen complete articles, nineteen pending article candidates, two completed
headings, four pending headings and 155 pending full-page dispositions**.
See [the complete data-structure result](metadata/catalog/scan-restoration/1984-03-data.json).
M35 completes canonical **기계어 강좌**, printed **Z80 기계어 강좌**, verified
actual **118–123**, in **163 exact native files**. All **37 text contexts and six
original figures** have enlarged JPEG comparison. Ten native structures retain
336 fields, 112 rows, 306 cells and 152 original ink paths, including all forty
pinout slots, forty pin-usage connections, 22 register cells and six CPU boxes.
Five independent source contexts retain **25 physical code rows, 24 logical
units, 213 lexical fields and 124 code-column slots**. Twelve prose joins, eight
source lists/38 items, four captions and the closing star remain explicit.
Both builds, 43 master crops, 37 initial OCR bindings, 2,033 native records and
35 damaged-data checks pass. One targeted retry and all 33 local source
qualifications remain preserved; shared implementation is unchanged. M35 freezes
524 evidence files. Whole March remains active with **twenty complete articles,
eighteen pending article candidates, two completed headings, four pending
headings and 149 pending full-page dispositions** across all 273 scans.
See [the complete Z80 result](metadata/catalog/scan-restoration/1984-03-z80.json).
M36 completes canonical **비지니스** as the non-owning divider on actual **133**:
**six exact classification files, three original-master crops and six navigation
rows**. Both independent builds, the separate pixel/source audit and all
28 damaged-data checks pass. The diagonal **비지니스**, navigation **비즈니스**
and raised mark in `Visicalc'의 활용` retain their source-specific readings.
Neighbor 132 is a separate contest announcement without a visible printed folio;
134 opens **심층적 회귀분석**, whose native restoration remains pending.
M36 freezes 37 evidence files and leaves shared implementation unchanged.
Whole March remains active with **twenty complete articles, eighteen pending
article candidates, three completed headings, three pending headings and
146 pending full-page dispositions** across all **273 scans**. Continue **M37**
with **심층적 회귀분석**, candidate actual **134–154**, verifying its full extent
and neighbors before restoring bounded segments. Then continue every remaining
article, heading and source disposition before final issue export/audit. See
[the business heading result](metadata/catalog/scan-restoration/1984-03-business-heading.json).
M37 now completes the **134–139 opening** of **심층적 회귀분석** in **263 exact
native files**. Original full pages **133–155** verify the complete **134–154**
extent and separate neighbors. All 63 initial recognitions and 65 exported crops
pass source checks. The opening retains **37 structures, 530 source fields,
383 table/display cells, 101 physical code/output rows, 94 logical units,
57 DATA values with six explicit split-number joins, 54 formula/cell occurrences
and 42 list items**. Independent source/export audit, both builds and all
**38 damaged-data checks** pass. Source blanks, damaged digits, literal formula
variants, independent DATA/output differences and unresolved artwork lettering
remain explicit. M37 freezes **838 evidence files**, with shared implementation
unchanged. Whole March remains active with **twenty complete articles, one
partial article, seventeen pending article candidates, three completed headings,
three pending headings and 125 pending full-page dispositions** across all
**273 scans**. Located deferred pages are classified for extent only; their native
restoration is still required. Continue **M38** with actual **140–145**, then
146–151 and 152–154, followed by complete 134–154 assembly/audit and every remaining
March task. See [the accepted opening](metadata/catalog/scan-restoration/1984-03-regression-opening.json).
**M38 completes the bounded native middle on actual 140–145** in **253 exact
files**. Both independent builds, all **67 original-master crops**, 59 initial
recognition bindings and **36 damaged-data checks** pass. The segment retains
**109 structures, 843 fields, 460 cells including eight blanks, 149 original
paths, 170 physical output/DATA rows, 169 logical units, 63 formula contexts,
31 DATA values and the explicit 11/5→115 join**. Eight prose joins and six plot
caption associations have exact source ranges. The six scatterplots retain
91 visible mark groups; no missing observation is inferred. Both targeted table
retries, numerical disagreements, formula omissions and source qualifications
remain preserved. Accepted whole-issue totals remain **20 complete articles,
one partial article, 17 pending articles, three completed headings, three pending
headings and 125 pending full-page dispositions** across **273 scans**.
The program segment on 146–151 is now accepted. Continue **M40 on 152–154**,
the complete 134–154 assembly/audit and every remaining March task. See the
[accepted middle](metadata/catalog/scan-restoration/1984-03-regression-middle.json).
**M39 passes on actual 146–151** with **100 exact files** from two independent
exports, **25 original-master crops, 22 OCR bindings and 37 damaged-data
rejections**. Native content retains **558 physical rows, 330 statement units,
113 DATA values, two DATA digit joins, 39 variable definitions, 19 program ranges
and 19 displayed mathematical contexts**. The damaged `:065` label remains
uncertified. All **71 structures, 735 fields and 120 original paths** are reviewed;
both flowcharts preserve **50 nodes and 54 printed routes**. Fifty-one explicit
split tokens are selected, while 28 ordinary physical boundaries remain unjoined.
Original gaps, the literal `6000` target and every source qualification remain
preserved. M39 freezes **489 evidence files**. Shared implementation is unchanged.
Accepted article source now covers **134–151**; **152–154 and complete article
assembly are still required**. Whole-issue counters remain **20 complete articles,
one partial article, 17 pending articles, three complete headings, three pending
headings and 125 pending full-page dispositions** across **273 scans**. See
[the accepted program segment](metadata/catalog/scan-restoration/1984-03-regression-program.json).
**M40 passes on actual 152–154** with **39 exact files** from two independent
exports, **nine original-master crops, seven OCR bindings and 34 damaged-data
rejections**. All seven text contexts and both original drawing parts have
source comparison. Native content retains **427 physical rows, 298 numbered
statements, five blank rows, 29 DATA values and twenty printed rules**. Statements
**12125 across columns** and **15040 across pages** each retain one source identity.
All **nine structures, 432 fields and 105 original paths** are reviewed. Seventeen
explicit split tokens and twenty unjoined boundaries preserve the source reading.
The `R6` and `S6` glyph qualifications, missing operators, original punctuation,
unequal rule lengths and final **19420** remain explicit. M40 freezes **281
evidence files**; shared implementation is unchanged. All **134–154** source
segments are now accepted, but the article remains partial until **M41 complete
article assembly and independent audit**. Whole-issue counters remain unchanged.
Then continue **Visicalc의 활용**, opening on 155, and every remaining March task.
See [the accepted ending](metadata/catalog/scan-restoration/1984-03-regression-ending.json).
**M41 completes the whole 심층적 회귀분석 article, actual 134–154**, in **664
exact files**, retaining all **655 original segment files**. All four native
segments freshly reproduce, and two whole-article exports match. The independent
audit checks **166 original-master crops, 151 OCR bindings, 18,664 native records,
81,108 typed references and 62,297 byte spans**; **47 damaged-data cases reject**.
The explicit observed main program retains **964 physical rows / 613 logical
units**, including the uncertified `:065` label and the reviewed 4215/4220
boundary. Both DATA drawings and their label remain in article order. All **175
source qualifications**, independent examples and original listing downloads
stay intact. The opt-in assembly addition passes **297 fresh regressions**;
all **38 earlier selected native packages** and **2,623 frozen predecessor files**
remain exact. M41 freezes **56 evidence files**. Whole March remains active with
**21 complete articles, no partial articles, 17 pending articles, three complete
headings, three pending headings and 125 pending full-page dispositions** across
**273 scans**. Continue **M42 with Visicalc의 활용**, opening on 155; verify its
full source extent before bounded mapping, then complete every remaining March
task and the whole-issue export/audit. See
[the complete regression article](metadata/catalog/scan-restoration/1984-03-regression.json).
**M42 accepts the Visicalc의 활용 opening, actual 155–160, in 291 exact files.**
The complete source extent is **155–164**; the sideways command graph on 164
belongs to this article, and 165 starts the next article. All **65 text readings**,
**23 original figures** and **36 native contexts** are source-compared. Native
structures retain **960 fields, 617 cells including 226 blank contexts, 76 paths,
27 menu options and 734 exact field occurrences**. All seven regional joins,
eighteen caption associations and nineteen separate searchable panel owners
remain explicit. Both exports, **88 pixel-exact master crops**, 65 recognition
bindings and **33 damaged-data rejections** pass. Source totals, split titles,
spelling and qualified glyphs remain literal. The unchanged implementation
retains its qualified **297-test baseline**. M42 freezes **1,109 evidence files**.
Whole March remains active with **21 complete articles, one partial article,
16 pending articles, three complete headings, three pending headings and
120 pending full-page dispositions** across **273 scans**. Continue **M43 with
actual 161–164**, including the command graph, then assemble/audit the complete
Visicalc article and finish every remaining March task and whole-issue
export/audit. See [the accepted opening](metadata/catalog/scan-restoration/1984-03-visicalc-opening.json).
**M43 completes the native ending on 161–164 in 265 exact files.** All 61 text
owners, eight original figures and 19 native contexts have enlarged JPEG
comparison, including every chart cluster, refinement and final shared leader.
Four independent worksheets retain **44 rows / 132 displayed spans and 45 blanks**.
The selected native structures retain **583 fields, 215 paths, 96 menu options
and 537 exact field occurrences**. The chart's **62 menu/route associations** and
printed cross-reference preserve actual source branches without inferring
execution. Both exports, **69 pixel-exact crops, 61 OCR bindings, 3,298 native
records, 14,610 typed references and 34 damaged-data checks** pass. All 48 local
qualifications remain explicit. Initial outcomes, nine bounded crop replacements
and one sparse-prompt retry are retained. The unchanged implementation retains
its qualified 297-test baseline. M43 freezes **1,043 evidence files**.
Whole March remains active with **21 complete articles, one partial article,
16 pending articles, three complete headings, three pending headings and
116 pending full-page dispositions across 273 scans**. Both Visicalc segments now
cover 155–164; continue **M44 whole-article assembly and independent audit**, then
every remaining March task and reproducible issue export/audit. See
[the accepted ending](metadata/catalog/scan-restoration/1984-03-visicalc-ending.json).
**M44 completes the full Visicalc article on 155–164 in 564 exact files**, retaining
all **556 original segment files**. Full-page and enlarged boundary comparison
preserves the promised Figure 15 output, references back to Figures 12/14 and
the integral command chart, with no invented cross-segment prose join. Both
exports and the independent audit pass: **157 original-master crops, 126 OCR
bindings, 7,887 native records, 38,518 typed references, 14,096 source/active byte
spans and 44 damaged-data rejections**. All **96 source qualifications** remain
explicit. Shared implementation and its qualified 297-test baseline are unchanged;
M44 freezes **35 evidence files**. Whole March remains active with **22 complete
articles, no partial articles, 16 pending articles, three complete headings,
three pending headings and 116 pending full-page dispositions across 273 scans**.
Continue **M45 with 서북 편란법**, located opening 165, verifying candidate
165–173 and its neighbors before bounded native restoration. Then complete every
remaining March task and reproducible issue export/audit. See
[the complete Visicalc result](metadata/catalog/scan-restoration/1984-03-visicalc.json).
**M45 accepts the native opening 165–170 of 서북 편란법 in 199 exact files.**
Both independent exports, 55 original-master crops, 45 OCR bindings and all
39 damaged-data checks pass. Native content retains 176 cells, 301 fields,
155 paths, the 36-shape/39-route flowchart and all 69 physical program rows /
603 lexical fields. Six source-compared narrative joins, nine variable entries,
18 independent range descriptions, sixteen assignments/cost expressions, eight
captions and the prose closing star have explicit bindings. The complete audit
passes 2,932 records, 14,694 typed references and 6,519 byte spans. All 43 source
qualifications and eleven opaque drawing runs remain; original bytes and
execution are uncertified. M45 freezes 643 evidence files without changing shared
implementation or its qualified 297-test baseline. Whole March remains active:
**22 complete articles, one partial article, 15 pending articles, three complete
headings, three pending headings and 106 pending full-page dispositions across
273 scans**. The three deferred program pages and separate opening on 174 are
classified for location/extent only; their native restoration remains pending.
M46 now accepts **final 171–173 in 21 exact native files**: all 206 physical
program rows, 187 numbered units, nineteen physical wraps, fifteen DATA values,
2,667 lexical fields, 56 printed target occurrences and 21 assignment/cost
contexts. Both independent exports, three pixel-exact original crops, three
initial OCR bindings and all 23 damaged-data checks pass. All 27 source
qualifications remain, including the READ punctuation alternative and original
printed errors. M46 freezes 129 evidence files without changing shared code.
**M47 completes the whole 165–173 article in 229 exact native files**, retaining
all 220 original segment files and 6,529 native records. Both independent whole
exports, both fresh segment rebuilds, all 58 original-master crops and 48 OCR
bindings pass. The complete observed program retains 275 physical rows, 256
numbered units, nineteen wraps, eleven opaque drawing runs and the explicit
10680/10690 boundary with its intervening original grid. All 70 qualifications
remain. All 55 damaged cases and 300 fresh regressions pass. An explicit indexed
row layout validates the preserved source records without adding duplicate
fields to immutable segments; historical contracts and exports still pass.
M47 freezes 39 evidence files. Whole-March totals are now **23 complete articles,
no partial articles, 15 pending articles, three completed headings, three pending
headings and 106 pending dispositions across all 273 scans**. Continue **M48 with
데이터 베이스 패키지**, located opening 174, verifying candidate 174–177 and its
neighbors before native restoration. Then complete every remaining March task
and reproducible issue export/audit. See
[the complete article](metadata/catalog/scan-restoration/1984-03-northwest.json),
[the accepted ending](metadata/catalog/scan-restoration/1984-03-northwest-ending.json) and
[the accepted opening](metadata/catalog/scan-restoration/1984-03-northwest-opening.json).
March remains the current issue.
**M48 completes the database article, verified actual 174–177, in 115 exact
native files.** Both independent exports, all 31 original-master crops, 25
initial OCR bindings and 49 damaged-data checks pass. The source-compared native
records retain six figures, seven contexts, 186 cells including 23 blanks,
236 fields, thirteen original ink paths, 29 display rows and seven narrative
joins. All eleven response stars, five control-key definitions, five operators
and both independent printed query outputs remain explicit. All 48 source and
native qualifications remain; no original encoding, execution or arithmetic is
certified. M48 freezes 2,255 evidence files, including the preserved unrelated
invocation and verified recovery. Shared implementation is unchanged and the
qualified 300-test baseline remains valid. Whole-March totals are now **24
complete articles, no partial articles, 14 pending articles, three complete
headings, three pending headings and 102 pending dispositions across all 273
scans**. Continue **M49 with 의료보험수가 계산 프로그램**, located opening 178.
Verify candidate 178–185 and its neighbors before bounded opening 178–183
restoration, then final 184–185 and whole-article assembly/audit. Every remaining
March task and reproducible whole-issue export/audit remains required. See the
[accepted database article](metadata/catalog/scan-restoration/1984-03-database.json)
and [M48 handoff](docs/SCAN-RESTORATION-1984-03-M48.md).

**M49 completes the native medical-article opening, actual 178–183 of verified
178–185**, in two matching **260-file exports**. All 58 source text owners,
twenty original figures and 78 original-master crops are retained. The native
opening has **21 contexts, 682 fields, 154 blank contexts, 259 original paths,
ten table rows, nine ordered hierarchies, six source continuities and eighteen
caption associations**. Its six diagrams preserve 92 node contexts, 130 printed
label lines, thirteen empty contexts and 52 independent shaft/head pairs.
All 528 nonblank native fields bind existing text occurrences. Original shared
buses, opposing arrows, unheaded lines, broken outlines, document stacks and
source disconnections remain explicit. Sixteen damaged opening cases and twelve
earlier form-contract cases reject. Forty-two source/native qualifications remain;
no shared implementation changed and the qualified M47 300-test baseline is reused.
M49 freezes **1,422 evidence files**; never execute its helpers again.
Whole March remains active with **24 complete articles, one partial article,
thirteen pending articles, three complete headings, three pending headings and
94 pending full-page dispositions across all 273 scans**. Continue **M50 with
final 184–185**, including all integral diagrams after the closing prose star,
then assemble and audit the complete 178–185 article. Continue UPDATE from
located 186 and every remaining March task through whole-issue export/audit.
See the [accepted opening](metadata/catalog/scan-restoration/1984-03-medical-opening.json)
and [M49 handoff](docs/SCAN-RESTORATION-1984-03-M49.md).

**M50 accepts final actual 184–185 in two matching 95-file exports.** All thirty
original-master crops, nineteen text owners and eleven figures pass the
independent source/native audit. Eight menus/forms and three diagrams retain
432 fields, 122 empty contexts, 144 original paths, three ordered hierarchies,
four physical wraps and eleven caption associations. All 310 printed fields
bind existing source occurrences. Native overlays preserve source gaps, shared
buses, unheaded paths and independent form punctuation; one unprinted final-row
period is removed from the earlier output-C reading. Thirty-one source/native
qualifications remain. Twelve damaged full-ending cases and sixteen component
cases reject. Shared implementation and all frozen M49 files remain unchanged.
M50 freezes 456 evidence files; never execute its helpers again. Accepted issue
totals remain unchanged. Continue **M51: complete 178–185 assembly/audit**, then
UPDATE from located 186 and every remaining March task through whole-issue
export/completion audit. See the [M50 handoff](docs/SCAN-RESTORATION-1984-03-M50.md).

**M51 completes the medical article, actual 178–185, in two matching 363-file
exports.** All 355 original M49/M50 segment files remain byte exact. The separate
audit checks eight ordered pages, 108 original-master crops, 77 original
recognition bindings and all 3,961 native records. The complete article retains
32 native contexts, 1,114 fields including 276 empty contexts, 403 original paths,
twelve hierarchies, ten source continuities and 29 caption associations. All 73
source/native qualifications remain explicit. Original 183/184 comparison
confirms no cross-segment sentence join; the prose star on 185 retains the lower
feeding diagram and report labels. Thirty-one damaged cases reject. Shared
implementation and frozen M49/M50 evidence remain unchanged. M51 freezes 758
evidence files; never execute its helpers. M50's corrected total is 95 files,
including its manifest; the frozen audit's 94 refers to payload files only.
Whole March remains active with **25 complete articles, no partial articles,
thirteen pending articles, three complete headings, three pending headings and
94 pending full-page dispositions across all 273 scans**. Continue **M52: verify
the full UPDATE article extent from located 186 and restore its bounded opening**,
then every remaining March task through whole-issue export/completion audit.
See the [complete medical article](metadata/catalog/scan-restoration/1984-03-medical.json)
and [M51 handoff](docs/SCAN-RESTORATION-1984-03-M51.md).

**M52 completes the whole UPDATE article, actual 186–189.** All four
selected and three outside full pages establish its extent and separate
neighboring material. The selected map has 38 regions, 32 text owners, three
diagrams and three tables. All 32 initial OCR tasks completed once without
retries; every reading has enlarged JPEG comparison. The independent source
audit verifies all 38 original-master crops, recognition bindings, unchanged
implementation pins and frozen M51 evidence. Twenty-nine source qualifications
retain printed table discrepancies, NMA$, missing punctuation, independent
diagram/listing expressions and three unresolved glyph/ink limitations. Native
geometry now covers all 128 table cells, 51 numbered program units/52 physical
rows, both original listing frames, 80 diagram node contexts and six empty media
interiors. Eleven native overlays and one byte-identical reuse support 362 fields
and 260 paths. Component closure verifies 959 native records; all 38 damaged
component cases reject. Missing NAM/HOB assignment return routes, original gaps,
unheaded lines and repeated named connectors stay source-bound. Full article
integration preserves both prose joins, the original line 190 wrap, all captions
and the 187 closing-star continuation through 188–189. Two independent **143-file
exports** match, including all 142 payload members and the manifest. The separate
source/native audit verifies **1,987 native records**, all 38 original crops and
32 recognition bindings; all 38 damaged complete-article cases reject. All 40 source
and geometry qualifications remain explicit, including three unresolved local
glyph/ink limits. Shared implementation and its qualified 300-test baseline stay
unchanged. M52 freezes **509 evidence files**; never execute its helpers.
Whole March remains active with **26 complete articles, no partial articles,
twelve pending articles, three complete headings, three pending headings and
89 pending full-page dispositions across all 273 scans**. The separate Seun feature
on 190–191 is located only; its canonical identity and complete extent remain a
later task. Continue **M53: verify/classify 테크니컬**, canonical heading 0029,
candidate 205 and neighboring 204/206, then verify and restore **기계어 테크닉**,
candidate 206–209. Finish every remaining March task and whole-issue export/audit.
See the [M52 handoff](docs/SCAN-RESTORATION-1984-03-M52.md).

**M53 completes two non-owning group headings on original 205: 테크니컬 and
공모입선작.** The same divider explicitly prints both groups, their separate
four/two canonical child contexts and six navigation references. Three original
crops retain both technical heading occurrences, the contest heading, every
navigation title/reference and the complete computer/drawing photograph.
Printed **250** for 터널 통과 게임 remains a literal source claim; it is not
repaired to the later article's historical 252 candidate. Two independent
**seven-file classification exports** match; all three original-master crops
and **33 damaged classification cases** pass. No OCR or owning article package
is invented. Neighboring 204 locates the separate Seun-feature ending and
eligible advertising index; 206 locates the next machine-language article.
Both article restorations remain pending. M53 freezes **41 evidence files**;
never execute its helpers. Shared implementation and the qualified 300-test
baseline remain unchanged. Whole March now has **26 complete articles, twelve
pending articles, five complete headings, one pending heading and 86 pending
full-page dispositions across all 273 scans**. Continue **M54: verify/restore
기계어 테크닉**, candidate 206–209 and original 205/210 boundaries, then every
remaining March task through whole-issue export/completion audit. See the
[M53 handoff](docs/SCAN-RESTORATION-1984-03-M53.md).

**M54 completes the whole 기계어 테크닉 article, actual 206–209.** Four selected
pages and original 205/210 boundaries establish its extent. Two independent
**164-file exports** match; all **41 original-master crops, 38 recognition
bindings and 1,835 native records** pass the independent audit. Five separate
code contexts retain 44 source rows and all original fields. Eight structures
retain **305 fields, 44 empty contexts, 48 paths and 59 native rows**. Both
diagrams preserve original hatching, symbols, bracket strokes, blank SP and
literal circle 1. The complete title artwork, seven title/section contexts,
forty paragraphs, 329 physical text/code lines, three adjacent prose joins,
one sentence around a code example, five captions, both references and final
star remain. Twelve native overlays have source comparison; all **24 damaged
cases** reject. All **45 qualifications**, including three unresolved local
glyph cases and original code/prose disagreements, remain explicit. Original
encoded bytes and execution remain unverified. Recognition ran once with no
retries; failed audit/integration helpers and their repairs remain retained.
All **26 preceding packages / 5,216 files**, **53 implementation pins** and
**41 frozen M53 files** remain exact; the qualified M47 300-test baseline applies.
M54 freezes **595 evidence files**; never execute or modify its helpers.
Cleanup was preview-only at **56.9 GiB**, with no deletion. Whole March now has
**27 complete articles, eleven pending articles, five complete headings, one
pending heading and 82 pending full-page dispositions across all 273 scans**.
Continue **M55: verify the interface article**, candidate **210–217**, against
original JPEGs and neighboring 209/218, then restore a bounded opening and its
remaining pages/complete assembly. Finish every remaining March article,
heading and source disposition through reproducible whole-issue export and
completion audit. See the [M54 handoff](docs/SCAN-RESTORATION-1984-03-M54.md).

**M55 source work verifies the interface article, actual 210–217**, with the
bounded opening on **210–215** and four outside extent views. All **52 crops**
match original pixels; all **42 original OCR tasks** finished once with **no
retries**, and every reading has enlarged JPEG comparison. Thirty source
qualifications retain printed anomalies and four unresolved local glyph contexts.
The opening preserves ten original figure regions, four numbered diagrams and
source requirements for all 25 RS-232 pin rows, five empty direction contexts,
four captions and fourteen prose joins. All **53 implementation pins** and
**595 frozen M54 files** remain exact; the M47 300-test baseline applies without
a fresh broad test run. **Native geometry, recipe, two exports and native audit
remain pending.** No opening package or whole article is accepted. M55 evidence
is unfrozen. Accepted totals remain **27 complete articles, eleven pending
articles, five complete headings, one pending heading and 82 pending full-page
dispositions across all 273 scans**. Continue M55 native work, then restore
**216–217** and assemble/audit the full article. Every remaining March task and
whole-issue export/completion audit remain required. See the
[M55 work handoff](docs/SCAN-RESTORATION-1984-03-M55-WORK.md).

**M55 accepts the native interface opening, actual 210–215**, of the verified
**210–217** article. Two **186-file exports** match; the independent audit checks
all 52 source crops, 42 recognition bindings and **2,112 native records**.
Eighteen structures retain **244 fields, five empty directions, 165 paths and
61 pin rows**, including both connectors, both timing drawings, ten inline
overbars and stacked 1½. Ten original rasters, five headings, 44 paragraphs,
fourteen prose joins, four captions and three illustration interruptions remain.
Seventeen native overlays have source comparison; all **24 damaged cases**
reject. Full-size review corrects the initial pin 10 ACK no-bar observation while
preserving earlier readings and every OCR byte. All 35 qualifications and four
glyph contexts remain explicit. All 27 preceding packages / 5,380 files,
53 implementation pins and 595 frozen M54 files remain exact. M55 freezes
**626 pinned evidence files**, plus its manifest; never execute its helpers.
March stays active with **27 complete articles, one partial article, ten pending
articles, five complete headings, one pending heading and 74 pending full-page
dispositions across all 273 scans**. Continue **M56 on 216–217**, retaining
figures 5/6, every remaining section and the closing hollow square, then
assemble/audit the complete article. Every remaining March task and whole-issue
export/completion audit remain required. See the
[M55 native handoff](docs/SCAN-RESTORATION-1984-03-M55.md).

Track execution in
[PROGRESS-SCAN-RESTORATION.md](PROGRESS-SCAN-RESTORATION.md).

**M56 accepts the native interface ending, actual 216–217**, in **78 exact files**
from two independent exports. All **19 original-master crops, 17 original OCR
bindings, 630 native records, 2,148 typed references, 1,666 byte spans and 630 asset
bindings** pass the independent source/native audit; all **24 damaged cases**
reject. Three source-compared native structures retain **26 fields and 24 paths**:
the three-wire DTE/DCE bands, crossed DB-25 cable and final hollow square. Three
headings, eighteen paragraphs, 250 comparison lines, five prose joins, two
captions and both figure/text associations remain explicit. All **18 source/native
qualifications** preserve ASCII16/18, repeated 송신, literal CD20, protocol wording,
source shading and crossing occlusion without technical repair. Recognition ran
once with no retries. All 28 prior selected packages/5,566 files, 626 frozen M55
files and 53 implementation pins remain exact; the unchanged M47 300-test baseline
applies. M56 evidence is frozen; never execute or modify its helpers/evidence.
Whole March remains active with **27 complete articles, one partial article, ten
pending articles, five complete headings, one pending heading and 74 pending
full-page dispositions across all 273 scans**. Continue **M57 complete 210–217
assembly/audit**, including the empty **벗/어나지만** join, then verify and restore
**도형정의표의 정복** from located 218 and every remaining March task through
whole-issue export/completion audit. See the
[accepted ending](metadata/catalog/scan-restoration/1984-03-interface-ending.json).

**M57 completes the whole interface article, actual 210–217**, in **272 exact
files**, retaining all **264 original M55/M56 segment files**. Both builds and
the independent audit verify **71 master crops, 59 original OCR bindings,
2,742 native records, 11,289 typed references, 6,381 byte spans and 2,751 asset
bindings**. All **303 applicable regression tests** pass. The original compact
and pinned continuation declarations remain unchanged; the empty **벗/어나지만**
join retains eleven intervening figure/label/caption owners. Native observations
retain **21 structures, 270 fields, five empty directions, 189 paths, 61 pin rows,
twelve original figures, eight headings and the final hollow square**. All **53
source/native qualifications and four unresolved glyph contexts** remain. Only
the source-continuation/illustration validator and its tests change shared code;
three real legacy assemblies still pass. M55/M56 evidence and all 28 prior
selected packages/5,566 files remain exact. M57 evidence is frozen; never execute
or modify its helpers/evidence. Whole March stays active with **28 complete
articles, no partial articles, ten pending articles, five complete headings, one
pending heading and 74 pending full-page dispositions across all 273 scans**.
Continue **M58: verify 도형정의표의 정복**, candidate **218–227**, and its
neighbors before bounded native restoration. Finish every remaining March task
through whole-issue export/completion audit. See the
[complete interface article](metadata/catalog/scan-restoration/1984-03-interface.json).

**M58 source work verifies 도형정의표의 정복 across actual 218–227.**
All twelve original 217–228 full pages establish extent and separate neighbors.
The prose star on 224 precedes integral listings and printed sessions on 225–227;
all remain part of this article. The bounded opening selects 218–223, with
**72 pixel-exact crops, 61 enlarged source-compared text contexts and eleven
original figures**. The independent source-work audit passes every crop,
recognition/map/settings/runtime/position binding and preserved reading part.
Thirty-three initial successes are reused; 26 unattempted regions and two targeted
retries complete the selected 61 bindings in 63 total attempts. Three original
outer jobs exited 143 for an unknown external reason; their partial directories
remain unchanged. All processing is terminal. One successful task duration and
interrupted durations remain unknown. Known successful processing totals
34.545 seconds; enlarged source comparison spans 958.310 elapsed seconds,
excluding earlier page/overlay work. Neither measure is active human effort.

The native plan retains **six tables, 450 grid cells, eight variable definitions,
fifteen internal continuations and eight caption associations**. Thirty-four
qualifications preserve literal binary/prose disagreements, 34300/38400,
25/26 sector statements, CREAT/CREATE, original dotted rules, braces, blanks,
physical wraps and two unresolved local readings. Native geometry, recipe,
two opening exports and independent native audit remain pending. Continue those
M58 tasks, then restore 224–227 and assemble/audit the full article, followed by
every remaining March article, heading, disposition and whole-issue export/audit.
Accepted totals and the M57 ledger remain **28 complete articles, no partial
articles, ten pending articles, five complete headings, one pending heading and
74 pending dispositions across 273 scans**. All 53 implementation pins, 41 frozen
M57 evidence files and 272 accepted interface files remain exact; the qualified
M57 303-test baseline applies without fresh broad testing. Cleanup was preview-only
at 57.8 GiB with no deletion. M58 is unfrozen; never execute or modify frozen
predecessor helpers/evidence. See the
[M58 work handoff](docs/SCAN-RESTORATION-1984-03-M58-WORK.md).

**M58 now accepts the complete native opening on actual 218–223** in two
matching **263-file exports**. The independent audit passes **72 exact source
crops, 61 original recognition bindings, 3,953 native records and all 32 damaged
cases**. Sixteen structures retain **796 fields, 95 rows, 612 cells, 385 empty
contexts and 303 paths**, including all **450 grid cells, sixteen vector nodes,
eight variable definitions and eleven original figures**. All eight captions,
seven headings, fifty paragraphs, 599 physical comparison lines, fifteen source
continuations, 32 figure/table references and seven printed range descriptions
remain exact. Twenty-four native overlays have comparison, with eight exact
selected reuses. Independent pixel probes support 73 filled/376 unmarked grid
cells; the remaining tiny mark stays unresolved. Both local unknowns and all
41 source/native qualifications remain preserved.

Native review removed invented final-row blank contexts and retained the actual
right-map string arrow, vector-label position, source ellipses, broken rule,
original exponent, dotted underlines and opening drop cap. Both rejected helper
attempts and their repairs remain evidence. No native-stage OCR was run. All
28 preceding selected packages / 5,652 files, 41 frozen M57 files and 53 shared
implementation pins remain exact. The qualified M57 303-test baseline applies
without fresh broad testing. All processing is terminal; cleanup was preview-only
at 58.1 GiB with no deletion. M58 freezes **1,085 evidence files**, plus its
manifest; never execute or modify its helpers/evidence.

Whole March remains active with **28 complete articles, one partial article,
nine pending articles, five complete headings, one pending heading and 64 pending
full-page dispositions across all 273 scans**. Continue **M59 with final 224–227**,
including all prose/figures, the correction listing and the integral main listing
and printed sessions after the 224 prose star. Preserve the one-space
**도형의 번호를 / 묻는다.** continuation and split code rows. Then assemble and
audit the complete **218–227** article, followed by every remaining March task
through whole-issue export and completion audit. See the
[M58 native handoff](docs/SCAN-RESTORATION-1984-03-M58.md).

**M59 source work now covers final actual 224–227.** All **33 original crops**
and **22 first-attempt recognition bindings** pass the separate source-work audit;
all text/code/session readings have enlarged comparison. Twenty-one code strips
retain **377 physical main-listing rows / 160 numbered units**, independently of
the two-statement correction patch and four printed-session contexts. Preserve
all three code boundary splits, including the newly recorded 48020 split across
the frames on 227, and all **27 source qualifications**. Literal `아내의`, missing
operators, identifier variants, source punctuation and the tiny Figure 5 cluster
remain explicit. Eleven original raster contexts retain both figures, all frames,
the 225-cell grid, external plus and four lower samples.

This is source work, **not native ending acceptance**. Encode and compare all
native structures, build/audit the ending twice, then assemble and audit the full
218–227 article before continuing every remaining March task. Accepted totals
remain **28 complete articles, one partial article, nine pending articles,
five complete headings, one pending heading and 64 pending dispositions / 273
scans**. All 53 implementation pins, 1,085 frozen M58 files and 263 opening files
remain exact; the unchanged M57 303-test baseline applies. No OCR retries occurred;
all jobs are terminal and cleanup was preview-only at 58.1 GiB with no deletion.
M59 evidence is unfrozen. Never execute or modify frozen M58/predecessor helpers.
See the [M59 work handoff](docs/SCAN-RESTORATION-1984-03-M59-WORK.md).

**M59 now accepts the complete native ending on 224–227** in two matching
**108-file exports**. The independent audit passes **33 original crops,
22 recognition bindings, 7,119 native records and all 36 damaged cases**.
The full main listing retains **377 physical rows / 160 statements**, separate
from the correction patch and **34 printed-session rows / 33 utterances**.
All **217 main search joins, 4,333 lexical fields, six DATA values and 88 literal
targets** remain source-bound. Eleven graphic structures retain **241 fields,
225 grid cells and 86 paths**; independent pixel probes confirm 27 filled marks,
one hollow mark and 197 unmarked cells. All final prose, four headings,
23 paragraphs, two captions, nine printed range claims and the incoming one-space
223/224 continuation remain explicit. The 224 star closes prose only.

All **42 source/native qualifications** and the tiny Figure 5 cluster uncertainty
remain. Thirteen graphic and 26 row overlays have personal comparison, with nine
exact selected graphic reuses. The rejected merged-row candidate and prior-figure
lookup attempt are preserved; no native-stage OCR occurred. All 29 prior selected
packages / 5,915 files, 1,085 frozen M58 files and 53 implementation pins remain
exact; the qualified M57 303-test baseline applies without fresh broad tests.
All jobs are terminal; cleanup was preview-only at 58.3 GiB with no deletion.
M59 freezes **382 evidence files**, plus its manifest. Never execute or modify
its helpers/evidence.

The accepted segments cover **218–227**, but whole-article assembly/audit remains
required in **M60**, followed by every remaining March task. Totals remain
**28 complete articles, one partial article, nine pending articles, five complete
headings, one pending heading and 64 pending dispositions / 273 scans**. Whole
March remains active. See the [M59 native handoff](docs/SCAN-RESTORATION-1984-03-M59.md).

**M60 accepts the complete 218–227 Shape Table article** in two matching
**380-file exports**, retaining all **371 original M58/M59 segment files**,
105 pixel-exact crops and 83 original recognition bindings. Its **11,072 native
records, 61,897 typed references, 28,169 byte spans and 16,134 asset bindings**
pass independent audit. The source-compared 223/224 prose join uses one word
space. All **675 grid cells**, main BASIC program, independent correction patch,
four printed sessions, 22 raster figures, 83 qualifications and three local
unknowns remain intact. All **39 damaged cases** reject. Shared implementation
remains the qualified M57 baseline with 303 tests; no fresh OCR or broad tests.
M60 evidence is frozen; never execute or modify its helpers or evidence.
Whole March remains active with **29 complete articles, no partial articles,
nine pending articles, five complete headings, one pending heading and 64 pending
full-page dispositions across all 273 scans**. Continue **M61** by verifying the
full extent of **A/D,D/A의 이론과 실제** from located 228; historical candidate
228–241 is not yet verified. Finish every remaining March task through
reproducible whole-issue export/completion audit. See the
[M60 handoff](docs/SCAN-RESTORATION-1984-03-M60.md).

**M61 source extent work verifies A/D, D/A의 이론과 실제 on original 228–241**,
ending with its conclusion and star. All fourteen article pages and following
scan 242 were personally compared; 242 is a separate software-contest notice.
The bounded opening is **228–233**, with ten outside lookups. Source prose has
an unusual **228 → 231 → 230 → 232** sequence; preserve the original folios and
explicit logical continuations. Figures **12–35**, all photos, equations,
Table 3 and Figure 28's 8080 flowchart/listing remain required. The opening R03
map now retains **58 pixel-exact crops**, including 47 text owners and eleven
raster contexts. All **47 initial OCR tasks completed once**, with no retries;
independent audit verifies every original source/map/settings/runtime binding.
All **47 text owners on 228–233** now have source-compared readings and **32
qualifications**, including the partly unreadable whiteboard inscription.
The separate audit verifies all original bindings and rejects twelve damaged
source contracts. Native Figures **12, 13, 14 and 18** now retain **85 fields
and 137 paths**, with personal overlay comparison and original-ink proximity
checks. The first actual-graph label contexts remain preserved; selected R02
enlarges them to retain the complete ascenders. All eight captions, nine internal
prose joins, outgoing 233/234 join and mathematical source order are explicit.
**Figures 15, 16, 17 and 19, complete prose/typographic/mathematical encoding,
opening integration, two exports and independent native acceptance remain
pending.** Preserve the separate drop cap, field search order, unlabelled graphic
contexts, printed `b`/Latin `W`, ungrouped inequality and original comparator
prose/diagram discrepancy. Reuse all successful OCR and compared readings. M61 remains
**unfrozen**, with no active jobs. Accepted totals remain **29 complete articles, nine pending
articles, five complete headings, one pending heading and 64 pending source
dispositions / 273 scans**. Whole March remains active through every remaining
article, heading, disposition and reproducible issue export/completion audit.
See the [M61 work handoff](docs/SCAN-RESTORATION-1984-03-M61-WORK.md).

**M61 accepts the complete native A/D, D/A opening on original 228–233**, of the
verified **228–241** article. Two independent **207-file exports** match. The
separate audit passes **58 original-master crops, 47 original OCR bindings,
2,124 native records and all 32 damaged cases**. Thirteen structures retain
**308 fields, twenty empty/unresolved contexts and 378 paths**, including all
eight numbered Figures 12–19. All eight captions, eleven original rasters, eight
title/section contexts, nineteen paragraphs, fourteen references and nine internal
prose joins remain explicit. The 298 comparison lines distinguish physical
baselines from graphic/math search order and discontinuous photographic readings.

Sixteen selected native views have personal comparison; original-ink proximity
checks support every approximate path. Preserve all **eighty qualifications** and
the partly unreadable whiteboard context, separately owned `아` drop cap, visible
`b`/Latin `W`, ungrouped inequality and original comparator disagreement. The
source reading sequence **228 → 231 → 230 → 232** retains printed identities;
the outgoing **233 `같아질때까` / 234 `지 계속 증가한다.`** join has no separator.
No native-stage OCR or shared implementation change occurred. All 29 preceding
selected packages / 6,032 files, thirty frozen M60 files and 53 implementation
pins remain exact; the qualified M57 **303-test baseline** applies. Cleanup was
preview-only at 59.1 GiB, with no deletion. M61 freezes **901 evidence files**,
plus its manifest; never execute or modify its helpers/evidence.

Whole March stays active with **29 complete articles, one partial article, eight
pending articles, five complete headings, one pending heading and 50 pending
full-page dispositions across all 273 scans**. Located 234–241 remains native
restoration work; the separate notice at source filename 242 has no asserted
printed folio. Continue **M62 on 234–239**, preserving Figures 20–30, Table 3,
Figure 28's flowchart/8080 listing and clock-count column, photograph, equations
and captions. Then restore 240–241, assemble/audit the full article and finish
every remaining March task through reproducible whole-issue export/completion
audit. See the [M61 native handoff](docs/SCAN-RESTORATION-1984-03-M61.md).

**M62 accepts the native continuation on original 234–239** in **278 exact files**,
with two fresh matching exports. All **77 source crops, 64 original OCR bindings
and 27 damaged integration cases** pass independent checks. Fifteen native
structures retain **526 fields, 44 empty contexts and 724 paths**, covering all
eleven Figures 20–30, Table 3, both displayed equations, the flowchart and one
21-row 8080 program. Text indexes preserve 484 comparison/search lines, 33 prose
paragraphs, seven section contexts, twelve captions, nine internal prose joins
and the pinned empty 233/234 join. All 85 qualifications and two unresolved
ring-shaped superscripts remain explicit. Keep original formula typography,
polarity disagreements, unprinted labels, different terminal fills, `R_M`, the
separate dashed load context and program case/spacing/clock anomalies.
M62 freezes **1,188 evidence files**; never execute or modify its helpers/evidence.
All 901 frozen M61 files and 53 implementation pins remain exact; the unchanged
303-test baseline applies. Whole March remains active with **29 complete
articles, one partial, eight pending and 50 pending source dispositions / 273
scans**. Continue **M63 on final 240–241**, including Figures 31–35 and the closing
star, then complete-article assembly/audit and every remaining March task through
reproducible whole-issue export/completion audit. Page 239 ends a complete sentence;
do not invent a split-word join to 240. Resolve its deferred Figure 31 reference
against the final segment. See the [M62 handoff](docs/SCAN-RESTORATION-1984-03-M62.md)
and [accepted continuation](metadata/catalog/scan-restoration/1984-03-ad-continuation.json).

**M63 accepts the native ending on original 240–241** in **113 exact files**,
with two fresh matching exports. All **thirty source crops, 25 original OCR
bindings and sixteen damaged integration cases** pass independent checks.
Figures 31–35 and three independent equations retain **eight structures,
190 fields, fifteen empty contexts and 295 original ink paths**. All 81 complete
graphic label occurrences have exact source ranges; ten resistor paths are
refined against original ink. Text indexes retain 180 comparison/search lines,
fifteen prose paragraphs, two section contexts, five captions, three prose
continuations, the final physical wrap and independent star. Keep all **41
qualifications**, including Figure 35(c)'s `C_P` versus body-equation `C_F`
disagreement and the original capacitance claims. M63 freezes **555 evidence
files**; never execute or modify its helpers/evidence. All predecessor files
and 53 implementation pins remain exact; the qualified 303-test baseline applies.
Whole March remains active with **29 complete articles, one partial, eight
pending, five complete headings, one pending heading and fifty pending source
dispositions / 273 scans**. All 228–241 source folios now have accepted segment
coverage. Continue **M64 complete-article assembly/audit**, resolving the M62
Figure 31 reference and M63's references to prior Figures 25/26, then every
remaining March task through whole-issue export/completion audit.
See the [M63 handoff](docs/SCAN-RESTORATION-1984-03-M63.md) and
[accepted ending](metadata/catalog/scan-restoration/1984-03-ad-ending.json).

**M64 completes the whole A/D, D/A article on 228–241** in **607 exact files**,
retaining all **598 immutable segment files**. Both independent builds, all
**165 original-master crops, 136 OCR bindings and twenty damaged-data checks**
pass. Its scoped indexes retain **7,105 native records**, all **206 source/native
qualifications**, 36 structures, 1,024 fields, 79 empty contexts, 1,397 ink paths,
Table 3 and the complete 21-row 8080 program. The empty 233/234 join preserves
intervening Figure 19, text and caption. Three opt-in figure reference resolutions
close Figure 31 forward and Figures 25/26 backward, with exact source-caption
pointers and unchanged original records. All **306 fresh regression tests** and
five real historical assembly checks pass; the qualified implementation has
53 pins. M64 freezes **700 evidence files** and retains all 2,644 M61–M63 files
unchanged. Whole March remains active with **30 complete articles, no partial
articles, eight pending articles, five completed headings, one pending heading
and fifty pending full-page dispositions / 273 scans**. Continue **M65** with
**한글 워드 프로세서 프로그램**, candidate actual **244–251**: verify its complete
JPEG extent and neighbors before restoring a bounded opening. Existing M01–M04
supplements and mixed PDF/JPEG revisions require matching source comparison
before reuse. Then finish every remaining March task through whole-issue export
and completion audit. See the [M64 handoff](docs/SCAN-RESTORATION-1984-03-M64.md)
and [complete article](metadata/catalog/scan-restoration/1984-03-ad.json).

**M65 accepts the native word processor opening, actual 244–249**, of the verified
**244–251** article. Two fresh exports match exactly across **128 files**.
Independent audit checks all **35 original source crops**, **26 unchanged
first-attempt OCR bindings**, exact source/native ownership and fourteen damaged
contract rejections; the preceding geometry audit rejects eighteen damaged cases.
The opening preserves **409 physical code rows, 220 source units and 3,895 exact
display fields**; **82 structures, 4,742 native fields, 567 physical context rows
and 116 paths**; six variable groups, 29 program-range entries, sixteen prose
paragraphs, all nine original raster contexts and **70 source/native
qualifications**, including all 45 source qualifications. Code display fields
have observed row contexts and exact text spans; original encoded/control/blank
bytes and individual code glyph bounds are not certified.

The complete original flowchart, monitor, inline keys/glyphs, listing frames,
caption/inset relationships and prose star now have reviewed native integration.
Keep literal `할입니다.`, `= <` in 1280, the duplicate `X +` in 3160, the nested
1440 explanation and outgoing incomplete 3190. Monitor R02 repairs drifting
contours; overview R02 expands 23 clipped labels. All earlier candidates and
failed attempts remain preserved. Shared support retains **309 fresh applicable
tests and 55 qualified implementation/test pins**. M65 freezes **733 evidence
files**; never execute or modify its helpers/evidence or snapshots. Cleanup was
preview-only with no deletion.

Whole March remains active with **30 complete articles, one partial article,
seven pending articles, five complete headings, one pending heading and
42 pending full-page dispositions / 273 scans**. Continue **M66** with final
**250–251**, prove exact source-backed historical reuse before selecting it,
explicitly join 3190's unnumbered continuation after 249 `HPLOT`, and
assemble/reproduce/audit the complete **244–251** article. Then finish every
remaining March article, heading and disposition through reproducible whole-issue
export and completion audit. See the [M65 native handoff](docs/SCAN-RESTORATION-1984-03-M65.md)
and [accepted opening](metadata/catalog/scan-restoration/1984-03-word-opening.json).

**M66 accepts the native word processor ending, actual 250–251**, in two fresh
exports matching exactly across **33 files**. Independent audit checks all
**eight original source crops**, **four unchanged historical OCR bindings**,
complete native/source ownership and fourteen damaged-contract rejections;
the preceding work audit rejects fifteen damaged cases. The ending retains
**293 nonempty code rows, two explicit layout-gap search separators, 97 source
units, 96 new labels and 3,341 display fields**; **eight structures, 3,638 native
fields, four original frame paths and 21 source/native qualifications**, including
all sixteen current qualifications and three historical local candidates.
Complete original frames own native geometry; exact **3,000-pixel** historical
recognition inputs remain separate from **6,000-pixel** frame/source review.
No recognition was rerun or source text repaired. Three expanded contexts retain
the standalone `6` and qualified high marks; the other 290 rows and all frame
paths are unchanged. Preserve uncertain `⟦:⟧` in 3490, the repeated `3` in 3960,
all physical wraps and original **4150 GOTO 1330**. Search qualification brackets
are not printed glyphs or recovered bytes.

M66 freezes **237 evidence files**; never execute or modify its helpers/evidence
or data-only snapshots. The shared **309-test / 55-pin** baseline is unchanged;
cleanup was preview-only with no deletion. Whole March remains active with
**30 complete articles, one partial article, seven pending articles, five complete
headings, one pending heading and 42 pending full-page dispositions / 273 scans**.
Continue **M67** with complete **244–251** assembly, reproduction and audit.
Preserve both accepted segments byte for byte and explicitly join 3190 from
249 `HPLOT` to 250's unnumbered `X + 1,Y - 3 TO X + 10,Y - 3:`. The M65 listing
lacks a terminal newline; retain exactly one physical boundary newline without
changing original source components or claiming encoded bytes. Existing scoped
complete-unit links do not cover this split statement; qualify necessary strict
assembly support before two complete-article exports and independent audit.
Then finish every remaining March task through whole-issue export/completion
audit. See the [M66 native handoff](docs/SCAN-RESTORATION-1984-03-M66.md) and
[accepted ending](metadata/catalog/scan-restoration/1984-03-word-ending.json).

**M67 completes the whole native word processor article, actual 244–251**, in
**170 exact files**, retaining all **161 original M65/M66 segment files**.
The required `scoped-split-programs-v1` opt-in joins only printed unit **3190**:
249's final `HPLOT`, exactly one declared physical boundary newline, then 250's
five unnumbered continuation rows. All original source scopes, partial-unit flags,
downloads and geometry remain immutable. Seven intervening original frames are
explicitly enumerated; the final source statement remains **4150 GOTO 1330**.

The complete article retains **704 physical serialization rows / 702 nonempty ink
rows / two layout-gap search separators**, **316 complete source units**, **7,236
display fields**, **13 rasters**, **90 structures**, **8,380 native fields**,
**860 contexts**, **120 paths** and **91 source/native qualifications**. Independent
audit checks all **43 original-master crops**, **30 unchanged OCR bindings**,
**27,131 native records**, **173,872 typed references**, **64,360 byte spans** and
**27,731 asset bindings**, and rejects **21 damaged full-article cases**. Both
complete exports match; **312 fresh applicable regressions pass**. Historical
assembly modes remain unchanged. No original encoding or execution is certified.

M67 evidence and its **57-pin** implementation snapshot are frozen; never execute
or modify frozen helpers, evidence or data-only snapshots. Cleanup was preview-only
with no deletion. Whole March remains active with **31 complete articles, no
partial articles, seven pending articles, five complete headings, one pending
heading and 42 pending full-page dispositions / 273 scans**. Continue **M68** with
**터널 통과 게임**, candidate actual **252–254**, verifying its original title,
complete extent and separate neighbors **251/255** before bounded mapping. Then
finish every remaining March article, heading and source disposition through
reproducible whole-issue export and completion audit. See the
[M67 handoff](docs/SCAN-RESTORATION-1984-03-M67.md) and
[complete word processor article](metadata/catalog/scan-restoration/1984-03-word.json).

**M68 source work verifies the complete tunnel game, actual 252–254**, and separate
neighbors 251/255. All three initial overlays and the targeted pre-OCR lower-edge
refinement were reviewed. All **13 first-attempt recognitions** succeeded and
every raw draft was read before **one now-closed prospective source pass**. The
saved source work retains **29 qualifications**, **27 program-range descriptions**,
**197 serialization rows / 191 nonempty code rows / six layout-gap search rows**,
**97 complete source units**, **1,783 display fragments** and **29 DATA155 numeric
fields**. Independent source-work audit checks all **18 original-master crops**,
**13 recognition bindings** and **15 damaged-case rejections**. The recovered
numeric-leading continuation parser failure is preserved without source changes.

**Native geometry, correction integration, two exact article exports and native
acceptance remain pending.** Continue M68 inside the existing **unfrozen**
`whole-issue-64` checkpoint using its saved native structure plan. Do not rerun
successful recognition, silently reopen the closed source pass or execute frozen
predecessor helpers/snapshots. Preserve the original monitor's obscured leading
glyphs, stacked fraction, source punctuation/variable candidates, physical wraps,
isolated credit-gap dot, DATA values and final **5140 RETURN**. Shared baseline
**312 tests / 57 pins** remains unchanged; cleanup was preview-only with no deletion.
Whole-March totals remain **31 complete articles, seven pending articles, one
pending heading and 42 pending full-page dispositions / 273 scans**. Finish all
remaining March work through reproducible whole-issue export/completion audit.
See the [M68 work handoff](docs/SCAN-RESTORATION-1984-03-M68-WORK.md) and
[audited tunnel source work](metadata/catalog/scan-restoration/1984-03-tunnel-work.json).

**M68 completes the whole native tunnel game article, actual 252–254**, in two
exact **69-file** exports. The selected contract retains **197 serialization rows
/ 191 nonempty code rows / six layout-gap search rows**, **97 source units**,
**1,783 display fragments**, **27 range descriptions**, **29 DATA155 literals**,
**15 structures**, **2,145 fields**, **292 contexts**, **four paths** and **five
original rasters**. The prose page boundary is explicit; the final source statement
remains **5140 RETURN**. The stacked fraction's search slash, obscured monitor
leading glyphs, six icon contexts and isolated credit-gap dot remain qualified.

Independent audit checks all **18 original-master crops**, **13 unchanged OCR
bindings**, **58 raw members**, **7,258 native records**, **50,062 typed references**,
**18,762 byte spans** and **7,479 asset bindings**, and rejects **24 damaged native
cases**. All **29 source / 32 total source-native qualifications** remain intact.
Personal geometry review includes six code bands and targeted margin/frame-rule
refinements. Both trial exports and the provenance refinement are retained without
source text or recognition changes. The historical PDF package remains exact.
Shared implementation is unchanged at **312 qualified tests / 57 pins**; no broad
tests were rerun. Cleanup was preview-only with no deletion.

M68 evidence is frozen; never execute or modify frozen helpers, evidence or
data-only snapshots. Whole March remains active with **32 complete articles, no
partial articles, six pending articles, five complete headings, one pending heading
and 40 pending full-page dispositions / 273 scans**. Continue **M69** with the
**Seun Sangga feature**, candidate actual **190–204**, verifying complete original
identity, extent and neighbors **189/205** before bounded mapping. Preserve the
lower **204 advertising index** as a separate canonical owner. Then finish every
remaining March task through reproducible whole-issue export/completion audit.
See the [M68 native handoff](docs/SCAN-RESTORATION-1984-03-M68.md) and
[complete tunnel article](metadata/catalog/scan-restoration/1984-03-tunnel.json).

**M69 verifies the full Seun Sangga feature extent, actual 190–204**, with all
fifteen feature pages and separate neighbors 189/205 personally reviewed. The
printed opening title uses 숨쉬는 while the received/running title uses 움직이는;
preserve both. Select opening **190–195** for bounded mapping: six selected views
and eleven outside lookup views. Native 196–204 remains deferred. Upper 204 ends
the directory; lower 204 광고색인 and its tree illustration remain separate owner
0043. Map and review overlays before recognition, read all raw drafts before one
prospective source pass, then complete native segment exports and assembly.
M69 evidence remains unfrozen. Whole March remains active with **32 complete
articles, six pending articles, one pending heading and 40 pending full-page
dispositions / 273 scans**. Finish every remaining March task through reproducible
whole-issue export and completion audit. See the
[M69 work handoff](docs/SCAN-RESTORATION-1984-03-M69-WORK.md) and
[feature work record](metadata/catalog/scan-restoration/1984-03-sewoon-work.json).

**M69 opening source work is audited:** all six overlays reviewed, 33 first-attempt
recognitions successful, every raw draft read before one closed prospective source
pass. The compared opening retains 24 qualifications and eleven internal
continuities; all 38 original crops and 33 OCR bindings verify, and twelve damaged
cases reject. Native geometry, two exact opening exports and independent native
audit remain pending. Continue inside the existing unfrozen whole-issue-65; do
not rerun successful recognition or reopen source readings silently. Native
196–204 remains deferred. Whole March and all completion gates remain active.

**M69 accepts the native Seun Sangga opening, actual 190–195**, in two exact
151-file exports. Audit verifies 38 original crops, 33 unchanged OCR bindings,
138 raw archive members, 36 structures, 737 fields, 461 physical row contexts,
23 heading records and five original rasters. All 24 source / 27 source-native
qualifications remain intact; 22 damaged native cases reject. The printed title
difference, four outlined title glyphs, shaped introduction, separate photograph
panels, qualified shop lettering and eleven internal continuities are preserved.
The outgoing **195 워드 / 196 프로세서를** join remains explicit. All 628 M69
evidence files are frozen; never execute or modify frozen helpers or evidence.
Whole March remains active with **32 complete articles, one partial article,
five pending articles, one pending heading and 36 pending full-page dispositions
/ 273 scans**. Continue **M70** with actual **196–201** in fresh whole-issue-66:
preserve the product table and dated caption, chip illustration, directory
heading, company-entry boundaries, distinct repeated names and original pictures.
Native 202–204 and the separate lower 204 index remain deferred. Finish every
remaining March task through reproducible whole-issue export/completion audit.
See the [M69 handoff](docs/SCAN-RESTORATION-1984-03-M69.md) and
[accepted opening](metadata/catalog/scan-restoration/1984-03-sewoon-opening.json).

**M70 accepts the native Seun Sangga middle, actual 196–201**, in two exact
90-file exports. The independent audit verifies 22 original crops, 18 unchanged
OCR bindings, 77 raw archive members and 29 damaged native rejection cases.
The package retains 52 structures, 1,740 fields, 458 physical baselines, 72 physical
table cells, six blanks, nine logical models, 19 original rules, 30 companies,
81 category occurrences, 161 product/service bullets and four original rasters.
The FC-series models share one printed row group and one 기타 cell; distinct
부광 entries, extra/empty categories and all six company continuities remain.
All 33 source / 37 source-native qualifications are preserved. One source pass
is closed with no OCR retries, successful-task reruns or changes after the pass.
All 424 M70 evidence files are frozen; never execute or modify frozen helpers.
Shared implementation remains at 312 tests / 57 pins. Whole March stays active:
**32 complete articles, one partial article, five pending articles, one pending
heading and 30 pending full-page dispositions / 273 scans**. Continue **M71**
with the native ending **202–204** and separate lower204 advertising index in fresh
whole-issue-67, then **M72** full-feature assembly/audit. Finish every remaining
March article, heading and source disposition through reproducible whole-issue
export and completion audit. See the [M70 handoff](docs/SCAN-RESTORATION-1984-03-M70.md)
and [accepted middle](metadata/catalog/scan-restoration/1984-03-sewoon-middle.json).

**M71 accepts the native feature ending 202–204 and complete lower 204 advertising
index.** Two exact 46-file ending exports and two exact 23-file index exports pass
independent audits: 16 original crops, 11 unchanged OCR bindings and 45 damaged
native rejection cases. The ending retains 25 structures, 814 fields, 14 company
occurrences, 35 categories, 80 bullets, separate printed/handwritten phone layers,
an absent TIME phone, the original photograph, closing star and blue separator.
The index retains 22 row pairs, 44 source fields, 22 original leaders, cover and
multi-page references, and original layout/tree. All 19 source / 26 source-native
qualifications remain. The closing-star block enum is corrected in native contract
02; failed inputs and diagnostics are preserved. Source readings and OCR are
unchanged. All **339 M71 evidence files are frozen**; never execute frozen helpers.
The final handoff’s preliminary child links are superseded by a corrected pinned
handoff in fresh M72 evidence; frozen M71 bytes remain intact. Shared implementation
remains at 312 tests / 57 pins. Whole March remains active: **33 complete articles,
one partial article, four pending articles, one pending heading and 28 pending
full-page dispositions / 273 scans**. All native feature segments 190–204 are
accepted. Continue **M72 full-feature assembly/audit** in fresh whole-issue-68,
then every remaining March task through reproducible whole-issue export and
completion audit. Shared page 204 was already located, so the pending-page count
falls by two. See the [M71 handoff](docs/SCAN-RESTORATION-1984-03-M71.md) and
[accepted checkpoint](metadata/catalog/scan-restoration/1984-03-sewoon-ending-index.json).

**M72 completes the whole native Seun Sangga feature 190–204.** Two complete
exports match in 271 exact files, retaining all 71 original crops/59 unchanged OCR
bindings, 113 structures, 3291 fields, 1113 row contexts, 24 paths and 12 original
rasters. All 82 original source/native qualifications remain with three assembly
qualifications. Both segment boundaries and both printed table references are
resolved explicitly; 43 printed company headings, 72 physical table cells/six
blanks/shared FC group, nine models, phone layers and original source wraps remain.
The independent audit verifies every native value/range and all 71 master crop
pixels; 32 damaged cases reject. Explicit JPEG recognition-source scopes reuse
only exact original maps/settings; 315 applicable regressions pass. Whole March
remains active: **34 complete articles, zero partial, four pending articles, one
pending heading and 28 pending full-page dispositions / 273 scans**. Continue
**M73 information radar 124–131**, then every remaining article, heading and source
disposition through reproducible whole-issue export/completion audit. See the
[M72 handoff](docs/SCAN-RESTORATION-1984-03-M72.md) and
[accepted feature](metadata/catalog/scan-restoration/1984-03-sewoon.json).

**M73 is in progress: information radar opening 124–129 is mapped and recognized.**
Full source review verifies the complete 124–131 extent and independent neighbors
123/132. The bounded map has 72 regions, including three specification tables,
the original packet-network diagram and ten raster contexts. All 62 first-attempt
OCR tasks succeeded without retries/reruns; all drafts were read. No source pass
has started and no native package is accepted. Continue inside unfrozen
whole-issue-69 with one prospective source comparison, native encoding and audit,
then ending 130–131 and complete assembly. Accepted totals remain 34 complete
articles, zero partial, four pending articles, one pending heading and 28 pending
full-page dispositions / 273 scans. See the
[M73 work handoff](docs/SCAN-RESTORATION-1984-03-M73-WORK.md).

**M73 source comparison is now complete; native restoration remains pending.**
One closed prospective pass compares all 62 selected text owners and ten original
rasters on 124–129. Independent audit verifies 72 exact crop-byte bindings,
62 unchanged OCR bindings, four original-pixel detail views and 41 qualifications;
21 damaged source-work cases reject. Fifteen news contexts, seven internal joins,
59 regional narrative paragraph fragments, three original tables, the packet graph,
key/jamo examples and local unknowns remain source-backed. Continue native geometry,
typed source indexes, two exact partial exports and independent native audit inside
unfrozen whole-issue-69; then restore 130–131 and assemble the whole article.
Use resume-source-work-01.json, not the historical mapped-stage resume.json.
No source pass is reopened or successful OCR rerun. Shared implementation remains
315 tests / 58 pins. Accepted totals remain 34 complete articles, zero partial,
four pending articles, one pending heading and 28 pending dispositions / 273 scans.
See the [M73 source-work handoff](docs/SCAN-RESTORATION-1984-03-M73-SOURCE-WORK.md).

**M73 accepts the native radar opening, actual 124–129**, in two exact
**272-file** exports. Independent audit checks 72 original-master crops,
62 unchanged OCR bindings, 259 raw archive members and 3,217 native records;
all 35 damaged native cases reject. Fifteen news contexts, 59 paragraph fragments,
seven internal joins, 80 physical table cells/39 row groups, the original packet
graph, key/jamo/fraction contexts, four photographic fields and ten original
rasters remain source-backed. All 41 source / 45 source-native qualifications
remain, including unresolved MIKRON ink and nonprinted search notation.
Trial overlays and a corrected audit-harness assumption are retained; source
readings and successful OCR are unchanged. Shared implementation remains
315 tests / 58 pins. All **1122 M73 evidence files are frozen**; never execute,
import or modify frozen helpers or snapshots. Whole March remains active:
**34 complete articles, one partial article, three pending articles, one pending
heading and 23 pending full-page dispositions / 273 scans**. Continue **M74**
with native 130–131 in fresh whole-issue-70, then **M75** full 124–131 radar
assembly/audit. Preserve 129 마쓰시타가 / 130 PC와 호환성이 있는 컴퓨터를 발표하였다.
Finish every remaining March task through reproducible whole-issue export and
completion audit. See the [M73 native handoff](docs/SCAN-RESTORATION-1984-03-M73.md).

**M74 ending130–131is mapped and recognized;native restoration remains pending.**
Two selected source views and two outside129/132contexts are personally reviewed.
All25first-attemptOCRtasks succeeded and all drafts were read;25originalcrop-byte
and recognitionbindings verify. No source pass has started. Continue one prospective
comparison,encode/review eight news contexts,seven heading/headline pairs,Sharp's
five features,three internal continuities andincomingSr.Partner,then two exact
endingexports andindependentnativeaudit. M75full124–131assembly remains required.
March totals remain34complete articles,onepartial,threepending articles,onepending
heading and23pendingdispositions/273scans. See the
[M74 work handoff](docs/SCAN-RESTORATION-1984-03-M74-WORK.md).

**M74 ending source comparison is complete; native restoration remains pending.**
One closed prospective pass compares all 25 title/prose owners on130–131,
retaining eight news contexts, 41 paragraph fragments, five numbered features,
three internal joins and 17 qualifications. Independent audit verifies all25
crop-byte/original-pixel/OCR bindings and rejects21 damaged source-work cases.
Continue native geometry, exact source ownership, two matching ending exports
and independent native audit inside unfrozen whole-issue-70; then M75 full
124–131 assembly/audit. Do not reopen the source pass or rerun successful OCR.
Whole March remains active at34 complete articles, one partial, three pending
articles, one pending heading and23 pending dispositions /273 scans. See the
[M74 source-work handoff](docs/SCAN-RESTORATION-1984-03-M74-SOURCE-WORK.md).

**M74 accepts the native radar ending, actual130–131**, in two matching
**110-file** exports. Independent audit verifies25 original-master crops,
25 unchanged OCR bindings,101 raw archive members and1,101 native records;
all28 damaged native cases reject. Eight news contexts,41 paragraph fragments,
five Sharp numbered features,three internal joins and154 physical baselines
remain source-backed. All17 source /20 source-native qualifications are preserved.
Original131 ends before independent132; incomingSr.Partner has no invented
repeated heading. Shared implementation remains315 tests /58 pins. All
**417 M74 evidence files are frozen**; never execute/import/modify frozen helpers.
All native source segments124–131 are accepted; **M75 complete radar assembly
and independent audit remain required**, in fresh whole-issue-71. Whole March
stays active: **34 complete articles,one partial,three pending articles,one
pending heading and21 pending full-page dispositions /273 scans**. Finish
every remaining March task through reproducible whole-issue export/completion
audit. See the [M74 native handoff](docs/SCAN-RESTORATION-1984-03-M74.md).

**M75 completes the whole native information radar, actual124–131**, in two
exact **374-file** exports. All97 original-master crops,87 unchanged OCR bindings,
359 raw members and4,342 native records pass independent audit;36 damaged cases
reject. All22 printed news items retain their23 original source contexts,100
regional paragraph fragments,80 physical table cells,packet graph,key/fraction
contexts,five Sharp features,four partial photo fields andten original rasters.
The129/130Sr.Partner sentence is explicitly resolved without a repeated heading;
a focused independent audit verifies every complete news owner against original
native source contexts. Both partial-segment declarations and all65 original
source/native qualifications remain,withthree assembly qualifications. Original
source-local values and geometry are unchanged;only active download spans were
rebased. Shared implementation remains315 tests /58 pins. All **877 M75
evidence files are frozen**; never execute/import/modify frozen helpers/snapshots.
Whole March remains active: **35 complete articles,zero partial,three pending
articles,one pending heading and21 pending full-page dispositions /273 scans**.
Continue **M76 debugging room**, candidate255, in fresh whole-issue-72,verifying
extent and separate254/256neighbors before mapping. Then Q&A256–259,contest
results243,information heading andevery remaining source disposition through
reproducible whole-issue export/completion audit. See the
[M75 native handoff](docs/SCAN-RESTORATION-1984-03-M75.md) and
[complete radar](metadata/catalog/scan-restoration/1984-03-radar.json).










**M76 completes native debugging room, actual255**, in two exact **74-file**
exports. All19 original-master crops,15 unchanged OCR bindings,65 raw archive
members and714 native records pass independent audit; all34 damaged cases
reject. Three independent code-correction contexts retain seven replacement
units/22 physical rows, and the original flowchart retains four nodes,two branch
labels,six paths and two upward return arrows. Four original rasters and all13
source/14 source-native qualifications remain, including ZO/Z0 and the
unresolved inline graphic. One prospective source pass; no OCR retry or post-pass
source change. Shared implementation remains315 tests/58 pins. All **279 M76
evidence files are frozen**, data only; never execute/import/modify frozen helpers.
March remains active: **36 complete articles,zero partial,two pending articles,
one pending heading and20 pending full-page dispositions /273 scans**. Continue
**M77 Q&A**, candidate256–259,in fresh whole-issue-73,checking complete extent
and separate255/260 neighbors beforemapping. Then restore contest results243,
resolve the information heading,account for every remaining source page and
finish reproducible whole-issue exports/completion audit. See the
[M76 native handoff](docs/SCAN-RESTORATION-1984-03-M76.md).


**M77 Q&A source work covers all actual256–259 and remains native pending.**
The independent source audit verifies56 original-master crops,52 unchanged OCR
bindings,52 source owners and11 question/answer contexts;all30 damaged source
cases reject. Both token tables retain420 cells,including48 blanks. Three
independent code contexts retain14 physical rows/10 units;all44 source
qualifications and the single bibliography entry remain. One prospective source
pass is closed with no retries or post-pass source changes. Continue native
encoding,personal geometry review,two exact exports and independent native audit
inside **unfrozen whole-issue-73**, using resume-source-work-01.json. Do not rerun
OCR or reopen the closed source pass. Shared implementation remains315 tests/58
pins. Whole March remains active: **36 complete articles,zero partial,two pending
articles,one pending heading and16 pending full-page dispositions /273 scans**.
Then restore contest results243,resolve the information heading,account for all
remaining source pages and finish reproducible whole-issue exports/completion
audit. See the [M77 source handoff](docs/SCAN-RESTORATION-1984-03-M77-SOURCE-WORK.md).


**M77 completes native Q&A,actual256–259**,in two exact **225-file** exports.
All56 original-master crops,52 unchanged OCR bindings,213 raw archive members
and2,474 native records pass independent audit;all50 damaged native cases reject.
Eleven Q&A contexts,two tables/420 cells/48 blanks,14 physical code rows/10 source
units,one bibliography and four original rasters retain exact source ownership.
All44 source/47 source-native qualifications remain,including table2 inferred
attachment,source code errors,duplicate tokens and unknown glyphs. One closed
source pass;no OCR retries or post-pass source changes. All **829 M77 evidence
files are frozen**,data only;never execute/import/modify frozen helpers or snapshots.
Shared implementation remains315 tests/58 pins. March remains active:
**37 complete articles,zero partial,one pending article,one pending heading and16
pending full-page dispositions /273 scans**. Continue **M78 contest results243**
in fresh whole-issue-74,then information heading,all remaining page dispositions
and reproducible whole-issue exports/completion audit. See the
[M77 native handoff](docs/SCAN-RESTORATION-1984-03-M77.md).


**M78 completes contest results,actual243**,in two exact **33-file** exports.
All six original crops/six unchanged OCR bindings,25 raw archive members and499
native records pass independent audit;all26 damaged cases reject. Three headings,
102 prose baselines,eleven logical paragraphs/eleven current program subjects and
two column continuations retain exact source relationships. Current awards,
prior-month award and digital-clock exclusion remain distinct. All nine source/
ten source-native qualifications remain. One closed source pass;no OCR retries
or post-pass source changes. All **123 M78 evidence files are frozen**,data only;
never execute/import/modify frozen helpers or snapshots. Shared315-test/58-pin
implementation is unchanged. March remains active with **all38 articles complete,
zero partial/pending articles,one pending heading and16 pending full-page
dispositions /273 scans**. Continue M79 information heading in fresh whole-issue-75,
then every source disposition and reproducible whole-issue exports/completion audit.
See the [M78 handoff](docs/SCAN-RESTORATION-1984-03-M78.md).


**M79 completes the non-owning information heading**,from original TOC source
filename009. Two exact seven-file classification exports retain six navigation
rows,13 native fields and four source crops;all13 damaged cases reject. Printed
253 remains distinct from actual debugging255;no group body/divider is invented.
All **44 canonical identities are complete:38 articles/six headings**. March
remains active with **16 pending full-page dispositions /273 scans** and whole-issue
export/rebuild/completion audit pending. Continue M80 front001–006 in fresh
whole-issue-76,then remaining front007/008/010 and back260–266 in bounded batches.
All **36 M79 evidence files are frozen**,data only;never execute/import/modify
frozen helpers or snapshots. Shared315-test/58-pin implementation is unchanged.
See the [M79 handoff](docs/SCAN-RESTORATION-1984-03-M79.md).


**M80 accounts for front source001–006** as six original full-page advertisements.
Only those six ledger records changed;no OCR or article package was created.
All44 canonical identities remain complete. March remains active with **ten
pending full-page dispositions /273 scans**,then whole-issue exports/completion
audit. Continue M81 filenames007/008/010/260/261/262 in fresh whole-issue-77,
then263–266. All18 M80 evidence files are frozen,data only;never execute or
modify frozen helpers. See [M80 handoff](docs/SCAN-RESTORATION-1984-03-M80.md).


**M81 accounts for six more source pages**,filenames007/008/010/260/261/262,
as five advertisements and one publisher magazine/book promotion. Only260 has an
observed printed folio;late filenames remain distinct. No OCR or article body was
created. March remains active with **four pending full-page dispositions /273 scans**
and whole-issue exports/completion audit pending. Continue M82 filenames263–266
in fresh whole-issue-78. All16 M81 evidence files are frozen,data only;never
execute/import/modify frozen helpers. See [M81 handoff](docs/SCAN-RESTORATION-1984-03-M81.md).


**M82 accounts for final source263–266** as four original full-page advertisements.
All **273 source images have dispositions and all44 canonical identities have
completed outcomes:38 native articles/six non-owning headings**. March remains
active through reproducible whole-issue JSON/assets exports,fresh selected-native
rebuilds and independent completion audit. Continue M83 in fresh whole-issue-79.
No OCR or article body was created. All14 M82 evidence files are frozen,data
only;never execute/import/modify frozen helpers. Shared implementation315 tests/
58 pins unchanged. See [M82 handoff](docs/SCAN-RESTORATION-1984-03-M82.md).

**M83 completes the whole March issue.** All 38 selected native article packages
freshly reproduce 7,878 files through public build/assemble APIs without OCR.
Two whole-issue exports reproduce 7,940 files, covering all 44 canonical outcomes
and 273 source images. The independent audit retains native ownership, typed
references, ranges, assets, continuities, original qualifications and all 318
gap/limitation notes. All 32 damaged actual accounting cases reject; the standalone
checker passes with original inputs blocked. The opt-in source-disposition mode
retains the original unsequenced spine and reviewed folio labels; November's
existing issue still passes. All 318 fresh tests pass with 60 implementation pins.
Original masters, two ZIPs, PDF and supplement packages, and historical evidence
remain intact. Cleanup was preview-only. All M83 evidence in whole-issue-79 is
frozen, data only; never execute/import/modify frozen helpers or snapshots. See
[M83](docs/SCAN-RESTORATION-1984-03-M83.md) and the
[whole-issue result](metadata/catalog/scan-restoration/1984-03-whole-issue.json).

## Aim

Restore the cleaned scans as **reproducible, presentation-independent article and
issue packages in the project's own schema**. Preserve logical content order,
titles and identities, prose, code, table rows/cells, original figures, captions
and their associations, with source provenance, correction evidence and explicit
gaps or uncertainties. Searchable text and code downloads are derived outputs;
OCR is one stage of restoration. The web reading room is a sample presentation
of these packages, not the definition of a restored article.

Preserve source geometry as evidence while expressing article structure and
relationships independently of a particular page layout or reader. Rebuild the
selected JSON/assets package from pinned sources and reviewed inputs, without
fresh OCR or a reading-room build, and compare all output files exactly. This
establishes artifact reproducibility; source fidelity also requires the separate
coverage, structure, asset, range and review checks below.
Keep this a practical issue-by-issue job. A useful partial article with a clear
gap is better than getting stuck trying to reconstruct lost paper.

Use the existing [OCR policy](PLAN-OCR.md#accepted-policy),
[bounded review procedure](PLAN-OCR.md#source-review-and-bounded-assistance) and
[JSON/assets workflow](docs/PDF-RESTORATION.md#current-data-only-commands).
**`PLAN-OCR.md` is the shared operating guide for both PDF and JPEG sources.**
Use the same OCR pipeline already used under `PLAN-PDF.md`. This scan plan adds
source selection, image-input handling and issue scheduling; it does not replace
or fork the OCR procedure. Leave `PLAN-OCR.md` and `PLAN-PDF.md` unchanged and
available for future donated PDFs, including their existing PDF commands and
source/provenance conventions.
Keep the completed PDF and CD packages intact. The outstanding PDF collection
handoff remains separate; this plan adds a new source type and new issue coverage.

## Starting point

- `archive/scans/YYYY-MM/` contains 24 checked issue sets: 6,070 distinct JPEGs,
  6,066 proposed reading-order entries and four extras. The
  [cleanup progress](PROGRESS-SCANS.md) links every issue's findings.
- The [collection audit](metadata/catalog/scans/collection-audit.json) accounts
  for all 59 ZIPs and confirms source/master hashes. Cleanup reviewed contact
  sheets and selected larger views; it did not establish full printed pagination.
- The checked `archive/toc/current/` snapshot contains **1,119 canonical TOC
  identities and 919 provisional article candidates** for these 24 dates.
  These are planning counts, not 919 proven article bodies. Group headings,
  shared bodies, unlocated entries and other outcomes still need classification.
- **22 issue dates have no supplied PDF.** February and March 1984 already have
  PDF restoration passes. March now has an explicit owner request for whole-issue
  scan restoration: prior PDF work is comparison evidence, not automatic scan
  completion. Retain its original packages and validate any reuse against the
  JPEG content and native-structure requirements. February remains a targeted
  supplementary-source case unless separately requested.

Keep `PLAN-SCANS.md` as the cleanup record and `PLAN-PDF.md` as the PDF campaign
record. This short plan owns the scan-specific work.

## 1. Connect JPEG sources to the existing pipeline

Reuse the existing OCR, mapping, correction, assembly and export machinery.
Some `tools/pdf_restore/` entry points currently assume a PDF path, PDF page
indices and PDF geometry. Connect the cleaned JPEGs at that input boundary,
replacing PDF rendering with image loading where needed. Direct JPEG integration
for mapped Tesseract and native article export passed R00. Structured JPEG
segment assembly passed R11 with complete Feature I and unchanged PDF behavior.
Whole-issue JPEG export and standalone checking passed R61 with an exact fresh
issue rebuild and separate fresh rebuilds of all selected articles. Existing
PDF commands remain valid for PDF inputs.

Keep this input change small. Reuse the pinned OCR runtime, reviewed region maps,
recognition settings, evidence, correction and export procedures from
`PLAN-OCR.md`. Extend source records explicitly only where JPEG provenance or
geometry requires it, preserving existing PDF formats, checks and archived pins.
Do not require a PDF conversion or put invented PDF page numbers into image
records. Future PDF issues must still run through the existing PDF input path.

Each selected source view must identify:

| Field | Meaning |
| --- | --- |
| Source identity | Issue, relative JPEG path, SHA-256 and native pixel dimensions |
| Cleanup inputs | Pinned `manifest.json`, `review.json` and `page-list.csv` |
| Source filename number | The donated filename's number, when present |
| Reading order | Reviewed order, including explicit review overrides |
| Printed folio | Observed numeral or label; unset when unverified |
| View geometry | Original pixel bounds, orientation and any derived-view transform |
| Regions | Eligible text/code/table/figure regions, exclusions and reading sequence |

Use `page-list.csv` together with `review.json`; sorting filenames or using only
the extraction manifest loses July 1987's correction. New pagination or order
decisions belong in restoration overlays, leaving the hashed cleanup files intact.
A source path/hash is the stable anchor; a reading position is not a page identity.

Keep JPEG masters byte-preserved. Rotate, crop or deskew only derived views when
needed, recording the transform back to the original. Keep originals available
beside the processed view. Retain a foldout intact and map its panels explicitly;
one image can contain several printed pages. Do not force all issues into one
filename-to-folio offset or automatically split every wide image.

Check the JPEG input integration with a small upright page, a sideways view, an
intact foldout and the known July order correction. Check hash rejection, bounds,
coordinate round trips, duplicate order slots and source-to-crop correspondence.
These establish correct image input to the existing pipeline; they do not reopen
OCR engine qualification or start unrelated issues' article restoration. Run the
relevant existing PDF regression checks if shared code changes, including a PDF
input example, so both source paths remain usable.

## 2. Restore one straightforward pilot

Start with **November 1984**: 246 retained scans, four identified cover faces,
no internal filename gaps and no known gross ordering anomaly. It adds new
coverage without immediately taking on damaged-source puzzles. This is a pilot
choice, not a claim that every physical page is present.

Pin its current TOC identities and cleanup records. The first article candidate
is **편집자 노트**, `maso-1984-11-toc-0034`, with catalog page reference **17**.
Locate it visually and establish its actual extent and neighboring material
before mapping; the catalog reference does not establish `page-017.jpg` or its end.
If it exceeds the pilot bound or is unlocated, record that outcome and choose a
shorter located TOC article in the same issue.

Restore that one short prose article end to end: map, OCR, correct against the
scan, retain figures/captions where present, export JSON/assets and rebuild it
independently. Compare all pilot reading text and every mapped region with the
source. Then qualify a listing/table/figure example from the same issue in a
separate bounded checkpoint. Choose it after inspecting the actual layout;
candidate counts and TOC ordering alone do not establish its extent.

The scan-input pilot passes when the project's schema represents the article's
logical structure and relationships, source coverage is accounted for,
uncertainties remain explicit, assets and ranges point to the right occurrences,
and the complete JSON/assets package reproduces without fresh OCR or dependence
on a presentation build. Text readability alone does not pass this gate. This checks the new inputs
through the established workflow. It does not repeat the completed PDF OCR engine
experiments. A successful OCR command or an image-only exception alone does not
pass this gate.

## 3. Use the established bounded workflow

For each named batch, record its TOC IDs, selected sources, expected extent,
limits, outputs and next step before running OCR. Keep the existing limits:
**at most two articles and six distinct source-page views**, whichever comes
first, plus **at most twenty outside-scope lookup pages**. Count separately mapped
foldout panels as separate views and record the original image count as well.
Segment longer articles and assemble their preserved segments separately.

Use mapped, pinned **Tesseract** by default. Qwen remains opt-in assistance with
a recorded reason and region scope. Do not repeat an engine comparison for every
issue. Reuse successful OCR when input bytes, maps, settings and implementation
match. Preserve failed attempts; allow one targeted repair/retry per failed region
in a batch and defer further recovery as a named task.

Check reading order, omissions and figure associations against full pages, then
review the selected text against its regions. Pay special attention to Korean
columns, listing rows and wraps, identifiers, DATA/hex literals, table cells and
blanks, captions and cross-page joins. Preserve printed mistakes and uncertain
glyphs rather than repairing historical programs by expectation. Execution and
original encoded bytes require separate evidence.

Use canonical TOC identities, retaining received titles and observed source-title
differences separately. Classify headings and shared-body references without
duplicating article bodies. Restore eligible TOC-listed content and covers;
retain advertisements, forms and other unlisted scans in the source set without
automatically turning them into article transcriptions. Explicitly account for
TOC-listed indexes/notices rather than silently dropping them.

Availability (`readable`, `partial`, `image-only`, `failed`, `unresolved`) and
review status stay separate from reproduction results. `readable` is an existing
content-availability value, not the restoration objective or proof of a
reproducible package. Report completed schema-based packages and their rebuild
evidence as restoration progress, with availability, gaps and review level as
separate attributes. Assistant sample review is not human acceptance.
A failed OCR attempt is not a missing page; an unlocated article is not proof of
source absence. Record source-linked uncertainty and damage without inventing
replacement text or imagery.

## 4. Finish the pilot issue, then expand

Complete November 1984's issue accounting and checked export before starting
another issue's article restoration. Passing the pilot establishes the workflow;
it does not mean the whole pilot issue is already restored.

The limited **supplementary-source check for March 1984** passed M01–M04.
Its historical PDF word-processor package was partial because printed
**250–251** are absent from that source. Full-page source comparison verified
both actual folios in the donated JPEGs. A checked new source-linked supplement
and a mixed-source native revision now supply them, preserving the original PDF
package and its historical missing-source outcome. Matching filenames alone
were not used as folio evidence. The owner subsequently clarified that the task
is **whole March issue restoration**. M83 now passes every eligible article,
all source-image dispositions, native structural checks and independent rebuilds.
The limited supplement export remains historical; the separate whole-issue
export and completion audit close the requested task. Preserve existing useful
work and original PDF outcomes.
February 1984 likewise needs targeted source comparison only where there is a
documented gap or improvement worth making.

Continue the remaining new issue dates chronologically from the
[cleanup index](PROGRESS-SCANS.md), skipping already completed scan work. Keep
these known cases in view:

| Case | Treatment |
| --- | --- |
| February 1984 and December 1985 wide scans | Inspect intact foldouts before interpreting filename gaps as missing pages |
| March 1984 | Keep uncertain late-page order explicit; bound any location research |
| June 1987 | Scans 191–192 exist despite the donor note; verify the needed content |
| July 1987 | Consume the corrected reading list; retain cut-out alternatives outside the primary sequence |
| January, March, April, August and December 1987 | Carry documented absent spans into affected article outcomes |
| December 1987 rear cover | Retain the visible torn corner; cosmetic reconstruction is separate work |

Do not reopen unrelated old PDF/CD articles merely because new scans exist.
Record source choices per article or segment, with explicit cross-source joins
when combining evidence. Keep canonical article IDs stable across source variants.

## Outputs and progress

Preserve the cleaned source files and their review records in place. Add work
alongside them, outside `pages/`, `covers/` and `extras/`:

```text
archive/scans/YYYY-MM/
  restoration/batch-NN/    maps, derived views, raw OCR, corrections, attempts
  packages/               checked immutable article and segment exports
  reference/              selected issue JSON/assets export
  evidence/               rebuild comparisons, accounting and handoff
metadata/catalog/scan-restoration/
                          small tracked queues, ledgers and result records
```

Use fresh package directories. Preserve source snapshots, runtime/implementation
pins, raw OCR and correction evidence; Git alone is not a backup of `archive/`.
Keep disposable rebuilds under `work/validation/` and reader outputs under `dist/`.
Reuse earlier validated checks when their inputs have not changed; there is no
need to rehash all 59 ZIPs or copy all previous restoration files in every batch.

Update the new restoration progress index at milestones, write short per-issue
batch records, and commit each completed bounded checkpoint and issue closeout.
Keep the cleanup progress as a completed source-preparation record. Time new work
prospectively and record real workload/retry counts without estimating historical
review time. If a task stalls across three consecutive context windows, preserve
the partial result and report the blocker, following the existing PDF work rule.

An issue closes when every canonical identity has an evidenced outcome, every
source image is accounted for as selected material/cover/insert/alternative/other
or an unresolved case, and ownership, continuity, assets, ranges and a fresh
selected-package rebuild check pass. Distinguish source images, mapped panels,
printed folios and eligible body pages in the totals. Include known gaps and a
reproduction/next-work handoff. After the queue is done, reconcile the collection.

HTML generation, reading-room integration, deployment, full human proofreading
and cosmetic page reconstruction are later tasks. This campaign delivers the
restored JSON/assets and faithful source evidence first.

## First executable checkpoints

| Checkpoint | Saved result | Acceptance |
| --- | --- | --- |
| R00 — scan input integration | Minimal JPEG input support, November input/TOC pins, focused checks | Same OCR pipeline accepts the scan views; existing PDF input and behavior remain compatible |
| R01 — short prose pilot | One located November article, raw OCR, corrections and checked package | Full pilot text/region review and independent identical rebuild |
| R02 — contrasting layout | Bounded November listing/table/figure sample and its evidence | Rows/cells/assets/continuations accounted for; any failed prerequisite repaired before scaling |
| R03 — Apple FORTRAN | Complete final installment, compiler/symbol/output fields and original plot | 231 identical native files, 355 indexed table cells, explicit source uncertainty |
| R04 — contest commentary | Complete two-page commentary, entrant table and recovery evidence | 45 identical files, 40 indexed cells, exact continuation joins and bounded OCR retry |
| R05 — Basic Techniques | Complete final installment, independent listings and history table | 118 identical files, six captioned contexts, 58 numbered entries and 21 history cells |
| R06 — source contents classification | Six non-owning headings and bounded feature probes | Fourteen identical files, six pixel-exact contexts, canonical relationships retained |
| R07 — Feature I opening segment | Actual 18–23; whole feature remains partial | 179 identical native files, three tables, four code contexts, four original figures; explicit continuation pending on 24–39 |
| R08 — Feature I middle segment b | Actual 24–29; whole feature remains partial | 170 identical native files, six code contexts, two binary examples, five original figures; pending sentence join onto 30 |
| R09 — Feature I middle segment c | Actual 30–35; whole feature remains partial | 147 identical native files, three code contexts, three tables, nineteen mathematical occurrences and six original figures; 36–39 and assembly pending |
| R10 — Feature I final segment d | Actual 36–39; whole feature remains partial | 145 identical native files, four monitor contexts, three byte tables and twelve original figures; all 22 source pages covered in separate segments, assembly pending |
| R11 — complete Feature I assembly | Actual 18–39; complete native article package | 650 identical files; typed source indexes, uncertainty and source links preserved; four original segments unchanged; 229 shared tests pass |
| R12 — Feature II opening segment | Actual 40–45; whole feature remains partial | 192 identical native files; two tables, three code contexts and three original diagrams with typed source relationships; listing continuation onto 46 explicit |
| R13 — Feature II middle segment b | Actual 46–51; whole feature remains partial | 152 identical native files; 185 numbered units, original screen and two flowcharts; GOODMUSIC final part and MINI ORGAN listing continuation retained |
| R14 — Feature II listing segment c | Actual 52–57; whole feature remains partial | 65 identical native files; 692 numbered rows, 4,844 independent source fields and typed data/routine groups; listing 1 ends and listing 2 begins on 55 |
| R15 — Feature II final source segment d | Actual 58; all source pages covered, whole assembly pending | 17 identical native files; 116 numbered rows, 812 independent fields, fourteen typed routine groups and final A3E7 RET source evidence |
| R16 — complete Feature II assembly | Actual 40–58; complete native article package | 435 identical native files; three program joins, TW/SOUND2 group joins, 1,143 physical rows, 7,747 fields and six original typed diagrams; 232 regression tests pass |
| R17 — 개구리 | Actual 66–69; complete native article package | 78 identical native files; 314 physical rows/284 logical units, 473 DATA tokens, 68 explanatory table cells and original screenshot relationships; twelve local uncertainties retained |
| R18 — 3차원 우주전쟁 | Actual 70–74; complete native article package | 70 identical native files; 418 physical rows/403 logical units, 118 DATA positions including eight blanks, 22 sprite-data groups and thirty explanatory cells; original editorial illustration retained |
| R19 — 미로II | Actual 75–77; complete native article package | 70 identical native files; 142 physical rows/83 sparse logical units, 112 explanatory cells, literal 109/46-character hex strings and five coordinate DATA groups; original screenshot relationships and eight local uncertainties retained |
| R20 — 아기펭귄 opening segment a | Actual 78–83; whole article remains partial | 133 identical native files; 28 variable definitions, 43 explanations, nine nested branches, two continued cells, three listing contexts and 61 scan-linked custom-glyph runs; 3240 remains open onto 84 |
| R21 — 아기펭귄 continuation segment b | Actual 84–85; all source pages restored, assembly pending | 25 identical native files; 280 physical rows, 222 printed statements plus incoming 3240 fragment, 48 maze fields, eight GAME OVER groups, ten key assignments and 90 graphic/run occurrences; original 5460 END retained |
| R22 — complete 아기펭귄 assembly | Actual 78–85; complete native article package | 167 identical native files; 456 logical BASIC units from 592 physical rows, both monitor contexts, 142 table cells, 151 graphic/run records, overlapping artwork placement and 22 resolved source relationships; 239 regression tests pass |
| R23 — 컨닝 | Actual 86–89; complete native article package | 75 identical native files; 223 numbered units / 253 physical rows, 76 table cells, 223 DATA tokens including split 14, original screen/closing emblem, five uncertain key-label occurrences and literal source anomalies retained |
| R24 — 배고픈 거미 | Actual 90–92; complete native article package | 59 identical native files; 226 numbered units / 253 physical rows, 36 table cells, six sprite DATA groups / 192 hex fields, 22 web-coordinate pairs, nine fruit triples, cross-page 1270 and original DRAW/PLAY fragments; 21 local uncertainties retained |
| R25 — 로즈런너 opening segment a | Actual 93–98; whole article remains partial | 101 identical native files; independent setup, complete BASIC 1000–5410 / 463 physical rows, monitor 0C00–0C60 / 99 byte fields, twelve paragraphs, 24 variable fields, 140 drawing commands, original screenshots/captions and explicit 99–101 continuation |
| R26 — 로즈런너 continuation segment b | Actual 99–101; all source pages restored, assembly pending | 33 identical native files; 324 monitor rows, 721 byte fields, 95 blank operands, fourteen repeated BRK/??? runs, original INA/E8 and final 0F33 FF ??? retained; four local glyph alternatives |
| R27 — complete 로즈런너 assembly | Actual 93–101; complete native article package | 143 identical native files; three contexts, 831 physical rows / 810 logical units, 820 monitor byte fields, source alternatives and prior-address relationship; 242 shared regressions pass |
| R28 — 깡통이 통-통-통 | Actual 102–104; complete native article package | 72 identical native files; 119 BASIC rows, 75 table cells including a continued definition, eight paired grids / 1,536 observed cells, sixteen DATA groups / 192 fields, original illustration/screen/emblem and explicit prose/listing mismatch; four local uncertainties |
| R29 — 수학을 통한 논리학습 | Actual 110–115; complete native article package | 211 identical native files; 76 mathematical trees, forty exercise items, four independent listings / 240 logical units / 245 physical rows, 96 explanation cells and two original area diagrams; 37 invalid structural cases rejected |
| R30 — 리스즈트 opening segment a | Actual 140–145; whole article remains partial | 216 identical native files; five usage steps, nine properties, 27 numbered formatter groups / 67 physical rows, original memory layout / eight slots and flowchart / seventeen nodes / 27 connectors; 146–153 and assembly pending |
| R31 — 리스즈트 middle segment b | Actual 146–151; whole article remains partial | 153 identical native files; 102 LISZTER groups / 480 physical rows, nine bracketed continuations, 107 DATA strings, twelve report pages and typed source relationships; group 111, 152–153 and assembly pending |
| R32 — 리스즈트 final source segment c | Actual 152–153; all source pages covered, assembly pending | 47 identical native files; 59 groups / 96 physical rows, thirty variable definitions with two qualifiers, three loop pairs, original control-display alternatives/report/illustration; 49 invalid cases rejected |
| R33 — complete 리스즈트 assembly | Actual 140–153; complete native article package | 425 identical files; 187 logical groups / 643 physical rows, separate MAKE LISZT/LISZTER contexts, same-group 111 join and every original source structure; 45 invalid cases rejected and 246 fresh regressions |
| R34 — 전산개발 시스템 연구 | Actual 154–159; complete native article package | 212 identical files; five layouts / 52 fields / twenty ruler bands, 111 cells / 59 blanks, two flow graphs, three screens / nineteen UI fields and original evaluation report; 54 invalid cases rejected |
| R35 — 의료보험 수가계산 opening segment a | Actual 160–165; whole article remains partial | 92 identical files; 52 retrospective entries, 120 report cells, 131 logical program units / 194 physical rows, 29 DATA strings and original illustrations/captions; 53 invalid cases rejected |
| R36 — 의료보험 수가계산 final segment b | Actual 166–168; all source pages restored, assembly pending | 21 identical files; 141 logical units / 189 physical rows, 68 numeric DATA fields, fourteen department strings, ten classification labels and original prose-number disagreement; 47 invalid cases rejected |
| R37 — complete 의료보험 수가계산 assembly | Actual 160–168; complete native article package | 122 identical files; 272 logical units / 383 physical rows, 52 retrospective entries, 120 report cells, explicit 21010/21520 boundary and all source relationships/alternatives; 44 invalid cases rejected and 248 fresh regressions |
| R38 — 어음 거래 관리 | Actual 169–173; complete native article package | 148 identical files; four independent programs, 303 logical units / 628 physical rows, 55 reference rows / 110 cells and 97 local alternatives; 53 invalid cases rejected and 249 fresh regressions |
| R39 — ISAM | Actual 174–179; complete native article package | 178 identical files; two printed listing contexts, 116 logical units / 132 physical rows, typed linked-record/memory-disk structures, 149 cells / 15 blanks and eleven connectors; 53 invalid cases rejected; unchanged 249-test baseline reused |
| R40 — 비지캘크 한계의 극복 | Actual 180–184; complete native article package | 212 identical files; eighteen grids / 615 cells / 45 blanks / thirty formulas, eleven command sequences and typed aggregation/transfer relationships; 63 pixel checks and 58 invalid cases; unchanged 249-test baseline reused |
| R41 — 텍스트 화일이란? opening | Actual 185–190 of observed 185–195; complete native opening segment | 286 identical files; four typed diagrams, 49 record-strip slots, six blank hierarchy slots, eight connectors, eleven command-format groups / 23 logical commands; 74 pixel checks and 49 invalid cases; unchanged 249-test baseline reused |
| R42 — 텍스트 화일이란? final segment | Actual 191–195; complete native final segment, article assembly pending | 161 identical files; comparison table / 54 cells, paired record diagrams, one program / 227 numbered units / 281 physical rows / fourteen source sections, three DATA strings, eight printed map rows / 64 hex tokens and six logical command formats; 41 pixel checks and 68 invalid cases; unchanged 249-test baseline reused |
| R43 — complete 텍스트 화일이란? assembly | Actual 185–195; complete native article package | 456 identical files including 447 exact embedded segment files; source graphs, commands, mixed coordinate owners and fifteen reviewed prose/listing references; 115 pixel checks, 55 invalid cases and 253 fresh regressions |
| R44 — EPROM programmer opening segment a | Actual 198–201 of observed 198–205; whole article remains partial | 152 identical native files; 28 unnumbered pin terminals, 177 table/grid cells, seven cross-section nodes, eight block connections, twelve timing rows / fourteen connectors and source POKE example; 40 pixel checks and 69 invalid cases; unchanged 253-test baseline reused |
| R45 — EPROM programmer final segment b | Actual 202–205; all source folios restored, article assembly pending | 119 identical native files; three flowcharts / 30 nodes / 30 edges, circuit / 243 printed fields / 65 wire groups, one program / 43 units / 46 physical rows and five bibliography entries; 28 pixel checks and 81 invalid cases; unchanged 253-test baseline reused |
| R46 — complete EPROM programmer assembly | Actual 198–205; complete native article package | 280 identical files including 271 exact embedded segment files; scoped flow/circuit structures, separate command/program contexts, source-owned paragraph continuation and caption qualification; 68 pixel checks, 89 invalid cases and 258 fresh regressions |
| R47 — MAX-PRINT | Actual 206–208; complete native article package | 87 identical files; one Z80 listing / 212 source rows / 278 printed object bytes, two captioned BASIC examples plus an unassigned panel / 36 rows, ten table cells and typed byte/color diagram; 21 pixel checks, 84 invalid cases; unchanged 258-test baseline reused |
| R48 — SPC-CLOCK | Actual 212–217; complete native article package | 168 identical files; four code contexts / 383 physical rows / 354 logical units, 615 printed bytes, 35 symbol bindings, 144 table cells, source screenshot and interrupt flow / 13 nodes / 14 edges; 42 pixel checks, 117 invalid cases; unchanged 258-test baseline reused |
| R49 — 사운드 키보드 | Actual 218–221; complete native article package | 124 identical files; four 6502 variants / 138 rows / 302 printed bytes, two source flowcharts / 18 nodes / 18 edges / 43 labels, explicit displaced prose line and source references; 31 pixel checks, 114 invalid cases; unchanged 258-test baseline reused |
| R50 — 통합 소프트웨어 opening segment a | Actual 232–237 of observed 232–239; whole article remains partial | 207 identical files; 74 paragraphs, 12 section records, five product profiles, five attributed quotations, six Lisa components, eleven named commands and three original illustrations; 52 pixel checks, 116 invalid cases; unchanged 258-test baseline reused |
| R51 — 통합 소프트웨어 final segment b | Actual 238–239; all source folios covered, whole assembly pending | 73 identical files; 30 paragraphs, three section records, 33 source claims, one cross-column quotation, anticipated hardware requirements, alternative OEM packaging and original closing emblem; 17 pixel checks, 121 invalid cases; unchanged 258-test baseline reused |
| R52 — complete 통합 소프트웨어 assembly | Actual 232–239; complete native article package | 288 identical files including 280 exact embedded segment files; 104 paragraphs, 15 sections, 206 literal fields, nine quoted literals and 448 scoped identities; explicit paragraph/caption/product resolutions, 69 pixel checks, 96 invalid cases and 260 fresh regressions |
| R53 — information radar domestic opening a | Actual 127–132 of observed 127–137; whole article remains partial | 325 identical files; 15 news items, 55 paragraphs, six tables / 815 cells, 42 award occurrences, four distinct print specimens and seven figures; explicit MIC 130/131/130 continuation, 83 pixel checks and 104 invalid cases; unchanged 260-test baseline reused |
| R54 — information radar foreign final b | Actual 133–137; all source folios covered, whole assembly pending | 277 identical files; ten reports, eleven subsections, sixty paragraphs, 356 literal fields, two numbered sequences, translation roles, ADPCM ratio/stages, ten attributions and closing emblem; 68 pixel checks, 107 invalid cases; unchanged 260-test baseline reused |
| R55 — complete information radar | Actual 127–137; both immutable native segments retained | 611 identical files, including 602 embedded originals; 25 items, 115 paragraphs, six tables / 815 cells and eight figures; explicit manual chart raster, 151 pixel checks, 98 damage cases and 262 fresh PDF/JPEG regressions |
| R56 — 메아리 and 디버깅 룸 | Actual 222–224; separate left column on assigned 225 | 126 + 78 exact native files; two signed contributions, three program contexts, six directed errata and four disk notices; 48 pixel checks, 80 damage cases; unchanged 262-test baseline reused |
| R57 — 복덕방 and Q&A | Actual 226–228 and 229–231 | 62 + 124 exact native files; 54 notices with unresolved contact scopes, six exchanges, 40 catalog rows / 120 cells and original menu controls; 47 pixel checks, 94 damage cases; unchanged 262-test baseline reused |
| R58 — 광고색인 | Lower index on observed 240; upper advertisement separate | 21 exact native files; 25 advertiser rows / 50 cells, 28 reference tokens including three cover-face codes, original tree; four pixel checks, 48 damage cases; unchanged 262-test baseline reused |
| R59 — covers and partial source accounting | Four cover faces; 20 outside source scans | 11 exact cover-set files, four unchanged original rasters, 32 selected labels / eight teaser groups; 246 master hashes verified, 17 visual dispositions pending; 25 cover/disposition + seven accounting damage cases; 269 fresh regressions |
| R60 — complete source accounting | Final 17 outside source scans | All 246 images disposed; 205 article-source images, four covers and 37 other scans; 17 exact derived review views, 19 damaged accounting cases; unchanged 269-test baseline reused |
| R61 — whole-issue export and completion audit | All 40 canonical outcomes and 246 source images | 34 fresh article rebuilds / 6,237 exact files; two whole-issue exports / 6,306 exact files; 24 damaged actual issue cases; 161 original gap/limitation notes preserved; 275 fresh regressions |

November has no remaining campaign work. Preserve `issue-r01`, its selected
native components, complete source accounting and frozen completion evidence.
The [handoff](docs/SCAN-RESTORATION-1984-11.md) explains the standalone check and
fresh reproduction commands. A later source correction or another issue is a
new scoped campaign. No further reading-room work is scheduled.

Preserve **`covers-r02`**, a separate issue-level cover set with **11 exact native
files**. Four full original JPEGs retain all supplied pixels, wear, stains,
binding-edge loss and spine strips. The dedicated cover schema/exporter creates
no TOC article identities and changes no global donated/PDF cover selection.
Its 32 selected labels and eight front teaser groups have source rectangles and
glyph qualifications; advertisements are retained as rasters, with no complete
text-transcription claim. Source review corrected the inner-back spelling to
**고려시스템산업(주)** independently of the index's **고려씨스템산업** and widened
the diagonal anniversary annotation. Both earlier r01 export/rebuild directories
remain pinned.

At R59, the partial source ledger recorded **205 selected article-source images, four
covers, 16 advertisements/publisher sales notices, one TOC/credits/colophon
image, three unlisted contest notices and 17 pending images**. All 246 master
hashes and unique identities pass. Three two-image advertisement spreads remain
explicit; printed folios and canonical body ownership were not invented.
Those seventeen pending images prevented a final source-accounting claim until
R60 disposed them. The R59 actual
cover/disposition and accounting audits reject **25 + seven damaged cases**.
All 59 earlier catalog packages/evidence, six headings, global covers and four
saved readers are preserved. **63 private evidence files** are frozen. Fresh
**214 PDF, 48 JPEG/recognition/assembly and seven cover tests** pass: **269** total.
The new 36-file implementation baseline adds the cover contract/exporter/tests
and updates restoration command documentation. Both shared plans stay unchanged.

Preserve complete **광고색인**, actual **240**, as `advertisement-index-r01`:
**21 exact native files**. Its two source columns contain 25 advertiser rows /
50 cells and 28 reference tokens: 25 numeric folios and three cover-face codes.
Three entries retain two comma-separated folios. Advertiser/reference ownership,
source column/row provenance, the original tree and the separate upper
advertisement exclusion remain explicit. Native tabs are an editorial projection
of dotted leaders; exact dot counts, target accuracy and external company
identities are unverified. Do not modernize historical names or infer targets.
All three original OCR outcomes, four pixel checks, 14 ZIP members and 48 damaged
native/source cases pass. **68 private evidence files** are frozen; all 58 earlier
selected packages/evidence and four saved readers remain intact. Shared code
and plans are unchanged; the R55 262-test baseline was rehashed and reused.

Preserve complete **복덕방**, actual **226–228**, as `classifieds-r01`: **62 exact
native files**, 54 logical notices in the source's three categories. Keep 51
printed phone occurrences, 52 price fields, three grouped notices with separately
priced offers, conditional handover prices and exchange add-on money. Four
notices cross columns/pages. Three following-contact scopes remain unresolved;
do not fill, deduplicate or modernize them. The separate advertisement below the
section on 228 is excluded.

Preserve complete **Q&A**, actual **229–231**, as `qa-r01`: **124 exact native
files**, six exchanges with question-sender roles, 40 printed catalog rows /
120 cells and four original figures. Catalog/menu rasters, captions, inverse
glyph candidates, source prompts, filename variants and typed technical
specifications remain independent of presentation. Preserve the greedy
example's quantities, fractions and reported totals without inventing a printed
table or repairing source claims. No commands or programs were executed.

Together these packages pass **186-file exact rebuilds, 47 pixel checks and
94 damaged native/source cases**. All 41 original OCR outcomes are retained;
three empty stylized headings have source-compared transcriptions. No extra
recognition or engine switch occurred. **517 private evidence files** are frozen.
All 56 earlier catalog packages/evidence, six heading classifications, four saved
readers, shared implementation/plans and runtime inputs remain intact. The
unchanged **R55 262-test baseline** was rehashed and reused, not freshly rerun.

Preserve complete **메아리**, actual **222–224**, as `echoes-r02`: **126 exact
native files**, two signed contributions and three independent program contexts.
Keep 119 Hangul-sort physical rows / 99 logical units, forty hex rows / 320 bytes,
sixteen FC-100 BASIC units, glyph candidates, both grouped phoneme examples,
six DATA groups, printed cross-issue references, adaptation/usage claims and
save/dump endpoint disagreement. Printed repeated 2140, reversed 2910~2210,
ampersand-like 3000 and uncertain source bytes remain explicit.

Preserve complete **디버깅 룸**, assigned **225**, as `debugging-r03`: **78 exact
native files**, six directed old/replacement errata, four numbered disk-use
notices, launcher dependencies, boxed control keys, support-file roles and the
RAM requirement/exception. Retain printed replacement **3090**, both PLAY forms,
source bracket direction and the separate right-side advertisement exclusion.
The illegible folio and inferred correction-target year remain qualified.

Together these packages pass **204-file exact rebuilds, 48 pixel checks and
80 damaged native/source cases**. All 45 initial OCR tasks completed once; one
changed-crop repair widened clipped graphics comments, with original results
and recognition-map pins retained. No unchanged successful OCR was repeated.
Three earlier unselected native exports remain pinned through source-provenance
and reference refinements. All 54 prior catalog packages/evidence, six heading
classifications, four readers, 33 implementation files and shared plans remain
intact. The unchanged **R55 262-test baseline** was rehashed and reused, not
freshly rerun. Never execute frozen checkpoint helpers.

Preserve complete **정보 레이다**, actual **127–137**, as `information-r01`:
**611 exact native files**, including **602 embedded segment files**, 25 report
owners, 115 paragraphs, 119 source blocks, eight original figures, 143 raw OCR
records and 151 region crops. The opt-in `regional-news-v1` restoration adapter
retains six tables / 815 cells, blanks/rank/ditto/roster/specimen ownership and
both MIC joins. Resource-bar observations bind the exact **1958×1371** review
raster and page-to-crop transform, separately from the native OCR scan; extents
remain approximate and exact X counts unknown. Foreign subsections, source
claims, sequences, ratio/translation/attribution scopes, qualifications and the
closing emblem remain explicit. Domestic/foreign is a new category, with no
paragraph join. All **151 pixel checks, 98 damage cases and 262 fresh PDF/JPEG
regressions** pass. The PDF helper filename collision caught by the first
regression run was corrected by restoring the existing helper exactly and using
a separate JPEG adapter; failed attempts remain recorded. All 53 prior catalog
packages/evidence, six heading classifications, four saved readers and shared
plans remain intact. Never rerun frozen checkpoint helpers. No new OCR or reader
implementation/build work was done.

Preserve final **133–137** as `information-b-r01`: **277 exact native files**,
ten reports, eleven subsections, sixty paragraphs, 356 numeric/Latin fields,
four delimited literals, 22 specification groups, ten attributed claims and
33 occurrence qualifications. The four European developments and three Siemens
measures are independent source sequences. Retain translation roles/directions,
ADPCM stages and literal **1/2~1/2.7** endpoint order, BiCMOS load/performance
claims, keyboard dispute and FMB word/character units. Preserve both unclosed
quote delimiters and original unit/model/name/word variants. The original closing
emblem has no invented caption or lettering. All **68 pixel checks** and
**107 damaged-source cases** pass. All thirty implementation pins are unchanged;
the R52 **260-test baseline** was rehashed and reused, not freshly rerun.
The 591-file R54 evidence set is frozen; never rerun its checkpoint helpers.

Preserve domestic **127–132** as `information-a-r01`, including **15 news items,
55 prose paragraphs, seven original figures, six tables / 815 cells**, the
three-officer ASOCIO roster, **42 award occurrences**, all category/rank/ditto
relationships and four separate HANIT print specimens. **405호 / 406호 / RM405**
remain distinct occurrences. The four DWCPM output panels keep metadata, header
groups, 77 data rows / 596 cells / 29 blanks, totals, twenty bar observations
and source continuation notices. Do not invent continued sample rows, exact
output bytes, X counts or printer-mode identities. Preserve the MIC source order
**130/131/130** and both **PROCESSOR-32** joins, with the stale original map cue
explicitly qualified. Retain original **4KB**, **그바이트**, **10말**, historical
contacts and source count/name disagreements. All **325 files** reproduce;
**83 pixel checks** and **104 damaged-source cases** pass. All thirty shared
implementation pins are unchanged; the R52 **260-test baseline** was rehashed
and reused, not freshly rerun. The 718-file R53 evidence set is frozen; never
rerun its checkpoint helpers.

Preserve complete **232–239** of **읽을거리 : 통합 소프트웨어** as `integrated-r01`,
with immutable `integrated-a-r01` and `integrated-b-r01`. All **288 native files**
reproduce exactly, including **280 embedded segment files**. The opt-in
`regional-survey-v1` assembly contract retains **104 paragraphs, 15 sections,
five product profiles, 206 numeric/Latin fields, nine quoted literals, nineteen
qualifications, six attributed quotations and 448 typed identities**. The
Starburst profile contains ten source paragraphs across its preserved bodies;
the 237/238 boundary is a new paragraph after **단 dBASE II와 슈퍼캘크는 예외이다.**
The 237 caption's **메니저** explicitly targets the 238 heading's **매니저**;
neither spelling nor caption ownership is normalized. All 33 final source claims,
conditional features, anticipated requirements, OEM packaging alternatives and
original illustrations/closing emblem remain intact. All **69 pixel checks**,
**96 damage cases** and **260 fresh PDF/JPEG regressions** pass. Shared plans
and all three reader snapshots are unchanged. Do not rerun frozen checkpoint
scripts; no reader rebuild or new OCR is included in this assembly.

Preserve final **238–239** as `integrated-b-r01`: **73 native files**, **30 prose
paragraphs**, three section records, **33 source claims**, three feature groups,
three anticipated requirements, two program examples, three attributed claims,
one cross-column quotation, two Mailmerge occurrences, two record-transfer
stages and two alternative OEM packaging routes followed by delivery. The
packaging routes are alternatives, not jointly required sequential stages.
The source's **195/595 dollars**, **4 lines**, **two floppy drives** and **192K**
remain historical claims. Preserve separate **어시노 / 어지노** occurrences,
the duplicated **인터페이스는 매니저는**, **고유용**, local program-name candidates
and all nine qualifications. Retain the original closing emblem without
invented lettering or caption. All **17 pixel checks** and **121 damage cases**
pass. The immutable final segment stays partial in isolation; R52 selects the
checked whole article separately.

Preserve opening **통합 소프트웨어**, **232–237**, as `integrated-a-r01`.
Observed metadata is **읽을거리**, **마지막 회**, title **통합 소프트웨어** and
editorial credit **편 집 부**. The source starts with numbered section **3**;
do not invent or renumber earlier sections. All **207 native files** reproduce
byte for byte. Native records retain **33 blocks, 74 paragraphs, 12 sections,
five product profiles, 172 numeric/Latin literals, eight delimited literals,
five attributed quotations, six Lisa components, eleven named commands,
27 measurement claims, three conditional transfer claims, four prose workflow
stages and seven comparisons**. The three original illustrations keep their
captions without invented functional diagrams or exact vector replacements.
The 237 caption's **메니저** names the Interface Manager section on 238; keep
this forward reference and the distinct **매니저** heading spelling explicit.
All **52 crop checks** and **116 damage cases** pass. Ten source qualifications
retain historical spellings/wording and proper-name candidates; dates, prices,
specifications and behaviors remain source claims. Preserve immutable sources,
OCR and both dated reader previews. The unchanged 258-test R46 baseline is
rehashed and reused, not freshly rerun.

Preserve complete **사운드 키보드**, `maso-1984-11-toc-0031`, on **218–221** as
`sound-keyboard-r02`, with award **프로그램공모 우수상**, platform **애플 컴패티블**,
byline **김 성 환** and affiliation **영도중학교 재학**. All **124 native files**
reproduce byte for byte. The four source 6502 variants remain separate despite
repeated 0300 addresses: **138 physical/logical rows**, **552 source fields**,
**543 nonblank literal fields** and **302 printed object bytes**. Listing 2's
two 17-row panels keep one context. Both source flowcharts retain **18 nodes /
18 edges**, four printed branch labels, 23 side annotations and **43 literal
labels**. Four prose figure references, seventeen listing references, eleven
command occurrences and the stated variant-4 combination retain native source
bindings. Keep the 219 displaced line's original position and explicit selected
logical order; its compositor cause is unknown. The unrelated 219 advertisement
is excluded from article ownership. Preserve seven qualifications, including
flow **FD18 / FD1B**, the damaged final listing-4 operand, independent prose
**9E91–9E93**, punctuation and unverified original encodings/execution. All **31
crop checks**, **114 damage cases** and independent 138-row pixel recount pass.
The first passing candidate remains preserved; r02 adds native references while
keeping 120 other files and all text/listing/asset/OCR bytes exact. The unchanged
258-test R46 baseline is rehashed and reused, not freshly rerun. Both dated
review previews remain at their existing R46/R47 snapshots.

Preserve complete **SPC-CLOCK**, `maso-1984-11-toc-0030`, on **212–217** as
`spc-clock-r01`, with observed award **프로그램공모 최우수상**, subtitle
**오차가 거의 없고 알람기능까지 갖춘 아날로그 시계**, platform **SPC-1000** and
byline **정 지 윤**. All **168 native files** reproduce byte for byte. Its four
contexts retain the monitor patch, Z80 listing, autoload BASIC and analog-clock
BASIC separately: **383 physical rows / 354 logical units**, including **305
assembler rows / 288 numbered units / 17 object continuations**, **70 BASIC
rows / 58 numbered units** and **eight monitor rows**. Preserve **551 assembler
object bytes**, **64 monitor bytes**, **35 symbol/address bindings**, **144 table
cells**, eight split BASIC tokens and all original source qualifications. The
flowchart retains **13 nodes / 14 edges**, distinct RETURN occurrences, two
junctions and six printed edge labels; do not add a YES label to the unlabelled
36H=60 downward branch. The raster clock retains its three hands and text labels
without invented tick counts, vector reconstruction or measured accuracy.
All **42 crop checks**, **117 damage cases** and independent exported-pixel
recount of **305 assembler rows** pass. The unchanged **258-test R46 baseline**
is rehashed and reused, not freshly rerun. Keep twelve source uncertainties,
including the autoload **&H69A0 / &H680C** glyph candidates, independent source
addresses and unverified encoded padding. Both dated review previews remain
unchanged; they continue to reflect their R46 and R47 selections.

Preserve complete **MAX-PRINT**, `maso-1984-11-toc-0027`, on **206–208** as
`max-print-r01`, observed subtitle **텍스트화면과 그래픽화면의 장점만 보완** and
byline **SPC-1000 / 황 건 순**. All **87 native files** reproduce byte for byte.
Its one Z80 listing retains **212 physical rows**, repeated comment addresses,
**1,272 assembler fields**, **278 independently printed object bytes** and nineteen
source-symbol bindings. Keep the two captioned BASIC examples and uncaptioned
middle **250–300** panel as three distinct contexts, totaling **36 rows**. The
middle panel's owner remains unset; do not join it by row-number or syntax
plausibility. Three printed listing captions keep their actual frame owners.
The color table retains ten cells. The source byte/color diagram retains its
hatching, blank slots, horizontal/vertical elisions, four two-bit cells and legend;
printed **191** remains unchanged. All **21 pixel checks** and **84 damage cases**
pass. The unchanged **258-test R46 baseline** is rehashed and reused, not freshly
rerun. Keep all twelve local uncertainties, including source address/byte glyph
candidates, and the original wording; no execution or encoded-byte claim is made.

Preserve complete **198–205** of **애플 EPROM 프로그래머의 제작** as `eprom-r01`,
with immutable `eprom-a-r03` and `eprom-b-r02`. All **280 native files** reproduce
byte for byte, including **271 exact embedded segment files**. Scoped flow/circuit
identities and mixed coordinate owners remain explicit. The opening POKE command
and final program retain separate contexts and exact source bytes. The **더 / 욱**
logical paragraph continuation across 201/204 retains both frozen source blocks
and intervening figures. Printed figure 4 is qualified by its actual caption;
reference 5 and the uncaptioned circuit remain unresolved. All **68 pixel checks**,
**89 damage cases**, **11,101 coordinate comparisons** and **258 fresh regressions**
passed. The opt-in `regional-literals-v4` assembly contract retains older behavior.

Preserve final `eprom-b-r02` on **202–205**, including the clockwise source views
on 202/203, three flowcharts and R/W connector pairs, 51 circuit components/symbols,
243 printed fields, 175 endpoints and 65 source wire groups. Host and EPROM address
labels remain distinct. Keep bus elisions, unnumbered terminals, the unvalued LED
resistor and unmarked CE/D1 crossing qualified; do not complete them from external
pinouts. Retain 43 program units / 46 physical rows, three wraps, eight quoted
strings, five named REM sections, code token fragments and all five bibliography
entries. Source indentation and two blank display bands are metadata, without
original-byte claims. Preserve fourteen local uncertainties and original technical
wording. Figure 4 is observed; the circuit has no printed caption. Reference 5
remains unresolved, rather than receiving an invented caption.

Preserve immutable `eprom-a-r03` on **198–201**, observed title
**애플용 EPROM 프로그래머의 제작**, with bylines **이 우 빈** and **이 용 훈**.
Its 152 native files reproduce exactly. Keep the 28 unnumbered terminal labels
with three overbars and physical sides/rows, register header hierarchy and bit
groups, spanning A-port field and bracketed B bits 3/4, cross-section pointers,
block graph and timing arrows/loop. The two source **그림 3** captions, **RGM**,
prose **CS** beside pinout **CE**, original wording and nineteen local uncertainties
remain explicit. The 201 prose ends **더** and continues on 204 after the two
full-page diagrams; do not infer missing text from that layout. Reference
**그림 4, 5** requires the qualification above. No original device
operation, exact encoded bytes or full human proofreading is claimed.

Preserve complete **텍스트 화일이란?**, `maso-1984-11-toc-0024`, on **185–195**,
credited to **편 집 부** under **애플 컴패티블**, as `text-file-r03` and its
immutable `text-file-a-r02` and `text-file-b-r02` segments. All 456 native files
reproduce byte for byte, including 447 exact embedded segment files. Fifteen
reviewed prose/listing references retain their source evidence; the frozen marker
capturing “리스팅 3” within “리스팅 3190에서 3220” remains unchanged, with an
explicit containing context and checked 3190–3220 source-unit targets.
Final 191–195 retains table1's 54 cells, blank header, row group and footnotes;
the paired blocked/delimited record diagrams; and one printed program with
227 numbered units, 281 physical rows, fourteen REM-labeled sections, three DATA
strings and eight quoted map rows / 64 hex tokens. Keep the three cross-column
statements, split identifiers/destination digits, thirteen-selection/twelve-target
menu discrepancy, missing semicolons, FILENAMQ and SILICON VALLY. The selected
30-space BLANK$ literal follows source REM30; its original byte count and physical
allocation remain unverified, with the selected 15/15 allocation explicitly
editorial. Keep rule/quoted spacing and glyph alternatives without repair.
Preserve opening `text-file-a-r02` on 185–190:
the original slanted opener/photo/four diagrams, hierarchy/analogy arrows,
six blank file slots with second-slot hatching, 49 visual record slots with
stacked C-over-R labels and literal zero-like glyphs, eleven source command
formats and their physical wraps/alternative branches. Keep FILEANAME,
TEXT.SEQ, POSIT-TION, incomplete punctuation, original technical wording and
local glyph/handwriting alternatives. These are source structures without
recovered-byte or execution claims. The complete assembly preserves both source
segments and all 165 local uncertainties without fresh OCR.
Preserve complete 비지캘크 한계의 극복
on actual 180–184: eighteen grids, 615 source cells including 45 blanks and thirty
formulas, printed labels, separator bands, six boxed inputs, six block-range
rectangles, eleven command sequences and their formula/file/state relationships.
Keep source373/A2/Visi-um/circled1 discrepancies, difference values, final
C18/D18=32/52 and local glyph candidates. Circled return marks and plain R remain
distinct source displays; no missing filename return, recomputation or replay.
The selected r02 corrects an assistant review-note error: E5=218 agrees with the
printed inputs. All 615 source cells and article text are unchanged from r01;
the first package and evidence remain frozen. All 212 native files reproduce
exactly; 63 pixel checks, 58 negative cases, 38 earlier selected packages/evidence
and frozen r01 preservation pass. Shared implementation and operating
plans remain unchanged; the 249-test baseline/logs are rehashed and reused.
Preserve complete ISAM
on actual 174–179, its two separate printed listing contexts and exact source
1~630 replacement relationship, original diagram records/header groups/blank
slots/ellipsis bands/link paths, five operations/fifteen steps, seven variable
definitions and 28 algorithm references. Keep original PART$/PART, average40,
PRINT IE at listing1/914, repeated NEXT statements, Division reminder and local
letter/number alternatives. The repeated student name is 강부옹 in both tables;
earlier misread candidates remain preserved. Its 178 native files reproduce
exactly, all 46 pixel crops and 53 negative cases pass, and 37 earlier selected
packages/evidence remain exact. No shared implementation changed; the R38
249-test baseline/logs are rehashed and reused, not freshly rerun. Preserve complete
어음 거래 관리 on actual 169–173, including separate MENU/LIST1/LIST2/LIST3
contexts, repeated source numbers/routines, the same2000 column continuation,
record/control definitions, original prose/load-name/punctuation discrepancies
and 97 local glyph/blank-count/zero-O alternatives. Its 148 native files reproduce
exactly; all 34 pixel checks, 53 invalid cases and fresh 214 PDF / 35 JPEG tests
pass. Two disjoint crop repairs retain all original recognition. Optional exact
note dispositions qualify only annotations outside a reused bundle's scope;
selected notes, geometry and source metadata retain strict matching.
Preserve complete
의료보험 수가계산 on actual 160–168 and both immutable segments. Its 122 native
files reproduce exactly; all 26 pixel crops, 44 negative cases and fresh
214 PDF / 34 JPEG-recognition-assembly tests pass. The opt-in observed numbered
join preserves spaced BASIC numbers and physical wraps without inferred missing
instructions. Keep all 52 retrospective entries, 120 report cells/metadata,
272 logical units / 383 physical rows, DATA and source relationships, original
22000 and 22530/22532 prose disagreements, and 34 local alternatives. Original
encoded bytes and execution remain unverified. Shared OCR/PDF plans are unchanged.
Preserve complete 전산개발 시스템 연구
on actual 154–159, including all original layouts/ruler bands/blank fields,
seven-column I/O grids and their unusual value placement, two flow graphs,
report/screen examples, evaluation cells and local alternatives. Its 212 native
files reproduce exactly; all sixty crops and 54 invalid structural cases pass.
No shared code changed; the unchanged 246-test R33 baseline was rehashed and
reused, not freshly rerun. Preserve complete
리스즈트 on actual 140–153 and its three immutable source segments. The qualified
opt-in `structured-formatted-v1` mode retains multiple code blocks per program,
original formatter annotations and a same-number logical fragment join. Its
independent 425-file rebuild, all-source-record audit, 101 pixel checks and fresh
214 PDF / 32 JPEG-recognition-assembly tests pass. Keep both program identities,
107 DATA strings, original diagrams, definitions/qualifiers, three control-display
alternatives and both source reports; the 187 logical / 643 physical row counts
are source observations, not execution or recovered-byte claims.
Preserve source formatter output without inventing control bytes or executable REM/colon
tokens or normalizing printed anomalies. Preserve complete 수학을 통한 논리학습 on actual 110–115,
including fraction/root grouping, long-division notation, repeated exercise terms,
four independent source programs and local uncertainty. Preserve complete
깡통이 통-통-통 on actual 102–104, including the cross-column explanation cell,
independent paired-grid observations, all DATA occurrences and original prose/
listing mismatch. Preserve complete 로즈런너 on actual 93–101, its three source
contexts and all immutable segments/evidence. The explicit address join and v2
coordinate projection are qualified; frozen v1 packages remain reproducible.
Preserve complete 배고픈 거미 on actual 90–92,
including the numberless incoming 1270 fragment, selective 2470 explanation,
original sprite groups, numeric groups, macro strings and local uncertainty.
Preserve complete 컨닝 on actual 86–89,
complete 아기펭귄 on 78–85 and both immutable segments, including the same-unit
3240 join, all uncertain graphic runs, continued cells and original source relationships. Original segment
exports, frozen evidence and OCR map/settings bindings must remain exact.
November now has thirty-four complete article packages, no partial articles, six non-owning
headings and no unclassified entries. Complete Feature II on 40–58 retains three
unified program identities,
both split source groups and all original diagram relationships.
Preserve complete Feature I on 18–39 and its four original segments.
JPEG assembly is now integrated and checked; use the same source/structure and
fresh native rebuild gates for later long articles. Whole-issue export and the
final November completion audit passed R61; all earlier bounded batches remain
historical evidence.
R01 delivered the editorial; R02 Bit
Pattern; R03 the complete four-page Apple FORTRAN installment with separate
compiler/output/symbol contexts and an original plotted figure; R04 the two-page
contest commentary and nine-entrant table; R05 the three-page final Basic
Techniques installment and its six code examples; R06 six source-backed group
classifications; R07 the opening six-page Feature I segment with typed table and
assembler fields, source-linked BASIC wraps and original figure labels; R08 the
next six-page segment with three independent assembler listings, annotated
monitor/carry examples and structured source diagrams; R09 the next six pages
with literal mathematical occurrences, colour/address tables, two complete
assembler listings, an independent BASIC example and observed dot grids. November remains
in progress. R10 preserves the final four pages, original monitor/table examples,
and source-linked dot-size/grid structure. One targeted text-crop repair added
optional region selection and disjoint evidence reuse to the shared PDF/JPEG
pipeline, with 225 regression tests and both shared plans unchanged.
R11 assembles complete Feature I with projected typed indexes, exact source
relationships and the 29/30 sentence join. All 650 native files reproduce;
229 shared tests pass. Whole-issue export remains to be checked before first use.
R12 restores Feature II's opening six pages with 156 header/data cell positions,
five spanning octave labels, 126 numbered code units, twelve mathematical
occurrences and three original diagrams. The flowchart records 35 observed nodes
and 45 connectors without execution-based repairs. All 192 native files reproduce
exactly; four local glyph uncertainties and the outgoing listing continuation
remain explicit. Shared implementation and both shared plans are unchanged.
R13 preserves the next six pages: GOODMUSIC's final 53 rows, its independent
timing excerpt, MINI ORGAN prose and three original figures, and the first 116
rows of its character-definition listing. Typed structures retain 1,279 source
fields, 322 data literals, ten label-delimited data groups and 168 figure labels.
The two flowcharts distinguish printed shapes, connector junctions and routine
expansions without execution claims. All 152 files reproduce; nine local glyph
uncertainties and the open program/data-group continuation remain explicit.

R27 completes 로즈런너, actual 93–101, by joining the original monitor address
boundary explicitly while keeping setup, BASIC and monitor contexts distinct.
The v2 source-index projection handles the new coordinate/graphic/caption forms;
frozen v1 assemblies retain their original conventions. All 143 native files
rebuild exactly, all 32 source crops pass pixel checks, all 25 earlier packages
still validate with exact bytes/evidence, and 242 shared regressions pass.
At R27, November had 14 complete articles, no partial articles, six non-owning
headings and 20 identities awaiting disposition. R28 then completed 깡통이 통-통-통
on actual 102–104; final counts and handoff are listed above. All canonical
outcomes, covers/source accounting and whole-issue export/rebuild are now
complete within the documented scope; the reading room remains a sample
presentation.
