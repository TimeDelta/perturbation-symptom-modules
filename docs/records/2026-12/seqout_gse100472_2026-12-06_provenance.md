# seqout: provenance, licence, service and counts source

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). It is one of four reports of the evaluation, on 6 December 2026, of the
> seqout client as a route to the GEO files of GSE100472 that the pineal class reads (decision 9.76): the provenance
> pass (`seqout_gse100472_2026-12-06_provenance.md`) and the code reading (`seqout_gse100472_2026-12-06_code.md`) ran
> side by side, an adversarial verification (`seqout_gse100472_2026-12-06.check.md`) checked both, and a completeness
> critic (`seqout_gse100472_2026-12-06.critic.md`) read all three.
>
> **Model.** Every turn of the four passes ran on Fable 5.2 (`claude-fable-5-2`), as their transcripts show (read 9
> December 2026); no fallback. The workflow's planned fourth step, downloading the NCBI files and comparing them with
> their pins of 21 October 2026, did not run; the workflow's log reads "Verification did not clear a direct NCBI
> address; the download test was skipped".
>
> **State.** Finished: its log ends "Report written: provenance.md. Pass complete." **Check.** The verification
> (`seqout_gse100472_2026-12-06.check.md`, section 5) found two faults in this report: the changelog line "Downloads
> try FTP before HTTPS" holds for the built-in downloader only (point 2), and `connect()` itself sends no request
> (point 4). It also records that this pass and the code reading disagree on whether PyPI's JSON API could be read
> (point 3). The critic then read all three reports.
>
> **Nothing here is ruled.** No decision row or ruling on seqout is on `main` (searched 9 December 2026); the critic's
> section 6 lists what is left to the owner.
>
> **Paths.** Paths in the body to the session's scratch directory
> (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/seqout/`,
> and names relative to it such as `provenance.md`, `code.md`, `verify.md`, `critic.md`, their `.progress.md` logs,
> `pages_provenance/`, `pages_verify/`, `meta/`, `tools/`, `pkg_src/` and `sdist_src/`) name the session's working
> copy. Filed: the four reports and their logs under the names above, and `tools/docstrings.py` as
> `seqout_gse100472_2026-12-06/tools/docstrings.py`. Not filed: the saved pages and PyPI's JSON record
> `meta/pypi_seqout.json`, each listed with address, time read and SHA-256 in
> `seqout_gse100472_2026-12-06_pages_manifest.tsv`; and the wheel and sdist with their unpacked trees
> (`pkg_download/`, `sdist_download/`, `pkg_src/`, `sdist_src/`), which PyPI serves again under the SHA-256 that
> section 1 of the code report gives. The clone `/home/user/saketlab/seqout` that the provenance pass read lies
> outside the scratch directory and is not filed.
>
> **One character added to the body.** On the line quoting the package's README, a backslash now stands before the
> parenthesis that follows "[BSD-3-Clause license]", so that the repository's link check does not read the quotation
> as a relative link. It renders the same, and nothing else in the body is changed.

Fable research pass, 6 December 2026. Static reading only: nothing was installed, imported or run from the package.
Progress log: `provenance.progress.md` (same directory). Saved pages: `pages_provenance/`. Repository clone read as
text: `/home/user/saketlab/seqout`, HEAD `5e22101b827c1ad64c166b0a5a8c8cbc684690cd` (6 December 2026).

## 0. What bears on the decision, in short

1. seqout is a client for a third-party index, seqout.org, run by an academic lab (Saket Lab, IIT Bombay address).
   `connect()` requests `https://seqout.org/api` by default.
2. **seqout.org's robots file disallows `/api/` for every user agent, and disallows the whole site for Claude's agents**
   (section 4). Every seqout.org page asked of `experiments/read_public_page.py` today was refused. So `connect()`,
   `sq.get(...)`, `fetch_study_runs(...)` and the file listing behind `SeqoutListCounts(...).manifest()` are requests
   to a path whose robots rule disallows them. Under CLAUDE.md that is a refusal unless the owner rules an exception,
   as they did for ClinicalTrials.gov's `/api/`. This is the owner's to decide; nothing was requested from `/api/`.
3. **The documentation says the counts come from GEO supplementary files deposited by submitters, downloaded from
   `ftp.ncbi.nlm.nih.gov`** (section 5). It nowhere mentions GEO's NCBI-generated counts
   (`*_raw_counts_GRCh38.p13_NCBI.tsv.gz`) or NCBI's annotation table, and seqout does no re-quantification. Read
   against the four pinned files: the documented route would at most reach the submitters' FPKM table (already
   verified today) and not the two files the pineal class reads. This is an inference from the documentation, not a
   test: `manifest()` was not run.
