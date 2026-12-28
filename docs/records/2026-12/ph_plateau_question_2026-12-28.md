# What a protein whose sourced pH optimum is a plateau should carry (decisions 9.135, 9.191, 9.198)

Class: record. Recorded 28 December 2026. **Nothing here is a ruling.**

Filing note. This is a Fable pass (Fable 5.2, checked at the start; no fallback) started on the owner's choice of
28 December 2026, "Put the plateau question to a Fable pass", on the card "The sourced optima are plateaus, not
points. What should the encoder take?". It rules nothing. It wrote this record, its progress log
`ph_plateau_question_2026-12-28.progress.md`, and the draft table `configs/curated_enzyme_ph_ranges_draft.csv`, and
edited no other file. Nothing was committed or pushed. Scratch is under
`data/raw/ph_plateau_question_2026-12-28_work/`, saved pages under
`data/raw/public_pages/ph_plateau_question_2026-12-28_pages/`; neither is in git.

**What kind of claim each sentence is.** "Measured here" means computed on 28 December 2026 **on database files, the
two draft ledgers as committed at `cdb752c1` and Human-GEM v2.1.1's gene list, not on a built graph release**; no
graph was read, and no number here is a statement about the current graph or encoder. "Arithmetic" means computed
from a formula written in this record. A compartment is Human-GEM's annotation mapped to the resting values of
`mechanistic_pathway_learning/graph/compartment_resting_ph.py` (the mapping of names to letters is mine: "Inner
mitochondria" is put with the matrix at 8.0 and "Cell membrane" is left unmapped); it is **not** the sourced
localisation row 9.135 rules, which is not built. Runs are named by their id in the Claude Science record.

Sections were written as the work went; section 0 was written last.

## 0. The answer in one place

**What should a protein with a 2-to-4-unit plateau carry? Two ionisation constants, not a centre and a width; and so
should every other enzyme, because the plateau is the wide tail of one distribution and not a second kind of
protein.** The form is the two-ionisation bell, activity proportional to 1/(1 + 10^(pKa1 - pH) + 10^(pH - pKa2)),
with both constants set from the stated range and neither learned (sections 2, 3, 6). It is what a pH profile
physically is; it gives a narrow enzyme the curve already built, to within 0.03; and it gives a plateau enzyme a flat
top and steep shoulders, which no Gaussian does.

1. **The midpoint encoding is wrong for a plateau protein in a way that matters.** For AASDHPPT ("very broad, 6 to
   10") in the cytosol it asserts three quarters of peak activity and a 19% gain on an alkaline shift of 0.3; the
   bell says the enzyme does not notice. The compartment's resting pH lies inside the stated optimum range for 55 of
   112 protein-compartment pairs, and for those the sign of the modelled sensitivity comes from where the midpoint
   happens to sit (section 4.3).
2. **"No pH weight" is the limit of the bell on a plateau, so it needs no rule of its own.** The 27 December
   argument against it was algebra on a Gaussian of finite width and does not carry over to a sourced plateau; it
   still holds once a shift reaches a shoulder, which the bell handles (section 3.1).
3. **The BRENDA `pH_Range` gap is closed: all 1,216 pages read, none refused.** 5,401 rows, 492 human. The field is
   clean of the assay-pH problem (31 rows of 5,401, 0.6%), and where it states a level its edges are **half the
   maximum** (median 0.50 over 2,918 edges). But **378 of the 492 human rows name no accession**, so it gives a
   range to **81 of 2,863 accessions (2.8%)**, 19 with both levels stated (section 5).
4. **How wide a profile typically is**: human BRENDA ranges have a median of 2.50 pH units (quartiles 1.75 to
   3.50); solved with their stated levels, the Gaussian-equivalent width is **1.43 for human rows and 1.60 over
   1,386 rows of all organisms**, which reproduces S3a's untraceable 1.5 on twenty times the evidence. Separations
   wide enough to be the plateaus of the 207-paper reading are 11% to 15% (section 5.4).
5. **UniProt's ranges and BRENDA's are different quantities.** UniProt's are mostly the top (median 1.0; 55 of 90
   are narrower than any half-activity range can be); its optimum lies inside BRENDA's range for 24 of 26 proteins
   with both; and three wide UniProt "optimum" ranges turn out to be activity ranges at 25% to 50% (section 5.5).
6. **9.135's two halves**: the width can be read off a stated range for **108 proteins (3.8%)**, the centre for
   308 (11%). A protein with no range takes the same form with the default separation, fixed, which is S3a's seed.
   No parameter is learned anywhere, as 9.191 asks; the recommendation is one rule in five tiers (section 6).
7. **Judging the fit**: scored against the stated range instead of its midpoint, each baseline's error falls by
   0.16 to 0.17, more than the fit's 0.13 gain, but the difference between the two baselines moves by only 0.016.
   So the midpoint artefact inflates every error on that set without by itself explaining the gain. The fit's
   predictions are not on this machine and it was not re-scored (section 7).

Section 8 lists what could not be settled, section 9 the weakest point (the constants rest on range edges whose
meaning was inferred, not read in a paper) and the check that would overturn the recommendation. A draft table of
the stated ranges is at `configs/curated_enzyme_ph_ranges_draft.csv`.

## 1. What is built, quoted from the code

The weight the encoder applies is at `mechanistic_pathway_learning/models/linear_response_encoder.py:1489-1492`:

```
deviation = state[self.ph_proton_node_index]  # [compartments, B, C]
fraction = torch.exp(self.log_ph_sensitivity)[:, None, None] * deviation  # the fractional change in [H+]
change_in_ph = -torch.log10(torch.clamp(1.0 + fraction, min=1.0 + SMALLEST_PROTON_FRACTION))
per_compartment = torch.exp(-(change_in_ph / self.ph_activity_width()[:, None, None]) ** 2)
```

and the comment at line 427 states it as `w_pH = exp(-(delta pH / width) ** 2)`, "with the optimum taken as the
compartment's resting state, which makes w_pH a function of delta pH alone". The width is **per compartment**,
`low + (high - low) * torch.sigmoid(self.ph_activity_width_logit)` (line 1471), seeded at
`DEFAULT_PH_ACTIVITY_WIDTH = 1.5` and held in `PH_ACTIVITY_WIDTH_BOUNDS = (0.7, 2.8)` (lines 462-463). The weight
multiplies the settled state at line 1875, `state = state * self.compartment_ph_weight(settled)`.

So three things are true of what is built, and the recommendation below is about them and not about row 9.135's
unbuilt design: **no protein carries a centre** (the centre is the compartment's rest, and the absolute pH never
enters); **no protein carries a width** (it is the compartment's); and **the form is a Gaussian in pH**, whose `w`
is the distance at which activity is 1/e, its full width at half maximum being 2 sqrt(ln 2) w = 1.665 w (2.50 pH
units at the seed, 1.17 to 4.66 at the bounds; arithmetic, run `run_8c8k5qtqrstypjtqpame8y5fn1`). The only place a
per-protein centre and width exist in code is the planted-controls script, which is not the model:
`experiments/ph_optimum_planted_controls.py:484`, `torch.exp(-((offset + d) / s[:, None]) ** 2)`, with its
rescaled-to-rest variant at line 483.

## 2. What a pH-activity profile is, which is what decides the form

**The form.** The rate of a step that needs one protonation state of the enzyme (or of the enzyme-substrate
complex) is proportional to the fraction in that state. With one group that must be deprotonated (pKa1) and one that
must be protonated (pKa2), that fraction is

    f(pH) = 1 / (1 + 10^(pKa1 - pH) + 10^(pH - pKa2)).

Sources, both peer reviewed, both held as abstracts only (section 8): Brocklehurst and Dixon 1976 (PMID 7241), whose
rate equation has kcat divided by a function "of the form (1 + [H]/K1 + K2/[H])", the pH-dependence of kcat being
"determined only by A", the ionisations of the enzyme-substrate complex; and Dixon 1973 (PMID 4722033), on the
shapes these curves can take. The form is also what authors fit: a BRENDA pH-range row read here for human SAT1
(EC 2.3.1.57, P21673, literature 685168) reads "bell shaped pH activity profile, depending on ionization state of
two groups with apparent pKa values of 7.27 and 8.87".

**What the form implies, as arithmetic checked in a recorded run** (`run_8c8k5qtqrstypjtqpame8y5fn1`; the two
limits reproduce Dixon's abstract, which gives the sharpest peak as "1.53pH units, i.e. of 2log(3+2√2)" and, only
when "the protonations that activate and deactivate the reactant are co-operative", "1.14pH units, i.e. to
2log(2+√3)"):

| pKa2 - pKa1 | Full width at half the peak | Width of the top where activity is at least 90% of the peak | Peak as a fraction of the all-active limit |
|---|---|---|---|
| 0.6 (two independent, equivalent sites) | 1.53 | 0.57 | 0.50 |
| 1 | 1.69 | 0.64 | 0.61 |
| 2 | 2.29 | 0.95 | 0.83 |
| 3 | 3.10 | 1.49 | 0.94 |
| 4 | 4.03 | 2.24 | 0.98 |
| 5 | 5.01 | 3.14 | 0.99 |
| 6 | 6.00 | 4.11 | 1.00 |

Three consequences matter here.

1. **A plateau is not an imprecise optimum; it is what two well-separated ionisations give.** A 2-to-4-unit top
   (AASDHPPT 6-10, NMRK1 6.5-9.0) is pKa values 4 to 6 units apart. Inside it the activity does not depend on pH to
   first or second order, and outside it falls by a factor of ten per pH unit. "The optimum" of such an enzyme has
   no location more precise than the plateau, and its midpoint is a property of the two pKa values and not a place
   the enzyme prefers.
2. **A narrow profile has a floor.** No single-step bell is narrower than 1.14 units at half height, and none
   without co-operative protonation narrower than 1.53. The built Gaussian's lower bound, w = 0.7, is a full width
   of 1.17: the registered bound sits on the physical floor, which is a consistency check on S3a's 71 rows and not
   something I set out to find.
3. **For a narrow profile the Gaussian and the bell are the same curve to within a few hundredths.** At the seed
   (full width 2.50, which is pKa values 2.28 apart) the two differ by at most 0.03 of the peak out to 3 units from
   the centre (0.895 against 0.914 at 0.5; 0.641 against 0.661 at 1; 0.169 against 0.139 at 2; arithmetic, run
   `run_nkpt52kh5a2nc1vfrs4pdm2t2s`). **So the family is not the issue for a narrow enzyme; the width is, and for a
   plateau the family is too**, because a Gaussian wide enough to cover a plateau has a rounded top and slow
   shoulders where the enzyme has a flat top and steep ones (a Gaussian with the full width of a pKa separation of
   5 keeps 90% of its peak over 1.95 units, the bell over 3.14).

**What the form does not cover, stated.** A measured profile is taken at one substrate concentration, in one
buffer, over one incubation time. Brocklehurst and Dixon's abstract: the pH-dependence of kcat/Km "is not
necessarily a simple bell-shaped curve"; so a profile at a substrate concentration between saturating and limiting
mixes two sets of constants and its optimum moves with the concentration. The 207-paper reading met exactly this
(substrate- and direction-specific optima: HSD17B2, NEU2, LHPP, GCK). Irreversible loss of enzyme at the extremes
during the assay narrows a measured profile; I hold no source for that sentence beyond general knowledge and build
nothing on it. And the curation pass of 8 December recorded one human curve (DAO) that "is not the Gaussian the
model's `w` assumes". The two-ionisation form is the closest simple form to what an enzyme does, not a law every
profile obeys.

## 3. The options, physiology first, then cost

"Parameters" counts learned ones; "sourced values" are fixed numbers read from a source. Under the owner's rule of
9 December 2026 and 9.191, an option with a learned parameter has to argue for itself, and none below needs one.

| Option | What the enzyme does under it | Learned parameters | Sourced values per protein | Verdict of this pass |
|---|---|---|---|---|
| (a) The plateau's midpoint as a point, with a width from elsewhere (as the table of 28 December carries it) | A peak at a pH nobody measured as a peak, and a slope everywhere but there. For a protein whose compartment rests on the plateau, it asserts a static discount and a first-order pH sensitivity whose **sign is set by which side of the midpoint the compartment lies**, which the source does not say (section 4) | 0 if the width is fixed; 1 per compartment as built | 1 | **Furthest from the physiology of the four for a plateau protein.** Not recommended |
| (b) A band: 1 inside the stated range, falling outside | Right inside. Outside, the fall needs a shape and a steepness the stated range does not give | 0 or 1 (the steepness, unless set by rule) | 2, plus a rule for the fall | Right idea; as soon as the fall is set by the chemistry (a factor of ten per unit) it **is** option (c) |
| (c) The two-ionisation bell, pKa1 and pKa2 set from the stated range's edges | Flat top, steep shoulders, and the narrow profile as the same formula with the constants close together | **0** | 2 (they replace the centre and the width; no value is added) | **Closest to the physiology; recommended**, with the caveat of section 4.2 on what an "edge" means |
| (d) No pH weight for a plateau protein | Right while the compartment stays on the plateau; wrong as soon as a shift reaches a shoulder, where the enzyme loses activity tenfold per unit and the model would say nothing | 0 | 0 | Not recommended as a rule; it is the **limit** of (c) for a wide plateau, so (c) gives it where it is true and not where it is not (section 3.1) |

### 3.1 Whether the withdrawn "no pH weight" argument carries over to a plateau protein

The pass of 27 December proposed no weight for an unsourced protein and withdrew it
(`ph_and_store_fixed_values_2026-12-27.md`, 6.0-6.2) on two pieces of arithmetic. Both were derived for a Gaussian
with a finite width, and a plateau changes each.

- **"A declared absence is the greater error."** For a Gaussian, a shift s changes log activity by
  -(2ds + s^2)/width^2; a curve centred at rest keeps the s^2 term, no weight keeps neither. **On a plateau both
  terms are zero**: with the compartment at pH r between two pKa values, the slope of log activity is
  ln 10 x (10^(pKa1 - r) - 10^(r - pKa2)) / (1 + 10^(pKa1 - r) + 10^(r - pKa2)), which is under 0.03 per unit when r
  is 2 units from each constant. So for a sourced plateau, "no weight" is not a declared absence; it is what the
  source says, for as long as the shift stays on the plateau. The 27 December argument does **not** carry over
  there.
- **"No single optimum can give 1.00 in two compartments."** That holds for a Gaussian inside the registered
  widths. A plateau can: AASDHPPT's 6-10 contains the cytosol's 7.2 and the matrix's 8.0. So the argument that a
  frozen mean is "the least discount consistent with the premise" of one optimum per protein also fails for a
  plateau protein, and the owner's objection of 7 December to compartment-derived centres ("that implies multiple
  optimal pH if the enzyme is in multiple compartments") loses its force for these proteins: one plateau, several
  compartments at full activity, no contradiction.
- **Where the argument still holds**: outside the plateau. A lysosomal compartment alkalinised by 2 units takes an
  acid hydrolase off its top, and no weight would miss all of it. That is why (d) is not the recommendation: (c)
  is "no weight" exactly where the source supports it and a tenfold-per-unit fall where it does not.

## 4. Measured on the ranges UniProt's comments already state

### 4.1 How many proteins state a range, and how wide

From `configs/curated_enzyme_ph_optima_draft.csv` (run `run_7vfam4r9cnccpjpr5z2rz8rgkb`): of the 262 universe
accessions with a human UniProt pH comment, **90 (34%, Wilson 95% 29% to 40%) state the optimum as a range**
(`range_low` below `range_high`). 79 are enzymes of the 207-paper set and 11 are transporters with no EC number.
The widths: median 1.0, quartiles 0.5 to 1.75, largest 4.2; 25 are exactly 0.5, 20 exactly 1.0, and **19 are 2.0
or wider**. Against the primary reading (`configs/curated_enzyme_ph_optima_primary_checks_draft.csv`, run
`run_pvj6n2h2x5x1h9q3rzfmcsk28f`): of the 79, 41 are `optimum_human`, 35 `unresolved_closed`, 4
`unresolved_silent` and 1 `optimum_other_species` (FPGT). So a range confirmed in a paper exists for 41 proteins,
and "read" there means what section 8 of that record says it means.

Three cautions on the 90, each visible in the ledger. Some are not ranges of one profile: "Optimum pH is 5.5 and
7.5" (LPCAT1) and "6.5 and 7.5" (SLC20A1) are two optima parsed as edges, ASAH2's and GCK's ranges belong to one
substrate of two, BDH2's 7.5-9.0 are two buffers, GLB1's 4.5-5.5 is a stability experiment. Some are truncated by
the tested range: ABHD6 and ABHD12 "7.2 to 9.1; 9.1 is the highest pH tested", POLK "tested only between 6.5 and
8.5". And the comment can be narrower than the paper: PLA2G2D is 7-9 in UniProt and "broad, 6-10" in the passage
read. **This count differs from the 27 December record's "9 of them Human-GEM proteins"**, which matched
retained-activity wording and not an optimum stated as a range; neither is wrong, they count different sentences.

### 4.2 The gap in these ranges: no stated level, and it matters more than the form

"Optimum pH is 6-10" does not say what fraction of the peak the enzyme keeps at 6 and at 10. Setting two pKa values
from two edges needs that fraction, and the answer moves a great deal with it (arithmetic, run
`run_kjw0mppazr82wgn89qh9jdqbar`; a symmetric bell whose top at the stated level has the stated width):

| Stated width | pKa2 - pKa1 if the edges are 90% of the peak | if 80% | if 50% (the half-height points) |
|---|---|---|---|
| 0.5 | 0.06 | not attainable | not attainable |
| 1.0 | 2.11 | 1.19 | not attainable |
| 1.5 | 3.02 | 2.24 | 0.51 |
| 2.0 | 3.70 | 2.97 | 1.57 |
| 3.0 | 4.85 | 4.13 | 2.88 |
| 4.0 | 5.89 | 5.18 | 3.96 |

"Not attainable" is the floor of section 2: no bell has a 90% top narrower than 0.41 units, an 80% top narrower
than 0.60, or a half-height width under 1.14. **So the 33 UniProt ranges of 0.2 to 0.5 are not plateaus at all**:
they are a point stated with its reading error ("7.2-7.6"), and they carry no width information beyond "narrow".
The ranges that are plateaus are the ones of about 1.5 and up.

Only one of the 41 confirmed readings states a level at an edge (IMPA1: "about 30% of maximum at 8.0"). So for
UniProt's ranges the level is a convention someone has to choose, and it is the BRENDA `pH_Range` rows of section 5
that state it.

### 4.3 What the midpoint encoding does to a plateau protein, against the bell

For each of the 86 range-stating proteins with a mapped compartment, and each resting value its compartments take
(112 protein-compartment pairs, run `run_nkpt52kh5a2nc1vfrs4pdm2t2s`), I computed the factor at rest relative to the
curve's peak and the change in activity for a shift of 0.3 pH either way, under the built Gaussian at the stated
midpoint with w = 1.5, and under the bell with the range read as its 90%, 80% and 50% top.

**The compartment's resting pH lies inside the stated optimum range for 55 of the 112 pairs** (and the frozen
compartment mean lies inside it for 42 of the 86 proteins). For those 55 pairs:

| Form | Median change in activity for a 0.3 shift (interquartile range) | Median factor at rest | Smallest factor at rest |
|---|---|---|---|
| Gaussian at the midpoint, w = 1.5 | 9.3% (3.9% to 18.1%) | 0.96 | 0.34 |
| Bell, edges read as 90% | 4.1% (1.5% to 9.3%) | 0.98 | 0.90 |
| Bell, edges read as 80% | 7.7% (2.7% to 13.8%) | 0.95 | 0.80 |
| Bell, edges read as 50% | 22.9% (10.0% to 32.6%) | 0.82 | 0.50 |

(53, 43 and 33 of the 55 pairs have an attainable bell at the three levels; the Gaussian has all 55.) The wide
plateaus are where the midpoint encoding is plainly wrong, whatever the level:

| Protein, stated range, compartment rest | Gaussian at midpoint: factor at rest; activity at -0.3 / +0.3 | Bell, 90% reading | Bell, 50% reading |
|---|---|---|---|
| AASDHPPT, 6-10, 7.2 | 0.75; 0.78 / 1.19 | 0.99; 0.99 / 1.00 | 0.96; 0.94 / 1.03 |
| GPLD1, 4.5-8.0, 4.7 | 0.34; 0.64 / 1.45 | 0.94; 0.94 / 1.04 | 0.62; 0.71 / 1.25 |
| NMNAT2, 6.0-9.0, 6.4 | 0.58; 0.72 / 1.29 | 0.96; 0.96 / 1.02 | 0.74; 0.76 / 1.18 |
| NMRK1, 6.5-9.0, 7.2 | 0.87; 0.83 / 1.11 | 0.99; 0.98 / 1.01 | 0.90; 0.84 / 1.09 |
| PLA2G2D, 7-9 (UniProt), 7.4 | 0.85; 0.82 / 1.13 | 0.97; 0.95 / 1.02 | 0.78; 0.73 / 1.20 |

For AASDHPPT in the cytosol the midpoint encoding says the enzyme runs at three quarters of its peak and gains 19%
on an alkaline shift of 0.3. The paper says "very broad, 6 to 10", and at either sensible reading the bell says the
enzyme does not notice. **The 19% and its sign come from where 8.0 happens to sit relative to 7.2, not from any
measurement.** That is the physiological cost of option (a).

Two honest qualifications. The numbers above take the range at UniProt's word, and section 4.1 lists why several
should not be. And the table shows the level mattering as much as the form: a bell read at 50% is *more* sensitive
on the plateau than the midpoint Gaussian, because it puts the pKa values at the stated edges. The recommendation
therefore has two parts that cannot be separated: the bell, **and** a rule for what an edge means.

## 5. The source gap closed: BRENDA 2026.1's `pH_Range` pages

### 5.1 What was read

`https://www.brenda-enzymes.org/all_enzymes.php?ecno=<EC>&table=pH_Range` for **all 1,216 EC numbers of the
universe**, between 19:13 and 21:23 UTC on 28 December 2026, through `experiments/read_public_page.py` (robots file
honoured on every call; one call every 6.0 seconds, median and minimum). **Every page answered 200; none was
refused, none failed, none needed a retry.** Each page is saved with its address, time, status and SHA-256 under
`data/raw/public_pages/ph_plateau_question_2026-12-28_pages/brenda_ph_range/`, the manifest being
`brenda_range_index.jsonl` in the work directory. Every page states "Release 2026.1 (March 2026)". The background
job was stopped by the machine at its two-hour limit with 58 pages left; the same resumable script read those in
the foreground. Rows are parsed by `parse_ranges.py` into `brenda_ph_range_rows.csv` (work directory); counts are
from runs `run_4k6vmmtjh60qn5sgmygywkjysm` and `run_21g34xxc6vj6nfdhk92wdwyx1r` after the parser was corrected for
BRENDA's preliminary "B" numbers (below).

### 5.2 The counts

| | Count |
|---|---|
| EC pages read | 1,216 |
| Pages with no pH Range row | 355 |
| Rows, all organisms | 5,401 |
| Rows for Homo sapiens | 492 (447 a range "low - high", 19 a single value, 26 "additional information") |
| Human rows that name **no** UniProt accession | **378 of 492 (77%)** |
| Human rows naming a universe accession | 109 (95 of them ranges; 107 range rows once a row is counted for each universe accession it names) |
| **Universe accessions with a stated range from a human row** | **81 of 2,863 (2.8%, Wilson 95% 2.3% to 3.5%)**; 80 of them have an EC number in UniProt |
| of which the activity level is stated at both edges and a bell fits | 19 (0.7%); 22 (0.8%, 0.5% to 1.2%) have a level stated somewhere in the row |
| Universe accessions named only by a non-human row | 1 (O94923, on a snail's row; not used) |
| Rows whose commentary says "assay" | **31 of 5,401 (0.6%, 0.4% to 0.8%); 3 of 492 human rows (0.6%, 0.2% to 1.8%)** |

**The assay-pH problem of the pH_Optimum field is absent here.** Four rows in five there; six in a thousand here.
The earlier record's inference that "assay at" is a comment on pH Optimum rows and not on this field is confirmed
on the whole universe.

**The route is thin at the accession level, and that is the finding the recommendation has to stand with.** Three
human rows in four name no accession, so they are a statement about an EC number in human tissue and not about a
protein; **giving such a row to an accession because it shares the EC number would be a value by analogy, and I
did not.** 13 of the 109 accession rows name two or more universe accessions (XYLT1 with XYLT2, NUDT10 with NUDT11, PADI1
with PADI3), which the row does not resolve. 59 of the 81 accessions have one row, 18 two, 4 three; several rows for
one protein are usually substrates or directions (HPSE has three: 3.5-7, 4-5.5, 4.2-6).

How the human rows' commentary divides (492 rows; a classification by pattern, mine, the classes in
`brenda_ph_range_rows.csv`): a stated percentage of the maximum 178; no commentary 96; wording of an optimum or of
high activity ("optimal activity within") 49; an activity range without a level 29; assay 3; anything else
(substrate names, enzyme forms, free text) 137.

### 5.3 What an edge of a BRENDA range means: half the maximum

1,460 range rows (138 human) state the activity at **both** edges as a percentage of the maximum; one states 650%
and is left out. Over those 2,918 edges the stated level has **median 0.50, interquartile range 0.40 to 0.65, tenth
to ninetieth percentile 0.30 to 0.80**; 57% lie between 0.4 and 0.6, 27% are exactly 0.5, 11% are 0.8 or above. The
human rows give the same median (0.50; 0.45 to 0.65; 276 edges). **So BRENDA's pH Range is, by the curators'
practice, the half-activity range**, which is the quantity a width needs and the one UniProt's comments do not
state.

### 5.4 How wide: the histogram

Widths of stated ranges, in pH units (bins include their lower edge; file `width_histogram.csv` and figure
`ph_range_widths.png` in the work directory, run `run_v5bkpvvyxraa2xrm4c1b0ec12w` and
`run_k7pdq4snqe7gqt8m1edqdqdc02`):

| Width | BRENDA, all organisms (4,930 rows) | BRENDA, human rows (447) | BRENDA, human rows naming a universe accession (107) | BRENDA, per universe accession, widest row (81) | UniProt human optimum ranges (90) |
|---|---|---|---|---|---|
| 0 to 0.5 | 42 | 4 | 2 | 1 | 8 |
| 0.5 to 1 | 147 | 17 | 5 | 5 | 27 |
| 1 to 1.5 | 417 | 55 | 21 | 15 | 22 |
| 1.5 to 2 | 538 | 54 | 11 | 6 | 14 |
| 2 to 2.5 | 874 | 92 | 20 | 16 | 12 |
| 2.5 to 3 | 545 | 43 | 7 | 6 | 2 |
| 3 to 3.5 | 729 | 60 | 10 | 10 | 2 |
| 3.5 to 4 | 326 | 30 | 9 | 5 | 1 |
| 4 to 5 | 641 | 50 | 9 | 5 | 2 |
| 5 to 6 | 349 | 30 | 9 | 8 | 0 |
| 6 and above | 322 | 12 | 4 | 4 | 0 |
| **Median (quartiles)** | **2.70 (2.00 to 4.00)** | **2.50 (1.75 to 3.50)** | **2.00 (1.35 to 3.70)** | **2.30 (1.40 to 3.50)** | **1.0 (0.5 to 1.75)** |

The two sources are not counting the same thing, and the table shows it: **BRENDA's ranges are two and a half times
as wide as UniProt's because BRENDA's are half-activity ranges and UniProt's are, mostly, the top.** 55 of the 90
UniProt ranges are narrower than 1.14 units, which no profile's half-activity range can be (section 2).

**The constants of the bell, for the rows that state both levels** (the symmetric two-ionisation bell through both
stated levels, solved numerically; 1,386 of 1,459 rows have such a bell with its peak inside the range, over 475 EC
numbers):

| | pKa2 - pKa1 | Full width at half maximum | The Gaussian w of the same full width |
|---|---|---|---|
| All organisms (1,386 rows) | median 2.48 (quartiles 1.57 to 3.44; 10th to 90th percentile 0.82 to 4.48) | 2.66 (2.00 to 3.50; 1.61 to 4.50) | **1.60 (1.20 to 2.10; 0.97 to 2.70)** |
| Human rows (136) | 2.14 (1.19 to 2.98; 0.51 to 4.06) | | **1.43 (1.07 to 1.85; 0.90 to 2.46)** |

Two things follow, and they cut in different directions.

- **S3a is reproduced on twenty times its evidence.** The registered seed 1.5 and bounds 0.7 to 2.8 came from 71
  rows over 25 EC numbers whose conversion nobody could trace
  (`ph_optimum_curation_9135_2026-12-08.md`, section 7). Read with the stated levels, 1,386 rows over 475 EC numbers
  give a median of 1.60 and a tenth-to-ninetieth range of 0.97 to 2.70, and the 136 human rows 1.43 and 0.90 to
  2.46. No solved row is below 0.7; 8% are above 2.8. The seed stands; the lower bound has nothing under it.
- **The typical enzyme is not a broad plateau.** A pKa separation of 2.1 to 2.5 is a top about one unit wide at
  90%. **Separations of 4 or more, the 2-to-4-unit plateaus of the 207-paper reading, are 15% of solved rows (11%
  of human ones).** So the plateau is the tail of one distribution of widths and not a second kind of enzyme, which
  is the strongest argument for one form with two constants over a special rule for "plateau proteins".

### 5.5 BRENDA's ranges against UniProt's comments for the same protein

26 universe accessions have both a BRENDA range row and a human UniProt optimum (36 row-accession pairs; run
`run_bez4qkndt6djvcmf1trwam6h8f`). Whether the two cite the same paper was **not** checked, so agreement here is
not two independent sources.

- **UniProt's optimum (point or range) lies wholly inside the BRENDA range for 32 of 36 pairs (89%, Wilson 75% to
  96%), and for 24 of 26 proteins inside at least one of its ranges (92%, 76% to 98%).** That is what a top inside
  a half-activity range should look like, and it is a check on both: neither is filing a different quantity under
  the name.
- The one protein with no overlap is ISYNA1 (BRENDA "optimal activity" 7.0-7.5, UniProt 8.0).
- 12 proteins have a range in both (17 pairs): BRENDA's is the wider in 12 pairs, equal in 2 (AADAT, twice 7-9),
  narrower in 3.
- **Three of those show that a wide UniProt "optimum" range can be an activity range in disguise.** CERK: UniProt
  "Optimum pH is 6.0-7.8", BRENDA "approx. 25% of maximal activity at pH 6.0 and pH 8.0". PADI4: UniProt 6.5-9.0,
  BRENDA "pH 6.5: about 50% of maximal activity, pH 8.0: about 70%". HPSE: UniProt 4-6, BRENDA "pH 4.2: maximal
  activity, pH 6.0: about 50% of maximal activity". Against them, two narrow UniProt ranges sit well inside
  BRENDA's half-activity edges as tops should (ENTPD6 7.0-7.4 inside 6.7-7.8; GALC 4.0-4.4 inside 3.7-4.9 at 70%
  and 65%). Five proteins; it settles nothing as a rate, and it is why section 6 does not read a UniProt edge as a
  90% point.

