# Method-comparison studies as borrowed half-widths for decision 9.154: what was found, per quantity (12 December 2026)

Pass P25 of the Fable queue (queue item 15), the second thing `[P 25]` of decision 9.154 owes before the 37g build: "a
Fable pass for method-comparison studies that would supply a half-width where none is stated". Research pass on Fable
5.2 (`claude-fable-5-2`). It proposes options and rules nothing; it edits no decision row, registration, config or code.
The inventory it starts from is `method_comparison_half_widths_2026-12-12_inventory.md` (Opus, the same day). The
progress log is `method_comparison_half_widths_2026-12-12.progress.md`; the pages read are in the pass folder
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P25_pages/`
(`MANIFEST.txt` for the connector results, `reader/` for the pages the shell reader saved, each with address, time and
SHA-256).

**Which graph.** No v5 graph exists. Nothing here is a measurement on a graph: the quantities are the constants and
config rows the inventory read from the code of worktree `fable-queue-1212`, and the counts it took from the v4 exposure
table are history.

**Wording.** "Compound" throughout. Where a source studied a named treatment the source is cited by PMID or DOI and the
compound is described by class.

**How much was read.** Almost every binding and brain-exposure paper below is closed: the abstract was read, not the
full text (section 8 lists the routes tried). A figure quoted from an abstract is marked so. Three full texts were read
(Loryan et al. 2013 and 2022 and, since the check, Metsu et al. 2020; all open access).

**Corrected after the checks (12 December 2026).** The mechanical check (Opus) and the check of substance (Fable) each
filed blocking findings (`method_comparison_half_widths_2026-12-12.mech.md`, `.check.md`); they are applied in place,
and `method_comparison_half_widths_2026-12-12.fix.progress.md` lists each change. What changed in substance: option B's
figure for a grouping by laboratory is the between-laboratory one, not the within-laboratory one (sections 3.1 and 6);
within-laboratory replicate scatter is named as the kind the row excludes (3.1, 3.2); the statement that no figure
exists above 1 percent unbound and the inference built on it are withdrawn (3.1, 4, 6); the one dialysis measurement at
ambient temperature that was at hand is added and reverses the temperature paragraph's sentence on direction (3.1);
method comparisons for the resting potential and for chloride are added and the verdict of 3.9 is reworded; and two
attributions to Loryan et al. 2022 are removed (2, 3.3, 5).

## 1. What a borrowed half-width has to be, from the row's own words

Row 9.154, condition (1): "A half-width only where the source states a spread, or where a sourced method-comparison
study (for protein binding, ultrafiltration against equilibrium dialysis) supplies one. A borrowed half-width bounds
the method's error and not the drug's, and the row says which it is." Condition (3): "For a stated 95% interval the
scale is the half-width divided by 1.96; a stated standard deviation is used as it is; a range of observations (lowest
to highest) is not an interval and is recorded as what it is."

So a study can serve only if three things hold, and each quantity below is read against them:

- **(a) Same quantity.** The study compares measurements of the quantity the graph's value is (the plasma unbound
  fraction, not the brain one; an unbound ratio, not a total one).
- **(b) Same error source.** The offset is "one bounded offset per shared error source". A study that measures how far
  method A sits from method B bounds the offset of values measured by A or B. A value whose method is not recorded (a
  collated or label value) has no known error source for it to bound, and the study then bounds at most a mixture.
- **(c) A usable kind of spread.** A standard deviation or an interval. A statement that 8 of 9 compounds fall within 3-fold is a coverage
  count; "generally within 2-fold" is a description; a correlation coefficient is neither. Turning any of them into a
  standard deviation takes an assumption (a lognormal error, and what share "generally" is), which this record marks
  as inference wherever it is done.

Borrowing a half-width is a design that **adds learned parameters** (one offset per error source). The row already says
so ("they are counted among the run's learned parameters"), and the owner's rule of 9 December 2026 asks that a
session's design that adds them say so and say why; a wider net of borrowed half-widths adds more of them, on weaker
grounds than a stated spread. That is the cost side of every "candidate" verdict below.

## 2. The verdicts, per quantity

"Sourced" means a study meets (a) to (c) for at least some of the values. "Candidates" means studies exist but each
fails one of (a) to (c) or was read only in abstract, so a choice or a full-text reading is owed. "None found" means no
study of the kind was found in the sources tried.

The number in the first column is this record's own subsection of section 3. The inventory numbers its sections
differently from the fourth row on: its 3.2 holds the mouse table (unbound fractions and total Kp,brain), its 3.4 the
therapeutic plasma concentration and half-life, its 3.5 clearance, the fraction excreted and the blood-to-plasma ratio,
its 3.6 the affinities, its 3.7 the membrane constants and permeability ratios, its 3.8 resting pH, its 3.9 the
evidence-model rates and its 3.10 expression; it has no 3.11 or 3.12.

| Quantity (this record's section 3 subsection) | Verdict | The figure or figures | Why it is or is not a half-width under 9.154 |
| --- | --- | --- | --- |
| Unbound fraction in plasma, human (3.1) | **Candidates, one of them already registered** | Between laboratories, equilibrium dialysis: within-company CV under 30 percent, cross-company about 70 percent (Kazmi et al. 2026, registered in item 36). Between methods in one laboratory: dialysis against ultracentrifugation "generally within 2-fold" (Ryu et al. 2019); dialysis, ultrafiltration and ultracentrifugation R2 = 0.95 over 26 molecules (Enlo-Scott et al. 2026). Ultrafiltration against dialysis, single compounds: mean relative bias +43.3 percent, limits of agreement -21 to 108 percent (PMID 39661123). Ultrafiltration against dialysis, a second single compound (full text): ratio with SD over mean 27.2 percent (PMID 32703975). Temperature within ultrafiltration: +14.8 to 26.3 percent and +5.7 to 16.0 percent at 37 against 20 degrees C (PMID 40924145). Temperature within dialysis, the opposite direction: 1.56 percent unbound at 25 against 0.64 percent at 37 degrees C (PMID 32703975, full text) | The Kazmi figures are coefficients of variation, a usable kind, but on twenty compounds all below 1 percent unbound, the hard end, and the within-company figure is replicate scatter, the random kind the row excludes. No multi-compound study gives dialysis against ultrafiltration as a standard deviation or interval in what was read, for any part of the range; the single-compound figures sit on both sides of 1 percent unbound. The graph's values (Lombardo's collation; label sentences) do not record their method, so (b) fails for every one of them |
| Unbound fraction in brain; unbound volume in brain (3.2) | **Candidates** | Homogenate against slice, 56 compounds: slice value predicted from homogenate within 4.5-fold for 95 percent, within 2.2-fold with a pH-partition correction (Fridén et al. 2011, abstract). Within one laboratory, slice method: SD of 3 to 28 percent of the mean over nine compounds (Loryan et al. 2013, Table 6, full text) | The 4.5-fold is a 95 percent error range, a usable kind, but it is not a random method error: it is a bias that depends on each compound's ionisation and cell uptake (the microdialysis-exception case, section 4). The within-laboratory standard deviations are replicate scatter, the random kind the row says one shared parameter cannot represent, so they are listed as what was read and are not a candidate half-width. No between-laboratory study found |
| Kp,uu,brain (3.3) | **Candidates; no between-laboratory figure found in the sources tried** | Homogenate-based unbound brain concentration against microdialysis, 9 compounds, rat: within 3-fold for 8, 4-fold for one (Liu et al. 2009, abstract). Slice-based unbound volume against microdialysis, 15 compounds: within 3-fold for all but one; homogenate "successful in 10 of 15" (Fridén et al. 2007, abstract) | Coverage counts on 9 and 15 compounds, kind (c) not met without an assumption. The collated values are mixed-method and mostly non-human |
| Total Kp,brain, mouse (3.4) | **None found** | A drug-specific residual-blood bias is described, not quantified as a spread (Fridén et al. 2010, bib note) | No method-comparison or inter-laboratory study of total Kp,brain found; no code reads the table |
| Plasma clearance, volume of distribution (3.5) | **Candidate, unread** | Abduljalil et al. 2014: clearance and steady-state volume "from over 200 clinical studies" on 17 compounds; the abstract states "significant interstudy variability" and gives no number | The right kind of study; the full text was not reached, so no figure. What it measures mixes between-study sampling of people with method, so it bounds the study, not the method |
| Half-life; fraction excreted unchanged (3.5) | **None found** | - | No method-comparison study found; both are derived from the same concentration-time data as clearance |
| Blood-to-plasma ratio (3.6) | **None found** | 4 against 37 degrees C "comparable ... for most compounds" (Novak et al. 2021, abstract, no number); a new plate method against literature values R2 = 0.84 over 11 compounds (DOI 10.2174/2949681016666230817150551, abstract) | No standard deviation or interval; no inter-laboratory study |
| Therapeutic plasma concentration (3.7) | **Not a measurement error** | The printed therapeutic range | A range of target concentrations across patients; no method-comparison study bears on it, and row 9.154's own example (a dependence, "not an error bar") covers it |
| Affinities (3.8) | **Sourced, and excluded by the row** | pKi: mean error 0.44, SD 0.54, median 0.34 (Kramer et al. 2012); between-assay IC50 and Ki disagreement (Kalliokoski et al. 2013; Landrum and Riniker 2024) | Already held in `docs/references.bib`; 37g learns the affinities inside clamps, and the row says such a value "takes no offset in addition" |
| Resting ion concentrations, leak conductances, resting potential, calcium conductance (3.9) | **Candidates exist for the resting potential and, without a number, for chloride; criterion (b) fails. None found for the other concentrations and the conductances** | Resting potential, cell-attached against whole-cell in the same neurones: 13 ± 6 mV more hyperpolarized cell-attached (n = 8; Fricker, Verheugen and Miles 1999, abstract); attenuated by about 10 to 20 percent in cell-attached current clamp against whole-cell (Vazetdinova et al. 2022, abstract). Chloride: gramicidin perforated patch against whole-cell, a difference stated without a number (Kyrozis and Reichling 1995, abstract) | The values are a pump-leak model's parameter table (Düsterwald et al. 2018) and "typical rest" figures, not measurements by a named method, so no method-comparison study has an error source to bound. The liquid-junction correction is a known offset for the potential, given as a method (Neher 1992), not as a spread |
| Permeability ratios (3.9) | **None found** | - | Reversal-potential ratios from single papers; no cross-laboratory or cross-method comparison found |
| Resting pH of a compartment (3.10) | **Candidate of the wrong kind** | One single-probe map in one cell line prints a spread per compartment, for example lysosome 4.79 ± 0.17 and intermembrane space 6.95 ± 0.30 (PMID 40956361, abstract) | The spread is the width of a distribution across organelles in one cell line by one probe: a population spread, not a method error, and not the source the code's values come from |
| Expression (3.11) | **Candidates of the wrong scale** | RNA-seq against CAGE on 22 tissues, R above 0.8 (Yu et al. 2015); relative expression reproducible across sites, absolute not (SEQC 2014); 45-laboratory benchmark (Wang et al. 2024) | Correlations over genes, not a per-gene standard deviation; and the registered model already carries per-gene and per-tissue terms for the nuclei-to-bulk difference (`[P 16]`), which is where a platform offset belongs |
| Evidence-model rates (3.12) | **None found; not searched as physiology** | - | Not physiological quantities; the row does not say it reaches them (inventory 3.9) |

**In one sentence.** For no quantity did this pass find a method-comparison study that meets all three conditions for
the values the graph actually holds; the nearest is the plasma unbound fraction, where a registered inter-laboratory
coefficient of variation exists for one method and one end of the range, and where the graph's own values do not record
their method. For dialysis against ultrafiltration no multi-compound standard deviation or interval was read for any
part of the range; the figures that exist are for single compounds, one at about 13 percent unbound and one under 1
percent.

## 3. Each quantity

### 3.1 Unbound fraction in plasma (human)

**What the repository already holds** (amendment item 36 and its 27 October 2026 addition; the bib notes): Kazmi et al.
2026 (PMID 42612543), eleven companies, twenty compounds all under 1 percent unbound, equilibrium dialysis: "good
intralab precision (CV < 30%), and the interlab precision was higher (average CV about 70%)" (quoted in the bib note
from the full text read on 27 October 2026; not re-read here, the PDF not being in this container); the dialysis
device alone moves six of the twenty by "2.1-fold to 3.4-fold". Ryu et al. 2019 (PMID 31419399): dialysis against
ultracentrifugation on 10 highly bound compounds, "generally within 2-fold of each other" (abstract). Wang et al. 2014
(PMID 25116691): two sites of one company, no fold figure. Fagerholm et al. 2021 (PMID 34346291): 2.0-fold median and
185-fold maximum highest-to-lowest laboratory ratio over 117 compounds, cited only with its conflict stated and "not a
conservative bound" (item 36).

**What this pass adds** (all abstracts unless marked):

- **Three methods, many compounds.** Enlo-Scott et al. 2026 (PMID 42309206): "the concordance of the three primary PPB
  methods-equilibrium dialysis (ED), ultrafiltration (UF), and ultracentrifugation (UC)-using an orthogonal approach
  across 26 small molecules"; "strong correlation between methods (R2 = 0.95), with ED data aligning closely with
  literature values (R2 = 0.97)". Dimitrijevic et al. 2023 (PMID 36812744): twelve substances by rapid equilibrium
  dialysis, ultrafiltration and ultracentrifugation; "fu obtained after RED and UF were more consistent with published
  data"; "Compared to RED or UF, UC resulted in a generally higher fu of lipophilic substances". Neither abstract gives
  a standard deviation, an interval or a fold figure for dialysis against ultrafiltration.
- **Ultrafiltration against dialysis, one compound at a time, with numbers.** PMID 39661123 (one cephalosporin, 32
  clinical samples from 28 patients in intensive care, both methods at 37 degrees C): "a mean relative bias of 43.3%
  and wide agreement limits (-21% to 108%)", ultrafiltration reading higher. The same abstract gives the median total
  concentration as 108.6 mg/L and the median unbound concentration by dialysis as 14.5 mg/L, so the compound is at
  about 13 percent unbound in these samples (**inference**: the ratio of the two medians), far above 1 percent; the
  limits imply a standard deviation of the relative difference of about 33 percent (**inference**: (108 + 21) / (2 x
  1.96)). PMID 32703975 (Metsu et al. 2020; one integrase inhibitor, "highly bound to plasma proteins (> 99%)"; open
  access, **full text** read through the PubMed connector by the check and again by the fix pass, 12 December 2026):
  the ratio of the ultrafiltration to the dialysis unbound fraction, on spiked and patient samples over four days, has
  "Accuracy and precision of UF method were 121.5% and 27.2%", precision being the standard deviation of the ratio over
  its mean. The paper defines accuracy as "(mean R_UF/ED_ − 1) × 100" and judges it against "100 + /− 20%"; read
  against that criterion the mean ratio is about 1.2 (**inference**; read by the printed formula it would be 2.2, which
  the paper's own patient figures, 0.44 ± 0.06 percent by dialysis and 0.47 ± 0.22 percent by ultrafiltration, do not
  support). Its abstract: "Ultrafiltration results greatly depended on analytical conditions".
- **Temperature, the row's own example.** PMID 40924145 (two anticonvulsants, ultrafiltration): ultrafiltration at 37 against 20 degrees C
  "significantly increased (p < 0.05) the measured unbound fractions" of both, by "14.8-26.3%" for the hydantoin and
  "5.7-16.0%" for the carboxylic acid. Against that, Ryu et al. 2018 (PMID 30362129) on "a large set of
  structurally diverse compounds": "the measured binding values at 4 °C are equivalent, on average, to those at
  physiological temperature (37 °C)", with one exception named. The two do not contradict: the second is an average over
  compounds and the first two single compounds, and neither abstract gives the spread around the average.
- **Temperature within dialysis, the one measurement of the row's own example that was read.** Metsu et al. 2020 (PMID
  32703975, full text), Table 1, five replicates per condition: equilibrium dialysis gave a mean unbound fraction of
  1.56 percent at 25 degrees C (CV 4.96 percent) against 0.64 percent at 37 degrees C (CV 6.61 percent), 2.4-fold
  **higher** at ambient temperature (the ratio is computed here); "Temperature variations yielded statistically
  different free fraction (fu) results for both ED (m = 1.56% IQR[1.48;1.57] and m = 0.64% IQR[0.61;0.65], for ED at 25
  and 37 °C, respectively; p = 0.036) and UF (m = 0.88% IQR[0.77;0.91] and m = 0.61% IQR[0.55;0.75] as well as for UF
  at 25 and 37 °C, respectively; p = 0.002)". The authors' explanation is specific to the compound (it chelates
  calcium, and ionised calcium was higher at 25 degrees C). So for this compound both methods read higher at ambient
  temperature, where the two anticonvulsants read higher at 37 degrees C by ultrafiltration: the sign of the
  temperature effect differs between compounds.
- **Two laboratories, one harmonised ultrafiltration protocol.** PMID 41803066 (one penicillin): ">90% of samples
  differing by <±25.0%".
- **Older comparisons**, qualitative in the abstract: Barré et al. 1985 (DOI 10.1093/clinchem/31.1.60; one carboxylic
  acid anticonvulsant: ultracentrifugation "differed from those by equilibrium dialysis and ultrafiltration, which
  agreed reasonably well with each other"); Kurz et al. 1977 (bovine plasma, four methods: "reproducibility differs only
  slightly"); Waters et al. 2008 (PMID 18300299; rapid against standard equilibrium dialysis, 18 compounds, "robust and
  accurate"); Wang and Williams 2012 (DOI 10.1016/j.jpba.2012.11.018; ultrafiltration against rapid dialysis and
  literature, 27 compounds, "concordant results").

**Reading against section 1.**

- (a) holds for all of them.
- (c): only the Kazmi coefficients of variation, the one Bland-Altman pair and the Metsu ratio's standard deviation
  over mean are a usable kind. On the logarithm of the unbound fraction, which is the scale the row sets, a coefficient
  of variation of 30 percent is a standard deviation of 0.29 in natural-log units and 70 percent is 0.63
  (**inference**: this assumes the error is lognormal; sigma = sqrt(ln(1 + CV^2))). "Generally within 2-fold" would be
  0.35 only if "generally" meant 95 percent, which the abstract does not say.
- **Which of the two Kazmi figures is the row's kind.** Row 9.154 fits the offset to "a bias shared by everything one
  method or one laboratory measured" and says of random error that it is one "which one shared parameter cannot
  represent". The within-company coefficient of variation ("CV < 30%", so at most 0.29) is scatter between repeat
  determinations inside one laboratory: the random kind, which belongs to no offset under the row. The spread of a bias
  shared by everything one laboratory measured is the between-laboratory component, which is the cross-company figure
  less the within-company scatter: between about 0.56 and 0.63 in natural-log units (**inference**, the check's and
  adopted here: sqrt(0.63^2 - 0.29^2) = 0.56 if the two add in variance on the log scale and the within-company figure
  is at its ceiling, 0.63 if the within-company scatter is negligible). Neither is a figure the source states.
- (b) is where it fails for the values the graph holds. The 125 Lombardo values (v4 count, history) were "collected from
  other available sources" (Lombardo et al. 2018, abstract) with no method column in the transcription; the 123 label
  rows are sentences that rarely name a method. So no value can be assigned to dialysis in a named laboratory. A borrowed
  half-width would then be one for a collated value of unknown method, which is the quantity Fagerholm et al. 2021
  measured and the registration declines to use as a bound, and for which the Kazmi cross-company figure is the
  unconflicted stand-in from the hard end of the range.
- The row's own example of a systematic error (a dialysis run "at ambient temperature") has one measurement in what
  was read, Metsu et al. 2020: dialysis at 25 degrees C read 2.4-fold higher than at 37 degrees C for one compound
  under 1 percent unbound. The two-anticonvulsant study is of ultrafiltration, not dialysis, and goes the other way
  (higher at 37 degrees C), and Ryu et al. 2018 finds no difference on average between 4 and 37 degrees C. So the
  direction of a temperature error differs between compounds and methods, and no source read gives a temperature
  factor, or even a sign, that could be applied across compounds. This bears on ruling C9's unconfirmed "at ambient
  temperature" reading, which row 9.154 cites: if the reading is confirmed, the sign of the error it implies for that
  compound cannot be assumed from these studies.

**Verdict: candidates, none meeting all three conditions.** For a bias shared by one laboratory's dialysis values, a
standard deviation of the natural log of the unbound fraction of about 0.56 to 0.63, inferred from Kazmi's coefficients
of variation on compounds under 1 percent unbound; the within-laboratory figure (at most 0.29) is replicate scatter and
is not a half-width under the row. For dialysis against ultrafiltration, no multi-compound standard deviation or
interval was read for any part of the range; two single-compound figures of a usable kind exist, one at about 13
percent unbound (bias +43.3 percent, limits of agreement -21 to 108 percent) and one under 1 percent (standard
deviation over mean of the ratio 27.2 percent), and one compound's figure cannot be lent to another.

### 3.2 Unbound fraction in brain and unbound volume of distribution in brain

These enter the graph's Kp,uu,brain only through sources that computed it; the one table that prints them directly
(`configs/kalvass2007_table2.csv`, mouse) is read by no code and already carries a stated plus-minus on 67 of 68 rows.

- **Homogenate against slice.** Fridén et al. 2011 (PMID 21149540, abstract; in the bib as `friden2011phpartition`):
  "This study of 56 compounds compares the fraction of unbound drug in brain (f(u,brain)), determined using the brain
  homogenate method, with the unbound volume of distribution in brain (V(u,brain)), determined using the brain slice
  method. Discrepancies were frequent and were primarily related to drug pH partitioning"; the pH-partition model
  "allowed prediction of V(u,brain) from f(u,brain) within a 2.2-fold error range for 95% of the drugs compared with a
  4.5-fold error range using the brain homogenate f(u,brain) method alone"; "The greatest discrepancies between the
  methods occurred with compounds that are actively transported into brain cells".
- **Within one laboratory.** Loryan et al. 2013 (PMID 23336814, PMC3602653, full text), Table 6: the slice method's
  unbound volume for nine compounds in rat and in mouse, "Data are reported as means (standard deviations)". The
  standard deviation is 3 to 28 percent of the mean in rat and 6 to 22 percent in mouse (**computed here** from the
  printed pairs, for example 46.6 (1.8) and 777 (217)). The number of replicates per value is not printed beside the
  table; the protocol says "A series of three experiments is enough to obtain consistent results for one cassette".
  These are scatter between replicate determinations in one laboratory: random error, the kind row 9.154 says "one
  shared parameter cannot represent". They are recorded as what the full text holds and are not a candidate half-width.
- **A substitute matrix against dialysis.** Longhi et al. 2011 (DOI 10.1124/dmd.110.036095, abstract): 65 compounds,
  "r(2) > 0.93".
- **Between laboratories: nothing found.** The registration already says "there is no published between-laboratory
  figure for the unbound brain fraction or for Kp,uu,brain itself" (item 36); this pass found none either.

**Reading.** The 4.5-fold and 2.2-fold figures are 95 percent error ranges, the kind condition (3) can scale (0.77 and
0.40 in natural-log units, half-width over 1.96). But the paper's own finding is that the discrepancy is not noise: it
follows the compound's acid dissociation constant and its uptake into cells. An offset "per shared error source" that
moves every homogenate value together by one amount does not describe an error that is large for bases trapped in
acidic compartments and near nothing for neutral compounds. **Verdict: candidates; the systematic part is
compound-dependent and is better carried by the method recorded on each row (section 4) than by one offset.**

### 3.3 Kp,uu,brain

- **Homogenate route against microdialysis.** Liu et al. 2009 (PMID 19116265, abstract; `liu2009unbound`), nine
  compounds in rat: "For eight of the nine compounds, the C(ub)s were within 3-fold of their C(m)", and the ninth, a barbiturate,
  had a microdialysis concentration 4-fold its homogenate-based one (the same sentence); the authors' frame is "within 3-fold of error in drug discovery and development settings".
- **Slice and homogenate routes against microdialysis.** Fridén et al. 2007 (PMID 17591680, abstract), 15 compounds:
  "The slice method results were within a 3-fold range of the in vivo results for all but one compound"; "Although
  successful in 10 of 15 cases, the brain homogenate binding method failed to estimate the V(u,brain) of drugs that
  reside predominantly in the interstitial space or compounds that are accumulated intracellularly."
- **What an industry survey says, and what it does not.** Loryan et al. 2022 (PMID 35411506, PMC9246790, full text), a
  survey of companies: "Only 4 out of 14 responders performed validation of K_p,uu,brain_ via cerebral microdialysis";
  "several companies have outlined that a better understanding of where the variability comes from in the assessment of
  K_p,uu,brain_ is a key question needing further attention"; "In general, a compound with K_p,uu,brain_ > 0.3—0.5 is
  accounted as brain penetrant considering experimental variability". The second sentence opens "In this context" and
  follows directly on "Some companies (21%) developed acceptance criteria regarding inter-individual variability in
  K_p,uu,brain_ determined across three rats": it is about variability between animals inside one company's
  assessment. It does not speak of laboratories or methods and does not say that no between-laboratory figure exists.
  The third sentence cites the survey's reference 42 for "experimental variability"; that reference was not followed
  and is a source to try (section 9).
- **Design-dependence inside one laboratory.** Noh et al. 2020 (DOI 10.1124/dmd.120.000242, abstract), nine compounds
  in rat: "The Kp,uu,brain values of those compounds increased up to 2.86-fold from 4 to 24 hours" of infusion.
- **History, the repository's own figure.** The bib note of `hammarlundudenaes2008rateextent` cites a "measured
  2.96-fold within-species spread" from the assay-comparability pass of 26 October 2026. That pass's record is not in
  the repository (only the bib notes cite it), it was taken on the collated tables behind the v4 build, and it is a
  spread across collated values, not a method comparison; it is history and is not used here.
- **Not used.** The one paper found on exactly this question is the Fagerholm 2022 preprint, excluded by decision 9.100.

**Reading.** (a) holds in part: Liu compares unbound brain concentrations and Fridén 2007 the unbound volume, each one
factor of Kp,uu,brain. (c) fails: eight of nine within 3-fold is a coverage count on nine compounds; reading it as a
standard deviation needs a lognormal assumption and the result (about 0.7 in natural-log units if 8 of 9 is taken as
89 percent coverage) would rest on one compound's position. (b) fails for the collated values: the committed table
mixes species (other animal 130, human 15, non-human primate 10) and methods, and decision 9.123 found that some of its
values are not brain-to-plasma ratios at all. **Verdict: a range of candidates, none meeting the conditions; no
between-laboratory figure was found in the sources tried.**

### 3.4 Total Kp,brain (mouse)

No method-comparison or inter-laboratory study of the total brain-to-plasma ratio was found. The one systematic error
described is the correction for compound in residual blood (Fridén et al. 2010, PMID 19756019, bib note), which the
paper treats as a compound-specific correction and not as a spread, and which matters most for compounds confined to
the vascular space. **Verdict: none found.** No code reads the table.

### 3.5 Clearance, volume of distribution, half-life, fraction excreted unchanged

- Abduljalil et al. 2014 (PMID 24989891, abstract): "analysis of published systemic clearance (CL) and volume of
  distribution at steady state (Vss) values taken from over 200 clinical studies. These parameters were obtained for
  17 different drugs after intravenous administration"; "data being subject to significant interstudy variability";
  "in some cases the twofold criteria method is an unreasonable expectation when the observed data are obtained from
  studies with small sample size". The abstract prints no coefficient of variation; the full text was not reached.
- Lombardo et al. 2018 (DOI 10.1124/dmd.118.082966, abstract): one value per compound "obtained or derived from
  original references"; nothing in the abstract on the spread between studies.
- For the in vitro counterpart only (not the quantity the table holds): Bowman and Benet 2019 (PMID 31152241), on
  hepatocyte intrinsic clearance between laboratories; found, not read, since it is not a measure of plasma clearance.
- Half-life and the fraction excreted unchanged: no study found. Both are computed from the same plasma and urine
  concentration-time data as clearance.

**Reading.** What varies between two clinical studies of one compound's clearance is mostly who was studied and how
many, which is sampling of people, the kind of error row 9.154 calls random and "which one shared parameter cannot
represent"; the method share (assay, sampling schedule, non-compartmental against compartmental analysis) is not
separated in the abstract. **Verdict: one candidate, unread, for clearance and volume; none found for half-life and
the fraction excreted.**

### 3.6 Blood-to-plasma ratio

Novak et al. 2021 (PMID 33625733, abstract): "a 4°C Rb method provides comparable Rb values to the 37°C method for most
compounds", with an underestimate "in some rare cases" of high affinity to a red-cell component. Zhang et al. 2023 (DOI
10.2174/2949681016666230817150551, abstract): R2 = 0.84 against literature values for 11 compounds, 0.72 against a
radiometric method for 10. Uchimura et al. 2010 (PMID 20549836, abstract) gives the size of the quantity, not its error:
"The R(b) of 96 compounds in humans ranged from 0.52 to 2.00, with an average of 0.89". **Verdict: none found.** The
narrow range of the quantity itself (a factor of four across 96 compounds) bounds how far a wrong value can sit, which is
a statement about the quantity, not a half-width.

### 3.7 Therapeutic plasma concentration

The printed range is a range of concentrations at which patients are treated. No method-comparison study bears on it;
inter-laboratory assay studies exist for single compounds (two turned up in the blood-to-plasma search and were not
read) and they bound the assay of a sample, not the range. **Verdict: not a measurement error; nothing to borrow.**

### 3.8 Affinities (excluded by the row)

Held already: Kramer et al. 2012 (PMID 22643060), "a mean error of 0.44 pK(i) units, a standard deviation of 0.54 pK(i)
units, and a median error of 0.34 pK(i) units"; Kalliokoski et al. 2013 (PMID 23613770, abstract re-read here): "The
standard deviation of IC50 data is only 25% larger than the standard deviation of Ki data", "a Ki- IC50 conversion
factor of 2"; Landrum and Riniker 2024 (PMID 38394344, abstract read here): under minimal curation "almost 65% of the
points differ by more than 0.3 log units, 27% differ by more than one log unit", under maximal curation "48% of the
points differ by more than 0.3 log units, 13% by more than one log unit", and "similar amounts of noise when combining
data from different literature K_i_ assays". This is the one quantity with a sourced standard deviation of the right
kind, and it is the one the row leaves out, since 37g learns the affinities inside their published ranges. It is listed
so that the two can be read together; nothing is proposed for it.

### 3.9 Membrane constants

The six sodium, potassium and chloride concentrations, the three leak conductances and the resting potential come from
one pump-leak model's parameter table (Düsterwald et al. 2018, as the inventory records), and the calcium values from a
review's "typical rest". A method-comparison study bounds the error of a method; these values have no recorded method.
The searches made (liquid-junction and patch-configuration errors in the resting potential; chloride by perforated
patch, optical sensors and ion-selective electrodes) returned method chapters (Neher 1992, DOI
10.1016/0076-6879(92)07008-c; Barry and Lynch 1991), sensor papers, and method comparisons that the first version of
this record did not report:

- **Resting potential, cell-attached against whole-cell, with a mean and a spread.** Fricker, Verheugen and Miles 1999
  (PMID 10358119, PMC2269376, DOI 10.1111/j.1469-7793.1999.0791s.x; abstract, read through the PubMed connector by the
  check and again by the fix pass; not in the pass's own searches): "Membrane potential values determined from K+
  current reversal were 13 +/- 6 mV more hyperpolarized than those measured in whole-cell recordings from the same
  neurones (n = 8), probably due to a Donnan equilibrium potential between pipette and cytoplasm". The abstract names
  its plus-minus as a standard deviation where it first uses one ("mean +/- s.d.; n = 17"). This is a usable kind under
  (c), on eight neurones of rat hippocampal slices.
- **Resting potential, cell-attached current clamp against whole-cell.** Vazetdinova et al. 2022 (DOI
  10.3389/fnmol.2022.979479; abstract, in saved search `consensus_08`; the full text is open and was not read):
  "Resting membrane potential values and slow voltage shifts showed variability and were typically attenuated during
  CA/CC recordings by ~10-20% relative to WC values". A description, not a standard deviation, in the abstract.
- **Chloride, gramicidin perforated patch against whole-cell.** Kyrozis and Reichling 1995 (DOI
  10.1016/0165-0270(94)00116-x; abstract, in saved search `consensus_13`): with gramicidin the driving force of
  chloride currents "remained stable at values that differed significantly from values that would be expected if
  [Cl-]i were biased towards pipette [Cl-]". A method difference stated without a number in the abstract.

The liquid-junction potential and the Donnan potential between pipette and cytoplasm are the textbook cases of an
offset shared by everything one configuration measured, which is the shape row 9.154 describes and which CLAUDE.md's
uniform-method rule already names as a common monotone transform. But the value the code holds is a reported resting
potential from a model paper's parameter table, not a recording with a known configuration and pipette solution, so
none of these studies has an error source to bound: criterion (b) fails, and that ground stands by itself. **Verdict:
candidates exist for the resting potential (one with a mean and a standard deviation) and, without a number, for
chloride; criterion (b) fails for the values the code holds. None found for the other concentrations, the conductances
and the permeability ratios.**

### 3.10 Resting pH

No study comparing methods (dyes, targeted fluorescent proteins, NMR, electrodes) with a spread was found; the hits are
single-method papers and reviews (Freeman, Grinstein and Orlowski 2022, DOI 10.1152/physrev.00009.2022, found, not
read). One 2025 single-probe map in one cell line prints a spread per compartment (PMID 40956361, abstract: "the pH of
the mitochondrial intermembrane space (mito-IMS) as 6.95±0.30", "a single, narrow Gaussian distribution centered at
4.79±0.17" for the lysosome). That is the width of a distribution over organelles, by one probe, in one cell line: a
population spread. It is also not the source of the code's values (BioNumbers entry 115761). **Verdict: none found as a
method error; one candidate of another kind**, which would be a stated spread of a different source's value if that
source were adopted, a curation choice and not a borrowed half-width.

### 3.11 Expression

Yu et al. 2015 (PMID 26117540, abstract): RNA-seq (the Human Protein Atlas) against CAGE (FANTOM5), "Overall gene
expression correlation was high between the 22 corresponding tissues analyzed (R > 0.8)"; "up to 75% showed consensus of
7-fold enrichment in the same tissue in both methods". SEQC 2014 (PMID 25150838, abstract): "measurements of relative
expression are accurate and reproducible across sites and platforms if specific filters are used. In contrast, RNA-seq
and microarrays do not provide accurate absolute measurements, and gene-specific biases are observed for all examined
platforms". Danielsson et al. 2015 (PMID 25829468, abstract): samples "cluster by tissue rather than laboratory of
origin given simple preprocessing transformations". Wang et al. 2024 (DOI 10.1038/s41467-024-50420-y, abstract): 45
laboratories, "greater inter-laboratory variations in detecting subtle differential expressions".

**Reading.** These are correlations over thousands of genes, not a per-gene standard deviation, and SEQC's finding is
that the bias is gene-specific, which one offset per source cannot carry. The registered model already has the place
for the platform difference that matters here: the per-gene nuclei-to-bulk terms and per-tissue constants of `[P 16]`.
**Verdict: candidates of the wrong scale; none that gives a half-width for a cell-class weight.**

### 3.12 Evidence-model rates

Not physiological quantities, and the row does not say it reaches them. Not searched. Each already carries the range its
own source prints (inventory 3.9), which condition (3) records as a range of observations.

## 4. The uniform-method rule, applied

CLAUDE.md: where a quantity enters a comparison between populations, "the method is uniform across them, or the
difference is recorded as method-dependent and not read as physiology"; this holds "where the method's bias is plausibly
a common monotone transform across the populations compared"; where it is not, "each population takes its best evidence,
the method is recorded on its row, and cross-method comparisons are marked method-dependent."

- **Plasma unbound fraction.** Whether the bias of ultrafiltration against dialysis is a common monotone transform
  across compounds is not settled by what was read. For it: correlations of 0.95 over 26 molecules. Against it: the
  device effect inside dialysis alone is "minor" for 14 of 20 compounds and 2.1 to 3.4-fold for six (Kazmi et al. 2026),
  a +43 percent bias for one compound at about 13 percent unbound, a temperature effect that differs in size between
  two compounds in one study, and one that differs in sign between that study and the dialysis measurement of Metsu et
  al. 2020. That reads as compound-dependent wherever a figure was read, below 1 percent unbound (the device effect,
  the integrase inhibitor) and above it (the cephalosporin). **Inference**: on what was read the rule's second branch
  fits better than its first, and nothing read supports the first branch for any part of the range. The first version
  of this record inferred that the first branch "may hold above" 1 percent unbound; that inference is withdrawn (12
  December 2026, after the check): it had no support in what was read, and the one figure read above the line is
  evidence against it.
- **Brain binding and Kp,uu,brain.** The homogenate-against-slice bias depends on each compound's ionisation and cell
  uptake (Fridén et al. 2011), and the homogenate route fails for compounds confined to interstitial fluid or
  accumulated in cells (Fridén et al. 2007). That is the microdialysis-exception case in the rule's own terms: the bias
  depends on the compound's handling, so each compound takes its best evidence, the method is recorded on its row, and
  comparisons across methods are marked method-dependent. One offset per method would misdescribe it.
- **What this does to 9.154.** A borrowed half-width assumes the method's error is one number that can be lent to every
  value the method produced. Where the uniform-method rule's second branch applies, that assumption is the thing the
  rule says is false. So for brain binding and Kp,uu,brain the two rules point the same way: record the method, do not
  lend a spread. For the plasma unbound fraction they could be reconciled only by first recording a method per value,
  which the collated sources do not allow.
- **Closest to physiology.** Nothing above trades physiology for a numerical convenience. Leaving a value fixed where no
  spread is sourced is 37g's own ground, with the owner's reason recorded ("leaving it unbounded leaves the amount of
  error it absorbs unbounded").

## 5. What is measured, what is inferred, what no source read settles

**Measured, and read in full text or already registered from a full text.** The within-company and cross-company
coefficients of variation of the plasma unbound fraction by equilibrium dialysis for twenty compounds under 1 percent
unbound (Kazmi et al. 2026; registered). The slice method's within-laboratory standard deviations for nine compounds
(Loryan et al. 2013), which are replicate scatter. That companies name where the variability between animals in a
Kp,uu,brain assessment comes from as an open question (Loryan et al. 2022; a statement about animals within one
assessment, not about laboratories or methods). For one compound under 1 percent unbound, dialysis at 25 against 37
degrees C (1.56 against 0.64 percent unbound) and the ultrafiltration-to-dialysis ratio's standard deviation over mean
of 27.2 percent (Metsu et al. 2020).

**Measured, read in abstract only.** Homogenate against slice, 4.5-fold and 2.2-fold for 95 percent of 56 compounds.
Homogenate and slice routes against microdialysis, within 3-fold for 8 of 9 and 14 of 15. Dialysis against
ultracentrifugation "generally within 2-fold" on 10 compounds. Three methods, R2 = 0.95 on 26 molecules. The
single-compound ultrafiltration biases other than Metsu's, among them the one at about 13 percent unbound. The pKi and
IC50 disagreement figures. The resting potential cell-attached against whole-cell, 13 ± 6 mV (n = 8) and about 10 to
20 percent.

**Inferred here.** Every conversion to a standard deviation on a log scale (lognormal error assumed). The
between-laboratory component of about 0.56 to 0.63 (variances assumed to add). The 13 percent unbound of the
cephalosporin study (a ratio of medians) and the 33 percent standard deviation behind its limits of agreement. That the
homogenate-slice discrepancy is not an offset shared across compounds (from the abstract's own account of its cause).
That the collated plasma values cannot be assigned to an error source (from the inventory's finding that the
transcriptions carry no method column; the original compilation's reference column was not opened). That between-study
variation in clearance is mostly sampling of people.

**Not settled by any source read.** A spread for dialysis against ultrafiltration across many compounds, for any part of
the range. Any between-laboratory figure for the plasma unbound fraction above 1 percent unbound. The sign of a
temperature error in dialysis for any compound but the one measured. Any between-laboratory figure for the brain unbound
fraction, for Kp,uu,brain or for total Kp,brain. The size of interstudy variation in clearance (the paper exists; its
numbers were not reached). Any method error for the blood-to-plasma ratio, half-life, fraction excreted, compartment pH,
or the membrane constants other than the resting potential and chloride; and for those two, any study that bounds the
values the code holds, whose method is not recorded.

## 6. Options for the owner (nothing here is ruled)

**Option A: no borrowed half-widths in the 37g build.** Only the values whose own source states a spread take an offset
(71 in the inventory, 4 of them in tables the code reads, each still owing the kind of its plus-minus). Every other
value stays fixed, as condition (1) already says for a value "whose source states no spread". This adds the fewest
learned parameters and needs no further reading. Its cost: the row's clause "or where a sourced method-comparison study
... supplies one" would have no instance at build time.

**Option B: one borrowed half-width, for the plasma unbound fraction only, from the registered Kazmi figure.** A soft
bound on the log of the unbound fraction with standard deviation 0.63 (cross-company) for collated values. If `[R 9]`
groups by laboratory the figure is still the larger one, about 0.56 to 0.63 (the between-laboratory component, section
3.1), and not the within-company 0.29: the within-company figure is replicate scatter, the random error the row says
one shared parameter cannot represent, and it belongs to no offset. The cross-company 0.63 itself includes that
scatter, so it overstates the shared part by an amount the source does not separate. The bound would be marked as the
method's error and not the compound's, as an inference from a coefficient of variation, and as taken from twenty
compounds under 1 percent unbound and lent to compounds above it. No between-laboratory figure was read above 1
percent; the single-compound method comparisons read on both sides of the line (section 3.1) show errors that are
compound-specific in size and, for temperature, in sign, which weakens the case for one lent figure. Under `[R 9]` as
it stands unruled, "one source" for a collated value of
unknown method has no definition, so this option cannot be built until `[R 9]` says how such values group; one offset
for the whole collation would be a single learned parameter moving 125 values together, which is a strong claim about a
collation.

**Option C: obtain the closed full texts first, then decide.** The ones that could change a verdict: Enlo-Scott et al.
2026 and Dimitrijevic et al. 2023 (a per-compound table of three methods, from which a dialysis-against-ultrafiltration
standard deviation could be computed, and which reach above 1 percent unbound); Abduljalil et al. 2014 (the interstudy
figures for clearance and volume); Fridén et al. 2011 and 2007 and Liu et al. 2009 (per-compound tables). All are behind
ScienceDirect, which refused the reader; the owner's PDFs, or a library request, are the route.

**Option D: for brain binding and Kp,uu,brain, record the method on each row and lend no spread**, which is what the
uniform-method rule's second branch already asks, and leave those values fixed under 9.154. This is compatible with A,
B or C for the plasma term.

**This pass's leaning, as a proposal only:** A now, with D, and C for the plasma unbound fraction if the owner wants the
row's own example (dialysis against ultrafiltration) to have a sourced instance. The reason: the only quantity with a
standard deviation of the right kind from more than one independent source is the affinity, which the row excludes;
everywhere else a borrowed half-width would rest on an abstract, on a lognormal assumption, or on lending a figure from
one end of the range to the other.

## 7. Works relied on (for the Opus licence and bibliography steps)

"Held" means already in `docs/references.bib`. "Copy read" is what this pass read on 12 December 2026.

| Work | Identifier | Copy read | Held |
| --- | --- | --- | --- |
| Kazmi et al. 2026, Drug Metab Dispos | PMID 42612543; DOI 10.1016/j.dmd.2026.100358 | bib note and item 36 only (full text read 27 October 2026 by an earlier pass) | yes |
| Ryu et al. 2019, J Pharm Sci | PMID 31419399; DOI 10.1016/j.xphs.2019.08.004 | bib note; Consensus abstract | yes |
| Wang et al. 2014, J Pharm Sci | PMID 25116691 | bib note | yes |
| Fagerholm et al. 2021, Xenobiotica | PMID 34346291 | bib note (cited with its conflict) | yes |
| Enlo-Scott et al. 2026, J Pharm Sci | PMID 42309206; DOI 10.1016/j.xphs.2026.104367 | abstract (Consensus; Europe PMC) | no |
| Dimitrijevic et al. 2023, Biochem Biophys Res Commun | PMID 36812744; DOI 10.1016/j.bbrc.2023.02.021 | abstract | no |
| Gijsen et al. 2024/2025, Ther Drug Monit | PMID 39661123; DOI 10.1097/ftd.0000000000001294 | abstract | no |
| Temme et al. 2025, Eur J Clin Pharmacol | PMID 40924145; DOI 10.1007/s00228-025-03918-3 | abstract | yes (`temme2025influence`) |
| Metsu et al. 2020, Sci Rep | PMID 32703975; PMC7378073; DOI 10.1038/s41598-020-69102-y | abstract (Consensus) by the pass; full text (PubMed connector) by the check and the fix pass, excerpts saved in `P25_check_pages/` and `P25_fix_pages/` beside the pass folder | no |
| Van herteryck et al. 2026, Ther Drug Monit | PMID 41803066; DOI 10.1097/ftd.0000000000001449 | abstract | no |
| Ryu et al. 2018, Biopharm Drug Dispos | PMID 30362129; DOI 10.1002/bdd.2160 | abstract | yes (`ryu2018impact`) |
| Waters et al. 2008, J Pharm Sci | PMID 18300299; DOI 10.1002/jps.21317 | abstract | no |
| Barré et al. 1985, Clin Chem | DOI 10.1093/clinchem/31.1.60 | abstract (Consensus) | no |
| Kurz et al. 1977, Arzneimittelforschung | no DOI in the record read | abstract (Consensus) | no |
| Wang and Williams 2012, J Pharm Biomed Anal | DOI 10.1016/j.jpba.2012.11.018 | abstract (Consensus) | no |
| Fridén et al. 2011, Drug Metab Dispos | PMID 21149540; DOI 10.1124/dmd.110.035998 | abstract | yes (`friden2011phpartition`) |
| Fridén et al. 2007, Drug Metab Dispos | PMID 17591680; DOI 10.1124/dmd.107.015222 | abstract | no (its DOI is not in the file) |
| Liu et al. 2009, Drug Metab Dispos | PMID 19116265; DOI 10.1124/dmd.108.024125 | abstract | yes (`liu2009unbound`) |
| Loryan et al. 2013, Fluids Barriers CNS | PMID 23336814; PMC3602653; DOI 10.1186/2045-8118-10-6 | full text (PubMed connector; Europe PMC XML saved, SHA-256 85e649577f1fa82477cf93402c7a5836338fed3e3aa887fa7cc7eefe504df44f) | no |
| Loryan et al. 2022, Pharm Res | PMID 35411506; PMC9246790; DOI 10.1007/s11095-022-03246-6 | full text (PubMed connector, saved) | yes (`loryan2022kpuu`) |
| Longhi et al. 2011, Drug Metab Dispos | PMID 21071520; DOI 10.1124/dmd.110.036095 | abstract (Consensus) | yes (`longhi2011transil`) |
| Noh et al. 2020, Drug Metab Dispos | DOI 10.1124/dmd.120.000242 | abstract (Consensus) | no |
| Fridén et al. 2010, J Cereb Blood Flow Metab | PMID 19756019 | bib note | yes |
| Abduljalil et al. 2014, Drug Metab Dispos | PMID 24989891; DOI 10.1124/dmd.114.058099 | abstract | no |
| Lombardo et al. 2018, Drug Metab Dispos | DOI 10.1124/dmd.118.082966 | abstract (Consensus) | yes (`lombardo2018trend`) |
| Novak et al. 2021, Biopharm Drug Dispos | PMID 33625733; DOI 10.1002/bdd.2265 | abstract | no |
| Zhang et al. 2023, Drug Metab Bioanal Lett | DOI 10.2174/2949681016666230817150551 | abstract (Consensus) | no |
| Uchimura et al. 2010, Biopharm Drug Dispos | PMID 20549836; DOI 10.1002/bdd.711 | abstract | yes (`uchimura2010prediction`) |
| Kramer et al. 2012, J Med Chem | PMID 22643060 | bib note; abstract | yes |
| Kalliokoski et al. 2013, PLoS One | PMID 23613770; PMC3628986 | abstract | yes |
| Landrum and Riniker 2024, J Chem Inf Model | PMID 38394344; PMC10934815; DOI 10.1021/acs.jcim.4c00049 | abstract (PubMed connector) | yes |
| Li et al. 2025, Sci China Life Sci | PMID 40956361; DOI 10.1007/s11427-025-2971-5 | abstract | no |
| Yu et al. 2015, Nucleic Acids Res | PMID 26117540; PMC4538815; DOI 10.1093/nar/gkv608 | abstract | no |
| SEQC/MAQC-III Consortium 2014, Nat Biotechnol | PMID 25150838; PMC4321899; DOI 10.1038/nbt.2957 | abstract | no |
| Danielsson et al. 2015, Brief Bioinform | PMID 25829468; PMC4652619; DOI 10.1093/bib/bbv017 | abstract | no |
| Wang et al. 2024, Nat Commun | DOI 10.1038/s41467-024-50420-y | abstract (Consensus) | no |
| Fricker, Verheugen and Miles 1999, J Physiol | PMID 10358119; PMC2269376; DOI 10.1111/j.1469-7793.1999.0791s.x | abstract (PubMed connector, by the check and the fix pass) | no |
| Vazetdinova et al. 2022, Front Mol Neurosci | DOI 10.3389/fnmol.2022.979479 | abstract (Consensus, saved search 8) | no |
| Kyrozis and Reichling 1995, J Neurosci Methods | DOI 10.1016/0165-0270(94)00116-x | abstract (Consensus, saved search 13) | no |
| Neher 1992, Methods Enzymol | DOI 10.1016/0076-6879(92)07008-c | abstract (Consensus); a book-series chapter, peer review not determined, cited beside nothing that rests on it | no |

No licence was verified and no bib entry was built by this pass (Opus steps). No table or per-compound value was copied
from any closed work; the nine pairs of Loryan et al. 2013's Table 6 were used only to compute a range of ratios, and
that article's licence is for the Opus step to verify before any value is transcribed.

## 8. Sources tried, and what failed

- **Consensus connector**, thirteen searches (saved `consensus_01` to `consensus_13` in the pass folder, hashes in
  `MANIFEST.txt`): plasma binding methods; Kp,uu methods; brain unbound fraction between laboratories; interstudy
  pharmacokinetic variability; blood-to-plasma ratio; Kp,uu variability across studies; ultrafiltration against dialysis
  bias and temperature; liquid-junction and resting-potential errors; temperature and binding; rapid dialysis
  validation; pH methods; RNA-seq consistency; chloride methods.
- **PubMed connector**: three searches (two returned 5 and 1 records on over-long queries; the third resolved 16 DOIs
  to PMIDs), the identifier converter, metadata for PMID 38394344 (its abstract also saved through Europe PMC, `reader/d217411f3eeeb962.txt`), and the full texts of PMC9246790 and PMC3602653.
- **Europe PMC REST service through `experiments/read_public_page.py`** (three requests, all answered 200): the XML of
  PMC3602653 and the abstracts and open-access flags of 19 PMIDs, then of 5 more.
- **Failed: the full texts of the Drug Metabolism and Disposition, Journal of Pharmaceutical Sciences and BBRC papers.**
  First source, the publisher: `https://doi.org/10.1124/dmd.114.058099` resolved to Elsevier's linking page, which hands
  on to ScienceDirect; ScienceDirect answered 403 to the reader on 27 October 2026 (recorded in the bib note of the Ryu
  2019 entry) and that refusal is respected, with no cache or mirror tried. Second source, PubMed Central and Europe
  PMC: no PMCID and `isOpenAccess` N for each (the saved search result). The Consensus full-text tool is permitted only
  where the article's own licence is open, which these are not, so it was not used. So these are abstract-only, and the
  address for the owner to open is each DOI in section 7.
