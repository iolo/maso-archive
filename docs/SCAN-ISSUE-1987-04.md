# 1987-04 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 2 |
| Source file entries checked | 989 |
| JPEG entries | 493 |
| Duplicate JPEG copies omitted | 247 |
| AppleDouble sidecars omitted | 494 |
| Donor text files retained | 2 |
| Distinct JPEG masters | 246 |
| Images in proposed reading order | 246 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 9 |

Working masters occupy 1,950,308,825 bytes (1.82 GiB).
Source filename range: 1–244.
Filename gaps: **167, 168**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 246 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover and sampled page footers identify April 1987. Four cover faces were checked separately in the shared cover preview.
- Source filenames 167-168 are absent and the donor reports a torn-out postcard at that location. The boundary scans 166 and 169 are advertisements; no additional printed-number inference is made from their text.
- Page027 has three identical source copies, including a nested copy suffix. Full hashes retain one working image with all three original locations in the manifest.
- Payment/subscription forms occupy source slots 241-242. All 246 retained images were included in the viewed overview; no additional gross ordering anomaly was apparent. Nine enlarged printed-number samples match their filenames.

Donor note summary: The donor reports the postcard at 167-168 torn out, matching the absent source filenames. The note filename uses issue 040 while the folder uses 042; cover and page footers identify April 1987. Both original text copies are retained unchanged.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 15, 16, 30, 60, 90, 120, 180, 210, 240.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-04`.

- [Working-set README](../archive/scans/1987-04/README.md)
- [Page list](../work/scan-restoration/1987-04/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-04/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-04/review.json)
- [Extraction manifest](../archive/scans/1987-04/manifest.json)
- [Fresh verification](../archive/scans/1987-04/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-04-recipe.json)
- [Result record](../metadata/catalog/scans/1987-04-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-04
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## Paper listing logical-line pass

The first 21 exports cover five of the 24 articles with mapped code.
The C tutorial keeps the assignment and equality examples separate,
including the else clause that continues in another mapped region.
The BASIC DATA lesson retains its long machine-code DATA row as one
numbered statement. TAPE DIR has 119 numbered lines. The April bulletin
preserves the two PRINT statements that communicate the Bank DOS
corrections. Article 0039 keeps the signed hexadecimal results with
their immediate-mode commands. All 21 files matched the generated
reader entries. Nineteen code-bearing articles and the volume-wide
review and browser check remain.

The next six articles bring April to 80 exports across eleven articles.
On page 83 the explanation of the FnCount return value spans three
printed comment rows beside two statements. The definition export joins
the comment beside the assignment and keeps End Def on its own line.
The later call has a separate export. The underscore in the QuickBASIC
string example explicitly continues the conditional, so keep its break.

The graphics article's three Apple listings have 39, 33 and 37 numbered
lines. Removing the two hexadecimal checksum digits and hyphen recovers
each BASIC line exactly. The two MSX assembly listings preserve the
source column, including labels. The Apple monitor examples retain
their addresses. The two April reader builds agreed byte for byte and
all 80 files matched their reader entries. Thirteen mapped articles and
the volume-wide review and browser clipboard check remain.

Five further articles bring April to 175 exports across sixteen articles.
In the DOS lesson, each COPY CON session identifies the filename and
ends the file input with ^Z. The batch downloads contain the intervening
command lines. On page 117 a single transcript creates both DIRPRT.BAT
and DISPRT.BAT. Each has its own export.

The spreadsheet lesson's closing example prints five prompts on two
rows without cell addresses. Whether the break represents two macro
cells or a column wrap is uncertain. Keep the break. The CP/M disk
editor's three headers have separate exports. The Fortran examples
retain their fixed-column indentation. BADUCK follows the two columns
of each page from 226 through 236 in one Pascal file. All 175 exports
matched the generated reader text byte for byte. Eight mapped articles
and the volume-wide review and browser clipboard check remain.

The April 1987 logical-line pass covers all 24 articles with mapped
code. In the MSX interpreter disassembly, indented semicolon rows
continue comments beside a single instruction. Their joins preserve
identifiers such as command_level and the compound line-printer. The
checksum utility's BSAVE command wraps after the start address and
continues with L$1B2 before RETURN. Both parameters now copy together.

The keyboard ROM dump follows the three printed panels. Its address
gap is explained by the page 207 caption specifying zero fill from
$4410 through $47FF. The download preserves the printed address rows.
The two-row spreadsheet macro decision remains uncertain. All 253
exports matched their generated reader text, browser downloads and
clipboard selections.
