# Reference measurements for the derived edge prior: the four areas the first pass left open (29 December 2026)

**What this is.** The search that `derived_edge_prior_objections_2026-12-29.md` left open in its section 2.2 ("What this
way does not cover") and in the second point of its section 7, for decision 9.204 of `docs/open_decisions.md`. That
record found reference measurements for binary protein interaction assays only. This one looks for them in the four
areas it named: fast-scan cyclic voltammetry (area A), transfected or heterologous cells (area B), transcription factor
to target gene edges (area C) and enzyme regulation by small molecules as BRENDA records it in vitro (area D). It then
says, for each row of `configs/edge_prior_tiers.csv` and for the rows of `docs/curated_presynaptic_receptors.csv`, which
measurement would apply and which attribute an edge record would need to carry. It is a session's reading, not a ruling.
The tier table, the gates and the code are unchanged, and nothing here is built.

**What counts.** A reference measurement is a published study that tested a method against items whose truth was
established independently and that reports counts. In order of preference: (1) the detection rate on a positive
reference set and on a negative or random set; (2) precision by retest of a sample of the method's positives with an
orthogonal method; (3) concordance, the fraction of findings in one preparation confirmed in a more physiological one;
(4) the replication rate across independent laboratories. A measurement is reported at the level it reaches and is not
presented as a higher one.

**How it was done.** In the session on Fable 5.2, on 29 December 2026, begun at commit `b6dc7d5` and finished on
`5a6b8f6`, to which `main` had moved meanwhile (seven commits, none of them touching row 9.204, the tier table or
`CLAUDE.md`; three rows of the curated presynaptic table were corrected, and section 6.2 counts the table as it is at
`5a6b8f6`). Thirty-two published works were read, 23 from the full text and 9 from the abstract alone (for one of the
nine the full text was fetched and only its abstract and headings were read), found by six logged searches and two late
ones for a second source. The working log is `derived_edge_prior_reference_measurements_2026-12-29.progress.md` beside
this file. It holds each search, each refusal and, for each source, the address, the saved copy and the SHA-256. The
sources the earlier record read (its section 9) were not read again. The app's Advanced Research task was not used: it
cannot keep the progress log or the reader's limits, and the session could not determine which model it runs on. Asked
during the pass, the owner left the choice to the session: "if you think it's the better model for the purpose, use it".

**No measurement in this record is taken on a graph.** The one count of the session's own is a tally over the supporting
quotes of the curated presynaptic table at `5a6b8f6` (section 6.2), and it is labelled as such.

**How a measurement is cited here.** Each number is given in the session's words with a locator into the saved copy (the
log states the locator rule), and with at most one quoted phrase of fewer than 15 words per source. The brief asked for
the sentences word for word; section 8 says why that was not done and what stands in its place.

## 1. The short answer

| Area | A usable measurement? | Level reached | The counts | The strongest objection |
| --- | --- | --- | --- | --- |
| A. Fast-scan cyclic voltammetry | No true reference set, after two sources | 3, by cases | One comparison with an optical sensor in the same slices: agreement on a D2 agonist's inhibition of release, disagreement on uptake inhibitors. A borrowed calibration put 78.4% of dopamine peaks too low. | Nothing measures how often "this receptor changes release" is right when voltammetry says so. Identity of the analyte is settled by criteria, and catecholamines are not told apart. |
| B. Transfected or heterologous cells | No true reference set, after two sources | 4, and 1 in form for one channel | Two coupling screens in transfected cells agree on 70% of couplings; over 88% of literature couplings are reproduced in three of four G protein families; 5 of 51 listed receptor heteromers meet all three criteria in native tissue; 39 of 72 non-animal effects replicated against 3 of 25 animal ones. | The reference sets are the literature, which is itself mostly transfected cells, and they hold no negatives. The authors of the coupling map say no physiological reference exists. |
| C. Transcription factor to target | Yes for binding-only evidence and for text mining; not per row of the tier table | 3 and 2 | Of genes bound by a factor, a median of 11.1% respond to its knockdown in one human line, 18% in yeast and under 0.5% in a second human line. About half of text-mined candidate sentences state a true regulation. The regulon benchmarks give 0.73 and an ordering, per regulon. | The two benchmark papers the earlier record named score a factor's whole regulon, so they give no probability for an edge and do not separate the curated from the text-mined part of CollecTRI. |
| D. BRENDA's in vitro regulation | Yes, in bacteria and yeast | 2 and 3 | A standard assay found 28% of BRENDA's and 40% of EcoCyc's listed regulations of 20 enzymes. Of 729 BRENDA candidates for 56 yeast reactions, 35 were the best-supported regulation in vivo and 22 more were supported; 10 of 20 known physiological regulators were recovered. | E. coli and yeast central metabolism, not human tissue. "Not found" is not "false": the in vivo test recovered only half of the regulators already known to be physiological. |

Five things follow for decision 9.204. They are the session's reading.

1. **No measurement at level 1 exists for any row of the tier table as the rows are defined today.** Every number found
   attaches to an attribute the edge records do not carry: the kind of evidence (binding, perturbation, retested in a
   standard assay), the reader and its mention count, the organism of the record.
2. **Area D has the measurements nearest to the owner's design, and one published instance of the design itself.**
   Hackett et al. 2016 fitted a prior over BRENDA's regulators as a logistic function of three attributes of the record,
   on a reference set of 20 physiological regulators (section 3.2).
3. **Every published rate found for BRENDA's in vitro regulation lies below the 0.6 the tier table gives it**: between
   about 0.05 and 0.3, depending on what "present" is taken to mean (section 3.5). This is reported, not acted on.
4. **For areas A and B the absence is itself stated in the literature.** The voltammetry field identifies an analyte by
   criteria and not by a measured error rate, and the authors who merged the coupling screens write that no large set of
   physiological couplings exists to score against.
5. **The owner's two examples are not in the curated table's quotes.** No supporting quote of
   `docs/curated_presynaptic_receptors.csv` names voltammetry or a transfected cell; the method named most often is
   release of a radiolabelled transmitter under superfusion, which this pass was not asked to search (section 6.2).

