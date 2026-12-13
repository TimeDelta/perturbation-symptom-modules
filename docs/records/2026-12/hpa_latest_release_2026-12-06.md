# The latest released Human Protein Atlas version and what a build would pin for it (decision 9.155; Fable pass, 6 December 2026)

Status: a record of a research pass, on Fable (Fable 5.2, `claude-fable-5-2`, no fallback), with its verification by a
second Fable pass the same day and the verifier's corrections applied (section 0.2). It serves decision 9.155 of
`docs/open_decisions.md`, whose status column leaves open, for the owner, "which per-type file is pinned"; the brief of
the session that assembled this record gives the owner's ruling of 6 December 2026 as "latest *released* version of
HPA". Row 9.155 does not yet hold those words at the commit read (section 0.3), and this record does not record the
ruling: nothing here is built or ruled, and `docs/open_decisions.md`, `docs/data_sources.md`,
`scripts/fetch_raw_sources.sh` and the code are not edited. Section 6 lists what a build would pin and what the move
would touch, for whoever builds it. Working log: `hpa_latest_release_2026-12-06.progress.md` beside this file. Saved
pages, each with its address, time and SHA-256 in a `.json` beside it:
`data/raw/public_pages/fable_2026-12-06/hpa_latest_release/` in the main checkout, which the repository does not track
(`pages/` for the pages, `tools/` for the pass's scripts, `vtools/` for the verifier's). One file in `pages/`,
`aee34e1c4494b9e6.txt`, is a sibling pass's and not part of this record. The two downloaded zips are not kept with the
saved pages, since a build fetches them; section 4 gives their addresses, sizes and SHA-256.

All pages were read on 6 December 2026, 19:34 to 19:38 UTC, with `experiments/read_public_page.py`. Every quotation
is verbatim. No number here was measured on a graph build.

## 0. Summary

### 0.1 Findings

1. **The latest released version is 26.0, released 11 November 2026.** No later version is listed. This rests on two
   pages of HPA's own, which agree; no independent source was obtained. (Section 1.)
2. **Version 26.0 lists `rna_single_nuclei_cell_type.tsv.zip` (per type) and `rna_single_nuclei_brain_cluster.tsv.zip`
   (per cluster)**, both under `/download/tsv/`. `rna_single_nuclei_cluster_type.tsv.zip`, the file
   `scripts/fetch_raw_sources.sh` pins, is not listed. (Section 2.)
3. **No version-pinned address serves the listed files yet.** Every `v26.proteinatlas.org` address answers 302 to the
   same path on `www.proteinatlas.org`. HPA says archived versions are reached at "vXX.proteinatlas.org", and
   `v25.proteinatlas.org` serves its own files today, so the v26 host is expected to serve these bytes once a version
   27 is current. That is an inference, not something read. The SHA-256 is the pin either way. (Section 2.3.)
4. **The pinned `rna_single_nuclei_cluster_type.tsv.zip` (`b24e46d4`) reads as an earlier, pre-release file and not as
   a later one.** The server's copy was last modified on 25 October 2026, 17 days before the release, and its name
   is the name version 25 used; the listed per-type file was last modified on 10 November 2026. This is a reading of
   dates and names; HPA's pages do not mention the file. (Section 3.)
5. **Both listed files were downloaded once, and their sizes and SHA-256 equal the repository's records.** (Section 4.)
6. **The licence page is the page `docs/label_source_review.md` section 49 quotes, byte for byte.** (Section 5.)

### 0.2 The verification, and the corrections applied

A second Fable pass (6 December 2026, about 19:45 UTC) searched each quotation in the saved copy named, hashed each
saved copy and both zips again, read both zips in memory, repeated the header-only requests and read the code lines.
It marked all ten claims supported, two of them with limits ("supported, as an inference" for finding 4; "supported,
with small corrections" for section 6), and found no claim that goes beyond its source. Its corrections, each applied
in the section named:

- V1. **The commit read.** The verifier's words: "the worktree HEAD is 4b5042a2, not a7d508d1 (a7d508d1 is an ancestor
  and the descriptors file is unchanged between them)". Section 0.3 says which commit each reading is of.