### 5.6 A check of the form against the optimum the same paper reports

If the symmetric bell is a fair description, the optimum a paper reports should sit at the centre of its own
half-activity range. For 1,028 range rows (90 human, 445 EC numbers) with both levels, a solved bell and exactly one
non-assay pH_Optimum row from the same paper, organism and EC number (the earlier pass's
`brenda_ph_optimum_rows.csv`; run `run_w7kj4en5bhma1bd3my9252e11m`):

| Centre taken as | Mean signed difference from the stated optimum | Mean absolute | Within 0.25 | Within 0.5 |
|---|---|---|---|---|
| (pKa1 + pKa2)/2 of the bell through the stated levels | -0.01 | 0.33 | 53% | 79% |
| the plain midpoint of the stated range | +0.01 | 0.34 | 58% | 83% |

The optimum lies in the middle half of its range for 91% of rows (median position 0.50, quartiles 0.40 to 0.60).
Read plainly: **profiles are symmetric enough that a centre and a separation describe them, to about a third of a
pH unit**; unequal edge levels do not locate the optimum better than the midpoint does (the difference is 0.01,
interval -0.002 to 0.021, and where the levels differ by 0.15 or more the optimum is on the higher-level side in
57% of rows); and a third of a unit is the floor on how well any centre is known even inside one paper. It is also
a limit of the form: the bell cannot hold the asymmetric curves the 8 December pass measured (ARSA, CTSL).

