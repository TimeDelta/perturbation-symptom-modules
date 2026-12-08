# Fable recheck of the part of the G3 check that ran on Opus (8 December 2026)

**Model.** This recheck ran on Fable 5.2 (`claude-fable-5-2`), no fallback. What it rechecks ran on Opus 5.5 on
7 December 2026 under the owner's waiver ("finish the G3 check yourself"): the four reports
`G3_check_opus_precedent.md`, `G3_check_opus_counts.md`, `G3_check_opus_conclusions.md` and `G3_check_opus_critic.md`.
Pass G3 itself (`G3_precedent_and_sufficiency.md`) and steps 1 to 6 of its first check ran on Fable 5.2 on 7 December
2026; that check stopped at its step 7 at the usage limit. Unregistered record; the session that asked for it registers
it after an independent check. Four statements of this record were corrected on 8 December 2026 after the independent
check of the G3 record (`treatment_data_precedent_and_sufficiency_2026-12-07.check.md`); each is marked where it
stands, and the corrections are set out in that record's section 0.5 (C-1, C-2, C-3, C-9). Ten more were made on
8 December 2026 after this record's own independent check (`treatment_data_g3_check_recheck_2026-12-08.check.md`); each
is marked "[corrected after the check of this record, R-n]" where it stands and set out in the last section,
"Corrections after the check (8 December 2026)". Progress log: `treatment_data_g3_check_recheck_2026-12-08.progress.md` beside this record (a copy of the
scratch log named under Files; its steps 0 to 6 are this recheck, steps 7 to 10 the filing of the three records).

**No graph.** Nothing here is measured on any graph, release, build or model. The numbers are counts of the
5 December 2026 input files (the guideline CSV at commit `0d9e8533`; the registry values G1 saved), of
`configs/centrally_acting_drugs.csv` at `origin/main` `5a6cd996`, binomial and permutation arithmetic, simulations on
synthetic profiles whose parameters are assumptions, and values printed in published abstracts and two full texts.
None says how the project's model will score.

**Sources.** According to PubMed: 50 records were fetched through the PubMed connector on 8 December 2026 and 45 of them
read here as abstracts (two also as full bodies through its full-text tool); the other five are G3's own, matched by the
stopped Fable check. Each is given with its DOI where PubMed holds one. Rows 9.131, 9.162 and
9.165 were read on `origin/main` at `5a6cd996`. "Compound", "medication" and "treatment" are used throughout; file
names keep their own words.

## 0. The answer in short

1. **The Opus check stands in direction.** Of its 30 numbered corrections to G3 (11 precedent, 10 counts, 9
   conclusions), this recheck finds 14 hold, 15 hold with a change and 1 does not hold as worded (sections 2 to 4). The
   critic's verdicts on them were re-derived independently and all but two are confirmed: one holds with a change
   (the count of rows the readout can certainly score) and one does not hold (the licence) (section 5).
   **[corrected after the check of this record, R-3]** This had "all but one are confirmed".
2. **Every count and simulation reproduces.** All ten scripts of the Opus checks and of the stopped Fable check rerun
   byte for byte on the harness at `origin/main`, which is byte-identical to the harness at `8834e2c1`. An independent
   recount written for this recheck gives the same figures (section 1.1).
3. **Every quotation is in its source.** All quotations the four reports take from PubMed abstracts are word for word
   in the abstracts. The six works the precedent check read only as Consensus abstracts were found in PubMed and read;
   their five quotations are word for word too. The quotations from the bodies of McCutcheon et al. 2023 and Huhn et al.
   2019 are confirmed on the full texts (section 1.2).
4. **What this recheck changes** (section 6): the one known answer of test 2 under the proposed default is olanzapine
   against quetiapine (the critic's reading; the counts check misnamed it); "at least five aggregate meta-analyses" of
   subtype by treatment is two; three works are described more strongly than their abstracts allow (Stewart 1993,
   Jakubovski 2015, Lange-Asschenfeldt 2025); one of the 23 listed compounds of Huhn's network is not admitted
   (fluphenazine) **[corrected 8 December 2026, after the independent check of the G3 record]** this was wrong: the compound list holds two fluphenazine rows, one of them admitted,
   so every listed compound of the network has an admitted row (point 5 of section 6); row 9.162 now records the 7 December test 1 changes as built, so two sentences of the conclusions
   check are out of date.
5. **Huhn 2019's licence is verified, by three routes: CC BY 4.0.** **[corrected 8 December 2026, after the independent
   check of the G3 record]** By two independent routes (the article XML; Crossref's field for the version of record);
   the third, the PubMed statement, sits beside a licence field that reads "All rights reserved" (section 7). The critic's "licence unverified" does not hold.
   The appendix that holds the per-compound values states no terms of its own (section 7).
6. **New here:** McCutcheon 2023's reference 6, its stated source of clinical effects, is Huhn 2019 (section 8), so the
   published precedent and option D rest on one source. **[corrected after the check of this record, R-1]** This had "its efficacy targets are
   probably taken from it" and "would rest": the numbered reference list has since been read and reference 6 is Huhn
   et al. 2019. That the three efficacy scores themselves are Huhn's is still an inference from the body's "(6)"; the
   supplement names Huhn 2019 for adverse-effect data only.
7. **The owner's question stays the owner's:** whether a waived pass needs a Fable recheck before it is relied on, and
   whether a waiver covers one turn or a session (CLAUDE.md, "Models"). This recheck was done because the brief asked
   for the conservative reading; it does not settle the rule.

## 1. What was re-opened

### 1.1 Counts and simulations

Run from the worktree `fable-queue-1208` with `PYTHONPATH=.`. The three harness files
(`mechanistic_pathway_learning/evaluation/guideline_distinctions.py`, `trial_item_effects.py`,
`treatment_differentiation.py`) are byte-identical at `origin/main`, at `8834e2c1` and in the extract the stopped check
used. The guideline CSV was taken from commit `0d9e8533` and is byte-identical to the copies the checks used (SHA-256
`d1a29c4f3463...`). **That CSV and its record are not on `origin/main`**; commit `0d9e8533` is on a local worktree
branch only (`worktree-agent-a73345b3e4eebce00`). The session should know this before test 2's input is cited as on
`main`.

| Script (whose) | What it gives | Rerun |
|---|---|---|
| `verify_G3/run_harness.py` (stopped Fable check) | 73 rows kept, 0 rejected; 17 guidelines, 20 presentations, 35 treatments, 18 construct sets; contrasts 2 / 102 / 95 / 101 (interaction) and 41 / 176 (within presentation) | identical |
| `verify_G3/list_contrasts.py` (stopped Fable check) | silence-filled cells per contrast; the 4 contrasts sharing a compound | identical |
| `verify_G3/arith.py` (stopped Fable check) | sign-test and fixed-point tables of G3 section 3 | identical |
| `work_G3_check/test2_effective_k.py` (Opus counts) | the T / C / A sets, graph rank, effective n | identical |
| `work_G3_check/hamd_profiles.py` on `ctgov/item_values.csv` (Opus counts) | 0.91 / 0.94 / 0.88; replicate correlations 0.24 against 0.05 | identical |
| `work_G3_check/test3_power.py`, `test3_power_candidates.py` (Opus counts) | simulated power of the harness's statistic | identical |
| `opus_G3/fixed_points.py` (Opus precedent) | the proxy table of the precedent check's section 4 | identical |
| `critic_G3/independent_test2.py` (Opus critic) | 1 informative contrast by default; linear rank 27 | identical |
| `critic_G3/spearman_crit.py` (Opus critic) | 0.366, 0.316, 0.306 at n = 21, 28, 30 | identical |

A rerun that is identical shows the scripts are deterministic, not that they are right. So the test 2 figures were
recounted by a script written for this recheck from the harness's functions alone (`fable_test2.py`, `fable_test2b.py`,
with outputs, in the record's folder):

- `ordinal` / `missing` (the proposed default): 2 contrasts. One is a tie by construction (AASM, modafinil against
  pitolisant, narcolepsy against idiopathic hypersomnia, identical construct sets). The other is **NICE CG185,
  olanzapine against quetiapine, bipolar depression against mania**: both tier 1 in mania; in bipolar depression
  quetiapine tier 1 and olanzapine tier 2. Neither cell is filled from silence.
- `ordinal` / `below_every_listed`: 102 contrasts = 90 informative + 1 tie + 9 conflicting (4 keys, all bipolar
  depression against mania, all with lithium: CANMAT/ISBD against NICE CG185 and VA/DoD) + 2 artefacts (NICE NG97, the
  class `cholinesterase_inhibitor` against its own members). The 90 lie on 7 presentation pairs from 7 guidelines;
  graph rank 6; **linear rank 27** over the relief table. Silence-filled cells per contrast, all 102: {0: 2, 1: 30,
  2: 56, 3: 14}; among the 90 informative: {0: 1, 1: 26, 2: 49, 3: 14}.
- Effective n of the 90 under the harness's per-guideline mean at rho 1 / 0.5 / 0.3: 4.0 / 6.7 / 9.1; per contrast:
  2.3 / 4.5 / 7.3. On all 102 with nothing set aside: 5.6 / 8.9 / 11.6 and 2.3 / 4.4 / 7.2; cluster sizes 66, 9, 9, 7,
  6, 2, 1, 1, 1, Kish size 45.2.
- The middle reading (at most one silence-filled cell): 32 contrasts = 27 informative (26 of them the bipolar pair) +
  4 conflicting + 1 tie.
- `first_tier`: 95 contrasts, 82 informative, 4.0 / 6.5 / 8.7. `for_against`: 0 under `missing`; 101 under
  `below_every_listed`, 93 informative.
- All 6 contrasts of PTSD against PTSD nightmares have two silence-filled cells; none of NICE NG71's 25 has fewer than
  two, and 14 have three.
- The only presentation pairs with the same construct set are generalised anxiety with PTSD and narcolepsy with
  idiopathic hypersomnia. Bipolar depression's set is {anhedonia, depressed mood, elevated mood or mania}; unipolar
  depression's is {anhedonia, depressed mood}; mania's is {elevated mood or mania}.

Read in the harness code: `every_choice` returns 13 scorings for test 2 and 10 for test 3; `READINGS` has 4 entries, so
the full product for test 2 is 4 x 2 x 3 x 2 x 3 x 2 x 2 x 2 = 1,152; `min_items` is 3; the permutation null is exact
when k! is at most 50,000 (`EXACT_PERMUTATION_LIMIT`); the arm is "one compound of the readout" and the comparator
"placebo, no treatment, or another compound of the readout"; the score is averaged "within each compound and then over
compounds".

Compound list (`configs/centrally_acting_drugs.csv` at `origin/main` `5a6cd996`, byte-identical to the copy the Opus
checks read at `2d8cb701`; a count of a config file): escitalopram, brexanolone, zuranolone, edivoxetine and
eszopiclone are absent by name; lithium is present with `already_admitted` False; the SSRIs, duloxetine and
venlafaxine carry the verdict "no brain-expressed target"; of the 32 compounds of Huhn's network 23 are listed (absent:
clopenthixol, flupentixol, levomepromazine, penfluridol, perazine, sertindole, thiotixene, zotepine, zuclopenthixol).
**[corrected 8 December 2026, after the independent check of the G3 record]** Thiotixene is not absent: the list holds it as "thiothixene" (`CID100005454`, admitted). So 23 are listed
under the paper's spelling and 24 by compound; 8 are absent.
`configs/curated_drug_targets.csv` holds 11 perturbation ids, none a test 3 compound.

