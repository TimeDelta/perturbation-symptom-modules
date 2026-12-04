# Two checks owed before the v5 data-layer rebuild (Fable pass, 4 December 2026)

Status: a record of a research pass, on Fable (Fable 5.2, `claude-fable-5-2`, no fallback). Nothing here is built or
ruled: no code, config, `docs/open_decisions.md` or `docs/data_sources.md` is edited, and the cells and rows below are
proposals. Working log: `v5_rebuild_research_2026-12-04.progress.md` beside this file. Saved pages, each with its
address, time and SHA-256 in a `.json` beside it: `data/raw/public_pages/fable_2026-12-04/v5_rebuild/` in the worktree
`.claude/worktrees/agent-a8761775cdea7184d`, which the repository does not track (file names are the first 16
characters of the SHA-256).

1. Decision 9.155 (4): the licence of the two pinned Human Protein Atlas downloads (section 1).
2. Decision 9.92 (c): pitavastatin's identity, ATC code and mechanism (section 2).
3. Summary (section 3).

## 1. The licence of the two pinned HPA downloads (decision 9.155 (4))

The pins, read in `scripts/fetch_raw_sources.sh` (lines 171 and 172):

| File | Address | SHA-256 | `docs/data_sources.md` |
|---|---|---|---|
| brain regions | `https://www.proteinatlas.org/download/tsv/rna_brain_region_hpa.tsv.zip` | `a6cd5e1423085c56f673ee4771f5dbca9a0ef4ecb257d7efa3f06b7887b4340d` | table row 24 (file line 29) |
| single-nucleus cluster types | `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_cluster_type.tsv.zip` | `b24e46d48e12a8c2944cfe3c48191d62b1c93f207cd8f78d6a942d5ed7870edf` | table row 25 (file line 30) |

### 1.0 Verdict

- **Both files are HPA version 26.0, released 11 November 2026, and HPA's licence for that version is CC BY 4.0.
  Verified by two routes for each file** (the licence page of the version 26 site; and the file's own entry on HPA's
  data page, which names the version and states no other term, with the zip holding no licence text).
- **The licence sentence is the same in version 25 and version 26**, and the digest recorded for the reading of 20
  October 2026 is the version 25 page, still served at `v25.proteinatlas.org`, so the copy the row calls "not kept" can
  be fetched again.
- **Row 25's file carries a third-party term as well** (the nuclei are Siletti et al. 2023's, taken from CELLxGENE: CC
  BY 4.0 with attribution to the contributors), which the row does not say yet. Row 24's file is HPA's own data and
  carries none that HPA names.
- **One thing is not as the rows assume, and is the owner's**: the pinned cluster-type address is not on HPA's version
  26 data page, and its member is dated 25 October 2026, before the release. HPA lists
  `rna_single_nuclei_cell_type.tsv.zip` instead (a different file: 5,246,206 bytes, SHA-256 `e3b09b5d...4be1c`, member
  dated 10 November). This was found on 28 November (`docs/drafts/hpa_cluster_type_mapping_2026-11-28.md`, section 6)
  and I did not find it ruled in row 9.155. It does not change the licence; it does change what "the release" of the
  row 25 file means, so the proposed version cell says it.

### 1.1 Route 1: the licence page

`https://www.proteinatlas.org/about/licence`, read 4 December 2026 20:39 UTC with `experiments/read_public_page.py`;
167,896 bytes; SHA-256 `d42a414190930de7095e17ebc035d06e8a433df3af1fdd4d2675a7c2738e6c7e`; saved as
`d42a414190930de7.html`. The same bytes as the reading of 18:20 UTC today
(`docs/records/2026-12/hpa_per_cluster_file_licence_2026-12-04.md`), read again here and not copied:

> "The Human Protein Atlas is licensed under the Creative Commons Attribution 4.0 International License for all
> copyrightable parts of our database. Data subject to third-party constraints may also be included and it is the
> responsibility of users of the Human Protein Atlas to ensure that their utilization of the data does not infringe
> any of the rights of such third parties. Some major external data sources and their licenses are shown here."

The link behind the licence's name is `https://creativecommons.org/licenses/by/4.0/`. The next sentence: "While we
encourage you to use our resource for your research and commercial purposes, we want to ensure that our content is
given proper citation in all cases where it is used." For downloaded data the page asks for a citation of "the
specific image, gene, or data used and the URL that links directly to that information", in the form
"image/gene/data available from v##.proteinatlas.org . Where ## indicates the desired version of the atlas".

**Which release this page speaks for.** The page itself names no release. Two readings today tie it to version 26:

- `https://v26.proteinatlas.org/about/licence` answers 302 to `https://www.proteinatlas.org/about/licence` (the same
  bytes), and `https://v26.proteinatlas.org/about/download` likewise to the www download page. So the www site is
  the version 26 site.
