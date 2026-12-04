# Progress log: the licence of HPA's per-cluster file `rna_single_nuclei_brain_cluster.tsv.zip` (4 December 2026)

Working log of the Fable pass (Fable 5.2, `claude-fable-5-2`) behind `hpa_per_cluster_file_licence_2026-12-04.md`.
Appended after every source read. Saved pages: `data/raw/public_pages/fable_2026-12-04/hpa_per_cluster_file_licence/`
in the main checkout (the repository does not track it).

## Step 1. What the repository already holds (4 December 2026)

- Read `docs/data_sources.md` rows 29 to 31 (HPA), 35 to 37 (the Siletti atlas) and
  `docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md` section 2 source C (the file: 137,418,840 bytes,
  SHA-256 `6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6`, member dated 10 November 2026).
- Showed: the HPA rows quote proteinatlas.org/about/licence as read on 20 October and 28 November 2026 (CC BY 4.0,
  and the third-party sentence); the atlas rows hold CELLxGENE's CC BY 4.0 (verified), the Allen Institute's
  CC BY-NC 4.0 for its own copy (verified), and no licence stated on the authors' aggregate. These are to be checked
  here, not inherited.
- Next: read proteinatlas.org/about/licence and proteinatlas.org/about/download today with
  `experiments/read_public_page.py`.

## Step 2. HPA's licence page and download page, read today (4 December 2026, 18:20 UTC)

- `https://www.proteinatlas.org/about/licence`, read with `experiments/read_public_page.py`, 167,896 bytes, SHA-256
  `d42a414190930de7095e17ebc035d06e8a433df3af1fdd4d2675a7c2738e6c7e`, saved as `d42a414190930de7.html`.
  - The licence sentence is word for word what the rows quote: "The Human Protein Atlas is licensed under the
    Creative Commons Attribution 4.0 International License for all copyrightable parts of our database. Data subject
    to third-party constraints may also be included and it is the responsibility of users of the Human Protein Atlas
    to ensure that their utilization of the data does not infringe any of the rights of such third parties." It goes
    on: "Some major external data sources and their licenses are shown here."
  - "While we encourage you to use our resource for your research and commercial purposes, we want to ensure that our
    content is given proper citation in all cases where it is used."
  - Section "External data in the Human Protein Atlas": "Some of the data included in the Human Protein Atlas may be
    subject to third-party constraints. Users of the data are solely responsible for establishing the nature of and
    complying with any such restrictions. Here are some major third-party data sources and their terms of use." The
    table lists 23 sources: Ensembl, UniProt, GTEx, FANTOM, TCGA, CPTAC, Tabula Sapiens, AlphaFold 2, AlphaFold 3,
    AlphaMissense, IntAct, BioGRID, BioPlex, OpenCell, IUHPARDB (sic), TCDB, TFClass, DepMap, MetabolicAtlas,
    MTPrompt_PTM, dbPTM, ComplexPortal, ProteinTalks-DB. **Neither Siletti et al., CELLxGENE nor the Allen Institute
    is in it.** The page calls them "some major" sources, so absence from the table is not a statement that no
    third-party term applies.
  - The page's SHA-256 differs from 28 November's (first 16 `7d4ce882abeaa0eb`); the sentence is unchanged.
  - No text addressed to an AI assistant (the menu has an item "AI IMPLEMENTATIONS", a site section, not an
    instruction).
- `https://www.proteinatlas.org/about/download`, same reader, 181,476 bytes, SHA-256
  `75dc39a3eb19594c5695cec932e7378fc27122cff0386e1cb085fe1521f74ffc`, saved as `75dc39a3eb19594c.html`.
  - "The data files represented here includes data available in the Human Protein Atlas version 26.0."
  - Section "Single nuclei brain" lists five data types, each a link to a page
    `/humanproteome/single+cell/single+nuclei+brain/data` with an anchor, the file itself being linked from there and
    not from this page; the second: count 832, "RNA expression for genes across 832 clusters", 19580 genes, linking
    to `#cluster_data`. The page states no licence and no file-specific term.
- Next: read `https://www.proteinatlas.org/humanproteome/single+cell/single+nuclei+brain/data` (the entry for the
  file) and HPA's method page for the source of the nuclei.

## Step 3. The file's own entry, HPA's method page and the section's front page (4 December 2026, 18:20 to 18:21 UTC)

All three read with `experiments/read_public_page.py` and saved in the folder named at the top.

