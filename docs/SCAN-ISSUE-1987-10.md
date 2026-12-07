# 1987-10 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 2 |
| Source file entries checked | 993 |
| JPEG entries | 497 |
| Duplicate JPEG copies omitted | 249 |
| AppleDouble sidecars omitted | 496 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 248 |
| Images in proposed reading order | 248 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 9 |

Working masters occupy 2,108,781,672 bytes (1.96 GiB).
Source filename range: 1–244.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 248 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- The front cover and sampled footers identify October 1987. All four cover faces were checked in the shared cover preview.
- Source filenames run continuously from 1 through 244. There is no donor text note. Continuous numbering does not establish physical completeness.
- Source Page113 has three byte-identical copies, including a repeated GUI-style copy suffix, while other retained images have two. SHA-256 grouping keeps one unchanged master and records every original member.
- Source 009 is the contents page. Payment/subscription forms at 241-242 remain in source order. Source 001 is a sideways advertisement, preserved as supplied.
- All 248 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent at that scale. Nine enlarged printed-number samples match their filenames; source 016 is an advertisement without a confirmed numeral. Full pagination remains unverified.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 15, 30, 60, 90, 120, 150, 180, 210, 240.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-10`.

- [Working-set README](../archive/scans/1987-10/README.md)
- [Page list](../work/scan-restoration/1987-10/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-10/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-10/review.json)
- [Extraction manifest](../archive/scans/1987-10/manifest.json)
- [Fresh verification](../archive/scans/1987-10/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-10-recipe.json)
- [Result record](../metadata/catalog/scans/1987-10-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-10
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## Logical-line restoration

The first October batch covers articles 0008, 0009, 0030, 0040, 0041
and 0050. All 19 exports matched their generated reader entries. The
Pascal printouts for IO.INC, DATE.INC, IODEMO and the database converter
have continuous print ordinals. The exporter checks all 674, 394, 515
and 729 rows respectively. October article 0030 supplies the corrections
also linked to the original August binary search and hardcopy listings.
The remaining October articles and volume-wide reader check are pending.

The next October pass brings the catalog to 142 exports in 19 articles.
Article 0018's BSAVE ends its first printed row with a comma. The ending
address continues the same command. Article 0019's SECT printout has 80
source rows and eight rows containing only the remaining object bytes.
The assembler export preserves all 80 source rows. Article 0002 separates
the Apple BASIC GET and INPUT examples from their run sessions and removes
the ten flowchart callouts from the RANDOM READ instruction column.

Article 0014's teaching examples are successive alternatives. Each has its
own BASIC file. The standalone digits above the four step examples are
panel labels. In article 0017 the Pascal editor numbers increase with
gaps. In 0021 the first printed ordinal of DEMO.C is 01 and the next is
002. Both series are checked numerically. The C source and header files
use the names referenced by the project and include directives. Article
0038's menu retains the trailing plus signs on the multi-row macro.
Articles 0005, 0007, 0016, 0036 and 0037 and the volume review remain.
At a 320-pixel viewport all 142 listings matched the generated files in
the display, download and clipboard checks.

All 24 October articles with mapped code items now have exports. The
hardcopy V2.0 assembly printout contains 325 source statements and 46
additional rows of object bytes. Its save command and quoted ASC message
each span two printed rows. Both are joined. The LOAD and CALL commands
remain separate. The Apple-to-MSX transfer table in article 0007 gives
commands for two machines in execution order. The five downloads follow
the table and identify the machine for each step.

November article 0017 corrects October p. 185. It exchanges the identities
of TL/1 Lists 14 and 15 and moves printed line 1150 before line 1070 in
the HGR routine. The erratum exports retain the printed line numbers.
The notice supplies the ordering but gives no replacement line number
for a line-numbered editor. The original and erratum texts were compared
row by row to confirm the move and the exchange.

The mapped article and transfer-table pass generates 257 exports.
At a 320-pixel viewport all 257 displayed listings, downloads and browser
clipboard copies matched the generated files.
