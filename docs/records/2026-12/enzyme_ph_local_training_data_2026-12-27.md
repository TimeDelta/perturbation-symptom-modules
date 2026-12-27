# Is there a protein-local data type that an enzyme's pH optimum could take or be fitted against? (decisions 9.135, 9.191)

Class: record. Recorded 27 December 2026. Append only.

Filing note. This is a Fable pass (Fable 5.2) for decisions 9.135 and 9.191. It was asked whether a new type of data,
local to the protein node, bears on an enzyme's pH optimum and width and could be used for training in place of the
symptom labels, and to separate (a) a per-protein value the node simply takes from (b) a per-protein measurement set
the optimum could be fitted against. **It finished** on Fable 5.2 with no fallback (the model was checked at the start and at each logged step): every direction has an answer, with what was not done listed in section 10. It rules nothing, edits no other file of the repository, and nothing was committed or pushed.
The progress log is `enzyme_ph_local_training_data_2026-12-27.progress.md`.

**What kind of claim each sentence is.** A quotation from a source carries its address, saved copy and SHA-256 in
section 8. A reading of the repository carries `path:line` or a record's section and a short exact quotation. Numbers
marked "measured here" were computed on 27 December 2026 from the saved files of section 8, **on database and model
files, not on any built graph release**; each names its run, and the runs are in the progress log. Anything else is
marked "needs further sourcing". Works marked **AB** were read at the abstract only, **FT** in full text. Saved pages
are in `data/raw/public_pages/enzyme_ph_local_training_data_2026-12-27_pages/`; scratch scripts and embeddings are in
`data/raw/enzyme_ph_local_2026-12-27_work/` (neither is in git). The checkout holds no `.git` directory, so the commit
`ebae9763` is the brief's and was not checked here.

## 0. The answer in one place

**Is there a new type of protein-local data the optimum could be fitted against, in place of the symptom labels?
In one form yes, in the other no.**

| | Form | Does it exist at useful coverage? |
|---|---|---|
| (b1) | **One protein's own activity-against-pH curve**: kinetic constants recorded with their assay pH (Open Enzyme Database, SABIO-RK, BRENDA's kinetic rows) | **No. 18 of the 2,839 Human-GEM proteins (0.6%)** have a kcat for one substrate at three or more pH values, and 26 of those 28 sets pool several publications (section 3) |
| (b2) | **Measured optima of thousands of enzymes as the target for one shared function of the node's own sequence descriptor** (5,411 parsed UniProt optima; 9,855 in EpHod's BRENDA-derived table; 13,895 distinct sequences in union) | **Yes, and it reaches all 2,839.** The function is trained on optimum measurements and never on a symptom label, so 9.170's ground does not refuse it; the node then simply takes the value, which is outcome (a) at the node (sections 2, 6) |

**What (b2) is worth, measured here on the model's own proteins** (a ridge fit on the ESM-2 embedding the build
already computes, trained on non-human optima with orthologues removed, tested on human proteins; files only, no
graph build):

- On the 225 Human-GEM proteins with a UniProt-stated optimum and a compartment: mean absolute error **0.861 for the
  fit, 0.993 for the frozen compartment mean, 1.063 for a constant 7.2**. Fit against frozen mean: -0.132 (95%
  interval -0.225 to -0.041).
- On a second set, the 438 Human-GEM proteins labelled only in EpHod's table: **no difference** (0.512 against 0.505
  against 0.495). Those optima sit nearer neutral.
- The fit pulls acid and alkaline enzymes to the middle (off by 1.58 and 1.01 on average), does not beat a constant
  inside pH 6 to 8, and does not find the side of rest better than the rule "above".
- **New beside it:** the frozen compartment mean, scored against measured optima for the first time, is not
  distinguishable from a constant (-0.070, interval -0.168 to +0.028); BRENDA-derived and UniProt optima for the same
  protein differ by 0.58 RMSE; and EpHod's table gives an exact count where the earlier pass had an estimate: **700
  of 2,839 proteins (25%) have a per-protein optimum in a file on disk**, 438 of them beyond UniProt's comments,
  about a third of those probably an assay pH.

**The other directions are empty.** Computed residue pKa values exist for every human AlphaFold model and give
neither a value nor a bound (section 4). Isoelectric point, stability optimum and organism growth pH are different
quantities (section 5). No target of any kind was found for the **width** (section 7).

