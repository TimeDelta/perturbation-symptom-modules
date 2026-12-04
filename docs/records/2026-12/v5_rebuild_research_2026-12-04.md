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

## 2. Pitavastatin: identity, ATC code and mechanism (decision 9.92 (c))

All pages were read on 4 December 2026 between 20:42 and 20:47 UTC with `experiments/read_public_page.py`, the
GtoPdb REST service with the owner's key as the proxy injects it (no saved file holds it). The saved file of each is
named by the first 16 characters given. In scope: identity, ATC, mechanism. Out of scope and not done: the rule-14
admission parts, affinity values for a target row, the label events, and the wiring itself.

### 2.0 Verdict

| Field | Value | Sources that agree | Disagreement |
|---|---|---|---|
| ChEMBL parent | **CHEMBL1201753** (PITAVASTATIN), as row 123 of `configs/chembl_parent_corrections.csv` holds | ChEMBL_37 (its own hierarchy); GtoPdb ligand 3035 (link and identical InChIKey); DrugCentral 2214 | none on the parent; four notes on the neighbouring identifiers (2.1) |
| ATC code | **C10AA08** (HMG CoA reductase inhibitors) | WHO ATC/DDD index; KEGG DRUG D01862; ChEMBL_37; DrugCentral; SIDER 4.1 `drug_atc.tsv`; RxNav gives the fourth level C10AA | none. Two combination codes also hold it (C10BA13, C10BA14). No code in group N |
| Mechanism target | **HMGCR** (human, UniProt P04035, ChEMBL target CHEMBL402, GtoPdb target 639) and no other | ChEMBL_37 mechanisms (from the US label); the current US label; GtoPdb; KEGG DRUG; DrugCentral | GtoPdb does not tag it the primary target, for want of public human data (2.3) |
| Action type | **INHIBITOR** (competitive) | ChEMBL_37 INHIBITOR; GtoPdb "Inhibitor" / "Inhibition"; US label "an inhibitor of"; KEGG; WHO's class text "competitive inhibitors" | none |

### 2.1 Identity and the ChEMBL parent

**ChEMBL_37** (the pinned release: `data/raw/chembl/chembl_release.json` in the main checkout and the live
`status.json`, `29dc1fb09487a8d2`, both read "ChEMBL_37", release date 2026-05-01).

- `molecule/CHEMBL1201753.json` (`69a4d8710325e852`): pref_name PITAVASTATIN, max_phase 4, first_approval 2009,
  synonyms "Pitavastatin" of types INN and ATC, parent_chembl_id CHEMBL1201753 (its own parent), C25H24FNO4, InChIKey
  `VGYFMXBACGZSIL-MCBHFWOFSA-N`.
- `molecule_form/CHEMBL1201753.json` (`db0a3899a7462a15`): four forms, CHEMBL1201753 (is_parent true) and three
  salts, CHEMBL1237061 PITAVASTATIN CALCIUM (`2f77207ba3a564a8`), CHEMBL3989920 PITAVASTATIN SODIUM
  (`e1d8b81595295be2`) and CHEMBL3989923 PITAVASTATIN MAGNESIUM (`e45851bfb529b986`), each with parent_chembl_id
  CHEMBL1201753.
- `molecule/CHEMBL3392031.json` (`f4590cd962baee8f`), the second cache id of row 123: pref_name null, max_phase null,
  no synonyms, **its own parent in ChEMBL**, InChIKey `VGYFMXBACGZSIL-RTBURBONSA-N`. The first block of the key is
  pitavastatin's, so the atoms and bonds are the same; the SMILES carries both stereocentres and draws the 6,7 double
  bond without geometry (`C=C` where the parent has `/C=C/`). It is a second ChEMBL record of the pitavastatin
  skeleton with the E geometry left unstated, and ChEMBL does not link it to CHEMBL1201753.