## 2. Area C: transcription factor to target gene edges

### 2.1 The two benchmark papers score regulons, not edges

Both papers the earlier record named were read. Both ask one question: given a factor's set of targets, does the set's
collective expression change pick out the experiment in which that factor was perturbed?

- **CollecTRI** (Müller-Dott et al. 2023). 388 knockdown and knockout experiments on 234 factors, taken from 907 after
  requiring that the perturbed factor's own expression fell; CollecTRI covers 171 of the factors (p 14, t tbl1). The
  perturbed factor is ranked against unperturbed ones in balanced draws, and the regulons reach "median AUROC and AUPRC
  values of 0.73 and 0.77" (p 36). Every ChEA3 library but one, its three ChIP-seq libraries among them, did no better
  than CollecTRI with its targets shuffled; the exception is a co-expression library (p 12, p 36).
- **DoRothEA** (Garcia-Alonso et al. 2019). Three benchmarks on 222 factors (p 10). The text reports an order and no
  numbers. Curated resources come first, ChIP-seq second and motif and expression-inferred regulons last (p 13).
  Interactions held by two or more curated resources do best of all (p 19). Confidence levels A and B do better than E
  (p 26). The areas under the curves are in figures and were not read off them.

What they do not give: a rate per edge, per supporting resource or per evidence type. A regulon can identify its factor
with many wrong edges in it. CollecTRI's text-mined and curated parts are not scored apart, and edges without a PubMed
id were removed before the regulons were built (p 7, p 29), so nothing is said about the repository's
`transcription,unreferenced` kind. DoRothEA's authors name the limit themselves: no experiment measures the activity of
hundreds of factors directly, and an unperturbed factor used as a negative can still be affected (p 29).

### 2.2 The fraction of bound genes that respond: two sources that disagree on the number

This is the level 3 measurement the brief asked for, binding confirmed by the response to perturbation.

| Source | System | Factors | Bound genes that respond | Responding genes that are bound |
| --- | --- | --- | --- | --- |
| Cusanovich et al. 2014 | human lymphoblastoid line, siRNA, arrays, binding within 10 kb (p 6, p 7, p 13) | 29 with their own binding map | median 11.1% (the complement of 88.9%; range of non-response 46.4% to 99.1%); 9.5% under a second site-to-gene rule (p 15, p 32) | median 32.3%, mean enrichment 1.08 (p 15) |
| Kang et al. 2020, yeast | ChIP-chip against deletion strains | 97 | median 18%; 25 factors with none; 17 above 50% (p 8) | median 1% (p 10) |
| Kang et al. 2020, human | K562: ChIP-seq against knockdown and against CRISPR interference or knockout | 42 and 45 (p 24; p 26 counts 43 and 45) | median under 0.5% (p 26) | not given |

The human numbers differ by a factor of more than twenty between two cell lines, two perturbation methods and two
thresholds. Kang et al. also show that the overlap is not a clean positive set: where most bound genes do not respond
and most responding genes are not bound, some indirect targets carry a non-functional site by chance (p 10, p 48). By
their criterion at most 15% of the factors assayed, in yeast and in human cells alike, have a usable overlap at all (p
49): 6 of 43 and 6 of 45 in the first human line and 3 of 88 in a second, HEK293 (p 26, p 28). They report, from a paper
not read here, that the first yeast estimate was about 3% to 5% (p 6).

### 2.3 The text-mined layers

- **ExTRI**, the text-mined layer of CollecTRI (Vazquez et al. 2022, abstract only): validation found that about half of
  more than 100,000 candidate sentences state a true regulation; 53,000 were kept as high confidence, with a
  cross-validated F1 near 75%. The publisher refused the reader and the paper has no PubMed Central copy, so the sample
  sizes and the precision of the high-confidence set were not read (section 8).
- **INDRA's readers**, behind the repository's `signalling,text_mined_only` kind (Bachman et al. 2023). Two of the
  authors judged 1,800 statements, mention by mention (p 52, p 149). Correct of curated, from Table 2: REACH 57 of 119
  at one mention, 26 of 41 at two, 25 of 36 at three and 20 of 24 at ten; Sparser 9 of 25, 13 of 25, 9 of 13 and 11 of
  12. The session's arithmetic: 0.48 (95% interval 0.39 to 0.57) for one REACH mention and 0.36 (0.20 to 0.55) for one
  Sparser mention, rising to 0.83 and 0.92 at ten. "Correct" there means that the sentence says it, not that the
  mechanism is true (p 147), and a statement with ten mentions can be wrong ten times for one systematic reason (p 56).

### 2.4 The strongest objection to using these

The number that exists (bound genes that respond) is for an evidence type, binding without perturbation, and the edge
records do not say which of an edge's PubMed ids rest on binding alone. Applied to every curated transcription edge it
would be wrong in the other direction, since curated resources also hold reporter and perturbation evidence. And the
number itself is not stable: 0.5% to 18%.

## 3. Area D: enzyme regulation by small molecules as BRENDA records it

### 3.1 Retest of listed regulations in one standard assay (level 2)

Gruber et al. 2025 measured 79 metabolites against 20 purified enzymes of E. coli central metabolism, 1,381 reliable
combinations of 1,580 (p 5, p 10). The set held 57 regulations that EcoCyc or BRENDA already list (p 11). At a
false-positive rate under 5% the screen found 40% of EcoCyc's and 28% of BRENDA's (p 11); in the authors' summary "69%
including BRENDA could not be recovered" (p 13). All ten of the screen's hits that were retested by a second method held
(p 15). Of twelve listed regulations of four enzymes, the screen missed ten; the second method found weak effects for
two of the ten and nothing for the other eight (p 17). The authors trace the eight to the original assays: conflicting
reports, an effect of 15% and effects seen only without the metal cofactor (p 18). More generally they point to
conditions chosen to maximise activity, with one activation that is strong at low pH and weak at the cell's (p 19).

