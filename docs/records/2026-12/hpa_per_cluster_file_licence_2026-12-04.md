# The licence of HPA's per-cluster file `rna_single_nuclei_brain_cluster.tsv.zip` (Fable pass, 4 December 2026)

Status: a record of a research pass, on Fable (Fable 5.2, `claude-fable-5-2`, no fallback). The owner asked for it on
4 December 2026 ("sure"), because the file may become an input for computing a per-cluster normalisation factor.
Nothing here is built or ruled: `docs/data_sources.md`, `scripts/fetch_raw_sources.sh` and the decision log are not
edited; the row of section 4 is a proposal. Working log: `hpa_per_cluster_file_licence_2026-12-04.progress.md` beside
this file. Saved pages, each with its address, time and SHA-256:
`data/raw/public_pages/fable_2026-12-04/hpa_per_cluster_file_licence/` in the main checkout, which the repository does
not track.

The file: `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip`, Human Protein Atlas
version 26.0, saved on 3 December 2026 (15:35 UTC) by the pass of
`docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md` (section 2, source C); 137,418,840 bytes, SHA-256
`6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6`, recomputed on the saved copy today and equal.

## 0. Verdict

1. **HPA's licence, CC BY 4.0, covers this file as it covers HPA's other downloads. Verified.** The licence page
   reads today as the `docs/data_sources.md` rows quote it; the file's entry on HPA's data page states no term of its
   own; the zip holds no licence text. (Section 1.)
2. **A third-party term reaches the file through the Siletti data, and it is CC BY 4.0 with attribution to Siletti et
   al. 2023. Verified for the platform; the collection's own record was not read.** HPA says the nuclei were
   "generated externally by Siletti K et al. (2023)" and "downloaded from the CellxGene browsing tool", and links
   CELLxGENE collection 283d65eb-dd53-496d-adb7-7570c7caa443, the collection of the repository's atlas rows.
   CELLxGENE's condition for every public collection is "a CC-BY 4.0 license ... without restriction beyond providing
   attribution to the original data contributor(s)". HPA's own table of third-party sources does not list Siletti,
   CELLxGENE or the Allen Institute. (Section 2.)
3. **So the file is used under CC BY 4.0 twice over: cite the Human Protein Atlas (version 26.0) and Siletti et al.
   2023.** No term read forbids the project's use (research, not redistributed).
