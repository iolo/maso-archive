# 1987-08 donated scan cleanup

Completed 2026-11-14. Original ZIPs remain unchanged. Working JPEG masters retain
their original bytes; only previews are resized.

| Item | Count |
| --- | ---: |
| Original ZIPs | 3 |
| Source file entries checked | 988 |
| JPEG entries | 492 |
| Duplicate JPEG copies omitted | 246 |
| AppleDouble sidecars omitted | 494 |
| Donor text files retained | 2 |
| Distinct JPEG masters | 246 |
| Images in proposed reading order | 246 |
| Extras outside reading order | 0 |
| Contact sheets | 9 |
| Enlarged printed-number samples checked | 10 |

Working masters occupy 2,345,001,156 bytes (2.18 GiB).
Source filename range: 1–244.
Filename gaps: **175, 176**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 246 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- The front cover and sampled footers identify August 1987. All four cover faces were checked in the shared cover preview.
- Source filenames run from 1 through 244, with 175-176 absent. This agrees with the donor note about a torn-out postcard. The available boundary scans are 174 and 177; no replacement or blank image has been manufactured.
- Payment/subscription forms at source slots 241-242 are retained in source order. The contents page is source 009. Source 016 and 177 are advertisements without a confirmed printed numeral in the sampled lower corners.
- All 246 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent at that scale. Ten enlarged printed-number samples match their source filenames; full pagination and physical collation remain unverified.

Donor note summary: Both original note copies say the postcard at 175-176 was torn out. These two filename slots are absent from the supplied scans.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 15, 30, 60, 90, 120, 150, 174, 180, 210, 240.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1987-08`.

- [Working-set README](../archive/scans/1987-08/README.md)
- [Page list](../work/scan-restoration/1987-08/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1987-08/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1987-08/review.json)
- [Extraction manifest](../archive/scans/1987-08/manifest.json)
- [Fresh verification](../archive/scans/1987-08/review/verification.json)
- [Recipe](../metadata/catalog/scans/1987-08-recipe.json)
- [Result record](../metadata/catalog/scans/1987-08-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1987-08
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

## Paper listing logical-line pass

The initial thirteen exports cover six of twenty articles with mapped
code. EQUIP.PAS continues in its second panel within the same procedure.
The FORM and KIMCAL downloads preserve indentation after the printed
row numbers, including KIMCAL's initial row 000. MWS follows the printed
instruction to enter a backslash for the won glyph. The bulletin
provides two independent corrections, one for the resident calculator
in June and one for July's AFTER listing. All thirteen files matched
their reader entries. Fourteen mapped articles and volume checks remain.

August now has 71 exports across seventeen articles. In the graphics
converter, line 520 wraps halfway through the branch destination 3000.
The scan confirms that its final zero belongs with the preceding 300.
The following line 530 carries a separately printed single-digit
checksum of 0. Its BASIC export starts at 530. All 233 statements
retain the source text after their checksum prefixes.

The AutoCAD menu lesson explicitly uses a trailing plus to continue a
menu item and explains that spaces matter. Keep those newlines. The
structured BASIC examples separate each program from its run session.
The SIMCGA generator follows the code and both DATA panels in order.
All 71 files matched the generated reader entries. Regenerating the
April reader after the checksum change produced byte-identical output.
Articles 0005, 0006 and 0011 and the volume checks remain.

Article 0005 adds the MSX interpreter disassembly, the LTRON 0.3 Z80
source and the monitor dump. All 166 LTRON rows use a 22-character
address and object-code gutter. The assembler export starts at the source
column and preserves label and instruction indentation. The August export
now generates 74 listings. Articles 0006 and 0011 and the volume checks remain.

Articles 0006 and 0011 finish the August mapped listing pass. The three
BANDAIDS BASIC examples each have a separate run transcript. The assembly
source keeps all 326 statements, including 18 unnumbered rows of asterisks.
Each occupies exactly one gap between consecutive source ordinals. Two
object-only rows belong to the preceding statements. The hardcopy source
keeps 328 numbered statements, with 28 object-only continuations. Both
assembly reports have their own text exports.

September 1987 article 0040 identifies the August hardcopy dump on p. 111
as erroneous and reprints List 4 in five panels. Article 0011 provides
both the August dump and the September replacement as separate downloads.
The August catalog now covers all 20 articles with mapped code regions
and generates 94 files.
At a 320-pixel viewport, all 94 rendered listings, downloads and clipboard
copies matched the generated files.

October article 0030 corrects August p. 64 binary search lines 60 and
70 and p. 104's hardcopy BSAVE length. The August reader offers the
originals and separate erratum exports. The corrected save length is
$2BB. All other binary search lines and save command characters matched
the August text. August now has 96 logical-line exports.