### 3.2 Support in vivo (level 3), and a published prior of the owner's form

Hackett et al. 2016 measured fluxes, enzymes and metabolites of yeast in 25 steady-state conditions (chars 3495) and
asked, reaction by reaction, whether adding a candidate regulator improves the fit.

- A reference set: 20 regulators the literature holds to be physiological, on 16 reactions. Testing every measured
  metabolite as a regulator of those reactions recovered 10 of the 20, against 24% of the other regulators BRENDA lists
  for the same enzymes and 24% of all other metabolites tested (chars 10765 to 11400). So for this test a listing in
  BRENDA, outside the reference set, was worth no more than being a measured metabolite. The session's arithmetic: a
  ratio of about 2.1 between 50% and 24%.
- The candidates: 729 regulators from BRENDA, any organism, for 56 reactions. 35 were the best-supported regulation of
  29 reactions, 22 more were supported alternatives and 17 reactions needed no regulator (chars 12613 to 13420). The
  session's arithmetic: 35 of 729 is 4.8% and 57 of 729 is 7.8%.
- The prior: BRENDA lists 186 regulators for the 16 reference reactions and all but the 20 were taken as not
  physiological. A logistic regression on three attributes of a BRENDA regulator, the number of times it is reported in
  yeast, the number in other species and the logarithm of the number of regulators tested for the reaction, gave a prior
  with a median near 0.03 (chars 12157 to 12612, 70780 to 72300). The fitted coefficients are 0.84 for a report in
  yeast, 0.08 for a report in another species and -0.91 for the number of regulators; the connector's text prints the
  decimal point of the first two as a colon. The session's arithmetic: on the log-odds scale a report in the organism
  itself counts about ten times a report in another species. In the paper's words, "among putative regulators in BRENDA,
  physiologically meaningful regulation is a priori rare".

This is the owner's proposal in area D's own family: reliability as a function of attributes of the record, fitted on a
small reference set and then used as the prior for a test against data. It also shows the price: 20 positives supported
three attributes.

Link et al. 2013 (abstract only) tested 126 putative allosteric interactions against metabolite dynamics in E. coli. How
many were supported is not in the abstract, and the full text has no free copy.

### 3.3 In vitro against in vivo parameters (level 3, for a parameter)

In E. coli the maximal in vivo rate and the in vitro turnover number correlate with r squared 0.62 on a log scale,
3.5-fold root mean square difference (Davidi et al. 2016, abstract only). In yeast the same comparison gives 0.28, and
after removing uncertain fluxes 0.12 where the in vitro value was measured on enzyme made by heterologous expression and
0.39 where it was measured on enzyme from yeast (Chen and Nielsen 2021, p 5, p 7). The second source does not confirm
the first, and the split by expression system belongs to area B as much as to this one.

### 3.4 Audits

- **Of BRENDA's values**: Wei et al. 2025 re-curated 223 articles that BRENDA indexes. For entries whose enzyme and
  substrate could be aligned, 16 of 96 turnover numbers and 314 of 1,448 Michaelis constants differed from the
  re-curation (Table 1b). The session's arithmetic: 17% (95% interval 11% to 25%) and 22% (20% to 24%). Most entries
  could not be aligned at all, 2,489 for turnover numbers against 119 that could, so these rates rest on the part the
  matching rule could handle.
- **Of the source literature**: among the 100 most recent papers SABIO-RK draws on (Halling et al. 2018, chars 4957),
  45% give no enzyme concentration, 22% a buffer without its counter-ion and 11% no temperature (Table 3, chars 34058 to
  34400).
- **Of BRENDA's inhibitor and activator records as such: not found** after an OpenAlex sweep and a web search (searches
  2 and 3 in the log). The web search surfaced an experimental audit of BRENDA's functional annotation of one enzyme
  class (Rembeza and Engqvist 2021); it was seen as a search snippet only and nothing is concluded from it.

### 3.5 The strongest objection to using these

None of it is in human tissue, and all of it is central metabolism of two microbes. Second, what counts as a positive
differs: Gruber's positive is a regulation that reappears under one standard in vitro condition and Hackett's is one
that improves a fit to fluxes across 25 conditions. Hackett's own method found only half of the regulators already known
to be physiological, so a candidate it does not support is not thereby false. What the two agree on is the direction: by
either reading the share of BRENDA's listed regulations that hold is well under one half, and no measurement found here
supports a value as high as the tier table's 0.6, which is hand-set.

## 4. Area A: fast-scan cyclic voltammetry

### 4.1 No reference set was found

Searched: a web search and an OpenAlex sweep of 202 works on voltammetry against microdialysis and optical sensors,
selectivity and interferents, discrimination of dopamine from serotonin, calibration, criteria for identification,
slices against the intact animal and reproducibility across laboratories (searches 3 and 4), then a Consensus search on
agreement between preparations and laboratories (search 5). No study was found that takes a set of receptor or compound
effects whose truth is known independently and reports how many voltammetry gets right, and none that reports a
replication rate across laboratories or a count of findings carried from slices to the intact animal. The field's own
rule for saying what the signal is consists of criteria: electrochemical, anatomical, pharmacological and independent
verification (Rodeberg et al. 2017, p 2).

### 4.2 The nearest measurements

- **A second method in the same slices (level 3, by cases).** Salinas et al. 2023 recorded voltammetry and a genetically
  encoded dopamine sensor at once in mouse striatum. The two agree on the response to stimulus strength and on the
  inhibition of release by a D2 agonist (p 5, p 8). They disagree on uptake inhibitors: cocaine and nomifensine raised
  the evoked peak with voltammetry and not with the sensor, and the rise went away when the waveform was changed to
  reduce adsorption to the fibre (p 9 to 13). So one class of effect on "release" was a property of the method.
- **Microdialysis as the second method (abstracts only).** Under identical conditions the two techniques gave markedly
  different results and the dialysis recovery changed under uptake inhibition (Lu, Peters and Michael 1998); after an
  uptake inhibitor both reported changes in dopamine that followed the behavioural effect, the voltammetric time course
  more closely (Budygin et al. 2000).
