# 1987-09 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 3 |
| Source file entries checked | 992 |
| JPEG entries | 496 |
| Duplicate JPEG copies omitted | 248 |
| AppleDouble sidecars omitted | 496 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 248 |
| Images in proposed reading order | 248 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 9 |

Working masters occupy 2,171,236,182 bytes (2.02 GiB).
Source filename range: 1–244.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 248 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- The front cover and sampled footers identify September 1987. All four cover faces were checked in the shared cover preview.
- Source filenames run continuously from 1 through 244. No donor note is present; a continuous filename range is not proof of physical completeness.
- Source 009 is the contents page. Payment/subscription forms at source slots 241-242 remain in source order. The first numbered scan is a sideways advertisement preserved in its original orientation.
- All 248 retained images were included in the viewed overview, with no additional gross ordering anomaly apparent at that scale. Nine enlarged printed-number samples match their filenames. Source 090 is an advertisement without a verified numeral in the sampled lower corners. Full pagination remains unverified.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 15, 16, 30, 60, 120, 150, 180, 210, 240.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-09`.

- [Working-set README](../archive/scans/1987-09/README.md)
- [Page list](../work/scan-restoration/1987-09/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-09/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-09/review.json)
- [Extraction manifest](../archive/scans/1987-09/manifest.json)
- [Fresh verification](../archive/scans/1987-09/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-09-recipe.json)
- [Result record](../metadata/catalog/scans/1987-09-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-09
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## Logical-line restoration

The first September pass covers articles 0005, 0006, 0009, 0011, 0016,
0017, 0018, 0022, 0040 and 0043. All 26 exports matched the reader
entries byte for byte. Article 0006 names its header phone.h in both
the caption and the include directive. The C downloads use phone.c and
phone.h, and List 1 remains a separate function example. Article 0017
prints replacement lines for PSEUDO.BAS. The gaps in their line numbers
are intentional. Article 0040 reproduces the August hardcopy correction
as a single dump with the five panel headings intact.

The remaining mapped articles and the volume-wide browser check are pending.

Articles 0002, 0003, 0008, 0012, 0025 and 0027 bring the pass to 47
exports in 16 articles. The RANDOM READ loader occupies one BASIC line.
Its DATA and four numbered tests form a second listing. The calculator
and AutoLISP exports retain statement indentation after removing the
387 and 141 consecutive print ordinals respectively. In KJS.scr the
second annotation beside MOVE continues the explanation of the same
command. The script contains seven command rows. The VIDEX Pascal files
and NOTE.MAC use the filenames in their captions. All 47 reader entries
matched the exported bytes. Six mapped articles and the browser check remain.

The mapped-code inventory contains 21 articles. The previous estimate
overcounted the remainder by one. Articles 0013, 0014, 0023, 0026 and
0046 bring the catalog to 105 exports covering every mapped code item.
Article 0014 prints three alternatives numbered 10. Each has its own
BASIC download. In article 0026, List 4, the unnumbered comment explaining
the printer escape sequence belongs to statement 56. Its object bytes
continue on an intervening print row. The source places the comment beside
the HEX directive. List 8 starts at printed ordinal 6.

At a 320-pixel viewport all 105 displayed listings, downloads and clipboard
copies matched the exports. October article 0030 corrects the explanation
beside the FoxBASE execution command on September p. 71. The command
itself reads the same in both volumes. October article 0028 also identifies
lines 5 and 6 of September's AutoLISP listing as a single expression. The
line break is valid within that expression.

The separate review of listings embedded in figures and prose remains open.
In particular, article 0002 includes code in the flowchart and ROM-routine
figures on printed pp. 24–25.

The RANDOM READ pointer diagram on p. 25 repeats the end of BASIC line 100
to show a later search step. Its export contains lines 10 and 100 exactly
once. Figure 3 contributes two assembly excerpts, the four instructions at
$E746 and the five-instruction POKE handler. On p. 24 the arrows and ROM
addresses describe control flow. The figure remains the reference for that
sequence. Downloads for figures with their captions inside the scan now
appear under the corresponding image. Their recipes verify the source
page hash before generating the text.

Article 0027 adds seven examples printed within its AutoCAD and AutoLISP
prose. The four-line drawing example preserves the printed spellings
`setg` and `Error a point:`. This batch brings September to 115 exports.
All 115 reader entries, downloads and browser clipboard copies matched the
generated files. The remaining September figure and prose inventory is open.

The September figure inventory also yielded parallel Logo and Forth
examples in article 0022. Read each language column independently.
The bracketed Logo body belongs to REPEAT 4 and the Korean equivalent.
Figure 3's 9 and 30 are responses to the arithmetic commands. Figure 7
is a disk catalog transcript. Article 0028's HOME/NEW demonstration
continues from the left screen to the right. The MSX expression in
article 0003 appears twice to illustrate movement of the interpreter
pointer and is exported once. All 123 September entries matched their
display, download and clipboard text in the narrow reader.