- V2. **The scripts whose paths name the `cluster_type` file** are six experiment scripts, not five, with the usage
  text of `experiments/check_hpa_downloads.py` and line 880 of `build_physiology_graph.py`. Listed in section 6.2.
- V3. **The addresses read.** The saved copies of the download page, the data page and the licence page were requested
  at their `v26.proteinatlas.org` addresses, which answered 302 to `www.proteinatlas.org`; the pass's report named the
  `www` addresses. Sections 1, 2 and 5 now give the address requested and the address that answered.
- V4. **Facts about the `b24e46d4` file carried from earlier records.** Neither the pass nor the verifier downloaded
  that file. Its SHA-256, its content (48 types, the column "Cluster type"), its zip member's date and the count of
  differing values come from the repository's earlier records and are marked "carried" where they appear (sections 3
  and 6.2). What was observed today is the server's size and Last-Modified for its address.
- V5. **The news quotation** is of two separate items of HPA's news page, dated 2026-11-11 and 2026-11-25. Section 1
  sets them out separately.
- V6. **"The same bytes as on 4 December"** was not checked again by the verifier. At assembly the digests were found
  in `docs/label_source_review.md` section 49, in the per-cluster licence record of 4 December (sections 1, 2 and 5)
  and in `docs/records/2026-12/v5_rebuild_research_2026-12-04.md` section 1.2 (the record named in sections 3 and
  4).
- V7. **"Would raise a KeyError"** (section 6.2) was not run; it follows from the code.

A third Fable pass (6 December 2026, about 20:20 UTC) verified the assembled record against the saved copies: all 12
copies rehash to the digests given and all 20 quoted strings are verbatim in the copy named. Its six corrections,
none of which changes a finding, are applied: the download page reaches the data page through a 301 (2.1); the
download page's copy is section 1's (2.3); the wording on the Europe PMC results (section 1); where the digests of 4
December are recorded (V6); which source holds the size of the `b24e46d4` file (section 3); and the description of
the copied logs in the working log. Two additions it offered are made: the Sitemap line of the robots file (2.4) and
the test files that name the `cluster_type` file (6.2).

### 0.3 The commit read

The worktree is `land-1204`. The verifier read the code at HEAD `4b5042a2`. At assembly the HEAD was `108060bd`, and
the lines cited in section 6.2 were read again there. `a7d508d1`, the commit the pass named, is an ancestor of both.
`git diff --stat a7d508d1 108060bd -- mechanistic_pathway_learning experiments scripts tests` is empty, and
`4b5042a2` and `108060bd` differ in `configs/decision_status.json` alone, so every code line this record cites is the
same at the three commits. The line numbers are those of `108060bd`.

## 1. Which version is the latest released one

**The release history.** `https://www.proteinatlas.org/about/releases` (200; 1,627,710 bytes; SHA-256
`2c371b785aa480c22d7818695cdb9a98c0a36b3c5e21364408ee41456db6b347`, the digest section 49 of
`docs/label_source_review.md` records for 4 December 2026; saved as `pages/2c371b785aa480c2.html`). The first entry
under "Release history":

> "Protein Atlas version 26.0 Release date: 2026.11.11 Ensembl version: 109 Twenty-sixth major release of the Human
> Protein Atlas with over 26,700 antibodies, targeting proteins from over 16,500 human genes"

The entry after it: "Protein Atlas version 25.1 Release date: 2026.05.25 Ensembl version: 109". The page's index
begins "Protein Atlas version 26.0 Protein Atlas version 25.1 Protein Atlas version 25.0"; nothing is above 26.0.