**GtoPdb** (independent curation). `services/ligands?name=pitavastatin` (`f096e03c8a5ac3b5`): ligandId 3035, INN
pitavastatin, approved, "FDA (2009)". `services/ligands/3035/structure` (`41bc3d4b13044dea`): IUPAC name
"(E,3R,5S)-7-[2-cyclopropyl-4-(4-fluorophenyl)quinolin-3-yl]-3,5-dihydroxyhept-6-enoic acid", InChIKey
`VGYFMXBACGZSIL-MCBHFWOFSA-N`, identical to the ChEMBL parent's. `services/ligands/3035/databaseLinks`
(`cbf55da14c324c23`): "ChEMBL Ligand" CHEMBL1201753; CAS 147511-69-1; PubChem CID 5282452; DrugCentral 2214.

**DrugCentral** (`drugcentral.org/drugcard/2214`, `e68930adb968eec3`): pitavastatin, CAS 147511-69-1, ChEMBL_ID
CHEMBL1201753 and CHEMBL1237061, IUPHAR_LIGAND_ID 3035, PUBCHEM_CID 5282452, UNII M5681Q5F9P.

**Reading.** The parent is CHEMBL1201753 by ChEMBL's own hierarchy for the calcium salt, and two independent
curations (GtoPdb, DrugCentral) point at the same record, GtoPdb with a structure that matches key for key. Row 123
stands as it is.

**Notes, none of which changes the parent:**