4. The metadata tables (`samples`, `runs`, `enriched`) are seqout.org's own copy and harmonisation of GEO/SRA records,
   that is, another host's copy of records GEO's own hosts refuse to automated readers. `GSE100472_series_matrix.txt.gz`
   itself is not something the documentation says the client fetches.
5. Licence of the client: BSD-3-Clause, verified in the repository and on CRAN (section 3). Terms of use of the
   seqout.org service and of its data: **unverified**; no terms or privacy text is in the repository and the site is
   closed to the reader (section 4).
6. No paper or preprint describes the tool (section 6).

## 1. PyPI

Not read. Both PyPI routes were closed and neither was taken another way:

- `https://pypi.org/pypi/seqout/json`: refused, 19:12 UTC, "the site's robots file disallows this address for
  automated readers". CLAUDE.md lets a provider's stated rate replace a robots crawl delay for a documented API, but
  "a robots rule that disallows a path ... stay[s] a refusal", so the JSON API was left unread.
- `https://pypi.org/project/seqout/`: refused, 19:12 UTC, "the site answered with a refusal or a check that the
  visitor is human (HTTP 200)".

What the publisher's own repository says about PyPI (second route, read in the clone):

- `python/CHANGELOG.md`: "## 0.2.7 (2026-10-09)" / "- First release on PyPI."
- `.github/workflows/python-release.yml`: "Publishes the Python package to PyPI when a python-v* tag is pushed",
  by "PyPI Trusted Publishing (OIDC)".
- `README.md` carries a PyPI badge linking `https://pypi.org/project/seqout/` and says "pip install seqout".
- Release tags (git): `python-v0.2.7` (tag commit 9 October 2026), `python-v0.2.8` (21 October 2026),
  `python-v0.3.0` (3 December 2026). These are tag commit dates; the PyPI upload dates were not read.
- `python/pyproject.toml` at HEAD and at `python-v0.3.0`: name "seqout", version "0.3.0", `license = "BSD-3-Clause"`,
  `license-files = ["LICENSE"]`, `requires-python = ">=3.13"`, classifier "Development Status :: 4 - Beta".
  No licence trove classifier (the SPDX `license` field is used instead).
  Authors: Aniruddha Mukherjee, Mukesh Reddy, Saket Choudhary; maintainer Saket Choudhary.
  Dependencies: duckdb>=1.5.4, httpx>=0.28.1, numpy>=2, pandas>=3.0.3, pydantic>=2.13.4, questionary>=2.1.1,
  requests>=2.32, rich>=15.0.0, rich-argparse>=1.8.0, tqdm>=4.67.3.
  Extra `counts`: anndata>=0.13, h5py>=3.11, isal>=1.6, rdata>=0.11, scipy>=1.14. Other extras: `atac` (pysam),
  `excel` (openpyxl), `socks` (pysocks).
  Project URLs: Homepage https://seqout.org; Documentation https://seqout.org/cli/python/; Repository
  https://github.com/saketlab/seqout; Issues; Changelog.

Not verified: that the files on PyPI are built from these tags, the upload dates, and the published metadata as PyPI
serves it. The owner can open https://pypi.org/project/seqout/ to confirm. Note `requires-python >=3.13`: the package
will not install on an older interpreter (a fact for the engineering side).

## 2. Publisher, repository and documentation

- Repository: https://github.com/saketlab/seqout (public; cloned shallow through the session's git proxy after the
  reader's request to github.com was answered 403 by the session's own GitHub gate). It holds the Python client
  (`python/`), the R client (`R/`), and the documentation sources (`python/docs/`, `R/vignettes/`, `R/man/`) from which
  the pages at seqout.org/cli/python/ and seqout.org/cli/R/ are built (`.github/workflows/docs-deploy.yml`). The
  server behind seqout.org is not in this repository.
- `README.md`: "Clients for [seqout.org](https://seqout.org), which aggregates study metadata from GEO, SRA, ENA,
  DDBJ, ArrayExpress, GEA and GSA." and "Seqout searches every database, resolves an accession to its records in
  every archive, gives harmonised sample metadata, and reads GEO supplementary files as counts matrices."