**The download page.** Requested as `https://v26.proteinatlas.org/about/download`, which answered 302 to
`https://www.proteinatlas.org/about/download` (200; 181,476 bytes; SHA-256
`75dc39a3eb19594c5695cec932e7378fc27122cff0386e1cb085fe1521f74ffc`, the digest of 4 December in section 49 and in
`docs/records/2026-12/hpa_per_cluster_file_licence_2026-12-04.md` section 1.2; saved as `pages/75dc39a3eb19594c.html`):
"The data files represented here includes data available in the Human Protein Atlas version 26.0."

**A second statement, by the same provider.** `https://www.proteinatlas.org/news` (200; 169,782 bytes; SHA-256
`5b194148bb5cb4d7b2668aaf461fb3aeebadb4900421da7ccd83b7a564b2a7e2`; saved as `pages/5b194148bb5cb4d7.html`) carries two
items:

- a headline, "The new version 26 of the Human Protein Atlas has been released", dated "2026-11-11";
- an item dated 2026-11-25: "Technology Networks and GenomeWeb have both featured the November 11 release of version
  26 of the Human Protein Atlas (HPA)".

`https://www.proteinatlas.org/news/2026-11` was saved too (SHA-256 `c91efc6bc6f298af...6ecd`;
`pages/c91efc6bc6f298af.html`); nothing is quoted from it.

**An independent second source: not obtained.** Routes tried:

- the Technology Networks article a web search returned
  (`https://www.technologynetworks.com/tn/news/the-human-protein-atlas-launches-version-26-418165`, titled in the
  search result "Human Protein Atlas Version 26 Launched"): HTTP 403 to the reader, a refusal, respected and not
  tried by another route;
- a search of Europe PMC's REST service for `"Human Protein Atlas" AND ("version 26" OR "v26.proteinatlas.org")`
  (60 hits; SHA-256 `677b5f63971e0f2b...556f`; saved as `pages/677b5f63971e0f2b.txt`): none of the ten results returned
  (sorted by publication date) is a paper by HPA describing version 26.

So the version and its date rest on HPA's release history and HPA's news page, which agree and are one provider.

## 2. The files version 26.0 lists, and their addresses

### 2.1 The data page

Requested as `https://v26.proteinatlas.org/humanproteome/brain/cell+type/data`, which answered 302 to
`https://www.proteinatlas.org/humanproteome/brain/cell+type/data` (200; 279,877 bytes; SHA-256
`4f57189d9c798f5660061096bad725211f1353283a22baadb62338f8e5bc5d54`, the digest of 4 December in the per-cluster licence
record, section 1.2; saved as `pages/4f57189d9c798f56.html`). The download page's "Single nuclei brain" table links
`/humanproteome/single+cell/single+nuclei+brain/data#cluster_types` (and four other anchors of that path), which
answers 301 to this page (read by the record's second verifier on 6 December 2026, 20:19 UTC, with
`experiments/read_public_page.py`: 279,877 bytes, the same SHA-256; that copy and its `.json` are in
`verify_HPA_pages/` of the assembling session's scratch output, not yet with the saved pages).

Per type, under "Cell type data":

> "Transcript expression levels summarized per gene in 48 cell types from 11 brain regions. The tab-separated file
> includes Ensembl gene identifier ("Gene"), gene name ("Gene name"), analysed sample ("Cell type") and normalized
> expression ("nCPM")."

with the link `href="/download/tsv/rna_single_nuclei_cell_type.tsv.zip"`.

Per cluster, under "Cluster data":

> "Transcript expression levels summarized per gene and cluster in 832 clusters. The tab-separated file includes
> Ensembl gene identifier ("Gene"), gene name ("Gene name"), brain region ("Brain region"), cluster ("Cluster"),
> analysed sample ("Cell type"), read count ("Read count") and normalized expression ("nCPM")."

with the link `href="/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip"`.

### 2.2 Every zip the page links

Nine, each `.tsv.zip` under `/download/tsv/`: `rna_single_nuclei_brain_cluster`, `rna_single_nuclei_brain_clusters`,
`rna_single_nuclei_brain_datasets`, `rna_single_nuclei_cell_type`, `rna_single_nuclei_cell_type_cell_types`,
`rna_single_nuclei_cell_type_group`, `rna_single_nuclei_cell_type_group_cell_type_groups`,
`rna_single_nuclei_neuron_cell_type` and `rna_single_nuclei_neuron_cell_type_cell_types`.
`rna_single_nuclei_cluster_type.tsv.zip` is not among them. The verifier adds that the string "cluster_type" occurs
once in the page, as an anchor (`#cluster_types`) for "Cell type data", and not as a file.

### 2.3 Is there a version-pinned address?

HPA's statements. On the download page (section 1's copy `pages/75dc39a3eb19594c.html`): "Archived data As of
version 16 of the Human Protein Atlas, the site can be reached using the url structure "vXX.proteinatlas.org" where XX is the
version number." On the licence page (section 5), the form of a citation: "image/gene/data available from
v##.proteinatlas.org . Where ## indicates the desired version of the atlas".

