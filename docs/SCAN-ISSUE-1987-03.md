# 1987-03 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 2 |
| Source file entries checked | 980 |
| JPEG entries | 488 |
| Duplicate JPEG copies omitted | 244 |
| AppleDouble sidecars omitted | 490 |
| Donor text files retained | 2 |
| Distinct JPEG masters | 244 |
| Images in proposed reading order | 244 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 6 |

Working masters occupy 2,085,574,307 bytes (1.94 GiB).
Source filename range: 1–242.
Filename gaps: **207, 208**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 244 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover and sampled page footers identify March 1987. Four cover faces were checked separately in the shared cover preview.
- Source filenames 207-208 are absent, consistent with the donor note about a damaged postcard at that location. The next available boundary scan has printed number 209. No missing postcard sides were fabricated.
- All 244 retained images were included in the viewed overview. The contest illustration in the body resembles the cover design but remains a separate image; all nonidentical scans were retained.
- No additional gross ordering anomaly was apparent. Six enlarged printed numbers match their filenames; advertising and title-page crops without confirmed numerals remain unset.

Donor note summary: The donor reports damage to the postcard at 207-208. Neither numbered source file is present. Both copies of the original note are retained unchanged.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 60, 90, 180, 209, 210.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-03`.

- [Working-set README](../archive/scans/1987-03/README.md)
- [Page list](../work/scan-restoration/1987-03/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-03/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-03/review.json)
- [Extraction manifest](../archive/scans/1987-03/manifest.json)
- [Fresh verification](../archive/scans/1987-03/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-03-recipe.json)
- [Result record](../metadata/catalog/scans/1987-03-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-03
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## Paper listing logical-line pass

The March 1987 article transcriptions contain 312 code items across 16
articles. This counts transcription blocks. One program can span several
blocks, and diagram or prose examples require separate review.

The first 24 exports cover the mapped code items in articles 0008, 0013,
0016 and 0020. The three birthday programs in 0008 each follow a single
BASIC line-number sequence across several scan regions. In 0016, the editor
assigns successive line numbers to the three rows of the sentence beginning
“Please check the spreadsheets”. Keep those breaks in the input and display
examples. In 0020 the hypocycloid and epicycloid programs are separate
listings. Their platform adaptation notes remain in the article captions.
All 24 files matched the generated reader entries byte for byte. The March
pass and its browser copy check remain open.

Articles 0010, 0017 and 0023 bring March to 43 exports across seven
articles. The four MSX assembly listings keep their source statements.
In Listings 1–3 the four object-only rows after the message declaration
encode the remainder of the same string. The archived transcription
retains those rows and the assembler's address and line columns.

On page 190 the SQL example breaks after the dot in tbl_B.fld_B1.
Explanation ③ identifies both the table and the field. Join with no
space and omit the three explanation numbers from the query export.
On page 191 the semicolon in the dBASE example explicitly continues
its command onto the next row. Keep that break. In the Pascal article
the combined program on page 227 has an opening comment before the
typed constants with no printed closing brace on that line. The export
preserves that reading. All 43 files matched their generated reader
entries. Nine articles with code blocks and the volume browser check remain.

Articles 0009 and 0011 bring the March pass to 84 exports across nine
articles. In the 6502 BIT lesson, Figure 5 shows how starting at 0300
or 0302 changes the interpretation of the same bytes. The monitor views
keep the entry addresses. The corresponding assembly example preserves
DFB $24 on its own line before SEC.

In the Turbo Prolog lesson, Figure 3 on page 90 names three files and
draws arrows between their include directives. Each box has its own
export, including the incomplete scanner clause. On page 92 the project
filename labels the single content row, main+sub+. Program 2 on page 93
switches languages after the C function's closing brace. The C routine
and the Prolog caller have separate downloads. Printed quotes, omissions
and punctuation remain as transcribed. All 84 exports matched the
generated reader text. Seven articles with mapped code items remain.

The DOS assembly lesson (0015) has two DEBUG transcripts, annotated
walkthroughs and a final CLEANUP source listing. The arrows, dotted paths
and bracketed placeholders explain the walkthroughs. The final listing
has its own assembly export. Eight examples drawn from the prose include
the DOS command lines and the program's deletion prompt.

In article 0022, the CP/M command that displays LIST4.TXT precedes the
Pascal program on paper. Its own export leaves Read_Disk starting at
its program declaration. The BIOS vector table retains both address
columns. Article 0024 exports TBDOS.PAS and MTSE.PAS under the names
in their captions. MTSE includes TBDOS and follows the reviewed sequence
of nine scan regions. The two keyboard examples are separate programs.
All 119 exports across twelve articles matched their generated reader
entries. Articles 0004, 0005, 0012 and 0014 remain, along with the
volume-wide figure and prose review and browser copy check.

Articles 0012 and 0014 bring the March pass to 202 exports across
fourteen articles. The FDT example defines TEST1 on one line. Its
definition has a Forth download, and the compilation address, invocation,
ten printed A characters and stack report form a separate transcript.
The multi-line definition template retains the C continuation prompts.

The Hercules display driver has sixteen numbered listings. Each export
follows its listing across the mapped columns and pages. Listings 12
and 13 are font dumps with 240 and 98 successive 16-byte address rows,
respectively. On page 155 the standalone wording 옛한글. labels the
first mapping table in Listing 6. The assembly download begins that
table with eoh_map. All 202 files matched their reader entries.
Articles 0004 and 0005, the figure and prose review, and the browser
clipboard check remain.

Article 0004 adds 42 exports from the first utility collection. The
condition-check example wraps BASIC line 10 immediately after the plus
sign. The scan shows the continuation beginning with 0.1 and the next
statement numbered 20. Join with one space and keep the later RUN and
two output rows in a transcript. The unusual printed CALL 809I remains.
The assembly exports retain source labels, including JUMP1 and JUMP2
beside the Insert Key listing's object bytes. Numbered comment wrappers
and the assembler's object-file notices remain in the archive.
All 244 exports across fifteen articles matched their reader entries.
Article 0005 and the volume-wide checks remain.

The second utility collection (0005) adds 50 downloads. The BASIC
finder's expanded loader wraps through both its POKE expression and
its encoded REM payload. The compact loader independently confirms
every payload character across the joins. In the labeling example,
line 1190 continues through GOTO and ELSE, as the adjacent version
of the same conditional confirms. The line-generator examples each
separate the input program from the subsequent RUN and LIST session.

Fourteen further exports recover examples embedded in prose, including
the variable-pointer results, quoted and unquoted finder arguments,
and EDLIN commands and responses. All 308 exports across the sixteen
articles matched the generated reader entries. All 308 passed the
reading-room download, selection and clipboard check.

The April 1987 bulletin (article 0031) supplies additional evidence for
March. It corrects source rows 1 and 14 in Bank DOS and the page 236
column order and two statement positions in MTSE.PAS. The separate
erratum readings still need reconciliation against the March exports
before closing the volume pass.

The April bulletin reconciliation finishes the March 1987 logical-line
pass. Bank DOS has a separate erratum export with HANDSOME on source
row 1 and $AED0 on row 14. The sector editor already follows the
bulletin's page 236 column order. Its erratum export moves the extra
begin from the display loop to the dump procedure and moves the start
label immediately before files_screen in the files procedure. Each
corrected file links back to its March source and the April notice in
the logical-line manifest. All 310 exports across the sixteen mapped
code-bearing articles matched the generated reader text, download
and browser clipboard. These checks establish text fidelity.
