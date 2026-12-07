# Restore logical lines in source listings

This plan covers listings transcribed from scans and page-image PDFs. CD restorations serve as verification material for paper-derived content.

The deliverable is copyable code with the line boundaries of the program. The unit of review is a listing within an article. A listing can cross columns or pages. Code, commands entered at a prompt, sample output, and captions can occur together and require distinct boundaries.

## 1. Inventory the restored listings

Build a manifest by volume, article, listing, language or dialect, and source used for that listing. Locate the canonical transcription, existing logical-line links, and the reader or export path that emits its text. Count each listing once across repeated builds. Record unknown languages and missing source evidence. Use the actual source of a passage when a volume has both CD and paper witnesses.

## 2. Classify printed boundaries

Check the printed rows, column reading order, listing identity, and language syntax. Reuse reviewed physical-row links where available. Keep the original rows in the transcription or indexed source. For an adjusted break, link both sides to their ordered page regions and record the exact replacement, including spaces.

Use three decisions. **Join** when the pieces belong to one logical line and the intervening characters are known. **Keep** for intentional source boundaries. **Uncertain** preserves the current break and records the question outside the code.

## 3. Pilot the decisions

Start with April 1984, 휴식의 시간, Listing 1. Check lines 210, 300, and 390 against the scans. Verify that the continued DATA values appear in order, every comma survives exactly once, and line 400 begins separately. Use a missing BASIC line number as a candidate signal. Include a numeric continuation, a genuinely unnumbered command, and a boundary between code and output in the review set.

Next, select a listing from a scan or page-image PDF in a language without mandatory line numbers. Record the expected logical text before implementing conversion. Include whitespace inside a string and a syntax-significant newline among the regression cases. Where the evidence cannot establish the intended text, exercise the uncertain outcome.

## 4. Emit and verify logical text

Apply reviewed joins when generating content from canonical inputs. Build plain-text exports and reader code blocks from the same logical text. A browser's visual soft wrap requires no text edit. For stored breaks, apply the exact replacement at the identified boundary. Avoid blanket trimming, space insertion, or punctuation repair. Preserve printed typos independently of wrap decisions.

Compare exported and copied code to the pilot expectations. Resolve every changed boundary back to the original rows. Check that repeated builds agree and that differences are confined to approved joins and their explicit transcription markers. Run the applicable package and export checks.

## 5. Roll out by volume

Extend the verified rules to new restorations and process existing listings by volume. Automate candidate discovery and proven format rules. Queue ambiguous boundaries for review. Report listings examined, confirmed joins, and unresolved cases. Close a volume's listing pass when every inventoried listing has a disposition, its available exports pass verification, and remaining uncertainties have source references for follow-up.

### April 1984 pilot result

Listing 1 of 휴식의 시간 has 33 numbered statements across four transcription regions. Visual review of the [first scan](archive/scans/1984-04/pages/page-071.jpg) and [second scan](archive/scans/1984-04/pages/page-072.jpg) confirmed the following decisions. Region identifiers resolve to column coordinates in the article's [map](archive/scans/1984-04/restoration/whole-issue/articles/0015/map.json).

| Decision | BASIC line | Source boundary | Operation |
| --- | --- | --- | --- |
| Join | 210 | list1-a → list1-b | Append the fragment beginning with the comma before 44. Preserve the printed trailing comma before line 220. |
| Join | 300 | list1-b → list1-c | Append the fragment beginning with the comma before 12. |
| Join | 390 | list1-c → list1-d | Append the fragment beginning with 24 immediately after the preceding comma. |
| Keep | 390 → 400 | Within list1-d | Emit a newline before the printed line number 400. |

Each join consumes the transcription's continuation marker and inserts zero characters. All 32 boundaries between numbered statements are retained. There are no uncertain inter-region boundaries in this listing. The existing reader items already encode the three joins and their ordered source regions.

Run `python3 tools/export_april_1984_listing_1.py` from the repository root to emit the UTF-8 BASIC listing to standard output. The exporter first compares all logical lines and region references with a replay from the four transcribed regions.

### CD1 pilot result

