# Progress log: reference measurements for the derived edge prior (29 December 2026)

The working log of `derived_edge_prior_reference_measurements_2026-12-29.md`. One entry per search run and per source
read, appended as it is read. Run in the session on Fable 5.2, from commit `b6dc7d5`. The task is the search that
`derived_edge_prior_objections_2026-12-29.md` left open in its sections 2.2 and 7, for decision 9.204: published
reference measurements for fast-scan cyclic voltammetry (area A), heterologous cells (area B), transcription factor to
target edges (area C) and BRENDA's in vitro enzyme regulation (area D).

**Levels**, as the brief orders them: 1, detection rate on a positive reference set and on a negative or random set;
2, precision by retest of a sample of a method's positives with an orthogonal method; 3, concordance, the fraction of
findings in one preparation confirmed in a more physiological one; 4, replication rate across independent laboratories.

**Routes.** Web search first. Records and open-access full texts from Europe PMC's documented REST service on
`www.ebi.ac.uk`, requested with `experiments/read_public_page.py` one at a time; other pages with the same reader; the
PubMed connector for records and for full texts held only by PubMed Central. Saved copies are under
`data/raw/public_pages/` (out of git), named by the first 16 characters of their SHA-256, each with the reader's JSON
record of address, time and hash beside it. The container's disk is the only place they are kept.

**Locators.** For a saved JATS XML, "p N" is the N-th `<p>` element in document order inside `<body>`, counted from 1,
read with tags stripped (`list(root.find('.//body').iter('p'))[N - 1]` with `xml.etree.ElementTree`); "t ID" is the
`<table-wrap>` with that id. For a saved PDF, the page number. A locator is given for every number so that it can be
checked against the saved copy by script.

**Quotations.** This session quotes at most one phrase of fewer than 15 words from a source. The brief asks for the
sentences that state each measurement word for word; that is not done here beyond the one phrase. Each measurement is
given as its numbers, in the session's words, with its locator. The report's section on what was checked says so again.

## Step 0. Read before any search (20:45 to 20:55 UTC)

- Read in the repository at `b6dc7d5`: `CLAUDE.md` (SHA-256 `dc8fc5149dff05cf...`), `docs/status.md` (stamped at
  `87561b29`; one commit lies between the stamp and `HEAD`, "Regenerate the pages after 9.205's read"), row 9.204 in
  full, the earlier record and its log, `configs/edge_prior_tiers.csv`, `docs/curated_presynaptic_receptors.csv` and the
  docstrings of `mechanistic_pathway_learning/graph/edge_evidence.py` and `experiments/build_edge_evidence.py`.
- Row 9.204 is open and classed "session" on `docs/status.md`: owed by a session first.
- The curated presynaptic table has 88 rows and 40 distinct PubMed ids at `b6dc7d5`. The earlier record says 91 rows;
  decision 9.208 took ADRA1A off three rows the same day, which accounts for the difference.
- The session's own tally on that table, by regular expression over `supporting_quote` (not a published measurement): 66
  of the 88 quotes name no method or preparation word. Of the 22 that do: release of a radiolabelled transmitter under
  superfusion 15, firing 4, microdialysis 3, a knockout 2, slices 2, postsynaptic currents 2. No quote names
  voltammetry, amperometry, synaptosomes or a transfected cell. Patterns: `voltammet|FSCV|carbon[- ]fib`, `amperomet`,
  `microdialys`, `\bslices?\b`, `synaptosom`, `\[3H\]|\[\(3\)H\]|\b3H-|tritium|\[14C\]|overflow|superfus`,
  `IPSC|EPSC|postsynaptic current|whole-cell|patch[- ]clamp|paired-pulse`, `\bfiring\b|action potential`,
  `transfect|\bHEK|\bCHO\b|\bCOS\b|oocyte|heterolog|recombinant`, `knockout|knock-out|-/-|\bnull\b|deficient
  mice|lacking`. A first run of the tally matched "CHO" and "COS" inside "cholinergic" and reported 24 heterologous
  rows; that count was wrong and is not used.
- Reader test and first refusal: `https://europepmc.org/article/MED/37843125` was refused by the site's robots file
  (20:52:48 UTC). Not read around. The same provider's REST service answered the reader:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37843125%20AND%20SRC:MED&format=json&resultType=lite`,
  saved `f5dba19ce2523324.txt`, SHA-256 `f5dba19ce252332483d6401f7e3d354cc9cc60241713fb40e8c83b9da2c468cd`. It
  identifies PMID 37843125 as the CollecTRI paper (PMC10639077, doi 10.1093/nar/gkad841, open access).
- Next: area C, starting with the two benchmark papers the earlier record names as the second source to try.

## Step 1. Müller-Dott et al. 2023, the CollecTRI regulons (area C)

- Read: full text, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10639077/fullTextXML` with the reader, 20:55
  UTC. Saved `cd49f27b6a9dfb33.txt`, SHA-256
  `cd49f27b6a9dfb33e8b6da3281caa8b551638a05bc4a71901e00e2eb86af76ee`. Nucleic Acids Res 2023, PMID 37843125,
  doi 10.1093/nar/gkad841 (identifiers from the Europe PMC record of step 0). 60 body paragraphs; the methods, results
  and discussion on the benchmark were read (p 5 to 18, 24 to 39, 53 to 59), the two case studies were not.
- Shows: the benchmark is at the level of a regulon, not an edge. Perturbation tables come from knockTF: 907
  experiments on 456 factors, cut to 388 experiments on 234 factors by requiring the perturbed factor's own log fold
  change to be at most -1 (p 14). A factor's activity is inferred from its regulon (at least five targets measured),
  and the test is whether the perturbed factor ranks above unperturbed ones, with equal numbers of each drawn 1,000
  times (p 17, p 36). CollecTRI covers 171 of the benchmark's factors (t tbl1) and reaches "median AUROC and AUPRC
  values of 0.73 and 0.77" (p 36). Every ChEA3 library but the ARCHS4 co-expression one, the three ChIP-seq libraries
  included, did no better than CollecTRI with its targets shuffled (p 36). On 12 factors with several experiments
  each, tested one factor at a time, the collections performed comparably (p 39).
- Does not show: any rate per edge, per supporting resource or per evidence type. The text-mined (ExTRI) and curated
  parts of CollecTRI are not benchmarked apart. Edges without a PubMed id were removed before the regulons were built
  (p 7, p 29), so the benchmark says nothing about the repository's `transcription,unreferenced` kind.
- Records found by the same REST service at 20:57 UTC, each search saved: DoRothEA (PMID 31340985, PMC6673718, open
  access) with a corrigendum (PMID 33795376, PMC8015848), search saved `dd34e36c2eac4bc1.txt`; ExTRI (PMID 34875418, no
  PubMed Central copy), `2dc96245b484aeea.txt`; Cusanovich et al. 2014 (PMID 24603674, PMC3945204, open access),
  `1fbc42787e8fca7b.txt`. A title search for "Dual threshold optimization" with "transcription factor" returned no
  record (`a87549ccefe40cb1.txt`); it is to be repeated with other words.
- Next: the DoRothEA paper and its corrigendum.

## Step 2. Garcia-Alonso et al. 2019, the DoRothEA benchmark (area C)

- Read: full text, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6673718/fullTextXML` with the reader, 20:57
  UTC. Saved `50a3c63f2a8a4944.txt`, SHA-256
  `50a3c63f2a8a49444cad1a036a03db5b80b2aeb4ab38c055b3443bc9fcae98ba`. Genome Res 2019;29:1363-1375, PMID 31340985,
  doi 10.1101/gr.240663.118. 48 body paragraphs; results, discussion and the benchmark methods were read (p 5 to 33,
  35, 36, 41 to 47).
- Shows: again a benchmark of regulons, by evidence type. The collection holds 1.5 million interactions between 1,399
  factors and 27,976 targets (p 7); 96.3% of the interactions rest on one line of evidence, 37,220 on two, 1,933 on
  three and 56 on all four (p 9). Three benchmarks: B1, 189 perturbation experiments from 130 GEO studies on 94
  factors (p 10, p 42); B2, two shRNA screens with 13 and 28 factors used (p 43); B3, 135 factors called active or
  inactive from essentiality screens (p 10, p 44); 222 factors in all (p 10). The score is the area under the
  precision-recall and ROC curves for the rank of the perturbed or essential sample, negatives drawn down 100 times to
  the number of positives (p 47). The text gives the result as an order and not as numbers: the abstract reports
  "better performance by literature-curated information followed by ChIP-seq data", motif and expression-inferred
  regulons come last (p 13), interactions held by at least two curated resources do best (p 19) and regulons scored A
  or B beat those scored E (p 26). The areas themselves are in Figures 3 and 5C and Supplemental Figures S6 and S7;
  none was read off a figure.