- **Not found after two sources** (Consensus and PubMed): an inter-laboratory study of the brain unbound fraction, of
  Kp,uu,brain, of total Kp,brain or of the blood-to-plasma ratio; a multi-compound ultrafiltration-against-dialysis
  spread; a method comparison for compartment pH or for resting ion concentrations other than chloride. "Not found"
  here means not found in these sources: the check found a resting-potential comparison (Fricker, Verheugen and Miles
  1999) with one PubMed search the pass had not made, and two of the pass's own saved searches held method comparisons
  the first version of this record did not report (section 3.9).
- No permission request was made and none was left unanswered. No page carried text addressed to an AI assistant, apart
  from the PubMed connector's standing attribution notice, which is followed here by citing PubMed and each DOI.

## 9. Still owed, and not done by this pass

- **The kind of each stated plus-minus** (inventory, engineering fact (b)): of the 71 values with a stated spread only
  one names its kind. Reading the 2007 mouse table's source, the label sentences and the HCN permeability paper for
  whether each plus-minus is a standard deviation or a standard error is a Fable step this pass did not take; it was not
  the question asked.
- **The closed full texts of option C**, if the owner supplies them.
- **Sources to try that this pass did not follow**: reference 42 of Loryan et al. 2022, cited there for "experimental
  variability" in Kp,uu,brain; and the open full text of Vazetdinova et al. 2022, for a spread behind its "~10-20%".
- **Quotation checks and the bibliography entries** for the works marked "no" in section 7 (Opus steps), and the licence
  of each.
- **`[R 9]`**, the grouping rule, which only the owner fills; section 4 and option B say what the findings here imply
  for it and do not fill it.