February 1989, C의 입출력 함수 및 수의 표현, [Listing 2](archive/cd1/reference/issues/1989-02/articles/8902082/index.html#listing-2). The extracted MASOCD.rtf stores six C source lines followed by a blank paragraph in topic 320, paragraphs 41–47. Each ends with an explicit RTF paragraph control. The two backslashes in the printf format string are hex-escaped characters in the RTF. Both survive as literal C source characters.

Decision for this listing is Keep throughout. No stored display wrap needed joining. The reader code block and linked text download agree byte-for-byte. Copying the selected code in Chromium at a 320-pixel viewport preserved every program line and omitted the final empty paragraph. GCC in GNU89 mode compiled that clipboard text, and execution produced the article's expected two lines, “I like” and “C Programming.” This check used the local CD reference reader and host C compiler.

Replay the source-to-reader regression with `python3 -m unittest discover -s tests -p 'test_cd1_logical_listing.py'`. It checks the extracted RTF span, restored paragraphs, downloadable text, and HTML code block.

### June 1987 paper C pilot result

Program 1 in C를 배우자(3) : C언어의 제어구조 occupies the boxed region `p1` on [page 22](archive/scans/1987-06/pages/page-022.jpg). The existing reader transcription already resolves both continuations. The [C source export](examples/scan-listings/1987-06/program-1.c) reproduces that code block byte for byte.

| Decision | Printed evidence | Export |
| --- | --- | --- |
| Join | A drawn arrow connects the displaced fragment `FOUR);` beside the declaration of x to the comma at the end of the PF macro above it. | Place one space and `FOUR);` after that comma on the macro line. |
| Keep | The LONG_MSG string ends its first printed row with a backslash immediately after `too`. The comment above explicitly describes the continuation. | Preserve the backslash and newline. C splices the rows, so the literal contains `toolong` without an intervening space. |

The archive preserves the arrow and its placement in the scan. Neither decision requires a line number. The regression in `tests/test_paper_c_logical_listing.py` checks both boundaries and compares the export with the reader text.

### April 1984 volume listing pass

The pass accounted for the 43 restored articles and seven non-owning TOC headings. All 188 mapped code regions in 35 articles have ordered assignments in the [April decision record](metadata/catalog/scan-restoration/1984-04/logical-lines.json). Eight article maps have no code region. The 92 generated files include 56 numbered BASIC exports, four Pascal or PL/I examples, and 32 text exports covering assembly, commands, transcripts, output, tables and mixed examples. Scope follows the restored listing regions. Inline prose examples, photographic screen labels and the unlisted contest-results table retain their article or volume dispositions.

Eight newly applied joins occur in the monitor byte record, PL/I POSTFIX loop header, database commands, and BASIC line 295 of 두더지. Two explicit Keep decisions retain database continuation delimiters and their newlines. Other numbered starts, assembler addresses, comment rows and source indentation follow the reviewed reader items. The existing multi-region joins in 휴식의 시간 and 카드 게임 remain represented by their reader item IDs and source regions. Recognized console prompts and run output embedded in BASIC listings are identified by their exact text in the decision record and omitted from the program exports.

Three source-boundary uncertainties remain. Article 0007 retains the hyphen in MOVE-MENT on line 1030. Article 0020 retains the indented speaker-example row after line 30, where the scan supplies no arithmetic operator. Article 0041 retains the display rows inside line 1100 because their original graphic bytes and spacing are unresolved. The generated index also carries the article restorations’ existing qualifications, including uncertain source readings unrelated to wrapping.

Run `python3 tools/export_april_1984_logical_lines.py` to generate the [local listing directory](work/logical-lines/1984-04/README.md). The exporter checks source pins, code-region coverage and reader-item order. The recipe and editorial decisions are retained in Git alongside the catalog. Generated exports, indexes and review crops belong under `work/logical-lines/1984-04/`; original scans, OCR and accepted restoration inputs remain in the volume archive. The pass verified repeat generation and matched both 휴식의 시간 programs to the emulator-tested pilot exports. Execution coverage is limited to the two pilot programs reported by the owner.


### Collection inventory

Run `python3 -m tools.inventory_logical_lines` to regenerate `work/logical-lines/collection-inventory.jsonl`. The initial sweep found 890 mapped scan article records and 784 PDF article records. It lists the source map and its code regions, PDF groups selected for export, pending group IDs and code blocks lacking a direct block or region link. Counts describe source records; a volume with both witnesses appears under both media. This inventory is a starting point for the volume review. Supplements, earlier article layouts, indirect unit links and code embedded in prose or figures require reconciliation with each volume's restoration plan.

### Collection reader coverage check · 2026-12-07

After building the volunteer reading room, run
`python3 -m tools.inventory_logical_lines --reader-audit`. The generated
`work/logical-lines/reader-inventory.jsonl` identifies each export by
volume, witness, article, native package, reader blocks, format and
digest. The check compares every export with its reader text, looks
for missing anchors and checks preformatted blocks for coverage.

The first reconciliation found that the normal reader build omitted the
April 1984 projection. It now includes all 92 April exports. December
1984 article 0020 now includes the initialization example, patch table
and Tiny BASIC interpreter across pages 189–204. The initialization
comment continues with REFRESH MEMORY. In the interpreter, the comment
at the page 189–190 boundary keeps its printed semicolons and newline;
the source index marks the continuation as deferred. The p203-left
comment ending MEMOF retains the archived uncertainty.

The check accounted for 7,351 exports in 1,010 article witnesses and
all 11,531 preformatted reader blocks. It also flagged 45 paragraphs
containing adjacent BASIC-like rows for editorial review. These include
genuine examples as well as data tables. Paragraph and figure review
remains open. Browser checks covered all 92 April exports and all 173
December 1984 exports after these changes.

The paragraph review recovered 40 BASIC examples in the February 1984
volume's article 0036, bringing that volume to 124 exports. The remaining
flagged paragraphs include multiple-choice program fragments, console
transcripts, and tables. Review each in article context before assigning
a source download. Figure review remains open.

In the March 1984 volume, article 0015 now has separate character-code,
conversion, and glyph examples. Both paper witnesses preserve the
syntax-error demonstration and the printed FC-100 line 60 punctuation,
including adjacent ampersands across a wrap in the DATA list. Article
0023's three DATA examples retain their printed omissions. The variable
labels beside them remain in the archive. The reader audit records the
two Centronics pin columns and the BASIC token lookup table as tables
and checks their text digests before applying those decisions again.

The adjacent-numbered-row paragraph review now accounts for all its
flagged passages. March 1984 article 0009 retains a separate 58-line
export of the annotated walkthrough in each witness. The May and July
1985 and August 1987 volumes add six exports, including a cassette
reload transcript and the example with three lines numbered 10.

The reader audit includes 12,830 figure records across paper witnesses.
Each record identifies its article, region IDs, caption, asset and exports
sharing a region. Captions and listing transcriptions can occupy separate
regions. For instance, the May 1984 article 0025 BIOS jump-table figure
has a separately anchored listing-1-bios-jump-table export. Figure review
must compare the article's listings, page evidence and restoration record.

The figure audit now records code regions enclosed by a figure on the same
source page and identifies their downloads. This links all 18 printed
panels of listings 1–14 in May 1984 article 0025, plus the COPY.SUB editor
screen. Each of the three pages of listing 13 points to its transmit
program, and each of the three pages of listing 14 to its receive program.
A region match locates a transcription for inspection. Figures with partial
overlap or transcriptions on another page still need article-level review.

September 1984 article 0030's mini-monitor now spans all 24 original
listing panels. Its catalog records the page 212 comment join, the page
217 quoted-string join, and a terminal login printed inside the page 213
data table. The identified listings in September articles 0032, 0033,
0034, 0040, and 0043 now have exports. Their original monitor rows,
maze cells, Korean BASIC statements, and assembly panels remain linked
to their printed regions. PROGRESS-PDF.md records uncertain glyphs,
eight unresolved telephone-directory breaks, and character substitutions
in the maze game. All 134 September exports passed the reader check.
The collection-wide figure review remains open.

### Collection boundary review from restored text

Use restored text and existing page evidence for this pass. For an
image-only dump, record Keep where row addresses and their progression
identify intentional boundaries. Open a scan when a specific boundary
remains ambiguous. Record Uncertain if the evidence is inconclusive.
Fresh OCR, byte transcription and CD restoration are outside this pass.

The reader inventory records one-based inclusive row spans under
`keep_addressed_rows` for exports and `keep_addressed_caption_rows`
for restored figure captions. Each interior boundary in a span is Keep:
the following row starts exactly after the preceding row's byte cells.
An address gap, mixed text or an unaddressed fragment ends this
automatic evidence chain. Other boundaries require their own evidence.
The entries retain the archive package, block or figure references.

The reader audit also records `keep_numbered_basic_rows` in paper-derived
BASIC exports. Each interior boundary separates two restored rows that
start with increasing line numbers and recognized statement keywords.
An unnumbered continuation, repeated number, or unrecognized statement
ends the span. These records describe boundaries in the exported text.
Existing article notes supply the evidence for joins within those rows.

The December 7 audit recorded 27,659 such boundaries across 1,387
exports, including separate editions of the same listing where present.
In the March 1987 volume, the captions for article 0004's `hang-loader`
and article 0005's `e03-sr-loader` each contain one numbered BASIC
statement followed by an editorial explanation of the quoted glyphs.
The caption break ends the listing in each case.

The reader audit checks prose blocks outside the exports for addressed
rows as well. The first pass found 202 Keep boundaries in 28 blocks,
including the two May 1985 article 0026 keyboard definition tables.
Each record includes the article package, block ID, region references,
text digest and inclusive row spans. These spans cover only the adjacent
addressed rows that satisfy the byte-count check.

The addressed-row check also recognizes eight two-digit cells followed
by a colon and a two-digit checksum. Only the eight data cells advance
the address. On the 7,652-export projection this established 24,630
additional Keep boundaries in 98 exports across 23 paper volumes.
A page heading, malformed row or address gap interrupts the span.

For Z80 disassembly with a four-digit address, hyphen, packed object
bytes and a recognized mnemonic, the reader audit measures the packed
field in bytes. The next addressed row must start exactly that many
bytes later. This establishes 698 additional Keep boundaries across
27 exports in seven paper volumes. It also links addressed spans in
the restored descriptions of September 1985 article 0001, figures
11 (second panel), 14 and 15, to their existing listing exports.
Instruction semantics and operand readings are outside this check.

For monitor rows with a 6502 mnemonic and one to three separate hex
byte cells, count those cells and compare the resulting next address
with the following row. This includes single-byte return instructions
with no operand. Comparing the old and new audit spans on the same
7,653 exports established 3,651 additional Keep boundaries in 132
exports across 30 paper witnesses. All previous addressed spans still
hold. The check establishes row boundaries without validating opcode
or operand readings.

Z80 listings also print the object bytes in separate cells and may
separate the address from them with whitespace or a colon. Recognizing
these forms added 2,487 verified boundaries in 57 of the 7,653
then-current exports across 24 paper witnesses. The same byte-count
test applies to both packed and separated fields.

In numbered BASIC exports, assignments also establish a statement
start. Recognize optional LET, a scalar or subscripted variable,
an equals sign and the start of its value. April 1984 article 0007
line 3025, for example, starts with an assignment to BP(K,1). The
increasing-number check still applies. Comparing both rules over
the same 7,654 exports added 18,688 Keep boundaries in 1,166 BASIC
exports across 38 paper witnesses. This records the boundary between
exported statements; a wrap inside either statement needs its own
source evidence.

The numbered BASIC check also recognizes display, graphics, sound,
file and control statements found in the exports, including LOCATE,
VTAB, PLAY, READ and RETURN. A numbered apostrophe comment or question
mark print statement can start a row, as can GOTO or GOSUB immediately
followed by a target number. Against the same 7,654 exports, these
forms established 21,301 additional Keep boundaries in 1,186 BASIC
exports across 38 paper witnesses. Numeric-only fragments still end
a span.

The BASIC line-number check also accepts a recognized statement directly
after its decimal label. Five additional Keep boundaries were verified
in the March 1984 scan of article 0042 (100DEFCHR$ followed by 200 PRINT),
October 1985 article 0035 (the comment at 1050), and December 1985
article 0025 (comments at 5 and 6). The October 1984 Invader 84 music
fragment beginning 64f64 still has no recognized statement start.

After generating the collection inventory and paper exports, run
`python3 -m tools.inventory_logical_lines --indexed-basic-audit`.
For PDF groups with integer labels on every indexed row, this compares
the whole ordered label sequence against each linked BASIC export.
The local indexed-basic-inventory.jsonl records the source index, export,
row counts and first differing row. Differences can arise from an export
spanning multiple groups or an intentional unnumbered row and require
review before editing.

For fixed-form Fortran, Keep the newline before a continuation marker
in column six. The reader audit records the one-based continuation row
when its preceding statement starts with FORMAT, DATA or DIMENSION,
including successive marked rows of that statement. The July, August,
October and November 1984 and September–November 1985 exports contain
43 such boundaries across ten listings. For example, October 1984
article 0019 uses T to continue the FORMAT for TAN, and November 1985
article 0041 continues a single FORMAT over two ampersand-marked rows.
These records concern line boundaries only.

Numbered BASIC assignments can also start with a Hangul variable name.
In September 1984 article 0032, Listing 1, the numeric assignments and
the string assignment to 성명$ continue the numbered sequence through
line 70. Require the same equals sign and value as for ASCII names.

The paired Korean and English BASIC examples in April and June 1984
also establish Korean statement starts. Recognize the printed command
as a whole word before whitespace, a colon or the end of the row.
The increasing line-number condition still applies.

Numbered BASIC statement starts also include the attested file, memory
and graphics commands such as LSET, FIELD, VPOKE, LABEL and PATTERN.
Recognize the complete keyword and require increasing decimal labels
on adjacent rows. In the 7,741-export build these forms and the other
added keywords establish 1,416 further Keep boundaries in 281 exports.

### DOS batch labels

Keep the break before a standalone colon-prefixed label when a GOTO
or conditional GOTO names it in the same restored batch file. Compare
labels case-insensitively. The reader inventory records the destination
row as keep_before_batch_labels. In February 1987 makeasm.bat the
printed GOTO ASMFAIL and :ASMFILE disagree, so this rule supplies no
decision for that label.

### Restored DOS batch export coverage

The 59 BAT exports from February 1987 through March 1995 contain 381
boundaries between exported rows. Compared each boundary with the
catalog's Keep passages, individual row decisions, or the exact input
range from the archived COPY CON session. These account for 379 Keep
boundaries. Six single-row files have no internal break.

The two remaining boundaries both have explicit Uncertain decisions
in the September 1991 catalog, article 0019, page 347. In each linker
example the last library name joins the linker command, while the
trailing blank row has no independently identified source row.
February 1987 article 0038 has a different layout: ze2.bat orders six
commands from the left column before five from the right. Its ten
resulting command boundaries are Keep.

December 1987 article 0007 contributes seven uppercase BAT filenames.
Their full-listing Keep passages cover all 72 internal boundaries.
These files are included in the totals above.

### Collection comparison of retained breaks by file extension

Grouped the reader exports by case-insensitive extension and compared
every internal row boundary with the catalog passages and individual
row decisions that the reader audit located in the exported text.
For the following extensions all retained boundaries have an explicit
decision, with no conflicting decisions or out-of-range row numbers.

`ada ads e eps for fth html inc ini l lisp logo mac mf mnu mod occ prj prn ps scr set sh sno sql st tex tss wrl`

These 243 files contain 4,803 Keep and 11 Uncertain boundaries.
The comparison concerns retained breaks. Removed breaks and archive
references are tracked separately in the listing records.

The reader inventory also identifies internal breaks in uniquely matched
catalog excerpts by the export row after each break. In November 1987
article 0023, l7a.lsp, the Keep passage ends inside the GetString prompt.
It establishes the starts of rows 15–17 even though its last row covers
only part of the joined prompt. September 1991 articles 0014 and 0021
each retain one Uncertain break before a trailing blank, at DEF row 11
and CONFIG.SYS row 4. The terminating newline adds no further row.
May 1984 article 0025 accounts for the three COPY.SUB breaks by the
four editor inputs and the matching TYPE output.

### Retained boundary coverage by article witness

The reader audit records how many internal export breaks have explicit
catalog row or passage decisions. It checks that every break is covered
and that Keep and Uncertain decisions agree wherever passages overlap.
In 424 of 1,024 article witnesses with exports, this comparison covers
all retained breaks across all their exports. Those 3,138 exports have
95,648 internal breaks, including 62 Uncertain. Other witnesses may
also have evidence from indexed source rows, excerpts or format rules.

May 1985 article 0023 accounts for 65 exports and 569 retained breaks.
The sole Uncertain decision preserves the break in the LINK usage
response before the final options and file argument.

Combining those decisions with the reader's checked format evidence
accounts for all retained breaks in 611 of the 1,024 article witnesses.
Their 4,104 exports contain 149,893 internal breaks, including 94
Uncertain. This adds 187 witnesses to the catalog-only comparison.
For addressed dumps and numbered BASIC rows the spans use export row
numbers. For printouts with joins the audit maps each surviving
physical break to the corresponding export row. An explicit Uncertain
reading takes precedence over a format-based Keep candidate. The 413
other witnesses still need reconciliation with the remaining evidence.

Including uniquely located catalog excerpts and verified COPY CON input
raises retained-break coverage to 629 article witnesses, comprising
4,401 exports and 155,984 internal breaks. In eleven September 1991
listings the archived review explicitly identifies only the final blank
as Uncertain. Their catalog passages include earlier rows to locate
the excerpt uniquely. The audit assigns that decision to the final
blank alone and verifies the passage against the end of the export.
All 7,756 exports passed the reader comparison.

The reader audit now replays the indexed PDF BASIC comparison and
matches each of its 478 exports by path. Increasing indexed statement
labels establish Keep spans. The 526 reviewed continuation breaks
retain their individual decisions, including 486 Uncertain. With this
evidence, all retained breaks are accounted for in 660 article
witnesses covering 4,462 exports and 160,028 internal breaks. The
remaining 364 witnesses still require reconciliation. The reader
comparison passed for all 7,756 paper exports.

Counted whole-listing Keep reviews account for 16,698 retained breaks
in 188 exports. The reader checks the explicit count against the
export's internal breaks and carries the catalog's reason into the
inventory. For example, the March 1984 scan command-format example
retains the separate DB name and DW handler directives. None of the
188 reviews conflicts with a located Uncertain decision. Coverage now
extends to all retained breaks in 691 of 1,024 article witnesses, with
333 still requiring reconciliation. All 7,756 reader comparisons passed.

Reconciled further whole-listing decisions with the reader. In 1,639
exports the stated number of retained breaks equals the export count.
Another 471 reviews explicitly keep every break and give the reason.
For example, December 1984 article 0012 figure 26 separates the
heading, its values and the successive addressed dump rows. Uncertain
byte readings do not affect those boundaries. All 2,110 reviews agree
with the other located decisions. Retained-break coverage now spans
815 of 1,024 article witnesses, leaving 209 to reconcile. All 7,756
reader comparisons passed.

In 37 BASIC exports the catalog specifies the count of breaks before
numbered statements or the count of separately numbered rows. The
reader matched 4,775 breaks to increasing labels after excluding
indexed continuation rows. This preserves individually reviewed
continuations even when their text begins with digits. The combined
evidence now covers all retained breaks in 834 article witnesses,
leaving 190 to reconcile. All 7,756 reader comparisons passed.

Further catalog counts specify screen breaks, surviving boundaries or
breaks between printed labels. Short examples sometimes spell out the
count. The audit compares these counts with the number of internal
export breaks and excludes counts stated only for rows or for a
subset of boundaries. It now matches 1,875 counted Keep reviews.
Together with the other evidence this covers every retained break in
862 article witnesses, leaving 162 to reconcile. All 7,756 reader
comparisons passed.

March, June and July 1984 and October–November 1985 numbered printouts.
Verified the numbered row counts in 14 exports and recorded all 2,157
retained breaks as Keep. The checks include the six blank rows in
TUNNEL and the four separately printed opening comments labeled 0 in
October 1985 article 0020. Rebuilt the five volume projections and
passed all 7,756 reader comparisons.

Retained-break reconciliation across the November 1983, August 1984,
May and June 1985, September 1991 and March 1995 volumes. Checked the
remaining 15 exports and accounted for 570 breaks. The May 1985 mark
listings preserve their title banners and the two cataloged Uncertain
continuations. The August compiler ordinals confirm the FORMAT
continuation in the triangle example. All 97 March directory records
have four tab-separated fields, including records with empty address
fields. Rebuilt all six volume projections. All 7,756 paper exports
matched the reader, and every retained break in these six volumes has
a disposition. Collection coverage reached 966 of 1,024 witnesses.

Collection retained-boundary reconciliation. All 7,756 paper exports
across 1,024 article witnesses now have a Keep or Uncertain disposition
for every surviving internal break under the reader inventory's catalog
and format checks. December 1992 DIR.C retains the unresolved break
within label 202. March 1993 TxtMenu.C retains the break ending the
line comment before TMenuCheckHotkey.

Figure-to-export reconciliation across paper volumes. The inventory
now associates every verified panel region with its export, including
220 October 1984 figures that lacked that association. When two region
IDs on the same article page reference the same SHA-256 image digest,
the figure also links to the export using that crop. This identified
81 additional figure records across 12 volumes, including six March
1984 article 0019 dump and screen-code panels. Regenerated the inventory
of 12,830 figures and verified that existing associations survived.

## Collection logical-line pass completed

The final inventory covers 7,756 paper exports in 1,024 article witnesses
across 43 dated volumes. The 3,794 scan and 3,962 PDF exports account
for 289,995 Keep and 923 Uncertain internal boundaries after joins.
Each regenerated export matched the reader projection and its audited
digest. The production reader build, full volunteer reader package
check and eight logical-line regression tests passed.

The mapped-region reconciliation in PROGRESS-PDF.md includes the
image-only listing panels and the dispositions for annotations and
reference material. The figure inventory retains the archive links
for these decisions. The September 1984 애플 한글 dump retains all
1,088 addressed boundaries and its two unverified glyph notes.
CDs served as verification material. Future paper restorations can
reuse the same review and export checks.
