# Progress log: error offsets and contested gates (Fable pass for decision 9.191)

Appended after every source read. Repository read at commit 3eb2d8f4. Report beside this file:
`error_offsets_and_contested_gates_2026-12-27.md`.

1. Read `CLAUDE.md` in full (Reading sources, Modelling, Research passes keep their work on disk). Next: rows 9.154
   and 9.191.
2. Read rows 9.154 (`docs/open_decisions.md:264`) and 9.191 (`:301`). 9.154: "one offset per error source moves every
   value that source supplied, together, within a half-width"; "they are counted among the run's learned parameters";
   "A value already learned inside a 37g clamp takes no offset in addition"; "Not built: it is built with 37g";
   "Recorded 27 November 2026 without the owner having read the row". 9.191: ground quoted from 9.170, "learning a
   measured value inside bounds would spend a parameter to move away from the measurement"; kept: "the edge gates of
   9.57 and 9.62". Next: rows 9.122, 9.57, 9.62, 9.170.
3. Read rows 9.122 (`docs/open_decisions.md:242`), 9.57 (`:177`), 9.62 (`:182`), 9.170 (`:280`). 9.122: "a contested
   (source node, target node, relation) takes one categorical gate whose states are absent plus each distinct thing
   the sources assert (a sign, or a different relation)"; "It extends the hard gates of 9.62 (e), which already charge
   log((1 - pi)/pi) nats per open edge, from whether an edge is there to which of several competing claims is there,
   and naming one of k states costs minus the log of its prior"; "the gate is an exploratory arm like 9.57's"; 20 Nov:
   "to become part of the registered model by an amendment of its own (drafted, not registered)". 9.170: the gates
   "are learned in any case and are never candidates"; the owner: "as for the gate logits, those aren't part of the
   physiology graph"; "there shouldn't be any logits in the base physiology graph. only in the readout head".
4. Read `mechanistic_pathway_learning/models/edge_gates.py` (423 lines). Two kinds: `EDGE_GATE_KINDS = ("soft",
   "hard_concrete")` (line 59). `EdgeGates`: "One logit per gated edge" (108). `HardConcreteEdgeGates`: one
   `log_alpha` per gated edge (165), binary read-out "open when q_e >= 1/2" (35). No categorical gate in the code:
   `grep -rni "9\.122\|categorical\|contested" --include=*.py` finds no model code for it (only a test docstring on
   the family table and unrelated uses). So 9.122's gate is unbuilt; comparison is of the ruled design against the
   built binary gates.