1. **CHEMBL3392031 is joined to pitavastatin by the correction row, not by ChEMBL.** ChEMBL keeps it as its own
   parent with no name and no mechanism. Row 123's sources sentence names ChEMBL's hierarchy for CHEMBL1237061 only;
   for CHEMBL3392031 the ground is the shared skeleton (same first InChIKey block, both stereocentres, double-bond
   geometry unstated). Proposed addition to row 123's `sources`: "CHEMBL3392031 is its own parent in ChEMBL_37 with
   no name; it is the same skeleton with the 6,7 double bond drawn without geometry (InChIKey
   VGYFMXBACGZSIL-RTBURBONSA-N against the parent's VGYFMXBACGZSIL-MCBHFWOFSA-N); GtoPdb ligand 3035 links
   CHEMBL1201753 with the parent's InChIKey (Fable pass of 4 December 2026)".
2. **PubChem CID: the repository keys pitavastatin on 132804 (`CID100132804`); GtoPdb and DrugCentral both give
   5282452.** Not resolved here: PubChem is outside what `experiments/read_public_page.py` may request (only the pKa
   records), and Wikidata's API is closed by its robots file. A SIDER id of the form `CID1...` is STITCH's merged
   ("flat") compound, which need not be the stereo-specific CID a curated database links, and CHEMBL3392031's
   unstated geometry fits that; this is my inference, not something read. SIDER 4.1 itself files `CID100132804`
   under C10AA08 (`data/raw/sider_4.1/drug_atc.tsv`, line 1336, main checkout), so within SIDER the id is
   pitavastatin's. It bears on the perturbation id only, and not on the ChEMBL parent.
3. **RxNorm**: RxNav gives 861634 as pitavastatin, type IN (`ae16566f4f5e4de1`), which is the OnSIDES ingredient row
   123 names. DrugCentral lists "861612 RXNORM", which RxNav gives as Livalo, type BN (`ee8182039b1c3f28`): DrugCentral
   holds the brand concept, not a different ingredient.
4. KEGG DRUG has no entry for the free acid: D01862 is the calcium salt (CAS 147526-32-7), D10568 the calcium
   hydrate, D11092 the magnesium salt (`7235db9b855a7eb9`). The CAS numbers differ from GtoPdb's for that reason.

### 2.2 ATC code

- **WHO ATC/DDD index** (the classification's owner). `https://atcddd.fhi.no/atc_ddd_index/?code=C10AA08`
  (`d2d4d68f36b4ee1b`): "C10AA08 pitavastatin", DDD 2 mg O, under "C10AA HMG CoA reductase inhibitors".
  `https://atcddd.fhi.no/atc_ddd_index/?name=pitavastatin` (`3d9397f0536a3cff`): "Found 3 entries starting with
  'pitavastatin'": C10AA08 pitavastatin, C10BA13 pitavastatin and ezetimibe, C10BA14 pitavastatin and fenofibrate;
  "Last updated: 2026-01-20".
- **KEGG DRUG** `rest.kegg.jp/get/D01862` (`c5a9a7149a42e6aa`): "REMARK ATC code: C10AA08".
- **ChEMBL_37** `molecule/CHEMBL1201753.json`: atc_classifications ["C10AA08"]; `atc_class.json?level5=C10AA08`
  (`7045494811fb8dbf`): who_name pitavastatin. The salt records carry no ATC code, so a lookup by the cache id
  CHEMBL1237061 finds none.
- **DrugCentral**: ATC C10AA08, C10BA13, C10BA14.
- **SIDER 4.1** `drug_atc.tsv` (the pinned copy in the main checkout): `CID100132804	C10AA08`, its only row for the
  drug. So the repository already holds the code and no row of `configs/atc_code_supplements.csv` is needed.
- **RxNav** `rxclass/class/byRxcui.json?rxcui=861634&relaSource=ATC` (`cb17223ea5d7a111`): class C10AA "HMG CoA
  reductase inhibitors" (RxNav files ingredients at the fourth level).

All agree. Every one of these takes the code from WHO in the end, so they are independent as records and not as
judgements, which is all an ATC code admits. No regulator's document was read for it: the UK eMC holds no pitavastatin
product (`www.medicines.org.uk/emc/search?q=pitavastatin`, `5a029c92ab8e649b`: "No search results for pitavastatin"),
the US label carries no ATC code, and `configs/ema_assessment_reports.csv` has no pitavastatin row.

The code is in group C, so pitavastatin does not enter by the group-N rule, as decision 9.92 (c) already says: what
the wiring needs is an admission outside group N (the shape of the substance rows of
`configs/admitted_atc_prefixes.csv`), whose grounds are not in this item's scope.

### 2.3 Mechanism target and action type

- **ChEMBL_37, pinned** (`data/raw/chembl/mechanisms.json`, main checkout) and the live service
  (`mechanism.json?parent_molecule_chembl_id=CHEMBL1201753`, `4e076bfe4f242aa1`, total_count 3), identical: three
  rows, mec_id 1054 (molecule CHEMBL1237061, calcium), 6914 (CHEMBL3989923, magnesium) and 6915 (CHEMBL3989920,
  sodium), each parent_molecule_chembl_id CHEMBL1201753, target_chembl_id **CHEMBL402**, action_type **INHIBITOR**,
  mechanism_of_action "HMG-CoA reductase inhibitor", direct_interaction 1, disease_efficacy 1, reference the FDA
  label `label/2013/022363s012lbl.pdf`. **No row is keyed by CHEMBL1201753 as the molecule, and none by
  CHEMBL3392031**: the mechanism is found through the parent column or through the cache id CHEMBL1237061.
  CHEMBL402 (`target/CHEMBL402.json`, `4cb945dfc24a3179`, and the pinned `targets.json`):
  "3-hydroxy-3-methylglutaryl-coenzyme A reductase", SINGLE PROTEIN, Homo sapiens, P04035, HMGCR.
- **The US label** (the source ChEMBL cites, read in its current version): DailyMed set
  44dcbf97-99ec-427c-ba50-207e0069d6d2, LIVALO, version 12, effective 31 March 2026 (`62d763d66d086f4f`), section
  12.1: "Pitavastatin is an inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the enzyme that
  catalyzes the conversion of HMG-CoA to mevalonate, a rate-limiting step in the biosynthetic pathway for
  cholesterol." The section names no other target.
- **GtoPdb** (independent of the label lineage). `services/ligands/3035/comments` (`cc80a9d99e0a2911`),
  mechanismOfAction: "Like other statins, pitavastatin inhibits HMG CoA reductase (HMGCR) activity. As this enzyme is
  responsible for catalysing the first step of cholesterol synthesis, its inhibition reduces the amount of
  cholesterol produced." `services/ligands/3035/interactions` (`ff75c828921c0762`): one interaction, target 639
  "hydroxymethylglutaryl-CoA reductase", type "Inhibitor", action "Inhibition", selectivity "Selective", species Rat,
  primaryTarget false. Target 639 (`0077d57bc46686e5`, `4b7c3a620f75e7e2`): HGNC HMGCR, human UniProt P04035, ChEMBL
  target CHEMBL402.
- **KEGG DRUG** D01862: "TARGET HMGCR [HSA:3156] [KO:K00021]"; "EFFICACY Antihyperlipidemic, HMG-CoA reductase
  inhibitor".
- **WHO**, the C10AA class text: "This group comprises agents which act as competitive inhibitors of
  3-hydroxy-3-methylglutaryl coenzyme A reductase (HMG CoA reductase)."
- **DrugCentral**: one mechanism row, "3-hydroxy-3-methylglutaryl-coenzyme A reductase", P04035, HMDH_HUMAN,
  INHIBITOR, with "MoA source" CHEMBL, so it is ChEMBL's row again and not a further source.

Lineages: (i) the US label, with ChEMBL and DrugCentral resting on it; (ii) GtoPdb; (iii) KEGG; (iv) WHO's class
definition. They agree on one target, HMGCR, and one action, inhibition.

**Disagreements and gaps, recorded and not settled:**

1. **GtoPdb does not tag HMGCR as pitavastatin's primary target.** Its bioactivityComments: "We have been unable to
   find publicly available bioactivity for this drug at its proposed human target, therefore we have not tagged a
   primary drug target in this instance." Its one interaction is on the rat enzyme. This is a statement about the
   data GtoPdb found, and its own mechanism comment names HMGCR; it is not a different target. A build that reads
   GtoPdb's `primaryTarget` flag would find none for this drug.
2. **One measurement, filed three ways.** GtoPdb's interaction cites Zhao, Zhou and Liu 2009 (PMID 19879766,
   doi:10.1016/j.bmc.2009.10.021; according to PubMed, its MeSH terms include "Rats" and "Liver") as "Ki" 8.9x10^-6,
   pKi 5.1, rat, with "Note this assay used the pitavastatin calcium salt." ChEMBL files the same paper's value for
   CHEMBL1237061 as "IC50 = 8900 nM" against CHEMBL402 (`ca99b7d9f00b07b7`), the assay marked "Homologous protein
   target assigned" (`29dd8072067a98dc`), which is ChEMBL's way of saying the enzyme was not human. DrugCentral shows
   HMDH_RAT IC50 4.98 from ChEMBL. So the parameter is a Ki in one and an IC50 in the others, and 8.9 micromolar
   gives 5.05, which GtoPdb shows as 5.1 and DrugCentral as 4.98. The full text was not read (the abstract gives no
   value). It is the only activity ChEMBL_37 holds for these three molecule ids at CHEMBL402.
3. **The human potency is on no public record read.** DrugCentral shows IC50 8.17 (6.8 nM) at HMDH_HUMAN from
   WOMBAT-PK, a commercial compilation I cannot read; against it the rat value above is about a thousand times
   weaker. Affinity is out of this item's scope, but a `p_affinity` for a curated row should not be taken from
   either without its own check, and the row proposed below leaves it empty.
4. **Other bioactivities exist and are not mechanisms.** DrugCentral lists, from ChEMBL and with no mechanism action,
   RXRA (Kd 4.88) and NR4A2 (EC50 6.92). No source read gives either as a mechanism of pitavastatin, I did not read
   the assays behind them, and they are not proposed. NR4A2 is a nuclear receptor with a known role in midbrain
   dopaminergic neurons (stated from general knowledge, not read in this pass), so I name it for the owner in case
   off-target rows are wanted later; that would be its own question.

Proposed row in the shape of `configs/curated_drug_targets.csv`, if the wiring takes a curated row and not the
ChEMBL mechanism through the parent (which of the two 9.117's wiring uses for this drug is engineering, not decided
here). Sign and magnitude follow the valbenazine row of that file (an INHIBITOR of one target); that `PROTEIN:HMGCR`
is a node of the v5 graph was not checked (`configs/centrally_acting_drugs.csv` row 85 gives `GENE:HMGCR`):

> `CID100132804,pitavastatin,DRUG:CID100132804,PROTEIN:HMGCR,HMGCR,mechanism,INHIBITOR,-1.0,1.0,,,,CHEMBL402,<to check>,"US label set 44dcbf97-99ec-427c-ba50-207e0069d6d2 (LIVALO, version 12, sha 62d763d66d086f4f, read 2026-12-04T20:45Z) section 12.1; ChEMBL_37 mechanisms mec_id 1054, 6914, 6915 (parent CHEMBL1201753, target CHEMBL402, INHIBITOR; their reference is the US label); GtoPdb ligand 3035 (REST, read 2026-12-04T20:43Z): mechanism comment and interaction with target 639, Inhibitor, rat, not tagged primary; KEGG DRUG D01862 TARGET HMGCR","decision 9.92 (c), read on Fable 4 December 2026. The label: ""Pitavastatin is an inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase"". Two lineages AGREE on target and action (the label with ChEMBL; GtoPdb), with KEGG and WHO's C10AA class text (""competitive inhibitors""). GtoPdb tags no primary target: ""We have been unable to find publicly available bioactivity for this drug at its proposed human target"". No affinity entered: the one public value (Zhao 2009, PMID 19879766, 8.9 uM) is on the rat enzyme and is filed as Ki by GtoPdb and IC50 by ChEMBL (docs/records/2026-12/v5_rebuild_research_2026-12-04.md)"`

### 2.4 Sources that failed or were not used

- `www.wikidata.org` (API search): its robots file disallows the address. A refusal, respected.
- `www.medicines.org.uk` (UK eMC): read, and holds no pitavastatin product.
- PubChem: not requested, being outside the reader's pKa scope; so the CID question of 2.1 note 2 is open.
- Zhao et al. 2009 full text: not read.
- The ChEMBL connector was not used: it describes itself as ChEMBL v34, a different release of the provider already
  read at the pinned release.
- Text addressed to an AI assistant: the PubMed connector's metadata reply again ended with the notice headed
  "Important Legal Requirement", telling the tool's user how to word and cite its answers. It is reported here and was
  not acted on as an instruction; the paper is cited above with its DOI as the repository cites any paper. No page
  read with `experiments/read_public_page.py` carried such text or asked whether the visitor is human.

## 3. Summary

**What each item settles.**

1. *HPA (9.155 (4)).* Both pinned files are served by HPA version 26.0 (released 11 November 2026) and are under CC
   BY 4.0, verified today on the version 26 licence page and, as a second route, on each file's data-page entry, the
   download page, the release notes and the zips themselves. The sentence is word for word the one verified on 20
   October, which turns out to have been the version 25 page (still served, same digest). The cluster-type file also
   carries Siletti et al. 2023's data under CELLxGENE's CC BY 4.0, which row 25 should say. Proposed licence and
   version cells for rows 24 and 25 are in 1.4.
2. *Pitavastatin (9.92 (c)).* ChEMBL parent CHEMBL1201753 (row 123 stands); ATC C10AA08, which SIDER 4.1 already
   files under `CID100132804`; one mechanism target, human HMGCR (CHEMBL402, P04035), action INHIBITOR. Each rests on
   at least two independent sources that agree. A proposed addition to row 123 is in 2.1 and a proposed target row
   in 2.3.

**Left for the owner.**

- Which per-type HPA file is pinned: the unlisted `rna_single_nuclei_cluster_type.tsv.zip` (member dated before the
  release) or the listed `rna_single_nuclei_cell_type.tsv.zip`. Raised on 28 November; not found ruled.
- Whether pitavastatin's PubChem CID (132804 in the repository, 5282452 in GtoPdb and DrugCentral) should be looked
  up on PubChem, which needs either the owner opening the page or a widening of the PubChem exception.
- Whether a target row for pitavastatin carries an affinity, and from where (the only public value is rat and about
  a thousand times weaker than the commercial human figure).
- Nothing in this record is built: the cells of `docs/data_sources.md`, row 123's sources sentence and the proposed
  target row are proposals. This record is not yet in `configs/documentation_registry.json`, which this pass was told
  not to edit.

**Sources that failed.** Wikidata (robots refusal); UK eMC (no pitavastatin product); PubChem (not requested, out of
scope of the exception); the full text of Zhao et al. 2009 (not read); for HPA, the CELLxGENE collection record and
the Siletti data availability statement (not read, as the earlier pass of today reports). No permission request was
left unanswered, and no model fallback occurred.