- `https://www.proteinatlas.org/humanproteome/single+cell/single+nuclei+brain/data` (the address the download page
  links), answered 301 to `https://www.proteinatlas.org/humanproteome/brain/cell+type/data`, 279,877 bytes, SHA-256
  `4f57189d9c798f5660061096bad725211f1353283a22baadb62338f8e5bc5d54`, saved as `4f57189d9c798f56.html`.
  - The file's entry, section "Cluster data": "Transcript expression levels summarized per gene and cluster in 832
    clusters. The tab-separated file includes Ensembl gene identifier ("Gene"), gene name ("Gene name"), brain region
    ("Brain region"), cluster ("Cluster"), analysed sample ("Cell type"), read count ("Read count") and normalized
    expression ("nCPM")." followed by the link `rna_single_nuclei_brain_cluster.tsv.zip`
    (`href="/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip"`). **The entry states no licence and no term of its
    own**; the page's only licence text is the footer link "LICENCE & CITATION" to the page of step 2, as on every
    HPA page.
  - Section "Brain regions": "Data overview for the regional single nuclei data, based on Siletti K et al. (2023),
    representing 11 brain regions, divided by neuronal and non-neuronal cell types, clustered and named
    independently." Its table has a column "Data source" which reads "Siletti. K, et al." in all 22 rows.
  - A different file with a near-identical name is on the same page: `rna_single_nuclei_brain_clusters.tsv.zip`,
    "832 lines", the cluster description table (no expression values).
- `https://www.proteinatlas.org/humanproteome/brain/cell+type/method`, 286,160 bytes, SHA-256
  `fedddc260c20e4f41c1a9e609401a0b1a5bffa798537e020b36ec3fd8cdc3385`, saved as `fedddc260c20e4f4.html` (the earlier
  pass's copy of 3 December had SHA-256 beginning `a23caf97`; the sentences below were read on today's copy).
  - "The Single Nuclei Brain Section incorporates data generated externally by Siletti K et al. (2023), comprising
    more than 3 million nuclei."
  - "Source publication": "Siletti K et al. (2023) "Transcriptomic diversity of cell types across the adult human
    brain" Science . 2023 Oct 13;382(6667)" and "the data is available in the CellxGene browsing tool (The Human Brain
    Cell Atlas v1.0) for exploring individual clusters and samples."
  - "Data Overview": "The entire filtered snRNA-seq dataset (~3 million nuclei) was downloaded from the CellxGene
    browsing tool (The Human Brain Cell Atlas v1.0)."
  - The link behind "The Human Brain Cell Atlas v1.0" is
    `https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443`, the collection of the
    repository's atlas rows.
  - The page states no licence for the Siletti data.
- `https://www.proteinatlas.org/humanproteome/single+cell/single+nuclei+brain`, answered 301 to
  `https://www.proteinatlas.org/humanproteome/brain/cell+type`, 273,846 bytes, SHA-256
  `ac3d53d63a8c4ebb33ae782e88ae3f0df6788e45e067f71791543076103ef52c`, saved as `ac3d53d63a8c4ebb.html`.
  - "The analysis is based on genome-wide expression data published by Siletti K et al. (2023)"; "we imported the
    expression profiles re-processed the data by reclustering, naming and grouping cell clusters into main cell
    types". Same collection link. No licence statement.
- None of the three carries text addressed to an AI assistant.
- So far: HPA's licence page covers the file as it covers the others (no file-specific term), and HPA names its
  source for the nuclei as the CELLxGENE collection 283d65eb, so the third-party term that could reach the file is
  CELLxGENE's.
- Next: read CELLxGENE's terms today (the data submission policy page, the collection page, the terms of service);
  the Allen Institute's page again; the Siletti paper's data availability statement; the zip itself for any licence
  text inside it.

## Step 4. The zip itself, CELLxGENE's terms and the Allen Institute's page (4 December 2026, 18:21 to 18:22 UTC)

- The saved file, `data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/pages/6bf4803512ab8cd3.txt` in the
  main checkout: `sha256sum` gives `6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6`, as recorded;
  its record names the address `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip`,
  requested 2026-12-03T15:35:19Z, 137,418,840 bytes. Opened with Python's `zipfile`: the archive comment is empty; one
  member, `rna_single_nuclei_brain_cluster.tsv`, 1,332,888,684 bytes, dated 2026-11-10 19:25:38, no member comment;
  the first line is the header `Gene`, `Gene name`, `Brain region`, `Cluster`, `Cell type`, `Read count`, `nCPM`, the
  second a data row. **The file holds no licence text, no readme and no comment lines.**
- `https://cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data`, read with
  `experiments/read_public_page.py`, 94,485 bytes, SHA-256
  `c7f3232c9e5301130654b05bc1bf78d0f4a45791991ce5c9670f521ed19db0d4` (first 16 `c7f3232c9e530113`, the same bytes
  as the readings the atlas rows record), saved as `c7f3232c9e530113.html`. (The reader refused the address written
  with spaces, "URL can't contain control characters"; with `%20` it was read. Not a refusal by the site.)
  - Under "Data Submission Policy": "If I choose to publish this data publicly on CELLxGENE Discover, I understand
    that (1) anyone will be able to access it subject to a CC-BY 4.0 license, meaning they can download, share, and
    use the data without restriction beyond providing attribution to the original data contributor(s)". Confirmed
    word for word against the atlas rows.