**Recommendation** (section 9; the owner's to rule): the label-learned pair stays unbuilt; the 700 are curated
first; and for the unreached proteins the owner now has a real choice between the frozen compartment mean and a
sequence-fitted optimum that no label touches. The fitted one is the better placeholder on acid and alkaline enzymes
and answers the owner's objection of 7 December to compartment-derived centres, but it is not a measurement, its gain
did not replicate on the second set, and under the as-built weight it would put a static factor on every enzyme. My
lean is the frozen mean while the weight is as built, and the fitted optimum only with a ruling that the weight is
rescaled to 1 at rest. **Nothing found repairs the defect of 9.135 for the unreached proteins.**

**This pass's fit has had no independent check.**


## 1. What was already known, and is not reported here as new

Beyond the items the brief lists (BRENDA's pH-optimum rows and their state; UniProt's 262 human comments, 9%; about
135 more by gene symbol in another vertebrate; 762 proteins with neither a complete EC number nor a comment), one
earlier record already covers most of direction 1 and parts of direction 4, and this pass builds on it:
`docs/records/2026-12/ph_optimum_predictors_2026-12-07.md`. It holds, among others:

- the published sequence and structure predictors of the pH optimum (EpHod, OphPred, Seq2pHopt, Venus-DREAM, CatOpt,
  OpHReda, pHoptNN, GraphEC-pH), their training data, test designs, errors and code licences (its section 1.1);
- their error, "about 0.8-0.9 pH units RMSE (0.6-0.65 MAE) on a random test split, against 1.155 for a constant
  guess", and "Inside pH 6-8 no model beats the constant guess by a meaningful margin" (its section 0.2);
- "No precomputed predictions for the human proteome were found, so using a predictor means running one";
- EpHod's finding of "little or no correlation between the isoelectric point and optimum pH", and that it did better
  than PROPKA3's pH of maximum stability (its section 1.2);
- that the growth pH of the source organism is "nearly uncorrelated with enzyme optima (r = 0.17 and r = -0.17)";
- that the pH of maximal stability is a different quantity from the activity optimum, correlated with it on "a set of
  310 proteins" (`talley2010ph`, its section 4.2);
- and the open question this pass now bears on, its section 6, question 1: "Whether a predictor has any role for an
  enzyme with no measured optimum". Row 9.135 names no predictor and that question is unruled.

So "a predictor exists" is not a finding of this pass. What this pass adds is in sections 2 to 6: which of these
things is a per-protein value and which is a fitting target, under the distinction decision 9.191 turns on; the two
directions the earlier record did not cover (computed pKa, and curve data other than BRENDA's); and three
measurements on Human-GEM's own proteins.

## 2. The distinction the owner will rule on, stated once

Decision 9.191's ground is 9.170's: "learning a measured value inside bounds would spend a parameter to move away
from the measurement" (`docs/open_decisions.md:301`, quoting `:280`). Two different things could escape that ground,
and they are easy to confuse:

- **(a) A per-protein value the node takes.** No parameter is trained on the symptom labels. It fits 9.170's "stays
  at the value it starts from, its sourced value where one is sourced".
- **(b) A parameter fitted against measurements of the quantity itself.** There are two forms, and only the second
  can reach an unmeasured protein.
  - **(b1) One protein, its own curve.** Activity measured at several pH values for that protein; an optimum and a
    width are fitted to it. Each fitted pair uses only that protein's data, so **for the node this is outcome (a) by
    another route**: a curve fit is how a sourced optimum and width are obtained in the first place. It reaches only
    proteins that have a curve.
  - **(b2) Many proteins, one shared function.** Measured optima of thousands of enzymes of any organism, each with
    its sequence, are the target; a function from the node's own descriptor (its sequence embedding) to the optimum
    is fitted to them, once, outside the model's training, and then applied to every protein. The parameters fitted
    are the function's (a few hundred), not one per protein; they are trained on measured optima and never see a
    symptom label. **At the node the result is again a value it takes**, a derived one, so the build is outcome (a);
    the fitting is outcome (b). This is the only form that reaches the 2,442 unreached proteins.

A published predictor run over the model's proteins is form (b2) with someone else's function. Fitting the
function in the project, on the descriptor the node already carries, is form (b2) with the project's own.

## 3. Direction 3 first, because it is what outcome (b1) needs: curve data other than BRENDA's pH-optimum rows

**The data type exists; its coverage of the model's proteins is under 1%.**

A kinetic constant recorded with the pH it was measured at is a different data type from a "pH optimum" row: the
same protein and substrate at several pH values is a curve. Three sources hold it.

| Source | What it is | Licence, where read | Outcome | Coverage |
|---|---|---|---|---|
| **Open Enzyme Database (OED) 1.0.0**, University of Illinois (Yuan et al. 2026, Nucleic Acids Res 54(D1):D643-D651, PMID 41188073; **FT**) | kcat, Km and kcat/Km rows with UniProt accession, substrate, assay pH and temperature. "we first gathered enzyme kinetic data from publicly available databases, i.e. BRENDA and SABIO-RK" | Dataset: "The Open Enzyme Database dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0)" (the provider's API description). **Recorded beside it, not settled**: one of its two sources, SABIO-RK, is under a non-commercial licence (next row). The article itself is CC BY-NC 4.0 | (b1) | **Measured here** on the download (47,092 rows, 5,681 accessions, every row with a pH): 349 of the 2,839 Human-GEM proteins have any row. **A wildtype kcat for one substrate at three or more distinct pH values: 18 proteins** (0.6%); at four or more, 7; at five or more, 3. For kcat/Km: 11, 5, 3. For Km: 15, 7, 3 |
| **SABIO-RK**, HITS gGmbH | manually curated kinetic entries with assay conditions | "This license is to use the Database for Non-Commercial Purpose only. Non-Commercial Purpose means the use of the Database solely for internal non-commercial research and academic purposes." (terms page) | (b1) | Not counted separately: the current site's pages are closed to automated readers by its robots file (recorded, not routed around); its rows are inside OED's |
| **BRENDA's kinetic rows** (kcat and Km with a pH in the commentary) | already in the project's hands in principle: the extractor is written and the release is not on this machine | as `docs/data_sources.md:18` records | (b1) | Not countable here. OED's count is the nearest measure, since OED was built from it |

Three further facts about the type:

- **These sets are pooled across papers.** Measured here: the 18 proteins give 28 protein-substrate sets, and **only
  2 of the 28 rest on a single publication** (ALDH1A1 with acetaldehyde, LTC4S with a leukotriene A4 ester; gene
  symbols from Human-GEM's `genes.tsv`). The other 26 draw their pH values from 2 to 10 publications each (ALDH2
  with acetaldehyde: three pH values, 7.0 to 9.5, from two publications), so different laboratories, buffers and
  temperatures stand behind "one curve". The median pH span of the sets with three or more values is 2.0
  units (measured here), about the width the model's Gaussian assumes on one side. Under the standing rule that "A
  quantity compared across populations is measured by one method" (`CLAUDE.md`, "Modelling"), a curve assembled this
  way is the mixed-method case the rule warns of, inside a single protein.
- **The published use of the type is small.** UniKP, a kcat predictor that takes the assay pH as an input (Yu et al.
  2023, Nat Commun, PMID 38081905; **FT**): "The pH and temperature datasets comprised 636 and 572 samples,
  respectively, and exhibited a wide range of values from 3 to 10.5 and 4 to 85 degrees". 636 samples over all
  organisms is the whole pH set that model was fitted to.
- **A real pH-rate profile lives in a figure of a paper**, not in any of these tables. No database of digitised
  pH-activity profiles was found. Sources tried: two web searches for such a database; the OED paper; the UniKP and
  MPEK papers (kcat predictors with pH input; MPEK is Brief Bioinform 2024, PMID 39129365, **FT**); CatPred-DB on
  Hugging Face, whose README answered HTTP 401 and was not read. The curation pass already reads profiles from papers
  one protein at a time, which is this type obtained by hand.

**Reading.** Outcome (b1) exists as a kind of data and is not available at useful coverage: 18 proteins of 2,839 by
the loosest test, and those 18 are pooled measurements. It is also not a different outcome from curation: a protein
with a real curve gets a sourced optimum and width, which row 9.135 already rules it takes. **Nothing here supplies
the unreached proteins.**

## 4. Direction 2: computed pKa values of catalytic residues

**Precomputed values exist for every human AlphaFold model. They give neither a value nor a bound for the optimum.**

- **What exists.** pKPDB (Reis, Clevert, Machuqueiro 2021, Bioinformatics 38(1):297-298, PMID 34260689; **AB**): "a
  database of over 12 M theoretical pKa values calculated over 120k protein structures deposited in the Protein Data
  Bank", with "Gzipped csv files containing p Ka and isoelectric point values" for download. The PypKa server paper
  (Reis et al. 2024, Nucleic Acids Res, PMID 38619040; **FT**): "the pKPDB database has been extended to more than
  100k structures obtained from the AlphaFold DB selection of model organisms ( C. albicans , Zebrafish, Fruit Fly,
  E. coli , Mouse, Human, Rat and Yeast)", "over 200k structures and 20M p K a values available currently". The graph
  holds UniProt accessions, which is the key AlphaFold DB uses, so by that sentence coverage of the model's proteins
  would be near complete; **the count over the 2,839 was not computed** (the download was not fetched) and is an
  estimate. Licence of the pKPDB data files: **not read, unverified**; the two papers are CC BY 4.0 (PypKa, in its
  XML) and not read for licence (pKPDB). Routes tried for neither; address for the owner: `https://pypka.org/pKPDB`.
- **Why it is not a value.** Three independent gaps, each sourced.
  1. *The pKa values themselves.* Wei, Hogues and Sulea 2023 (J Chem Inf Model 63(16):5169-5181, PMID 37549424;
     **AB**) tested seven fast predictors "on a nonredundant subset of 408 measured protein residue pK_a_ shifts":
     "While no method outperformed the null hypotheses with confidence, as illustrated by statistical bootstrapping,
     DeepKa, PKAI+, PROPKA3, and H++ had utility", and the best consensus reached "a root-mean-square error of 0.76
     pK_a_ units and a correlation coefficient (R^2^) of 0.45". That is on crystal structures; on predicted structures
     needs further sourcing.
  2. *Which residues.* An optimum from pKa values needs the catalytic residues. M-CSA (Ribeiro et al. 2018, Nucleic
     Acids Res 46(D1):D618-D623, PMID 29106569; **AB**): "M-CSA contains 961 entries, 423 of these with detailed
     mechanism information, and 538 with information on the catalytic site residues only", extended by homology to
     sequences "of which about 40% and 30% have a conserved active site". How many of the 2,839 it reaches was not
     counted.
  3. *From pKa to profile.* The two studies found that test the step directly, on one enzyme family, both fail it.
     Nielsen, Borchert and Vriend 2001 (Protein Eng 14(7):505-12, PMID 11522925; **AB**): "The changes in the
     pH-activity profile for these neutral --> charged mutations do not, however, correlate with the predictions from
     calculations of the p K(a) values of the active site residues." Nielsen et al. 1999 (Eur J Biochem
     264(3):816-24, PMID 10491128; **AB**): "In several cases we observed that pH-activity profiles shifted in the
     opposite direction compared to the shift predicted from electrostatic calculations." Both are alpha-amylases;
     a test across enzyme families was not found (PubMed, two queries; web, two queries): needs further sourcing.
- **What it would get wrong if used anyway.** It would put a number with an error of about a pH unit at each of
  three steps on a node as if it were biochemistry, and it would be read as the catalytic optimum when it is closer
  to a titration midpoint. The 7 December record already has EpHod's comparison with a PROPKA3-derived quantity,
  which EpHod beat (section 1 above).
- **Outcome**: neither (a) nor (b). **Wiring**: a download and a join by accession, cheap; that is not the obstacle.

## 5. Direction 4: other protein-local quantities, and what each would be mistaken for

| Quantity | Is it local to the node? | Does it predict the catalytic optimum? | What it would be read as by mistake |
|---|---|---|---|
| Isoelectric point from sequence (Proteome-pI 2.0, Kozlowski, Nucleic Acids Res 50:D1535, published 28 October 2021, PMID 34718696, PMC8728302; a database of computed pI for proteomes, opened here for its record only) | yes, computable for all 2,839 | No by the one direct test in hand: "little or no correlation between the isoelectric point and optimum pH" (EpHod, as quoted in the 7 December record, section 1.2; not re-read here, the saved manuscript is not on this machine) | the pH of zero net charge, a solubility property |
| pH of maximal stability (computed) | yes | Adjacent, not the same: correlated with the activity optimum on "a set of 310 proteins", and by location "follows the bimodal isoelectric point distribution" (`talley2010ph`, as quoted in the 7 December record, section 4.2) | where the fold is most stable, not where the turnover is highest |
| Measured stability against pH (stability databases) | only for proteins studied | Not searched to a count. **Needs further sourcing**; it is the same adjacent quantity as the row above | as above |
| Growth pH of the source organism | not a per-protein quantity; one value for every human protein | "nearly uncorrelated with enzyme optima (r = 0.17 and r = -0.17)" (7 December record, section 0.2) | nothing usable: it is constant across the model |
| Optimum of the orthologue | yes, where one is measured | This is the ruled second step of row 9.135, about 135 proteins by gene symbol; its error is "unsourced" in the earlier pass's words. **Not new** | nothing; it is the same quantity in another species |
| Resting pH of the protein's compartments | yes | Weakly: **measured here**, section 6.1 | the optimum, which is the defect of row 9.135 |

**Reading.** None of these is a new value or a fitting target. The isoelectric point and the stability optimum are
the two that would be most easily taken for the catalytic optimum, and the evidence in hand is that neither is it.

## 6. Direction 1 taken further: the measured optima as a fitting target for a function on the node's own descriptor

The earlier record established that predictors exist and how large their published error is. Three things were
missing from it for the owner's question, and each is measured here: how the rule row 9.135 already holds scores
against measured optima; whether a function on **the descriptor the node already carries** can be fitted to measured
optima and does better; and how far the two label sources agree with each other.

### 6.1 The ruled start value scored against measured optima (new: no source and no record had done it)

The 7 December record: "No source compares a predictor with the rule 'centre = resting pH of the compartment'".
Measured here on the 248 Human-GEM proteins whose human UniProt comment states an optimum a script can parse (225 of
them have a compartment with a resting value). The rule is the one row 9.135 gives the learned optimum as its start
and 9.170 would freeze: "the mean resting pH of the compartments the protein appears in", **taken here from
Human-GEM's own `compartments` column, not from the sourced localisation the row rules, which is not built**; resting
values from `mechanistic_pathway_learning/graph/compartment_resting_ph.py:51-64`.

| On the same 225 proteins | Mean absolute error | RMSE | Within 1.0 | Correlation with the measured optimum |
|---|---|---|---|---|
| Constant 7.2 | 1.063 | 1.351 | 62% | none |
| Frozen mean of the compartments' resting pH | 0.993 | 1.258 | 64% | 0.47 |

The frozen mean is better than a constant by 0.070 pH units of mean absolute error, with a paired bootstrap interval
of -0.168 to +0.028 (95%, 10,000 resamples): **on these proteins it is not distinguishable from a constant.** It
does carry signal (correlation 0.47), mostly from the lysosomal and mitochondrial proteins.

### 6.2 A function of the node's own kind of descriptor, fitted to measured optima

**The target.** UniProt's reviewed entries with a pH-dependence comment, all organisms: 5,734 entries, an optimum
parsed for 5,411 (median 7.50, quartiles 6.50 to 8.00). Each has its sequence. Licence CC BY 4.0 as
`docs/data_sources.md:62` records for UniProtKB; not re-read here.

**The input.** The ESM-2 35M mean embedding, 480 dimensions, pooled exactly as
`experiments/compute_protein_embeddings.py` pools it for the node descriptors, with the weights the repository pins
(`scripts/fetch_raw_sources.sh:299-300`; both hashes matched). The node itself carries a reduced-rank projection of
this embedding (65 protein columns in `docs/generated/node_descriptor_columns.md`), fitted to targets that include
"UniProt location". **The projection matrix is not on this machine, so the fit below is on the 480 dimensions and is
an upper bound for a linear read-out of the node's 65 columns.**

**The fit.** Ridge regression, the penalty chosen by cross-validation inside the training set only. The test set is
the 248 Human-GEM proteins with a parsed human optimum; no human entry is trained on in fits A to C.

| Trained on | Training entries | MAE on the 248 | RMSE | Correlation |
|---|---|---|---|---|
| nothing: constant 7.2 | | 1.058 | 1.337 | none |
| A. every non-human entry | 5,068 | 0.855 | 1.066 | 0.61 |
| B. A, minus every entry that shares a gene symbol with a test protein | 4,953 | 0.872 | 1.108 | 0.57 |
| C. non-vertebrates only | 4,616 | 0.909 | 1.142 | 0.53 |
| D. human entries only, each protein predicted by a fit that left it out | about 274 | 0.862 | 1.087 | 0.58 |

Head to head on the 225 proteins of 6.1 (mean absolute error): constant 1.063, **frozen compartment mean 0.993, fit
B 0.861**, fit C 0.894. Paired bootstrap intervals for the difference in mean absolute error: fit B against the
constant, -0.202 (-0.273 to -0.130); **fit B against the frozen mean, -0.132 (-0.225 to -0.041)**; fit C against the
frozen mean, -0.099 (-0.193 to -0.006).

What it gets wrong, measured on the same proteins with fit B:

- **It pulls the extremes to the middle.** Enzymes measured below pH 6 (n = 39) are predicted 1.58 too high on
  average; those measured at 8 or above (n = 93) are predicted 1.01 too low. The predictions have a standard
  deviation of 0.64 against 1.34 for the measurements. This is the pattern the 7 December record reports for the
  published models.
- **Inside pH 6 to 8 it does not beat a constant**: mean absolute error 0.502 against 0.446 (n = 116). The 7 December
  record says the same of the published models.
- **A prediction in hand is worth more at the alkaline end than the acid end**: RMSE 0.81 to 0.85 for a predicted
  optimum of 7.5 or above (n = 76), 1.30 to 1.32 for one below 7 (n = 95).
- On the 60 proteins whose frozen mean is below 6.9, which are where the frozen mean costs most by the earlier
  pass's arithmetic: fit B 1.129, frozen mean 1.265, constant 1.433.

**Limits, stated.** These are 248 proteins somebody chose to measure, which need not resemble the 2,442 unreached.
The labels are a script parse of the first optimum in each comment. One split was used, and all four fits run are
reported. The result is about the embedding and not about any graph build. And the error that remains, about 0.86
pH units on average and 1.1 RMSE, is the size of the width's own lower range: the earlier record's warning stands,
that "A fixed predicted centre combined with a narrow learned width is therefore the risky combination".

### 6.3 How far the two label sources agree: the floor under any of this

EpHod's training table (Zenodo record 14252615, `pHopt_data.csv`; 9,855 enzymes, one row per UniProt accession, from
BRENDA, CC BY 4.0 as the 7 December record read the deposit) and UniProt's comments are two curations of the same
literature. On the 1,371 proteins that have both a UniProt parsed optimum and an EpHod value (measured here): they
are exactly equal for 52%, differ by more than one pH unit for 6%, mean absolute difference 0.277, **RMSE 0.580**,
correlation 0.90. On the 68 Human-GEM proteins among them: mean absolute difference 0.433, RMSE 0.664, more than one
unit apart for 10%.

Two consequences. First, **a source-to-source difference of about 0.6 RMSE sits under every figure above**, so a
fit cannot be expected to get below it and a curated value carries it too. Second, it bears on the standing rule
that "A quantity compared across populations is measured by one method": a BRENDA-derived optimum on one node and a
UniProt one on the next differ by this much before any biology.

### 6.4 The same table as a per-protein value: an exact count where the earlier pass had an estimate

This is BRENDA's evidence and so **not a new source**; what is new is that it is countable today, because EpHod's
table carries accessions and is on disk. Of the 2,839 Human-GEM proteins, **511 have an EpHod value, 262 a UniProt
comment, 73 both, so 700 (25%) have one or the other**; 438 have an EpHod value only. Of those 438, 35% are exactly
7.4 or 7.5, the signature of an assay pH entered as an optimum that the 7 December record describes; 438 x 0.65 is
285, beside the earlier pass's sample estimate of "about +294 (147 to 537)" for BRENDA rows that name the accession
and are not an assay pH. So the estimate is confirmed in size, and the caution with it: about a third of these
values are probably not optima, and the table (retrieved by its authors on 25 May 2022) does not say which.

### 6.5 The same fit on a second set of human proteins: the gain does not replicate

The 438 Human-GEM proteins that have an EpHod value and no UniProt comment are a second test set the fit never saw
(fit B retrained with every entry sharing a gene symbol with either test set removed, 4,888 entries). Measured here,
against the EpHod value:

| | Constant 7.2 | Frozen compartment mean | Sequence fit |
|---|---|---|---|
| All 438 (430 with a compartment), mean absolute error | 0.495 | 0.505 | 0.522 (0.512 on the 430) |
| The 286 whose value is not exactly 7.4 or 7.5 (281 with a compartment) | 0.621 | 0.596 | 0.587 (0.576 on the 281) |

Difference in mean absolute error, fit against frozen mean: +0.008 (-0.043 to +0.057) on all, -0.020 (-0.090 to
+0.049) without the 7.4 and 7.5 values. **Here the three are indistinguishable.** The two test sets differ in what
they hold: the UniProt-commented proteins lie a mean 1.058 pH units from 7.2, the BRENDA-derived ones 0.495. A
fit that pulls everything to the middle gains where optima are far from neutral and gains nothing where they are
not. Which of the two the 2,442 unreached proteins resemble is not known; the BRENDA-derived set is the larger and
the less selected for being remarkable, and it also holds the assay-pH values of 6.4. **So the fair statement of
6.2 is: better than the frozen mean on proteins with acid or alkaline optima, no different on the rest, and on
neither set worse.**

### 6.6 Does the fitted centre fall on the right side of the compartment's resting pH?

The earlier pass showed that what a rest-centred curve misses is the first-order term, whose sign is the side of
rest the optimum lies on, and wrote that "only a sourced optimum supplies it" (its section 6.2). Measured here, for
the proteins whose measured optimum is 0.5 or more from the frozen mean:

| Test set | Proteins | Fit on the right side | Measured optimum is above the frozen mean | So "always above" scores |
|---|---|---|---|---|
| UniProt-commented | 161 | 115 (71%, Wilson interval 64% to 78%) | 68% | 68% |
| EpHod-only | 156 | 119 (76%, 69% to 82%) | 78% | 78% |
| EpHod-only without 7.4 and 7.5 | 133 | 100 (75%) | 81% | 81% |

**The fit does not beat the rule "the optimum is above rest".** It is right for about 79% of the proteins truly
above and for 55% to 68% of those truly below, so it carries some side information, and not enough to count on. The
by-product is a fact about the model's own proteins that I did not find stated in the earlier records: **of measured
human optima that lie at least 0.5 from the compartment mean, between two thirds and four fifths lie above it.**
That is on Human-GEM's annotation and these two label sets, and nothing is built from it here.

### 6.7 What form (b2) is, as an outcome

It is a **fitting target at scale** (5,411 parsed UniProt optima; 9,855 in EpHod's table; 13,895 distinct labelled
sequences in their union, 1,405 shared), every one attached to a sequence, under CC BY 4.0 as recorded for both. A
function fitted to it is trained on measurements of the optimum and on nothing else, so it is not what 9.170's
sentence refuses: no parameter is spent "to move away from the measurement", and no symptom label is seen. Applied
to the model, it gives **every one of the 2,839 proteins a value** (all have a sequence), which the node takes:
outcome (a) at the node.

**Double counting with BRENDA and UniProt.** EpHod's table is BRENDA; UniProt's comments are a second curation of
much of the same literature (6.3). Used as intended there is no double count inside the model: a reached protein
takes its measured value and never the fit's. Two cautions do apply. A test of the fit must hold out by protein
and by orthologue, as fits B and C do, or it reports its own training data. And for a protein whose orthologue is in
the training set, the fit is row 9.135's second step ("the same protein measured in another species") reached by a
less direct road; the direct road is better where it exists.

**The uniform-method rule.** A model in which 397 to 700 proteins carry a measured optimum and the rest a fitted one
mixes two methods across nodes, and the fitted method is not a common monotone transform of the measured one: it
shrinks the spread by half (standard deviation 0.64 against 1.34). Under `CLAUDE.md`'s rule that leaves two
honest options: the fitted value on every enzyme with the measured one recorded beside it (uniform, and the less
physiological), or each protein's best evidence with the method on its row and "cross-method comparisons ... marked
method-dependent". With the second, measured enzymes will look more acid or alkaline than fitted ones for no
biological reason.

## 7. The width: no target of either kind was found

Every fitting target above is an optimum. For the width of the pH-activity curve:

- No predictor of the width was found. The earlier record notes two models that predict an optimal pH range and one
  that predicts a minimum active pH (its section 1.2); none was read beyond the abstract there or here.
- UniProt's comments: a range or a retained-activity statement in 505 of 5,734 (a pattern match, not a reading), **9
  of them Human-GEM proteins** (measured here).
- Curve data (section 3) would give a width, for the 18 proteins, pooled across laboratories.
- The curation pass read measured widths for "4 proteins of 29".

So the width stays where the earlier pass left it: a sourced point value with its range run beside it, not learned
and not fitted. **Needs further sourcing**: whether any of the range predictors is usable; that is a reading task of
its own.

## 8. The candidates, ranked

Ranked by what each can do for the owner's question. "New" means not in the brief's known list nor in the earlier
records.

| | Candidate, publisher | New? | Outcome | Coverage of the 2,839 | Licence (where read) | Wiring | What it gets wrong |
|---|---|---|---|---|---|---|---|
| 1 | **Measured optima as a fitting target for a function on the node's sequence descriptor.** UniProt pH-dependence comments, all organisms (UniProt Consortium); EpHod's `pHopt_data.csv` (Gado et al., Zenodo 14252615) | The data are known; **the use as a fitting target on the node's own descriptor, and its test on the model's proteins, are new** | **(b2)**, giving (a) at the node | **All 2,839** get a value; 5,411 and 9,855 training labels, 13,895 in union | UniProtKB CC BY 4.0 (`docs/data_sources.md:62`, not re-read); EpHod data CC BY 4.0 (7 December record, not re-read) | Small: one ridge fit on embeddings the build already computes; one column on the protein node; fixed before the folds are drawn. No third-party model or model licence | About 0.86 pH units mean error on acid- and alkaline-optimum proteins; no gain inside 6 to 8; no gain on the BRENDA-labelled human set; shrinks spread by half; does not beat "above rest" for the side |
| 2 | **EpHod's table as a per-protein value** (BRENDA through a third party's deposit) | BRENDA's rows are known; **the exact count is new** | (a) | **511; 438 beyond UniProt's comments; union 700 (25%)** | CC BY 4.0 as above; BRENDA's own terms and the owner's acceptance are in decision 9.88 and are not changed by this | A join by accession on a file on disk | About a third are probably an assay pH, unmarked; BRENDA and UniProt differ by 0.58 RMSE on the same protein; snapshot of 25 May 2022 |
| 3 | **A published predictor run over the proteome** (EpHod, pHoptNN and others) | Known (7 December record) | (b2) with another's function, (a) at the node | All with a sequence; EpHod truncates beyond 1,022 residues | As the 7 December record: EpHod MIT, pHoptNN MIT, others GPL-3.0 or non-commercial | Install and run a model; 7 s a sequence on a CPU for EpHod by its README | As row 1, with published RMSE 0.8 to 0.9; not tested on this model's proteins by anyone |
| 4 | **Kinetic constants with their assay pH** (OED; SABIO-RK; BRENDA's kinetic rows) | **New as a type here** | (b1), which is (a) | **18 proteins (0.6%)** with three or more pH values for one substrate; 349 with any row | OED "CC BY 4.0" by its API description; SABIO-RK, one of OED's two sources, "Non-Commercial Purpose only": recorded side by side, not settled | A download and a per-protein curve fit | 26 of 28 sets pool several publications; a mixed-method curve |
| 5 | **Computed residue pKa on AlphaFold models** (pKPDB, PypKa; University of Lisbon) | **New here** | **neither** | Near all by the provider's sentence; not counted | Data files: **unverified** (not read); address `https://pypka.org/pKPDB` | A download and a join | Fast pKa predictors do not beat a null model with confidence; catalytic residues curated for 961 enzymes; calculated active-site pKa did not predict profile shifts in the two studies found |
| 6 | Isoelectric point; pH of maximal stability; organism growth pH | Known (7 December record) | neither | all; all; none | not applicable | trivial | Each is a different quantity that would be read as the optimum |

## 9. What this means for decision 9.135, and what I would recommend

**The answer to the question asked.** A data type local to the protein that an optimum could be fitted against,
in place of the symptom labels, **does exist in one form and not in the other**.

- **Not as per-protein curves (b1).** 18 proteins of 2,839, pooled across laboratories. Nothing to build on.
- **Yes as a cross-protein target (b2)**: about 5,400 to 13,900 measured optima with sequences, against which a
  function of the node's own sequence descriptor can be fitted, reaching every protein. So the owner's instinct is
  sound on the point of principle: **the block does not have to be settled by removal alone, and a value can be
  supervised by measurements of the quantity itself without touching the labels.**
- **But what that buys is modest, and I would not oversell it.** On the model's own proteins it beats the frozen
  compartment mean where optima are acid or alkaline (by 0.13 pH units of mean error, interval 0.04 to 0.23), is
  indistinguishable from it on the larger, more neutral set, misses by 0.5 to 0.9 on average, and does not supply
  the side of rest better than a one-line rule. It is a better placeholder than the frozen mean. It is not a
  measurement, and it does not repair the defect of row 9.135 for the unreached proteins. Nothing on offer does.

**What I would recommend the owner do.** These are a pass's recommendations; each is the owner's to rule, one by one.

1. **The pair learned from the symptom labels stays unbuilt.** Nothing here reopens it. A fitted value now exists
   that the labels never see, which removes the last argument for learning it from them.
2. **Take the sourced values this pass counted before anything else**: the 262 UniProt comments, and EpHod's 438
   further accession-level values *as candidates for curation*, not as values, because about a third are probably
   assay pH. That is 700 proteins (25%) addressable from files on disk, against 9% today.
3. **For the unreached proteins, the owner has a real choice of placeholder, and I would put it to them as a
   choice, not settle it:**
   - **(i) the frozen compartment mean**, as 9.170 reads and the earlier pass's revised recommendation has it. It
     changes nothing for one-compartment proteins. It rests on localisation, which the owner objected to on 7
     December ("that implies multiple optimal pH if the enzyme is in multiple compartments"), and for a protein in
     two compartments of different pH it asserts a discount in both. Measured here: not distinguishable from a
     constant.
   - **(ii) a sequence-fitted optimum**, flagged "fitted, not measured". One value per protein that owes nothing to
     its compartments, so the owner's objection of 7 December does not arise. Better than (i) on acid and alkaline
     enzymes, no different elsewhere. Its cost: under the as-built weight (not rescaled, deviation inert) it puts a
     static factor on **every** enzyme, including the 1,839 one-compartment ones that (i) leaves at 1: median 0.90,
     below 0.8 for a third of the test proteins (measured here, on the UniProt-commented set, width 1.5). That is a
     visible change to the whole model resting on a value with 0.5 to 0.9 of error.
   - **My own lean is (i) while the weight is as built, and (ii) only together with a ruling that the weight is
     rescaled to 1 at rest.** Rescaled, a centre changes nothing until the pH deviation is live, and then what it
     contributes is the first-order term; the fit supplies its sign no better than "above rest". So the case for (ii)
     is the conceptual one, one protein and one centre independent of compartments, more than a measured gain. I
     hold this lean loosely: it rests on one fit, two test sets and Human-GEM's annotation.
4. **Whichever is chosen, the mixed-method consequence is recorded** (6.7): measured and fitted optima are not the
   same method, and a comparison across them is method-dependent.
5. **The width is not touched by any of this** (section 7).
6. **Two pieces of evidence the owner did not have and can use whatever they rule:** the frozen compartment mean
   scored against measured optima for the first time (6.1), and that most measured human optima away from the
   compartment mean lie above it (6.6).

**The weakest points of this pass, plainly.** The fit is mine, run once on 27 December on embeddings, with a script
parse for labels, and has had no independent check. The headline gain appears on one test set and not on the other.
The fit is on the 480-dimension embedding, not on the 65 columns the node carries, and nothing shows the node's
columns keep the signal. Compartments are Human-GEM's and not the sourced localisation the row rules. And the
question of which test set the unreached proteins resemble, on which the choice between (i) and (ii) partly turns,
is not answered.

**What would change the recommendation.** A check of the fit by a second pass that finds the gain over the frozen
mean absent on the UniProt set too would remove option (ii). A fit on the node's actual 65 columns that loses the
signal would do the same. In the other direction, a fit trained on the union of both label sets and scored on new
measurements, such as the curation pass's own tranche, that held a clear gain on neutral enzymes as well would make
(ii) the plain choice.

## 10. What this pass did not do

- It did not retrain the fit with EpHod's labels added (the embedding job for them was stopped after the human
  rows), nor test a non-linear fit, nor run any published predictor.
