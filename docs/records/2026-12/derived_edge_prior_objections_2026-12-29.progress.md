# Progress log: ways to answer the four objections to the derived edge prior (29 December 2026)

The working log of `derived_edge_prior_objections_2026-12-29.md`. One entry per source read, appended as it is read.
Run in the session on Fable 5.2. The owner's request, 29 December 2026: "can you please look for ways to address your
push back?" The four objections are in row 9.204 of `docs/open_decisions.md`.

Saved copies are under `data/raw/public_pages/` (out of git), named by the first 16 characters of their SHA-256. The
three PubMed Central texts came through the PubMed connector's full-text tool and were saved under `/tmp/pass/` in the
container, which does not survive it; their identifiers are given so they can be read again.

## Step 1. Braun et al. 2009 (objection 1)

- Read: PMC2976677, full text through the PubMed connector. PMID 19060903, doi 10.1038/nmeth.1281. SHA-256 of the
  text as served: 170e8966 (first eight characters).
- Shows: five binary interaction assays measured against a positive and a random reference set of human pairs. Each
  assay's detection rate and false positive rate is a measured number, not a fitted one. A logistic regression trained
  on the two reference sets combines the assays, with a Bayesian correction for the prior.
- Next: the companion paper for precision by evidence class.

## Step 2. Venkatesan et al. 2009 (objection 1)

- Read: PMC2872561, full text through the PubMed connector. PMID 19060904, doi 10.1038/nmeth.1280. SHA-256 43898102.
- Shows: precision estimated for three classes of interaction evidence by retesting samples in two independent assays
  calibrated on the reference sets: literature-curated pairs with one publication 25%, two high-throughput yeast
  two-hybrid sets 83% and 79%.
- Next: a database's own scoring of evidence, for the summing question.

## Step 3. Villaveces et al. 2015, MIscore (objection 2)

- Read: PMC4316181, full text through the PubMed connector. PMID 25652942, doi 10.1093/database/bau131. SHA-256
  90c95398.
- Shows: a published weighted sum over publication count, detection method and interaction type in which each
  component saturates through a logarithm, with hand-set weights per PSI-MI method class.
- Next: the data-fusion literature for a model of source accuracy as a function of attributes.

## Step 4. Rekatsinas et al. 2017, SLiMFast (objections 1, 3 and 4)

- Read: arXiv 1512.06474 v3, PDF, with `experiments/read_public_page.py`, 29 December 2026 19:37 UTC. Saved as
  `data/raw/public_pages/5f281383933c4e28.pdf`, SHA-256
  5f281383933c4e2873ae9ce79ebb9ad4385d9740e5d49bf89c8ab92de69a6e89. The version of record is SIGMOD 2017, pages
  1399 to 1414, doi 10.1145/3035918.3035951; the arXiv copy is what was read.
- Shows: source accuracy written as a logistic function of the source's attributes plus a per-source term; fitted
  from labelled items where there are enough and by expectation maximisation where there are not; an error bound that
  grows with the number of attributes and shrinks with the number of labelled items; the attribute weights predict the
  accuracy of a source with no observations. This is the nearest published form of the owner's proposal.
- Next: a method that estimates accuracy without labels and says what it needs.

## Step 5. Fu et al. 2020, the triplet method (objection 1)

- Read: `https://proceedings.mlr.press/v119/fu20a/fu20a.pdf` with the reader, 19:38 UTC. Saved as
  `data/raw/public_pages/993a7c0b2ce097a8.pdf`, SHA-256
  993a7c0b2ce097a84401da3e7e358b056d775f66f2f9893d731bfd69a13f2281. ICML 2020, PMLR 119, pages 3280 to 3291.
- Shows: with three sources that are conditionally independent given the truth, each source's accuracy is solved in
  closed form from the three pairwise agreement rates. Sources may abstain. The accuracies come out up to sign, and the
  class prior is an input, not an output. This is where "three independent sources" in the owner's message has its
  formal root.
- Next: what happens when the three are not independent.

## Step 6. Varma et al. 2019 (objection 2)

- Read: `https://proceedings.mlr.press/v97/varma19a/varma19a.pdf` with the reader, 19:38 UTC. Saved as
  `data/raw/public_pages/16e936e335503b10.pdf`, SHA-256
  16e936e335503b104524380f1092050e5c912c6dc59b6da673936e68b1670a52. ICML 2019, PMLR 97, pages 6418 to 6427.
- Shows: correlated sources bias the accuracy estimates unless the dependence is specified; the dependence structure
  can be learned from the votes alone by robust principal component analysis.
- Next: attributes that can be joined by script.

## Step 7. Europe PMC annotations API (objection 3)

