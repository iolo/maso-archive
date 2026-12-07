# 1987-02 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 2 |
| Source file entries checked | 992 |
| JPEG entries | 496 |
| Duplicate JPEG copies omitted | 248 |
| AppleDouble sidecars omitted | 496 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 248 |
| Images in proposed reading order | 248 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 7 |

Working masters occupy 2,043,922,461 bytes (1.90 GiB).
Source filename range: 1–244.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 248 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover and sampled page footers identify February 1987. Four cover faces were checked separately in the shared cover preview.
- Ordinary source filenames run continuously from 1 through 244. Source slot 170 is a reader-survey form; 241-242 contain payment/subscription forms. All remain in source order, with form numbers separate from printed pagination.
- All 248 retained images were included in the viewed overview. Long graph/listing sequences remain intact. No additional gross ordering anomaly was apparent.
- Seven enlarged printed numbers match their filenames. Unnumbered advertisement/front-matter crops and the final imprint crop remain unset.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 60, 90, 120, 150, 180, 210.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-02`.

- [Working-set README](../archive/scans/1987-02/README.md)
- [Page list](../work/scan-restoration/1987-02/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-02/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-02/review.json)
- [Extraction manifest](../archive/scans/1987-02/manifest.json)
- [Fresh verification](../archive/scans/1987-02/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-02-recipe.json)
- [Result record](../metadata/catalog/scans/1987-02-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-02
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

### February 1987 logical-line pass

The first 14 articles provide 81 exports. The scheduler article yields
four Pascal files. The program on page 100 ends with an include for
msched.pas, and the six panels on pages 101–103 supply that file.
Extraction checks that the printed row numbers increase within each
file and keeps the indentation following those numbers. The heap
article has separate BASIC, fixed-form FORTRAN and Pascal downloads.
The Forth factorial definition retains its recursive call and control
structure across three lines, with interpreter prompts removed.

All 81 files matched their generated reader entries byte for byte.
Seven articles and the browser clipboard check remain.

Four more articles bring February to 161 exports across 18 articles.
The Apple Sprite Processor listing retains all 1,541 numbered source
rows. For example, the D0 byte at the top of the second panel on page
138 finishes the preceding DCI directive. It remains in the archived
printout. GET UTILITY has 84 numbered rows and RAM DISK ][ has 279.

The DOS tutorial's two-column directory exercise now reads down the
first column and then down the second. Its eleven commands enter MKT
and ENG before creating their respective children. In the PROMPT
example the printed wrap after $p is joined directly to $_, the DOS
directive that puts the command prompt on a new display line.
All 161 exports matched their generated reader entries. Articles 0001,
0010 and 0011 and the browser copy check remain.

Articles 0010 and 0011 bring February to 166 downloads across 20
articles. The MSX printer spooler retains its RAM.SLECT macro definition
and both calls. The assembler's plus-marked expansions and byte-only
continuation rows remain in the print transcription. Symbols and cross
references have separate downloads. In SMALL KEY 2, the words “the
IOCB” on page 89 complete the preceding comment about installing a
patch. The source export joins them with one space. All 166 files
matched the generated reader text. NEWCLOCK and the browser check remain.

The February 1987 logical-line pass covers 169 downloads across 21 articles.
Article 0001, pages 72–76, supplies NEWCLOCK assembly source, the assembler
report beginning at “Macros:”, and MAKEASM.BAT. The assembly export keeps
the MESGOUT definition and its five calls. The archived print transcription
preserves the assembler expansions and object columns. On printed row 58,
the jump instruction is clear. Its following comment fragment begins
“OTO SET INTERRUPT PROGRAM”. The export supplies a semicolon and retains
the visible wording. The beginning of the comment is uncertain.

All 169 generated files matched their reader entries byte for byte.
In the built reading room, all 169 downloads matched the displayed text
and selecting and copying each listing reproduced that text.