- It did not fetch pKPDB's files or M-CSA's, so their coverage of the 2,839 is uncounted.
- It did not search stability databases to a count (section 5, marked).
- It read at the abstract only: `wei2023comparative`, `nielsen2001determinants`, `nielsen1999electrostatics`,
  `reis2021pkpdb`, `ribeiro2018mechanism` (PMC and Europe PMC gave no full text today: section 11).
- It verified no licence in the sense `CLAUDE.md` asks; it records the licence sentences it met while reading, and
  licence verification is an Opus step by the rule of 8 December 2026.
- It edited no file of the repository but this record and its progress log, committed nothing and pushed nothing.

## 11. Sources, saved copies and what failed

Saved in `data/raw/public_pages/enzyme_ph_local_training_data_2026-12-27_pages/`, each with a `.json` beside it that
holds its address, time and SHA-256. All times are 27 December 2026, UTC.

| What | Address | Read at | Saved as | SHA-256 |
|---|---|---|---|---|
| SABIO-RK terms | `https://sabio-old.h-its.org/layouts/content/termscondition.gsp` | 22:52:24 | `1ce9e174bf39254f.html` | `1ce9e174bf39254f5428ed7806eb23eddd5159c56a14b15ac96e694f150a1fbe` |
| OED paper, full-text XML (PMC12807643) | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12807643/fullTextXML` | 22:52:34 | `8c635c6e32292de2.txt` | `8c635c6e32292de2c218e1553dab9ce23926d13935d065fca6baa8053a9004b5` |
| PypKa server paper (PMC11223823) | same service, `PMC11223823` | 22:53:37 | `c82a6e758f1d5a28.txt` | `c82a6e758f1d5a280be0b44afda7b4d09e9ab9bcfc1a512facb36722c3ab5872` |
| UniKP paper (PMC10713628) | same service, `PMC10713628` | 22:53:43 | `4d06dbe269dd95ae.txt` | `4d06dbe269dd95aef3794b82d7731ad07e0cbce31f183a460a169f7e638b0743` |
| MPEK paper (PMC11317537) | same service, `PMC11317537` | 22:53:48 | `16beccd1ba70b996.txt` | `16beccd1ba70b9964fabee6cfd95234751cf893a425883ae9663389ce98cdb9a` |
| Proteome-pI 2.0 paper (PMC8728302) | same service, `PMC8728302` | 22:53:55 | `b033b944af07bcbc.txt` | `b033b944af07bcbc853290cf69f0c91c42c81b3e7808203990ef90c6628b8fcd` |
| UniProt, reviewed entries with a pH-dependence comment, all organisms, with sequence (5,734) | `https://rest.uniprot.org/uniprotkb/stream?query=(cc_bpcp_ph_dependence:*) AND (reviewed:true)&fields=accession,gene_primary,organism_name,organism_id,lineage_ids,ec,length,ph_dependence,kinetics,sequence&format=tsv` | 22:55:51 | `072c8f752398dd5d.txt` | `072c8f752398dd5d955d60d173036d470fb5cd8ad2c021b8f19df85e3943f656` |
| OED API description, with its licence sentence | `https://openenzymedb-api.platform.moleculemaker.org/api/v1/openapi.json` | 22:58:15 | `68cd4ef0c0ba4735.txt` | `68cd4ef0c0ba4735a60dc0e798124de637903fb638a4a869fa6ff9d03978627b` |
| OED 1.0.0 download (a gzip, saved with a `.txt` name) | `https://openenzymedb.platform.moleculemaker.org/assets/downloads/OpenEnzymeDatabase-1.0.0.csv.gz` | 22:58:48 | `5cfc32cbffceb25b.txt` | `5cfc32cbffceb25beba0928a73fd0c00be550e9418839c2f1c0cbe4df9654060` |
| EpHod training table | `https://zenodo.org/records/14252615/files/pHopt_data.csv?download=1` | 23:03:23 | `6c2ce7f68e28e413.txt` | `6c2ce7f68e28e4130904a96fc071dbf7fe78e090bd1e408408038f01fa75a3e9` |
| EpHod deposit README | `https://zenodo.org/records/14252615/files/README.txt?download=1` | 23:03:27 | `d430f324d6580ae9.txt` | `d430f324d6580ae948da9d4a6d5a62952aac88fb429042191b9859c5ea6c8d12` |
| PubMed connector, full-text tool, three articles (abstracts only came back) | PMC2203286, PMC2312414, PMC60078 | about 22:59 | `pubmed_fulltext_PMC2203286_PMC2312414_PMC60078.json` | `bf94b30e0723ed618e095d7543bb980b201456d993ed48da36d920eb7509b3c1` |
| PubMed connector, records with abstracts | PMIDs 37549424, 32857502, 30895643, 34165292, 35837736, 41570305, 34260689 | about 22:59 | `pubmed_metadata_pka_7.json` | `eec61323296860efd7a6005cf98c2ed2e85f9289492e7b67c9cba1fdbe795799` |
| PubMed connector, records with abstracts | PMIDs 11522925, 10491128, 10860737, 20954248, 29106569 | about 23:00 | `pubmed_metadata_phprofile_5.json` | `acd51aff9f3163670ff08e0cf04e2925307a8b35eda7ea955d0bb028379375c8` |