### 5.7 A defect found in the earlier pass's parser, reported and not edited

`parse_brenda.py` of the 28 December curation pass reads the EC number with a pattern that stops at a letter, so
BRENDA's eight preliminary numbers in the universe (2.3.1.B41, 2.3.1.B43, 2.3.1.B46, 1.1.1.B40, 4.2.99.B1,
3.6.4.B8, 1.14.14.B9, 1.3.1.B13) are filed in `brenda_ph_optimum_rows.csv` under truncated numbers ("2.3.1.",
"1.1.1."), and because three of them truncate to the same string, **the pH_Optimum pages of 2.3.1.B43 (10 rows) and
2.3.1.B46 (3 rows) were skipped as duplicates**: 13 rows of 2026.1 that the committed record's row counts do not
include. I have not checked whether any of the 13 names a universe accession. My own parser had the same fault
until I found it; on the range pages it cost nothing (those two pages hold no range row).

### 5.8 The draft table

`configs/curated_enzyme_ph_ranges_draft.csv`: **197 rows over 159 accessions** (5.6% of the universe, 4.8% to
6.5%): 107 BRENDA rows (a row counted once for each of the 81 accessions it names) and the 90 UniProt ranges; 12 accessions are in both. Columns: the stated
edges, the stated level at each edge where the row gives one, a `range_kind` (`level_stated_both_edges` 26 rows,
`level_stated_not_at_both_edges` 6, `activity_range_no_level` 16, `optimum_or_high_activity_wording` 8,
`no_commentary` 19, `other_commentary` 31, `assay` 1, `uniprot_optimum_range_level_not_stated` 90), the bell's two
constants where both levels are stated (arithmetic of this pass, not a measured pKa; CERK's come out in reverse
order, which is the co-operative, narrowest case), `sources` with the saved copy and read time, and a `note`. **Every
row's verdict is `single_source`**: no BRENDA literature page and no paper was read by this pass, BRENDA's
literature ids are not resolved to PMIDs, and where both routes state a range for a protein I did not establish
that they are different papers.

