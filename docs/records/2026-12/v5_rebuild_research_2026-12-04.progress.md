# Progress log: v5 rebuild research pass (Fable, 4 December 2026)

Model: Fable 5.2 (`claude-fable-5-2`). Report: `v5_rebuild_research_2026-12-04.md` beside this file.
Saved pages: `data/raw/public_pages/fable_2026-12-04/v5_rebuild/` in the worktree
`.claude/worktrees/agent-a8761775cdea7184d` (not tracked by the repository).

## Step 0 (start)
- Read `scripts/fetch_raw_sources.sh` lines 156-175: the two HPA pins are
  `rna_brain_region_hpa.tsv.zip` sha256 a6cd5e14...4340d and `rna_single_nuclei_cluster_type.tsv.zip` sha256 b24e46d4...70edf.
- Read `docs/data_sources.md` HPA rows (file lines 29 and 30) and `docs/records/2026-12/hpa_per_cluster_file_licence_2026-12-04.md`.
- Read `configs/chembl_parent_corrections.csv` row 123 (pitavastatin: cache CHEMBL1237061;CHEMBL3392031, parent CHEMBL1201753).
- Next: read decision 9.155 (4) and 9.92 (c), the 3 December HPA record, then HPA's licence page.

## Step 1: item 1, HPA pages (all read 4 December 2026, 20:39-20:40 UTC, `experiments/read_public_page.py`; saved under the pages directory as `<first 16 of sha256>.html|.txt` with a `.json` beside each)
- `www.proteinatlas.org/about/licence`: 167,896 bytes, sha256 d42a414190930de7095e17ebc035d06e8a433df3af1fdd4d2675a7c2738e6c7e
  (same bytes as the reading of 18:20 UTC today by the per-cluster-file pass). Sentence unchanged: "The Human Protein Atlas is
  licensed under the Creative Commons Attribution 4.0 International License for all copyrightable parts of our database. Data
  subject to third-party constraints may also be included ..." Link behind the licence name: https://creativecommons.org/licenses/by/4.0/.
- `www.proteinatlas.org/about/download`: 181,476 bytes, sha256 75dc39a3...f74ffc. "The data files represented here includes data
  available in the Human Protein Atlas version 26.0." States no licence of its own (footer link only). Brain: "RNA gene expression
  (HPA) 11 ... 20162"; Single nuclei brain: "RNA expression 48 RNA expression for genes across 48 cell types 19580".
- `www.proteinatlas.org/about/releases`: 1,627,710 bytes, sha256 2c371b78...6b347. "Protein Atlas version 26.0 Release date:
  2026.11.11 Ensembl version: 109". Previous: "Protein Atlas version 25.1 Release date: 2026.05.25". Brain notes of 26.0 describe
  the regional refinement (choroid plexus removed, white matter folded in) and the single-nuclei re-clustering: matches 13 -> 11
  regions and 34 -> 48 types. So the pinned release is version 26.0; the pin before 27 November (fetched 7 October) was 25.1.
- `www.proteinatlas.org/humanproteome/brain/data`: sha256 5ce2b6a1...c18f5. Entry of `rna_brain_region_hpa.tsv.zip`: "...11 regions
  based on samples from the Human Brain Tissue Bank (HBTB; Semmelweis University, Budapest) analysed with RNA-seq on the MGI
  platform. ... The data is based on The Human Protein Atlas version 26.0 and Ensembl version 109." No licence term in the entry.
- `www.proteinatlas.org/humanproteome/brain/cell+type/data`: sha256 4f57189d...5d54 (same bytes as 18:20 UTC). Lists
  `rna_single_nuclei_cell_type.tsv.zip` ("48 cell types from 11 brain regions", column "Cell type"); does NOT list the pinned
  `rna_single_nuclei_cluster_type.tsv.zip` (already found on 28 November, `docs/drafts/hpa_cluster_type_mapping_2026-11-28.md` section 6).
  The download page's link for the 48-type row is `/humanproteome/single+cell/single+nuclei+brain/data#cluster_types`.
- `v26.proteinatlas.org/about/licence` and `/about/download`: both 302 to the www pages (same bytes). So www is version 26.
- `v25.proteinatlas.org/about/licence`: 127,946 bytes, sha256 4c9b589b90bd63fd0b1fe63ea528e7df80287ede333ab8762960742c13301678.
  First 16 = the digest `docs/data_sources.md` records for the reading of 20 October 2026, so that reading was of the version 25
  page and the copy "not kept" is recoverable there. Same licence sentence word for word.
- The two pinned addresses fetched again: both serve the pinned bytes today (a6cd5e14...4340d 2,096,025 bytes;
  b24e46d4...70edf 5,254,086 bytes). The listed `rna_single_nuclei_cell_type.tsv.zip` is e3b09b5d...4be1c, 5,246,206 bytes (as on 28 November).
- Zip headers of the pinned copies in the main checkout (`data/raw/hpa/`): archive comment empty, one member each
  (`rna_brain_region_hpa.tsv` 10,888,262 bytes dated 2026-11-10 19:31:58; `rna_single_nuclei_cluster_type.tsv` 46,044,977 bytes
  dated 2026-10-25 16:19:44), first line a header, no licence text.
- `www.proteinatlas.org/robots.txt`: disallows only two image patterns.
- Next: method page for the single-nuclei data (third party) and CELLxGENE's licence statement; then write section 1.

## Step 2: item 1, third party (read 20:40 UTC)
- `www.proteinatlas.org/humanproteome/brain/cell+type/method`: sha256 fedddc26...c3385 (same bytes as 18:20 UTC). "generated
  externally by Siletti K et al. (2023)"; "downloaded from the CellxGene browsing tool"; link to collection 283d65eb-....
- `cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data`: sha256 c7f3232c...b0d4 (unchanged). "subject to a CC-BY 4.0 license ...".
- `www.proteinatlas.org/humanproteome/brain/method`: sha256 4c1259d9...57e4. Names the Human Brain Tissue Bank; no licence term.
- Section 1 of the report written (verdict, routes, proposed cells for rows 24 and 25). Committed.
- Next: item 2, pitavastatin. Local ChEMBL_37 mechanisms on disk first, then ChEMBL API/connector, WHO ATC, GtoPdb REST, a second ATC source.
