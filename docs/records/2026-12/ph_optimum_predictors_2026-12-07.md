# Can a published predictor of an enzyme's pH optimum, from sequence or structure, stand in for a missing measurement, and how large is its error? (decision 9.135; Fable pass, 7 December 2026)

Status: a research record, written and verified on Fable (Fable 5.2, `claude-fable-5-2`) on 7 December 2026: a research
pass, an independent check of it by a second Fable pass the same day (verdict "holds with corrections"), and this
record, which applies every correction of the check in place (section 0.3) and adds every item the check lists as
missed where it belongs (section 0.4), each marked "(added by the check of 7 December 2026)". Nothing here is built or
ruled: `docs/open_decisions.md`, the code and the graph are not edited, and sections 5 and 6 are a reading and a list
of questions and options for the owner, not a decision. The repository was read at commit `f79c98c4` (worktree
`land-1204`, read with `git show f79c98c4:<path>`). When this record was begun the worktree also held uncommitted
edits to eleven files, among them row 9.135 of `docs/open_decisions.md` and
`mechanistic_pathway_learning/graph/compartment_ph.py`; while it was being written they were committed by another
session as `6c70cdfa` ("Record 9.135's fallback, curation per protein and starting value (the owner, 7 December
2026)") and `12b44b32`. This record was not rewritten against them: it describes row 9.135 as it stands at
`f79c98c4`, and section 0.1 says in one paragraph what the later commit changes. `docs/references.bib` is the same at
`f79c98c4` and `12b44b32`.
**Note of 8 December 2026.** A second independent check (`ph_optimum_predictors_2026-12-07.check.md`, verdict "holds
with corrections") was applied on 8 December 2026 by a Fable pass (Fable 5.2); every change it made is listed in
section 9, and its log is `ph_optimum_predictors_2026-12-07.fix.progress.md`. Row 9.135 was read again on
`origin/main` at `5a6cd996`: what it holds there beyond `12b44b32` is in the dated note of section 0.1, and the
record's questions are marked against it in section 6. The text of 7 December 2026 about the row is left as it was
written, as history. A recheck of those corrections (`ph_optimum_predictors_2026-12-07.recheck.md`, verdict "fix")
was applied later on 8 December 2026 by a further Fable pass; what it changed is in the last part of section 9.
Working log: `ph_optimum_predictors_2026-12-07.progress.md` beside this file (part A the pass, part B the check, part C
the writing of this record).

Saved pages: at the time of writing they are in the session's scratch directory and not in the repository:
`ph_optimum_1207/pages/C/` (the pass: Europe PMC full-text XML and its plain-text conversions, the Crossref record of
`gado2025machine`, the first Zenodo record page), `ph_optimum_1207/pages/C_consensus_search1.txt` (the pass's Consensus
result list), `ph_optimum_1207/pages/C_repos/` (shallow clones of four providers' source repositories, at the commits
named in section 1; the clones, 1.6 GB, are named by repository and commit and are not kept: a script can fetch
them again), `ph_optimum_1207/work_C/` (the pass's two scripts and their outputs),
`ph_optimum_1207/pages_verify_C/` and `ph_optimum_1207/work_verify_C/` (the check: the second Zenodo record page, three
Consensus result lists, its scripts), and `records_1207/bib_pages_C/` (this record: the Europe PMC, Crossref and
OpenAlex records behind the bibliography entries). Pages read with `experiments/read_public_page.py` have their
address, time and SHA-256 in a `.json` file beside them. The full texts read through Consensus (`gado2025machine`) and
through the PubMed connector's full-text tool (`talley2010ph`, `zhou2026leveraging`) could not be
saved to disk by either pass, and the PubMed abstracts were read in the connector and have no saved copy; quotations
from those three texts therefore rest on the readings of the pass and its checks and on the working log, not on a
saved file. `zhou2026caution`, which the pass and the check of 7 December also read through the connector, has a
saved copy since 8 December 2026: Europe PMC's full-text XML of PMC13619333,
`ph_optimum_predictors_2026-12-07_pages/bd8cdae697b748b7.txt` beside this file, with its address, time and SHA-256
in the `.json` next to it (correction C-3, section 9). That folder also holds the other pages the corrections of 8
December rest on (section 9). `gado2025machine` has a saved copy since the recheck of 8 December 2026 as well: not
the Consensus text, which still could not be saved, but the authors' peer-reviewed accepted manuscript as OSTI, the
US Department of Energy's repository, serves it (`https://www.osti.gov/servlets/purl/2566783`, OSTI ID 2566783; in
that folder as `9abd662474c52cc8.txt`, with the OSTI record `e71612034986ee59.txt`, each with its `.json`). Eleven
of this record's twelve EpHod quotations are in it word for word and the twelfth is not (sections 1.1 and 2; B1,
section 9). Refusals and transient failures are in section 7. No page text addressed to an AI
assistant was reported by
either pass or found in this step.

**No number here was measured on a graph build.** The numbers marked "measured by the pass" or "measured by the check"
were computed on 7 December 2026 from files published by the predictors' authors, each named with its repository and
commit where it is used: the per-enzyme prediction files and the test set in the CatOpt repository
(`github.com/SizheQiu/CatOpt`, commit `b1484efa`, `data/comparison/` and `data/input_data/test_pH.csv`), and the BRENDA
extract in the OphPred repository (`github.com/i-Molecule/optimalPh`, commit `e838ee46`,
`data/datasets/brenda_new.csv`). They are not numbers any paper prints.

Article records and abstracts are according to PubMed, read through the PubMed connector; the DOI of every work is
linked in section 8. How each source was read is marked beside it: **FT** = full text; **AB** = abstract only; **CX**
= text as served by Consensus and not confirmed against the publisher. Every quotation is word for word as the check
confirmed it against the copy named; where the check could not confirm something, that is said beside it. The pass
wrote the sources' symbols in plain characters and the check confirmed the quotations on that footing: "~" stands
for the sources' "∼", "+-" for "±", "10 C" for "10°C" (these three spot-checked against the saved Europe PMC texts
while this record was written), ">=" and "<=" for the inequality signs (confirmed on the Europe PMC text of
`zhou2026caution`, which has
"(≥ 11.5 or ≤ 2.5)", by the check of 8 December 2026 and again when it was applied), and subscripts
and superscripts are written flat (pHopt, R2); reference numbers inside a quoted sentence are kept where the check
restored them and otherwise marked by "[...]". Bibliography
keys are those of `docs/references.bib`; none of the 27 works cited here was in the bibliography at `f79c98c4` (searched
by DOI, PMID, title words and first author), and their entries are in `ph_optimum_predictors_2026-12-07.bib` beside this
file, to be added in the commit that lands this record. Eight of the 27 keys are also staged by a sibling record
of the same day (section 8): seven by `ph_optimum_compartment_tracking_2026-12-07.bib`, and
`sinharoy2026predicting` by `ph_optimum_isozymes_and_brenda_2026-12-07.bib`, which also stages five of the seven
(corrected 8 December 2026, C-8). The keys are the same on purpose, so the files merge to one entry per work; when C-8
was applied the two drafts gave `sinharoy2026predicting` different field forms. That is no longer so (corrected 8
December 2026, B3, section 9): the fix of the isozymes record rewrote this draft at 07:16 UTC that day with settled
entries, and `sinharoy2026predicting`, `gado2025machine`, `zaretckii2024approaching`, `talley2010ph`,
`chan2009evidence` and `butor1995colocalization` are each identical in every draft that holds them; only
`qiu2026response` and `golyshina2006ph` still differ from their twins, in the note.

## 0. Summary

### 0.1 What the repository holds

Row 9.135 of `docs/open_decisions.md` at `f79c98c4`: the encoder centres each enzyme's pH-activity curve on the resting
pH of the compartment it sits in. The row was ruled on 6 December 2026 that this centring is a defect to repair: "An
enzyme with a sourced pH-activity curve takes its own optimum and width; an enzyme with none keeps its compartment's
resting pH as the centre, with S3a's learned width". The learned width is "seeded at 1.5 and held between 0.7 and 2.8
by a bounded transform, the tenth to ninetieth percentile of 71 BRENDA rows over 25 EC numbers". The weight's form is
`w_pH(compartment) = exp(-(delta pH / width) ** 2)` (`mechanistic_pathway_learning/graph/compartment_ph.py`, line 32
at `f79c98c4`).

The question put to the pass concerns the enzyme with no sourced curve: whether a published predictor of the pH
optimum from sequence or structure could supply its centre, and how large the predictor's error is. The pass's brief
gave an objection of the owner's to the compartment rule, that a protein acting in several compartments would be
given several optima. That objection is not in the repository at `f79c98c4` (`git show f79c98c4:docs/open_decisions.md`
holds no such sentence) and is given here as the pass's report describes it.

What the later commit changes (read at `12b44b32`, not relied on in sections 1 to 5). Row 9.135 there carries a ruling
of 7 December 2026 that replaces the compartment's resting pH as the centre for an enzyme with no measured human
optimum: first the same protein measured in another species, failing that an optimum and a width learned per protein
and shared across every compartment the protein acts in, the learned optimum starting at the mean resting pH of the
compartments the protein appears in. The owner's objection is quoted there. So the question a predictor now bears on
is narrower than the one the pass was given: not whether it replaces the compartment rule, but whether it has a
place beside the ruled fallbacks, for example as a starting value. Section 6 is written so that its options can be
read against either state of the row; it proposes no change to what is ruled.

