# 1985-04 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 3 |
| Source file entries checked | 1080 |
| JPEG entries | 540 |
| Duplicate JPEG copies omitted | 270 |
| AppleDouble sidecars omitted | 540 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 270 |
| Images in proposed reading order | 270 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 9 |

Working masters occupy 2,468,743,060 bytes (2.30 GiB).
Source filename range: 1–266.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 270 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover visibly identifies April 1985. All four cover faces were checked separately in the shared cover preview; existing edge wear was retained unchanged.
- Ordinary source filenames run continuously from 1 through 266. Source slots 265-266 contain payment/subscription forms and remain in source order.
- All 270 retained images were included in the viewed overview, including long machine-code and program-table runs. Similar appearance alone was not used to remove any scan.
- No additional gross ordering anomaly was apparent. Nine enlarged printed numbers match their filenames; unnumbered sample crops remain unset.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 60, 90, 120, 150, 180, 210, 245, 246.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1985-04`.

- [Working-set README](../archive/scans/1985-04/README.md)
- [Page list](../work/scan-restoration/1985-04/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1985-04/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1985-04/review.json)
- [Extraction manifest](../archive/scans/1985-04/manifest.json)
- [Fresh verification](../archive/scans/1985-04/review/verification.json)
- [Recipe](../metadata/catalog/scans/1985-04-recipe.json)
- [Result record](../metadata/catalog/scans/1985-04-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1985-04
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## April 1985 logical-line pass

Ten articles contribute the first 23 downloads. The scroll test and
Function Graph II each continue across multiple reading regions as one
BASIC program. The errata column presents the original and corrected
line order separately. Its six dump panels form 128 addressed rows.
Function Graph II's three dump panels form 70 rows. Both address
sequences advance in eight-byte steps throughout. The two Z80 examples
retain 24 and 42 source lines, with their register traces available as
separate transcripts. Every exported BASIC listing in this batch has
strictly increasing line numbers. All 23 files matched their generated
reader text byte for byte. The remaining articles and browser clipboard
checks are pending.

### CP/M examples, graphics, function keys and grade processing

Six articles add 28 downloads. The CP/M examples retain their prompts
and output. The left and right graphics routines have 113 and 115
assembly statements. The function-key source has 367 numbered source
rows and 61 object-byte continuations, which remain in the archived
printout. The PEEK/POKE grade program spans eight page regions and
Hungry Pacman spans six. Each forms one increasing sequence of BASIC
line numbers. Three REM title boxes in the other grade-processing
article retain their displayed rows. Their source spacing and line
encoding remain Uncertain. All 51 downloads matched their reader text.

### Nationwide computer contest preliminary examination

The appendix has 53 listing items in 32 mapped question regions. Its
102 downloads include 47 numbered BASIC exercises. The accompanying
material preserves answer choices, incomplete statements, and the
spacing of alternative outputs. Open-division question 13 keeps the
input array separate from the program and its possible outputs.
Question 21 has two programs that both begin at line 10. Each can
be copied separately. Concatenating each panel's exports in order
reproduced its full archived reading item byte for byte. All 153
April downloads matched their generated reader text.

### SPC-1000 IOCS, Apple Sprint, POINT, 42-column display and games

Six articles add 23 downloads. The SPC-1000 IOCS source retains 420
assembly statements, alongside separate BASIC demonstrations and monitor
output. POINT retains 108 assembly statements. The 42-column utility
retains 353, including the string definition whose object bytes continue
at the start of the next column. All ten object-only rows remain in
the print transcription. Apple Sprint's eleven panels yield 311 BASIC
lines. The nine BASIC panels of 소년 007 yield 296 lines. Every BASIC
program in this batch has increasing line numbers. The 엑스리온 dump
keeps its addressed rows and the printed gaps in its address sequence.
All 176 April exports matched the generated reader text byte for byte.

### April 1985 logical-line coverage pass

The six remaining articles with reader code items (0004, 0006, 0024,
0026, 0036 and 0037) bring the total to 262 exports across 29 articles.
The MSX lesson separates numbered examples from LIST, AUTO and cassette
command transcripts. The raster utility and game each span several
panels. The ITESTER article retains its reports and addressed dump,
including the right-to-left panel order on printed page 164. Assembler
printouts in 0004, 0006 and 0024 are available as text with their printed
columns. Extraction of standalone assembler source from those printouts
remains a follow-up. All 262 files matched the generated reader text
byte for byte.

The assembler follow-up recovered six standalone source listings from
0004, 0006 and 0024. The token table spans three panels with 61 rows
of additional object bytes. The QA example ends with two such rows
for the string literal. The archive retains those bytes and the original
ordinal gaps. The old IF handler retains its blank separator. In the
Apple bell demo the source operand is printed as #$04 beside object
bytes A2 05. The source export preserves #$04. All 262 reader entries
matched their generated files after extraction.

In the volunteer reading room at a 320-pixel viewport, browser selection
and clipboard copy reproduced all 262 April exports. Each download's
decoded payload and visible code matched the generated file.