- Read: `https://www.ebi.ac.uk/europepmc/annotations_api/v2/api-docs.json` through the fetch tool, 29 December 2026
  (address from a search result). No saved copy: the fetch tool returns a summary, so the type names below are as the
  tool reported them and are to be confirmed against a saved copy before anything is built on them.
- Shows: the `type` parameter lists, among others, "Experimental Methods", "Cell Line", "Cell", "Organ Tissue" and
  "Organisms", and the `section` parameter includes "Methods". So a paper's methods can be read by script per PubMed
  id where Europe PMC holds the full text.
- Next: the columns of the interaction files the build already downloads.

## Step 8. Zhao et al. 2012, the Latent Truth Model (objection 1)

- Read: `https://arxiv.org/pdf/1203.0058` with the reader, 19:42 UTC (address from a search result). Saved as
  `data/raw/public_pages/706fa8783e512e93.pdf`, SHA-256
  706fa8783e512e93ef2b61dab6ae5cedae7db4e161cc5f127785704d1b190fc6. The version of record is PVLDB 5(6), pages 550
  to 561, doi 10.14778/2168651.2168656 (the doi as dblp gives it in the search result; not confirmed against Crossref).
- Shows: a rule that turns positive-only claims into two-sided data. A source that reported other facts about an
  entity and did not report this one gives a negative claim; a source that reported nothing about the entity gives no
  claim. Sensitivity and specificity are then two separate qualities of a source.
- Next: sources that copy.

## Step 9. Dong, Berti-Equille and Srivastava 2009 (objection 2)

- Read: `https://lunadong.com/publication/dependence_vldb.pdf` (the first author's copy, address from a search
  result) with the reader, 19:42 UTC. Saved as `data/raw/public_pages/17d74253685800f0.pdf`, SHA-256
  17d74253685800f0d2e2bc758b7e3a64b3dfb2beafa3ad0764112cd0771ed4ba. The version of record is PVLDB 2(1), pages 550
  to 561. The search result gave two different dois for it (10.14778/1687627.1687690 from HAL and
  10.14778/1687627.1687689 from a paper browser); neither is confirmed, so none is recorded as its doi here.
- Shows: dependence between sources is detected from shared false values, since sharing a true value is expected of
  independent sources and sharing a false one is not; a dependent source's vote is discounted, not dropped.
- Next: the interaction file's columns.

## Step 10. PSI-MI TAB 2.7 column definitions (objection 3)

- Read: `https://psicquic.github.io/MITAB27Format.html` with the reader, 19:42 UTC. Saved as
  `data/raw/public_pages/cab9047ec7e1b147.html`, SHA-256
  cab9047ec7e1b1473bf8ce16454c96d9f315204b215a3ce05de1d5ef22d150da. The HUPO-PSI repository's copy of the same
  specification answered the reader with HTTP 403 (`https://github.com/HUPO-PSI/miTab/blob/master/PSI-MITAB27Format.md`),
  which is recorded as a refusal and not read around; the fetch tool had summarised that page earlier and its column
  list agrees with the PSICQUIC page.
- Shows: every row of an IntAct-style file carries the interaction detection method, the interaction type, the host
  organism (with special values for in vitro and in vivo), the publication, and the participant identification
  method, all from the PSI-MI controlled vocabulary.
- Also checked in the repository: `scripts/fetch_raw_sources.sh` downloads only IntAct's negative file today
  (`intact_negative.txt`), and OmniPath's rows with `sources`, `references`, `curation_effort` and `evidences`. The
  curated presynaptic receptor table (`docs/curated_presynaptic_receptors.csv`) has `species_evidence`, `pmid`, `doi`
  and `supporting_quote` columns and no assay or preparation column.
- Next: a published precedent for scores that are benchmarked, then summed.

## Step 11. von Mering et al. 2005, STRING (objections 1 and 2)

- Read: PMC539959, full text through the PubMed connector. PMID 15608232, doi 10.1093/nar/gki005. Already in
  `docs/references.bib` as `vonmering2005string`.
- Shows: each evidence type's score is the benchmarked probability of a true association against one reference set;
  the combined score assumes independence, which the authors make true by joining datasets of similar technology into
  one source before benchmarking.
- Next: the penalty.

## Step 12. Li and Li 2008 (objection 4)

- Read: the PubMed record of PMID 18310618, doi 10.1093/bioinformatics/btn081 (abstract only, through the PubMed
  connector). Already in `docs/references.bib` as `li2008network`.
- Shows: the standard form of a penalty that makes coefficients of neighbouring nodes of a graph similar, written
  with the graph's Laplacian. The owner's penalty is this form with the attribute space as the graph.
- Next: write the report's sections and check every quotation against its saved text by script.
