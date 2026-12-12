# Recheck of the corrections to pass SAT-C (`saturation_km_class_and_binding_steps_2026-12-12.md`)

12 December 2026. Research, on Fable 5.2 (`claude-fable-5-2`). This recheck reads the record as corrected (570 lines,
all), the two checks (`...check.md`, `...mech.md`) and the fix log (`...fix.progress.md`), re-reads the code and the
saved sources the six blocking findings turn on, redoes the arithmetic, and tries the open routes once. It edits
nothing but this file and its log (`...recheck.progress.md`). No graph was read: no v5 graph exists on this machine,
and every statement about the graph is a reading of the code in this worktree on 12 December 2026.

**Verdict: none of the six findings is still blocking.** Four are met outright (1, 2, 5, 6). Two are met in wording
with the direct measurement still owed (3, 4); for 3 the fix log's answer holds, for 4 it holds only in part, because
one route the log calls closed is open. Six non-blocking corrections are listed in section 3.

## 1. Finding by finding

| # | Finding | Verdict | Basis |
|---|---|---|---|
| 1 | mechanical B1: ATP and NAD+ assigned to `cofactor_edges.py` and `cosubstrate_of` | **Met** | Record lines 181-183, 268 and 385 now agree with the code, re-read here: `cofactor_edges.py` docstring lines 6-8 (carriers "are not currency"), name list lines 48-62, pair clause lines 124-129 (skips `is_currency`); `tag_currency_metabolites.py` lines 50-51 (atp, nad, nadh, nadp, nadph); the encoder's docstring lines 38-40 ("receive the response but do not pass it on"). The carriers named in the row are the code's. The saturation reading is withdrawn for the row and e marked not settled, which is the right answer to the question the mechanical check left open: the sources measured ATP, NAD+ and NADPH only (Bennett; Park) |
| 2 | mechanical B2: short answer 4 against the 4.2 table; "five additions" | **Met** | All 26 rows of the table fall in exactly one of short answer 4's five groups, and the group matches the row's class and form cells (checked row by row). The ligand edge is split (receptor one step, channel series). The Readings now count seven additions, `sequesters` and `g_alpha_regulates_effector` among them. 9.81 note (3) re-read (`docs/open_decisions.md` line 201): it already names compound `targets` and `binds` as saturated at the input, so seven is the right count |
| 3 | substance B1: the floor of 0.53 mixes two metrics | **Met in wording; the log's answer holds for the unread direct figure** | Kroll's saved text line 82 re-read: 4.1 and 3.4 are one metric. Record lines 30-33, 92-94, 106, 115-125, 142, 465-469 keep the metrics apart, give the measured pair first and mark 0.70 inferred at each use. Arithmetic redone: 0.81 x log10 3.4 / log10 4.1 = 0.7025 (5.04-fold); 0.89/0.70 = 1.27 and 1.01/0.70 = 1.44; the 0.70 row of 3.3 reproduces to the printed digits. My own cross-check (inferred): if the mean fold deviation is 10 to the mean absolute log error, a normal error shape carries 3.4-fold to 0.67 and the model's own ratio to 0.70, so 0.67 to 0.70. ENKIE's Table S1 is still unread after four routes (section 2) |
| 4 | substance B2: "substrate median, residual 8-fold" labelled measured | **Met in wording; the log's answer holds in part** | Kroll lines 31, 38, 52 (gradient boosting on fingerprints, MSE 0.83 and 0.80) and line 78 ("substrate-specific statistical models of Borger and colleagues [6], which resulted in an overall MSE = 1.02") re-read; both added quotations are word for word. The record labels the 8-fold a structure model and a proxy, gives 8 to 10-fold, and says in short answer 1, 3.2, 3.5 (A), section 6 item 10 and question 1 that the median's own residual is measured by no source read. The 1.01 row of 3.3 and the wrong-side fractions reproduce (7.5% and 24.9% at 0.89; 10.3% and 27.6% at 1.01). **But the route to Kroll's tables is not closed**: section 2 |
| 5 | substance B3: four one-step relations do not take note (2)'s map | **Met** | D4 re-derived and checked against the direct ratio over 10,000 draws (largest difference 7e-14); its ceiling I0/K and the competitive gain -(I0/Ki)/(1 + I0/Ki + S0/Km) checked (9e-10 by finite difference); D5 checked by finite difference away from r = 1 (1e-7 relative). The form column is on all 26 rows. Metabolite `inhibits` now reads gain of magnitude 0.5 or below (line 270, and line 179 in 3.4), which is what Park's "near or below K_i_" gives. `sequesters` is falling in the carrier; `clears` holds its constant on the target; `product_opposes` is limited to its binding term and says no source was read. Question 5 no longer offers the four for note (2)'s map |
| 6 | substance B4: short answer 4 contradicts the table | **Met** | As finding 2. `g_alpha_regulates_effector`, `product_opposes` and `redox_capacity` are with the one-step relations in the short answer, the table, the Readings and question 5; `oxidatively_modifies` and protein-protein `binds` are in a group |

