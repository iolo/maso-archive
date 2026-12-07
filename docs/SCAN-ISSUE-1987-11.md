# 1987-11 donated scan cleanup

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
| Enlarged printed-number samples checked | 8 |

Working masters occupy 2,111,438,957 bytes (1.97 GiB).
Source filename range: 1–244.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 248 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- The front cover and sampled footers identify November 1987. All four cover faces were checked in the shared cover preview.
- Source filenames run continuously from 1 through 244. No donor note is present. Continuous numbering does not establish physical completeness.
- Source Page054 has three byte-identical copies named Page054.jpg, Page054(1).jpg and Page054(2).jpg. One unchanged working master is retained with all three original members recorded. All other retained images have two exact source copies.
- Source 009 is the contents page. Payment/subscription forms at 241-242 remain in source order. Sideways code listings and existing folds/shadows are preserved for later restoration.
- All 248 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent at that scale. Eight enlarged printed-number samples match their filenames. No numeral was confirmed in the source 015 and 240 crops, so those fields remain unset. Full pagination remains unverified.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 16, 30, 60, 90, 120, 150, 180, 210.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-11`.

- [Working-set README](../archive/scans/1987-11/README.md)
- [Page list](../work/scan-restoration/1987-11/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-11/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-11/review.json)
- [Extraction manifest](../archive/scans/1987-11/manifest.json)
- [Fresh verification](../archive/scans/1987-11/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-11-recipe.json)
- [Result record](../metadata/catalog/scans/1987-11-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-11
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## Logical-line restoration

The November pass covers all 15 articles with mapped code and four
examples embedded in prose. The C translator in article 0035 resumes on
p. 230. Its five panels form HTRANS.c, and the three code-table panels
form HTRANS.tbl. The VIDEX assembly listing in article 0029 contains 996
consecutively numbered statements. Its byte count and error report have
their own download. The deletion excerpts in article 0036 retain their
line numbers so readers can locate the specified lines in the originals.

Article 0023's Listing 9 and 10 images illustrate the resulting geometry.
Their source exports use the accompanying text. The DBL transcription
ends inside the function. CRUISE also contains incomplete expressions.
These exports retain the surviving text.

December article 0017 replaces printed line 112 of CONVERT.PRO with two
retract statements. The November reader includes both versions. A
line-by-line comparison confirmed that the replacement is the only
difference. All 82 exports matched the displayed text, download and
clipboard copy at a 320-pixel viewport.