Also saved and not used: `05b97ec552805f74.txt` (PMC9072336, an unrelated enzyme-design paper a search returned),
`140b6583659b1721.html` (an OED page that returned its script shell only), `c7086e30c6aefdb7.txt` (CatOpt's test
set). Read from the earlier pass's folder, not fetched again: Human-GEM v2.0.1 `genes.tsv`,
`data/raw/public_pages/ph_and_store_fixed_values_2026-12-27_pages/7b37ce037f4f1e2a.txt`, SHA-256
`7b37ce037f4f1e2a01d92547145ffadccd792ec4d84a82632c84ed39fa2fb3de`. ESM-2 weights in `data/raw/esm/`, both hashes
equal to the pins of `scripts/fetch_raw_sources.sh:299-300`.

**Refusals, recorded and not routed around.** `pmc.ncbi.nlm.nih.gov/articles/PMC12807643/` (a check that the visitor
is human); `academic.oup.com/nar/article/54/D1/D643/8313833` (HTTP 403); `sabiork.h-its.org/layouts/content/about.gsp`
(the site's robots file disallows it); `huggingface.co/datasets/RosettaCommons/CatPred-DB/raw/main/README.md` (HTTP
401). For the first two the same article was read at Europe PMC; for SABIO-RK the terms were read on its older host;
for CatPred-DB the second source of the same data type was OED.