- The authors' own limit (p 29): no experiment measures the activity of hundreds of factors directly, so activity
  changes are assumed; unperturbed factors used as negatives can be affected indirectly, and a perturbed factor may
  not have been modulated.
- The corrigendum (Genome Res 2021;31:745, PMID 33795376, doi 10.1101/gr.275408.121) was not read on a route this
  repository permits. Europe PMC's `PMC8015848/fullTextXML` answered HTTP 500 on eight requests between 20:57 and 21:05
  UTC (transient by the rule, not a refusal; the record is not open access there). The PubMed connector returned no full
  text for PMC8015848. The reader was refused at `https://pmc.ncbi.nlm.nih.gov/articles/PMC8015848/` (a check that the
  visitor is human, 21:06 UTC) and could not read the publisher's pages: `https://doi.org/10.1101/gr.275408.121`
  redirects to an http address, and `https://genome.cshlp.org/lookup/doi/10.1101/gr.275408.121` and
  `https://genome.cshlp.org/content/31/4/745` loop through the publisher's identity provider, which answers
  "login_required" (21:05 and 21:07 UTC). Before the last of these was known, the fetch tool had been asked for
  `https://genome.cshlp.org/content/31/4/745.full` (an address from a web search) and returned a summary from a stored
  copy: the corrigendum replaces Supplemental Tables S3 and S4, which had been truncated. That summary has no saved copy
  and was served where the site did not serve the reader, so nothing is concluded from it. No number taken from this
  paper comes from those two tables.
- Next: the fraction of bound genes that respond when the factor is perturbed (Cusanovich et al. 2014), then a second
  source for it.

## Step 3. Cusanovich et al. 2014, binding against knockdown in one human cell line (area C)

- Read: full text, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3945204/fullTextXML` with the reader, 21:08
  UTC. Saved `057b60c313ac7a1a.txt`, SHA-256
  `057b60c313ac7a1a244c42189984dcc90e943344bdf04d263d97f4ead5720bb9`. PLoS Genet 2014;10(3):e1004226, PMID 24603674,
  doi 10.1371/journal.pgen.1004226. 97 body paragraphs; results, discussion and the methods on differential expression
  and binding were read (p 6 to 17, 26 to 34, 44 to 48).
- Shows (level 3, concordance of binding with a perturbation response in the same cell type): 59 factors knocked down
  by siRNA in the lymphoblastoid line GM19238, expression on arrays 72 hours later, three knockdown replicates
  against six controls, differential expression at a false discovery rate of 5% (p 6, p 7, p 44). A gene counts as
  bound when ChIP-seq (ENCODE, GM12878) or a DNase footprint places the factor within 10 kb of its start site (p 13).
  For the 29 knocked-down factors that have their own binding map, between 46.4% and 99.1% of the bound genes did not
  change, median 88.9% (p 15); the complement, a median of 11.1% of bound genes responding, is restated in p 32, with
  9.5% under a second way of assigning sites to genes. Of the genes that changed, a median of 32.3% were bound by the
  factor (range 3.4% to 75.9%), a mean enrichment of 1.08; the overlap was significant for 12 of the 29 (p 15).
  Counting binding by any factor whose own expression changed, a median of 7.9% of bound genes responded, with
  significant overlap in 13 of 59 experiments (p 16). The abstract's wording: "only a small subset of genes bound by a
  factor were differentially expressed".
- Limits the authors state (p 9, p 10, p 31): knockdown of 50% to 90%, a median expression change of 9.2% among the
  genes called, one cell type at one time point, redundancy between factors and a proximity rule for targets. They
  conclude the fraction of functional binding is probably underestimated.
- Next: a second source for the same fraction (Kang et al. 2020, found in the OpenAlex sweep below).

## Search 1. OpenAlex, binding against perturbation and regulon benchmarks (area C), 21:02 UTC

- Nine keyword wordings in one call of the OpenAlex connector's `search_works` (`queries`), on binding against
  knockdown, knockout or deletion, bound genes that respond, regulon benchmarks and the precision of text-mined
  regulatory interactions. 690 works matched; the first 200 titles were read. Taken up: "Dual threshold optimization
  and network inference reveal convergent evidence from TF binding locations and TF perturbation responses" (2020,
  W3006349006) and its 2019 preprint title (W3163837237). Noted and not read: "ModEx: A text mining system for
  extracting mode of regulation of transcription factor-gene regulatory interaction" (2019, W2996605923), "Functional
  transcription factor target discovery via compendia of binding and expression profiles" (2016, W2263431956),
  "Benchmarking methods for inferring single-cell transcription factor activity using large-scale perturbation
  sequencing data" (2026, W7213498264) and "A transcription factor regulatory atlas for activity inference and
  perturbation prediction" (2026, W7213263039). The rest of the 200 were single-factor studies or off the question.

## Step 4. Kang et al. 2020, binding against perturbation in yeast and in two human lines (area C)

- Read: full text, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7111528/fullTextXML` with the reader, 21:08
  UTC. Saved `59a407f6a05fdd50.txt`, SHA-256
  `59a407f6a05fdd500c47111a4c414f0602bc665687a0d857ca9a3fd67a84f80a`. Genome Res 2020;30:459-471, PMID 32060051,
  doi 10.1101/gr.259655.119 (record search saved `bd9f74f63c3ec8fe.txt`). 78 body paragraphs; read p 6 to 13, 24 to
  30, 48 to 50, 69, 70.
- Shows (level 3): the second source for the fraction of bound genes that respond, and it does not agree with the
  first on the human number. Yeast, ChIP-chip against deletion strains, 97 factors: the median response rate of bound
  genes is 18%, the most common value is 0, 25 factors have no bound gene that responds and 17 have a rate above 50%
  (p 8); the median factor has 17 bound genes, 318 responsive genes and 3 in both (p 9); the median share of
  responsive genes that are bound is 1% (p 10). Human K562, ENCODE ChIP-seq against knockdown (42 factors) or CRISPR
  interference and knockout (45 factors) (p 24): "The median response rate for bound genes was <0.5%", and seven
  factors in each set have no gene both bound and responsive (p 26). Convergence the authors call acceptable (an
  overlap larger than chance that could in principle reach 80% sensitivity at 20% false discovery) is reached by 27
  yeast factors (p 13), by 6 of 43 and 6 of 45 K562 factors after their threshold optimisation (p 26) and by 3 of 88
  zinc-finger factors overexpressed in HEK293 (p 28); no more than 15% of factors assayed in either species with
  ChIP and a steady-state response (p 49).
- Reported there and not read here: Hu et al. 2007 put the functional share of yeast binding at about 3% to 5% (p 6).
- Bears on the repository: the paper shows why "bound and responsive" is not a clean positive set either. Where most
  bound genes do not respond and most responsive genes are not bound, some indirect targets carry a non-functional
  site by chance (p 10, p 48).
- Next: the precision of the text-mined layer of CollecTRI (ExTRI).

## Step 5. Vazquez et al. 2022, ExTRI (area C): abstract only, full text refused

- Read: the record and abstract only, from Europe PMC's REST service with the reader, 21:09 UTC
  (`search?query=EXT_ID:34875418 AND SRC:MED`, `resultType=core`). Saved `bafdae6e9ee67f12.txt`, SHA-256
  `bafdae6e9ee67f123c9d3f184ec750deb3f3e3d76aaaf67afda00b70455be970`. Biochim Biophys Acta Gene Regul Mech
  2022;1865(1):194778, PMID 34875418, doi 10.1016/j.bbagrm.2021.194778. No PubMed Central copy.
- Refusal: `https://www.sciencedirect.com/science/article/pii/S1874939921000961` answered the reader with HTTP 403
  and a check that the visitor is human (21:10 UTC), reached from `https://doi.org/10.1016/j.bbagrm.2021.194778`
  (stub saved `0a2788913afbace2.html`). Not read around. OpenAlex (W4200181219) lists no other free copy.