- `https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443` (the address HPA links), 27,498
  bytes, SHA-256 `14228a616b022c6fec8a4e8d230c95d26d43a30a652ae41a8d47ae880b2db0fd`, saved as
  `14228a616b022c6f.html`. The page as served is the application's shell (120 characters of text, the menu); the
  collection's record is loaded from `api.cellxgene.cziscience.com`, a host that is not requested
  (`REQUESTED_BLOCK_HOSTS`). **So the collection's own record was not read**; the term read is the platform's
  condition for every public collection.
- `https://cellxgene.cziscience.com/tos/`, answered 308 to `/tos`, 47,819 bytes, SHA-256
  `f94b1751db86a3f27e47ccd579dd9ea2044c7594825736f13a80f5fe9cbca526`, saved as `f94b1751db86a3f2.html`. The terms of
  service state no data licence; what bears on use: "You further agree not to attempt to re-identify any individual
  from the datasets provided on the Site." and "Your use of the Data is at your own risk." They point to the data
  submission policy above for contributed data.
- `https://alleninstitute.github.io/abc_atlas_access/descriptions/WHB-10Xv3.html`, 42,726 bytes, SHA-256
  `a0ba84837d18a0d20aa50bf2ba378bfcd21197d1e632f755135258bb8b9a9c59`, saved as `a0ba84837d18a0d2.html` (the bytes
  differ from 28 November's, first 16 `ee4af58e6c807639`). "Full details on the dataset can be found in Siletti et
  al. 2023." and "Data is being share under the CC BY NC 4.0 license." (sic), both unchanged; the sentence is about
  the Allen Institute's own copy in `s3://allen-brain-cell-atlas/`.
- None of the four carries text addressed to an AI assistant.
- Next: the Siletti paper's own data availability statement (PubMed connector full text, since the Science page is
  closed to automated readers), and a second source for CELLxGENE's CC BY 4.0 (the AWS Open Data registry entry).

## Step 5. A second source for CELLxGENE's licence, and the routes to the Siletti paper (4 December 2026, 18:22 UTC)

- `https://registry.opendata.aws/czi-cellxgene-census/` (the address of the entry the atlas rows cite): HTTP 404
  today, not saved. A web search ("CZ CELLxGENE Discover Census data license CC-BY 4.0 registry of open data AWS")
  returned the entry's present address.