5. Read `docs/preregistration.md:3255-3291` (item 37g) and `:3350-3363` (item 37i, the per-medication sodium-channel
   gates: the owner "force it to choose one like the categorical gates"; "The gates enter the registered model with
   the gates of decision 9.122"). Read `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md` in full: its
   section 3 names neither 9.154 nor 9.122 (grep finds no mention), so neither block was placed by that record.
   Next: the method-comparison record and inventory.
6. Read `docs/records/2026-12/method_comparison_half_widths_2026-12-12.md` (sections 1, 2, 3.1 head, 4, 5, 6), its
   `.recheck.md` head, and `_inventory.md` in full. Inventory, line "Values with a stated spread, in all: 71": "67 are
   the mouse unbound fractions of `configs/kalvass2007_table2.csv`, which no code reads. The other 4 are in tables the
   code reads: 3 human plasma unbound fractions from labels and the HCN permeability ratio." Fact (b): "only
   nalmefene's names its kind". Fact (d): "the exposure table that holds the plasma values enters no model input
   today". Record, "In one sentence": "For no quantity did this pass find a method-comparison study that meets all
   three conditions for the values the graph actually holds". Section 4: plasma method bias "reads as
   compound-dependent wherever a figure was read". So: 71 values with a stated spread; at most 4 in tables any code
   reads; borrowed half-widths: none meets the three conditions.
7. Checked at 3eb2d8f4 what changed since the inventory (12 Dec, head 4a0b3c72): `configs/registered_rules.json:85`
   now registers `pores_and_clamped_pools` ("switched from computed_from_the_pools on 13 December 2026"), so the HCN
   permeability ratio (`graph/membrane_potential.py`, `MIXED_PORE_PERMEABILITIES`) IS read by the registered build
   now, which the inventory's "pores_and_clamped_pools only" predates. `grep kalvass2007 --include=*.py` still finds
   no reader. Next: check whether the exposure table reaches a model input; then the measurement-error literature.
8. Checked exposure-table readers: `grep -rln "drug_exposure\|exposure_table" --include=*.py` finds only files under
   `experiments/`, none under `mechanistic_pathway_learning/`, so the 3 label unbound fractions with a stated spread
   (`configs/drug_label_protein_binding.csv:73` nalmefene "45% (CV 4.1%)", `:119` zaleplon "approximately 60%±15%",
   `:123` zolpidem "92.5 ± 0.1%") still reach no model input. Count for block (a): 71 with a stated spread; 67 unread
   by any code; 3 in a table no model reads; 1 (HCN P_Na/P_K, Macri et al. 2012, "0.35 +/- 0.02 (n = 12 cells)") in
   the registered build. Next: literature.
9. Saved pages folder (outside git): `/tmp/fable_9191_ab/pages/`.
   - Keogh et al. 2020, Stat Med, STRATOS Part 1, PMID 32246539, PMC7450672, doi 10.1002/sim.8532. Full text through
     the PubMed connector, saved `pubmed_PMC7450672_keogh2020.json`, SHA-256
     fa740368539a660d4d6eaa44fbe45a2d662e78b2348578bf26d0e92b69798b7b. Shows: non-differential error defined ("When
     the error contains no extra information about Y, we call the error non-differential"); the linear error model
     with location bias alpha_0 and scale bias alpha_X; "To adjust estimates and hypothesis tests for the effects of
     measurement error, one needs information on the measurement error model and its parameters"; adjustments
     "usually require data from ancillary studies that investigate the measurement error"; and the one place where
     the outcome identifies error parameters: "the information regarding the relationship between X and Y can be used
     to identify the necessary parameters, but this method has not been observed to perform well when this
     relationship is weak[97]". Crossref licence entry (saved `crossref_10_1002_sim_8532.json`, SHA-256
     358d97e8...d3dbf): vor, onlinelibrary.wiley.com/termsAndConditions#vor, start 2020-04-03 (not an open licence;
     short quotations only).
   - Stram et al. 2015, PLoS One, PMID 25799311, PMC4370375, doi 10.1371/journal.pone.0119418 (a correction exists,
     PLoS One 10(5):e0126041, PMID 25946218, not yet read). Full text through the PubMed connector, saved
     `pubmed_PMC4370375_stram2015.json`, SHA-256 06750bb2e6283833eb325049f2b715c47d59ed657e9fbc7cf5c251be5a3e67c0.
     Shows shared error handled by propagation into the interval, not by fitting: "Ignoring shared dosimetry error
     while constructing confidence intervals will result in confidence intervals that are too narrow"; "Ignoring
     shared error in the dosimetry system does not affect the asymptotic size of the test of the null hypothesis".
     Crossref licence: vor, creativecommons.org/publicdomain/zero/1.0/, start 2015-03-23.
   - Consensus search (three queries, 27 Dec 2026) returned abstracts: Brynjarsdottir and O'Hagan 2014 (Inverse
     Problems, doi 10.1088/0266-5611/30/11/114007), Arendt, Apley and Chen 2012 (J Mech Des, doi 10.1115/1.4007390),
     Tuo and Wu 2016 (SIAM/ASA JUQ, doi 10.1137/151005841), Wu, Shirvan and Kozlowski 2019 (J Comput Phys, doi
     10.1016/j.jcp.2019.06.032), Pinto Pinoargote et al. 2024 (EPJC, doi 10.1140/epjc/s10052-024-12877-5, CC BY 4.0
     per Crossref vor entry, start 2024-06-10). Crossref records saved as `crossref_<doi>.json` with SHA-256 in the
     report. Arendt's abstract in Crossref matches the Consensus rendering word for word ("One of the main challenges
     in model updating is the difficulty in distinguishing between the effects of calibration parameters versus model
     discrepancy"). Brynjarsdottir's Crossref record holds no abstract: a second rendering is still owed.
   Next: second rendering of Brynjarsdottir's abstract (OpenAlex), Pinto 2024 full text, the GUM, Kennedy-O'Hagan.