- **Known mixtures in vitro (abstracts only).** Here the truth is independent, the solution that was made up. Heien et
  al. 2004 tested voltammograms of one or two of nine substances and give no count; the abstract's words are "In most
  cases". Choi et al. 2022 report an identification error 5 to 20% lower with a deep network than with principal
  component regression for mixtures of four monoamines. Neither abstract gives the error rate, and neither full text has
  a free copy.
- **Calibration that is borrowed (full text).** A calibration set from other animals put the peak dopamine concentration
  too low for 78.4% of transients and too high for 20.3% (Rodeberg et al. 2015, chars 13540 to 14062). This is an error
  of amount, not of identity.
- **An algorithm against expert reading (full text).** 99.5% precision and 95% recall for adenosine events over 15
  experiments (Puthongkham et al. 2020, chars 19459 to 22177). The standard is an earlier algorithm with a person's
  check of the same voltammograms (chars 8131 to 8693), so this is not a test against an independently known analyte.

### 4.3 The strongest objection

The measurements that exist are about the signal (which molecule, how much). The edge the repository needs is about a
receptor ("activating X lowers release of Y"), and its truth depends on the pharmacology of the agonist, the preparation
and the stimulus more than on the electrode. Voltammetry also does not tell one catecholamine from another (Salinas et
al. 2023, p 2), which matters for the table's noradrenergic rows and not for its striatal ones.

## 5. Area B: transfected or heterologous cells

### 5.1 No reference set was found, and the literature says so

Searched: a Consensus search and an OpenAlex sweep of 2,016 works, 200 titles read (searches 5 and 6). They return
single-receptor comparisons of a recombinant and a native preparation, methods papers and commentary. No study reports
how often a coupling, an interaction or an effect found in transfected cells was later confirmed in native tissue as a
rate over a defined sample. Hauser et al. 2022, who merged the two large coupling screens with the literature
annotation, score agreement between sources for the stated reason that "large-scale information about what G proteins
and GPCRs couple physiologically is not available" (p 9). Inoue et al. 2019 add that the literature annotation holds no
negative couplings (chars 2053). Both papers were read on 6 December 2026 for decision 9.80
(`docs/records/2026-12/primary_coupling_definition_2026-12-06.md`); they were read again here for the counts below.

### 5.2 The nearest measurements

| Source | What was compared | Counts | Level |
| --- | --- | --- | --- |
| Inoue et al. 2019 | a screen of 148 receptors in HEK293 cells against literature couplings | area under the ROC curve 0.78; over 88% of literature couplings reproduced in three of four families; 160 of 292 detected couplings not in the literature; 8 of 8 new G12/13 couplings held with the cell's own G proteins (chars 14543 to 19300; the cell line at chars 6095) | 1 in form: a positive set from the literature, no negative set |
| Hauser et al. 2022 | two screens by different laboratories and the literature, 70 receptors in common | all three agree on 49% of family-level calls; the two screens on 70%, and on 68% of single G protein calls, 53% to 81% by G protein (p 10) | 4 |
| Gomes et al. 2016 (a review) | receptor heteromers against three criteria in native tissue | by the session's count of its Table 1, 5 of 51 listed heteromers meet all three, one of them contradicted by another report (chars 51014 to 52400). In words and independently, the IUPHAR recommendations say such properties were mostly seen in heterologous systems alone, with a few reports from native tissue (Pin et al. 2007, abstract only) | 3, a review's tally |
| Xu et al. 2024 | three Gi/o-coupled receptors, native in neurons and recombinant in HEK293 cells, the receptor level matched for one (p 11) | the profile of Gi/o subtypes activated and the agonist potencies differ between the two (p 5) | 3, by cases |
| Merz et al. 2025 (abstract) | one receptor, M4, at high and low density and in neurons | coupling to Gs appears at high density and fades when density is lowered | 3, one case |
| Chen and Nielsen 2021 | in vitro turnover numbers by how the enzyme was made | r squared 0.12 for heterologous enzyme, 0.39 for native (p 7) | 3, for a parameter |
| Errington et al. 2021 | 50 experiments from 23 cancer biology papers, repeated | same direction and significant: 39 of 72 non-animal effects, 3 of 25 animal effects (t table4) | 4 |
| Kramer et al. 2020 | 12 compounds on four currents in recombinant cells, five platforms, 17 sites | the interquartile spread of the half-maximal concentration is 10.4-fold for one compound on hERG and 4-fold for another on the sodium channel (abstract) | 4, a spread |
| Kramer et al. 2013 | block of recombinant hERG against arrhythmia in people, 32 torsadogenic and 23 other compounds (p 3) | 6 torsadogenic compounds missed and 8 others called positive (p 21); the session's arithmetic: sensitivity 0.81, specificity 0.65, likelihood ratios 2.3 and 0.29 | 1, one channel, a clinical outcome |

### 5.3 The strongest objection

The one level 1 number is for a cardiac channel scored against a clinical outcome that also depends on exposure. The
coupling numbers are scored against a literature that is itself built largely on transfected cells, so agreement there
is partly agreement of the method with itself. The replication rates are from cancer biology and cover experiments
outside animals of every kind. What the area does support is a direction: findings made under overexpression carry over
less often for finer claims (which G protein subtype, which potency, which interaction partner) than for coarse ones
(which G protein family), and the cases agree that receptor density is one cause.

## 6. Mapping onto the repository

### 6.1 The tier table, row by row