**Note of 8 December 2026 (correction C-1; the paragraph above is left as written).** Row 9.135 was read again on
`origin/main` at `5a6cd996` on 8 December 2026. Beyond what the paragraph above reports, the row there holds:
"**Curation is per protein, not per EC number** (the owner, 7 December 2026: "curate per protein")"; "**The
learned optimum starts at the mean resting pH of the compartments the protein appears in** (the owner, 7 December
2026: "starting value: mean pH across compartments in which it appears")"; "**Those compartments are the
protein's sourced localisation, and Human-GEM's placements of its reactions only where no source localises it** (the
owner, 7 December 2026, asking "what about taking compartments from sourced localization?", then "sourced
localization is fine", and "3 yes" to the fallback)"; and "**The width's start and bounds wait for the curation
pass** (the owner, 7 December 2026: "4 wait for the curation pass"), which reports the widths of the measured pH
curves; the other option put, the per-compartment start of 1.5 and bounds of 0.7 to 2.8 of S3a, was not taken." The
row does not mention a predictor (the word does not occur in it, and the decision log at `5a6cd996` names none of
the predictors of section 1). So the seed of 1.5 and the bounds of 0.7 to 2.8 that section 0.1 quotes and section
4.1 uses are those of the row at `f79c98c4`; they are not ruled for the per-protein width.

### 0.2 Findings

1. **Peer-reviewed predictors exist.** EpHod (`gado2025machine`, *Nature Machine Intelligence* 7(5):716-729, published
   29 April 2025, with a bioRxiv preprint of 22 June 2023) is verified, and at least seven further peer-reviewed
   predictors followed in 2024-2026. (Section 1.)
2. **Their error is about 0.8-0.9 pH units RMSE (0.6-0.65 MAE) on a random test split, against 1.155 for a constant
   guess** of pH 7.2 on the same test set. About 80% of predictions land within 1.0 unit and about 55% within 0.5.
   (Section 3.)
3. **The error is not uniform, and it reads differently from the two sides.** Sorted by the *measured* optimum, the
   four sequence models are off by 1.4-1.8 units RMSE for enzymes measured below 5 and by 1.8-2.2 for enzymes measured
   above 9, with predictions on the neutral side of the measurement. Sorted by the *predicted* optimum, which is the
   direction decision 9.135 would use a predictor in, the spread is about 0.75-0.80 RMSE for a prediction of 7 to 8,
   about 1.0 for a prediction of 6 to 7 (added 8 December 2026, B2, section 9) and 0.9-1.3 for a prediction below 6,
   and three of the four models are close to calibrated while EpHod's extreme
   predictions are too extreme. The asymmetry that matters is that the models miss extremes more than they invent
   them: an acidic prediction is fairly trustworthy, and a prediction near 7 does not rule out an acid or alkaline
   optimum. (Section 3.3 and 3.4; correction C1.)
4. **Inside pH 6-8 no model beats the constant guess by a meaningful margin** (OphPred beats it slightly; correction
   C3). (Section 3.3.)
5. **No source compares a predictor with the rule "centre = resting pH of the compartment"**, and a published
   statement of why not was found: Talley and Alexov could not relate optima to subcellular localisation because their
   proteins with data were mostly extracellular (`talley2010ph`; added by the check of 7 December 2026). The nearest
   published comparisons are with the growth pH of the source organism, which two independent groups found nearly
   uncorrelated with enzyme optima (r = 0.17 and r = -0.17). (Section 4.2.)
6. **No precomputed predictions for the human proteome were found**, so using a predictor means running one. (Section
   1.3.)
7. **The reading** (section 5): a predicted optimum is a property of the protein, so it gives one protein one centre
   in every compartment; it is a defensible prior for the centre and not accurate enough to be treated as a
   measurement. Given a predicted centre, the measured optimum is within about 1 pH unit roughly four times in five.
   The evidence for human enzymes rests on 133 test rows from a random split with 626 human rows in training, three
   of them acidic, so it is thin and likely optimistic.

### 0.3 The check's corrections and where each is applied

The check (`C_predictors.verify.md`; its working log is part B of the log beside this file) found that every source
exists as cited, that every quotation it could re-open is in its source word for word, and that the peer-review
statuses are right. It recomputed every number the pass computed itself (every cell of the table of section 3.3, the
test-set SD of 1.15, the within-protein spread of section 2, and all 18 cells of the weight table of section 4.1) and
all reproduce. It made six corrections and two smaller points. Each is applied here in place:

| | Correction | Applied in |
|---|---|---|
| C1 | "Pulled toward neutral by 1-2 units" is true of enzymes sorted by their measured optimum; it is not true of a prediction in hand, and the pass's conclusion 4 mixed the two | section 0.2, point 3; section 3.3 (heading and readings); section 3.4 (new: the table by predicted optimum); section 4.1; section 5, points 2 and 4 |
| C2 | The CatOpt paper's two sub-range sentences are swapped relative to its own prediction files, and the pass carried the swap | section 3.1; section 4.1 (the row labels of the weight table) |
| C3 | "Inside pH 6-8 no model beats the constant guess" is not right for OphPred | section 0.2, point 4; section 3.3 |
| C4 | The EpHod quotations come from a revised author manuscript inside the Consensus text, not from the typeset version of record | section 1.1 (EpHod row and the note under the table); section 7 |
| C5 | EpHod's released code truncates long sequences; it does not refuse them | section 1.3; section 5, point 5 |
| C6 | The licence of EpHod's data and weights was read on the superseded Zenodo record; the current one is version v2 | section 1.1 (EpHod row); section 1.3 |
| - | The reply of Qiu and Yang was quoted without its reference numbers | section 2, the quotation, now with them |
| - | OphPred's "no correlation" is, in full, "no correlation in terms of Spearman's rank correlation coefficients" | section 4.2 |

### 0.4 What the check found missing and where each is added

| | Item | Added in |
|---|---|---|
| M1 | `talley2010ph` has a free full text, and it says why the compartment rule has not been scored against measured optima; it also grades its own correlation and describes BRENDA optima that reflect the assay pH | section 2 (labels); section 4.2 |
| M2 | `golyshina2006ph`, found by the pass and left out of its report | section 4.2 |
| M3 | pHoptNN's own statement that its residuals show no systematic over- or underestimation | section 3.4; section 5, point 2 |
| M4 | EpHod reports that the "assay at" labels do not change its measured performance; 32% of the human test values are exactly 7.4 or 7.5 | section 2 (labels); section 3.5 |
| M5 | Evidence that the benchmark rewards similarity to training sequences | section 2 (the split) |
| M6 | Sources not in the report: `zhou2026leveraging`, two further predictors (`zhang2026model`, `cai2026joint`), trPHopt's identifier and error (`tao2026structure`), and `wan2024discovery` | section 1.2; section 2 (prospective checks) |

The check also searched for, and did not find, an independent benchmark of the general predictors on enzymes measured
after training, and a precomputed table of predictions for the human proteome (sections 1.3 and 2).

### 0.5 What was found while this record was written

Found while building the bibliography entries on 7 December 2026 (part C of the log); none changes a finding.

1. **The two Briefings in Bioinformatics items on data quality are typed "letter" by Europe PMC** (`zhou2026caution`,
   `qiu2026response`; PubMed types both "Journal Article"). Whether either was refereed is not stated where they were
   read, so under the rule of 2 December 2026 (CLAUDE.md, "A source whose peer review cannot be determined is kept and
   never cited alone") each is kept and never cited alone, and the other is not its second source. The general claim
   they bear on, that the benchmark's labels are noisy and partly wrong, is also carried by `gado2025machine`
   and `talley2010ph`, both peer reviewed, and by the within-protein spread computed in section 2. **The specific
   finding of six inconsistent entries among 28 rests on those two items alone** and is marked so where it is used.
2. **Europe PMC types `zhou2026leveraging` "discussion"**, which agrees with the check's description of it as an
   opinion-style piece. Its review status is likewise not determined; nothing rests on it.
3. **"DeepPH" names two publications by the same three authors**: the ACM-BCB 2025 conference paper the pass listed
   (`wang2025deepph`) and the IEEE JBHI paper the pass listed as "a multimodal range model" (`wang2026learning`), whose
   PubMed abstract names its model DeepPH. Both predict an optimal pH *range*, not a single optimum.
4. **`li2020sequence` is not a general regression.** The pass's report called it "a sequence-embedding regression";
   its PubMed abstract describes a method for one family, glycoside hydrolase GH11, on "125 amino acid sequences with
   optimal pH condition", that decides which of two sequences has the higher optimum with "accuracy 80%". Section 1.2
   says so.
5. **The author order of the two preprints differs between the bioRxiv connector and Consensus** (section 8). They are
   named, not relied on.

## 1. The predictors

### 1.1 Predictors read in full, or at the abstract where marked

All regress a single number, the BRENDA "pH optimum", from sequence (or structure), except where marked. Splits and
errors are quoted from the papers; "EpHod test set" is the 1,971-sequence held-out set of the EpHod Zenodo record.
Licences were read in the LICENSE or README file of a shallow clone of the provider's repository, at the commit named.

| Predictor | Venue, peer review, how read | Training data | Test design | Reported error | Code licence (where read) |
|---|---|---|---|---|---|
| **EpHod** (`gado2025machine`) | Nat Mach Intell 7(5):716-729, peer reviewed (Crossref type journal-article). Not in PubMed or PMC. **CX**: full text read through Consensus by the pass and again by the check (70,100 characters, two parts); see the note under the table for which layer of that text the quotations come from, and for the accepted manuscript saved from OSTI on 8 December 2026, on which eleven of the twelve quotations are confirmed | BRENDA, retrieved 25 May 2022: 9,855 enzymes; pre-training on 1.9 million secreted bacterial proteins labelled with organism growth pH | **Random 20% test (1,971)**; validation clustered at 20% identity; a 999-sequence subset of the test set has <20% identity to training | Headline "a root mean squared error (RMSE) of 1.25 pH units on the held-out test set" (the accepted manuscript's wording; this cell read "RMSE of 1.25 pH units" until 8 December 2026, sixth minor point of the recheck) is **sample-weighted** (acid, neutral, alkaline bins weighted equally). Plain RMSE on the same test set, as later papers report it: 0.895 | MIT (LICENSE in `github.com/beckham-lab/EpHod`, commit `e823cd2f`). Data and weights: "Creative Commons Attribution 4.0 International", read on both versions of the Zenodo deposit: the first (record 8011249) by the pass and **the current one, version v2, 10.5281/zenodo.14252615, which EpHod's README names, by the check** (concept DOI 10.5281/zenodo.8011248) |
| **OphPred** (`zaretckii2024approaching`) | ACS Synth Biol 13(9):3013-3021, peer reviewed; PMID 39197156, PMC11421216. **FT**, Europe PMC | BRENDA, ~3,000 (Nov 2021) and ~10,000 (Mar 2023) proteins | Random, homology (0.2/0.4/0.6), PFAM hold-out, EC hold-out | MAE ~0.7 random and homology; ~0.9 +- 0.4 on held-out PFAM families; 1.1 on hydrolases when trained without hydrolases; on EpHod test set MAE 0.6 | PolyForm Noncommercial 1.0.0 (README of `github.com/i-Molecule/optimalPh`, commit `e838ee46`) |
| **Seq2pHopt** (`qiu2025seq2topt`) | Brief Bioinform 26(2):bbaf114, peer reviewed; PMID 40079266, PMC11904407. **FT**, Europe PMC | EpHod splits | EpHod test set | RMSE 0.88, MAE 0.64, R2 0.42 (a figure caption) | GPL-3.0 (LICENSE in `github.com/SizheQiu/Seq2Topt`, commit `47536787`: "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007"; read 8 December 2026, C-2; on 7 December the clone had timed out) |
| **Venus-DREAM** (`zhang2025deep`) | J Chem Inf Model 65(7):3761-3770, peer reviewed; PMID 40127128, PMC12005191. **FT**, Europe PMC | EpHod splits; retrieves the k nearest labelled enzymes | EpHod test set | RMSE 0.809, MAE 0.578, R2 0.509 (EpHod on the same table: 0.895, 0.657, 0.399) | MIT by the README's statement only (`github.com/zhangliang-sys/Venus-DREAM`, commit `6ca05cf3`, README: "This project is licensed under the MIT License - see the LICENSE file for details."); the repository holds no licence file of its own, only the bundled EpHod baseline's (`baseline/EpHod/LICENSE`); read 8 December 2026, C-2 |
| **CatOpt** (`qiu2025deep`) | ACS Synth Biol 14(12):4897-4906, peer reviewed; PMID 41269167, PMC12723737. **FT**, Europe PMC | EpHod train + validation | EpHod test set | RMSE 0.833, MAE 0.607, R2 0.479 | GPL-3.0 (LICENSE in `github.com/SizheQiu/CatOpt`, commit `b1484efa`) |
| **OpHReda** (`zhang2025advancing`) | J Chem Inf Model 65(11):5411-5423, peer reviewed; PMID 40418030, no PMC copy. **AB** | retrieval-augmented, EpHod-derived | not read | RMSE 0.774 as re-run by the pHoptNN authors on their own test set. Its own abstract gives no RMSE: "OpHReda achieves a 55% improvement in F1-score compared to that of state-of-the-art methods" (PubMed, read 8 December 2026), so the paper's own headline is a classification measure and the 0.774 is not its authors' figure | Not read: **unverified** (no repository address was read by the pass or by any check; the PubMed abstract names none, read again 8 December 2026) |
| **pHoptNN** (`sinharoy2026predicting`) | J Chem Inf Model 66(16):9858-9873, peer reviewed, 24 August 2026; PMID 42670846, PMC13508779. **FT**, Europe PMC | EnzyBase12k: BRENDA 2023.1 (9,537) + UniProt (3,077), 11,615 enzymes with a PDB, AlphaFold2 or AlphaFold3 structure | Random 70/10/20; extra splits at 70/50/20% identity; EC class 4 held out | RMSE 0.588 random; 0.611 at <20% identity; 0.594 on held-out EC 4. EpHod on the same sets: 0.879, 0.883 and 0.878 in the abstract, 0.866 in the body's baseline table (the check's log, step 3) | MIT (LICENSE in `github.com/kuenzelab/pHoptNN`, commit `137effbe`); data 10.5281/zenodo.18405148: the record page (`zenodo.org/records/18405148`, read 8 December 2026, C-2) lists under "Rights" three licences, "Creative Commons Attribution 4.0 International", "Apache License 2.0" and "MIT License", and its description says "This dataset integrates data from multiple sources. Please adhere to the respective licenses", naming CC BY 4.0 for UniProt data and AlphaFold2 models, CC0 1.0 for PDB structures and "AlphaFold3 Models: [CC BY-NC-SA 4.0](https://github.com/google-deepmind/alphafold3) (Non-Commercial, ShareAlike)"; it does not say which of its three files each of the three listed licences covers |
| **GraphEC-pH** (`song2024accurately`) | Nat Commun 15(1):8180, peer reviewed; PMID 39294165, PMC11411130. **FT**, Europe PMC | BRENDA Jan 2023, 4,110 proteins at <25% identity, split by deposit time | 813-enzyme time-split test | A **classifier** (reports AUPR 0.917, F1 0.849), not a pH value | Not read |

Note on the EpHod text (correction C4). The Consensus text is three layers: a revised author manuscript (numbered
superscript references, "Supplementary Figure", and the comparison with OphPred, so written after August 2024), a short
typeset block of the version of record (interpretability methods and the "Reporting summary" line only), and the
preprint of 22 June 2023. Nearly every EpHod quotation in this record is in the first layer. The check found all 12 of
them word for word in that text. The paper is peer reviewed; **what is not confirmed is that the typeset article words
each sentence identically.** The publisher's page was not read by either pass.

**Added 8 December 2026 (B1, section 9).** The recheck of that day found a route no earlier pass had tried: OSTI holds
the article's record (`https://www.osti.gov/api/v1/records?doi=10.1038/s42256-025-01026-6`: OSTI ID 2566783,
`"journal_type":"AM"`, report number NREL/JA-2800-94885) and serves the manuscript's text at
`https://www.osti.gov/servlets/purl/2566783`. Both were read with `experiments/read_public_page.py` by the recheck
(07:43 UTC) and again when it was applied (08:00 UTC; SHA-256 9abd6624...2350 both times) and are saved in
`ph_optimum_predictors_2026-12-07_pages/`. Each page of the text says: "Pursuant to the DOE Public Access Plan, this
document represents the authors' peer-reviewed, accepted manuscript. The published version of the article is available
from the relevant publisher." **Eleven of the twelve EpHod quotations of this record are in that manuscript word for
word** (the record writes 'assay at' and 'clean' where the manuscript has double quotation marks, and its apostrophe in
"Pearson's" is curly); they are the two of section 1.2, the one of section 1.3, the two of the first bullet of section
2, the two on identity and EC classes in section 2, the three on labels in section 2, and the one of section 4.2. **The
twelfth is not in it**: "this is largely dominated by the abundant neutral pHopt values in the data", which section 2
quoted until this correction; the manuscript has no "largely", "MAE" or "mean absolute", so the first layer of the
Consensus text is not this manuscript word for word. Section 2 now quotes the manuscript's own sentence on OphPred. The
manuscript states no reuse licence: its only licence wording is that the US Government retains a licence "to publish or
reproduce the published form of this work, or allow others to do so, for U.S. Government purposes". It is the accepted
manuscript and not the typeset article, so what the paragraph above leaves unconfirmed stays unconfirmed, for all
twelve.

### 1.2 Others found, at the abstract or by name only

- Peer-reviewed, **AB**, all in the same 0.8 band: trPHopt (`tao2026structure`, ACS Synth Biol 15(10):4240-4251, PMID
  42916601, RMSE 0.794; identifier and error added by the check of 7 December 2026); EnzMSA-KAN (`zhang2026model`,
  Biochem Biophys Res Commun 2026, MAE 0.57 and RMSE 0.81 on 1,554 sequences; added by the check of 7 December 2026);
  GERO (`cai2026joint`, Bioinformatics 2026, a joint enzyme-reaction retrieval and optima model whose abstract gives no
  pH error; added by the check of 7 December 2026).
- Named from the search results and not read beyond the abstract: DeepPH (`wang2025deepph`, ACM-BCB 2025, a conference
  paper), its journal successor (`wang2026learning`, IEEE J Biomed Health Inform 2026, the pass's "multimodal range
  model"; both predict a pH range) and AS-pHopt (`song2026asphopt`, Advanced Intelligent Discovery 2026; not in PubMed).
- Two preprints, **not peer reviewed**: EnzOracle (`gao2026enzoracle`, bioRxiv, posted 6 June 2026; its abstract
  reports RMSE 0.781 for the pH optimum) and ACENet (`hu2026acenet`, bioRxiv, posted 14 March 2026; it predicts the
  minimum active pH, not the optimum). Both are within 18 months of posting, so they are kept with a follow-up note in
  the bibliography; nothing here rests on them.
- A family model with a laboratory test (added by the check of 7 December 2026): `wan2024discovery` (Biotechnol
  Biofuels Bioprod 17(1):120, **AB**), a laccase-only model whose two predicted alkaline candidates were then measured.
  It is the only prospective laboratory check the check found, and it is of a family model, not of the general
  predictors.
- **Older methods.** Before 2023 the published methods were acid-versus-alkaline classifiers or family-specific
  models. The 2026 review `qiu2026machine` (Brief Bioinform 27(1):bbag002, PMID 41581118, PMC12832030, **FT**, Europe
  PMC; its authors also wrote Seq2pHopt and CatOpt, so it is not an independent appraisal) says: "Some of the earliest
  ML approaches for pHopt prediction aimed at binary classification of pHopt as alkaline or acidic. For example,
  AcalPred [...] Another early method, Zhang et al., 2009". The two works that sentence names were not read and have
  no bibliography entry; they appear here only inside the quotation. A sequence-embedding method for the GH11 family
  (`li2020sequence`, **AB**, read at the abstract in this step; section 0.5, point 4) and a beta-glucosidase-only
  model (`yan2019predicting`, named only; not in PubMed, review status not determined) appeared in the search and were
  not read by the pass. EpHod's own comparison with biophysical calculations (surface charge balance, isoelectric
  point, PROPKA3 pH of maximum stability) found "EpHod achieved better performance compared with these other
  approaches" and "little or no correlation between the isoelectric point and optimum pH" (`gado2025machine`, CX).

### 1.3 Precomputed predictions for the human proteome: none found

The first EpHod Zenodo record page lists the training data and `saved_models.tar.gz`; the current version (v2,
10.5281/zenodo.14252615, read by the check) holds `README.txt`, `pHopt_data.csv`, `pHenv_data.csv` and
`ESM1v-RLATtr.pt`. The EpHod, CatOpt, OphPred and pHoptNN repositories hold code, test sets and model weights only.
Sources tried: the four repositories, the two Zenodo record pages, a Consensus search and a PubMed search by the pass;
a Consensus search and a web search by the check, which found a Hugging Face mirror and a commercial web server,
neither of them a proteome table (the check's log, step 15). The Zenodo API was closed by robots and was not read.

Running one. EpHod's README gives the cost: "~7 seconds/sequence on a CPU and ~0.1 seconds/sequence on a GPU". **Long
sequences are truncated, not refused** (correction C5): EpHod's method discards sequences "with more than 1,022
residues or fewer than 32 residues" from its *training* data, and its released code
(`pages/C_repos/EpHod/ephod/run.py`, lines 223-227, commit `e823cd2f`) warns that longer sequences "will be truncated"
and predicts from the first 1,022 residues. So a long human enzyme gets a prediction of unknown quality, from outside
the range the model was trained and tested on. pHoptNN's limit of 1,500 residues is likewise a dataset filter in the
paper; its inference code was not checked by either pass.

## 2. What the test designs do and do not show

- **The common benchmark is a random split.** EpHod: "A random selection of 1,971 sequences (20%) was set aside as
  the held-out testing set"; only "A subset of the testing set (999 sequences) was curated to have less than 20%
  identity with training sequences" (`gado2025machine`, CX). Seq2pHopt, CatOpt and Venus-DREAM reuse that test set, so
  their headline numbers include near-homologues of training sequences.
- **The benchmark rewards similarity to training sequences (added by the check of 7 December 2026).** Venus-DREAM's
  Table 1 shows that averaging the five nearest labelled enzymes in embedding space (RMSE 0.872) does better than EpHod
  (0.895) on this test set (`zhang2025deep`), and 24 of the 1,971 test sequences are identical to a training sequence
  under another accession (measured by the check on `test_pH.csv` and `train_pH.csv` of the CatOpt repository, commit
  `b1484efa`). EpHod's authors also say that OphPred "did not sufficiently address imbalances in the pHopt target data,
  resulting in predictions dominated by neutral pH values with lower accuracy on sparse acidic and alkaline pH values,
  as is evidenced by lower sample-weighted R2 scores compared to EpHod" (`gado2025machine`, the accepted manuscript
  saved from OSTI; section 1.1). That sentence replaces, since 8 December 2026 (B1, section 9), the one this bullet
  quoted before, that EpHod's authors answer OphPred's better MAE with "this is largely dominated by the abundant
  neutral pHopt values in the data": the pass and its check read those words in the Consensus text only, they are not in
  the accepted manuscript, and nothing rests on them now. These make the consequence of the random split concrete, and
  they mean the human figures of section 3.5 (626 human rows in training) are likely to be optimistic for a human enzyme
  with no measured relative.
- **Where low-identity or held-out-family numbers are given, the loss is modest to large depending on the
  hold-out.** EpHod: decline with identity "was minimal, with an increase in RMSE of less than 0.12 pH units"; but
  leaving out a whole EC class: "RMSE values ranged from 0.78 to 1.44 pH units when all EC numbers were included in
  training, but excluding sequences from specific EC numbers led to a moderate increase in error, up to 2.48 pH
  units" (these are the weighted RMSE). OphPred: held-out PFAM families "(~0.9) ... we also observed a larger std.
  value (~+-0.4)", and "OphPred-KNN trained on hydrolases achieves a mean absolute error of 0.7 +- 0.1 [...] while
  the nonhydrolase-specific model demonstrated a mean absolute error of 1.1 +- 0.1", which the authors call "a
  limitation of the derived models' application to the novel protein classes" (`zaretckii2024approaching`).
- **pHoptNN's 0.59 is one study, four months old, with no independent replication found.** Its abstract claims
  RMSE 0.611 at <20% identity (`sinharoy2026predicting`). Its dataset overlaps the EpHod training data, which if
  anything favours the sequence baselines it beats, but nobody else has yet re-run it.
- **No independent test on new measurements was found (added by the check of 7 December 2026).** The check searched
  Consensus and PubMed for a benchmark of the general predictors on enzymes measured after training and found none;
  no one outside the authors has tested these models on new measurements. The nearest things are `wan2024discovery`
  (a family model, section 1.2) and `zhou2026leveraging` (Front Microbiol 17:1788098, PMID 42131207, **FT** through
  the PubMed connector by the check; review status not determined, section 0.5), which presents three enzymes "whose
  pH_opt values were accurately predicted by EpHod" (optima 2, about 3.0 and 11.5). They are chosen successes drawn
  from EpHod's own dataset, so they are not a test; the article itself says "experimental validation remains
  indispensable". Its lead author also wrote the "Caution" letter below.
- **The label itself is noisy and partly wrong.**
  - EpHod: "Multiple pHopt entries for the same sequence were replaced with the average value, if the range was less
    than 1.0 pH unit, or else the sequence was discarded", and some labels are single assay conditions: entries
    "annotated as 'assay at' in BRENDA were removed to form a smaller 'clean' testing set of 993 sequences"
    (`gado2025machine`, CX); the pass reads that as about half the test set carrying an "assay at" annotation.
    **EpHod reports that these labels do not change its measured performance (added by the check of 7 December
    2026)**: "EpHod exhibits similar performance on the full dataset and the 'clean' dataset". So for the test set as
    a whole EpHod's own check points away from the pass's worry that assay-pH labels flatter every method; for the
    human rows the worry keeps some support (section 3.5).
  - An earlier and independent account of the same label problem (added by the check of 7 December 2026):
    `talley2010ph` (**FT**, PMC2911520, through the PubMed connector by the check) describes BRENDA optima that "just
    reflected at what pH the experiment was done at".
  - `zhou2026caution` (a letter, "To the Editor,"; Brief Bioinform 27(5):bbag543, PMID 42806276, PMC13619333, **FT**
    through the PubMed connector's full-text tool, by the pass and again by the check; saved from Europe PMC on 8
    December 2026, C-3, where the "[...]" below stands for "for experimental evidence from published literature."):
    "the 28 entries with extreme
    pHopt values (>= 11.5 or <= 2.5) from the EpHod pHopt dataset were cross-checked [...] The pHopt annotations of
    six entries were found notably inconsistent with experimentally determined results", and "the vast majority of
    entries in the full dataset remain unverified". Of the six, two are in the test subset (the letter's Table 1; the
    check's log, step 4; confirmed on the saved text on 8 December 2026, whose Table 1 marks two rows "Testing"). The
    reply `qiu2026response` (PMID 42806278, PMC13619335, **FT**, Europe PMC) confirms five of
    the six and concedes: "Rather than relying on the straightforward extraction of data from established repositories
    such as UniProt [11] and BRENDA [12], we advocate for a more deliberate curation process." Both are letters to the
    editor, not full refereed studies, and their review status is not determined: **the count of six in 28 rests on
    these two items alone** (section 0.5, point 1), while the general point is also carried by the two bullets above
    and the one below.
  - Measured by the pass and reproduced by the check, 7 December 2026, on the BRENDA extract in the OphPred repository
    (`data/datasets/brenda_new.csv`, 10,031 proteins, commit `e838ee46`; outputs
    `work_C/brenda_dup_spread_output.txt` and `work_verify_C/dup.py`): of 1,184 proteins with two or more distinct
    reported optima, the median range is 0.90 pH units, 35% differ by more than 1.0, 21% by 2.0 or more, and the
    pooled within-protein SD is 1.00. Caveat: the lists hold distinct values only, and different values can belong to
    different substrates, reaction directions or assay conditions, so this overstates pure measurement noise. It does
    mean that "the" optimum of a protein is itself uncertain at about the scale of the predictors' error.
- **None of the models takes the assay conditions.** CatOpt: "The neglect of environmental factors influencing enzyme
  pHopt is another shortcoming, such as temperature and ionic strength." (`qiu2025deep`)

## 3. How large the error is, and where

### 3.1 Published figures

CatOpt, on the EpHod test set: "EpHod (R2 = 0.399, RMSE = 0.895), Seq2pHopt (R2 = 0.417, RMSE = 0.881), OphPred (R2 =
0.457, RMSE = 0.85), and CatOpt (R2 = 0.479, RMSE = 0.833)" (a figure caption of `qiu2025deep`). For the extremes the
paper says: "at pHopt < 6, CatOpt had a RMSE of 1.189, close to EpHod (RMSE = 1.180) and lower than OphPred (RMSE =
1.393) and Seq2pHopt (RMSE = 1.375) [...] At pHopt > 8, CatOpt had a RMSE of 1.319, slightly lower than EpHod (RMSE =
1.339) and OphPred (RMSE = 1.331)", and "the prediction accuracy at low and high value ranges will still be relatively
low".