4. **One question is inherited, not new, and is the owner's**: the Allen Institute shares its own copy of the same
   atlas under CC BY-NC 4.0 (read again today). HPA did not take the data from that copy, so by the reading the
   cluster-400 row already sets out for the owner, CC BY 4.0 governs. The difference matters only for commercial use
   or redistribution of derived tables, and HPA's page speaks to it only for HPA's own part ("for your research and
   commercial purposes"). (Section 2.4.)
5. **Not verified** (section 3): the CELLxGENE collection's own record; the Siletti paper's data availability
   statement; that the address serves today the bytes saved on 3 December.

## 1. Does HPA's licence cover this download as it covers the others?

### 1.1 The licence page as it reads today

`https://www.proteinatlas.org/about/licence`, read 4 December 2026 18:20 UTC with `experiments/read_public_page.py`;
167,896 bytes; SHA-256 `d42a414190930de7095e17ebc035d06e8a433df3af1fdd4d2675a7c2738e6c7e`; saved as
`d42a414190930de7.html`. The bytes differ from the copy of 28 November 2026 (first 16 `7d4ce882abeaa0eb`); the
sentences the rows quote are unchanged, word for word:

> "The Human Protein Atlas is licensed under the Creative Commons Attribution 4.0 International License for all
> copyrightable parts of our database. Data subject to third-party constraints may also be included and it is the
> responsibility of users of the Human Protein Atlas to ensure that their utilization of the data does not infringe
> any of the rights of such third parties. Some major external data sources and their licenses are shown here."

The page makes no exception for any download and names no release. Also on it:

- "While we encourage you to use our resource for your research and commercial purposes, we want to ensure that our
  content is given proper citation in all cases where it is used."
- Under "Specific citation to images, genes, or data": "If you use images, or reference a specific gene, or other
  data downloaded from the site, in addition to citing the Human Protein Atlas, please also cite the specific image,
  gene, or data used and the URL that links directly to that information in a manner that will allow a third party to
  navigate to that image or data on the site." and "image/gene/data available from v##.proteinatlas.org . Where ##
  indicates the desired version of the atlas."

### 1.2 The download page and the file's entry

`https://www.proteinatlas.org/about/download`, read 18:20 UTC; 181,476 bytes; SHA-256
`75dc39a3eb19594c5695cec932e7378fc27122cff0386e1cb085fe1521f74ffc`; saved as `75dc39a3eb19594c.html`.

- "The data files represented here includes data available in the Human Protein Atlas version 26.0."
- Its section "Single nuclei brain" has five entries; the one for this file reads count 832, "RNA expression for genes
  across 832 clusters", 19580 genes, and links to `/humanproteome/single+cell/single+nuclei+brain/data#cluster_data`.
  The download page states no licence and no term for any single file.

`https://www.proteinatlas.org/humanproteome/single+cell/single+nuclei+brain/data`, which answered 301 to
`https://www.proteinatlas.org/humanproteome/brain/cell+type/data`; read 18:20 UTC; 279,877 bytes; SHA-256
`4f57189d9c798f5660061096bad725211f1353283a22baadb62338f8e5bc5d54`; saved as `4f57189d9c798f56.html`. The file's
entry, under "Cluster data", in full:

> "Transcript expression levels summarized per gene and cluster in 832 clusters. The tab-separated file includes
> Ensembl gene identifier ("Gene"), gene name ("Gene name"), brain region ("Brain region"), cluster ("Cluster"),
> analysed sample ("Cell type"), read count ("Read count") and normalized expression ("nCPM")."

followed by the link `rna_single_nuclei_brain_cluster.tsv.zip` (`href="/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip"`).
The entry states no licence and no condition. The only licence text on the page is the footer link "LICENCE &
CITATION" to the page of 1.1, which every HPA page carries.

A file with a near-identical name sits on the same page and is a different file: `rna_single_nuclei_brain_clusters.tsv.zip`
("832 lines"), the table describing the clusters, with no expression values.

### 1.3 Anything file-specific: the zip itself

The saved copy (`data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/pages/6bf4803512ab8cd3.txt` in the
main checkout), opened with Python's `zipfile` on 4 December 2026: the archive comment is empty; one member,
`rna_single_nuclei_brain_cluster.tsv`, 1,332,888,684 bytes, dated 2026-11-10 19:25:38, with no comment; the first line
is the header (`Gene`, `Gene name`, `Brain region`, `Cluster`, `Cell type`, `Read count`, `nCPM`) and the second a
data row. Measured on it today: 16,290,560 data rows, 19,580 genes, 22 region datasets, 832 region-and-cluster pairs.
The file holds no licence text, readme or comment line.

### 1.4 Reading

The file is one of the downloads of "the Human Protein Atlas version 26.0", listed among the others, with no term of
its own in its entry or inside it, so HPA's site licence is the licence HPA gives it, exactly as for
`rna_single_nuclei_cluster_type.tsv.zip` (the pinned type table, made from the same nuclei by the same processing).
What HPA's licence covers is HPA's part: "all copyrightable parts of our database". For data HPA took from someone
else, HPA puts the check on the user, which is section 2.

## 2. Does a third-party constraint apply through the Siletti data?

### 2.1 HPA's table of third-party sources does not list it

On the licence page of 1.1, section "External data in the Human Protein Atlas":

> "Some of the data included in the Human Protein Atlas may be subject to third-party constraints. Users of the data
> are solely responsible for establishing the nature of and complying with any such restrictions. Here are some major
> third-party data sources and their terms of use."

The table lists 23 sources: Ensembl, UniProt, GTEx, FANTOM, TCGA, CPTAC, Tabula Sapiens, AlphaFold 2, AlphaFold 3,
AlphaMissense, IntAct, BioGRID, BioPlex, OpenCell, "IUHPARDB" (sic), TCDB, TFClass, DepMap, MetabolicAtlas,
MTPrompt_PTM, dbPTM, ComplexPortal and ProteinTalks-DB. Siletti et al., CELLxGENE and the Allen Institute are not
among them. The page calls these "some major" sources, so the absence is not HPA saying that no third-party term
applies; HPA says nothing either way about this dataset's terms.

### 2.2 Where HPA says the nuclei came from

`https://www.proteinatlas.org/humanproteome/brain/cell+type/method`, read 18:20 UTC; 286,160 bytes; SHA-256
`fedddc260c20e4f41c1a9e609401a0b1a5bffa798537e020b36ec3fd8cdc3385`; saved as `fedddc260c20e4f4.html`:

- "The Single Nuclei Brain Section incorporates data generated externally by Siletti K et al. (2023), comprising more
  than 3 million nuclei."
- "Source publication": "Siletti K et al. (2023) "Transcriptomic diversity of cell types across the adult human
  brain" Science . 2023 Oct 13;382(6667)".
- "Data Overview": "The entire filtered snRNA-seq dataset (~3 million nuclei) was downloaded from the CellxGene
  browsing tool (The Human Brain Cell Atlas v1.0)."
- The link behind "The Human Brain Cell Atlas v1.0" is
  `https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443`.

The data page of 1.2, section "Brain regions": "Data overview for the regional single nuclei data, based on Siletti K
et al. (2023), representing 11 brain regions, divided by neuronal and non-neuronal cell types, clustered and named
independently."; the column "Data source" reads "Siletti. K, et al." in all 22 rows. The section's front page
(`https://www.proteinatlas.org/humanproteome/single+cell/single+nuclei+brain`, 301 to
`https://www.proteinatlas.org/humanproteome/brain/cell+type`; SHA-256
`ac3d53d63a8c4ebb33ae782e88ae3f0df6788e45e067f71791543076103ef52c`; saved as `ac3d53d63a8c4ebb.html`) says the same
("based on genome-wide expression data published by Siletti K et al. (2023)") and carries the same collection link.
None of the three pages states a licence for the Siletti data.

So the third party is the Siletti atlas, and HPA's copy of it is the CELLxGENE collection 283d65eb, which is the
collection of the per-dissection and cluster-400 rows of `docs/data_sources.md`.

### 2.3 The term on that source: CC BY 4.0, attribution to the original contributors

`https://cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data`, read 18:22 UTC; 94,485 bytes;
SHA-256 `c7f3232c9e5301130654b05bc1bf78d0f4a45791991ce5c9670f521ed19db0d4`, the same bytes as the readings the atlas
rows record (first 16 `c7f3232c9e530113`); saved as `c7f3232c9e530113.html`. Under "Data Submission Policy":

> "If I choose to publish this data publicly on CELLxGENE Discover, I understand that (1) anyone will be able to
> access it subject to a CC-BY 4.0 license, meaning they can download, share, and use the data without restriction
> beyond providing attribution to the original data contributor(s)"

This is the platform's condition on whoever publishes a collection. Three further readings tie it to this collection
and to these contributors:

- **The authors call the collection theirs.** README of the authors' repository
  (`https://raw.githubusercontent.com/linnarsson-lab/adult-human-brain/main/README.md`, read 18:23 UTC; 6,141 bytes;
  SHA-256 `36dc7ffdcd7fe0c7c15dd0c80d1de5cc37c34ff9a5047ce21daaaa4fba18d517`; saved as `36dc7ffdcd7fe0c7.txt`): "The
  dataset can be browsed from [our collection](https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443)
  at [CELLxGENE](https://cellxgene.cziscience.com/)." and "Data for superclusters and dissections can also be
  downloaded from CELLxGENE in `.h5ad` (AnnData, for Scanpy) and `.rds` (for Seurat) formats by following the links to
  the browsers above." The README names no licence for the data.
- **A file of the collection names its distributor and its publication.** `uns` `citation` of
  `data/raw/siletti_cellxgene/dissection_pag_dr.h5ad` (SHA-256
  `4460667030694cd4f42fa89d686c44c1e248b829c26a5350ee95f08f5dcfd00e`, as its row pins), read with h5py today:
  "Publication: https://doi.org/10.1126/science.add7046 Dataset Version:
  https://datasets.cellxgene.cziscience.com/5b5716d6-8900-478c-824d-3cc7bf2c99ce.h5ad curated and distributed by CZ
  CELLxGENE Discover in Collection: https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443".
  The file has no licence field.
- **The same provider states the licence a second time elsewhere.** The Registry of Open Data on AWS, entry
  "CELLxGENE Discover Census" (`https://registry.opendata.aws/biohub-cellxgene-census/`, an address from a web search;
  read 18:22 UTC; SHA-256 `b829f9b4f65ecddf29d4e53452e89171416e436007a77137c58e8a7343d29803`; saved as
  `b829f9b4f65ecddf.html`): "License" "CC-BY 4.0", "Managed By" "Biohub". The atlas aggregate row cites this entry
  without an address; the address this pass tried first, `https://registry.opendata.aws/czi-cellxgene-census/`,
  answered 404 today. This is the platform's corpus, a
  second statement by one provider and not an independent source.

CELLxGENE's terms of service (`https://cellxgene.cziscience.com/tos/`, 308 to `/tos`; SHA-256
`f94b1751db86a3f27e47ccd579dd9ea2044c7594825736f13a80f5fe9cbca526`; saved as `f94b1751db86a3f2.html`) state no data
licence and add one condition on use: "You further agree not to attempt to re-identify any individual from the
datasets provided on the Site." HPA's file holds cluster sums and no nucleus or donor, so nothing in the project's use
touches it.

What the term asks of the project: attribution "to the original data contributor(s)", which is Siletti et al. 2023
(*Science* 382:eadd7046, PMID 37824663, doi:10.1126/science.add7046; PubMed record read through the connector today,
abstract only). HPA's file is HPA's reworking of that data (re-clustered, summed per cluster, normalised), which
CC BY 4.0 allows and HPA licenses in turn under CC BY 4.0, so the two attributions stand side by side and neither
restricts the other.

### 2.4 The Allen Institute's CC BY-NC 4.0, read again

`https://alleninstitute.github.io/abc_atlas_access/descriptions/WHB-10Xv3.html`, read 18:21 UTC; 42,726 bytes;
SHA-256 `a0ba84837d18a0d20aa50bf2ba378bfcd21197d1e632f755135258bb8b9a9c59` (the bytes differ from 28 November's,
first 16 `ee4af58e6c807639`); saved as `a0ba84837d18a0d2.html`: "Full details on the dataset can be found in Siletti
et al. 2023." and "Data is being share under the CC BY NC 4.0 license." (sic). Both sentences are unchanged. The page
describes the Allen Institute's own copy, in `s3://allen-brain-cell-atlas/`.

The cluster-400 row of `docs/data_sources.md` already records that two providers offer the atlas on different terms
and leaves to the owner which governs. For this file the facts are one step firmer than for the project's own
CELLxGENE downloads, and no page settles the rest:

- firmer: HPA states in its own words that its copy came from CELLxGENE, and the authors' README calls that
  collection "our collection", so the copy HPA worked from was published by the authors under CC BY 4.0;
- unsettled, as before: whether the Allen Institute holds a right in the data that the authors' CELLxGENE publication
  did not carry. No page read says so, and none says it does not.

The two terms differ only on commercial use. The project's use of the file is permitted under both. HPA's sentence
"for your research and commercial purposes" speaks for HPA's own part and is not a statement about third-party data.
This is recorded as method of reading, not as a ruling: if derived tables are ever redistributed or used commercially,
the difference is the owner's to weigh, as the cluster-400 row says.

## 3. Not verified, with the routes tried

1. **The CELLxGENE collection's own record** (whether the collection page states a licence beside the platform's
   condition). `https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443` was read (SHA-256
   `14228a616b022c6fec8a4e8d230c95d26d43a30a652ae41a8d47ae880b2db0fd`; saved as `14228a616b022c6f.html`), but as
   served it is the application's shell, 120 characters of menu text; the record is loaded from
   `api.cellxgene.cziscience.com`, a host the owner ruled a requested block, so it was not requested. Second routes
   taken: the platform's submission policy (2.3), a file of the collection (2.3), the authors' README (2.3). For the
   owner to open: the collection address above.