| Row of `configs/edge_prior_tiers.csv` (prior) | Measurement that would apply | Level | What an edge record would need to carry |
| --- | --- | --- | --- |
| `signalling,curated` (0.9) | The earlier record's: assay detection rates and retest precision for binary protein interactions. From this pass, for receptor to G protein edges only: 70% agreement of two screens and over 88% recovery of literature couplings | 1 and 2 for binary interactions; 4 for couplings | The interaction detection method per record and paper, which IntAct's files hold (earlier record, section 4). For a coupling, the system each source tested in |
| `signalling,text_mined_only` (0.6) | Bachman et al. 2023, Table 2: correct of curated by reader and mention count, 0.48 for one REACH mention and 0.36 for one Sparser mention | 2, for reading correctness | The reader and the number of mentions per statement. The record holds distinct PubMed ids, which is a different count |
| `signalling,unreferenced` (0.7) | None found | none | Nothing can be applied to a record that states no source; the value stays a stated default |
| `transcription,curated` (0.85) | The regulon benchmarks give an order and no rate. For a record that rests on binding alone: 0.5% to 18% of bound genes respond | 3 | The kind of evidence per record (binding, perturbation of the factor, reporter) and the resource that curated it |
| `transcription,text_mined_only` (0.55) | ExTRI's validation: about half of candidate sentences true; a high-confidence set at F1 near 75% | 2, abstract only | ExTRI's confidence class and sentence count per edge; the full text still to be read |
| `transcription,unreferenced` (0.7) | None: CollecTRI's benchmark drops edges without a PubMed id | none | As for the signalling row of this kind |
| `transcription,factor_below_detection` (0.3) | None found; not searched as a question of its own | none | Open |
| `transcription,nonhuman_only_evidence` (0.5) | None found; not searched as a question of its own. CollecTRI's authors take mouse and rat regulation as transferable by assumption (p 27) | none | Open |
| `enzyme_regulation,in_vitro` (0.6) | Gruber et al. 2025: 28% of BRENDA's listed regulations found in a standard assay. Hackett et al. 2016: 57 of 729 candidates supported in vivo, 10 of 20 known regulators recovered, a fitted prior with median near 0.03 | 2 and 3 | The organism of each BRENDA record against the organism modelled, the number of independent reports, the inhibition constant with the metabolite's concentration where both exist and the assay's cofactor and pH where BRENDA's comment gives them |
| `curated,curated` (0.9) | None at level 1 or 2 for the methods the rows rest on (section 6.2) | 3 by cases at most | An assay column and a preparation column |

One table of the repository already carries the attribute area B needs, as free text: the `note` column of
`configs/g_protein_cyclase_edge_evidence.csv` says for each edge which system its sources tested in (native tissue and a
knockout, purified and reconstituted protein, transfected cells).

### 6.2 The curated presynaptic rows

The session's tally at `5a6b8f6`, by regular expression over `supporting_quote` (patterns in the log, step 0, applied
ignoring case except the one for cell lines; run `run_7kr8y4h0dse15ttqrsxe5zmr4c` of the compute tool): 88 rows from 42
distinct papers; 79 rodent, 6 human, 3 both. 66 of the 88 quotes name no method or preparation word. Of the 22 that do,
some naming more than one: release of a radiolabelled transmitter under superfusion 15, microdialysis 3, firing 3, a
knockout 2, slices 2, postsynaptic currents
2. No quote names voltammetry, amperometry, synaptosomes or a transfected cell. The same tally at `b6dc7d5`, where the
   pass began, gave 40 papers, firing 4 and a species split of 77 rodent, 6 human and 5 both; the three rows corrected
   on `main` in between account for the difference. The earlier record's section 4 counts 91 rows, as the table had
   before decision 9.208 took three off, and says the owner's examples "live" in this table; by the quotes they do not,
   though the papers behind the 66 silent rows may use them.

| Rows, by what the quote names | Measurement that would apply | What the row would need |
| --- | --- | --- |
| Radiolabelled release under superfusion (15) | None read. The method is outside the four areas of this pass and was not searched | A search of its own, if these rows matter most |
| Microdialysis (3) | The two comparisons with voltammetry, which show the methods differ under uptake inhibition; no rate | The assay named in a column |
| Firing (3) and postsynaptic currents (2) | None read; these infer release from a downstream signal | A column saying whether release was measured or inferred |
| A knockout named (2) | None as a rate. Loss of the effect in a knockout is the field's independent verification of which receptor acts | A column for how the receptor was identified: agonist and antagonist only, or a knockout as well |
| No method in the quote (66) | Cannot be said from the table | The method read from the paper; 42 papers is few enough to do by hand |

### 6.3 What this means for the form in the earlier record's section 6

Step 5 of that form anchors each attribute term on a reference measurement where one exists. On this pass's evidence the
terms that could be anchored are three: the text-mining reader with its mention count (level 2), a BRENDA record's
organism and report count (levels 2 and 3, from microbes) and binding-only evidence for a transcription edge (level 3,
with a range of 0.5% to 18%). The owner's two examples, voltammetry and transfected cells, would enter as terms with no
anchor, set by a stated default and marked as not derived, unless labelled edges carry them.

One thing has to be settled before any of these numbers is used, and it is the owner's: what the prior is the
probability of. The measurements found answer four different questions: that the text says it, that the effect reappears
in a standard assay, that it improves a fit to fluxes in the living cell and that a bound gene responds to knockdown.
They cannot be put on one scale until "the edge is present" is given one meaning per family.

## 7. What this closes in the earlier record, and what stays open

Closed in `derived_edge_prior_objections_2026-12-29.md`: the paragraph "What this way does not cover" of its section
2.2; the second point of its section 7, "The second source for reference measurements outside protein interactions";
and, in its section 8, the CollecTRI and DoRothEA benchmarks listed as from memory and not read, which are now read.

Still open there: the counts on the v5 graph (section 7, first point); a saved copy of the Europe PMC annotation types
(section 7, third point); and the reply to Venkatesan's precision estimate, which this pass did not read either.

Opened here:

- ExTRI's full text (sample sizes and the precision of its high-confidence set), behind a licence check that runs on
  Opus.
- The corrigendum to the DoRothEA paper, which could not be read on a permitted route.
- Reference measurements for radiolabelled release under superfusion and for electrophysiological evidence of release,
  the methods the curated rows actually name.