- The abstract shows (level 2, precision by manual validation, as far as an abstract can show it): the pipeline found
  over 100,000 candidate sentences in MEDLINE abstracts and validation found that "about half of the candidate
  sentences contain true TF-TG relationships"; post-processing kept 53,000 high-confidence sentences with a
  cross-validated F1 close to 75%. The sample sizes, the precision of the high-confidence set and what "true" was
  judged against are in the full text, which was not read.
- Licence as the records read give it, not verified: Europe PMC's record has `license: cc by`; OpenAlex has
  `oa_status: hybrid` and `license: cc-by`. Under CLAUDE.md the Consensus connector's full text is a permitted route
  once the article's licence is verified, and verifying a licence runs on Opus. So the full text stays unread in this
  pass and is listed under "Owed on Opus".
- Next: the same kind of measurement for the text-mined signalling layer (INDRA's readers), then area D.

## Step 6. Bachman, Gyori and Sorger 2023, INDRA's curated corpus (the text-mined signalling kind; outside areas A to D)

- Why read: the tier table has a `signalling,text_mined_only` row for references that come only from ProtMapper,
  which assembles statements read by REACH and Sparser, and the brief asks for a measurement per family and kind.
- Read: full text, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10167483/fullTextXML` with the reader, 21:11
  UTC. Saved `66cf1c49a1c1d185.txt`, SHA-256
  `66cf1c49a1c1d185c74b2ef3043989a26e2a8490d209b947a45777a900e32610`. Mol Syst Biol 2023;19(5):e11325, PMID 36938926,
  doi 10.15252/msb.202211325 (record search saved `ae1d50f11bf14d8d.txt`). 176 body paragraphs; read p 46 to 63, 80 to
  85, 146 to 149 and Tables 2 and 4.
- Shows (level 2, precision by a human reading of a sample): two of the authors judged, mention by mention, whether
  the sentence supports the extracted statement; a statement counts as correct when at least one of its mentions does
  (p 52, p 147). The curated corpus is 1,800 statements with 6,022 curated mentions (p 52, p 149), sampled by reader
  and by number of mentions, so it is not a random sample of the corpus. Table 2 (t msb202211325-tbl-0002, rows
  "Complete") gives correct of curated by reader and mention count. For the two readers the repository's row names:
  REACH 57 of 119 at one mention, 26 of 41 at two, 25 of 36 at three, 20 of 24 at ten; Sparser 9 of 25 at one, 13 of
  25 at two, 9 of 13 at three, 11 of 12 at ten. For the phosphorylation reader RLIMS-P, 87 of 109 at one mention.
  81.3% of statements come from one reader only (t msb202211325-tbl-0004; p 62 gives 19% from two or more).
- What "correct" means there: that the text says it. The paper states that "the overwhelming majority of incorrect
  assertions result from technical errors in machine reading" (p 46); whether the mechanism is true is a separate
  question the corpus does not test. A statement with ten mentions can still be wrong ten times, for a systematic
  reason (the Sparser example in p 56).
- Next: area D, with the four records found at 21:11 UTC by the same REST service (searches saved
  `347628e9dadfd4a7.txt`, `1e5bec2cc44c4421.txt`, `4a7074c2b5a833b4.txt`, `054a1223ced004b2.txt`): Hackett et al. 2016
  (PMID 27789812, PMC5414049), Davidi et al. 2016 (PMID 26951675, PMC4812741), Link et al. 2013 (PMID 23455438, no
  PubMed Central copy) and Reznik et al. 2017 (PMID 28903046, PMC5600504).

## Step 7. Hackett et al. 2016, BRENDA's regulators tested against yeast fluxes (area D)

- Read: full text of the author manuscript, PMC5414049, through the PubMed connector's full-text tool, 21:16 UTC.
  Europe PMC's `PMC5414049/fullTextXML` had answered HTTP 500 twice (21:12 UTC); so did `PMC4812741` and `PMC5600504`.
  Every record this pass met that Europe PMC marks as not open access answered that way, and each was then read
  through the connector, which is a permitted route. The connector's response for the three ids is saved whole as
  `d7c33eacf5716207.json`, SHA-256 `d7c33eacf571620769736ff18362776cd584296609f2fbf3c299b815783ca654`; locators are
  character offsets into `articles[0].full_text`. Science 2016;354(6311):aaf2786, PMID 27789812,
  doi 10.1126/science.aaf2786.
- Shows (level 3, with a positive reference set attached): fluxes, enzyme and metabolite levels across 25 chemostat
  cultures; a reaction's flux is fitted with and without a candidate regulator. A reference set of 20 regulators the
  literature holds to be physiological, on 16 reactions, was assembled by hand; testing every measured metabolite on
  those reactions recovered 10 of the 20, against 24% of the other regulators BRENDA lists for the same enzymes
  (chars 10765 to 11400). BRENDA lists 186 regulators for those 16 reactions; all but the 20 were treated as not
  physiological, and a logistic regression on three attributes of a BRENDA regulator (reports in yeast, reports in
  other species, number of regulators listed for the reaction) gave a prior with a median near 0.03 (chars 12200 to
  12612 and 70820 to 71900). The paper's words: "among putative regulators in BRENDA, physiologically meaningful
  regulation is a priori rare". Of 729 candidate regulators from BRENDA for 56 reactions, 35 were the best-supported
  regulation of 29 reactions and 22 more were supported alternatives; 17 reactions needed no regulator (chars 12613
  to 13420). Three new regulations were then confirmed with purified enzyme.
- For the owner's design: this is a published prior over BRENDA's regulators that is a function of attributes of the
  record and is fitted on a reference set, which is the form row 9.204 proposes, in area D's own family.

## Step 8. Gruber et al. 2025, database regulators retested in one standard assay (area D)

- Found: OpenAlex sweep (search 2 below), W4408186304.
- Read: full text, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11912433/fullTextXML` with the reader, 21:17
  UTC. Saved `f78987daeabd72d2.txt`, SHA-256
  `f78987daeabd72d2a86cf0d2667d99bac261c50bd76c0ed8cc2ad6a40b19d426`. Proc Natl Acad Sci U S A 2025;122(10):e2423767122,
  PMID 40048276, doi 10.1073/pnas.2423767122. 55 body paragraphs; read p 1 to 25.
- Shows (level 2, retest of database entries by one standard method, in vitro): 79 metabolites against 20 purified
  enzymes of E. coli central metabolism, 1,580 combinations of which 1,381 passed the technical checks (p 5, p 10).
  The tested set held 57 combinations that EcoCyc or BRENDA already list (p 5, p 11). Ranked by effect, the screen
  separates the listed from the unlisted with an area under the ROC curve of 0.79 for EcoCyc and 0.71 for BRENDA; at
  a false-positive rate under 5% it finds 40% of EcoCyc's and 28% of BRENDA's (p 11). The authors' summary is that
  about 60% of EcoCyc's entries and "69% including BRENDA could not be recovered", and 53% would still be missed at a
  threshold three times as permissive (p 13). 50 new inhibitors and 14 new activators were found (p 13); all ten hits
  retested by photometry were confirmed (p 15). Of twelve listed regulations of four enzymes, ten were missed by the
  screen; photometry found two of them as weak effects and eight stayed unconfirmed, for reasons the authors trace to
  the original assays: conflicting reports, effects of 15% and effects seen only without the metal cofactor or at a
  pH away from the cell's (p 17 to 19).
- Limits: E. coli, 20 enzymes, 57 listed entries and still in vitro. A listed regulation the screen does not find is
  not shown to be false; it is shown not to appear at saturating cofactor and near-physiological conditions.

## Step 9. In vitro against in vivo turnover numbers (area D): Davidi et al. 2016 (abstract only) and Chen and Nielsen 2021

- Davidi et al. 2016: the abstract only. The PubMed connector returned no full text for PMC4812741 ("PMC sent no full
  text"); the abstract is in the saved response `d7c33eacf5716207.json`, `articles[1].abstract`. Proc Natl Acad Sci U
  S A 2016;113(12):3401-3406, PMID 26951675, doi 10.1073/pnas.1514240113. It reports, for E. coli, a correlation of
  r squared 0.62 on a log scale between the maximal in vivo rate and the in vitro turnover number, with a root mean
  square difference of 0.54 log units, 3.5-fold. The number of enzymes is not in the abstract.
- Chen and Nielsen 2021: full text, `.../rest/PMC8364156/fullTextXML` with the reader, 21:18 UTC. Saved
  `41d541a4961fbff1.txt`, SHA-256 `41d541a4961fbff1b54136a0c2444816da0e55397eaa84cb187489bf53e707be`. Proc Natl Acad
  Sci U S A 2021;118(32):e2108391118, PMID 34341111, doi 10.1073/pnas.2108391118. 17 body paragraphs; read p 2 to 7.
  In vivo rates for 358 yeast reactions under 26 conditions (p 4). Against in vitro values the paper finds "a fairly
  weak correlation in log scale with R2 = 0.28" (p 5), and after removing rates that flux variability could move by
  more than tenfold: 0.27 for all, 0.12 where the in vitro value was measured on enzyme made by heterologous
  expression in E. coli, 0.39 where it was measured on enzyme from yeast (p 7). It also notes a weak correlation
  reported for Arabidopsis (p 5), which was not read.
- Level 3, for a parameter and not for an edge. The second source does not agree with the first: the agreement found
  in E. coli does not hold in yeast, and the part of the gap that heterologous expression explains bears on area B.

## Step 10. Audits of BRENDA and of its source literature (area D): Wei et al. 2025 and Halling et al. 2018

- Wei et al. 2025: full text, `.../rest/PMC12355964/fullTextXML` with the reader, 21:18 UTC. Saved
  `85235655c92ed9c4.txt`, SHA-256 `85235655c92ed9c4df3c3a4e456c72b49d18c5a9efdd46b77ce5a8dd83b1ddce`. Protein Sci
  2025;34(9):e70251, PMID 40815276, doi 10.1002/pro.70251. 45 body paragraphs; read p 16 to 27 and Table 1. The
  authors re-curated 223 articles that BRENDA indexes and scored BRENDA's entries for them against that re-curation
  (p 16, p 17). Table 1b (t pro70251-tbl-0001): for turnover numbers 80 matched, 16 had the right enzyme and
  substrate with a different value and 23 were missing from BRENDA; for Michaelis constants 1,134 matched, 314
  differed (18 by a factor of ten, 51 by a thousand) and 9 were missing. The paper's summary figures for BRENDA are
  an accuracy of "0.67 for k cat, 0.78 for K m" (p 18). 2,489 and 1,450 entries could not be aligned at all and are
  outside those figures. Six large outliers between the two resources were checked by hand against the papers and
  were BRENDA's errors of unit or reading (p 25). Level 2 for a database's values. The comparison is the authors' own
  curation with their own matching rule, and it covers kinetic constants, not the inhibitor and activator records the
  repository's edges come from.
- Halling et al. 2018: full text of PMC6258184 through the PubMed connector, 21:19 UTC (Europe PMC's `fullTextXML`
  had answered HTTP 500). Saved `195f20c8ec3118af.json`, SHA-256
  `195f20c8ec3118af34e8be56f787d442b6e6b9d4eb8d4fc3def549c2f3464720`. Biophys Chem 2018;242:22-27, PMID 30195215,
  doi 10.1016/j.bpc.2018.08.004. Eleven recent papers from two leading journals were examined in detail and each
  lacked something needed to repeat the work; among the 100 most recent papers that SABIO-RK draws on, 45% give no
  enzyme concentration, 22% a buffer with no counter-ion, 11% no temperature, 11% no substrate concentrations and 4%
  no pH (Table 3, chars 34058 to 34400 of `articles[0].full_text`; the abstract says "in every paper we were not able
  to collect some critical information"). An audit of what the source papers report, not of a database's error rate.

## Step 11. Link et al. 2013 and Reznik et al. 2017 (area D): what they add

- Link et al. 2013: abstract only, from Europe PMC's REST service with the reader, 21:17 UTC. Saved
  `9bccb8868d6871b3.txt`, SHA-256 `9bccb8868d6871b32d6f877812465299e92c8411f9861b7ee460e9ad05d7dc21`. Nat Biotechnol
  2013;31(4):357-361, PMID 23455438, doi 10.1038/nbt.2489; no PubMed Central copy, and Europe PMC lists the
  publisher's copy as subscription only, so no further route was tried. In E. coli switched between carbon sources
  the authors "systematically tested the consequences of 126 putative allosteric interactions" on metabolite
  dynamics. How many of the 126 were supported is not in the abstract.
- Reznik et al. 2017: full text of PMC5600504 through the PubMed connector, in `d7c33eacf5716207.json`,
  `articles[2].full_text`. Cell Rep 2017;20(11):2666-2677, PMID 28903046, doi 10.1016/j.celrep.2017.08.066. Not a
  reference measurement: a network of 1,669 regulatory interactions for E. coli built from BRENDA and BioCyc, 83% of
  them inhibitory, of which 325 rest on two or more independent references (chars 6383 to 7200). The authors propose
  the reference count as a stand-in for relevance in vivo and do not test it. They also show a second attribute a
  script can compute: the inhibition constant against the metabolite's measured concentration, 332 enzyme, inhibitor
  and condition triplets (chars 21700 to 21900).

## Search 2. OpenAlex, area D, 21:17 UTC

- Eight keyword wordings in one `search_works` call: audits and error rates of BRENDA or SABIO-RK, in vitro against
  in vivo turnover numbers, allosteric regulation shown in vivo, reporting completeness, protein and metabolite
  interaction maps and their recovery of known interactions, text mining precision in BRENDA, physiological relevance
  of inhibitors and extraction of kinetic parameters by language models. 199 works matched and all titles were read.
  Taken up: steps 8 to 10. Noted and not read: Diether et al. 2019, "Systematic mapping of protein-metabolite
  interactions in central metabolism of Escherichia coli" (W2969990740); "Protein-metabolite interactomics of
  carbohydrate metabolism reveal regulation of lactate dehydrogenase" (2023, W4323812845); "Testing Biochemistry
  Revisited" (2012, W2057685234); "Characterization of maximal enzyme catalytic rates in central metabolism of
  Arabidopsis thaliana" (2020, W3042615082); and a Zenodo dataset with an arXiv manuscript, "HaldaneAudit" (2026,
  W7165534340, doi 10.5281/zenodo.20790110), which is not peer reviewed and from which nothing is concluded.
- No audit was found of the error rate of BRENDA's inhibitor and activator records as such. Second source tried for
  that: the web search of step 12.

## Search 3. Web search, area D and area A, 21:20 UTC

- Web search "BRENDA database inhibitor activator entries error rate audit accuracy manual verification enzyme
  regulation in vivo relevance": ten results, of which nine are BRENDA's own description papers and pages. One audit
  turned up, of a different part of BRENDA: Rembeza and Engqvist 2021, an experimental check of the functional
  annotation of one enzyme class (PMC8491902). Its search snippet reports that nearly 18% of all sequences in BRENDA
  are annotated to a class while sharing no similarity or domain architecture with a characterised member. Snippet
  only, not read; noted in the report as not read. No audit of the inhibitor and activator records was found. With
  search 2 that is two searches for it.
- Web search "fast-scan cyclic voltammetry dopamine identification interferents validation principal component
  regression training sets accuracy error in vivo": ten results, all on calibration by principal component
  regression: Johnson et al. 2016 (PMC5136453), Rodeberg et al. 2015 (PMC5131642), Keithley and Wightman 2011
  (PMC3182154), Keithley et al. 2010 (PMC2895304), Meunier et al. 2017 (PMC5684890), Heien et al. 2004 and Rodeberg
  et al. 2017. Taken up in steps 12 and 13.

## Search 4. OpenAlex, area A, 21:21 UTC

- Nine keyword wordings in one `search_works` call: voltammetry against microdialysis, against fluorescent sensors,
  selectivity and interferents, machine-learning discrimination of dopamine and serotonin, training sets, criteria
  for identification, slices against in vivo, microdialysis recovery and trauma and reproducibility across
  laboratories. 202 works matched; 200 titles read. Taken up: steps 12 to 14. Noted and not read: Bungay et al. 2003,
  "Microdialysis of dopamine interpreted with quantitative model incorporating probe implantation trauma"
  (W1484549127); "Evidence on extracellular dopamine level in rat striatum: implications for the validity of
  quantitative microdialysis" (2004, W1984066406); "Defining a Path Toward the Use of Fast-Scan Cyclic Voltammetry in
  Human Studies" (2021, W3212393372); "To be or not to be pink(1): contradictory findings in an animal model for
  Parkinson's disease" (2019, W2972659590); two papers that measured one compound series by both voltammetry and
  microdialysis (2018, W2899947099; 2019, W2910831592). No title reported a replication rate across laboratories or
  a count of findings carried from slices to the intact animal.
- A title search of Europe PMC for the elastic-net paper of 2016 that the sweep listed (W2465900752) returned no
  record (saved `830237311a8b40c4.txt`); it was not pursued.

## Step 12. Voltammetry: how the analyte is identified and how far calibration carries (area A)

- Read: full texts through the PubMed connector, 21:22 UTC, one response saved as `abe5e8bf4d860a51.json`, SHA-256
  `abe5e8bf4d860a51b9acd8f3e94668725424e647dda6430c49e0332e027a50b5`: Johnson, Rodeberg and Wightman 2016 (ACS Chem
  Neurosci 2016;7(3):349-359, PMID 26758246, doi 10.1021/acschemneuro.5b00302; `articles[0]`), Puthongkham et al. 2020
  (Anal Chem 2020;92(15):10485-10494, PMID 32628450, doi 10.1021/acs.analchem.0c01214; `articles[1]`) and Rodeberg et
  al. 2015 (Anal Chem 2015;87(22):11484-11491, PMID 26477708, doi 10.1021/acs.analchem.5b03222; `articles[2]`). The
  connector returned no full text for Keithley and Wightman 2011 (PMC3182154, `articles[3]`), which was not read.
  Volume and pages are those of the Europe PMC records saved as `e4b3aac2f83d52c0.txt`, `ecb5735648ba7d1c.txt`
  and `65122179946f5b47.txt`.
- Rodeberg et al. 2015 (chars 10591 to 11076 and 13540 to 14062 of `articles[2].full_text`): a calibration set built
  from other animals put the peak dopamine concentration too low for 78.4% of transients and too high for 20.3%, with
  deviations approaching 50% for some; a set built from sucrose-evoked transients underestimated 96.1% of them. This
  is an error of amount under a borrowed calibration, measured against the same animal's own calibration.
- Johnson et al. 2016: the argument, with simulations, that a calibration set from another electrode or animal
  assigns the current to the wrong component. Its abstract says the practice "leads to misassignment of the
  current-concentration relationships". No rate of wrong identification is given.
- Puthongkham et al. 2020 (chars 19940 to 22177 of `articles[1].full_text`): an image-comparison algorithm for
  adenosine events reached 99.5% precision and 95% recall over 15 experiments from three researchers, and 100% and
  93% on 52 events in slices. The standard it was scored against is an earlier algorithm plus a person's check of the
  same voltammograms (chars 8131 to 8693), so this measures agreement of an algorithm with expert reading, not
  identification against an independently known analyte.
- Next: the abstracts of the in vitro mixture tests and of the two microdialysis comparisons.

## Step 13. Voltammetry: mixtures of known composition, and microdialysis as the second method (area A): abstracts only

- Read: four PubMed records with abstracts through the PubMed connector, 21:22 UTC, saved as `f14db739827294ce.json`,
  SHA-256 `f14db739827294ce12a644ccf01660016f6039800adb9a8406e0096c7deb8501`. None has a PubMed Central copy.
- Heien, Johnson and Wightman 2004 (Anal Chem 2004;76(19):5697-5704, PMID 15456288, doi 10.1021/ac0491509): a
  calibration set of 30 voltammograms from 9 substances; solutions of one or two compounds were then predicted, with
  the result reported only as "In most cases, satisfactory predictions of the identity and concentration". The truth
  here is independent (the solution that was made up), which is what a level 1 test needs, but the abstract gives no
  count.
- Choi et al. 2022 (ACS Chem Neurosci 2022;13(15):2288-2297, PMID 35876751, doi 10.1021/acschemneuro.2c00069): in
  vitro recordings of dopamine, adrenaline, noradrenaline and serotonin at five concentrations each and in mixtures,
  on five electrodes; for mixtures a deep network's identification error was 5 to 20% lower than that of principal
  component regression. The error rates themselves are not in the abstract.
- Lu, Peters and Michael 1998 (J Neurochem 1998;70(2):584-593, PMID 9453552, doi 10.1046/j.1471-4159.1998.70020584.x):
  a carbon fibre in the tissue and one in the outlet of a microdialysis probe, same animal and stimulation; the
  abstract reports "marked differences between the results obtained with each technique" and a recovery that changes
  under uptake inhibition.
- Budygin et al. 2000 (Neurosci Lett 2000;281(1):9-12, PMID 10686403, doi 10.1016/s0304-3940(00)00813-2): after one
  uptake inhibitor both methods report a rise in dopamine; the voltammetric time course followed the behaviour more
  closely.
- Next: a comparison with an optical sensor in the same slice.

## Step 14. Salinas et al. 2023 and Rodeberg et al. 2017 (area A)

- Salinas et al. 2023: full text, `.../rest/PMC10517008/fullTextXML` with the reader, 21:22 UTC. Saved
  `c4002017de65c8e1.txt`, SHA-256 `c4002017de65c8e1db11aefde1b46863c1e3634d2e9fd3a6cfbf61f087e0607c`. Nat Commun
  2023;14:5915, PMID 37739964, doi 10.1038/s41467-023-41581-3 (record search saved `9f3df1a810211ddb.txt`). 81 body
  paragraphs; read p 2 to 13, 27, 28. Voltammetry and a genetically encoded dopamine sensor recorded at once in
  mouse striatal slices (level 3 in the sense of a second method in the same preparation, by cases and not by
  counts). They agree on the response to stimulus strength (p 5) and on the inhibition of release by a D2 agonist,
  30 nM quinpirole (p 8). They disagree on uptake inhibitors: cocaine and nomifensine raised the peak with voltammetry
  and not with the sensor (p 9, p 10), and the rise went away when the voltage waveform was changed to reduce
  adsorption to the fibre (p 13). The paper also states that voltammetry "cannot distinguish between different
  catecholamine neurotransmitters" (p 2).
- Rodeberg et al. 2017: full text, `.../rest/PMC5783156/fullTextXML` with the reader, 21:22 UTC. Saved
  `1e3eca718ec489eb.txt`, SHA-256 `1e3eca718ec489ebab36ca3a07ff059a90eec5c5cdf7dbf52acfff20a02a55e6`. ACS Chem
  Neurosci 2017;8(2):221-234, PMID 28127962, doi 10.1021/acschemneuro.6b00393 (record search saved
  `808812780e9a2ac8.txt`). A review; read p 2 and p 53 only. It gives the field's rule for identification as criteria
  (electrochemical, anatomical, pharmacological and independent verification, p 2) and says selectivity is a greater
  concern outside striatal dopamine (p 53). Criteria, not a measured rate.

## Search 5. Consensus, areas A and B, 21:23 UTC

- Two searches with the Consensus connector, 20 results each, responses saved as `1d754b22c9e44b38.consensus.json`
  and `1928256e9e764685.consensus.json` (named by the first 16 characters of their SHA-256).
- Area A, on agreement between slices and the intact animal and on reproducibility across laboratories: 20 papers,
  all single studies of release in one preparation or methods papers. None reports a concordance or replication
  rate. With search 4 this is the second source for that absence.
- Area B, on how often findings in heterologous cells are confirmed in native tissue: taken up in steps 15 to 18:
  Hauser et al. 2022, Xu et al. 2024, Gomes et al. 2016, Merz et al. 2025. Noted and not read: Avet et al. 2022
  (doi 10.7554/elife.74101), Masuho et al. 2023 (doi 10.1016/j.celrep.2023.113173), Vischer, Castro and Pin 2015
  (doi 10.1124/mol.115.099440) and a 2024 paper on a biosensor for endogenous receptors (doi
  10.1016/j.cell.2024.01.028).
- Text addressed to an assistant: each Consensus response ends by telling the assistant how to format citations and
  to end its reply with a link to the same search on Consensus's site with a fixed anchor text. Reported here and to
  the owner; not acted on.

## Step 15. Hauser et al. 2022 and Inoue et al. 2019, G protein coupling measured in heterologous cells (area B)

- Hauser et al. 2022: full text, `.../rest/PMC9005189/fullTextXML` with the reader, 21:26 UTC. Saved
  `23e4e27e5b08d6da.txt`, SHA-256 `23e4e27e5b08d6daefc69f2d06273c394111946785acd6a4c005c4f1135b85cd`. eLife
  2022;11:e74107, PMID 35302494, doi 10.7554/eLife.74107 (record search saved `5db69ffb6aa1207b.txt`). 52 body
  paragraphs; read p 3 to 25. Three sources of receptor to G protein coupling are compared: the Guide to
  Pharmacology's annotations from the literature and two large screens in transfected cells by different
  laboratories and different sensors. Together they cover 265 of 398 non-olfactory receptors, 70 of them in all
  three (p 4). On those 70, the three agree on 49% of family-level couplings and non-couplings on average (Gs 55%,
  Gi/o 64%, Gq/11 50%, G12/13 25%); the two screens alone agree on 70%, and on 68% of individual G protein data
  points, from 53% for G15 to 81% for GoA (p 10). 38 receptors have couplings to 101 G proteins that both screens
  find and the literature annotation lacks (p 15). Level 4: agreement of two laboratories' screens, both in
  heterologous cells. The authors say why they score agreement and not truth: "large-scale information about what G
  proteins and GPCRs couple physiologically is not available" (p 9).
- Inoue et al. 2019: full text of the author manuscript, PMC6773469, through the PubMed connector, 21:29 UTC (Europe PMC
  marks it not open access). Response saved as `ccebea56379f44d2.json`, SHA-256
  `ccebea56379f44d22e3160a63c80c98007769ec6af79f91d1ff56c34e73c0ab6`, `articles[1].full_text`. Cell
  2019;177(7):1933-1947.e25 (record search saved `39b39fffc6e9148c.txt`), PMID 31160049, doi 10.1016/j.cell.2019.04.044.
  148 receptors profiled with chimeric G proteins in HEK293 cells (chars 14543). Against the Guide to Pharmacology's
  couplings the screen gives an area under the ROC curve of 0.78 (chars 14906 to 15400) and "more than 88% of reported
  couplings reproduced for three classes" (chars 16454), the Gs class agreeing less well. 160 of the 292 couplings
  detected were not in the literature annotation (chars 18408); eight of the new G12/13 couplings were retested with the
  cell's own G proteins and all eight held (chars 18937). The paper notes that the literature annotation has no negative
  couplings (chars 2053). Level 1 in form (a detection rate on a positive reference set), with the reference set drawn
  from a literature that itself rests largely on transfected cells, and with no negative set.

## Step 16. Heterologous cells against neurons, case by case (area B): Xu et al. 2024, Merz et al. 2025

- Xu et al. 2024: full text, `.../rest/PMC10914727/fullTextXML` with the reader, 21:26 UTC. Saved
  `8e575dba6bdefadf.txt`, SHA-256 `8e575dba6bdefadff6135b2eae60dc8719d1cd4d786cae32d2d8d340277183a8`. Nat Commun
  2024;15:1990, PMID 38443355, doi
  10.1038/s41467-024-46177-z (record search saved `66c4657b0c966efb.txt`). 54 body paragraphs; read p 5 to 13. Three
  receptors native to cerebellar granule neurons (GABA-B, alpha-2 adrenergic, CB1) measured with the same sensors in
  neurons and in HEK293 cells at matched receptor level. Coupling to the Gi/o family holds in both; the profile
  across Gi/o subtypes and the agonist potencies differ, and for CB1 the balance of Gi1 against GoA differs in
  neurons and not in HEK293 cells (p 5). Level 3 by cases, three receptors, no rate.
- Merz et al. 2025: abstract and section headings only, from `.../rest/PMC12086361/fullTextXML` with the reader, 21:27
  UTC. Saved `c90ea4fe2e2172f2.txt`, SHA-256 `c90ea4fe2e2172f24964f7f80481784b42096dadc6a7574d15c9cf44c419b919`.
  Pharmacol Res Perspect 2025;13(3):e70123, PMID 40384150, doi 10.1002/prp2.70123 (record search saved
  `bc9acc04ef5e34f5.txt`). For the M4 muscarinic receptor in HEK-293 cells most agonists lowered cyclic AMP at low
  concentration and raised it at high concentration, and "A less prominent coupling via Gs was observed when receptor
  density" was reduced; in rat neurons most compounds inhibited activity. One receptor: a coupling that depends on how
  much receptor the cell is made to express.

## Step 17. Gomes et al. 2016, receptor heteromers from heterologous cells to native tissue (area B)

- Read: full text of the author manuscript, PMC5147582, through the PubMed connector, 21:29 UTC, in
  `ccebea56379f44d2.json`, `articles[0].full_text`. Annu Rev Pharmacol Toxicol 2016;56:403-425, PMID
  26514203, doi 10.1146/annurev-pharmtox-011613-135952 (record search saved
  `6965fc170225af62.txt`). A review; peer review of Annual Reviews chapters is by invitation and editorial review,
  and the pages read do not state it, so under the rule on undetermined review this source is not cited alone.
- Shows (level 3, a review's tally): three criteria for a heteromer in native tissue (colocalisation and physical
  interaction; properties distinct from either receptor, seen in wild-type tissue and lost in a knockout; loss of
  those properties when the heteromer is disrupted; chars 2700 to 4300). Table 1 (chars 51014 to 52400) lists 51
  heteromers, 25 in the central nervous system and 26 outside it, with the criteria each meets. By the session's
  count of that table five meet all three: delta-mu opioid, A2A-D2, D1-D2 (marked as contradicted by another
  report), alpha-1A/B adrenergic with CXCR4 and MT1-MT2. The text's own summary is that "only a handful of family A
  GPCR heteromers potentially fulfill the three criteria" (chars 36315). The 51 are the review's examples of
  heteromers that meet at least one criterion, so the denominator is not every heteromer reported in transfected
  cells; that longer list is in supplemental tables that were not read.

## Step 18. Replication across laboratories for findings in cells (area B, level 4): Errington et al. 2021, Kramer et al. 2020

- Errington et al. 2021: full text, `.../rest/PMC8651293/fullTextXML` with the reader, 21:26 UTC. Saved
  `4382eeae6b37d71c.txt`, SHA-256 `4382eeae6b37d71c57bea203f98658bdc25d953f9a73500ed126ea3051ba1696`. eLife
  2021;10:e71601, PMID 34874005, doi 10.7554/eLife.71601 (record search saved `58026b23bbca97ac.txt`). 94 body
  paragraphs; read the abstract, p 52 to 56 and Tables 1, 2 and 4. 50 experiments from 23 high-impact cancer biology
  papers were repeated, 158 effects (abstract). For original positive effects with numerical results the replication
  had the same direction in 80 of 101 and the same direction with statistical significance in 42 of 97 (t table1).
  Split by kind of experiment (t table4): non-animal experiments 63 of 74 same direction and 39 of 72 with
  significance; animal experiments 17 of 27 and 3 of 25. The abstract adds that "the median effect size in the
  replications was 85% smaller". Cancer biology, not receptor pharmacology; the non-animal experiments are cell
  work of many kinds, not specifically transfected cells.
- Kramer et al. 2020: full text, `.../rest/PMC7101356/fullTextXML` with the reader, 21:27 UTC. Saved
  `d41b6eb2315c381a.txt`, SHA-256 `d41b6eb2315c381a5858f68c052a56f2a9a1ad41c1da840757d650a7c12b69db`. Sci Rep
  2020;10:5627, PMID 32221320, doi
  10.1038/s41598-020-62344-w (record search saved `463ff086bfde8533.txt`). Read the abstract and p 4 to 33. Twelve
  blinded compounds, four human cardiac currents in recombinant cells, five automated patch clamp platforms, 17
  sites. The spread of the half-maximal blocking concentration between the 25th and 75th percentile of sites was, for
  example, "10.4-fold for dofetilide block of hERG current" and 4-fold for mexiletine on the sodium current
  (abstract). The publisher correction (PMC7360759, saved `4fb448cc5ddd6a37.txt`, SHA-256
  `4fb448cc5ddd6a37181a615eb5d0feabcb484452f25fc0c0515313dbefa78346`) changes one affiliation and no result. Level 4
  for a potency measured in heterologous cells: a spread, not a rate of confirmation.
- Next: one search for a pharmacological effect in recombinant cells scored against an outcome in people.

## Step 19. Kramer et al. 2013, block of recombinant channels scored against arrhythmia in people (area B)

- Read: full text, `.../rest/PMC3696896/fullTextXML` with the reader, 21:30 UTC. Saved `b3243dfa633e4b38.txt`,
  SHA-256 `b3243dfa633e4b38d3561d9267cffb092a09fc5ea895edcdc05b25cf74140e90`. Sci Rep 2013;3:2100, PMID 23812503,
  doi 10.1038/srep02100 (record search saved `8e268d580470e575.txt`). 61 body paragraphs; read the abstract and
  p 3 to 21.
- Shows (level 1, for one kind of pharmacological effect): 32 compounds that cause torsade de pointes in people and 23
  that do not; block of three human cardiac channels expressed in cell lines measured by automated patch clamp
  (abstract). With the hERG channel alone, 14 of the 55 are put in the wrong class, 8 non-torsadogenic compounds
  called positive and 6 torsadogenic ones missed (p 21); at a sensitivity of 96.9% the false-positive rate is 56.5%,
  against 17.4% for the best model that also uses the calcium channel (p 19). The abstract's own figure for the
  field is that the hERG assay is used "despite a discordance of about 30%".
- Limits: the reference classes are a clinical outcome that also depends on exposure, so the test is of a prediction
  from the cell assay and not of whether the block occurs in heart tissue; one channel family; the classes were
  assigned from the literature and labels.
- Second record found by the same search and not read: Gintant 2011, an evaluation of the hERG assay against
  clinical QT prolongation (PMID 20807552, no PubMed Central copy; search saved `c84678779c882be0.txt`).

## Search 6. OpenAlex, area B, 21:31 UTC

- Eight keyword wordings in one `search_works` call: heterologous against native or primary cells for receptor
  coupling and pharmacology, overexpression as a source of false interactions, oocytes against mammalian cells,
  reproducibility of published preclinical data, systematic comparisons of recombinant and native receptors,
  receptor density and coupling promiscuity, affinity purification of overexpressed against endogenous proteins and
  recombinant channel assays scored against clinical outcomes. 2,016 works matched; the first 200 titles were read.
  They are single-receptor comparisons of a recombinant and a native preparation, methods papers and commentary on
  reproducibility. Noted and not read: "Loss of biased signaling at a G protein-coupled receptor in overexpressed
  systems" (2023, W4360816362); "Coupling efficiencies of human alpha 1-adrenergic receptor subtypes: titration of
  receptor density and responsiveness with inducible and repressible expression vectors" (1996, W2341160683);
  "Endogenous subunits can cause ambiguities in the pharmacology of exogenous gamma-aminobutyric acidA receptors
  expressed in human embryonic kidney 293 cells" (1996, W2467474074); "Accurate Protein Complex Retrieval by Affinity
  Enrichment Mass Spectrometry (AE-MS) Rather than Affinity Purification Mass Spectrometry (AP-MS)" (2014,
  W2068862934); "Are preclinical research findings replicable: An empirical analysis based on EpoR studies in cancer"
  (2014, W2597960393); "Most published preclinical findings do not replicate: a synthesis of direct, indirect and
  theoretical evidence" (2026, W7250367668).
- No title reports how often a coupling, an interaction or an effect found in transfected cells was later confirmed
  in native tissue as a rate over a defined sample. With search 5 that is two sources for the absence.

## Step 20. The session's arithmetic, 21:32 UTC

- One run of the Science plugin's compute tool, `run_xkkqqybx8d6tp8zbsjdjy3a9bq`, from the counts logged above; Wilson
  95% intervals. Bachman's Table 2: REACH 57/119 = 0.479 (0.391 to 0.568), 26/41 = 0.634, 25/36 = 0.694, 20/24 = 0.833;
  Sparser 9/25 = 0.360 (0.202 to 0.555), 13/25 = 0.520, 9/13 = 0.692, 11/12 = 0.917; RLIMS-P 87/109 = 0.798. Hackett:
  10/20 = 0.500 (0.299 to 0.701), 35/729 = 0.048 (0.035 to 0.066), 57/729 = 0.078 (0.061 to 0.100), 0.50 over 0.24 =
  2.08. Cusanovich: 100 - 88.9 = 11.1. Kang: 25/97 = 0.258, 6/43 = 0.140, 6/45 = 0.133, 3/88 = 0.034. Gruber:
  1,381/1,580 = 0.874. Wei: turnover numbers 16/96 = 0.167 (0.105 to 0.254) differ and 80/96 = 0.833 agree; Michaelis
  constants 314/1,448 = 0.217 (0.196 to 0.239) differ; not aligned at all 2,489 of 2,608 = 0.954 and 1,450 of 2,907 =
  0.499. Errington: 39/72 = 0.542 (0.427 to 0.652), 3/25 = 0.120 (0.042 to 0.300), 42/97 = 0.433. Kramer 2013:
  sensitivity 26/32 = 0.812, specificity 15/23 = 0.652, 41/55 = 0.745 correct, likelihood ratios 2.34 and 0.29. Gomes:
  5/51 = 0.098 (0.043 to 0.210). Inoue: 160/292 = 0.548. Hauser: 265/398 = 0.666.
- Not computed there: 0.84 over 0.08 = 10.5, the ratio of Hackett's two coefficients on the log-odds scale, which is the
  session's division by hand.

## Step 21. Every cited DOI resolved at Crossref, 21:33 UTC

- The lit-review skill's `verify_dois`, run `run_rqdjr4mmkeybffpdwvah39v44b`: 33 DOIs (the 31 works, the corrigendum to
  Garcia-Alonso et al. 2019 and the publisher correction to Kramer et al. 2020). All 33 resolve to the work named (first
  authors, year and journal compared with the saved records); none is marked retracted; Crossref lists one notice, the
  publisher correction 10.1038/s41598-020-68819-0 on Kramer et al. 2020, which was read at step 18 and changes an
  affiliation. Crossref's record of Garcia-Alonso et al. 2019 lists no notice although Europe PMC lists the corrigendum
  (10.1101/gr.275408.121); the corrigendum was not read on a permitted route (step 2).