What the hosts answered to header-only requests at 19:36 UTC, each reproduced by the verifier at about 19:45 UTC:

| Address | Answer |
|---|---|
| `https://v26.proteinatlas.org/download/tsv/rna_single_nuclei_cell_type.tsv.zip` | 302 to the same path on `www.proteinatlas.org` |
| `https://v26.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip` | 302 to the same path on `www.proteinatlas.org` |
| `https://v26.proteinatlas.org/download/tsv/rna_single_nuclei_cluster_type.tsv.zip` | 302 to the same path on `www.proteinatlas.org` |
| `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_cell_type.tsv.zip` | 200; 5,246,206 bytes; Last-Modified Tue, 10 Nov 2026 18:27:14 GMT |
| `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip` | 200; 137,418,840 bytes; Last-Modified Tue, 10 Nov 2026 18:25:59 GMT |
| `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_cluster_type.tsv.zip` | 200; 5,254,086 bytes; Last-Modified Sun, 25 Oct 2026 15:19:45 GMT |
| `https://v25.proteinatlas.org/download/tsv/rna_single_nuclei_cluster_type.tsv.zip` | 200 from the v25 host itself; 3,745,564 bytes; Last-Modified Thu, 06 Nov 2025 03:06:40 GMT |
| `https://v25.proteinatlas.org/download/tsv/rna_single_nuclei_cell_type.tsv.zip` | 404 |

The pages behave the same way: `v26.proteinatlas.org/about/download`, `/about/licence`, `/robots.txt` and the data
page each answer 302 to `www`, while `https://v25.proteinatlas.org/about/download` answers 200 itself (140,917 bytes;
SHA-256 `f7d00ba4154b371457bbd3adb706a107cd778c76378fc6b05342c06597b10ff6`; saved as `pages/f7d00ba4154b3714.html`) and
reads "The data files represented here includes data available in the Human Protein Atlas version 25.1."
`https://www.proteinatlas.org/about/help/dataaccess` was read as well (SHA-256 `8e086092c619bb6e...7089`;
`pages/8e086092c619bb6e.html`) and says nothing about versioned archives.

Reading. While 26.0 is current the v26 host is an alias of `www` and not a frozen copy, so **no address today is
stated to keep serving these bytes**. The v25 host shows what HPA does with a superseded version: it keeps that
version's own file, last modified in November 2025. A fetch written against the v26 address with redirects followed
gets the listed bytes today and, if HPA treats version 26 as it treats version 25, the same bytes once version 27 is
current. Not verified: that the archived v26 host will hold the bytes of 10 November 2026 and not a later rebuild
within 26.x. A 26.1 would be archived under the same host, as `v25.proteinatlas.org` today serves 25.1.