**Those two sub-range sentences are swapped relative to the authors' own prediction files (correction C2).** Measured
by the check, 7 December 2026, on the CatOpt repository's files at commit `b1484efa` (`work_verify_C/recheck.py`): for
a measured optimum above 8 (n = 285) CatOpt 1.189, EpHod 1.180, OphPred 1.393, Seq2pHopt 1.375; and below 6 (n = 218)
CatOpt 1.320, EpHod 1.340, OphPred 1.332, Seq2pHopt 1.407. The four figures the paper gives for "< 6" are the files'
figures for "> 8" to three decimals, and the reverse. The prediction files match the test set row for row (checked on
8 December 2026: by sequence
for CatOpt and Seq2pHopt and by UniProt accession for EpHod, all 1,971 rows in order; the OphPred file carries a row
index only and reproduces its published overall RMSE in that order), so the likelier error is in the paper's text,
unless the paper computed its sub-range figures on other files; this is an inference, not something the authors
state (corrected 8 December 2026, C-6; the text of 7 December read "Either the text or the files are mislabelled;
the check could not tell which."). By the files the RMSE below 6 is 1.32-1.41 and above 8 is 1.18-1.39. The effect on
the reading is
small.

Venus-DREAM: "in highly alkaline conditions (pH > 9) where only 153 training samples are available, EpHod shows
slightly better performance (MAE: 1.492 vs 1.601 +- 0.022)" (`zhang2025deep`). pHoptNN: "most predictions deviating by
less than +- 1 pH unit" (no percentage given; `sinharoy2026predicting`). The review: enzyme optimal temperature and pH
"can be accurately predicted with average errors close to 10 C and 1, respectively" (`qiu2026machine`).

### 3.2 The constant-guess baseline, as published and as derived

OphPred: "5586 (56%) out of 10 031 sequences fall into the [6.0,8.0] pH range. As a consequence, a naive model that
predicts 7.3 pH (the median value) for any protein sequence demonstrates a mean absolute error of ~0.9", against ~0.7
for the model; and when near-median enzymes are removed the model's MAE rises "from 0.7 to 1.4"
(`zaretckii2024approaching`). pHoptNN's dataset: "a median pHopt of 7.50 and a standard deviation of 1.24 pH units"
(`sinharoy2026predicting`), so a constant guess there has RMSE about 1.24 against its 0.59.

Derived by the pass and recomputed by the check: from R2 = 1 - MSE/variance, each of the four RMSE and R2 pairs CatOpt
reports implies a test-set SD of 1.15 (0.833/sqrt(1-0.479) = 1.154; 0.895/sqrt(1-0.399) = 1.154), so the sequence
models cut RMSE by 22-28% relative to a constant.

### 3.3 By the measured optimum: where the models miss

Measured by the pass and reproduced cell by cell by the check, 7 December 2026, from the authors' per-enzyme
prediction files (CatOpt repository, commit `b1484efa`, `data/comparison/` and `data/input_data/test_pH.csv`, the
EpHod test set of 1,971 enzymes with organism names; script `work_C/eval_preds.py`, output
`work_C/eval_preds_output.txt`). It reproduces the published RMSE of EpHod (0.895), OphPred (0.850) and Seq2pHopt
(0.881); CatOpt's file gives 0.837 against the published 0.833. These are not numbers the papers print. "Bias" is
prediction minus measurement.

| Subset (measured optimum) | n | Sequence models: RMSE | bias | within 1.0 | Constant 7.21 (training mean): RMSE | within 1.0 |
|---|---|---|---|---|---|---|
| All | 1,971 | 0.84-0.90 (MAE 0.61-0.66) | ~0 | 77-81% (within 0.5: 52-55%) | 1.155 (MAE 0.85) | 69% |
| below 5 | 67 | 1.43-1.85 | +0.8 to +1.6 | 31-52% | 3.2 | 0% |
| 5 to 6 | 151 | 1.11-1.30 | +0.6 to +0.9 | 50-62% | 1.9 | 0% |
| 6 to 8 | 1,468 | 0.58-0.73 | ~0 | 85-92% | 0.58 | 91% |
| 8 to 9 | 233 | 0.97-1.12 | -0.8 to -1.0 | 53-68% | 1.4 | 12% |
| above 9 | 52 | 1.78-2.23 | -1.4 to -2.1 | 4-33% | 2.7 | 0% |
| *Homo sapiens* | 133 | 0.52-0.55 (MAE 0.38-0.40) | ~0 | 91-94% | 0.78 (MAE 0.50); constant 7.5: RMSE 0.76, MAE 0.40, 89% within 1.0 | 86% |

Readings, with their limits:

- **This table sorts enzymes by what was measured, so it answers "how badly is an enzyme of known extreme optimum
  predicted", not "how far is the truth from a prediction in hand" (correction C1).** Read that way: an enzyme
  measured at an extreme is, on average, predicted on the neutral side of its measurement, and the models still
  recover roughly half of the distance (an enzyme measured at 4 is predicted near 5 to 5.5, not 7.2). Part of this
  measured-side bias is produced by the labels themselves: any imperfect predictor shows it when rows are sorted by a
  noisy measured value, and the extreme labels are where two published letters of undetermined review report errors
  (`zhou2026caution` and `qiu2026response`, section 2; reworded 8 December 2026, C-4, so that the letters' count is
  not used as a premise here). Section 3.4 gives the other direction.
- **In the neutral band no model beats a constant by a meaningful margin (correction C3).** For a measured optimum of
  6 to 8 the constant 7.21 has RMSE 0.584 and MAE 0.481; OphPred has 0.575 and 0.432, so it beats the constant
  slightly; Seq2pHopt (0.618, 0.467) and CatOpt (0.638, 0.473) beat it on MAE and lose on RMSE; EpHod (0.734, 0.534)
  loses on both. This comparison also sorts by the measured value, so it favours a constant by construction.

### 3.4 By the predicted optimum: how far the truth is from a prediction in hand (correction C1)

Decision 9.135 would use a predictor in this direction: an enzyme has no measurement, a number comes out, and the
question is how far the truth is from that number. Measured by the check, 7 December 2026, on the CatOpt authors'
prediction files at commit `b1484efa`, the EpHod test set of 1,971 enzymes (`work_verify_C/recheck.py`). Each cell
gives n, the mean measured optimum, the mean predicted optimum in brackets, and the RMSE. The check's table had no row
for predictions of 6 to 7. That row is added below (8 December 2026, B2, section 9): it was measured that day on the
same files by the pass that applied the second check (`fix_recompute.py`), reproduced by the recheck's script, and
reproduced again, with every other cell of the table, by a third script that shares no code with either
(`fix2_by_predicted.py`; both scripts and their outputs are in the pages folder).

| Predicted optimum | EpHod: n, mean measured, RMSE | OphPred | Seq2pHopt | CatOpt |
|---|---|---|---|---|
| below 5 | 87, 4.85 (predicted 4.15), 1.31 | 31, 4.32 (4.44), 0.95 | 36, 4.64 (4.57), 1.03 | 56, 4.57 (4.34), 0.91 |
| 5 to 6 | 125, 5.83 (5.54), 1.06 | 125, 5.42 (5.58), 0.89 | 121, 5.49 (5.61), 1.00 | 146, 5.71 (5.60), 0.97 |
| 6 to 7 (added 8 December 2026) | 330, 6.85 (6.66), 0.98 | 315, 6.56 (6.60), 1.08 | 378, 6.67 (6.60), 1.05 | 265, 6.57 (6.56), 1.03 |
| 7 to 8 | 1,102, 7.49 (7.51), 0.76 | 1,400, 7.56 (7.51), 0.78 | 1,258, 7.55 (7.49), 0.80 | 1,247, 7.51 (7.58), 0.75 |
| 8 to 9 | 291, 7.91 (8.29), 0.96 | 99, 8.28 (8.21), 0.94 | 169, 8.02 (8.27), 0.92 | 245, 8.06 (8.25), 0.88 |
| 9 and above | 36, 8.93 (9.54), 1.39 | 1 (measured 8.0, predicted 9.58; no RMSE from one enzyme) | 9, 8.93 (9.42), 0.92 | 12, 9.49 (9.28), 1.19 |

Regressing measured on predicted gives slopes of 1.08 (OphPred), 0.97 (Seq2pHopt), 0.90 (CatOpt) and 0.75 (EpHod). So
three of the four models are close to calibrated, and EpHod errs the other way: its extreme predictions are too
extreme (it was trained with a loss that up-weights acid and alkaline enzymes). What follows:

- **A predicted centre is not to be pushed outward.** The measured-side bias of section 3.3 is not a correction to
  apply to a prediction: pushing predictions away from 7 would be wrong for three models and backwards for EpHod.
- **The spread given a prediction is narrowest for a prediction of 7 to 8; away from it the spread is wider, but
  less than section 3.3 suggests** (reworded 8 December 2026, B2, section 9; the heading read "is wider at the
  extremes, but less than section 3.3 suggests", which left out that a prediction of 6 to 7 is as wide as one below
  6). Given a prediction below 6 the RMSE is 0.9-1.3, and given a prediction of 6 to 7 it is 0.98-1.08, against
  0.75-0.80 for a prediction of 7 to 8; not the 1.4-2.2 that the measured-side table shows for the acid and alkaline
  regions. The measured optimum is within 1.0 of the prediction for 66-70% of predictions of 6 to 7 and for 83-85% of
  predictions of 7 to 8.
- **The real asymmetry**: an acidic prediction is fairly trustworthy (of enzymes predicted below 5, only 6-16% are
  measured in 6 to 8), while a neutral prediction does not rule out an extreme optimum, because many truly acid or
  alkaline enzymes are predicted near 7. The models miss extremes more than they invent them.
- These numbers are the check's, from one test set with a random split, and no paper prints them.
- **pHoptNN's own statement about bias (added by the check of 7 December 2026).** The paper says its residuals are
  "symmetrically distributed around zero" and "This indicates the absence of systematic over- or underestimation",
  with "prediction variance increases modestly under alkaline conditions" (`sinharoy2026predicting`). That claim is
  about pooled residuals, not residuals by pH range, and is unreplicated; the measured-side bias of section 3.3 rests
  on four sequence models and does not include pHoptNN, for which no per-enzyme prediction file was read.

### 3.5 Human rows

- The human test rows are narrow: 133 rows, measured mean 7.40, SD 0.76; 626 human rows are in the training set, and
  the split is random, so homologues are likely shared (section 2). Of the 133, 3 are measured below 6, 118 in 6 to 8
  and 12 above 8; outside 6 to 8 (n = 15) the models' RMSE is 0.74-1.21 against 1.91 for a constant 7.5 (the check's
  log, step 11). On all 133 the models do about as well as a constant 7.5 by MAE (0.38-0.40 against 0.40) and better
  by RMSE (0.52-0.55 against 0.76), the gain coming from a handful of enzymes away from neutral.