- Whether a regulation shown in mouse or rat holds in the human adult, for the two transcription rows that depend on it.
- The counts behind three abstracts whose full texts have no free copy: the number of enzymes in Davidi et al. 2016, the
  number of the 126 interactions that Link et al. 2013 supported and the identification error rates of Heien et al. 2004
  and Choi et al. 2022.

## 8. What was checked and what was not

- **Quotations.** This session quotes at most one phrase of fewer than 15 words from a source. The brief asked for the
  sentences that state each measurement word for word, and that was not done beyond the one phrase per source. In its
  place every number carries a locator into a saved copy with a SHA-256: a paragraph number for a JATS file, a table id
  or a character offset into a connector response.
- **The locator check, on Opus.** Before filing, a pass on Opus checked the record and the log against the saved copies,
  mechanically: the 182 patterns of the session's list at their 75 places; every located number of sections 2 to 6, read
  at its place; the 23 quoted phrases, each word for word, none of 15 words or more and no source quoted twice; the
  citation fields of the 31 works then in section 9 against the saved records; every figure marked as the session's
  arithmetic, recomputed; and the repository facts the record states. It found two misses, both corrected before filing:
  section 1 called Errington et al.'s effects experiments, and section 2.3 gave 0.56 for an upper bound that is 0.55. It
  found three places where the number was right and the locator slightly off, also corrected (Puthongkham's range,
  Halling's sample of 100 and Cusanovich's 10 kb), and two phrases of the session's own that stood in quotation marks in
  section 3.5, which no longer do. One gap it named was closed afterwards: Halling et al.'s journal, volume and pages
  were in no saved record, and the Europe PMC record saved as `846acafc9b0d2452.txt` gives them as cited. The changes
  made after its first run (the corrections, the added locators and the row for Pin et al. 2007) were put to the same
  pass again; the log's last step records what it found. Whether a passage supports what it is cited for was not that
  pass's question and rests on the session's reading.
- **Abstract only.** Vazquez et al. 2022, Davidi et al. 2016, Link et al. 2013, Heien et al. 2004, Choi et al. 2022, Lu
  et al. 1998, Budygin et al. 2000, Pin et al. 2007 and Merz et al. 2025 (abstract and headings of a full text that was
  fetched). Nothing beyond the abstract is asserted from them.
- **Read in part.** For each full text the log names the paragraphs read. Rodeberg et al. 2017 is a review of which two
  paragraphs were read.
- **Peer review.** All 32 works are journal articles. Gomes et al. 2016 is an invited review in an Annual Reviews
  volume, and the pages read do not state how it was refereed. A web search at 22:01 UTC returned the publisher's
  editorial-policies page, whose text as the search gives it says each manuscript is "reviewed by one or more Members of
  the Editorial Committee". The page itself refused the reader (HTTP 403) when a saved copy was sought, so that
  description is held only as a search result, and it is today's and not 2016's. The work is therefore treated under the
  rule for undetermined review and is not cited alone: its claim is cited with Pin et al. 2007, a report of the IUPHAR
  nomenclature committee in Pharmacological Reviews that was read as an abstract, and the count of 5 of 51 is a tally of
  the review's own table and is to be read as that. No preprint is relied on. A Zenodo dataset with an arXiv manuscript
  ("HaldaneAudit", 2026) was seen in a search and nothing is concluded from it.
- **Corrections and retractions.** The lit-review skill's Crossref check was run on 33 DOIs (31 works and two notices)
  at 21:33 UTC and on that of Pin et al. 2007 at 22:05 UTC: all resolve to the work named and none is marked retracted.
  One correction is listed, the publisher correction to Kramer et al. 2020, which was read and changes an affiliation
  only. Europe PMC also lists a corrigendum to Garcia-Alonso et al. 2019. It was not read on a permitted route; a
  fetch-tool summary, served where the site did not serve the reader, says it replaces two truncated supplemental
  tables, and nothing is concluded from that summary. No number here comes from those tables.
- **Arithmetic.** Every ratio, interval and likelihood ratio marked "the session's arithmetic" was computed in one run
  of the Science plugin's compute tool (run `run_xkkqqybx8d6tp8zbsjdjy3a9bq`) from the counts given beside it, and
  recomputed by the Opus pass (runs `run_pw74xxn5xkaejvtk92edxvbmqf` and `run_8xp5b1f3apsy53786mvahf7adv`). Intervals
  are Wilson 95% intervals. The count of 5 of 51 in Gomes et al.'s Table 1 was made by eye from the table as the saved
  text renders it, and the Opus pass's count by script agrees.
- **Refusals, recorded and not read around.** `europepmc.org/article/MED/37843125`, the site's robots file;
  `pmc.ncbi.nlm.nih.gov/articles/PMC8015848/`, a check that the visitor is human; `genome.cshlp.org`, whose pages loop
  through the publisher's identity provider answering that a login is required, and whose DOI address redirects to http,
  which the reader does not read; `www.sciencedirect.com/science/article/pii/S1874939921000961`, HTTP 403 with a check
  that the visitor is human; `www.annualreviews.org/page/authors/editorial-policies`, HTTP 403.
- **Transient answers that did not clear.** Europe PMC's `fullTextXML` answered HTTP 500 for every record it marks as
  not open access (PMC8015848 on eight requests, PMC5414049, PMC4812741, PMC5600504, PMC6258184). By the rule this is
  not a refusal. Each was then requested through the PubMed connector, which returned the text for PMC5414049,
  PMC5600504 and PMC6258184 and none for PMC8015848 and PMC4812741. The connector also returned no text for PMC3182154
  (Keithley and Wightman 2011), which was not read.
- **Searched and returned nothing for the question asked.** An audit of the error rate of BRENDA's inhibitor and
  activator records (searches 2 and 3). A reference set, a replication rate across laboratories or a count of findings
  carried from slices to the intact animal for voltammetry (searches 3, 4 and 5). A rate of confirmation in native
  tissue for couplings, interactions or effects found in transfected cells (searches 5 and 6). A title search of Europe
  PMC for the 2016 elastic-net paper on voltammetry, and a first title search for Kang et al. 2020 that a second wording
  then found.
