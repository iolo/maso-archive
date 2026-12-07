# 1987-06 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 2 |
| Source file entries checked | 996 |
| JPEG entries | 496 |
| Duplicate JPEG copies omitted | 248 |
| AppleDouble sidecars omitted | 498 |
| Donor text files retained | 2 |
| Distinct JPEG masters | 248 |
| Images in proposed reading order | 248 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 10 |

Working masters occupy 2,032,712,311 bytes (1.89 GiB).
Source filename range: 1–244.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 248 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover and sampled page footers identify June 1987. Four cover faces were checked separately in the shared cover preview.
- Ordinary source filenames run continuously from 1 through 244. Source slots 191-192 are present and were inspected separately in review/survey-191-192.jpg: a filled-in June reader questionnaire and its printed reverse. The donor note conflicts with current scan availability, so no missing-page placeholder is inserted there.
- Payment/subscription forms occupy source slots 241-242 and remain in source order. Survey and payment-form roles are separate from verified printed pagination.
- All 248 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent; all ten enlarged printed-number samples match their filenames.

Donor note summary: The donor note says 191-192 were torn out, but the supplied set includes both scans. Both note copies are preserved. Whether these were later replacement scans is unknown; the note is retained as historical context rather than treated as a current absence.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 15, 16, 30, 60, 90, 120, 150, 180, 210, 240.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-06`.

- [Working-set README](../archive/scans/1987-06/README.md)
- [Page list](../work/scan-restoration/1987-06/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-06/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-06/review.json)
- [Extraction manifest](../archive/scans/1987-06/manifest.json)
- [Fresh verification](../archive/scans/1987-06/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-06-recipe.json)
- [Result record](../metadata/catalog/scans/1987-06-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-06
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## Paper listing logical-line pass

Fourteen exports cover three of twenty mapped code-bearing articles.
Article 0006 has ten distinct printer-control examples. The CR and LF
codes inside the BASIC expressions control the printer. Article 0019
shows an intentional edit from one BASIC line numbered 10 to two lines
numbered 10 and 11. Each version has its own export. Article 0045 keeps
the Key_Beep Pascal program together. All fourteen files matched their
reader entries. Seventeen mapped articles and the volume checks remain.

June now has 93 exports across seventeen articles. The Pascal listings
preserve indentation and blank source lines after removal of the
printer's row numbers. The resident-program lesson keeps ISR.PAS,
RES1.PAS and UNDO.PAS separate. RAMED's numbered source skips 1147
between two comment rows. The export follows the available sequence.
In the MAD80 dump the partial rows at C948 and CEA0 bracket a gap.
The download retains the transcription's explicit missing-range marker.

The Lotus macro lesson explicitly leaves C5 empty for the user's column
width and places a tilde in C6. Keep the blank row between /wcs and the
tilde in the export. All 93 generated files matched their reader
entries byte for byte. Articles 0008, 0012 and 0017 and the volume
review and clipboard checks remain.

The June 1987 logical-line pass covers all twenty articles with mapped
code. The C tutorial explicitly explains the backslash in LONG_MSG. Keep
its following newline so the preprocessor sees the continued definition.
In the DOS archive tutorial, COPY CON and the end-of-file keystroke
delimit the first batch file. The next five versions use EDLIN row
numbers. Each version has its own download containing its command lines.
In the MSX math-pack example, source line 302 declares RESULT between
lines 300 and 310. All three survive removal of the assembly gutter.
All 198 exports matched the reader text, downloads and browser clipboard.
The MAD80 dump retains the documented gap in its printed pages.

The August bulletin supplies the missing resident-calculator assembly
passage. It calls the source June 1986, but names the article, pages
213–214 and Listing 3, and reproduces the Entry and Read code found at
that exact position in June 1987. The separate erratum export restores
the bank switch and keyboard-read loop between Entry and Readkey.
All 199 June downloads, including this additional reading, matched the
reader entries and browser clipboard.