- The three human test rows measured below 6: gastricsin P20142, measured 2.0, predicted 2.6-4.4;
  alpha-N-acetylgalactosaminidase P17050, measured 5.0, predicted 4.3-6.0; galactosamine-6-sulfatase P34059, measured
  5.6, predicted 6.7-7.0. Three rows are an illustration, not an estimate.
- CatOpt's own acid/alkaline benchmark points the same way for human enzymes: "The host organisms of misclassified
  enzymes were mainly neutrophilic, such as Homo sapiens and Pseudomonas pyrrocinia." (`qiu2025deep`)
- The pass's worry that BRENDA's human optima are often the assay pH, which would pull both the labels and the
  predictions toward 7.4-7.5 and flatter every method in the neutral band: for the test set as a whole EpHod's own
  check points the other way (section 2); for human rows the worry still has support (added by the check of 7
  December 2026): 32% of the 133 human test values are exactly 7.4 or 7.5, against 22% of the whole test set (measured
  by the check on `test_pH.csv`, commit `b1484efa`).

## 4. Comparison with the width range, and with the compartment rule

### 4.1 Against the width

The model's weight is `w = exp(-(delta pH / width)^2)` with the width held to 0.7-2.8 (seed 1.5; row 9.135 at
`f79c98c4`). If the centre is misplaced by d, an enzyme sitting exactly at its true optimum is given
`exp(-(d/width)^2)` instead of 1. Computed by the pass; all 18 cells recomputed by the check. The row labels are
corrected for C1 and C2: they now say which error each d stands for, by the check's tables.