### 2.4 Robots

`https://v25.proteinatlas.org/robots.txt` (200; 131 bytes; SHA-256
`2ad59602753114d9ac693604ae07423f802699ec4fd99bac922d46ca552e7789`; saved as `pages/2ad59602753114d9.txt`): "User-agent:
*", "Disallow: /images/*staining*.jpg", "Disallow: /images/*intensity*.jpg", and a last line, "Sitemap:
http://www.proteinatlas.org/sitemap.xml". The pass's log records that `www` serves
the same bytes and that the v26 host's robots address redirects to it. `/download/` is not disallowed, so these
fetches need no exception to the robots rule.

## 3. Where the pinned file belongs

Observed today: `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_cluster_type.tsv.zip` still answers 200,
with 5,254,086 bytes and Last-Modified 25 October 2026 15:19:45 GMT (table of 2.3). The release is dated 2026.11.11
(section 1), and the listed per-type file was last modified on 10 November 2026.

Carried from earlier records, not verified here by the pass or the verifier, neither of which downloaded the file:

- its SHA-256, `b24e46d48e12a8c2944cfe3c48191d62b1c93f207cd8f78d6a942d5ed7870edf` (`scripts/fetch_raw_sources.sh`
  line 170), and its size, 5,254,086 bytes (`docs/records/2026-12/v5_rebuild_research_2026-12-04.md` section 1.2,
  line 130; `docs/drafts/hpa_cluster_type_mapping_2026-11-28.md` section 6, line 401). The
  size equals the server's Content-Length today; the hash was not recomputed;
- its zip member's date, 2026-10-25 16:19:44 (`docs/records/2026-12/v5_rebuild_research_2026-12-04.md`, line 135);
- its content, 48 types and 19,580 genes under the column "Cluster type", and the comparison with the listed file,
  "409,812 values differ, nearly all by 0.1 nCPM" (`docs/drafts/hpa_cluster_type_mapping_2026-11-28.md`, section 6,
  measured on 28 November 2026).

The file's name is version 25's. `https://v25.proteinatlas.org/humanproteome/single+cell/single+nuclei+brain/data`
(200; 152,884 bytes; SHA-256 `1b0cbf696277f42033e482b4f04863548a631491cf9062396d53a31414077b56`; saved as
`pages/1b0cbf696277f420.html`) lists, under "Cluster type data":

> "Transcript expression levels summarized per gene in 34 cluster types from 11 brain regions. The tab-separated file
> includes Ensembl gene identifier ("Gene"), gene name ("Gene name"), analysed sample ("Cluster type") and normalized
> expresion ("nTPM")." (sic)

with the link `rna_single_nuclei_cluster_type.tsv.zip`. The v25 page links no `cell_type` file, and the v25 host
answers 404 for one (2.3).

Reading. The pinned file is neither a file of the released version's pages nor a later, unreleased one. By its date,
its name and its column it is an intermediate file made before the release, with the new 48 types under the old file
name and the old column name, and left on the server at the old address. Two limits, both the verifier's: HPA nowhere
states this, and Last-Modified shows when the server's file was written, not why. Whether HPA will keep or remove the
file is not stated on any page read.

## 4. The two downloads

Each was fetched once, at 19:36 UTC, from its v26 address with the redirect followed, into its own new directory.
Neither was unpacked to disk; both were read in memory with `python -I` (`tools/inspect_types.py`; the verifier's
`vtools/z.py`). The verifier hashed both again and got the same digests. The copies are not kept.

| File | Address requested | Address that served it | Bytes | SHA-256 |
|---|---|---|---|---|
| per type | `https://v26.proteinatlas.org/download/tsv/rna_single_nuclei_cell_type.tsv.zip` | `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_cell_type.tsv.zip` | 5,246,206 | `e3b09b5d8feab271eb4e82489f6d20d91ef515295bdbdd6ebb33983a4784be1c` |
| per cluster | `https://v26.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip` | `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip` | 137,418,840 | `6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6` |

Against the records: the per-type digest and size are those of
`docs/records/2026-12/v5_rebuild_research_2026-12-04.md` (section 1.2) and of
`docs/drafts/hpa_cluster_type_mapping_2026-11-28.md`; the per-cluster digest and size are those of
`docs/records/2026-12/hpa_per_cluster_file_licence_2026-12-04.md`, whose "not verified" item 4 ("That the download
address serves today the bytes saved on 3 December 2026") this closes for 6 December.

Inside the per-type zip: one member, `rna_single_nuclei_cell_type.tsv`, 46,044,282 bytes, dated 2026-11-10 19:27:14;
header `Gene`, `Gene name`, `Cell type`, `nCPM`; 939,840 rows, 19,580 genes, 48 types. Inside the per-cluster zip: one
member, `rna_single_nuclei_brain_cluster.tsv`, 1,332,888,684 bytes, dated 2026-11-10 19:25:38; header `Gene`, `Gene
name`, `Brain region`, `Cluster`, `Cell type`, `Read count`, `nCPM`. Both archive comments are empty.

## 5. The licence

Requested as `https://v26.proteinatlas.org/about/licence`, which answered 302 to
`https://www.proteinatlas.org/about/licence` (200; 167,896 bytes; SHA-256
`d42a414190930de7095e17ebc035d06e8a433df3af1fdd4d2675a7c2738e6c7e`; saved as `pages/d42a414190930de7.html`). The digest
is the one `docs/label_source_review.md` section 49 records, so the page is unchanged byte for byte:

> "The Human Protein Atlas is licensed under the Creative Commons Attribution 4.0 International License for all
> copyrightable parts of our database. Data subject to third-party constraints may also be included and it is the
> responsibility of users of the Human Protein Atlas to ensure that their utilization of the data does not infringe
> any of the rights of such third parties."

The version 25 page (`https://v25.proteinatlas.org/about/licence`; 200; 127,946 bytes; SHA-256
`4c9b589b90bd63fd0b1fe63ea528e7df80287ede333ab8762960742c13301678`; saved as `pages/4c9b589b90bd63fd.html`) also has
the digest section 49 records. The two files' entries on the data page state no term of their own (2.1), as on 4
December. The reading of the third-party data inside the per-cluster file (the atlas of Siletti et al. 2023,
`siletti2023transcriptomic` in `docs/references.bib`, as HPA downloaded it from CZ CELLxGENE under CC BY 4.0) is that
of the per-cluster licence record; it was not read again and nothing here changes it.

## 6. What a build would pin for the latest released version

Nothing here is chosen or built.

### 6.1 The two inputs

| Input | Address serving it today | Bytes | SHA-256 |
|---|---|---|---|
| per type | `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_cell_type.tsv.zip` | 5,246,206 | `e3b09b5d8feab271eb4e82489f6d20d91ef515295bdbdd6ebb33983a4784be1c` |
| per cluster | `https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip` | 137,418,840 | `6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6` |

The same paths on `v26.proteinatlas.org` reach these bytes by redirect today (curl has to follow redirects) and are
the form HPA asks citations to use. The brain-regions pin (`a6cd5e14`; carried from the 4 December record, which
reads it as a listed 26.0 file with a member dated 10 November 2026) was not looked at again.

### 6.2 What moving the per-type pin from `cluster_type` to `cell_type` would touch

Line numbers are those of commit `108060bd` (section 0.3).

- **Type names: the same 48.** The 46 keys of `CELL_CLASS_OF_CLUSTER_TYPE` are all in the listed file, and the two
  names left over are "schwann cells" and "serotonergic", the two keys of `CLUSTER_TYPES_IN_NO_CLASS` (read from
  `mechanistic_pathway_learning/graph/brain_expression_descriptors.py` with `ast`; reproduced by the verifier). The
  mapping itself needs no change.
- **Column name: "Cell type", not "Cluster type".** The readers index the pinned file by "Cluster type":
  `mechanistic_pathway_learning/graph/brain_expression_descriptors.py` (lines 148, 151, 152, 163),
  `mechanistic_pathway_learning/graph/siletti_cluster_classes.py` (273, 304),
  `experiments/build_dopaminergic_expression.py` (70, 72, 138), `experiments/measure_ambient_rna_hpa.py` (54) and
  `experiments/label_review/tissue_representation_options.py` (137). Four test files build stand-in tables with that
  column: `tests/test_brain_expression_descriptors.py`, `tests/test_brain_expression_weights.py`,
  `tests/test_build_dopaminergic_expression.py` and `tests/test_fetch_raw_sources_guards.py` (counted at assembly; the
  verifier counted three). On the listed file the readers would raise a KeyError as they stand; this was not run and
  follows from the code.
- **File name and path.** `scripts/fetch_raw_sources.sh` names `rna_single_nuclei_cluster_type` at lines 168 (the
  path) and 170 (the fetch, with the `b24e46d4` pin). Default paths name it in six experiment scripts:
  `experiments/build_brain_expression_descriptors.py` (line 46), `experiments/build_dopaminergic_expression.py` (112),
  `experiments/write_expression_tables.py` (40), `experiments/build_cell_class_weights.py` (74),
  `experiments/measure_ambient_rna_hpa.py` (32) and `experiments/label_review/tissue_representation_options.py` (47).
  It is also named in the usage text of `experiments/check_hpa_downloads.py` (line 25; the help text of line 69 too)
  and in the default of `--cell-class-expression` in
  `mechanistic_pathway_learning/graph/build_physiology_graph.py` (line 880). Two docstrings name the file and would
  need the same correction under the rule that comments stay current: `brain_expression_descriptors.py` line 14 and
  `tissue_representation_options.py` line 20. Three test files name the file as well:
  `tests/test_build_dopaminergic_expression.py` (lines 44, 63), `tests/test_brain_expression_descriptors.py` (49, a
  comment) and `tests/test_fetch_raw_sources_guards.py` (108, 113, 125, 133).
- **Values.** Carried from the measurement of 28 November 2026 (section 3), not repeated here: 409,812 of 939,840
  values differ from the pinned file, nearly all by 0.1 nCPM and in substance for "lymphocytes" alone. So the `immune`
  class and anything scaled against all types would move slightly, and numbers measured on the `b24e46d4` file would
  become history under the rule that a measurement carries the graph it was taken on.
- **Consistency with the per-cluster file.** The per-cluster file and the listed per-type file were written within two
  minutes of each other on 10 November 2026 (2.3, section 4); the pinned per-type file is from 25 October. If HPA's own
  scaling method takes the per-cluster file as an input (the open question of 9.155 (15)), the listed per-type file is
  the one of the same date. That the two are of one build is an inference from the dates. Whether the 25 October
  per-type file equals the type means of the 10 November clusters was not measured.

## 7. Refusals, gaps and text addressed to an assistant

- Refusal: technologynetworks.com, HTTP 403 to the reader. Not read by any other route, and not retried by the
  verifier.
- Not obtained: an independent source, outside HPA, for the version and its date; a paper by HPA for version 26.
- Not verified: that the v26 host will serve these exact bytes after the next release. HPA states the archive scheme
  and does not promise that bytes stay fixed, and a 26.1 would share the host.
- Not downloaded: the pinned `b24e46d4` file. What this record says of its content is carried (sections 3 and 6.2).
- Not repeated: the comparison of values between the two per-type files; the reading of the third-party licence.
- Not run: the readers against the listed per-type file.
- Text addressed to an AI assistant: none on any page read (the pass and the verifier each searched the saved pages).