## 6. What this does to 9.135's two halves

Row 9.135 has a protein carry "its own optimum and width", measured where sourced and otherwise a pair learned per
protein; 9.191 removes the learned pair; the row's status still lists "the learned width's start and bounds (after
the curation pass)" as open. With sections 2 to 5 in hand:

**The centre half.** A protein does not have to carry a centre as a primitive. It can carry the two constants, of
which the centre is the mean. For a narrow enzyme that changes nothing (the centre is the optimum, known to about a
third of a unit, section 5.6). For a plateau enzyme it removes a number that was never measured and the false
sensitivity that came with it (section 4.3).

**The width half.** It can be read off a stated range, with no learned parameter, for this many proteins:

| Evidence for the width | Universe accessions | What it supports |
|---|---|---|
| A BRENDA human row naming the accession, levels at both edges, a bell that fits | 19 (0.7%) | both constants, solved |
| Any BRENDA human range row naming the accession | 81 (2.8%, 2.3% to 3.5%) | both constants, the edges read as half-activity points by the field's practice (section 5.3), flagged where the row states no level |
| A UniProt optimum range wider than 1.14, no BRENDA row | 27 | a **lower bound** on the half-activity width, no more (section 5.5) |
| Either of the two rows above | **108 (3.8%, 3.1% to 4.5%)** | |
| A UniProt range of 1.14 or narrower, or a point optimum, no BRENDA row | about 200 (51 narrow ranges and 149 points) | a centre only |
| Nothing at the accession level | 2,555 of 2,863 | neither |