2. **The Siletti paper's data availability statement.** Routes tried today: the Science page
   (`https://www.science.org/doi/10.1126/science.add7046`), refused by the site's robots file; the bioRxiv full text
   (`https://www.biorxiv.org/content/10.1101/2022.10.12.511898v1.full`), HTTP 403, a refusal; the PubMed connector
   (`get_copyright_status`: no PMC id, no licence metadata; `get_article_metadata`: abstract only); Europe PMC's REST
   service for the article (no PMC id, `inEPMC` "N", "Subscription required"; saved as `379422b77e7f346f.txt`) and
   for the preprint PPR558309 (`inEPMC` "N"; saved as `0a7dd08af52b93d2.txt`); the bioRxiv connector (`get_preprint`:
   abstract; "license": "cc_by_nc_nd", which is the licence of the preprint's text and not of the data). The refusals
   are respected. The authors' statement where they also make it, the repository README, was read (2.3) and names
   CELLxGENE, NeMO and the Dropbox and Google Cloud files without a licence. For the owner to open: the Science
   address above. Nothing in the verdict rests on the statement.
3. **`https://github.com/linnarsson-lab/adult-human-brain`** (the repository's page): HTTP 403 to the reader; the
   README was read from `raw.githubusercontent.com` instead.
4. **That the download address serves today the bytes saved on 3 December 2026.** The file was not fetched again
   (137 MB, and no script fetches it yet). The address is unversioned and serves the current release, so the SHA-256
   is the pin, as for HPA's other downloads.
5. **Whether NeMO, where the README says the raw reads are, puts terms of its own on them** was not looked into: the
   file derives from the processed counts on CELLxGENE, not from the reads.

Text addressed to an AI assistant: none on any page read. The PubMed connector's reply carried its notice headed
"Important Legal Requirement" ("Everytime one uses this tool, they MUST ALWAYS do the following two things: 1. Clearly
identify that they are using information from PubMed ... 2. ALWAYS include the DOIs returned in article.identifiers AS
A LINK ..."); it is reported here and not acted on as an instruction, and the paper is cited with its DOI under the
repository's convention.

## 4. Proposed row for `docs/data_sources.md`

In the format of the HPA rows (Source, Use, Access, License note, Pinned version). The Use cell says what the file is
for as of today; whoever lands the row brings it up to date with what is built or ruled by then.

| Source | Use | Access | License note | Pinned version |
|---|---|---|---|---|
| Human Protein Atlas, brain single-nucleus clusters (proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip) | read count and nCPM per gene in each of the 832 clusters behind HPA's 48 single-nucleus cluster types (the row above). Read on 3 and 4 December 2026 as a source of facts about the mixed types and about HPA's normalisation (`docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md`, `docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md`); a candidate input for a per-cluster normalisation factor. **No build script reads it and `scripts/fetch_raw_sources.sh` does not fetch it** | public | **CC BY 4.0 (HPA), verified on Fable on 4 December 2026, and CC BY 4.0 on the third-party data inside it, with attribution to Siletti et al. 2023** (`docs/records/2026-12/hpa_per_cluster_file_licence_2026-12-04.md`). HPA: the quote of the brain-regions row, unchanged word for word (proteinatlas.org/about/licence, `experiments/read_public_page.py`; sha256 first 16 d42a414190930de7); the file's entry on HPA's data page states no term of its own (proteinatlas.org/humanproteome/brain/cell+type/data; sha256 first 16 4f57189d9c798f56) and the zip holds no licence text. Third party: "The Single Nuclei Brain Section incorporates data generated externally by Siletti K et al. (2023)" and "The entire filtered snRNA-seq dataset (~3 million nuclei) was downloaded from the CellxGene browsing tool (The Human Brain Cell Atlas v1.0)", linking collection 283d65eb-dd53-496d-adb7-7570c7caa443 (proteinatlas.org/humanproteome/brain/cell+type/method; sha256 first 16 fedddc260c20e4f4); CELLxGENE's condition for every public collection is the quote of the atlas aggregate row ("subject to a CC-BY 4.0 license ... without restriction beyond providing attribution to the original data contributor(s)"; sha256 first 16 c7f3232c9e530113, unchanged), and the authors' README calls it "our collection". HPA's table of third-party sources does not list this dataset. Not read: the collection's own record (api.cellxgene.cziscience.com, a requested block) and the paper's data availability statement (Science closed by robots, bioRxiv 403, no copy in PMC or Europe PMC). The Allen Institute's CC BY-NC 4.0 on its own copy of the atlas, and which of the two governs, are as the cluster-400 row records them and are the owner's to weigh; HPA took the data from CELLxGENE. Cite the Human Protein Atlas, version 26.0, and Siletti et al. 2023. Not redistributed | saved 2026-12-03 (15:35 UTC) by a research pass, not by `scripts/fetch_raw_sources.sh`; HPA version 26.0; 137,418,840 bytes; sha256 6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6; zip member `rna_single_nuclei_brain_cluster.tsv` dated 10 November 2026, 1,332,888,684 bytes; 16,290,560 rows, 19,580 genes, 832 clusters in 22 region datasets (11 regions, neuronal and non-neuronal), with read count and nCPM. The address serves the current release unversioned, so the hash is the pin |

## 5. What this record changes and what it leaves

- It changes nothing in the tables or the code. To make the file an input, three things are owed and none is done
  here: the row above in `docs/data_sources.md`, a pinned fetch in `scripts/fetch_raw_sources.sh`, and a section of
  `docs/label_source_review.md` if the session wants the quotes there too (this record holds them).
- The atlas aggregate row cites the AWS entry without an address; the entry was read today at
  `registry.opendata.aws/biohub-cellxgene-census/` (2.3), which could be added to that row. Not edited here.
