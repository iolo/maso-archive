# 1985-09 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 3 |
| Source file entries checked | 1048 |
| JPEG entries | 524 |
| Duplicate JPEG copies omitted | 262 |
| AppleDouble sidecars omitted | 524 |
| Donor text files retained | 0 |
| Distinct JPEG masters | 262 |
| Images in proposed reading order | 262 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 9 |

Working masters occupy 2,737,166,133 bytes (2.55 GiB).
Source filename range: 1–258.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 262 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover visibly identifies September 1985. All four cover faces were checked separately in the shared cover preview.
- Ordinary source filenames run continuously from 1 through 258. TOC scans occupy source slots 22-23; payment/subscription forms occupy 257-258 and remain in source order.
- All 262 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent across code tables, drawings and section transitions.
- Nine enlarged printed numbers match their filenames. Advertising crops and candidate 246 have no confirmed numeral and remain unset.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 60, 90, 120, 150, 180, 210, 240, 245.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1985-09`.

- [Working-set README](../archive/scans/1985-09/README.md)
- [Page list](../work/scan-restoration/1985-09/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1985-09/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1985-09/review.json)
- [Extraction manifest](../archive/scans/1985-09/manifest.json)
- [Fresh verification](../archive/scans/1985-09/review/verification.json)
- [Recipe](../metadata/catalog/scans/1985-09-recipe.json)
- [Result record](../metadata/catalog/scans/1985-09-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1985-09
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

### September 1985 logical-line pass

The first 15 articles yield 72 exports. The numerical methods article
separates four BASIC and four fixed-form FORTRAN listings from the
worked results. The debugging column's damaged MSX LIST output retains
the standalone number 18696 before lines 20 and 30.

The debugging column also supplies five corrected downloads for earlier
volumes. June article 0003 gains the revised ALE loader line 20, and
June article 0037 gains the revised disk loader and transfer routine
starting at 9F00. The reprint of July article 0001 resolves all three
uncertain pointer bytes as 6D. In August article 0039 the published
suffix replaces the trailing HC in line 270. The original listings
and September's corrections can be inspected separately. The checksum
correction mentions address 415B, while August's addressed rows start
at 4150 and 4158. Its intended target remains unverified.

Five September articles and the browser checks remain.

### September figure listings and reader verification

The final five articles bring September to 110 exports across all 20
articles with identified code items. In article 0001, eighteen mapped
figures also have transcribed code items. Three pairs of panels (figures
9, 17 and 19) contain consecutive dump addresses. Each pair now forms
one download. The RAM-check source in article 0009 retains the comment
diagram illustrating the slot-number bits. The MONITOR+ALPHA assembler
listing in article 0013 keeps all 918 numbered rows, with the additional
object bytes available in the print transcription.

The 320-pixel browser check covered all 110 September downloads and
all 56 downloads in the four earlier articles with September corrections.
Every downloaded payload and clipboard copy matched the generated file.