| centre error d | width 0.7 | width 1.5 | width 2.8 |
|---|---|---|---|
| 0.4 | 0.72 | 0.93 | 0.98 |
| 0.6 (typical MAE) | 0.48 | 0.85 | 0.96 |
| 0.85 (typical RMSE overall; 0.75-0.80 for a prediction of 7 to 8) | 0.23 | 0.73 | 0.91 |
| 1.2 (inside the 0.9-1.3 RMSE of a prediction below 6) | 0.05 | 0.53 | 0.83 |
| 1.5 | 0.01 | 0.37 | 0.75 |
| 2.0 (RMSE for an enzyme measured above 9: 1.78-2.23) | 0.00 | 0.17 | 0.60 |

The pass labelled the 1.2 row "RMSE below pH 6" on the CatOpt paper's wording; by the authors' files the RMSE for a
measured optimum below 6 is 1.32-1.41 and above 8 is 1.18-1.39 (section 3.1). So the predictors' typical error is
harmless for a wide curve, noticeable at the seed width, and equal to the whole half-width for a narrow curve. The
0.7-2.8 range describes how wide curves are, not how well their centres are known, so this is a comparison of scale
only; no source makes it.

**Note of 8 December 2026.** The three widths of the table are the S3a seed and bounds of row 9.135 at `f79c98c4`.
On `origin/main` at `5a6cd996` the row says of the per-protein width: "**The width's start and bounds wait for the
curation pass** (the owner, 7 December 2026: "4 wait for the curation pass"), which reports the widths of the
measured pH curves; the other option put, the per-compartment start of 1.5 and bounds of 0.7 to 2.8 of S3a, was not
taken." The table is left as computed; its columns are widths of that order, not the ruled bounds.

### 4.2 Against "centre = compartment resting pH"

No predictor paper tests that rule, and neither pass found a paper that scores it on a set of enzymes with measured
optima and known compartments. What exists:

- **A published statement of why the comparison has not been made (added by the check of 7 December 2026).**
  `talley2010ph` (Proteins 78(12):2699-2706, PMID 20589630, **FT**, PMC2911520, through the PubMed connector by the
  check; the pass read the abstract only): "Our attempts to investigate the distribution of either pH-optima, of
  activity or stability, with respect to the subcellular localization failed. This is because the vast majority of the
  proteins in our dataset with available experimental data are extracellular proteins." Its abstract reports that
  "the pH-optimum of activity [...] is correlated with the pH-optimum of stability [...] on a set of 310 proteins";
  the full text grades that correlation itself: R "about 0.54, indicating some kind of correlation, but a weak one".
- **Organism growth pH is a poor guide to enzyme optima.** EpHod: "567 enzymes in the pHopt dataset that could be
  connected to 97 organisms with pHenv values, with a Pearson's correlation coefficient of 0.17 between pHopt and
  pHenv values" (`gado2025machine`, CX). OphPred, independently: a model trained on growth pH gave "mean absolute
  errors of >= 1.4 for optimal pH data sets and no correlation", which is in full "no correlation in terms of
  Spearman's rank correlation coefficients", and "364 protein sequences that have both the mean growth pH and the
  optimal enzyme pH measured. The Pearson's correlation coefficient between them is -0.17"
  (`zaretckii2024approaching`). CatOpt: "most enzymes in acidophilic microorganisms have pHopt in the range of 6-8,
  just like neutrophilic microorganisms" (`qiu2025deep`). This is about the medium outside a microbe, not a human
  organelle, so it bears on the compartment rule only by analogy: most of those enzymes are intracellular and see a
  near-neutral cytosol.
- **Two published cases of enzymes sitting in a compartment whose pH is far from their optimum**, both **AB**:
  `butor1995colocalization` (J Cell Sci 108(Pt 6):2213-2219) describes two lysosomal enzymes that "both have pH optima
  in the neutral to alkaline range" beside conventional acid hydrolases; and `golyshina2006ph` (Environ Microbiol
  8(3):416-425; added by the check of 7 December 2026, found by the pass and left out of its report): four
  intracellular or cell-bound enzymes of *Ferroplasma acidiphilum* "had pH optima much lower than the mean
  intracellular pH of 5.6". The second is one archaeon and four enzymes, so it is a counter-example to "optimum =
  compartment pH" and not a rate.
- **A compartment average, not a per-enzyme rule**, **AB**: `chan2009evidence` (BMC Biology 7:69) finds the predicted
  pH of maximal stability "averaged over a location, gives a significantly better correlation with subcellular pH than
  does isoelectric point"; the abstract adds "This observation relates to the cumulative properties of proteins, since
  maximal stability for individual proteins follows the bimodal isoelectric point distribution" (the check's log,
  step 9).
- The three works of the two bullets above were read at the abstract only by both passes and belong to the sibling
  records on compartment tracking and on isozymes more than to this one; they are leads here, not findings of this
  pass.
- **What the pass's recomputation adds**: a constant near 7.2-7.5 is what the compartment rule amounts to for the
  cytosol, nucleus and endoplasmic reticulum, and it matches the predictors inside pH 6-8 (section 3.3). The two rules
  part ways for enzymes whose optimum is far from neutral. There a predictor's acidic or alkaline prediction is
  fairly trustworthy when it makes one, and it misses some extremes by predicting near 7 (section 3.4); the
  compartment rule is right or wrong according to whether the enzyme's compartment is the acidic or alkaline one. For
  a lysosomal hydrolase in the lysosome the compartment rule (about 4.5-5) may well be closer than a predictor that
  places it near 7; for the same protein's reaction node in another compartment it is the predictor that stays
  consistent. No source measures which wins overall.

## 5. The reading for decision 9.135

This is the pass's reading with the check's corrections applied; it is not a ruling.

1. **Is there a peer-reviewed predictor?** Yes, several. EpHod (MIT code; data and weights CC BY 4.0 on both Zenodo
   versions) and pHoptNN (MIT code; its data deposit lists CC BY 4.0, Apache 2.0 and MIT, and names CC BY-NC-SA 4.0
   for the
   AlphaFold3 models in it, section 1.1) have verified permissive code licences; OphPred is
   non-commercial (PolyForm Noncommercial 1.0.0); CatOpt is GPL-3.0. Seq2pHopt is GPL-3.0; Venus-DREAM's README says
   MIT and its repository holds no licence file of its own; OpHReda's is **unverified** (section 7; corrected 8
   December 2026, C-2, where on 7 December all three were unverified).
2. **Is it accurate enough to stand in for a measurement?** Not as a measurement. Typical error is 0.6 MAE / 0.85
   RMSE on a random split, with one recent structure-based claim of 0.59 RMSE that has not been replicated; the labels
   it is trained on disagree with themselves by a comparable amount. Enzymes whose measured optimum is acid or
   alkaline are, on average, predicted 1-2 units to the neutral side by the four sequence models, but that is a
   statement about known extremes and not a bias of a prediction in hand (section 3.4, C1); pHoptNN's authors report no
   systematic over- or underestimation in their pooled residuals (M3). As a prior for the centre a predictor is
   defensible, and better than a constant by RMSE everywhere outside a measured optimum of 6-8.