- `https://v25.proteinatlas.org/about/licence` answers 200 with a different page: 127,946 bytes, SHA-256
  `4c9b589b90bd63fd0b1fe63ea528e7df80287ede333ab8762960742c13301678`, saved as `4c9b589b90bd63fd.html`. Its first 16
  characters are the digest `docs/data_sources.md` row 24 records for the reading of 20 October 2026. So that reading
  was of the version 25 page, and the three later digests (`7d4ce882abeaa0eb` on 28 November and 3 December,
  `d42a414190930de7` today) are of the version 26 page. The version 25 page carries the same sentence, word for word,
  through "... the rights of such third parties. Some major external data sources and their licenses are shown here."

So the licence did not change between the release pinned until 27 November and the one pinned since.

### 1.2 Route 2: the release, the download page, each file's entry, and the files themselves

**The release.** `https://www.proteinatlas.org/about/releases`, read 20:39 UTC; 1,627,710 bytes; SHA-256
`2c371b785aa480c22d7818695cdb9a98c0a36b3c5e21364408ee41456db6b347`; saved as `2c371b785aa480c2.html`:

- "Protein Atlas version 26.0", "Release date: 2026.11.11", "Ensembl version: 109". The entry before it is "Protein
  Atlas version 25.1", "Release date: 2026.05.25".
- Under "Brain": "Bulk RNA-seq data from microdissected brain regions have been refined by removing anatomically
  ambiguous samples and revising the regional organization. Choroid plexus samples have been removed from the Brain
  resource but remain available in the Tissue resource, while white matter is now included as a regional domain within
  the corresponding brain regions (cerebral cortex, cerebellum and spinal cord)." That is the change from 13 regions to
  11 that decision 9.155 (2) records.
- Under "Single Cell": "The brain single nuclei data, based on the same dataset as before but with updated clustering
  and cell type naming, has been moved to the Brain resource." That is the change from 34 cluster types to 48.
- The release notes state no change of licence or terms.

The files were fetched on 23 November 2026, twelve days after that release, and their zip members are dated 10
November and 25 October 2026. The pin before 27 November was fetched on 7 October 2026, when version 25.1 was current.

**The download page.** `https://www.proteinatlas.org/about/download`, read 20:39 UTC; 181,476 bytes; SHA-256
`75dc39a3eb19594c5695cec932e7378fc27122cff0386e1cb085fe1521f74ffc`; saved as `75dc39a3eb19594c.html`: "The data files
represented here includes data available in the Human Protein Atlas version 26.0." Its "Brain" table has "RNA gene
expression (HPA)", count 11, "Gene level RNA seq data for 11 brain regions in the HPA dataset used for expression
profiling and classification", 20162 genes; its "Single nuclei brain" table has "RNA expression for genes across 48
cell types", 19580 genes, linking `/humanproteome/single+cell/single+nuclei+brain/data#cluster_types`. The page states
no licence for any file; its only licence text is the footer link "LICENCE & CITATION" to the page of 1.1.

**Row 24's file, its entry.** `https://www.proteinatlas.org/humanproteome/brain/data`, read 20:39 UTC; 194,356 bytes;
SHA-256 `5ce2b6a117babfd53bd6a75a348fe5299c8b2d81037a96ab81281b01240c18f5`; saved as `5ce2b6a117babfd5.html`. Under "HPA
brain region data", followed by the link `rna_brain_region_hpa.tsv.zip`:

> "Transcript expression levels summarized per gene in 11 regions based on samples from the Human Brain Tissue Bank
> (HBTB; Semmelweis University, Budapest) analysed with RNA-seq on the MGI platform. The tab-separated file includes
> Ensembl gene identifier, analysed region, transcripts per million ("TPM"), protein-transcripts per million ("pTPM")
> and normalized expression ("nTPM"). The data is based on The Human Protein Atlas version 26.0 and Ensembl version
> 109."

The entry states no licence and no condition. The data are HPA's own sequencing of tissue-bank samples, not a
third-party dataset; the entries for the GTEx and FANTOM5 brain files on the same page say "The data was obtained
from GTEx" and "obtained from FANTOM5", and this one says no such thing. HPA's table of third-party sources (1.1)
lists Ensembl, whose identifiers the file carries; Ensembl is not among the constraints that matter to the project's
use (`docs/data_sources.md` has its own row for it).

**Row 25's file, its entry.** `https://www.proteinatlas.org/humanproteome/brain/cell+type/data`, read 20:39 UTC;
279,877 bytes; SHA-256 `4f57189d9c798f5660061096bad725211f1353283a22baadb62338f8e5bc5d54`; saved as
`4f57189d9c798f56.html` (the same bytes as 18:20 UTC today). **The pinned file name does not appear on the page.** The
entry for the per-type table is, under "Cell type data":