## Step 22. Which of the works `docs/references.bib` already holds, 21:36 UTC

- By DOI and PubMed id against the file at `b6dc7d5` (1,875 entries): six of the 31 have an entry,
  `ref14_mullerdott2023`, `ref29_garciaalonso2019dorothea`, `bachman2023automated`, `kramer2020crosssite`,
  `hauser2022common` and `inoue2019illuminating`. The note of `kramer2020crosssite` says abstract only; the full text
  and the correction were read here. Hauser et al. 2022 and Inoue et al. 2019 were read on 6 December 2026 for decision
  9.80 (`docs/records/2026-12/primary_coupling_definition_2026-12-06.md`), from the same Europe PMC file for the first
  (its saved name there has the same 16 characters). The other 25 works need entries; the report lists them under "Owed
  on Opus".
- `configs/g_protein_cyclase_edge_evidence.csv` (65 rows) states in its `note` column the system each edge's sources
  tested in, as free text: native tissue and a knockout, purified and reconstituted protein, transfected cells. It is
  the one table found in the repository that already carries the attribute area B needs.

## Step 23. The report's statements reread against the saved copies, 21:38 to 21:47 UTC

- Before filing, each statement of the report was reread at its cited place. Corrected in the report: Gruber's follow-up
  is twelve listed regulations of which the screen missed ten, two of the ten weak by the second method and eight
  unconfirmed (p 17), not two and eight of twelve; Kang's limit is at most 15% of the factors assayed (p 49), not fewer
  than 15%, and the paper gives 42 factors with knockdown data at p 24 and 43 at p 26; CollecTRI's sentence is about
  every ChEA3 library but the ARCHS4 one (p 36), the three ChIP-seq libraries being named at p 12; Rodeberg 2015's 78.4%
  and 20.3% are at chars 13540 to 14062 and the 96.1% at chars 10591 to 11076; Kramer 2013's 32 and 23 compounds are at
  p 3 and its fourteen misclassified at p 21; Bachman's definition of a correct statement is at p 147 and the systematic
  errors at p 56.
