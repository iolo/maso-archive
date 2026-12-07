# 1985-12 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 3 |
| Source file entries checked | 1096 |
| JPEG entries | 548 |
| Duplicate JPEG copies omitted | 274 |
| AppleDouble sidecars omitted | 548 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 274 |
| Images in proposed reading order | 274 |
| Extras outside reading order | 0 |
| Contact sheets | 10 |
| Enlarged printed-number samples checked | 10 |

Working masters occupy 3,172,366,726 bytes (2.95 GiB).
Source filename range: 1–272.
Filename gaps: **18, 20**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 274 retained scans across
10 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover visibly identifies December 1985. Four cover faces were checked separately in the shared cover preview.
- Source filenames 18 and 20 are absent. The immediately preceding source slots 17 and 19 are intact two-page spreads, each 9828 by 6907 pixels: a TOC spread and an advertisement spread. Both were inspected separately at larger scale. These paired scans likely explain the skipped even filename slots; their exact printed-page spans remain unverified and the gaps are not called proven missing physical pages.
- Source slots 269-270 show Christmas greeting-card front/reverse material; 271-272 contain payment/subscription forms. All sides are retained in source order without invented printed numbers.
- All 274 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent; ten enlarged printed-number samples match their filenames.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 60, 90, 120, 150, 180, 210, 240, 245, 246.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1985-12`.

- [Working-set README](../archive/scans/1985-12/README.md)
- [Page list](../work/scan-restoration/1985-12/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1985-12/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1985-12/review.json)
- [Extraction manifest](../archive/scans/1985-12/manifest.json)
- [Fresh verification](../archive/scans/1985-12/review/verification.json)
- [Recipe](../metadata/catalog/scans/1985-12-recipe.json)
- [Result record](../metadata/catalog/scans/1985-12-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1985-12
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## December 1985 logical-line pass

The first 11 articles contribute 21 downloads from the pinned scan
reading items. PROCESS B reproduces the reviewed 245-line file byte for
byte, including the column crossings on lines 1030 and 10510. Its last
subroutine ends as printed. The debugging column supplies four corrected
lines for November's character editor. Its instruction to delete line 7
remains in the accompanying prose. The corrected lines have their own
download so the November handwriting and December erratum can both be
consulted. All 21 downloads matched the generated reader text. Twelve
additional articles have explicit code items pending review.

### Animation, games, MACRO-80 and Pascal

Seven more articles add 39 downloads. The three MACRO-80 modules
match the lines in the archived example review. The block-breaking
game's assembly source removes the numbered BASIC comment prefix from
all 650 rows, checking each ordinal from 1000 to 7490. Its BASIC loader
and addressed dump are separate downloads. The Pascal lesson includes
short examples embedded in prose as well as the labeled code blocks.
The eight spaces inside its blank-string constant survive export.

All 60 December downloads matched the generated reader text. Five
code-bearing articles and the volume-wide embedded-example and browser
checks remain.

### Mini DOS, Styx Monitor and the input guide

Mini DOS retains all 751 source lines and matches the archived source
review after removing the printed ordinal. The three Z80 listings
on pages 210–236 yield 1,341, 279 and 1,071 source lines. The first
and third printouts include 41 and 20 additional rows containing only
object bytes. Those rows remain in the archive. Each numbered row
with an empty source field becomes a blank assembly line.

The input guide includes both nine-line bell examples, the Apple and SPC
dumps and the MSX BASIC monitor. All 70 December downloads matched their
reader text. The MSX feature and the program-protection article still
require review, including the latter's image-only listings 6 and 7.

### MSX feature and program protection

The MSX feature adds 15 downloads, including five tutorial assembly
listings and the 818-row BIOS listing. Table 4 keeps its two BASIC lines,
the RUN command, output and prompt in a transcript. Article 0047 adds
seven downloads. On page 39, listing 6 shows the visible REM line with
seven stars before LIST and the printed control-character notation.
Listing 7 records its five addressed byte rows, including seven 08 bytes
and the sequence 0D 0D 04. Each facsimile transcript is anchored at its
own caption and checked against its mapped source page hash. All 92
December exports matched the reader projection. Browser clipboard
verification and the embedded-example sweep remain.

### December 1985 embedded examples and clipboard verification

Twenty additional downloads preserve the MOVE DATA worked session,
MX-80 and binary-file commands, tape save/load examples, and annotated
game routines. The MOVE DATA transcript keeps the initial three-line
program and the later LIST output, where the generated DATA appears at
line 40. The GHOST2 save example retains its printed BASVE spelling.

All 79 explicit code items occur once in the December projections. The
112 inventoried downloads span 24 articles, including the Q&A examples
embedded in prose. At a 320-pixel Chromium viewport, every download
payload matched its export and every displayed code block copied to
the clipboard with its complete text and whitespace.