- **From memory and not read; nothing is concluded from any of these.** The yeast studies behind Kang et al.'s 3% to 5%
  (Hu et al. 2007) and their deletion data (Kemmeren et al. 2014); Gitter et al. 2009 on backup between factors; the
  benchmarks in the ChEA3 and decoupler papers and in Holland et al. 2020; TRRUST's own curation counts; Heckmann et al.
  2020 on in vivo turnover numbers; Piazza et al. 2018 and Diether et al. 2019 on protein and metabolite interaction
  maps; Phillips and Wightman 2003 on criteria for in vivo sensors; Bungay et al. 2003 on trauma at the dialysis probe;
  Kenakin 1997 on receptor and G protein stoichiometry in recombinant systems; the two industry reports of failed
  replication (Prinz et al. 2011; Begley and Ellis 2012); Redfern et al. 2003 and Gintant 2011 on the hERG assay, the
  second found by a search and not read.
- **Text addressed to an assistant.** Each response of the Consensus connector ends with instructions to the assistant
  on how to format citations and to end its reply with a link to the search on Consensus's site. Reported to the owner
  and not acted on. The PubMed connector's responses carry a standing attribution notice, which was followed. No page
  read with the reader carried such text.
- **Owed on Opus** ("Models").
  - `docs/references.bib` entries for 26 works: Cusanovich 2014 (PMID 24603674), Kang 2020 (PMID 32060051), Vazquez 2022
    (PMID 34875418), Hackett 2016 (PMID 27789812), Gruber 2025 (PMID 40048276), Davidi 2016 (PMID 26951675), Chen and
    Nielsen 2021 (PMID 34341111), Wei 2025 (PMID 40815276), Halling 2018 (PMID 30195215), Link 2013 (PMID 23455438),
    Reznik 2017 (PMID 28903046), Rodeberg 2015 (PMID 26477708), Johnson 2016 (PMID 26758246), Puthongkham 2020 (PMID
    32628450), Heien 2004 (PMID 15456288), Choi 2022 (PMID 35876751), Lu 1998 (PMID 9453552), Budygin 2000 (PMID
    10686403), Salinas 2023 (PMID 37739964), Rodeberg 2017 (PMID 28127962), Xu 2024 (PMID 38443355), Merz 2025 (PMID
    40384150), Gomes 2016 (PMID 26514203), Pin 2007 (PMID 17329545), Errington 2021 (PMID 34874005) and Kramer 2013
    (PMID 23812503). The note of each says what was held: section 9 has it.
  - Notes to bring up to date on six entries that exist: `ref14_mullerdott2023` and `ref29_garciaalonso2019dorothea`
    (full text now read, with the corrigendum to the second unread), `bachman2023automated` (full text read in part),
    `kramer2020crosssite` (full text and publisher correction read; the note says abstract only), `hauser2022common` and
    `inoue2019illuminating` (read again on this date).
  - The licence of Vazquez et al. 2022, so that a Fable pass may read its full text through the Consensus connector.
    Europe PMC's record and OpenAlex both give CC BY; neither was verified.
  - Licence cells for the saved copies.
  - The commit messages of the commits that file this record, which were written by a pass on Opus.

## 9. Sources

Saved copies are under `data/raw/public_pages/` (out of git), named by the first 16 characters of their SHA-256; the log
gives each full hash. "EPMC" is Europe PMC's REST service read with `experiments/read_public_page.py`; "PubMed
connector" is its full-text or record tool.