- Added from the reread: Hackett et al. give 24% both for the other regulators BRENDA lists and for all other
  metabolites tested (chars 10765 to 11400), so a listing outside the reference set was worth no more than being a
  measured metabolite in that test; the prior's attributes are the number of reports in yeast, the number in other
  species and the base-2 logarithm of the number of regulators tested for the reaction, with fitted coefficients 0.84,
  0.08 and -0.91 (chars 70780 to 72300; the connector's text prints "0:84" and "0:08").
- A list of 75 cited places with 182 expected patterns, and a script that looks for each pattern at its place in the
  saved copy, were written for the check that runs on Opus. They are kept with the pass's helper outside the repository,
  because the saved copies they read are out of git. The session's own run of the list, to debug it, ended with every
  pattern found.

## Step 24. `main` moved during the pass, 21:45 UTC

- `origin/main` went from `b6dc7d5` to `5a6b8f6` while the pass ran (seven commits). The working tree was brought up by
  a fast-forward. `CLAUDE.md`, row 9.204 and `configs/edge_prior_tiers.csv` are unchanged (the first by its SHA-256);
  rows 9.167 and 9.191 were corrected. Three rows of `docs/curated_presynaptic_receptors.csv` were corrected (HTR1A
  somatodendritic and the two HRH3 rows), so the tally of step 0 was run again at `5a6b8f6`, in the compute tool (run
  `run_7kr8y4h0dse15ttqrsxe5zmr4c`, the same patterns): 88 rows, 42 distinct PubMed ids; rodent 79, human 6, both 3; 22
  quotes name a method or preparation word and 66 name none; radiolabelled release or superfusion 15, microdialysis 3,
  firing 3, slices 2, postsynaptic currents 2, a knockout 2; voltammetry, amperometry, synaptosomes and transfected
  cells 0. Against step 0: two more papers, two rows moved from "both" to rodent, firing 4 to 3.
- `docs/status.md` at `5a6b8f6` (stamped `af06388c-dirty`) lists 9.204 as open, and `configs/decision_status.json`
  classes it "session".

## Step 25. Mapping and filing, 21:50 UTC

- The mapping is the report's section 6: one line for each of the ten rows of `configs/edge_prior_tiers.csv` and one for
  each group of the curated presynaptic rows, with the attribute an edge record would need. Nothing was built.
- Filing: both files registered in `configs/documentation_registry.json`; one sentence added to row 9.204 and the row's
  class confirmed with `experiments/check_decision_status.py --stamp 9.204`. The locator check and the commit messages
  were handed to a pass on Opus, as "Models" asks; what it found is in the report's section 8.

## Step 26. The review status of Gomes et al. 2016 and a second source for its claim, 22:01 to 22:06 UTC

- The rule on a source whose peer review cannot be determined asks for a check of the publisher's description. A web
  search at 22:01 UTC (query: Annual Reviews peer review process invited articles reviewed Editorial Committee) returned
  `https://www.annualreviews.org/page/authors/editorial-policies`. The text of that page as the search gives it says
  each manuscript is "reviewed by one or more Members of the Editorial Committee" and, where more expertise is needed,
  by a further reviewer. A second result, the publisher's page for unsolicited authors, says the articles are invited
  and that no outside reviewers are used. The two do not quite agree and neither is dated.
- The reader was then sent to the first page for a saved copy and was refused: HTTP 403, 22:02:25 UTC. Not read around,
  so no saved copy exists. The description is held only as a search result's text, and it is today's and not 2016's. The
  sentence in step 17 on how Annual Reviews chapters are reviewed was written from memory; this entry replaces it.
- The work is therefore treated under the rule for undetermined review and not cited alone. A second source for its
  claim was sought on Europe PMC (two searches at 22:04 UTC, saved `41b231eaf797f257.txt` and `b6900b007903d786.txt`;
  the second returned only Gomes et al. itself). Read: the Europe PMC record and abstract of Pin et al. 2007, the IUPHAR
  committee's recommendations on receptor heteromultimers (Pharmacol Rev 2007;59(1):5-13, PMID 17329545, doi
  10.1124/pr.59.1.5; saved `dfbd2e6c45456ee1.txt`, SHA-256
  `dfbd2e6c45456ee1e9c8ca638f3c17ca855f8a6422f2c66ce89ff29921061082`; no PubMed Central copy, so abstract only). The
  abstract says the properties specific to heteromers had in most cases been seen only in heterologous expression
  systems, with "a few reports" consistent with such complexes in native tissue. That is the claim of Gomes et al. in
  words, nine years earlier and from a journal of known peer review. It gives no count.
