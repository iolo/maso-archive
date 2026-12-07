# 1985-05 donated scan cleanup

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
| Enlarged printed-number samples checked | 10 |

Working masters occupy 2,452,332,895 bytes (2.28 GiB).
Source filename range: 1–254.
Filename gaps: **none within the observed range**. These do not establish the contents or reason for an
absent span; a continuous filename range does not prove completeness.

## Visual findings

The overview atlas includes all 258 retained scans across
9 contact sheets. Covers and selected boundaries/inserts
were inspected separately where described below. Full pagination and physical
collation remain unverified.

- Front cover visibly identifies May 1985. Four cover faces were checked separately in the shared cover preview.
- Ordinary source filenames run continuously from 1 through 254. Source slots 253-254 contain payment/subscription forms and remain in source order.
- All 258 retained images were included in the viewed overview. No additional gross ordering anomaly was apparent, including across the similar-looking listing/table runs.
- Ten enlarged printed numbers match their source filenames. The numeral 243 in the TOC sample is an article reference, not the printed number of source slot 15, so that field remains unset.

Donor note summary: No donor text note was present.
Original note bytes and filenames are retained under the issue's `notes/` when present.
Printed numbers confirmed in enlarged margin crops: 30, 60, 90, 120, 150, 180, 210, 240, 245, 246.
Other printed-number fields remain unset.

## Files and verification

Generate the review images with `PYTHONPATH=.:src python3 -m tools.pdf_restore.intake_views 1985-05`.

- [Working-set README](../archive/scans/1985-05/README.md)
- [Page list](../work/scan-restoration/1985-05/intake-views/page-list.csv)
- [Overview](../work/scan-restoration/1985-05/intake-views/review/overview.jpg)
- [Visual review](../archive/scans/1985-05/review.json)
- [Extraction manifest](../archive/scans/1985-05/manifest.json)
- [Fresh verification](../archive/scans/1985-05/review/verification.json)
- [Recipe](../metadata/catalog/scans/1985-05-recipe.json)
- [Result record](../metadata/catalog/scans/1985-05-result.json)

All source entries were re-read and matched with their recorded hashes, working
image and contact-sheet hashes checked, and original ZIP hashes confirmed unchanged.
Every retained JPEG fully decoded during extraction. Extraction refuses an existing
destination. The generated manifest's initial review status is supplemented by
the separate `review.json` and page list.

```sh
python3 -m tools.scan_cleanup --verify archive/scans/1985-05
```

See [progress](../PROGRESS-SCANS.md) and the [plan](../PLAN-SCANS.md).

### May 1985 logical-line pass

The first seven articles (0019, 0035, 0038, 0039, 0040, 0043 and
0044) yield 14 downloads. Article 0035's four panels form one
148-line program. In 0040 the first four panels form one program and
the fifth starts a separate example. The Fighter 201 loader retains
all thirteen printed line-zero credit rows. Entering the loader into
a line-numbered interpreter can replace earlier credits as later
line-zero entries arrive. Its 1,710-row addressed dump has a separate
text download. Every export matched its generated reader entry byte
for byte. Fourteen further articles have identified code items to review.

Eight more articles bring May to 82 exports across 15 articles.
Articles 0018 and 0026 supply three Z80 source listings spanning six
panels. Their 67, 75 and 42 numbered assembler rows include the
printed blank source lines. Article 0025's six addressed panels form
one disassembly. Article 0027's successive BASIC examples remain
separate so copying a revision does not overwrite another example.

Article 0029 retains the title artwork in listings 2 and 4. Two
boundaries remain Uncertain. In listing 5 the fragment beginning
`8: PRINT` resembles the end of listing 6's line 670. In listing 6
the fragment after DATA resembles the end of the memory report in
listing 5's line 310. Neither preceding statement supplies the missing
beginning, so each fragment remains on its own row pending scan review.
All 82 exports matched their generated reader text byte for byte.

Scan review confirmed both gaps in article 0029. In listing 5 the
bottom left of source index 86 ends with line 630. The top right opens
mid-loop before line 650. In listing 6 the bottom right of source
index 87 ends with a comma in line 275. Index 88 begins with the tail
of a quoted memory report. The archive shows the edges of all four
panels. The precise missing text remains uncertain in both listings.

Articles 0022 and 0042 add three downloads. CHKSUM contains 113
consecutively numbered assembler statements across two panels. ROUTINE
contains 83 and accompanies a separate BASIC listing. The printouts
retain all eight and fifteen object-byte continuation rows respectively.
All 85 exports across 17 articles matched their reader entries.

### May 1985 reader and clipboard verification

All 21 articles with identified code items now have exports. AGE
contributes 1,136 numbered assembler rows. Its 137 object-only rows
remain in the archived printout. DISKC1 contributes 48 source rows.
Its assembler report and the adjacent numbered BASIC comments have
separate downloads. In the editor lesson, parenthesized line references
are significant to commands such as L5+1. The text exports retain them.

The CP/M lesson separates C and assembly examples, submit files,
shell commands and program output. The printed trans.c and ltob
excerpts end before a closing brace. Their exports preserve that limit.
All 174 downloads matched their reader entries byte for byte. At a
320-pixel viewport, each link's decoded payload and each clipboard copy
matched its generated file in the volunteer reading room.

### Published corrections to the two incomplete school listings

July 1985 article 0012 identifies the May pages and listing numbers.
It reprints line 640 of listing 5 on page 83, including the loop whose
tail is visible at the top of the second column. For listing 6 on page
84 it prints the full subject DATA and the remaining statements from
275 through 300. The corrected BASIC downloads contain 120 and 130
numbered lines respectively. The May text downloads still show the two
gaps as printed. The exporter reads the July correction items from
their catalogued archive files and checks the May rows before replacement.