**Transient failures (HTTP 500 at Europe PMC's full-text service, each requested twice, not refusals):** PMC10335264,
PMC12355964, PMC2203286, PMC2312414, PMC60078, PMC5753290. The PubMed connector's full-text tool then answered for
three of them "PMC sent no full text", so those works are read at the abstract. PMC10335264 and PMC12355964 were
never read, and nothing here rests on them.

**Quotations taken from earlier records and not re-read here** (their saved copies are not on this machine): every
sentence attributed to `gado2025machine` and `talley2010ph`, and the figures of the 7 December predictors record.

No page read carried text addressed to an AI assistant.

Runs (the compute tool's own record): `run_fnnwp7b4gkh1nb3dkjzz7hg5y4`, `run_5mj7x0r8hgnt0r7aky55hr89n1`,
`run_y891p5mppd2qfb66tsfp1at9m4` (OED); `run_7zwarmmsyg52jxds9a93h4qs39` (labels); `run_hermrb5tqjgxmvbnd1q6yx1cgy`
(frozen mean); `run_cnpdn3exdwk8gd1y6hztyg1xrd`, `run_dsq4j73jthk296abg1vmvdk7w1` (EpHod table);
`run_a0azth7cyfyzt5r7tbp7qdj7ta`, `run_dy719wqqrksg8y0zm0v5dm7jyw`, `run_ddgjdangfw1ma5jackc47s8md2` (the fit);
`run_srx1c3530h2mdk567bnzsj6rfb` (second test set); `run_nekrz848yhny98p869qmkew9rj`,
`run_4zg1pcmrwebt7e23rc7784yjrq` (side of rest). Scratch: `data/raw/enzyme_ph_local_2026-12-27_work/` holds
`embed_uniprot_ph.py`, the embeddings (`emb/`, complete; `emb_ephod/`, the first 1,600 of 8,450 only), and the two
per-protein prediction tables.

## Entries owed in docs/references.bib

None of these is in `docs/references.bib` (searched by PMID). Fields below are as the PubMed connector or the Europe
PMC XML gave them on 27 December 2026; building the entries, and confirming each against the second index, is an Opus
step by the rule of 8 December 2026. The `note` of each should say what was held, as marked.

| Proposed key | Work | Identifiers | Held |
|---|---|---|---|
| `yuan2026open` | Yuan L, Bianchi DM, Arneson K, et al., Zhao H. Open Enzyme Database: a community-wide repository for sharing enzyme data. Nucleic Acids Res 54(D1):D643-D651 | PMID 41188073, PMC12807643, doi 10.1093/nar/gkaf1082 | FT, Europe PMC XML; article CC BY-NC 4.0 by its XML |
| `reis2024pypka` | Reis, Clevert, et al. PypKa server: online pKa predictions and biomolecular structure preparation with precomputed data from PDB and AlphaFold DB. Nucleic Acids Res 52(W1):W294, 2024 | PMID 38619040, PMC11223823, doi 10.1093/nar/gkae255 | FT, Europe PMC XML; last page and author initials not read |
| `yu2023unikp` | Yu, Deng, et al. UniKP: a unified framework for the prediction of enzyme kinetic parameters. Nat Commun 14:8211, 2023 | PMID 38081905, PMC10713628, doi 10.1038/s41467-023-44113-1 | FT, Europe PMC XML; author initials not read |
| `wang2024mpek` | Wang, Yang, Chen, et al. MPEK: a multitask deep learning framework based on pretrained language models for enzymatic reaction kinetic parameters prediction. Brief Bioinform 2024, bbae387 | PMID 39129365, PMC11317537, doi 10.1093/bib/bbae387 | FT held, read only for its use of pH as an input |
| `kozlowski2022proteome` | Kozlowski LP. Proteome-pI 2.0: proteome isoelectric point database update. Nucleic Acids Res 50:D1535, published online 28 October 2021 | PMID 34718696, PMC8728302, doi 10.1093/nar/gkab944 | FT held, opened for its record only; nothing is asserted from it |
| `wei2023comparative` | Wei W, Hogues H, Sulea T. Comparative Performance of High-Throughput Methods for Protein pKa Predictions. J Chem Inf Model 63(16):5169-5181, 2023 | PMID 37549424, PMC10466379, doi 10.1021/acs.jcim.3c00165 | AB |
| `nielsen2001determinants` | Nielsen JE, Borchert TV, Vriend G. The determinants of alpha-amylase pH-activity profiles. Protein Eng 14(7):505-12, 2001 | PMID 11522925, doi 10.1093/protein/14.7.505 | AB |
| `nielsen1999electrostatics` | Nielsen JE, Beier, Otzen, et al. Electrostatics in the active site of an alpha-amylase. Eur J Biochem 264(3):816-24, 1999 | PMID 10491128, doi 10.1046/j.1432-1327.1999.00664.x | AB |
| `reis2021pkpdb` | Reis PBPS, Clevert DA, Machuqueiro M. pKPDB: a protein data bank extension database of pKa and pI theoretical values. Bioinformatics 38(1):297-298, 2021 | PMID 34260689, doi 10.1093/bioinformatics/btab518 | AB |
| `ribeiro2018mechanism` | Ribeiro AJM, Holliday GL, Furnham N, Tyzack JD, Ferris K, Thornton JM. Mechanism and Catalytic Site Atlas (M-CSA): a database of enzyme reaction mechanisms and active sites. Nucleic Acids Res 46(D1):D618-D623, 2018 | PMID 29106569, PMC5753290, doi 10.1093/nar/gkx1012 | AB |

All ten are journal articles in PubMed; none is a preprint. The datasets (UniProtKB, EpHod's Zenodo deposit, OED's
download, SABIO-RK) belong in `docs/data_sources.md` if any is used, with their licences verified on Opus.

## 12. Independent recomputation of sections 6.1, 6.2 and 6.5 (appended 27 December 2026, Opus)

The pass named its own weakest point: "The fit is mine, run once on 27 December on embeddings, with a script parse
for labels, and has had no independent check." It also named the check that would overturn its option (ii): "A check
of the fit by a second pass that finds the gain over the frozen mean absent on the UniProt set too would remove
option (ii)." This section is that check, run on the two saved prediction files in
`data/raw/enzyme_ph_local_2026-12-27_work/` (`human_gem_248_predictions.csv`, `human_gem_ephod_only_predictions.csv`),
recomputing the errors and the paired bootstrap intervals from scratch. It does **not** refit the model, so it checks
the arithmetic and the inference, not the fit itself; the fit remains unreplicated.

**Every figure reproduces.** On the 225 UniProt-commented proteins with a compartment: constant 7.2 gives 1.063,
the frozen compartment mean 0.993, fit B 0.861, fit C 0.894, each matching 6.1 and 6.2 to three decimals. The
intervals match within bootstrap noise (frozen against constant -0.070, -0.167 to +0.027, where 6.1 has -0.168 to
+0.028; fit B against frozen -0.132, -0.223 to -0.037, where 6.2 has -0.225 to -0.041). On the EpHod-only set:
0.490 / 0.505 / 0.512 on the 430 with a compartment, +0.008 (-0.042 to +0.056); 152 of 438 rows (35%) sit at exactly
7.4 or 7.5, and excluding them 0.614 / 0.596 / 0.576, -0.020 (-0.089 to +0.048). So **the headline gain on the
UniProt set survives this check, and option (ii) is not removed by it.**

**But the gain is alkaline only, which qualifies 6.5's summary sentence.** Splitting the same 225 proteins by their
measured optimum, which 6.2 did not do (it split by the *predicted* frozen value, at 6.9):

| Measured optimum | Proteins | Constant 7.2 | Frozen compartment mean | Fit B |
|---|---|---|---|---|
| below pH 6 | 37 | 2.277 | **1.283** | 1.593 |
| pH 6 to 8 | 102 | **0.415** | 0.613 | 0.496 |
| pH 8 and above | 86 | 1.308 | 1.319 | **0.979** |

Each of the three predictors wins one band and no predictor wins two. The fit's whole advantage over the frozen
mean comes from the alkaline band; **at the acid end the frozen mean is the better of the two by 0.31**, and in the
middle a bare constant beats both. So 6.5's "better than the frozen mean on proteins with acid or alkaline optima"
holds for alkaline and is **wrong for acid**, and the pass's own observation that the fit "pulls the extremes to the
middle" is what produces it: pulling in from the acid end costs more than the compartment mean's lysosomal signal,
which section 6.1 identifies as where that signal lives.

**What this does to the choice in 9.3.** It is evidence against a clean ranking of (i) and (ii), not for either. The
frozen compartment mean is better exactly where a compartment carries real information, and the fit is better where
it does not. The honest reading is that neither placeholder dominates on the model's own proteins, which strengthens
recommendation 2 (take the 700 sourced values first) and leaves the placeholder for the remainder a closer call than
6.2's single interval suggests. A third option the pass did not list follows from the table and is the owner's to
weigh: the better predictor differs by band, and under `CLAUDE.md`'s uniform-method rule a per-band choice is not
available, which is itself an argument for one placeholder chosen on grounds other than measured error.

Nothing else in the record is changed by this check, and nothing here is built.
