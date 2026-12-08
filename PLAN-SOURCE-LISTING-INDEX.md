# Archive-derived source listing index

**Status — collection-wide index pass complete for the 43 inventoried paper volumes.** The index lets a reader find a printed listing by volume, article, printed label, or known filename and trace it to the preserved restoration. The index must build from versioned metadata and restored text with the original PDFs, page images, and CDs offline. The reading room may consume the resulting index.

The completed logical-line pass supplies reviewed listing boundaries, export recipes, and source references. Its 7,756 paper exports across 1,024 article witnesses and 43 dated volumes provide a baseline for checking coverage. The completed pass identifies 6,237 listings with 6,324 paper witnesses. CD restorations remain verification material. [Logical-line restoration plan and completion record](PLAN-CODE-LINE-WRAPPING.md)

## Build and read the index

From the repository root, run `python3 tools/source_listing_index.py`. Open `work/source-listing-index/index.md` to browse by volume and article or search for a caption or filename. A page number refers to a recorded printed folio. Where that folio is unknown, the index gives the scan or PDF index used in the cited article package.

The same directory contains `index.json` with the listing and witness records, `coverage.json` with volume counts and open identity questions, and `export-candidates.json` with the disposition of each paper export. Run `python3 -m unittest discover -s tests -p test_source_listing_index.py` to check offline regeneration.

## 1. Establish listing identity

Use one entry per printed listing within its owning article. Use the volume and article identifiers already established by the restoration. Reuse a durable listing identifier when available. When one is needed, assign it in the owning article's metadata so a filename change or a newly discovered listing does not change an existing entry's identity.

- Preserve the original article title, listing label or caption, and printed order. An unnumbered or untitled listing can be located by its article, order, and first printed page.
- Keep a listing together across panels, columns, or pages when the archive establishes their sequence. A repeated label such as “List 2” in another article has its own identity.
- Associate a scan and a PDF witness with one entry when their article, content, and position support the match. Retain each witness's source references and any documented differences. If identity remains uncertain, keep the candidates individually traceable and record the open question.
- Describe the role of each associated artifact. An assembler printout and a source-only export can represent the same listing. A run transcript, flowchart, or caption can document that listing. A separately printed command listing or addressed dump can qualify in its own right.
- Include partial and image-only listings. An archived panel identifier and the article's existing evidence can establish an entry while transcription is pending.

## 2. Separate editorial records from generated files

Read article maps, listing groups, figure evidence, and logical-line recipes directly from their preserved locations. Record a new editorial decision with its article or volume only when those records cannot express the relationship, such as two separately cataloged panels forming one listing. Preserve the reason and the source identifiers that support it. Reuse Join, Keep, and Uncertain decisions by reference. Indexing requires no fresh OCR or byte transcription. [Archive storage plan](PLAN-ARCHIVE-STORAGE.md)

Generate a machine-readable collection index and a human-readable volume and article index from the same entries. Use stable ordering by volume, article, and printed listing order. The generated entry should expose:

- Listing identity, original titles and labels, and known filenames.
- Listing kind, language or dialect, and machine when supported by the restoration. Leave unknown values explicit.
- Ordered page, region, or block references for each witness, including the archive package that gives those identifiers meaning.
- Available text forms and their export recipe identifiers, transcription availability, and links to applicable uncertainty notes.

Keep generated indexes in the project's generated-output locations. A clean build can recreate them without a prior inventory, materialized export, reading-room build, or network service.

## 3. Pilot the identity rules

| Archived case | Expected index result |
| --- | --- |
| April 1984, 휴식의 시간 | Two entries in printed order. Looking up the article finds both lists. Looking up List 2 within it resolves to that program and its own source regions. |
| November 1984, article 0001, Listing 4 | One listing with assembly-source and printout forms. Its flowchart is a related figure. Each form remains individually traceable. |
| September 1984, article 0026, SAM and RECITER | Two image-only dump entries spanning 39 panels. Each entry identifies its ordered panels and reviewed address ranges. |
| March 1984, article 0020, binary search | Check the Pascal listing in both paper witnesses. Retain both sets of archive references under the verified listing identity. |

Validate the pilot against hand-checked expected entries before extending the generator across volumes. Exercise lookup by printed article title, article-local label, and export filename. Verify that a reader can locate an image-only listing while its source media are offline.

## 4. Roll out and verify

1. Enumerate candidates from each restored paper volume. Include figure-backed listings and material held in article blocks. Reconcile each available export with its listing or its documented role as supporting material.
2. Report distinct listings, paper witnesses, associated exports, image-only entries, and unresolved identity questions separately. Account for differences from the logical-line baseline by volume. Preserve candidate references when a match requires further review.
3. Validate unique listing identifiers, article ownership, printed order, resolvable metadata references, and export recipe identifiers. Check that regenerating the index leaves restoration records intact.
4. Run the generator twice from empty output directories with original media offline and the reading room absent. Require byte-identical indexes and successful pilot lookups in both builds.

The index pass is complete when every inventoried candidate has a documented disposition, all indexed references pass validation, and both indexes can be regenerated under those conditions. Record the volume coverage, verification results, and remaining uncertainties in the restoration progress log.