## 2. Routes tried in this recheck (one try each; pages in scratch `fable_queue_1212/SAT-C_recheck_pages/`)

- **Kroll's repository is reachable by its raw-file host.** `raw.githubusercontent.com/AlexanderKroll/KM_prediction/
  master/README.md` answered HTTP 200 at 19:36:36 UTC (sha256 6244d815...). It names the tables:
  `datasets/splits/training_data.pkl` and `test_data.pkl`. The second answered HTTP 200 at 19:37:20 UTC with a Git
  LFS pointer (134 bytes; the object is 109,603,563 bytes). The fix log's two 403s were from `github.com` and
  `api.github.com`. I did not fetch the object: the LFS endpoint was not tried, the file is a 110 MB pickle from a
  third party (to be read with a restricted loader, not a plain load), and the leave-one-out median is a measurement,
  which is engineering and outside this brief. So the median's residual is still not measured, and what is wrong is
  only the record's statement that the repository was closed.
- **ENKIE Supplementary Table S1: still unread.** Europe PMC's archive for PMC11588206 answered this time (HTTP 200,
  19:36:39 UTC; the fix pass's timeout was transient) and holds what the record says: a figure and one LaTeX auxiliary
  file. The auxiliary file carries Table S1's caption ("For group-level effects ... we report the standard deviation
  of the effect distribution, which is also the root-mean-square effect size") and no numbers. A route the fix pass
  did not name: the bioRxiv preprint of the same work (doi 10.1101/2023.03.08.531697, Europe PMC PPR627098, found by
  Europe PMC's search). Its full text at Europe PMC answered HTTP 500 twice (19:37:54 and 19:38:56 UTC; transient, to
  be repeated); Europe PMC holds no supplementary files for it; bioRxiv's supplementary page answered HTTP 403 (a
  refusal, respected). zenodo.org's search is disallowed by its robots file (respected). With the publisher's 403 of
  the fix pass, the table is unread after four routes; the owner's PDF of the supplement is the remaining one.

## 3. Non-blocking corrections (for the session; none changes a short answer or a question's substance)

1. **"Closed to this machine" (lines 198-199, 450-451, 503).** The raw-file host serves the repository; the tables
   are Git LFS objects. Question 9 should not ask the owner for a route to Kroll's repository before the LFS object
   has been tried; the leave-one-out median can then be queued as engineering.
2. **Borger 2006 in section 8** still says "each claim cited to it here is also carried by Kroll et al. 2021". After
   the correction that is no longer so in the sense the standing rule needs: line 102 says, correctly, that Kroll's
   1.02 repeats Borger and is not a second measurement, and the 10-fold end of the range in short answers 1 and 2 and
   question 1 rests on Borger alone. Its review status is "not checked" (a conference series). Until the check is
   made the upper end should be read as resting on one source of unchecked review; the lower end (8-fold) and every
   conclusion drawn stand without it. The section 8 sentence needs the same wording as line 102.
3. **The preprint route for ENKIE's supplement** (section 2) belongs in section 6 item 1 and question 9, with the two
   transient answers on the retry list.
4. **D4 and D5 have no saved check beside the record.** Section 9 says the derivation script covers D1 to D3; the
   checks of D4 and D5 are in the fix log (step 5) and repeated here (progress log, step 4). A few lines added to the
   derivation script and its output, and the 0.70 and 1.01 rows to the `_e_error` script, would put them on disk
   with the others (engineering).
5. **The caveat on 0.70 is in the fix log but only half in the record.** Line 106 states the one-shape assumption.
   It does not state that Kroll's 3.4-fold compares one measurement with the geometric mean of the others, while
   the 4.1-fold compares predictions with those geometric means, so the two are not errors against one kind of
   target. The measured pair is given first everywhere, so nothing rests on it.
6. **Two prose lines are 119 characters** (130 and 235), one over the wrap of 118.

The non-blocking findings of the two checks that the fix pass did not take up (substance N1 to N14, mechanical N1 to
N10) were outside this recheck's brief as well and stay owed, as the fix log says.

## 4. What was re-read and recomputed

- Code (read-only, this worktree): `mechanistic_pathway_learning/graph/cofactor_edges.py`,
  `tag_currency_metabolites.py`, `build_physiology_graph.py` (lines 220, 313-319), the entry-node module (lines 13,
  18, 80-82), `redox_pools.py` (line 24), `oxidative_regulation.py` (lines 8-10), and the docstring of
  `mechanistic_pathway_learning/models/linear_response_encoder.py` (lines 38-45).
- Decision text: 9.81 note (3), `docs/open_decisions.md` line 201.
- Sources, in the pass's saved texts (`SAT-C_text/`): Kroll et al. 2021 lines 31, 38, 51, 52, 78, 82; Park et al.
  2016 (the inhibitor sentence); ENKIE (the two sentences pointing to Supplementary Table S1).
- Arithmetic: every sigma and fold of 3.2, all five rows of the 3.3 table, the wrong-side fractions, the 1/e² ratios,
  D4, the competitive gain and D5. All hold to the printed digits.

Model: Fable 5.2 throughout; no fallback and no reply stopped by a classifier.