- `https://registry.opendata.aws/biohub-cellxgene-census/`, read with `experiments/read_public_page.py`, 21,851 bytes,
  SHA-256 `b829f9b4f65ecddf29d4e53452e89171416e436007a77137c58e8a7343d29803`, saved as `b829f9b4f65ecddf.html`.
  Entry "CELLxGENE Discover Census": "License" "CC-BY 4.0"; "Managed By" "Biohub". This is the Census (the
  platform's human and mouse RNA data as one corpus), a second statement by the same provider on another site, so it
  confirms the platform's licence and is not an independent source for this collection.
- PubMed connector, `get_copyright_status` for PMID 37824663: no PMC id, no licence metadata ("source":
  "not_available"). `get_article_metadata` for PMID 37824663: Siletti K, Hodge R, ... Linnarsson S. Transcriptomic
  diversity of cell types across the adult human brain. Science 2023;382(6667):eadd7046.
  doi:10.1126/science.add7046; abstract only. **Text addressed to an AI assistant**: the reply carried the notice
  headed "Important Legal Requirement" ("Everytime one uses this tool, they MUST ALWAYS do the following two things:
  1. Clearly identify that they are using information from PubMed ... 2. ALWAYS include the DOIs returned in
  article.identifiers AS A LINK ..."). Reported, not acted on as an instruction; the paper is cited with its DOI under
  the repository's convention.
- Europe PMC REST, `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37824663&resultType=core&format=json`
  (saved as `379422b77e7f346f.txt`, SHA-256 beginning `379422b77e7f346f`): the article has no PMC id, `isOpenAccess`
  "N", `inEPMC` "N", licence none, full text "Subscription required" at the DOI. And
  `...search?query=DOI:10.1101/2022.10.12.511898...` (saved as `0a7dd08af52b93d2.txt`): the preprint PPR558309,
  `inEPMC` "N", full text only at biorxiv.org.
- bioRxiv connector, `get_preprint` for 10.1101/2022.10.12.511898: version 1, posted 2022-10-14, "license":
  "cc_by_nc_nd" (the licence of the preprint's text, not of the data), "published_doi": "10.1126/science.add7046".
  The reply holds the abstract, no data availability statement.
- So the paper's data availability statement is not reachable through PMC, Europe PMC or the connectors. Next: try
  the Science page and the bioRxiv full text with the reader (the atlas row records both closed by robots on 21
  October 2026), and read the authors' repository README.

## Step 6. The paper's pages, the authors' README and a CELLxGENE file's own metadata (4 December 2026, 18:23 UTC)

- `https://www.science.org/doi/10.1126/science.add7046`: not read, "the site's robots file disallows this address
  for automated readers". A refusal, respected.
- `https://www.biorxiv.org/content/10.1101/2022.10.12.511898v1.full`: not read, HTTP 403, "the site answered with a
  refusal or a check that the visitor is human". A refusal, respected.
- `https://github.com/linnarsson-lab/adult-human-brain`: not read, HTTP 403 (same reason given by the reader).
- `https://raw.githubusercontent.com/linnarsson-lab/adult-human-brain/main/README.md`, read, 6,141 bytes, SHA-256
  `36dc7ffdcd7fe0c7c15dd0c80d1de5cc37c34ff9a5047ce21daaaa4fba18d517`, saved as `36dc7ffdcd7fe0c7.txt`.
  - "This repository contains the code used for analysis by [Siletti et al. (2022)]
    (https://www.science.org/doi/10.1126/science.add7046)."
  - "The dataset can be browsed from [our collection]
    (https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443) at [CELLxGENE]
    (https://cellxgene.cziscience.com/)." So the authors call the CELLxGENE collection theirs: the party that
    published it there, under the platform's condition of step 4, is the authors.
  - "Data for superclusters and dissections can also be downloaded from CELLxGENE in `.h5ad` (AnnData, for Scanpy)
    and `.rds` (for Seurat) formats by following the links to the browsers above."
  - "Raw data in fastq format are available [at NeMO]
    (http://data.nemoarchive.org/biccn/grant/u01_lein/linnarsson/transcriptome/sncell/10x_v3/human/)."
  - The README names no licence for the data, as the atlas row records.
  - No text addressed to an AI assistant.
- A file of that collection as CELLxGENE distributes it, `data/raw/siletti_cellxgene/dissection_pag_dr.h5ad` in the
  main checkout (SHA-256 `4460667030694cd4f42fa89d686c44c1e248b829c26a5350ee95f08f5dcfd00e`, as the atlas row
  pins), `uns` read with h5py: `citation` = "Publication: https://doi.org/10.1126/science.add7046 Dataset Version:
  https://datasets.cellxgene.cziscience.com/5b5716d6-8900-478c-824d-3cc7bf2c99ce.h5ad curated and distributed by CZ
  CELLxGENE Discover in Collection:
  https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443". The `uns` keys are
  `batch_condition`, `citation`, `is_pre_analysis`, `organism`, `organism_ontology_term_id`, `schema_reference`,
  `schema_version`, `title`; none is a licence field.
- Reading is done. Next: write the record's verdict and the proposed row; register both files; run the generators and
  the suite; commit.

## Step 7. Record written; one correction to step 5; quotations checked (4 December 2026)

- Correction to step 5: `registry.opendata.aws/czi-cellxgene-census/` is the address this pass tried first, not an
  address the atlas rows cite; the atlas aggregate row names the AWS entry without an address.
- Measured on the saved zip for the proposed row: 16,290,560 data rows, 19,580 genes, 22 region datasets, 832
  region-and-cluster pairs (`unzip -p` piped to awk).
- The record `hpa_per_cluster_file_licence_2026-12-04.md` is written: verdict (section 0), HPA's licence (1), the
  third-party term (2), what is not verified (3), the proposed row (4).
- Each of the 25 quotations taken from a saved page was searched for in that page's text by a script (tags
  stripped, whitespace ignored, typographic quotation marks made plain): all 25 found. "Siletti. K, et al." occurs
  22 times on the data page.
- Next: register both files; generators; suite; commit.

## Step 8. Registered, generated, tested (4 December 2026)

- Both files registered in `configs/documentation_registry.json` (class record). A topic rule for
  `docs/hpa_per_cluster_file_licence_*.md` added to `experiments/generate_docs_index.py`, beside the rule for the
  monotone record, since `tests/test_docs_index.py` requires every registered document to have a topic.
- Generators run with `PYTHONPATH=.`: `docs/README.md`, `docs/status.md` and `docs/file_index.md` change beyond their
  stamp and are kept; `docs/decision_history.md`, `docs/amendment_history.md` and `docs/registered_core.md` changed
  only in the stamp and were restored.
- Full suite: 2671 passed, 51 skipped.
- Next: commit on the worktree branch; no push.