### 1.2 Literature

According to PubMed, read through the connector on 8 December 2026 and saved as the connector returned them
(`pubmed/batch1_metadata.json` to `batch4_metadata.json` in the record's folder; `pubmed/check_quotes.py` matches each
quotation of the four reports against title and abstract):

- **The precedent check's records**, all re-read: Thase et al. 1995 (PMID 7612154,
  [10.1016/0893-133X(94)00058-8](https://doi.org/10.1016/0893-133X(94)00058-8)); Henkel et al. 2006 (16321446,
  [10.1016/j.psychres.2005.07.012](https://doi.org/10.1016/j.psychres.2005.07.012)); Anderson 2000 (10760555,
  [10.1016/s0165-0327(99)00092-0](https://doi.org/10.1016/s0165-0327(99)00092-0)); McCutcheon et al. 2023 (37061079,
  [10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004)); McCutcheon et al. 2025 (39709070,
  [10.1016/j.biopsych.2024.12.004](https://doi.org/10.1016/j.biopsych.2024.12.004)); Friedman et al. 2012 (21920711,
  [10.1016/j.euroneuro.2011.07.010](https://doi.org/10.1016/j.euroneuro.2011.07.010)); Papakostas et al. 2007
  (17519646, [10.1097/YIC.0b013e32819f8400](https://doi.org/10.1097/YIC.0b013e32819f8400)), 2008 (18605812,
  [10.4088/jcp.v69n0812](https://doi.org/10.4088/jcp.v69n0812)) and 2008 (17631898,
  [10.1016/j.jpsychires.2007.05.012](https://doi.org/10.1016/j.jpsychires.2007.05.012)); Dunlop et al. 2018 (29306690,
  [10.1016/j.jad.2017.12.035](https://doi.org/10.1016/j.jad.2017.12.035)) and 2012 (22776534,
  [10.1186/1745-6215-13-106](https://doi.org/10.1186/1745-6215-13-106)); Jakubovski et al. 2015 (26581028,
  [10.4088/JCP.14m09320](https://doi.org/10.4088/JCP.14m09320)); Levine et al. 2012 (22316567,
  [10.1016/j.schres.2012.01.014](https://doi.org/10.1016/j.schres.2012.01.014)); Liebowitz et al. 1984 (6375621,
  [10.1001/archpsyc.1984.01790180039005](https://doi.org/10.1001/archpsyc.1984.01790180039005)); Quitkin et al. 1988
  (3278631, [10.1176/ajp.145.3.306](https://doi.org/10.1176/ajp.145.3.306)) and 1990 (2222132,
  [10.1001/archpsyc.1990.01810220051006](https://doi.org/10.1001/archpsyc.1990.01810220051006)); McGrath et al. 1993
  (8417553, [10.1176/ajp.150.1.118](https://doi.org/10.1176/ajp.150.1.118)); Stewart et al. 1993 (8120152, no DOI in
  PubMed); Uher et al. 2009 (19252156, [10.1192/bjp.bp.108.057554](https://doi.org/10.1192/bjp.bp.108.057554)); Jha et
  al. 2017 (28698115, [10.1016/j.bbi.2017.07.005](https://doi.org/10.1016/j.bbi.2017.07.005)); Arns et al. 2016
  (26189209, [10.1016/j.clinph.2015.05.032](https://doi.org/10.1016/j.clinph.2015.05.032)); Williams et al. 2015
  (25824424, [10.1038/npp.2015.89](https://doi.org/10.1038/npp.2015.89)); Cooper et al. 2019 (31193824,
  [10.1016/j.eclinm.2019.04.007](https://doi.org/10.1016/j.eclinm.2019.04.007)); Webb et al. 2019 (29962359,
  [10.1017/S0033291718001708](https://doi.org/10.1017/S0033291718001708)); the erratum to Drysdale et al. 2017
  (28170383, [10.1038/nm0217-264d](https://doi.org/10.1038/nm0217-264d)); Wu et al. 2020 (32042166,
  [10.1038/s41587-019-0397-3](https://doi.org/10.1038/s41587-019-0397-3)); Huhn et al. 2019 (31303314,
  [10.1016/S0140-6736(19)31135-3](https://doi.org/10.1016/S0140-6736(19)31135-3)).
- **The six works it read only as Consensus abstracts**, now found in PubMed and read: Oliva et al. 2024 (38360024,
  [10.1016/S2215-0366(24)00006-3](https://doi.org/10.1016/S2215-0366(24)00006-3)); Lange-Asschenfeldt et al. 2025
  (40850230, [10.1016/j.euroneuro.2025.07.011](https://doi.org/10.1016/j.euroneuro.2025.07.011)); Uher et al. 2011
  (21411156, [10.1016/j.jad.2011.02.014](https://doi.org/10.1016/j.jad.2011.02.014)); Beckett and Lawson (41274420,
  [10.1016/j.jad.2025.120731](https://doi.org/10.1016/j.jad.2025.120731); the issue is dated 2026); He et al. 2026
  (42126586, [10.2196/89352](https://doi.org/10.2196/89352)); Collins et al. (34952119,
  [10.1016/j.jad.2021.12.046](https://doi.org/10.1016/j.jad.2021.12.046); the issue is dated 2022).
- **The counts check's four records**: Peters et al. 2021 (34124858,
  [10.1002/brb3.2222](https://doi.org/10.1002/brb3.2222)); Thase et al. 2026 (42344568,
  [10.2147/NDT.S594893](https://doi.org/10.2147/NDT.S594893)); Cazorla et al. 2013 (23569381,
  [10.2147/NDT.S38390](https://doi.org/10.2147/NDT.S38390)); Bourin et al. 2014 (25505693,
  [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9)).
- **Step 7's three remaining records**: Naber and Lambert 2009 (19594194,
  [10.2165/00023210-200923080-00002](https://doi.org/10.2165/00023210-200923080-00002)); Weiden 2007 (17286523, no DOI
  in PubMed); Cipriani et al. 2018 (29477251,
  [10.1016/S0140-6736(17)32802-7](https://doi.org/10.1016/S0140-6736(17)32802-7)).
- **Four of G3's own 23**, re-read because the critic's verdicts turn on them: Drysdale et al. 2017 (27918562,
  [10.1038/nm.4246](https://doi.org/10.1038/nm.4246)); Krause et al. 2018 (29368205,
  [10.1007/s00406-018-0869-3](https://doi.org/10.1007/s00406-018-0869-3)); Rush et al. 2008 (18678792,
  [10.1001/archpsyc.65.8.870](https://doi.org/10.1001/archpsyc.65.8.870)); Chekroud et al. 2017 (28241180,
  [10.1001/jamapsychiatry.2017.0025](https://doi.org/10.1001/jamapsychiatry.2017.0025)). Five more of them were
  fetched in the fourth batch and are saved but were not re-read here (PMIDs 23034655, 30935858, 33595620, 31158853,
  38207039). The stopped Fable check had already matched all 23 of G3's records (its step 5).
- One record returned by a step 7 query and set aside as not relevant (cognition in CATIE): Hart et al. 2024 (38387603,
  [10.1055/a-2258-0379](https://doi.org/10.1055/a-2258-0379)); read inline, not saved.
- **Full texts**, bodies read in full through the connector's full-text tool: McCutcheon et al. 2023 (PMC10914668) and
  Huhn et al. 2019 (PMC6891890). The tool returns the body and figure legends; not the reference list, the figures'
  values or the supplement. The sentences relied on are copied in
  `pubmed/fulltext_extracts_mccutcheon2023_huhn2019.md`.

Result: every quotation the four reports attribute to an abstract is in the abstract; every full-text quotation is in
the body. What the reading changes is in sections 2 to 4, marked "this recheck".

### 1.3 Rows and the test 1 reading

Rows 9.131 and 9.165 on `origin/main` (`5a6cd996`) are byte-identical to the rows the Opus checks read at `2d8cb701`
and G3 read at `f79c98c4`. Row 9.162's body is identical to `2d8cb701`; its status cell changed, from "ruled
7 December 2026, not built" to "ruled 7 December 2026 and built the same day (commit `17a27242`), the build's reading
on Fable owed". Every sentence the conclusions check and the critic quote from the three rows is in them word for
word. The six sentences they quote from `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md`
are in that record as it stands on `origin/main`. The rows are saved in the record's folder (`rows/`).

## 2. The precedent check, correction by correction

Verdicts: **holds**, **holds with a change**, **does not hold**. "Critic" is the Opus critic's verdict; where this
recheck agrees with the critic against the precedent check, the critic's reading is the one that stands.

| # | The precedent check's correction to G3 | Verdict | Why (this recheck) |
|---|---|---|---|
| P1 | Section 1 point 1: "always [...] participant-level" becomes "for a subtype defined within one population"; presentations enrolled by design "have also been shown by meta-analysis of published trial data (Thase 1995; Anderson 2000; Henkel 2006; Krause 2018; Oliva 2024)" | **holds with a change** | "Always" is too strong: Thase 1995 and Anderson 2000 compare subgroups across published trials. But Henkel 2006, Krause 2018 and Oliva 2024 compare compounds *within* one enrolled presentation, which G3 had already set apart (the critic's point, confirmed on all three abstracts). So the list is two works of the first kind and three of the second |
| P2 | "At least five aggregate meta-analyses tested subtype-by-treatment differences [...] and one study validated a mechanism-derived grouping [...] (McCutcheon 2023, p = .008; a second, Lange-Asschenfeldt 2025, found no association with efficacy)" | **does not hold as worded** | Two, not five (P1). McCutcheon 2023 stands as a fact (P3). Lange-Asschenfeldt 2025 correlates the *breadth* of receptor interaction with efficacy ("High breadth values [...] were not associated with clinical efficacy"); breadth is a number per compound, not a grouping, so it is not "a second" validation of a classification |
| P3 | Section 2.3: a mechanism-derived classification validated against aggregate data exists, McCutcheon et al. 2023 | **holds**, with the critic's limits | Confirmed on the full text: 27 compounds, 42 receptors, four Louvain clusters, leave-one-compound-out partial least squares on 16 targets (13 adverse effects; efficacy "in terms of positive, negative, and total symptoms"), a null from "shuffling antipsychotics in the training data 500 times", "p = .008". Only the one median error over all 16 targets is tested, so nothing in the paper shows the result for the three efficacy targets alone. The text's p = .06 for the typical/atypical grouping and the figure 5 legend ("The data-driven and typical/atypical groupings produce a statistically significant prediction") disagree, as the check says |
| P4 | "Mostly null" is true of clinical subtypes between modern antidepressants; the replicated exception is atypical depression, MAOIs over TCAs; "no advantage over SSRIs (0.02)"; biology-based moderators "mostly reported positive but exploratory and single-sample" | **holds with a change** | The nulls (Uher 2011; Friedman 2012; Papakostas 2007; Dunlop 2018) and the replication (Quitkin 1990, a new sample of 90) are as quoted. **[corrected after the check of this record, R-7]** One part of the Opus wording is not as the abstracts have it: "Quitkin 1988, replicated 1990" names the wrong study as the one replicated. Quitkin et al. 1990 replicates "an initial study with 120 patients"; Quitkin et al. 1988 is a separate sample, "Sixty patients with probable atypical depression", whose results it "compared to results from a sample of 120 patients" with the full syndrome. The replication stands; what it replicates is the 120-patient study, not the 1988 paper. Two parts overstate, as the critic found: Henkel's own conclusion is "The available data are insufficient for a direct comparison between MAOIs and selective serotonin reuptake inhibitors"; and in Quitkin 1990 "a history of panic attacks did not appear to be a relevant predictor", so the first sample's moderator did not replicate. The biology-based abstracts (Jha 2017; Arns 2016; Williams 2015; Cooper 2019; Webb 2019), which the critic did not re-read, are as described: each a single sample, each an interaction or a moderator reported positive, none replicated in what was read |
| P5 | Add the Papakostas 2008 pool (10 trials, 1275 with anxious depression) and "the atypical series (several trials and a pooled reanalysis of 598)" to the sizes | **holds with a change** | Papakostas: numbers as quoted; the pool is participant-level sponsor data and the abstract reports no interaction test, so it supports G3's point about whose data and is not shown as a moderator (the critic's reading). Stewart et al. 1993: 598 is the number the *parent* study entered; the reanalysis "include[s] only the 153 study completers who were rated as 'virtually always depressed'". "A pooled reanalysis of 598" overstates |
| P6 | "Did not replicate" should name which part: the classifier replicated out of sample by its authors (n = 477), the clusters not reproduced (Dinga 2019), the treatment claim (n = 154) unreplicated; Wu 2020 generalised | **holds with a change** | As quoted. The qualifier the critic adds is in Wu's abstract: in the two further samples the signature "reflected general antidepressant medication responsivity", so outside EMBARC it was not specific to a compound. EMBARC overlaps the model's data (row 9.131) |
| P7 | The CATIE analyses and Wu 2020 that G3 did not find exist | **holds** | Jakubovski 2015 and Levine 2012 read; the critic had not re-read CATIE |
| P8 | Section 4 last row and option E: "for STAR\*D and CATIE, published analyses of the same data found no subtype-by-compound interaction (Rush 2008; Jakubovski 2015); a null [...] is the more likely result, with an olanzapine main effect the likely only compound difference in CATIE" | **holds with a change** | Rush 2008 says it. Jakubovski's abstract reports predictors of outcome, prognostic subgroups and "random assignment to a medication other than olanzapine (OR = 1.54-2.04, P < .01)"; it reports **no test** of a subtype-by-compound interaction, so "found no interaction" goes beyond it. Not in PMC; abstract only. The inference (plan for a probable null) stands as an inference |
| P9 | Huhn 2019: per-domain estimates for 21 (positive), 21 (negative) and 28 (depressive) compounds, not 32; the body is served, the figures are not | **holds** | Confirmed on the full text. The critic's remark stands too: G3's option D had said the count needed the full text; only G3's section 1 point 7 states 32 flatly |
| P10 | Option D: critical Spearman value 0.37 at 21 and 0.32 at 28, not 0.31; "three domain values per compound cannot form test 3 rows (smallest one-sided p 1/6)"; domain rankings mostly re-rank overall efficacy; licence unverified; 23 of 32 listed, "all `already_admitted` True" | **holds with a change** | Critical values hold (0.366, 0.316). The 1/6 argument does not hold, as the critic found: `min_items` is 3 and the harness tests no row alone; it permutes compounds over analyses. Whether three-domain rows are "items of one analysis" as test 3 is registered is a separate question, the owner's. "similar to data for overall change in symptoms" is Huhn's own wording ("Mainly newer antipsychotics provided data separately for positive and negative symptoms, but they were similar to data for overall change in symptoms."). **[corrected after the check of this record, R-9]** The quotation had a capital S that the body does not have. **Licence: verified, CC BY 4.0** (section 7). 23 of 32 listed is right; **fluphenazine has `already_admitted` False**, so "all True" is wrong (this recheck). **[corrected 8 December 2026, after the independent check of the G3 record]** That last statement was itself wrong: the list holds two fluphenazine rows (`CID100003372`, True, "admitted"; `CID100003388`, False), and the lookup kept the second; the Opus check's "all `already_admitted` True" holds for every listed compound's admitted row. And "as test 3 is registered" in this cell should read "as row 9.162 describes test 3": test 3 is not registered anywhere |
| P11 | Section 3.3: the registry lifts effect rows by one to three, not six (its section 4 table) | **holds with a change** | The census is right (G1's Fable check). The table's columns "4 of 6 (p 0.022)" and the power figures use the fixed-point proxy, which the counts check shows is not the harness's statistic (C6); the two Opus checks contradict each other there, as the critic says. The counts check's table (C7) is the one to keep |

Also in the precedent check, outside its numbered list:

- Its section 8 line for the owner, that the data in hand "can carry a claim about compounds of the kind a published
  study has made with the same kind of data": **does not hold** (the critic's verdict, confirmed). McCutcheon's known
  answer is a vector of 16 effect scores per compound, 13 of them adverse effects, which is option D's shape and not
  that of test 2 or test 3; sedation and parkinsonism are constructs the project's model is trained on, so most of that
  outcome would be circular here; and the paper does not test the efficacy part alone. Its own authors: "its prediction
  of effects should not be taken as clear evidence of superiority".
- "Side effects carrying most of the signal": **not shown** by the paper (the critic). What is shown is 13 of 16
  targets.
- The Consensus results' closing text addressed to an assistant, and the PubMed connector's notice: see section 9.

## 3. The counts check, correction by correction

| # | The counts check's correction to G3 | Verdict | Why (this recheck) |
|---|---|---|---|
| C1 | Test 2 under the proposed default: effective known answers "between 4 and 9" becomes 1 | **holds with a change** | One informative contrast, recounted. **It is olanzapine against quetiapine** (NICE CG185), not "olanzapine against olanzapine with fluoxetine" as the counts check names it: NICE codes the combination in bipolar depression only, so under `missing` it cannot enter. The critic found this; the CSV's tiers confirm it |
| C2 | Silence as not preferred: "9 / 17 / 25" becomes "at most 6 independent presentation differences; effective 4.0 / 6.7 / 9.1 (per guideline) or 2.3 / 4.5 / 7.3 (per contrast)" | **holds with a change** | The arithmetic reproduces, and G3's equal-cluster formula on clusters of 66 down to 1 does overstate. "At most 6" is not a bound: the 90 contrasts have linear rank 27 over the relief table (recomputed), so six is the count only if every contrast within a presentation pair stands or falls together. Both G3's and the check's figures rest on an unknown rho. What is firm: 7 pairs, and one informative contrast with no cell filled from silence |
| C3 | "4 conflicting contrasts" becomes 4 conflicting keys covering 9 contrasts, all bipolar depression against mania, all with lithium | **holds** | Recounted: CANMAT/ISBD 4, NICE CG185 2, VA/DoD 3 |
| C4 | 1,152 is the product; the harness's own sensitivity run is 13 scorings (test 2) and 10 (test 3) | **holds** | `every_choice` called: 13 and 10 |
| C5 | HDRS: 12 mapped items on 9 constructs, not 13 | **holds** | The stopped Fable check's step 3; the counts check's script uses the same 12 and gives 0.94 |
| C6 | Test 3 at small k: the harness permutes compounds (smallest p 1/120 at 5), so the clean sweep is a property of G3's count proxy; simulated power 0.25 to 0.99 | **holds**, with the critic's limit | Confirmed in the code (exact null up to 50,000 permutations; mean correlation averaged within compound). The power figures come from synthetic profiles over an assumed similarity s and an assumed fidelity f: they show how the statistic behaves, not what the data hold |
| C7 | "13 rows" = 11 single + 2 pooled; 7 single in the list by name; 5 from trials that separated (6 with lamotrigine); about 4 to 5 distinguishable profiles | **holds with a change** | The count holds against the compound list. "Scorable" is not shown (the critic): two of the five are add-on increments (lumateperone added to an antidepressant; lithium added to quetiapine XR), and the harness's input has no way to state a background treatment, so an add-on row enters only by assuming relief adds; duloxetine carries "no brain-expressed target"; `compound_id` names a file that holds none of these compounds |
| C8 | Lithium added to quetiapine XR did separate | **holds, on one work of undetermined review** **[corrected after the check of this record, R-2]** | Bourin et al. 2014: "a statistically significant treatment group difference of -2.69 (p < 0.001)"; 173 on lithium, 183 on placebo. **[corrected after the check of this record, R-2]** This row had "holds" on that article alone, with no mark. Bourin et al. 2014 is in Int J Bipolar Disord, not a MEDLINE record, and the journal's own statement of peer review could not be read (robots, respected); DOAJ's record of the journal reads "Single anonymous peer review". Whether an index's record settles a work's review is the G3 record's question 13 to the owner; until it is answered the work is handled as of undetermined review, "kept and not cited alone" (G3 record, section 10). No second report of the trial was found in PubMed (G3 record, section 7.5). The second source is the registry's posted results for NCT00931723, which G1 saved and which wait on the owner's question whether registry results tables count as works with no peer review (G3 record, question 5; G1 record, section 8). So: the article says what the counts check says it says; that the trial separated is not established here by a source of known peer review, and nothing should rest on this row until question 13 or question 5 is answered |
| C9 | Lamotrigine's separation is not established | **holds** | Peters et al. 2021: "Lamotrigine is used to treat bipolar depression despite inconsistent evidence"; "may have impeded signal detection in the original trials" |
| C10 | The stopped check's own phrase "4 conflicting contrasts" | **holds** | as C3 |

Its findings outside the list:

- **Single-trial item profiles barely reproduce** (mean correlation 0.24 over 7 same-compound pairs against 0.05 over 38
  pairs of different compounds, 12 mapped HAM-D items): **holds as a caution** (the critic's verdict). The numbers
  reproduce. The comparison is seven pairs against 38 with no test; the values are rounded to one decimal, which makes
  many ties (one zuranolone trial and bupropion show mostly zeros); the time points are 60 hours and day 15 against
  6 weeks. The reliability range 0.26 to 0.58 is the script's; from the same SE and SD ranges the critic's 0.23 to 0.62
  is what the formula SD^2 / (SD^2 + SE^2) gives at the extremes (0.229 and 0.618, recomputed here).
- **"The binding quantity is how alike compounds' true profiles are"; at similarity 0.8 power is about 0.25**: a
  property of the simulation, **not shown** for the data (the critic). The one measured pair, SSRIs and duloxetine at
  0.94, is the most alike pair one could pick. Cazorla's "no subset of symptoms predominating" describes one pooled
  analysis's flat profile, not the similarity of two compounds.
- **Rows from failed trials lower the pooled statistic's power** and belong in a separate null reading: holds within
  the simulation (0.90 against 0.85; 0.96 against 0.90 at s = 0.2), and agrees with G1's Fable check.
- **The harness's `compound_id` file holds none of the test 3 compounds**: holds (11 ids, listed in the log).

## 4. The conclusions check, correction by correction

| # | The conclusions check's correction to G3 | Verdict | Why (this recheck) |
|---|---|---|---|
| K1 | Section 4, test 1: not "Confirmatory for the method" for "recovers classes"; the claim is the owner's narrow statement ("5.6 correct"); "supporting, for that narrow statement only, once the ruled changes are built and rerun with the two open choices fixed before the rerun" | **holds with a change** | The row says it in the owner's words: "not that relief works that way, that the method finds the classes or that the modules are what makes it work ("5.6 correct")", and "the built test hands the classes in". The 5 December reading said so before G3 was written (its section 0, item 2 (b)), and G3's log does not record reading it. By G3's own definition test 1 cannot be confirmatory, since its outputs have been seen. **Out of date since:** the changes are built (commit `17a27242`, row 9.162's status on `origin/main`), and a Fable reading of that build is a sibling pass's record, `planted_treatment_differentiation_reading_2026-12-08.md`, not yet checked and not relied on here. The grade "supporting" is the check's proposal; the grade is the owner's |
| K2 | Test 1's obstacle is not "Nothing in data" but the module-free control (1.56 and 1.55 against 1.93 and 1.84); "the run stops at seeds 5 and 8 until the dose fix is built" | **holds with a change** | The numbers are in row 9.162 and in the reading, with the reading's own limits, which the critic rightly adds: "one untuned form computed by this pass, not a registered baseline" and "a limit of the test, not a defect of the method". They are mean own ranks of 8 on planted worlds, seeds 0 to 9, read 5 December 2026; nothing about the project's graph. The second half is out of date: the dose fix is built |
| K3 | Option A: under A no test carries confirmatory weight for the treatment claim; "the worry is more than half right" | **holds with a change** | The critic's reading stands: G3's option A already worded the treatment claim "as consistency" and its section 4 called test 1 "Not evidence about the model or about patients". What changes is the method leg, which is narrower and not confirmatory. "More than half right" is emphasis, not a finding |
| K4 | Option F conflicts with row 9.131 | **holds** | "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model." Row 9.165 removes the single draw and lists 9.131's separate experiment among what names it. The stopped Fable check found this at its step 6 |
| K5 | Test 2: effective "between 4 and 9" / "7 to 9" becomes 1 under the default and "6 to 7 informative presentation pairs" otherwise, 100 of 102 contrasts on filled-in silence, 9 in conflict | **holds with a change** | 1, 100 of 102 and 9 recounted. Seven informative pairs is a count; "6" as the number of independent answers inherits C2's assumption |
| K6 | Test 3's "13 rows" tier: about 5 single compounds plus lithium add-on if admitted; brexanolone and zuranolone outside the list; bupropion, edivoxetine, eszopiclone nulls | **holds**, the lithium add-on on one work of undetermined review **[corrected after the check of this record, R-2]** | With C7's add-on caveat. **[corrected after the check of this record, R-2]** "Lithium add-on if admitted" leans on C8: its one article is Bourin et al. 2014, of undetermined review until the owner answers the G3 record's question 13; the second source is the registry's posted results for NCT00931723, under that record's question 5. The rest of the row does not depend on it |
| K7 | Huhn: 21, 21, 28; critical value about 0.37 at 21; licence unverified | **holds with a change** | Counts and critical value hold. **The licence is verified** (section 7) |
| K8 | Option C waits on the owner's answer on registry tables (G1 section 8, point 4) | **holds** | G1's sentence: "Whether a registry results table falls under the no-peer-review rule for test 3 is a question for the owner." |
| K9 | HDRS: 12 mapped items | **holds** | as C5 |

Its section 3 (the table of what option E takes) and its other points:

- Every condition in that table is in G2's Fable check, read for this recheck: lead recipient and signing official;
  the two permission groups ("NDA-GRU" for STAR\*D, CATIE, CO-MED and STEP-BD; "NIMH Data Archive" for EMBARC); "can
  take up to 10 business days" from the 2021 and 2024 tutorials; G2's own estimate of three to eight weeks; Vivli "a
  few months"; YODA's median of 80 days; 139 days in 2019 for Clinical Study Data Request; the banner; one year,
  renewable. **Holds** as a relay of G2 and its check.
- **NIH notice NOT-OD-25-081**, "This changes how this project [...] would do the patient test": **not shown** (the
  critic's verdict, confirmed). G2's Fable check read the notice only through the fetch tool's summarising step, says
  its wording "should be confirmed on the page by a reader with a browser before it is quoted in a record", and notes
  that the notice "does not name the archive, and its title is about genomic data". It is a question for the archive's
  Help Desk or the signing official, and for the owner; it is not a finding. This recheck did not re-read the notice
  (the shell reader met a visitor check on it on 7 December; a refusal, respected).
- The remark that row 9.162 attaches to test 1 a sentence the owner said in row 9.131 of the hypothesis-mining
  experiment ("will only validate the method not the model"): **holds**; both rows read. It is for the owner whether
  the row's wording wants a change; this record proposes none.
- "The module-free control [...] would be needed beside tests 2 and 3 too": an inference, marked as one by the check;
  kept as a question for the owner.

## 5. The critic

Each of the critic's verdicts was derived again from the sources before reading its table, then compared.

| The critic's point | This recheck |
|---|---|
| Three of the five "aggregate" works compare compounds within one presentation (P1, P2) | confirmed on the abstracts |
| McCutcheon's known answer is option D's shape; most of it would be circular here; the efficacy part is not tested alone (its section 2.1) | confirmed on the full text |
| Henkel's "insufficient for a direct comparison"; Quitkin 1990's panic moderator; no interaction test in Papakostas 2008 | confirmed |
| Wu 2020 outside EMBARC reflects general responsivity | confirmed |
| The default contrast is olanzapine against quetiapine | confirmed (recount and CSV tiers) |
| Linear rank 27; "at most 6" is an assumption | confirmed (recomputed) |
| The 1/6 argument against Huhn rows falls; `min_items` is 3 | confirmed in the code |
| The precedent check's section 4 table uses the proxy the counts check retires | confirmed |
| The harness cannot represent an add-on contrast except by assuming relief adds; the firm count of single, separated, add-on-free rows the readout can certainly score is two (asenapine, olanzapine), from the same two trials and one placebo arm | **holds with a change**: the input format is as the critic says. "Two" follows only if duloxetine is set aside for its verdict; whether a verdict in the compound list stops a compound being scored was not examined by anyone and needs a build. As a count of rows with no open question, two is right |
| "Huhn 2019 [...] licence is unverified" (its sections 2.1 and 5) | **does not hold**: verified on Fable on 4 December 2026 (`docs/records/2026-12/ternary_labels_design_2026-12-04.md`) and again here by two further routes (section 7) |
| Reliability arithmetic 0.23 to 0.62 | confirmed |
| NOT-OD-25-081 "not shown" | confirmed |
| Not checked by any of the four: whether the readout keys compounds by name or identifier; McCutcheon's reference 6; the six Consensus-only works | the six works are now read (section 1.2); reference 6 is Huhn et al. 2019, read on the paper's numbered reference list (section 8) **[corrected after the check of this record, R-1]** this had "reference 6 is probable, not confirmed"; how the readout keys compounds stays unexamined and needs a build |
| On the owner's bound of 27 October 2026: the power grid over s and f and the graph rank are machinery whose conclusions rest on assumed parameters; if they reach the owner that should be said with them | agreed; the G3 record marks them so |

The critic's combined verdict ("G3 holds with corrections. Its answer to the owner stands in direction and is somewhat
weaker than G3 gave it") **holds**. What is struck is "licence unverified" where the critic has it, in its sections
2.1 and 5. **[corrected after the check of this record, R-8]** This had 'with "licence unverified" struck from its option D line'; the option D line of
the combined verdict (the critic's section 6) does not carry the phrase: it reads "Option D (Huhn 2019) is smaller than
G3 said (21 / 21 / 28 compounds). Read under test 3's real statistic, it is less dead than the precedent check said."

## 6. What this recheck changes or adds

1. **The default contrast** is olanzapine against quetiapine (C1).
2. **"At least five" aggregate subtype-by-treatment meta-analyses is two** (Thase 1995; Anderson 2000); Henkel, Krause
   and Oliva are within one presentation; Lange-Asschenfeldt is not a grouping (P1, P2).
3. **Stewart 1993**: 153 completers analysed, of a parent study of 598 (P5).
4. **Jakubovski 2015**: no interaction test is reported in the abstract (P8).
5. **Fluphenazine** is listed with `already_admitted` False; so of Huhn's 32, 23 are listed and 22 of those admitted
   (13 with the verdict "admitted", 8 "target only, no measured Kp,uu,brain", sulpiride "below the Kp,uu,brain
   threshold") (P10). A count of a config file. **[corrected 8 December 2026, after the independent check of the G3 record]** **This point does not hold.**
   `configs/centrally_acting_drugs.csv` at `origin/main` `5a6cd996` holds two fluphenazine rows: `CID100003372`,
   `already_admitted` True, verdict "admitted", and `CID100003388`, False, "target only, no measured Kp,uu,brain". The
   recount kept one row per name and so the second. Recounted over all rows per name (`fix/huhn32_recount.py` in the G3
   record's folder): 23 of the 32 are listed under the paper's spelling and a 24th, thiotixene, as "thiothixene"; each
   of the 24 has a row with `already_admitted` True (15 with the verdict "admitted", 8 "target only, no measured
   Kp,uu,brain", sulpiride "below the Kp,uu,brain threshold").
6. **Row 9.162's status** now records the 7 December changes to test 1 as built; "not built" and "stops at seeds 5 and
   8" are history (K1, K2).
7. **Huhn 2019's licence** is verified, CC BY 4.0 (section 7).
8. **Uher 2011 and Uher 2009** (GENDEP) are part-randomised: "Some participants were non-randomly allocated to
   [treatment]"; the interaction analyses were validated "in sensitivity analyses restricted to the 468 randomly
   allocated individuals". The precedent check gives n = 811 without this.
9. **Publication years**: Collins et al. is 2022 in PubMed (J Affect Disord 300:469-473), Beckett and Lawson 2026 (395
   Pt A:120731); the Opus reports cite the online years 2021 and 2025.
10. **The guideline CSV and record of 5 December are not on `origin/main`** (section 1.1).
11. **McCutcheon 2023's stated source of clinical effects, its reference 6, is Huhn 2019** (section 8).
    **[corrected after the check of this record, R-1]** This had "probably takes its efficacy values from Huhn 2019". Reference 6 is now read; that the
    three efficacy scores are Huhn's values stays an inference from the body's "(6)".

## 7. Huhn et al. 2019: the licence

The article's licence was verified on Fable on 4 December 2026 and is recorded in
`docs/records/2026-12/ternary_labels_design_2026-12-04.md`: "This is an open access article under the CC BY license"
(article XML, Europe PMC, PMC6891890). The Opus precedent check and critic wrote "unverified" without that record. What
it left open, closed here:

| Route | Read | What it says |
|---|---|---|
| Europe PMC article XML, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6891890/fullTextXML` | `experiments/read_public_page.py`, 8 December 2026 05:07 UTC; robots allowed; saved `treatment_data_g3_check_recheck_2026-12-08_pages/46c2b11f4913be5d.txt` (SHA-256 `46c2b11f4913be5d...`, the same file the 4 December record names) | `<license xmlns:xlink="http://www.w3.org/1999/xlink" license-type="CC BY" xlink:href="http://creativecommons.org/licenses/by/4.0/">` **[corrected after the check of this record, R-5]** (the tag was quoted without its `xmlns:xlink` attribute); "This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)."; copyright statement "© 2019 The Author(s). Published by Elsevier Ltd. This is an Open Access article under the CC BY 4.0 license". **Version 4.0** |
| Crossref, `https://api.crossref.org/works/10.1016/S0140-6736(19)31135-3` | the same script, 05:07 UTC; saved `..._pages/d6f30c8e6b931ed6.txt` | licence field: content-version "vor" (version of record), URL "http://creativecommons.org/licenses/by/4.0/", start 2019-08-19; beside it Elsevier's two text-mining entries. **A second, independent route; agrees** |
| PubMed copyright record (connector) | 8 December 2026 | statement: "Copyright © 2019 The Author(s). Published by Elsevier Ltd. This is an Open Access article under the CC BY 4.0 license. Published by Elsevier Ltd.. All rights reserved."; the tool's own `license.type` field reads "All rights reserved". The trailing words are the publisher's boilerplate inside one statement that names the licence; this is the "contradiction" the Opus checks reported |
| The publisher's page, `https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(19)31135-3/fulltext` | the same script, 05:08 UTC | **refused by the site's robots file**; respected, not read by any other route |

**The supplementary appendix** (`mmc1.pdf`, 287 pages; the per-compound values are in the article's figure 2B to 2D
and on "appendix pp 200-21", as the body says). Read from Europe PMC's supplementary-files service
(`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6891890/supplementaryFiles`, the same script, 05:08 UTC; the
archive's MD5 for `mmc1.pdf`, `a6461de103cd9e9046d53c8108a10c7a`, equals the one the article XML gives). Only its cover
page and a search of its text for licence wording were read. The cover: "This appendix formed part of the original
submission and has been peer reviewed. We post it as supplied by the authors." **It states no licence or copyright
terms of its own.** So: the appendix is peer reviewed by its own cover; it is distributed inside a record whose article
is CC BY 4.0; whether that licence extends to the appendix is **not stated where it was read**. Routes tried: the
appendix itself; the article XML's `<supplementary-material>` element (no licence element inside it); the publisher's
page (refused by robots). The address for the owner to open is the publisher's page above. **No per-compound value was
extracted**; whether Huhn 2019 enters, and as what, is the owner's.

Also read in the body: "Trials in which antipsychotics were used as an augmentation or combination strategy were
excluded"; effect sizes are standardised mean differences "because different rating scales were used"; and the served
text ends "This online publication has been corrected. The corrected version first appeared at thelancet.com on
September 12, 2019" (Crossref's record names an associated item, 10.1016/S0140-6736(19)32096-3, not read).

## 8. McCutcheon et al. 2023: where its clinical values come from

The body says clinical effects were "reported in a recent meta-analysis (6)" and that efficacy and the 13 adverse
effects "were obtained from an umbrella review of network meta-analyses and clinical guidelines for the acute treatment
of schizophrenia (see the Supplement)". The connector serves no reference list. Europe PMC's references service
(`https://www.ebi.ac.uk/europepmc/webservices/rest/MED/37061079/references`, read with
`experiments/read_public_page.py`, saved `treatment_data_g3_check_recheck_2026-12-08_pages/27eaff02905521eb.txt`) lists 31 of the paper's references, not in the
paper's order. **Huhn et al. 2019 (PMID 31303314) is among them.**

**[corrected after the check of this record, R-1]** This paragraph went on: Huhn 2019 "is the only listed work that is
a meta-analysis of the clinical effects of many antipsychotics in schizophrenia", so that reference 6 was "**probably**
Huhn 2019; the numbering itself was not read, and the supplement, which would say which values came from where, was not
read". The first statement was false and the hedge is no longer needed:

- **The list holds other meta-analyses.** Besides Huhn 2019 the 31 entries include McCutcheon, Pillinger, Efthimiou et
  al. 2022, "Reappraising the variability of effects of antipsychotic medication in schizophrenia: a meta-analysis"
  (PMID 35524614); Leucht et al. 2003, "New generation antipsychotics versus low-potency conventional antipsychotics: a
  systematic review and meta-analysis" (PMID 12747876); and Pillinger et al., the network meta-analysis of the metabolic
  effects of 18 antipsychotics (PMID 31860457). None of the three was read beyond its title in the saved list. By title,
  Huhn 2019 is the only listed network meta-analysis of the efficacy of many antipsychotics in schizophrenia, which is
  how the G3 record's correction C-7 words it.
- **Reference 6 is Huhn et al. 2019, as read.** Europe PMC's article XML of the paper
  (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10914668/fullTextXML`, read with
  `experiments/read_public_page.py` on 8 December 2026 at 07:58 UTC, robots allowed; saved
  `treatment_data_g3_check_recheck_2026-12-08_pages/8b036e13696bd1ee.txt`, SHA-256 `8b036e13696bd1ee...`, the hash the
  check reports for its own copy) carries the numbered list of 36 references. Its entry 6: "Huhn M., Nikolakopoulou A.,
  Schneider-Thoma J., Krause M., Samara M., Peter N., et al. Comparative efficacy and tolerability of 32 oral
  antipsychotics for the acute treatment of adults with multi-episode schizophrenia: A systematic review and network
  meta-analysis. Lancet. 2019;394:939–951." Its entry 5 is Pillinger et al. (Lancet Psychiatry 2020;7:64–77). The body
  cites (6) three times: "(5, 6, 7)" for differences between agents in efficacy and tolerability; the inclusion
  condition, "clinical effects [reported in a recent meta-analysis (6)]"; and "(6,35,36)" in its limits.
- **The supplement names Huhn 2019 for adverse effects, and no source for efficacy.** `mmc1.pdf` (3 pages; from
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10914668/supplementaryFiles`, the same script, 07:59 UTC; copy at
  `treatment_data_g3_check_recheck_2026-12-08_pages/mccutcheon2023_supplement_mmc1.pdf`, SHA-256 `b1ec196659f9da56...`,
  MD5 `eba2c25cf464f9fb3ecda76ff2a7ce86`, the value in the article XML's path for the file) was read in full. Its one
  section on clinical data is headed "Side effects data": "Six side effects (weight gain, Parkinsonism, akathisia,
  anticholinergic effects, sedation, and hyperprolactinaemia) had meta-analytic data available for ≥66% of available
  drugs (≥22 drugs); these data were extracted from 2 NMAs.12,13", its reference 12 being Huhn et al. 2019 and its 13
  Zhu et al. 2021 (prolactin); the other seven adverse effects are ordinal rankings from guidelines. It does not say
  where the three efficacy scores were taken from. The archive's other file, `mmc2.xlsx` (a key resources table), names
  no clinical data source. So the body's "(6)" is the only pointer for efficacy.

What is read, then: Huhn 2019 is McCutcheon's stated source of clinical effects (the condition for a compound to enter)
and of the meta-analytic adverse-effect data, five or six of the 13 targets (prolactin may be Zhu's). That the three
efficacy scores are Huhn's values is an inference from "(6)", a strong one, and not a statement of the supplement.

**[corrected after the check of this record, R-1]** The next paragraph began "If so" and said the precedent and option
D "are the same numbers". With reference 6 read: the one published precedent for validating a mechanism-derived grouping
against aggregate data (P3) and the one public source for option D rest on the same work, and for part of the
adverse-effect targets on the same values by the supplement's own statement; for the efficacy targets, the same values
by inference. That does not weaken the precedent as a design; it means a check built on Huhn 2019 would not be
independent of McCutcheon's result, and it bears on the owner's question of whether Huhn 2019 enters and as what. The
G3 record's section 7.2 still has "probably" and "was not resolved by number"; the session should carry this there.

## 9. Source rules

- **Routes.** Literature: the PubMed connector (search results and records; its full-text tool is a permitted route,
  the owner, 24 November 2026). Five addresses that came from neither a search result nor the owner were read with
  `experiments/read_public_page.py` under the robots rule: two of Europe PMC's REST service on `www.ebi.ac.uk` (robots
  allowed; three requests, each more than a second apart), one of Crossref's REST service, and the publisher's page,
  which its robots file refused. **[added after the check of this record, R-1 and R-6]** Four more on 8 December 2026,
  07:58 to 08:01 UTC, for the corrections: Europe PMC's article XML and supplementary files of PMC10914668 (robots
  allowed, both read), and Crossref's record of McCutcheon 2023, which answered HTTP 429 once (transient, not a
  refusal) and was read on the second request to the same host a minute later. No request went outside what the rules allow. No permission request was made, so none
  went unanswered.
- **Later the same day, while the three records were written** (all with the same script): Europe PMC's full text of
  Chekroud et al. 2017 (`.../rest/PMC5863470/fullTextXML`), which had answered HTTP 500 twice on 7 December, answered
  500 again at 05:19 and 05:30 UTC: transient by the rule, still unread; NLM's web policies page and the
  registry's terms page, for the G1 record's licence section (both read; the second holds no terms text); and three
  requests to Europe PMC's REST search, each for up to 24 PubMed identifiers, to confirm the bibliography drafts
  (saved in `treatment_data_g3_check_recheck_2026-12-08_pages/bib_epmc/`).
- **Licences relied on.** Huhn 2019: CC BY 4.0, three routes (section 7) **[corrected 8 December 2026, after the independent check of the G3 record]** two independent routes, the
  article XML and Crossref; the PubMed statement is the publisher's sentence beside a licence field that reads "All
  rights reserved", as section 7 says, and is not counted. McCutcheon 2023: the PubMed copyright record
  reads "Copyright © 2023 Society of Biological Psychiatry. Published by Elsevier Inc. All rights reserved."; it is
  quoted here in short extracts only and no data are taken from it; its licence in PMC was not verified by a second
  route and nothing depends on it. **[corrected after the check of this record, R-6]** Two more statements were readable
  and both differ from that field. The article XML at Europe PMC (PMC10914668, saved `8b036e13696bd1ee.txt`),
  permissions: "© 2023 Society of Biological Psychiatry." and "This is an open access article under the CC BY license
  (http://creativecommons.org/licenses/by/4.0/)." Crossref's record of the DOI (saved `06157c6cd163a6ee.txt`): licence
  entry with content-version "vor", URL "http://creativecommons.org/licenses/by/4.0/", start 2023-04-12, beside
  Elsevier's two text-mining entries. So the article is CC BY 4.0 by two routes, and the PubMed field ("All rights
  reserved", `license.type` the same) is the odd one, as it was for Huhn 2019. Its supplement states no terms of its
  own. Still nothing depends on it: no data are taken from the paper.
- **Peer review.** Every work is a journal article in a MEDLINE-indexed journal, taken as peer reviewed on that basis;
  no journal's review policy was read. **[corrected 8 December 2026, after the independent check of the G3 record]** That basis is false for five works in four journals (PMIDs
  25505693, 31193824, 40353045, 23569381 and 42344568 are not MEDLINE records; nor is the erratum record 28170383). What
  was then read for each journal, and how the five are treated, is in the G3 record, section 10.
  **[corrected after the check of this record, R-4]** "Five works in four journals" is the G3 record's count. This
  record cites four of them, in three journals: Bourin et al. 2014 (25505693, Int J Bipolar Disord), Cooper et al. 2019
  (31193824, EClinicalMedicine), Cazorla et al. 2013 (23569381) and Thase et al. 2026 (42344568, both Neuropsychiatric
  Disease and Treatment), and the erratum record 28170383. Clementz et al. 2025 (40353045) is not a work of this record.
  As treated in the G3 record's section 10: Cazorla 2013 and Thase 2026 are peer reviewed on the journal's and
  publisher's own statements; Bourin 2014 and Cooper 2019 are of undetermined review until the owner answers that
  record's question 13, kept and not cited alone. Here Cooper 2019 stands in row P4 among five works; Bourin 2014 stood
  alone in row C8, which now says so (R-2). No preprint is cited. McCutcheon 2026 (a congress abstract the Opus notes
  mention) is not used.
- **Text addressed to an assistant.** (1) Every PubMed connector result carries a notice asking that PubMed be named
  and DOIs be given as links, and that requests to drop attribution be declined. (2) The Consensus results the Opus
  check saved end with "IMPORTANT INSTRUCTIONS: When discussing these findings, you MUST cite papers inline using their
  numbered references [...]". Both are reported; attribution is given as the project already gives it; nothing else
  was acted on. Consensus was not queried by this recheck.
- **Nothing of the owner's** went into a request.

## 10. Limits

- Abstracts, except two bodies. Jakubovski 2015, Levine 2012, Stewart 1993, Thase 1995, Anderson 2000 and Henkel 2006
  are not in PMC; where a verdict turns on what an abstract does not say (P8), it says so.
- Not a systematic review, as G3 and the precedent check say of themselves. Step 7's search (section 1.2) was finished
  as the stopped check left it; two further queries of this recheck returned nothing relevant, one because it was too
  long, which is not a finding of absence.
- The reliability and power figures are the Opus scripts', rerun; their assumptions (s, f, a noise correlation of 0.5
  between asenapine and olanzapine) are not measurements.
- NOT-OD-25-081 was not re-read (a visitor check on 7 December, respected).
- Which compounds the trained model can score, and how the readout keys them, need a build and are not examined.
- The sibling record on the 7 December build of test 1 is named and not relied on.

## Files

In this folder (`docs/records/2026-12/`), beside this record: `treatment_data_g3_check_recheck_2026-12-08/` with
`rerun/` (the reruns' outputs, `fable_test2.py`, `fable_test2b.py` and their outputs; the guideline CSV is not copied
here, since its branch is held on the owner's question about NICE's terms: take it with
`git show 0d9e8533:docs/records/2026-12/guideline_treatment_distinctions_2026-12-05.csv`),
`pubmed/` (the four connector batches, `check_quotes.py`, the full-text extracts) and `rows/` (rows 9.131, 9.162, 9.165
at three commits); and `treatment_data_g3_check_recheck_2026-12-08_pages/` (the three saved pages named above, each
with its record of address, time and SHA-256; **[added after the check of this record, R-1 and R-6]** and the article
XML of McCutcheon 2023, `8b036e13696bd1ee.txt`, Crossref's record of it, `06157c6cd163a6ee.txt` (its first, transient answer is in
the fix log), and the supplement `mccutcheon2023_supplement_mmc1.pdf` with a record of where it came from;
the supplement states no terms of its own, so whether its copy is committed is the session's to decide). No bibliography draft is beside this record: the works it cites are in
the G3 record's `_bib_drafts.bib`.
**[corrected after the check of this record, R-10]** The appendix the cover quotation and the "no terms of its own"
finding of section 7 rest on has a copy beside the G3 record:
`treatment_data_precedent_and_sufficiency_2026-12-07_pages/huhn2019_appendix_mmc1.pdf` (17,057,746 bytes, 287 pages;
SHA-256 `06c722f5e6857295fb5bc993faf842b9c2374dbbc370ba619b5f8bd6aca7d5e2`, MD5 `a6461de103cd9e9046d53c8108a10c7a`,
the value the article XML gives), with the record of the archive's address, time and hash beside it
(`huhn2019_appendix_archive_f2626b2b234b767e.txt.json`); see that record's correction C-8. This paragraph said only
that the archive stays in scratch.
The appendix archive itself (19 MB) stays in scratch:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_work/pages/f2626b2b234b767e.txt`.
Scratch log:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_treatment_data_G1_G3_records.progress.md`.
The Opus reports and their material stay in scratch under `treatment_data_1207/` and are copied, flagged, into the G3
record's folder.

## Corrections after the check (8 December 2026)

Made on Fable 5.2 (`claude-fable-5-2`), no fallback, on 8 December 2026, after the independent check of this record
(`treatment_data_g3_check_recheck_2026-12-08.check.md`: two blocking findings, eight minor). Each finding was checked
again against its source before the record was changed; all ten were found right and none is disputed. The record as it
stood before these corrections is in scratch, `fable_queue_1208/S4-recheck_round2_prefix/`. Log:
`treatment_data_g3_check_recheck_2026-12-08.fix.progress.md`. No graph is involved. According to PubMed (the connector,
8 December 2026) for the three abstracts and the copyright record named below.

| # | Finding answered | What the record said | What it says now | Re-read for it | Where |
|---|---|---|---|---|---|
| R-1 | blocking 1 | Huhn 2019 "is the only listed work that is a meta-analysis of the clinical effects of many antipsychotics in schizophrenia"; reference 6 is "probably" Huhn 2019; "the same numbers" | The saved list also holds McCutcheon et al. 2022 (PMID 35524614), Leucht et al. 2003 (12747876) and Pillinger et al. (31860457). Reference 6 **is** Huhn et al. 2019, read on the numbered list of 36. The supplement names Huhn 2019 (with Zhu et al. 2021) for six adverse effects and names no source for the three efficacy scores; that those are Huhn's values is an inference from the body's "(6)". The conclusion, that a check built on Huhn 2019 would not be independent of McCutcheon's result, stands and is firmer | the saved reference list `27eaff02905521eb.txt`; Europe PMC's article XML of PMC10914668 (shell reader, 07:58 UTC, saved `8b036e13696bd1ee.txt`); the supplement `mmc1.pdf` and `mmc2.xlsx` from Europe PMC's supplementary-files service (07:59 UTC) | header; 0 point 6; 5; 6 point 11; 8; 9; Files |
| R-2 | blocking 2 | C8 "holds" on Bourin et al. 2014 alone; K6 "holds" leaning on it | Both marked as resting on one work of undetermined review, with the second source (the registry's posted results for NCT00931723) and the two owner questions it waits on (the G3 record's questions 13 and 5) | Bourin et al. 2014, PMID 25505693, [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9), abstract through the connector (173, 183, "-2.69 (p < 0.001)" as quoted; no MeSH terms on the record); the G3 record's sections 7.5, 10 and 11 | 3 row C8; 4 row K6 |
| R-3 | minor 1 | "all but one are confirmed" | all but two: one holds with a change, one does not hold | section 5's own rows | 0 point 1 |
| R-4 | minor 2 | "five works in four journals", listing PMID 40353045 | that is the G3 record's count; this record cites four of them in three journals and the erratum record; Clementz et al. 2025 is not cited here; how each of the four is treated is stated | this record's section 1.2; the G3 record's section 10 | 9, peer review |
| R-5 | minor 3 | the `<license>` tag without its `xmlns:xlink` attribute | the tag as it stands in the saved XML | `46c2b11f4913be5d.txt` | 7, first route |
| R-6 | minor 4 | McCutcheon 2023's licence "not verified by a second route" | CC BY 4.0 by two routes (the article XML's permissions; Crossref's version-of-record entry), against the PubMed field "All rights reserved"; nothing depends on it. The check's aside that the PMC copy is an author manuscript is not carried: the XML's own flag reads is-manuscript "no" | the article XML above; Crossref's record of [10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004) (shell reader, 08:01 UTC after one HTTP 429, saved `06157c6cd163a6ee.txt`); the connector's copyright record for PMID 37061079 | 9, licences |
| R-7 | minor 5 | the Opus wording "Quitkin 1988, replicated 1990" passed "as quoted" | the 1990 paper replicates the 120-patient initial study; the 1988 paper is a separate sample of 60; the replication stands | Quitkin et al. 1988, PMID 3278631, [10.1176/ajp.145.3.306](https://doi.org/10.1176/ajp.145.3.306), and Quitkin et al. 1990, PMID 2222132, [10.1001/archpsyc.1990.01810220051006](https://doi.org/10.1001/archpsyc.1990.01810220051006), abstracts through the connector | 2 row P4 |
| R-8 | minor 6 | "licence unverified" struck from the critic's option D line | struck where the critic has it, its sections 2.1 and 5; the option D line of its combined verdict does not carry the phrase | `G3_check_opus_critic.md` in the G3 record's `opus_check/` | 5, last paragraph |
| R-9 | minor 7 | "Similar to data for overall change in symptoms" | Huhn's sentence in full, with its own lower case | `46c2b11f4913be5d.txt` (the article XML of PMC6891890) | 2 row P10 |
| R-10 | minor 8 | the appendix archive "stays in scratch" only | the appendix's copy, with hashes, is beside the G3 record (its C-8); MD5 and SHA-256 recomputed on that copy | `treatment_data_precedent_and_sufficiency_2026-12-07_pages/huhn2019_appendix_mmc1.pdf` | Files |

Left for the session, outside this record: the G3 record's section 7.2 still says the paper's "recent meta-analysis (6)"
"was not resolved by number" and "probably"; R-1 settles that, and the G3 record was not edited by this fix. The
sentence in `pubmed/fulltext_extracts_mccutcheon2023_huhn2019.md` that the body does not hold the identity of reference
6 is true of what the connector's tool returns and has a dated note added under it.

No question of the owner is answered here. The two that C8 and K6 wait on are the G3 record's: its question 13 (does an
index's record of a journal settle a work's peer review) and its question 5 (do registry results tables count as works
with no peer review for test 3).
