# 1985-06 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 3 |
| Source file entries checked | 1064 |
| JPEG entries | 532 |
| Duplicate JPEG copies omitted | 266 |
| AppleDouble sidecars omitted | 532 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 266 |
| Images in proposed reading order | 266 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 8 |

Working masters occupy 2,505,561,192 bytes (2.33 GiB).
Source filename range: 1–262.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 266 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover visibly identifies June 1985. All four cover faces were checked separately in the shared cover preview.
- Ordinary source filenames run continuously from 1 through 262. The TOC occupies source slots 12-13; payment/subscription form sides occupy source slots 261-262 and remain in source order.
- All 266 retained images were included in the viewed overview. Long assembler/listing runs and repeated-looking forms remain intact unless their full image bytes are identical.
- No additional gross ordering anomaly was apparent. Eight enlarged printed numbers match their filenames; unnumbered advertising/front-matter crops and candidate 240 remain unset.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 90, 120, 150, 180, 210, 245, 246.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1985-06`.

- [Working-set README](../archive/scans/1985-06/README.md)
- [Page list](../work/scan-restoration/1985-06/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1985-06/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1985-06/review.json)
- [Extraction manifest](../archive/scans/1985-06/manifest.json)
- [Fresh verification](../archive/scans/1985-06/review/verification.json)
- [Recipe](../metadata/catalog/scans/1985-06-recipe.json)
- [Result record](../metadata/catalog/scans/1985-06-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1985-06
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

### June 1985 logical-line pass

The first pass covers 23 of the 26 articles with identified code items.
It yields 97 exports. Article 0004's 966 numbered Z80 assembler rows
retain their labels, comments and source indentation. RAMNOTE's symbol
report has its own download. In article 0028 the decimal and hexadecimal
examples each have four BASIC lines followed by a separate output block.
Several output values consist entirely of digits. Treating those digits
as line numbers would put results in the program. Article 0044 retains
its repeated line-zero rows in printed order.

All 97 exports matched their generated reader entries byte for byte.
Articles 0031, 0032 and 0039 and the June browser copy check remain.

The June reader pass covers all 26 articles with identified code items.
Article 0031's library example has separate definition and implementation
downloads for modules a and b. The Lara document on page 85 is a sample
of formatted prose in a region marked as code. Its complete text remains
in the reading item. Article 0032 keeps the PL/I and assembly examples
separate from compiler and linker screens. Article 0039 separates editor
commands, successive source listings and the final assembler report.
The final ASC string has three spaces in the source column, although
the printed object bytes encode one. The source export keeps all three.

All 149 June exports matched their generated reader entries. At a
320-pixel viewport, the decoded download and clipboard copy of each
listing matched the generated file byte for byte.

September article 0026 supplies corrected editions of the ALE loader
and MSX monitor disk loader and transfer routine. These three downloads
accompany the June print transcriptions in articles 0003 and 0037.