- Its DOI resolves at Crossref to the work named, with no retraction and no notice (run
  `run_ychxz27d9s5j81chcctq4neg8b`, 22:05 UTC). `docs/references.bib` holds no entry for it. The report now counts 32
  works, with 9 of them read as abstracts and 26 owed an entry.

## Step 27. The check on Opus, 21:58 to 22:09 UTC, and what was corrected after it

- A pass on Opus, started by the session with a written brief, checked the report and this log against the saved copies
  and wrote the two commit messages. Its report and its own progress log are kept outside the repository with the pass's
  helper. What it covered: the list of step 23, 182 of 182 patterns found; every located number of the report's sections
  2 to 6, read at its place; 23 quoted phrases, each word for word, the longest 13 words and no source quoted twice; the
  citation fields of the 31 works then listed, with no difference from the saved records; every figure of step 20
  recomputed (runs `run_pw74xxn5xkaejvtk92edxvbmqf` and `run_8xp5b1f3apsy53786mvahf7adv`); Gomes et al.'s Table 1
  recounted by script, 5 of 51; and the repository facts the report states.
- Found and corrected in the report: section 1 called Errington et al.'s effects experiments; the upper bound for one
  Sparser mention was given as 0.56 and is 0.55 (0.5548); Puthongkham's range now starts at the sentence that names the
  15 experiments (the start was set again after the second round, below); Halling's sample of 100 is in the text at char
  4957 and not in Table 3; Cusanovich's 10 kb is at p 13; and two phrases of the session's own stood in quotation marks
  in section 3.5. Two wordings the pass listed as seen and not judged were changed as well: the report said both methods
  reported a rise in Budygin et al., whose abstract says both report changes, and it called Errington's non-animal
  experiments cell experiments.