- Authors and holder, three sources agreeing: `CITATION.cff` and `pyproject.toml` (Mukherjee, Reddy, Choudhary);
  CRAN, https://cran.r-project.org/web/packages/seqout/index.html, read 6 December 2026: "Author: Aniruddha Mukherjee
  [aut], Mukesh Reddy [aut], Saket Choudhary [aut, cre], Saket Lab [cph]", "Published: 2026-12-04", "Version: 0.3.0";
  and the same in https://cran.r-universe.dev/seqout/DESCRIPTION. The maintainer's address is at iitb.ac.in;
  `python/mkdocs.yml` links https://saketlab.org as "Saket Lab".
- The owner's three snippets match the documented interface: `connect()`, `sq.get()`, `dataset.samples/.runs/
  .enriched`, `fetch_study_runs(..., full=True)`, `runs.formats()`, `download_study_runs_data`, and
  `SeqoutListCounts(...).manifest()/.anndata()/.design` all appear in `python/docs/library.md`, `llms.txt` or the
  docstrings the reference pages render.
- `llms.txt` at the repository root is text addressed to AI assistants. It was read as data: it is a summary of the
  two clients' functions and carries no instruction beyond describing them. Nothing in it was acted on.
- Refused and not read: https://cran.r-universe.dev/seqout/doc/getting-started.html (HTTP 403); its source,
  `R/vignettes/getting-started.Rmd`, was read in the repository instead (the publisher's own copy, not a mirror).

## 3. Licence of the client (verified)

**BSD 3-Clause.** Quotes and where read:

- `python/LICENSE` in the repository at HEAD 5e22101b: "BSD 3-Clause License" / "Copyright (c) 2026, Saket Lab" /
  "Redistribution and use in source and binary forms, with or without modification, are permitted provided that the
  following conditions are met:".
- `python/pyproject.toml` (package metadata), at HEAD and at tags python-v0.2.7, v0.2.8, v0.3.0:
  `license = "BSD-3-Clause"`.
- Independent rendering by a second party, CRAN (R client of the same repository):
  "License: BSD_3_clause + file LICENSE"; `R/LICENSE`: "YEAR: 2026 / COPYRIGHT HOLDER: Saket Lab".
- `README.md`: "[BSD-3-Clause license]\(python/LICENSE)"; `CITATION.cff`: "license: BSD-3-Clause".

This licence covers the client software only. It says nothing about the data seqout.org serves (its harmonised
metadata, the Parquet dump) or about the GEO/SRA files the client downloads, which keep their providers' terms.

## 4. The service connect() talks to, and its terms

What it talks to (documentation):

- `python/docs/library.md`: "`connect()` returns a client. The `backend` argument selects the data source" with
  "# Connect to the REST API backend (default)" and "# Connect to the Parquet backend using DuckDB".
- `connect` docstring (rendered at reference/client): 'backend: "api" reads seqout.org over HTTP. "parquet" reads the
  published Parquet dump with DuckDB and supports SQL.'
- `python/src/seqout/constants.py`: `API_BASE_URL = "https://seqout.org/api"`,
  `PARQUET_DUMP_BASE_URL = "https://seqout.org/data"`.
- `llms.txt`: "Both answer from the REST API at https://seqout.org/api or from DuckDB over remote Parquet files at
  https://seqout.org/data, and both default to REST."
- `python/docs/library.md`: "Fields load lazily. Each one sends its request on first access and caches the result."
  So `ds.samples`, `ds.runs`, `ds.enriched` are each a request to seqout.org.
- Counts need the REST backend: SeqoutCounts docstring, "The parquet backend is unsupported for counts."

The robots file of seqout.org (read 6 December 2026 19:14 UTC; saved `pages_provenance/seqout_org_robots/robots.txt`,
1,796 bytes, sha256 516f90cc4874eb65e27f45229651bef4733ecd672d1b9e6facb0d1e367099914):

    User-Agent: *
    Allow: /
    Disallow: /api/

followed by "Disallow: /" for a list of named agents that includes "ClaudeBot", "Claude-User", "Claude-SearchBot",
"Claude-Web" and "anthropic-ai" (also GPTBot, CCBot, PerplexityBot and others).

Consequences, stated as facts and left to the owner:

- `/api/` is disallowed for every reader. The client is the publisher's own tool for that API, and a robots file is
  addressed to crawlers; whether the project's rule treats a client call as covered is the same question the owner
  answered for ClinicalTrials.gov's `/api/` on 6 December 2026, and has not been answered for this host.
- `/data` (the Parquet dump) is allowed for "*" and disallowed for the named Claude agents.
- The reader refused https://seqout.org/, /api/, /terms and /privacy for that reason. None was read by another route.

Terms of use, rate limits, privacy: **unverified.** Routes tried:

1. seqout.org pages (/, /api/, /terms, /privacy): refused by robots, as above. Whether /terms or /privacy exist is
   not known; those two addresses were guesses.
2. The repository: no terms, privacy or data-licence file; a search of every .md, .Rmd, .Rd, .yml and .txt for
   "terms of use/service", "privacy", "telemetry", "rate limit", "API key", "fair use" found only:
   `python/docs/parquet.md`, "Run large batch queries without API rate limits or network latency." (so the API has
   rate limits; no figure is given), and `R/vignettes/getting-started.Rmd`, "The default backend is the REST API, so
   we need no API key and no local setup."
3. CRAN and r-universe DESCRIPTION: no terms.
4. Web search for seqout.org terms or privacy: nothing.
5. A paper's data availability statement: there is no paper (section 6).

For the owner to open: https://seqout.org/ (footer), https://seqout.org/api/ (the API's own page).

Identifiers and telemetry (documentation is silent; the following are single source lines, read to answer this
question, which the code-reading pass should confirm):

- No telemetry, account, key or sign-in is documented. "we need no API key".
- `python/src/seqout/helpers.py` line 30: `_USER_AGENT = f"seqout-lib/{version('seqout')}"`, set on the HTTP session
  and passed to aria2c/axel. So requests identify the client and its version.
- `python/src/seqout/clients/parquet.py` line 159: "Appended to DuckDB's User-Agent so seqout.org can attribute
  parquet reads."
- `python/src/seqout/counts_ftp.py` line 130: `ftp.login("anonymous", "guest@")` for the FTP transfers.
- The accession asked for (GSE100472, SRP110509) necessarily goes to seqout.org in the request path, with the
  caller's IP address. Nothing of the owner's is documented as sent. The website (not the client) uses Google
  Analytics (`python/mkdocs.yml`, "provider: google") and Cloudflare (response headers).
- Local side effects documented: a download cache, "Defaults to ~/.cache/seqout/counts/<accession>".

## 5. Where SeqoutListCounts gets counts

**From the submitters' supplementary files in GEO, listed by seqout.org and downloaded from NCBI's GEO FTP host; not
GEO's NCBI-generated counts, not a seqout copy, not a re-quantification.** Quotes:

- `python/docs/library.md`, "Read counts matrices": "`SeqoutListCounts` finds the processed supplementary files of a
  study, downloads them, and reads them into matrices. It requires the `counts` extra. `manifest()` lists the files
  without downloading anything".
- `python/docs/reference/counts.md`: "SeqoutCounts and CountMatrix: GEO supplementary files read as a single-cell or
  bulk counts matrix."
- `README.md`: "Supplementary files are grouped into units that read as one matrix: a 10x triplet, a CellRanger
  `.h5`, an `.h5ad`, an `.rds` or a table. The manifest resolves them and downloads nothing."
- `R/vignettes/articles/counts.Rmd`: "Gene Expression Omnibus (GEO) sets no schema for supplementary files, so each
  author uses different formats and file names. seqout groups related files into units and parses each unit as a
  counts matrix." and "Submitters frequently upload the same data in more than one format."
- `python/docs/library.md`, "Bulk studies": "Each per-sample count file becomes one observation", with the example
  "216 bulk liver samples, htseq-count output", that is, whatever the submitter deposited.
- Download host: `python/CHANGELOG.md` 0.3.0, "Downloads try FTP before HTTPS on `ftp.ncbi.nlm.nih.gov`, and use at
  most 8 connections."; `python/src/seqout/counts_ftp.py` module docstring, "FTP transport for supplementary files,
  with HTTPS fallback."; download docstrings, "at most 8: the archives throttle on connection count".
- The file list (which files exist, grouped into units) comes from seqout.org: `llms.txt`,
  "`SupplementaryFiles(accession)` lists a study's scanned supplementary files"; `R/man/seqout_counts.Rd`, "An
  ArrayExpress or GEA accession (`E-*`) needs a REST connection, because its file list is absent from the dump."
- `counts.design`: "Sample-level characteristics fetched during file resolution" (from seqout.org, i.e. its copy of
  the GEO sample records).

Not found anywhere in the documentation, changelog, man pages or llms.txt: "NCBI-generated", "raw_counts",
"GRCh38.p13", "annot.tsv", "rnaseq_counts", or "series matrix". GEO serves its NCBI-generated counts and the
annotation table from `www.ncbi.nlm.nih.gov/geo/download/`, outside a series' `suppl/` directory, so a reader of
supplementary files would not list them.

What this means for the four pinned files (inference from documentation, not tested):

| pinned file | reachable by the documented seqout route? |
|---|---|
| GSE100472_raw_counts_GRCh38.p13_NCBI.tsv.gz (the pineal class reads it) | not documented; not a supplementary file |
| Human.GRCh38.p13.annot.tsv.gz (the class reads it) | not documented; not a supplementary file |
| GSE100472_series_matrix.txt.gz | not documented; `ds.samples` gives seqout's own table of the sample records, not this file's bytes |
| GSE100472_human_FPKM.csv.gz (cross-check) | yes in principle, as the series' supplementary file, fetched from ftp.ncbi.nlm.nih.gov; already on disk and matched to its pin today |

Also: `counts.anndata()` on this series would parse an FPKM table as if it were a counts matrix; the documentation
does not say it checks units. And the SHA-256 pins could only be checked on files downloaded untouched
(`download_project_supplementary_data` or the cache), not on an AnnData.

Runs (second snippet), for completeness: `llms.txt`, "A run's reads come as `fastq` (ENA), `sra` (NCBI's
full-quality copy, from the anonymous AWS mirror first, then NCBI, then ENA's `.sra`) or `sra_lite` (binned quality
scores). ... `s3`/`gcs` are the same reads in requester-pays buckets and are refused." FASTQ for six human glands
would be raw reads needing the project's own alignment and counting, which is a different quantity from the
registered NCBI-generated counts of decision 9.76 (a modelling question for the owner, not answered here).

## 6. Paper

None found; nothing to cite and nothing to apply the peer-review rule to.

- The repository's own citation is software, not a paper: `README.md`, "@misc{seqout, author = {Mukherjee, Aniruddha
  and Reddy, Mukesh and Choudhary, Saket}, title = {Seqout: metadata harmonisation for genomics dataset discovery},
  year = {2026}, url = {https://seqout.org}}"; `CITATION.cff`, "type: software".
- PubMed (connector), query "seqout": 0 articles.
- Europe PMC REST, which indexes preprints: "seqout" 4 hits, none about the tool; "Seqout" AND AUTH:"Choudhary S" 0
  hits; "seqout.org" 3 hits, all 2026 research articles on other subjects whose full text mentions the address.
- Web search for the citation's title: no paper.
- CRAN gives DOI 10.32614/CRAN.package.seqout, which identifies the package, not a reviewed article.

So seqout's harmonised fields (`enriched`: tissue, cell type, disease) rest on no published or reviewed method. The
documentation read does not say how they are produced. Under the project's source rules they are not citable
evidence; the submitted fields are GEO's.

## 7. Refusals and things not verified

Refusals (none read by a cache, mirror or other host):

- https://pypi.org/pypi/seqout/json: robots disallow.
- https://pypi.org/project/seqout/: refusal or human check (HTTP 200).
- https://seqout.org/, https://seqout.org/api/, https://seqout.org/terms, https://seqout.org/privacy: robots disallow.
- https://cran.r-universe.dev/seqout/doc/getting-started.html: HTTP 403.
- https://github.com/saketlab/seqout through the reader and `gh api`: HTTP 403 from this session's GitHub gate (not
  a refusal by GitHub); read instead by an anonymous git clone the session's proxy permits for public repositories.

Not verified: PyPI's own record (versions, upload dates, metadata, that the wheels match the tags); any terms of use,
rate figure or privacy statement of seqout.org; the licence of seqout.org's data; how the harmonised metadata is
made; what `manifest()` actually lists for GSE100472; whether the API is served by other paths than `/api/`.

No unanswered permission requests: the fetch tool was not used.
