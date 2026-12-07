# 1985-08 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 3 |
| Source file entries checked | 1032 |
| JPEG entries | 516 |
| Duplicate JPEG copies omitted | 258 |
| AppleDouble sidecars omitted | 516 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 258 |
| Images in proposed reading order | 258 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 9 |

Working masters occupy 2,523,971,550 bytes (2.35 GiB).
Source filename range: 1–254.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 258 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover visibly identifies August 1985. Four cover faces were checked separately in the shared cover preview.
- Ordinary source filenames run continuously from 1 through 254. TOC material occupies source slots 18-19; payment/subscription forms occupy source slots 253-254 and remain in source order.
- All 258 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent across the blue, grey and brown section transitions or the long listing runs.
- Nine enlarged printed numbers match their filenames. Advertisement/front-matter crops and candidate 246 contain no confirmed page numeral and remain unset.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 60, 90, 120, 150, 180, 210, 240, 245.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1985-08`.

- [Working-set README](../archive/scans/1985-08/README.md)
- [Page list](../work/scan-restoration/1985-08/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1985-08/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1985-08/review.json)
- [Extraction manifest](../archive/scans/1985-08/manifest.json)
- [Fresh verification](../archive/scans/1985-08/review/verification.json)
- [Recipe](../metadata/catalog/scans/1985-08-recipe.json)
- [Result record](../metadata/catalog/scans/1985-08-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1985-08
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

### August 1985 logical-line pass

The first 21 of 23 articles with identified reader code items yield
119 exports. Article 0006's main and shortest-path programs contain
1,326 and 247 numbered editor rows. Their assembly downloads retain
the blank source lines and indentation after removal of the editor
line prefixes. Article 0010 has separate BASIC data and FORTRAN input
files, with the corresponding results in separate downloads.

Article 0013's direct-mode clock test remains Uncertain. Its scan
shows PRINT C at the end of the first row and PEEK at the start of
the second, with an unmatched closing parenthesis later in the
expression. The two-row text download preserves those characters.
All 119 exports matched their generated reader entries byte for byte.
Articles 0001 and 0008 and the August browser copy check remain.

The final two articles bring August to 146 exports across 23 articles.
In article 0001 the assembler printouts include both unnumbered source
and deliberately inserted line numbers such as 1431 between 1430 and
1440. Each inserted statement survives extraction. The two dumps
beginning at 3D76 remain separate because their message bytes differ.
Article 0008's four DDT entry sessions each end at an address prompt.
Their instruction downloads exclude the opening commands and final
prompt, which have separate text downloads.

All 146 August links and clipboard copies matched the generated files
in the volunteer reading room at a 320-pixel viewport.

September article 0026 supplies the missing tail of the typing game's
line 270. Article 0039 now offers a corrected BASIC download beside the
August text that ends the line with HC.