- Found about this log: step 0 does not say that the tally's patterns ignore case. They do, except the one for cell
  lines, which is case-sensitive so that it does not match inside "cholinergic"; applied case-sensitively throughout the
  totals would be 20 and 68. Step 7's character ranges for Hackett et al. are narrower than the report's, which are the
  ones that were checked (step 23).
- Found about the helper file of citation fields, which is outside the repository: it lacked Halling 2018 and Rodeberg
  2015 and held a domain id in place of the journal name for six entries. The report's fields were checked against the
  saved records instead and agree. Halling et al.'s journal, volume and pages were in no saved record, so the Europe PMC
  record was read at 22:13:12 UTC (saved `846acafc9b0d2452.txt`, SHA-256
  `846acafc9b0d2452e70ebabd3ac147b85d7260a5d59e628a98fa928aa94f452d`): Biophys Chem 2018;242:22-27, as cited.

## Step 28. The second round of the check on Opus, 22:15 to 22:18 UTC

- The corrections of step 27, the added locators, the row for Pin et al. 2007 and the saved record for Halling et al.
  were put to the same pass again. It found the extended list clean (198 of 198 patterns at 81 places), every corrected
  place right but one, the Pin row equal to its saved record, the counts right (32 rows, 23 held as full text and 9 not;
  26 works owed an entry, none of them in `docs/references.bib`) and 24 quoted phrases word for word, one to a source
  and the longest of 13 words. The phrase quoted from the Annual Reviews page and the owner's words are not on disk and
  were not checked.
- The one miss was the pass's own from its first round: the sentence that names Puthongkham's 15 experiments begins at
  char 19459, not 19523. The report's range now starts at 19459, and the list was run again with that sentence as a
  pattern: 198 of 198.
- It also found a serial comma in step 26, now corrected. It noted that the case-sensitive use of the cell-line pattern
  is the session's statement and cannot be seen on disk (the pattern matches nothing either way, so no count moves), and
  that the two late searches the report's header counts are the two Europe PMC record searches of step 26, the web
  search of that step being about the review status.