> "Transcript expression levels summarized per gene in 48 cell types from 11 brain regions. The tab-separated file
> includes Ensembl gene identifier ("Gene"), gene name ("Gene name"), analysed sample ("Cell type") and normalized
> expression ("nCPM")."

followed by the link `rna_single_nuclei_cell_type.tsv.zip`. The entry states no licence and no condition, and, unlike
the brain-region entry, no version; the version comes from the download page above. The pinned file has the column
"Cluster type" where this entry says "Cell type".

**The files themselves.** Both pinned addresses were fetched again today (20:40 UTC) and serve the pinned bytes:
2,096,025 bytes, SHA-256 `a6cd5e14...4340d`; 5,254,086 bytes, SHA-256 `b24e46d4...70edf` (saved as
`a6cd5e1423085c56.txt` and `b24e46d48e12a8c2.txt`). The listed `rna_single_nuclei_cell_type.tsv.zip` is 5,246,206
bytes, SHA-256 `e3b09b5d8feab271eb4e82489f6d20d91ef515295bdbdd6ebb33983a4784be1c`, as on 28 November. Opened with
Python's `zipfile`: each pinned archive has an empty archive comment and one member with no comment
(`rna_brain_region_hpa.tsv`, 10,888,262 bytes, dated 2026-11-10 19:31:58; `rna_single_nuclei_cluster_type.tsv`,
46,044,977 bytes, dated 2026-10-25 16:19:44); the first line of each is the column header and the second a data row.
Neither file holds a licence text, a readme, a version string or a comment line. `www.proteinatlas.org/robots.txt`
(read 20:40 UTC) disallows only two image patterns.

### 1.3 The third-party term on row 25's file

HPA's licence covers "all copyrightable parts of our database" and leaves third-party data to the user. Read again
today:

- `https://www.proteinatlas.org/humanproteome/brain/cell+type/method` (20:40 UTC; 286,160 bytes; SHA-256
  `fedddc260c20e4f41c1a9e609401a0b1a5bffa798537e020b36ec3fd8cdc3385`, the same bytes as 18:20 UTC): "The Single Nuclei
  Brain Section incorporates data generated externally by Siletti K et al. (2023)" and "The entire filtered snRNA-seq
  dataset (~3 million nuclei) was downloaded from the CellxGene browsing tool (", linking
  `https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443`.
- `https://cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data` (20:40 UTC; 94,485 bytes; SHA-256
  `c7f3232c9e5301130654b05bc1bf78d0f4a45791991ce5c9670f521ed19db0d4`, unchanged): "If I choose to publish this data
  publicly on CELLxGENE Discover, I understand that (1) anyone will be able to access it subject to a CC-BY 4.0
  license, meaning they can download, share, and use the data without restriction beyond providing attribution to the
  original data contributor(s)".

So the cluster-type table is used under CC BY 4.0 twice: cite the Human Protein Atlas (version 26.0) and Siletti et
al. 2023. This is the finding of `hpa_per_cluster_file_licence_2026-12-04.md` for the per-cluster file, and it holds
for the per-type file for the same reason (the same nuclei, the same HPA processing). What that pass could not read,
I did not read either: the collection's own record (`api.cellxgene.cziscience.com` is a requested block) and the
Siletti paper's data availability statement. The Allen Institute's CC BY-NC 4.0 on its own copy of the atlas is as the
cluster-400 row of `docs/data_sources.md` records it, and the owner settled it for the project on 4 December 2026
(decision 9.155 (16), quoted in row 26 of `docs/data_sources.md`).

### 1.4 Proposed cells

**Row 24 (brain regions), licence cell.** Proposed in place of the current cell:

> **CC BY 4.0, verified on Fable on 4 December 2026 for HPA version 26.0, the release pinned since 27 November 2026
> (decision 9.155 (4))**: "The Human Protein Atlas is licensed under the Creative Commons Attribution 4.0
> International License for all copyrightable parts of our database. Data subject to third-party constraints may also
> be included and it is the responsibility of users of the Human Protein Atlas to ensure that their utilization of the
> data does not infringe any of the rights of such third parties." (proteinatlas.org/about/licence, to which
> v26.proteinatlas.org/about/licence redirects, read with `experiments/read_public_page.py`; sha256 first 16
> d42a414190930de7). Second route: the file's entry on HPA's data page states no term of its own and reads "The data
> is based on The Human Protein Atlas version 26.0 and Ensembl version 109" (proteinatlas.org/humanproteome/brain/data;
> sha256 first 16 5ce2b6a117babfd5); the download page reads "The data files represented here includes data available
> in the Human Protein Atlas version 26.0" (proteinatlas.org/about/download; sha256 first 16 75dc39a3eb19594c); the zip
> holds no licence text. The data are HPA's own ("samples from the Human Brain Tissue Bank (HBTB; Semmelweis
> University, Budapest)"), so no third-party term that HPA names reaches the file
> (`docs/records/2026-12/v5_rebuild_research_2026-12-04.md`). **History**: the same sentence, word for word, was
> verified on 20 October 2026 on the version 25 page (sha256 first 16 4c9b589b90bd63fd, still served at
> v25.proteinatlas.org/about/licence, read again 4 December 2026) and on 28 November 2026 on the version 26 page
> (sha256 first 16 7d4ce882abeaa0eb). This row and the two below read "CC BY-SA 4.0" until 20 October 2026, which
> neither page states.