10. Brynjarsdottir and O'Hagan 2014: second rendering of the abstract obtained from OpenAlex
    (`https://api.openalex.org/works/doi:10.1088/0266-5611/30/11/114007`, saved `openalex_brynjarsdottir2014.json`,
    SHA-256 b1868e939c76355c45160b53e919ee0e6e2db2a29ede28a7f8689589ec44ea4b); it matches the Consensus rendering:
    "an analysis that does not account for model discrepancy may lead to biased and over-confident parameter
    estimates and predictions. The challenge with incorporating model discrepancy in statistical inverse problems is
    being confounded with calibration parameters, which will only be resolved with meaningful priors." Closed access
    (OpenAlex oa_status "closed"; Crossref vor entry iopscience.iop.org/page/copyright): abstract only was read.
11. Pinto Pinoargote et al. 2024 (EPJC 84, doi 10.1140/epjc/s10052-024-12877-5). Publisher page
    `https://link.springer.com/article/10.1140/epjc/s10052-024-12877-5`: the reader answered twice "the robots file
    answered HTTP 503 ... transient" (20:41:14Z and 20:41:41Z), not a refusal; retry owed. Read instead the authors'
    arXiv copy, `https://arxiv.org/abs/2307.04007` (saved `reader/930208404afb0a36.html`, SHA-256 9302084...c643;
    the title on the page is the paper's) and `https://arxiv.org/pdf/2307.04007` (saved `reader/3fa7e8da3d105f04.pdf`,
    SHA-256 3fa7e8da3d105f040ace5799b6d89f7ce3e173a6ddb75661741f511fe20dcac4). arXiv licence on the page: CC BY-NC-ND
    4.0; Crossref vor entry for the journal version: CC BY 4.0, start 2024-06-10. Quotations are from the arXiv copy,
    not the version of record. Shows: "Knowledge of the systematic uncertainty r is obtained from an auxiliary
    measurement"; "Sources of uncertainty can be entirely encoded in the covariance matrix of the measurements (the
    "covariance representation"), or parameterised using nuisance parameters (the "nuisance parameter
    representation"). The equivalence between the approaches is recalled".
12. GUM, JCGM 100:2008. `https://www.iso.org/sites/JCGM/GUM/JCGM100/C045315e-html/.../03_e.html` (a search result):
    the reader reports HTTP 403, "a refusal or a check that the visitor is human" - REFUSAL recorded, not routed
    around. Second source, the JCGM's own host: `https://www.bipm.org/en/doi/10.59161/JCGM100-2008E` (saved
    `reader/b88e2035249f31a0.html`) links the PDF
    `https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6`, read and
    saved `reader/41bbf068fbc0d798.pdf`, SHA-256 41bbf068fbc0d7986c98691b2d1af6680cb3044f6a1a89b3560933ed9ef9626c.
    Clauses 3.2.3, 3.2.4 and 5.2.4 read. 3.2.4: "It is assumed that the result of a measurement has been corrected
    for all recognized significant systematic effects"; its example: the quantities used to estimate the correction
    "are obtained from other measurements". 5.2.4: a shared instrument correlates two inputs, and the correlation is
    removed when "the quantities that define the calibration curve for the thermometer are included as additional
    input quantities with independent standard uncertainties". Copyright: "(c) JCGM 2008 - All rights reserved";
    short quotation only. Not a refereed journal article: its review status is not stated, so it is never cited alone.
    Next: the modular ("cut") literature on stopping an outcome model feeding back into a measured input; then write
    the report's section (a).
13. Bayarri, Berger and Liu 2009 (Bayesian Analysis 4(1), doi 10.1214/09-BA404): Crossref abstract read (saved
    `crossref_10_1214_09-BA404.json`, SHA-256 4fb433af37e3b62dd38cb619cc39997e914894afcf43928f3c5a9e490d4a57a3):
    "When one or more of the sources of information are suspect ... there can be a concern that Bayes theorem allows
    this suspect information to overly influence the other sources of information." Full text: Project Euclid's
    `.full` page came back as a 1,156-byte Incapsula challenge (saved `reader/b82d84af462891be.html`); the reader
    reported it as read, but it is a check that the visitor is human: REFUSAL, nothing quoted from it. OpenAlex
    (saved `openalex_liu2009.json`) gives licence "cc-by"; Crossref holds no licence entry.