| Source | Where read, and the saved copy | Held | Used in |
| --- | --- | --- | --- |
| Müller-Dott S et al. Nucleic Acids Res 2023;51(20):10934-10949. PMID 37843125, doi 10.1093/nar/gkad841 | EPMC, PMC10639077, `cd49f27b6a9dfb33.txt` | full text | 2.1 |
| Garcia-Alonso L et al. Genome Res 2019;29(8):1363-1375. PMID 31340985, doi 10.1101/gr.240663.118 | EPMC, PMC6673718, `50a3c63f2a8a4944.txt` | full text; corrigendum (PMID 33795376) not read | 2.1 |
| Cusanovich DA et al. PLoS Genet 2014;10(3):e1004226. PMID 24603674, doi 10.1371/journal.pgen.1004226 | EPMC, PMC3945204, `057b60c313ac7a1a.txt` | full text | 2.2 |
| Kang Y et al. Genome Res 2020;30(3):459-471. PMID 32060051, doi 10.1101/gr.259655.119 | EPMC, PMC7111528, `59a407f6a05fdd50.txt` | full text | 2.2 |
| Vazquez M et al. Biochim Biophys Acta Gene Regul Mech 2022;1865(1):194778. PMID 34875418, doi 10.1016/j.bbagrm.2021.194778 | EPMC record, `bafdae6e9ee67f12.txt` | abstract only | 2.3 |
| Bachman JA, Gyori BM, Sorger PK. Mol Syst Biol 2023;19(5):e11325. PMID 36938926, doi 10.15252/msb.202211325 | EPMC, PMC10167483, `66cf1c49a1c1d185.txt` | full text | 2.3 |
| Hackett SR et al. Science 2016;354(6311):aaf2786. PMID 27789812, doi 10.1126/science.aaf2786 | PubMed connector, PMC5414049 (author manuscript), `d7c33eacf5716207.json` | full text | 3.2 |
| Gruber C et al. Proc Natl Acad Sci U S A 2025;122(10):e2423767122. PMID 40048276, doi 10.1073/pnas.2423767122 | EPMC, PMC11912433, `f78987daeabd72d2.txt` | full text | 3.1 |
| Davidi D et al. Proc Natl Acad Sci U S A 2016;113(12):3401-3406. PMID 26951675, doi 10.1073/pnas.1514240113 | PubMed connector, `d7c33eacf5716207.json` | abstract only | 3.3 |
| Chen Y, Nielsen J. Proc Natl Acad Sci U S A 2021;118(32):e2108391118. PMID 34341111, doi 10.1073/pnas.2108391118 | EPMC, PMC8364156, `41d541a4961fbff1.txt` | full text | 3.3, 5.2 |
| Wei G et al. Protein Sci 2025;34(9):e70251. PMID 40815276, doi 10.1002/pro.70251 | EPMC, PMC12355964, `85235655c92ed9c4.txt` | full text | 3.4 |
| Halling PJ et al. Biophys Chem 2018;242:22-27. PMID 30195215, doi 10.1016/j.bpc.2018.08.004 | PubMed connector, PMC6258184, `195f20c8ec3118af.json` | full text | 3.4 |
| Link H, Kochanowski K, Sauer U. Nat Biotechnol 2013;31(4):357-361. PMID 23455438, doi 10.1038/nbt.2489 | EPMC record, `9bccb8868d6871b3.txt` | abstract only | 3.2 |
| Reznik E et al. Cell Rep 2017;20(11):2666-2677. PMID 28903046, doi 10.1016/j.celrep.2017.08.066 | PubMed connector, PMC5600504, `d7c33eacf5716207.json` | full text | 6.1; log, step 11 |
| Rodeberg NT et al. Anal Chem 2015;87(22):11484-11491. PMID 26477708, doi 10.1021/acs.analchem.5b03222 | PubMed connector, PMC5131642, `abe5e8bf4d860a51.json` | full text | 4.2 |
| Johnson JA, Rodeberg NT, Wightman RM. ACS Chem Neurosci 2016;7(3):349-359. PMID 26758246, doi 10.1021/acschemneuro.5b00302 | PubMed connector, PMC5136453, `abe5e8bf4d860a51.json` | full text | log, step 12 |
| Puthongkham P et al. Anal Chem 2020;92(15):10485-10494. PMID 32628450, doi 10.1021/acs.analchem.0c01214 | PubMed connector, PMC7478140, `abe5e8bf4d860a51.json` | full text | 4.2 |
| Heien ML, Johnson MA, Wightman RM. Anal Chem 2004;76(19):5697-5704. PMID 15456288, doi 10.1021/ac0491509 | PubMed connector record, `f14db739827294ce.json` | abstract only | 4.2 |
| Choi H et al. ACS Chem Neurosci 2022;13(15):2288-2297. PMID 35876751, doi 10.1021/acschemneuro.2c00069 | PubMed connector record, `f14db739827294ce.json` | abstract only | 4.2 |
| Lu Y, Peters JL, Michael AC. J Neurochem 1998;70(2):584-593. PMID 9453552, doi 10.1046/j.1471-4159.1998.70020584.x | PubMed connector record, `f14db739827294ce.json` | abstract only | 4.2 |
| Budygin EA et al. Neurosci Lett 2000;281(1):9-12. PMID 10686403, doi 10.1016/s0304-3940(00)00813-2 | PubMed connector record, `f14db739827294ce.json` | abstract only | 4.2 |
| Salinas AG et al. Nat Commun 2023;14(1):5915. PMID 37739964, doi 10.1038/s41467-023-41581-3 | EPMC, PMC10517008, `c4002017de65c8e1.txt` | full text | 4.2, 4.3 |
| Rodeberg NT et al. ACS Chem Neurosci 2017;8(2):221-234. PMID 28127962, doi 10.1021/acschemneuro.6b00393 | EPMC, PMC5783156, `1e3eca718ec489eb.txt` | full text, two paragraphs read | 4.1 |
| Hauser AS et al. eLife 2022;11:e74107. PMID 35302494, doi 10.7554/eLife.74107 | EPMC, PMC9005189, `23e4e27e5b08d6da.txt` | full text | 5.1, 5.2 |
| Inoue A et al. Cell 2019;177(7):1933-1947.e25. PMID 31160049, doi 10.1016/j.cell.2019.04.044 | PubMed connector, PMC6773469 (author manuscript), `ccebea56379f44d2.json` | full text | 5.1, 5.2 |
| Xu C et al. Nat Commun 2024;15(1):1990. PMID 38443355, doi 10.1038/s41467-024-46177-z | EPMC, PMC10914727, `8e575dba6bdefadf.txt` | full text | 5.2 |
| Merz M et al. Pharmacol Res Perspect 2025;13(3):e70123. PMID 40384150, doi 10.1002/prp2.70123 | EPMC, PMC12086361, `c90ea4fe2e2172f2.txt` | abstract and headings read | 5.2 |
| Gomes I et al. Annu Rev Pharmacol Toxicol 2016;56:403-425. PMID 26514203, doi 10.1146/annurev-pharmtox-011613-135952 | PubMed connector, PMC5147582 (author manuscript), `ccebea56379f44d2.json` | full text; review, refereeing not stated | 5.2 |
| Pin JP et al. Pharmacol Rev 2007;59(1):5-13. PMID 17329545, doi 10.1124/pr.59.1.5 | EPMC record, `dfbd2e6c45456ee1.txt` | abstract only | 5.2 |
| Errington TM et al. eLife 2021;10:e71601. PMID 34874005, doi 10.7554/eLife.71601 | EPMC, PMC8651293, `4382eeae6b37d71c.txt` | full text | 5.2 |
| Kramer J et al. Sci Rep 2020;10(1):5627. PMID 32221320, doi 10.1038/s41598-020-62344-w | EPMC, PMC7101356, `d41b6eb2315c381a.txt`; correction PMC7360759, `4fb448cc5ddd6a37.txt` | full text and correction | 5.2 |
| Kramer J et al. Sci Rep 2013;3:2100. PMID 23812503, doi 10.1038/srep02100 | EPMC, PMC3696896, `b3243dfa633e4b38.txt` | full text | 5.2 |

## Addition, 30 December 2026: the reference entries owed in section 8 are built

On the owner's "Please add the refs to the bibliography file", a pass on Opus started by another session added the 26
entries section 8 lists as owed to `docs/references.bib` and brought the six notes it names up to date. Still owed from
that list: the licence of Vazquez et al. 2022 and the licence cells for the saved copies.