So **the width is sourced for about 4% of the universe and the centre for about 11%** (308 accessions have a human
UniProt value or a BRENDA range; the 28 December table's 326 counts usable optimum claims on its own definition).
The plateau question is real and the physiology is clear, and it reaches roughly a hundred proteins.

**What a protein with no range should carry.** The same form with a separation fixed by rule at the sourced typical
value: the separation whose full width matches w = 1.5, which is 2.28. That is S3a's seed, now resting on 1,386
rows instead of 71 (section 5.4), **fixed and not learned**, which is what 9.191 and 9.170 ask ("stays at the value
it starts from"). It is a class default and says so; it is not that protein's width, and a row carrying it is
flagged like any unsourced value. Numerically it is the Gaussian already built, to within 0.03 (section 2), so
nothing changes for those proteins except that the form is one form.

**What I recommend, as one rule in five tiers; nothing here is ruled.**

1. **One form for every enzyme: the two-ionisation bell, relative to its own peak,**
   w(pH) = (1 + 2 x 10^(-D/2)) / (1 + 10^(pKa1 - pH) + 10^(pH - pKa2)) with D = pKa2 - pKa1, the absolute pH being
   the compartment's resting value plus the shift, as row 9.135 already needs for a per-protein centre. It keeps the
   built weight's bound in (0, 1]. No learned parameter.
2. **Levels stated at both edges: the two constants solved from them** (19 proteins today).
3. **A range with no stated level in BRENDA's pH Range field: the edges taken as the half-activity points**, flagged
   "level not stated", because that is what the field's edges are where they say (median 0.50).
4. **A UniProt optimum range: the centre from its midpoint; the separation the larger of the default and the one
   whose half-activity width equals the stated width.** A stated optimum range lies inside the half-activity range
   on either reading of it, so this is the narrowest profile consistent with the sentence: it never makes the
   enzyme *more* pH-sensitive than the default, and it gives AASDHPPT its plateau (6-10 becomes a separation of
   3.96: 0.96 of peak at 7.2, and 0.94 or 1.03 after a shift of 0.3, against the midpoint Gaussian's 0.75 and 0.78
   or 1.19). A range narrower than the default's width changes nothing but the centre.
5. **A point optimum: centre and the default separation. No optimum: 9.135's placeholder question, which this pass
   does not touch** and which stays between the frozen compartment mean and the fitted value as the 27 December
   record left it.

**What it costs.** Learned parameters: none added, and the per-compartment learned width (one per compartment,
built) would go with 9.191. Sourced values per protein: two, in place of two. Code: the weight needs the absolute
pH, which the per-protein centre of 9.135 needed anyway. A substrate- or direction-specific protein still needs a
curation choice of which row is the physiological one (HPSE's three rows, HSD17B2's two directions); the form does
not make that choice.

**Under the uniform-method rule.** Tiers 2 and 3 are one method (BRENDA's field), tier 4 is another (UniProt's
sentence, read as a bound), and the default is a third. A comparison of pH sensitivity between two enzymes in
different tiers is method-dependent and the tier belongs on the row. Using the default for everyone would be the
uniform choice and the less physiological one; I do not recommend it, because the difference it would erase is the
one this pass was asked about, but the rule requires the choice to be stated and it is the owner's.

**What it does to the row's open items.** "The learned width's start and bounds" has nothing left to bound if no
width is learned; 0.7 to 2.8 survives as a sanity range for curated separations (nothing solved falls below it).
"Whether the weight is rescaled to 1 at rest" stays open and matters less for the proteins this pass is about,
since on a plateau the factor at rest is already within a few hundredths of 1. "Whether the deviation term is made
live" is untouched. The planted controls of 7 December tested a learned Gaussian pair and say nothing about a
sourced bell.

## 7. What it does to judging the fit of section 6.2 of the 27 December record

**The predictions are not on this machine.** The 27 December record's section 12 names
`data/raw/enzyme_ph_local_2026-12-27_work/human_gem_248_predictions.csv`; that directory does not exist here (a
search of the whole disk for the file name found nothing), as on 27 December. So fit B was **not** re-scored, and
every sentence below about the fit is an argument from the labels, not a measurement of the fit.

**What could be measured: the two baselines, scored against the stated range instead of its midpoint** (run
`run_5n0pbrdrmznmgjdhhybttbkhta`; 253 human UniProt labels with a parsed value, 230 with a mapped compartment; the
label is the first parsed comment per accession, as on 27 December, and the compartment mapping and Human-GEM
version are mine, so the frozen mean scores 0.961 here against that record's 0.993 on its 225 while the constant
reproduces at 1.063). The error to an interval is zero inside it and the distance to the nearer edge outside.

| Predictor | Mean absolute error to the midpoint | to the stated interval | Fall (paired bootstrap 95%) |
|---|---|---|---|
| Constant 7.2 | 1.063 | 0.893 | 0.170 (0.134 to 0.210) |
| Frozen compartment mean | 0.961 | 0.806 | 0.155 (0.119 to 0.193) |
| Constant minus frozen mean | 0.103 (0.003 to 0.204) | 0.087 (-0.009 to 0.184) | |

Read with the label facts of section 4 (90 of 253 labels are ranges; the mean half-width is 0.60 over those and
**0.21 over all 253 labels**, 0.23 on the 230):

1. **Part of every predictor's error on this set is the recording convention.** Each baseline's error falls by
   0.16 to 0.17 when the label is the range the source states, which is more than the 0.13 the fit gained. The
   absolute figures of section 6.2 (0.86, 0.99, 1.06) each include about that much distance measured to a point
   nobody reported as a peak.
2. **The difference between two predictors moves much less than either level.** Between the two baselines it went
   from 0.103 to 0.087, a change of 0.016. So the plateau artefact does **not** by itself show the fit's 0.13 to be
   an artefact; a difference between predictors mostly survives the change of scoring, on the one pair I could
   score. What it does is make the already weak comparison weaker at the margin (the baseline difference's interval
   now includes zero), and the fit's own difference may move either way by an amount I cannot give without the
   predictions. The bound from the labels alone is loose: no predictor's error can move by more than the mean
   half-width, 0.23.
3. **A fit to midpoints is trained toward the middle of plateaus, and that aggravates its known fault.** Section
   6.2 found the fit "pulls the extremes to the middle". A plateau's midpoint is by construction nearer neutral
   than whichever edge matters for an acid or alkaline compartment, and the training labels (5,411 parsed UniProt
   optima, "a script parse of the first optimum in each comment") have ranges parsed the same way. I did not
   measure how many of the 5,411 are ranges; the human share is 34%.
4. **The "side of rest" result of section 6.6 is partly undefined for plateau proteins.** Of the 160 proteins here
   whose label midpoint is 0.5 or more from the frozen mean, 12 have the frozen mean **inside** their stated range,
   so their "side" is a property of the midpoint. That is 8% of the rows that test, too few to change its
   conclusion (the fit does not beat "always above"), and enough to say the denominator should exclude them.
5. **How the fit should be judged, if it is judged again**: against the stated interval where one is stated, with
   the proteins whose range is a parse of two optima or of two substrates removed (section 4.1), and reported
   beside the midpoint score so the two can be compared. And the quantity worth predicting changes with the
   recommendation of section 6: if a protein carries two constants, the target is each edge, not the midpoint, and
   no fit on this machine was trained for that.

This agrees with, and narrows, the 207-paper record's section 3.2: that record said the spread in correct labels is
larger than 0.13; measured here, the part of it that the stated ranges themselves account for is 0.16 to 0.17 in
level and about 0.02 in the one difference I could score.

## 8. Sources, saved copies, refusals, licences met, and what could not be settled

**Read.**

| Source | What was held | Saved copy |
|---|---|---|
| BRENDA Release 2026.1 (March 2026), `all_enzymes.php?ecno=<EC>&table=pH_Range`, 1,216 pages | the public table pages, in full | `data/raw/public_pages/ph_plateau_question_2026-12-28_pages/brenda_ph_range/` (1,216 files, each with its `.json` record); manifest `brenda_range_index.jsonl` in the work directory |
| Dixon HBF. Shapes of curves of pH-dependence of reactions. Biochem J 1973;131(1):149-54. PMID 4722033, PMCID PMC1177448, doi 10.1042/bj1310149 | **abstract only** (PubMed connector; its full-text tool returned no text for this PMCID). A correction exists (Biochem J 131(4):625, PMC1177520), not read | Europe PMC core record, `.../ph_plateau_question_2026-12-28_pages/epmc/`, SHA-256 66868255... |
| Brocklehurst K, Dixon HBF. pH-dependence of the steady-state rate of a two-step enzymic reaction. Biochem J 1976;155(1):61-70. PMID 7241, PMCID PMC1172802, doi 10.1042/bj1550061 | **abstract only** | same directory, SHA-256 2351d50f... |
| The two ledgers, the three records of 27 and 28 December and the earlier passes' scratch tables | as committed at `cdb752c1`, and as left on disk | in the repository and under `data/raw/curated_enzyme_ph_optima_2026-12-28_work/` |

The two papers are cited for the form and its limits, each from its abstract; the widths quoted from Dixon's
abstract are reproduced by the arithmetic of run `run_8c8k5qtqrstypjtqpame8y5fn1`, so that claim also carries a
derivation checked in the record. Nothing was added to `docs/references.bib`. One Consensus search was made to find
the two papers; no Consensus text was read.

**Refusals and failures.** None. BRENDA answered 200 to all 1,216 requests. The PubMed connector's full-text tool
returned an empty text for PMC1177448, which is a source that held nothing and not a refusal; I did not try a second
route to the full text (the abstract carries the two numbers used, and the derivation is checked here), and I say so
rather than report the paper as read. The background fetch was stopped by the machine at its two-hour limit and
finished in the foreground.

**Licence sentences met, recorded and not verified.** On every BRENDA page: "Use of this online version of BRENDA is
free under the CC BY 4.0 license. See terms of use for full details." The PubMed connector's answers carry a notice
asking for attribution to PubMed with DOI links; that is the tool's instruction to its caller and is reported here,
not page text. No other licence text was met.

**Text addressed to an AI assistant.** None on any page (the 1,216 saved pages were also searched by pattern).

**Not on this machine.** The 27 December prediction files (section 7). No graph release was read.

**Could not be settled.**

1. **What level a UniProt "optimum" range means.** Five proteins bear on it (section 5.5) and they disagree by
   width. Tier 4 of section 6 is built to be safe under either reading; it is a bound, not a reading.
2. **Which accession 378 of the 492 human BRENDA rows belong to.** The row does not say; the paper would. Unread.
3. **Whether BRENDA's range and UniProt's comment for a protein are one paper or two**, for any of the 26 proteins
   with both. BRENDA's literature ids were not resolved.
4. **Whether the range rows that state no level (96 human rows with no commentary, 29 with an activity range) are
   half-activity ranges like the ones that do.** Tier 3 assumes the field is one field. Unchecked in any paper.
5. **The fit under interval scoring** (section 7): not computable here.
6. **Which row is the physiological one for a protein with several** (substrates, directions): a curation choice
   this pass did not make.
7. **The 13 pH_Optimum rows the earlier parser skipped** (section 5.7): not examined.

## 9. The weakest point of the recommendation, and the check that would overturn it

**The weakest point is that the recommendation's constants come from range edges whose meaning I inferred and did
not read.** The form itself is textbook and checked against 1,028 same-paper optima; but a bell is only as good as
its two constants, and for all but 19 proteins those would come from an edge with no stated level: BRENDA's
unlabelled rows taken as half-activity points because the labelled ones are, and UniProt's ranges taken as a lower
bound because five proteins showed they are not one thing. Section 4.3 shows how much rides on it: on a plateau,
reading an edge at 50% rather than 90% moves the response to a 0.3 shift from 4% to 23% at the median. Not one
primary pH profile was read by this pass; every number is a curator's sentence about a figure. And the whole
matter reaches about a hundred proteins of 2,863, so a recommendation that changes the form of the weight for every
enzyme is justified by the physiology of the form and by costing nothing, not by coverage.

Two smaller ones. The comparison of section 4.3 uses Human-GEM's compartments and my mapping of them, not sourced
localisation. And the bell is symmetric with unit slopes; the asymmetric measured curves (ARSA, CTSL) and profiles
narrowed by enzyme loss during the assay are outside it.

**The check that would overturn it**: digitise the published pH profiles of a random 20 or so of the proteins in
`configs/curated_enzyme_ph_ranges_draft.csv`, drawn across its `range_kind` classes with the wide UniProt ranges
over-sampled (AASDHPPT, NMRK1, NMNAT2, GPLD1, DDO, PLA2G2D among them), fit the bell and the Gaussian to each, and
compare the fitted constants with the ones the tiers of section 6 would assign. The recommendation falls **if the
tiers' constants miss the fitted ones by more than the default separation would** (then the stated ranges carry no
usable width and every enzyme should take the default), or **if the profiles are not bell-shaped with unit slopes
often enough that a two-constant form misleads** (then the measured curve, as the 8 December pass raised for DAO,
is the thing to carry for those proteins). A cheaper partial check, mechanical and for Opus: that each
`verbatim_sentence` of the draft table is in its saved page, and that my pattern for the stated levels did not
misread a row (I read about sixty rows by eye; 1,460 were parsed).

## 10. Checked on Opus, 28 December 2026 (this session, after the hand-back)

Runs: `run_6tpehdtkz8jndbzbzh1ecm7g5t`, `run_5tq22rjrqpdb3ycgy5ryha5z4t`, `run_fr4twt4xv09sht46pp09h4wwjd`,
`run_gdz7jy46e64kcxzt54trd9hn5h`, `run_8yemk1na5e6qnhz1dkjqw7bnbt`.

**The code quotations are right.** `linear_response_encoder.py:1492` reads
`per_compartment = torch.exp(-(change_in_ph / self.ph_activity_width()[:, None, None]) ** 2)`, the comment at 427
gives `w_pH = exp(-(delta pH / width) ** 2)`, and lines 462-463 hold `DEFAULT_PH_ACTIVITY_WIDTH = 1.5` and
`PH_ACTIVITY_WIDTH_BOUNDS = (0.7, 2.8)`. So the report's premise holds: no protein carries a centre or a width today.

**One claim of the report is wrong: the seed is not untraceable.** The comment at lines 444-451 traces all three
numbers: "a Fable pass of 20 November 2026 read 71 BRENDA pH-range rows over 25 EC numbers and found a median w of
1.47 (interquartile range 1.06 to 1.82), and 0.7 and 2.8 are their tenth and ninetieth percentiles", under ruling S3a
of item 37. What this pass adds is twenty times that evidence and broad agreement with it, not a provenance where
there was none: median 1.60 against 1.47, tenth and ninetieth percentiles 0.97 and 2.70 against 0.7 and 2.8. **The
registered numbers would move a little if they were set from the new measurement**, which is an amendment and the
owner's to rule, not something this landing does.

**The counts reproduce.** The fetch index holds 1,216 distinct addresses, every one HTTP 200, between 19:13:27 and
21:23:02 UTC, with gaps of median 6.0 s and **minimum 6.0 s, so not one request fell under BRENDA's two-second crawl
delay** (the `pH_Optimum` run of the same day had six that did). The last line of `brenda_range_index.jsonl` is
truncated and does not parse, which costs one record of 1,217 and nothing else. From the parsed rows: 5,401 rows,
492 human rows of which 447 parse as a range and **378 (77%) name no accession**, human width median 2.50
(quartiles 1.75 and 3.50), all-organism median 2.70, and **81 of the 2,863 universe accessions** with a stated human
range. The interval scoring of section 7 reproduces on the labels alone: on the 254 human UniProt labels with a
parsed value, the constant 7.2 scores 1.057 to the midpoint and 0.902 to the stated interval, a fall of 0.156
against the report's 0.170 on its 230 with a mapped compartment, and the mean half-width is 0.206 against its 0.21.

**One count does not reproduce.** The report gives 31 rows with "assay" commentary (3 human). Counting "assay"
anywhere in the commentary, as the curation pass's own rule does, gives **38 (6 human)**; counting "assay at" gives
13 (1 human). Neither rule gives 31, so the exact figure is unexplained. It does not touch the finding, which is
that the field is almost free of the assay-pH problem under every rule tried: 0.7% of rows here against four rows in
five on `pH_Optimum`.

**Every quotation in the draft table was checked** (the mechanical step the rule of 8 December 2026 puts on Opus),
and the result is now its `quotation_check` column: 90 UniProt sentences are in the saved stream word for word, and
the 107 BRENDA rows are renderings of table cells whose value, organism, accession, commentary and literature id
each match the parsed rows. **Nothing in this table is unverifiable**, which is not what the same check found for
the 207-paper ledger.

**The defect the pass found in its predecessor is real and recorded** in the curation record by a dated addition of
today: BRENDA's preliminary "B" EC numbers were truncated by that pass's parser, so the `pH_Optimum` pages of
2.3.1.B43 and 2.3.1.B46 were skipped and 13 rows are missing from its counts. The parser is scratch under
`data/raw/`, not repository code, so there is nothing to fix in git; whether any of the 13 names a universe accession
is still unexamined.

**Not checked here**: the physiology of the form, which is the recommendation itself and rests on two abstracts read
on Fable; the Gaussian-equivalent widths solved from stated levels, whose method is the pass's own; and the mapping
of proteins to compartments, which the report already marks as its own and not sourced localisation.