14. Crossref records saved, SHA-256: 10.1002/sim.8532 358d97e8173f4cf64dae90dbaa3c4e0a4eb8665e4cf3aa40645499e79b0d3dbf;
    10.1007/s11222-014-9503-z 055ccc33f60da683cefd6d8af289e4fe1ab0f64b62b09566ef2edacb66dafd8b;
    10.1016/j.jcp.2019.06.032 bc38b8e764f89fbb8aebac740fa55b2c06bd25521e367d46aff197d9b5d66e9e;
    10.1088/0266-5611/30/11/114007 14bef5f5da52c070de068fe7a6cd998f3242acb71a5ff1551397928555908b74;
    10.1111/1467-9868.00294 c4f90f19cf74ab3d2d8b4b63c25b8f10ebbf617e58c34e76ab3c5a8efb3b452e;
    10.1115/1.4007390 546a9a1343399b40bd7fe2b80fdfd1cfd44ef226140a06d402708deb5b55614e;
    10.1137/151005841 2349f95fd5bf1788bba5085d71ce09f0f1c260eab08f4e47f71a744601f024ca;
    10.1140/epjc/s10052-024-12877-5 10024c63eca80e5bfbf1c346237cb7595b59ead3aa185d6219b26abe2df18acc;
    10.1214/09-BA404 4fb433af37e3b62dd38cb619cc39997e914894afcf43928f3c5a9e490d4a57a3;
    10.1371/journal.pone.0119418 b6a001d94340ece5edc59eafbd5bda362b47e0a188b081b9e18080836d124991.
    Three of the first seven Crossref requests returned an empty body and succeeded on retry.
15. Stram et al. 2015's correction read through the PubMed connector (PMC4422742, PMID 25946218, doi
    10.1371/journal.pone.0126041). Its whole text: two sentences that "incorrectly refer" to equations 6 and 7
    "should instead" refer to Eqs 4 and 5, and one in the Discussion to Eq 4; "The publisher apologizes for these
    errors." It changes none of the sentences quoted.
16. Louizos, Welling and Kingma 2018: `https://arxiv.org/pdf/1712.01312` read with the reader, saved
    `reader/604b978bb12d7d5f.pdf`, SHA-256 604b978bb12d7d5f07c6188df091f32efc28319b06d14b8e54dba013d25abfb8 (pages
    headed "Published as a conference paper at ICLR 2018"). Shows: gates are binary ("z_j ∈ {0, 1} ... binary
    "gates" that denote whether a parameter is present"); the hard concrete rests on the binary concrete for "its
    close ties with Bernoulli r.v.s"; group sparsity is "simply share the gate between all of the members of the
    group"; "categorical" occurs once, in the reference list (Jang, Gu and Poole 2016). So the paper gives no
    k-state gate.
17. Block (b) repository readings: `graph/edge_evidence.py:497` "a label's sign is one no gate can flip";
    `graph/sign_evidence.py:22-23` "They state opposite signs for 3,795 regulation edges of the v5 graph, and the
    sign the graph stores is OmniPath's consensus between them"; `docs/study_sheet.md:255` "the edge-gate arms are
    not part of the registered model"; `configs/edge_prior_tiers.csv:2` curated signalling prior 0.9, unit strength
    1.0. Derivation: a 9.122 gate with one claim has states {absent, claim}, costs -log(1-pi) and -log(pi),
    difference log((1-pi)/pi), which is 9.62 (e)'s per-edge cost and `edge_gates.py:229`; at pi 0.9 it is -2.197.
    A gate with k claims has k free logits against 1; two-sign disputes: up to 7,590 against 3,795 (upper bound).
18. Report written in full (`error_offsets_and_contested_gates_2026-12-27.md`). Mechanical check run by script:
    all 27 quotations from Keogh, Stram, the GUM, Pinto and Louizos are word for word in the saved texts (whitespace
    and curly quotes normalised); the three Crossref abstract quotations match. Corrected after the check: the claim
    that "categorical" does not occur in Louizos et al. (it occurs once, in the references); the 2.2-nat check now
    cites the tier file; the Keogh equation is marked as rendered.
    Finished. Owed by others: licence steps and bib entries on Opus (report section 4); the Springer retry; the
    full texts listed in report section 3.