3. **What it does for the objection described in section 0.1.** A predicted optimum is a property of the protein, so
   one protein gets one centre in every compartment its reactions occur in. That removes the implication of several
   optima for one protein. So would any other protein-level rule (a measured value of a close homologue, or the
   resting pH of the protein's primary compartment); this pass did not evaluate those. The check left this point
   unchanged.
4. **What its error would mean for the centre.** As the check rewords it: given a predicted centre, the measured optimum
   is within about 1 pH unit roughly four times in five (about two times in three for a prediction of 6 to 7); the
   spread is about 0.8 RMSE for predictions of 7 to 8, about 1.0 for predictions of 6 to 7 and about 0.9 to 1.3 for
   predictions below 6, and 0.9 to 1.4 on very few enzymes (36, 12 and 9 in three models; the fourth, OphPred, has a
   single such prediction, off by 1.58) for predictions of 9 and above (corrected 8 December 2026, C-7, to the table of
   section 3.4, and again that day, B2 and the recheck's first minor point, section 9, where it read "about 0.8 RMSE for
   predictions near 7"); the prediction is not biased toward 7 as a rule (EpHod overshoots); and a prediction near 7
   leaves a real chance that the enzyme is in fact acid- or alkaline-optimum. At the seed width of 1.5 a 0.85 error
   costs about a quarter of the weight at the true optimum; at the 0.7 floor it costs three quarters (1.5 and 0.7 are
   the S3a start and lower bound of the row at `f79c98c4`, which are not ruled for the per-protein width: the note of 8
   December 2026 in section 4.1). A fixed predicted centre combined with a narrow learned width is therefore the risky
   combination.
5. **Thin or absent evidence, stated plainly.** No precomputed human-proteome predictions were found, so using a
   predictor means running one, and a sequence beyond 1,022 residues is truncated by EpHod's code and predicted from
   outside its tested range (C5). No source compares a predictor with the compartment rule. Human-specific accuracy
   rests on 133 rows. Low-homology accuracy rests on each paper's own split. Two spots are thinner than the pass
   stated (the check): the test is a random split with duplicate sequences and many human relatives in training, and
   no one outside the authors has tested these models on new measurements. Two published letters of undetermined review
   report errors in the benchmark's extreme labels (section 2; section 0.5, point 1; reworded 8 December 2026, C-4).

## 6. For the owner: questions and options

Nothing below is decided. Each is a question the evidence raises, with the options it leaves.

1. **Whether a predictor has any role for an enzyme with no measured optimum.** Options: (a) none, and the centre comes
   from whatever rule row 9.135 holds; (b) a predicted optimum as the centre; (c) a predicted optimum as the starting
   value of a centre that is then learned, so that its error (about 0.8 RMSE for a prediction of 7 to 8, about 1.0 for
   one of 6 to 7, 0.9 to 1.4 at the ends; corrected 8 December 2026, C-7 and B2) costs a starting point and not a fixed
   parameter. Against the row as it stands at `12b44b32` (and at `5a6cd996`, read 8 December 2026), (c) would be an
   alternative to the ruled starting value (the mean resting pH of the protein's compartments) and (b) is not what is
   ruled; neither is proposed here, and no source scores the ruled starting value against a predictor. What the evidence
   says for each: (b) fixes an error of the same size as the 0.7 floor of the width (the S3a lower bound of the row at
   `f79c98c4`, not a ruled bound for the per-protein width: the note of 8 December 2026 in section 4.1, and the mark on
   question 3 below); (c) uses the predictor only where its error is tolerable; (a) loses nothing inside pH 6-8, where
   no model beats a constant by a meaningful margin.
2. **If one is used, which.** EpHod: MIT code, CC BY data and weights, peer reviewed, the most examined, but its
   extreme predictions overshoot (slope 0.75) and it truncates at 1,022 residues. OphPred: closest to calibrated on
   the one test set (slope 1.08) and the only model that beats a constant in the neutral band, but its licence is
   non-commercial, which the owner would need to weigh against the project's licence. CatOpt: GPL-3.0. pHoptNN: MIT
   code, the lowest reported error (0.59), needs a structure per protein, four months old and unreplicated; its data
   deposit lists CC BY 4.0, Apache 2.0 and MIT and names CC BY-NC-SA 4.0 for its AlphaFold3 models (section 1.1;
   corrected 8 December 2026, C-2). Seq2pHopt, read on 8 December 2026, is GPL-3.0 like CatOpt, by the same
   authors. Whether an ensemble is wanted is a further option no source tests.
3. **Whether the uncertainty of a predicted centre should be carried**, for example by not letting the width of such
   an enzyme fall to its floor, since section 4.1 shows a predicted centre with a narrow width is the risky
   combination. No source bears on how; this is the pass's inference from the scale comparison.
4. **Whether a neutral prediction is to be trusted less than an acidic one for proteins annotated to an acidic
   compartment.** The check's asymmetry (section 3.4) says a prediction near 7 does not rule out an extreme optimum.
   An option is to flag proteins whose prediction is near 7 while their compartment is acidic or alkaline, for manual
   curation, instead of taking either number.
5. **Whether the thin human evidence is enough, or a check is wanted first.** An option that needs no new source:
   score the candidate predictors against the measured optima the project curates for row 9.135 (the sourced optima
   are owed before the build), which would be the first test of these models on human enzymes chosen without regard
   to the benchmark. A second: read the full text of `zhang2025advancing` and the licences marked unverified before
   any choice among models.
6. **Whether the two items of undetermined review may carry the "six in 28" count** in any later document, or whether
   that count is dropped and the label problem rests on `gado2025machine`, `talley2010ph` and the computed
   within-protein spread alone (section 0.5, point 1).

**Marked 8 December 2026 against row 9.135 on `origin/main` at `5a6cd996` (correction C-1). None of the six
questions is ruled there, and none is answered here.** The marks below repeat the row and rule nothing; the
questions above are left as written.

- Question 1: the row names no predictor. What it rules for an enzyme with no measured human optimum is "first, the
  same protein measured in another species. Failing that, an optimum and a width learned per protein and shared
  across every compartment the protein acts in", and "**The learned optimum starts at the mean resting pH of the
  compartments the protein appears in**", those compartments being "the protein's sourced localisation, and
  Human-GEM's placements of its reactions only where no source localises it". So the ruled fallbacks leave a
  predictor no place unless the owner gives it one; whether to give it one is still the owner's question.
- Question 3: the floor it refers to is no longer a ruled value for these enzymes: "**The width's start and bounds
  wait for the curation pass** (the owner, 7 December 2026: "4 wait for the curation pass")", and the S3a start of
  1.5 and bounds of 0.7 to 2.8 "was not taken". The question is not ruled.
- Question 5: the row now says "**Curation is per protein, not per EC number** (the owner, 7 December 2026:
  "curate per protein")", and its status cell lists as owed before the build "the curation pass on Fable (measured
  optima, localisations and pH-curve widths per protein)". Of the licences the second option names, Seq2pHopt's and
  Venus-DREAM's were read on 8 December 2026 (section 1.1); OpHReda's is still unverified.
- Questions 2, 4 and 6: nothing in the row bears on them. On question 6 the check of 8 December 2026 puts the same
  question to the owner (whether a count resting on two works of undetermined review may stay in a record when it is
  flagged as resting on them); until it is answered the count is kept only where the letters are described (section
  0.5, point 1, and section 2) and is not used as a premise (sections 3.3 and 5).
- Row 9.165 (the single held-out draw removed in favour of cross-validation) was read at the same commit; it does
  not bear on any question here.

## 7. Sources that failed, gaps, and what could not be confirmed

Failures, and what was done:

- `api.crossref.org`: robots file answered 429 once to the pass (transient); the same address was read on the second
  request.
- `zenodo.org/api/records/8011249`: disallowed by robots; respected. The public record pages of both versions were
  read instead.
- `api.github.com` and `github.com` pages: HTTP 403 to the reader. Licences were read from LICENSE or README files in
  shallow git clones of the providers' repositories (commits named in section 1.1). On 7 December the Seq2Topt clone
  timed out
  and Venus-DREAM and OpHReda were not cloned. On 8 December 2026 the check cloned `github.com/SizheQiu/Seq2Topt`
  (commit `47536787`; GPL-3.0, its LICENSE file) and `github.com/zhangliang-sys/Venus-DREAM` (commit `6ca05cf3`; MIT
  by the README's statement, with no licence file of its own in the repository), so those two are read (C-2; copies
  of the LICENSE, the README and the repository's file list are in `ph_optimum_predictors_2026-12-07_pages/`).
  OpHReda's licence is still **unverified**: no repository address was read for it by any pass, and its paper was
  read at the abstract only (no PMC copy).
- Europe PMC full text for PMC13619333 timed out for the pass (transient); the letter was read through the PubMed
  connector's full-text tool. Requested again on 8 December 2026 by the check, the same address answered and the text
  is saved (C-3).
- EpHod's version of record is not in PMC; it was read through Consensus. The publisher's page was not read.
  Requested on 8 December 2026 by the check of this record and again when the check was applied (C-5): the
  publisher's page (`www.nature.com/articles/s42256-025-01026-6`) is closed to automated readers by the site's robots
  file, a refusal that is respected; Europe PMC holds no record under the article's DOI (search, 0 hits) and only
  the record of the 2023 preprint (PPR679815, marked `"inEPMC":"N"`; the saved search is `61cc5fbbf1b16853.txt` in
  the pages folder), whose full-text address answered HTTP 500
  three times that day and then timed out (07:10 UTC; all transient by the rule, and the preprint is not the typeset
  article in any case). The address
  for the owner to open is https://doi.org/10.1038/s42256-025-01026-6.
  A further route, tried by no pass before the recheck of 8 December 2026, answered (B1): OSTI serves the authors'
  peer-reviewed accepted manuscript (`https://www.osti.gov/servlets/purl/2566783`, OSTI ID 2566783; read by the
  recheck at 07:43 UTC and again at 08:00 UTC when it was applied, saved in the pages folder). Eleven of the twelve
  quotations are confirmed on it; it is not the typeset article, and it states no reuse licence (section 1.1).
  Supplementary figures (per-category RMSE, the OphPred comparison) were not available and are cited only as the main
  text describes them.

Not confirmed:

- That the typeset version of record of `gado2025machine` words each quoted sentence as the Consensus text does (C4).
  Since 8 December 2026 eleven of the twelve quotations are confirmed word for word on the accepted manuscript saved
  from OSTI, and the twelfth, absent from it, is no longer relied on (B1; sections 1.1 and 2). The typeset wording is
  still unconfirmed for all of them.
- Which of the CatOpt paper's text and its prediction files is mislabelled for the sub-ranges below 6 and above 8 (C2),
  as a statement of the authors; section 3.1 gives the likelier reading only (C-6 of 8 December 2026).
- pHoptNN's inference-time treatment of sequences longer than 1,500 residues (C5), its behaviour by pH range (M3), and
  which of the three licences its data deposit lists covers which of its files (section 1.1; C-2 of 8 December 2026).
- The review status of `zhou2026caution`, `qiu2026response`, `zhou2026leveraging`, `yan2019predicting` and
  `song2026asphopt`, and whether `wang2025deepph` had programme-committee review; none was read where it is stated.
- Quotations from the three texts that could not be saved (`gado2025machine`, `talley2010ph` and
  `zhou2026leveraging`; the note under "Saved pages" above) cannot be re-checked
  against a file; each was read twice, by the pass and by the check, and the three quotations of `talley2010ph` a
  third time by the check of 8 December 2026 (`zhou2026caution` left this list on 8 December 2026, C-3). Since the
  recheck of 8 December 2026 the eleven confirmed quotations of `gado2025machine` can be re-checked against a file,
  the accepted manuscript saved from OSTI (B1); the Consensus text itself is still not saved.
- The quotation from `chan2009evidence` beginning "This observation relates" and the count "two are in the test
  subset" for `zhou2026caution` are from the check's working log, not from its report (the count has since been
  confirmed on the saved text, 8 December 2026; section 2).

Gaps:

- No independent benchmark of the general predictors on enzymes measured after training was found.
- `zhang2025advancing` (OpHReda), `tao2026structure`, `zhang2026model`, `cai2026joint`, `wang2025deepph`,
  `wang2026learning`, `song2026asphopt`, `li2020sequence`, `wan2024discovery`, `butor1995colocalization`,
  `golyshina2006ph` and `chan2009evidence` were read at the abstract or by name only in this pass and its check.
- The calibration by predicted value (section 3.4) covers four sequence models on one test set; pHoptNN, Venus-DREAM
  and OpHReda published no per-enzyme prediction files that either pass read.
- The human-row figures are from a random split with 626 human rows in training.

## 8. Sources, with how each was read

According to PubMed for every work with a PMID; the others from Crossref confirmed against OpenAlex, or from the
bioRxiv record, as each entry's note says. Keys marked * are also staged, with the same key, by
`ph_optimum_compartment_tracking_2026-12-07.bib`; the key marked + by
`ph_optimum_isozymes_and_brenda_2026-12-07.bib`, which
also stages the * keys other than `qiu2026response` and `golyshina2006ph` (added 8 December 2026, C-8).

| Key | Work | Identifier | Read | Review |
|---|---|---|---|---|
| `gado2025machine` * | Gado et al. 2025, Nat Mach Intell 7(5):716-729 | [10.1038/s42256-025-01026-6](https://doi.org/10.1038/s42256-025-01026-6) | CX (full text through Consensus, twice); the accepted manuscript saved from OSTI, 8 December 2026 | peer reviewed |
| `zaretckii2024approaching` * | Zaretckii et al. 2024, ACS Synth Biol 13(9):3013-3021 | PMID 39197156, [10.1021/acssynbio.4c00465](https://doi.org/10.1021/acssynbio.4c00465) | FT, Europe PMC | peer reviewed |
| `qiu2025seq2topt` | Qiu et al. 2025, Brief Bioinform 26(2):bbaf114 | PMID 40079266, [10.1093/bib/bbaf114](https://doi.org/10.1093/bib/bbaf114) | FT, Europe PMC | peer reviewed |
| `zhang2025deep` | Zhang et al. 2025, J Chem Inf Model 65(7):3761-3770 | PMID 40127128, [10.1021/acs.jcim.4c02291](https://doi.org/10.1021/acs.jcim.4c02291) | FT, Europe PMC | peer reviewed |
| `qiu2025deep` | Qiu et al. 2025, ACS Synth Biol 14(12):4897-4906 | PMID 41269167, [10.1021/acssynbio.5c00679](https://doi.org/10.1021/acssynbio.5c00679) | FT, Europe PMC | peer reviewed |
| `zhang2025advancing` | Zhang et al. 2025, J Chem Inf Model 65(11):5411-5423 | PMID 40418030, [10.1021/acs.jcim.5c00526](https://doi.org/10.1021/acs.jcim.5c00526) | AB | peer reviewed |
| `sinharoy2026predicting` + | SinhaRoy et al. 2026, J Chem Inf Model 66(16):9858-9873 | PMID 42670846, [10.1021/acs.jcim.6c01482](https://doi.org/10.1021/acs.jcim.6c01482) | FT, Europe PMC | peer reviewed |
| `song2024accurately` | Song et al. 2024, Nat Commun 15(1):8180 | PMID 39294165, [10.1038/s41467-024-52533-w](https://doi.org/10.1038/s41467-024-52533-w) | FT, Europe PMC | peer reviewed |
| `qiu2026machine` | Qiu et al. 2026, Brief Bioinform 27(1):bbag002 (review) | PMID 41581118, [10.1093/bib/bbag002](https://doi.org/10.1093/bib/bbag002) | FT, Europe PMC | peer reviewed (typed Review); not independent of Seq2pHopt and CatOpt |
| `zhou2026caution` | Zhou and Fang 2026, Brief Bioinform 27(5):bbag543 (letter) | PMID 42806276, [10.1093/bib/bbag543](https://doi.org/10.1093/bib/bbag543) | FT, PubMed connector; Europe PMC text saved 8 December 2026 | not determined; never cited alone |
| `qiu2026response` * | Qiu and Yang 2026, Brief Bioinform 27(5):bbag537 (reply) | PMID 42806278, [10.1093/bib/bbag537](https://doi.org/10.1093/bib/bbag537) | FT, Europe PMC | not determined; never cited alone |
| `talley2010ph` * | Talley and Alexov 2010, Proteins 78(12):2699-2706 | PMID 20589630, [10.1002/prot.22786](https://doi.org/10.1002/prot.22786) | FT, PubMed connector (the check) | peer reviewed |
| `chan2009evidence` * | Chan and Warwicker 2009, BMC Biol 7:69 | PMID 19849832, [10.1186/1741-7007-7-69](https://doi.org/10.1186/1741-7007-7-69) | AB (in this pass and its check) | peer reviewed |
| `butor1995colocalization` * | Butor et al. 1995, J Cell Sci 108(Pt 6):2213-2219 | PMID 7673341, [10.1242/jcs.108.6.2213](https://doi.org/10.1242/jcs.108.6.2213) | AB | peer reviewed |
| `golyshina2006ph` * | Golyshina et al. 2006, Environ Microbiol 8(3):416-425 | PMID 16478448, [10.1111/j.1462-2920.2005.00907.x](https://doi.org/10.1111/j.1462-2920.2005.00907.x) | AB | peer reviewed |
| `zhou2026leveraging` | Zhou et al. 2026, Front Microbiol 17:1788098 | PMID 42131207, [10.3389/fmicb.2026.1788098](https://doi.org/10.3389/fmicb.2026.1788098) | FT, PubMed connector (the check) | not determined (Europe PMC: "discussion"); nothing rests on it |
| `zhang2026model` | Zhang et al. 2026, Biochem Biophys Res Commun 829:154159 | PMID 42314541, [10.1016/j.bbrc.2026.154159](https://doi.org/10.1016/j.bbrc.2026.154159) | AB | peer reviewed |
| `cai2026joint` | Cai et al. 2026, Bioinformatics 42(10):btag764 | PMID 42865019, [10.1093/bioinformatics/btag764](https://doi.org/10.1093/bioinformatics/btag764) | AB | peer reviewed |
| `tao2026structure` | Tao et al. 2026, ACS Synth Biol 15(10):4240-4251 | PMID 42916601, [10.1021/acssynbio.6c00421](https://doi.org/10.1021/acssynbio.6c00421) | AB | peer reviewed |
| `wan2024discovery` | Wan et al. 2024, Biotechnol Biofuels Bioprod 17(1):120 | PMID 39261970, [10.1186/s13068-024-02566-6](https://doi.org/10.1186/s13068-024-02566-6) | AB | peer reviewed |
| `li2020sequence` | Li et al. 2020, BMC Bioinformatics 21(1):512 | PMID 33167861, [10.1186/s12859-020-03851-5](https://doi.org/10.1186/s12859-020-03851-5) | AB (this step) | peer reviewed |
| `wang2026learning` | Wang, Liang and Bai 2026, IEEE J Biomed Health Inform (ahead of print) | PMID 42672019, [10.1109/JBHI.2026.3729250](https://doi.org/10.1109/JBHI.2026.3729250) | AB | peer reviewed |
| `wang2025deepph` | Wang, Liang and Bai 2025, ACM-BCB 2025 (conference) | [10.1145/3765612.3767252](https://doi.org/10.1145/3765612.3767252) | named only | conference paper; review not read |
| `song2026asphopt` | Song et al. 2026, Advanced Intelligent Discovery | [10.1002/aidi.202600002](https://doi.org/10.1002/aidi.202600002) | named only | not determined; nothing rests on it |
| `yan2019predicting` | Yan and Wu 2019, J Biomed Sci Eng | [10.4236/jbise.2019.127027](https://doi.org/10.4236/jbise.2019.127027) | named only | not determined; nothing rests on it |
| `gao2026enzoracle` | EnzOracle, bioRxiv, posted 6 June 2026 | [10.64898/2026.06.02.729708](https://doi.org/10.64898/2026.06.02.729708) | AB (bioRxiv record) | **not peer reviewed**; recheck due 6 December 2027 |
| `hu2026acenet` | ACENet, bioRxiv, posted 14 March 2026 | [10.64898/2026.03.11.711222](https://doi.org/10.64898/2026.03.11.711222) | AB (bioRxiv record) | **not peer reviewed**; recheck due 14 September 2027 |

Data deposits and code repositories named above are not bibliography entries: Zenodo 10.5281/zenodo.8011249 (EpHod,
first version), 10.5281/zenodo.14252615 (EpHod, v2), 10.5281/zenodo.18405148 (EnzyBase12k), and the four repositories
with their commits in section 1.1, with the two cloned on 8 December 2026 for their licences
(`github.com/SizheQiu/Seq2Topt`,
commit `47536787`, and `github.com/zhangliang-sys/Venus-DREAM`, commit `6ca05cf3`).


## 9. Corrections after the check (8 December 2026)

Applied on 8 December 2026 by a Fable pass (Fable 5.2, `claude-fable-5-2`) that did not write the record or the check.
The check is `ph_optimum_predictors_2026-12-07.check.md` beside this file (verdict "holds with corrections", nine
corrections C-1 to C-9; these are written with a hyphen to keep them apart from C1 to C6 of the check of 7 December).
Each finding was checked against its source again before the record was changed; the log is
`ph_optimum_predictors_2026-12-07.fix.progress.md`, the record as it stood before these edits is in the session's
scratch directory (`fable_queue_1208/S5-C_round2_prefix/`), and the pages the corrections rest on are in
`ph_optimum_predictors_2026-12-07_pages/` beside this file. The check's findings were all found right, apart from two
clauses noted under C-2 and C-9 and under the report. No correction changes a finding of section 0.2. Nothing here is
a ruling, and no question of section 6 is answered.

| | The check's finding | What was re-read on 8 December 2026 | What was changed, and where |
|---|---|---|---|
| C-1 | Section 0.1's account of the later commit was read at `12b44b32`, and `main` has moved | `docs/open_decisions.md` on `origin/main` at `5a6cd996`, rows 9.135 and 9.165, and `compartment_ph.py` there; a search of the whole log for a predictor's name (none) | Dated notes that quote the row, with the text of 7 December left as history: the Status paragraph; section 0.1; section 4.1 (the seed 1.5 and bounds 0.7 to 2.8 are those of the row at `f79c98c4`, and the row now says the per-protein width's start and bounds "wait for the curation pass" and that the S3a values "was not taken", which the check did not carry to section 4.1); section 6 (marks after the six questions, and `5a6cd996` named beside `12b44b32` in question 1). None of the six questions is ruled in the row |
| C-2 | Two code licences called unverified have been read; pHoptNN's data deposit lists three licences | The check's clones: `Seq2Topt` at `47536787` (LICENSE: "GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007") and `Venus-DREAM` at `6ca05cf3` (README: "This project is licensed under the MIT License - see the LICENSE file for details."; 42 tracked files, the only licence file being `baseline/EpHod/LICENSE`); both repository addresses are in the papers' saved Europe PMC texts; the saved Zenodo page of record 18405148 | Section 1.1 (the cells of Seq2pHopt, Venus-DREAM, OpHReda and pHoptNN); section 5, point 1; section 6, question 2; section 7 (the licence bullet and the pHoptNN line of "Not confirmed"); section 8 (the two repositories). **Beyond the check:** the Zenodo page's description has a "Licensing" passage that names licences by source, among them "AlphaFold3 Models: [CC BY-NC-SA 4.0](https://github.com/google-deepmind/alphafold3) (Non-Commercial, ShareAlike)"; this is added to the pHoptNN cell and to sections 5 and 6, since a non-commercial part bears on question 2 |
| C-3 | `zhou2026caution` can be saved and is; the inequality signs are confirmed | The saved Europe PMC full-text XML of PMC13619333 (SHA-256 recomputed and equal to the one recorded): `article-type="letter"`, "To the Editor,", both quotations word for word with "(≥ 11.5 or ≤ 2.5)", the words the record's "[...]" stands for, Table 1 with two rows marked "Testing", and the CC BY sentence | The Status paragraph (three unsaved texts, not four; the signs confirmed); section 2 (how the letter was read; "two are in the test subset" confirmed on the file); section 7 (three lines); section 8 (the letter's row). The record's quotation stops at "experimentally determined results", where the letter's sentence goes on "(Table 1), spanning the training, validation and test subsets."; it is left as it is |
| C-4 | The count "six in 28" rests on two works of undetermined review and is used as a premise in sections 3.3 and 5 | CLAUDE.md, "A source whose peer review cannot be determined is kept and never cited alone"; the three places the record uses the count | Sections 3.3 and 5 (point 5) reworded as the check proposes, so that the count stands only where the letters are described (section 0.5, point 1, and section 2) and in question 6. Whether a flagged count may stay at all is the owner's question (below) |
| C-5 | What was tried for the typeset wording of `gado2025machine` | Requested again with `experiments/read_public_page.py`: the publisher's page is disallowed by the site's robots file (a refusal, respected); Europe PMC's search for the article's DOI returns no record; the full-text address of the preprint's record PPR679815 answered HTTP 500 to the check and twice to this pass, and then timed out (all transient; that record is marked `"inEPMC":"N"`) | Section 7 (the EpHod bullet, with the address for the owner). The first item of "Not confirmed" stands |
| C-6 | Which of CatOpt's text and files is mislabelled can be narrowed | Own script on the CatOpt clone at `b1484efa` (`fix_recompute.py` and its output in the pages folder): the CatOpt and Seq2pHopt prediction files match `test_pH.csv` by sequence on all 1,971 rows in order; the eight sub-range figures reproduce. **Beyond the check:** the EpHod file carries the UniProt accession and matches by accession on all 1,971 rows, so its order is confirmed directly too | Section 3.1 (the sentence replaced, with its earlier wording quoted); section 7 ("Not confirmed") |
| C-7 | (a) the constant's RMSE is 1.15 in two places and 1.16 in one; (b) "about 1.0-1.3 for predictions below 6 or above 9" does not match the table of section 3.4 | Same script: training mean 7.2148, constant RMSE 1.1550; by predicted value the cells are 0.89 to 1.31 below 6 and 0.92 to 1.39 at 9 and above on 36, 12, 9 and 1 enzymes; every cell of the table of section 3.4 reproduces | (a) "1.155" in section 0.2, point 2, and in the table of section 3.3; the "1.15" of sections 0.3 and 3.2 is the test-set SD derived from the papers' R2 (1.154) and is left. (b) Section 5, point 4, and the same range in section 6, question 1, which the check did not list |
| C-8 | `sinharoy2026predicting` is also staged by the isozymes draft, in another form | The keys of this draft and of the four sibling drafts of 7 and 8 December: seven shared with the compartment-tracking draft, six with the isozymes draft (five of them among the seven), none with the other two, none in `docs/references.bib` at `5a6cd996`; the two entries for the key | The Status paragraph ("Eight of the 27 keys"); section 8 (the key marked +). The bibliography draft itself was not changed by that pass. It was not, however, the draft of 7 December any more: the fix of the isozymes record had rewritten it at 07:16 UTC on 8 December 2026 with settled entries, after the copy that pass compared against was taken (B3 below) |
| C-9 | The clones are 1.6 GB and are not to be committed | The size of `ph_optimum_1207/pages/C_repos/` (1.6 GB) | The Status paragraph ("named by repository and commit and are not kept"). The phrase the check quotes, "to be moved with this record", is not in the record; the clause is added all the same |

Measured while applying C-7 and, when this paragraph was written, not added to the table of section 3.4, which
then had no row for predictions of 6 to 7 (it has one since the recheck, B2 below):
on the same files a prediction of 6 to 7 has RMSE 0.98 (EpHod, n = 330), 1.08 (OphPred, n = 315), 1.05 (Seq2pHopt,
n = 378) and 1.03 (CatOpt, n = 265), against 0.75 to 0.80 for a prediction of 7 to 8. So "about 0.8 near 7", which
section 5 still said when this was written (sections 0.2 and 6 already said "7 to 8"; corrected under B2 below),
holds for predictions of 7 to 8 and not for those just below 7. Measured on 8 December 2026 on
the CatOpt repository's files at commit `b1484efa`, not on a graph build; one script when this was written, since
reproduced by the recheck's script and by a third (B2 below).

Still open after these corrections (none is new):

1. For the owner, from the check: whether a count that rests on two works of undetermined review alone ("six of 28
   extreme entries inconsistent") may stay in a record when it is flagged as resting on them, or is dropped until a
   refereed source or a check of the six entries carries it (this record's question 6).
2. For the owner, from the check: whether a predictor has any place beside the fallbacks ruled on 7 December 2026
   (this record's question 1; the row is silent).
3. For the owner, raised by C-2: whether Venus-DREAM's README statement, with no licence text in the repository,
   counts as a verified licence. It is recorded here as "MIT by the README's statement only", not as verified.
4. Not confirmed: the typeset wording of `gado2025machine` (C-5); which of CatOpt's text and files is wrong, as a
   statement of the authors (C-6); OpHReda's licence; which licence covers which file of the pHoptNN data deposit;
   the review status of the works section 7 lists.
5. `gado2025machine` (Consensus), `talley2010ph` and `zhou2026leveraging` (the PubMed connector) still have no saved
   copy. (Since the recheck of 8 December 2026 this is no longer true of `gado2025machine`: its accepted manuscript
   is saved from OSTI, B1 below. The other two still have none.)

### Corrections after the recheck (8 December 2026, later the same day)

Applied on 8 December 2026 by a further Fable pass (Fable 5.2, `claude-fable-5-2`) that wrote neither the record, nor
its checks, nor the corrections above. The recheck is `ph_optimum_predictors_2026-12-07.recheck.md` beside this file
(round 1, verdict "fix": three blocking findings, B1 to B3, and six minor points, here m1 to m6 in its order). Each
finding was checked against its source again before anything was changed, and all nine were found right; none is
disputed. The log is the "Round 2" part of `ph_optimum_predictors_2026-12-07.fix.progress.md`; the record and its
companions as they stood before these edits are in the session's scratch directory
(`fable_queue_1208/S5-C_round2_prefix/`, with the copy taken before the first corrections in its subfolder
`before_fix1/`). No correction changes a finding of section 0.2 (point 3 gains one clause), nothing here is a ruling,
and no question of section 6 is answered. No number below was measured on a graph build: the figures are from the
CatOpt repository's files at commit `b1484efa`, measured on 8 December 2026.

| | The recheck's finding | What was re-read on 8 December 2026 | What was changed, and where |
|---|---|---|---|
| B1 | One of the twelve EpHod quotations is not in the peer-reviewed accepted manuscript; OSTI holds that manuscript and no pass had tried it, so "no saved copy" and the routes tried were out of date | Both OSTI addresses requested again with `experiments/read_public_page.py` at 08:00 UTC (the record, `"article_type":"Accepted Manuscript"`, OSTI ID 2566783; the text, 100,740 bytes, SHA-256 9abd6624...2350, equal to the recheck's copy of 07:43 UTC). Own script (`fix2_ephod_quotes.py` and its output in the pages folder): eleven quotations word for word; "this is largely dominated by the abundant neutral pHopt values in the data" absent, with no "largely", "MAE" or "mean absolute" anywhere in the text; the manuscript's sentence on OphPred; the statement on every page that it is the authors' peer-reviewed accepted manuscript; no reuse licence, only the US Government's retained licence | Section 2 (the quotation replaced by the manuscript's sentence, the earlier one kept beside it as read in the Consensus text only and no longer relied on); the Status paragraph; section 1.1 (the EpHod row and a dated paragraph under the note on the EpHod text); section 7 (the EpHod bullet and two lines of "Not confirmed"); section 8 (the EpHod row); item 5 of the list above. The two OSTI pages, with their `.json`, are in the pages folder. The typeset wording stays unconfirmed |
| B2 | Section 5, point 4, still said "about 0.8 RMSE for predictions near 7" while this section reported about 1.0 for predictions of 6 to 7; the table of section 3.4 had no such row; "wider at the extremes" needed qualifying | A third script, standard library only (`fix2_by_predicted.py` and its output in the pages folder), on the CatOpt clone at `b1484efa`: every cell of the table of section 3.4 reproduces; predictions of 6 to 7: n = 330, 315, 378, 265, mean measured 6.85, 6.56, 6.67, 6.57 (predicted 6.66, 6.60, 6.60, 6.56), RMSE 0.98, 1.08, 1.05, 1.03; predictions of 7 to 8: 0.76, 0.78, 0.80, 0.75; below 6 pooled: 1.16, 0.90, 1.01, 0.95; within 1.0 of the prediction 66-70% for 6 to 7 and 83-85% for 7 to 8 | Section 5, point 4; section 3.4 (the sentence before the table, the row "6 to 7", the bullet reworded with its earlier heading quoted); section 0.2, point 3, and section 6, question 1 (the 6-to-7 figure added beside "7 to 8"); the paragraph on predictions of 6 to 7 above (what it said of sections 0.2 and 6, and "one script") |
| B3 | The bibliography draft was not byte-identical to the copy taken before the first corrections: the fix of the isozymes record rewrote it at 07:16 UTC with settled entries. So the Status sentence on `sinharoy2026predicting` was untrue and "The bibliography draft itself is not changed" needed dating; and C-2 and C-3 had never reached the notes of four entries | The draft against the copy in `before_fix1/` (it differs from its head comment on); the entries of `sinharoy2026predicting` and `gado2025machine` in every draft that holds them (identical, by SHA-256 of the entry); the four notes; and, for what the additions say, the saved Zenodo page, Seq2Topt's LICENSE, Venus-DREAM's README and file list, and the saved Europe PMC text of the letter (six rows in its Table 1, two marked "Testing") | The Status paragraph (the sentence on the keys); the C-8 row above. In `ph_optimum_predictors_2026-12-07.bib`: a dated line in the head comment and an addition marked "ADDED 8 December 2026" inside the notes of `qiu2025seq2topt`, `zhang2025deep`, `zhou2026caution`, `sinharoy2026predicting` and `gado2025machine`; no field is changed and the earlier wording of each note is kept. **So that the two shared entries stay identical in every draft, the same text was written into `ph_optimum_isozymes_and_brenda_2026-12-07.bib` (both entries) and `ph_optimum_compartment_tracking_2026-12-07.bib` (`gado2025machine`)**, by anchored replacement of those notes alone; the copies of those two drafts as found are in the scratch folder named above |
| m1 | "0.9 to 1.4 on very few enzymes (36, 12, 9 and 1 per model)" counts the model with one enzyme inside a range it falls outside | Same script: OphPred has one prediction of 9 or above (measured 8.0, predicted 9.58, off by 1.58); the others 1.39 (36), 0.92 (9), 1.19 (12) | Section 5, point 4 ("36, 12 and 9 in three models; the fourth, OphPred, has a single such prediction, off by 1.58"); the OphPred cell of the last row of the table of section 3.4 |
| m2 | The preprint's `"inEPMC":"N"` is cited from a saved search that was not in the pages folder | The saved search (`61cc5fbbf1b16853.txt`, Europe PMC, requested 05:21 UTC on 8 December 2026; PPR679815, `"inEPMC":"N"`) | The file and its `.json` are copied into the pages folder, and section 7 names it |
| m3 | Section 5, point 4, and question 1 speak of "the seed width of 1.5" and "the 0.7 floor" with no pointer to the note of section 4.1 | Row 9.135 on `origin/main` at `5a6cd996`, as the note of section 4.1 quotes it ("was not taken") | A pointer to that note in section 5, point 4, and in section 6, question 1. The questions are otherwise as written |
| m4 | OpHReda's licence stays unverified; its abstract reports an F1 improvement, which sits oddly beside the single RMSE given for it | According to PubMed (connector, PMID 40418030, [10.1021/acs.jcim.5c00526](https://doi.org/10.1021/acs.jcim.5c00526)): the abstract names no repository and says "OpHReda achieves a 55% improvement in F1-score compared to that of state-of-the-art methods"; it gives no RMSE | Section 1.1, the OpHReda row: the sentence quoted, and that the 0.774 is the pHoptNN authors' re-run and not a figure of OpHReda's authors. The full text was not read (no PMC copy), so what the F1 score is computed on is not known here |
| m5 | The bibliography note for `gado2025machine` quotes the headline as "RMSE of 1.25 pH units", which is not the accepted manuscript's wording | The saved manuscript: "achieves a root mean squared error (RMSE) of 1.25 pH units on the held-out test set" | The note, in the three drafts that hold the entry, and the same quotation in the EpHod row of section 1.1, each with its earlier wording stated |
| m6 | Two lines outside tables exceed 120 characters | The record's line lengths | The line in question 1 of section 6 is wrapped, with the paragraphs these corrections touched (words unchanged, asserted by script). The title is a heading, which cannot be wrapped, and is left |

Still open after the recheck's corrections:

1. For the owner, added by the recheck (B1): whether a quotation found only in the Consensus text, and absent from
   the accepted manuscript, may stay in a record when it is marked so. It is kept in section 2 only as the earlier
   wording, marked, and nothing rests on it; the option of removing it altogether is the owner's.
2. For the session that files this record: the accepted manuscript saved from OSTI states no reuse licence. It is in
   the pages folder as the provenance of eleven quotations; whether that folder's copy goes into the public
   repository with the record, or only its address, time and SHA-256 do, is not decided here.
3. The three questions for the owner listed above stand unchanged (the "six of 28" count; a predictor's place beside
   the ruled fallbacks; Venus-DREAM's README statement).
4. Not confirmed, as before: the typeset wording of `gado2025machine` (the address for the owner is
   https://doi.org/10.1038/s42256-025-01026-6); which of CatOpt's text and files is wrong, as the authors' statement;
   OpHReda's licence, and what its F1 score measures; which Zenodo licence covers which file of the pHoptNN deposit;
   the review status of the works section 7 lists. Europe PMC's full text of PPR679815 was not requested again by
   this pass (three HTTP 500 answers and a timeout earlier that day, all transient; the preprint is not the typeset
   article and is not cited).
5. `talley2010ph` and `zhou2026leveraging` (the PubMed connector) still have no saved copy, and the Consensus text of
   `gado2025machine` is still not saved.
6. Seen while writing the shared notes and not changed, since the file is another record's:
   `ph_optimum_isozymes_and_brenda_2026-12-07.bib` holds three percent signs without a backslash inside notes (one is
   "88% identical"), which BibTeX reads as the start of a comment; they predate this pass.