**Row 24, version and date cell.** Proposed addition at the head of the current cell, the rest (bytes, hash, member
date, counts, history) kept as it is:

> **HPA version 26.0 (released 11 November 2026, Ensembl 109; proteinatlas.org/about/releases, read 4 December
> 2026)**; fetched 2026-11-23 (15:42 UTC) ... [the current text] ... The address served the same bytes on 4 December
> 2026. **History**: the pin until 27 November 2026 was fetched on 7 October 2026, when version 25.1 (released 25 May
> 2026) was current.

**Row 25 (cluster types), licence cell.** Proposed in place of "CC BY 4.0, verified 20 October 2026 and again 28
November 2026 (the quote in the row above)":

> **CC BY 4.0 (HPA version 26.0), verified on Fable on 4 December 2026 (the quote and routes of the row above), and
> CC BY 4.0 on the third-party data inside it, with attribution to Siletti et al. 2023.** HPA: "The Single Nuclei
> Brain Section incorporates data generated externally by Siletti K et al. (2023)" and "The entire filtered snRNA-seq
> dataset (~3 million nuclei) was downloaded from the CellxGene browsing tool", linking collection
> 283d65eb-dd53-496d-adb7-7570c7caa443 (proteinatlas.org/humanproteome/brain/cell+type/method; sha256 first 16
> fedddc260c20e4f4); CELLxGENE's condition for every public collection is the quote of the atlas aggregate row (sha256
> first 16 c7f3232c9e530113, unchanged). HPA's data page states no term for the per-type table
> (proteinatlas.org/humanproteome/brain/cell+type/data; sha256 first 16 4f57189d9c798f56) and the zip holds no licence
> text. Not read: the collection's own record and the paper's data availability statement, as the row below records.
> The Allen Institute's CC BY-NC 4.0 on its own copy is as the cluster-400 row records it and was settled for the
> project by decision 9.155 (16) (`docs/records/2026-12/v5_rebuild_research_2026-12-04.md`).

**Row 25, version and date cell.** Proposed addition at the head of the current cell, the rest kept:

> **Served by the HPA version 26.0 site (released 11 November 2026; proteinatlas.org/about/releases, read 4 December
> 2026), at an address version 26.0's data page does not list**: the page lists `rna_single_nuclei_cell_type.tsv.zip`
> (5,246,206 bytes, sha256 e3b09b5d8feab271eb4e82489f6d20d91ef515295bdbdd6ebb33983a4784be1c, member dated 10 November
> 2026, column "Cell type"), and the pinned file's member is dated 25 October 2026, before the release; the two hold
> the same 48 types and 19,580 genes and differ in 409,812 values, in substance only for lymphocytes
> (`docs/drafts/hpa_cluster_type_mapping_2026-11-28.md`, section 6, measured 28 November 2026). Which of the two is
> pinned is the owner's. Fetched 2026-11-23 (15:42 UTC) ... [the current text] ... The address served the same bytes
> on 4 December 2026.

The "Use" cell of row 25 says the release "cannot be read yet"; that is about the build and not about the licence, and
is out of this item's scope, but it will be stale once the mapping of 9.155 (6) to (13) is built.

### 1.5 Not done, and for the owner

- **For the owner: which per-type file is pinned.** The pinned `rna_single_nuclei_cluster_type.tsv.zip` is an
  unlisted file built before the release; HPA's version 26.0 page documents `rna_single_nuclei_cell_type.tsv.zip`.
  Both are served today. The licence is the same for both. The citation HPA asks for ("data available from
  v26.proteinatlas.org") is to a listed file.
- Not read: the CELLxGENE collection's own record; the Siletti paper's data availability statement (both as the
  per-cluster pass reports).
- I did not compare the two per-type files again; the differences quoted are the measurement of 28 November 2026.
- No page read for this item refused, asked whether the visitor is human, or carried text addressed to an AI
  assistant.
