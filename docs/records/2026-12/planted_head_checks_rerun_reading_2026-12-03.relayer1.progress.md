# Progress log: re-reading the planted head checks rerun after the layer-1 rerun

A research pass on Fable (claude-fable-5-2), 3 December 2026, in the worktree at commit 076cf76 of branch
`planted-head-checks-rerun`. It appends after every comparison or script run. The result goes in a dated addition at
the end of `planted_head_checks_rerun_reading_2026-12-03.md`; new scripts are `relayer1_*.py` in
`planted_head_checks_rerun_reading_2026-12-03/`.

- Step 0. Read the record (sections 0 to 8), the build log's entry of 3 December (fixes d35a3f4, 384dbcf, rerun
  076cf76) and the old scripts. Plan: (a) extract the old JSON from commit 9fa9515 to the scratchpad and compare layer 1
  old against new, fit by fit; (b) rerun q4, q4b, q4c, q5, q6, q3b and the layer-1 lines of q2 on the new JSON;
  (c) read the new page's layer-1 tables and convergence table; (d) write the addition.
- Step 1. Old JSON written from commit 9fa9515 to the scratchpad (`relayer1/old.json`); new JSON is the page's at
  076cf76. The 756 layer-2 and check-B records are identical in the two (compared as Python objects), so sections 1 to
  3 and 7 can change only where they cite layer 1. New static records add `joint_fit_convergence` and
  `gain_planted_below_by_strength`. Wrote `relayer1_common.py` and `relayer1_rerun_old_scripts.sh` (runs an old q
  script against a chosen JSON). Outputs kept in the scratchpad as `q4.old.txt`, `q4.new.txt` and so on.
- Step 2. q4 on old and new. Old reproduces the record's table (148/23/37 for a at 300, 86/6/3 reference, etc.). New
  kept counts (0.9 / 0.3 / chance), 300 then 1200: a 147/31/37, 173/58/15; log_symptoms 128/13/22, 172/52/8;
  subset_code 136/16/30, 173/57/19; reference 86/6/2, 168/26/1; arcsine 89/5/1, 166/25/1; P_kept min 73/3/0,
  157/13/0; harmonic 73/3/0, 157/16/0; no number cost 104/8/8, 172/43/2; data-chosen 147/30/63, 174/60/24.
  So the reference now admits 1 chance link at 1200 (was 0) and 2 at 300 (was 3); a keeps 8 more 0.3 links at 300.
  Gains: 0.9 median 6.84 (was 6.71) at 300, 28.03 (27.91) at 1200; 0.3 median 0.61 (0.52) and 2.10 (1.93); best
  unplanted gain 7.21 (7.95) at 300, 7.37 (6.59) at 1200. 0.9 links under 1 nat: 15 and 3 (were 15 and 2), all 3 at
  1200 on a symptom with 4 others. Paired: log_symptoms against log_candidates 10/10 on both at 300 still; a against
  reference 10/10 on 0.9 and chance at 300, 10/10 on 0.3 at 1200, chance 9 worlds; P_kept against P_cancels more 0.9
  out in 6 worlds at 300 (was 8), more 0.3 out in 7 at 1200 (same). Next: q4b, q5, q6 outputs.
- Step 3. q4b on old and new (flat-threshold frontier, pooled). New frontier at 0 chance links: 84 of 178 and 5 of
  155 at 300 (were 79 and 3); 165 and 26 at 1200 (were 168 and 29). At 13 chance links: 113 and 12 at 300 (122, 13);
  173 and 55 at 1200 (173, 56). Arm against flat threshold at equal chance links: -17 to +7 at 300 (unchanged range,
  different arms), at 1200 -3 to +2 except the four log_candidates arms (-17 to -21): the reference now admits 1
  chance link and the flat threshold at 1 chance link sits below a single outlying chance gain (7.37, next 4.8..), so
  that comparison is one link's doing. corr(R, gain) 0.08 and 0.04; R medians 1.30/1.58 (0.3 planted / unplanted) at
  300. Next: frontier at 1 and 2 chance links to check the outlier.
- Step 4. q5 on old and new (evidenced negatives). New at 2 chance links, used / as unlabelled / observed:
  300 eps 0.1 89/74/162 (worlds +5/-3); 300 eps 0.3 113/94/162 (+7/-2); 1200 eps 0.1 212/188/241 (+8/-2); 1200 eps 0.3
  207/188/241 (+9/-0). Old: 85/77, 113/76, 212/187, 208/154. So with the baseline's propensity corrected the eps 0.3
  difference falls from 37 to 19 at 300 and from 54 to 19 at 1200; the baseline no longer falls from eps 0.1 to 0.3
  (188, 188 at 1200; 74 to 94 at 300). By sharing, new, used/unl/obs: 300 eps 0.1: 47/42/57, 33/26/79, 9/6/26;
  300 eps 0.3: 49/48/57, 51/38/79, 13/8/26; 1200 eps 0.1: 74/72/79, 101/86/113, 37/30/49; 1200 eps 0.3: 74/74/79,
  96/90/113, 37/24/49. At 0 chance: 57/52 (+3/-0), 85/68 (+7/-1), 179/164 (+5/-2), 186/166 (+6/-2). Joint fit
  iterations now 5281 to 66064 (old 2000 cap in 19 of 20). Next: check the stored propensity, then q6.
- Step 5. q6 on old and new (not determinable, cut-off 0.05, half_exp). New, fitted: all 192 per world 159 to 168
  (oracle) and 171 to 179 (mimic) at 300; 153 to 161 and 165 to 174 at 1200. 0.9 links 28 and 49 at 300 (unchanged), 2
  and 6 at 1200 (unchanged); 0.3 links 115 and 139 at 300 (were 118, 143), 70 and 105 at 1200 (69, 107). Truth rows for
  planted links unchanged (1, 97, 58, 155; 0, 19, 1, 120). Reference price, fitted mimic: 300: 94 open, 78 closed,
  1748 not determinable (were 95/71/1754); 1200: 195/33/1692 (192/37/1691). Cut-off 0.25 fitted mimic: 15/104 at 300,
  3/65 at 1200 (0.9/0.3). Original price at 300: 147 kept, 129 open in three-state, so 18 open links with a high floor
  (was 19). Next: read the page's layer-1 section; write relayer1_compare.py (fit-by-fit old against new: losses,
  convergence, gains, R, module number costs, drift, the layer-1 lines of sections 2 and 3, 8.10).
- Step 6. Read the new page's layer-1 section (lines 61 to 160) and wrote and ran `relayer1_compare.py` (output in
  the scratchpad, `relayer1/compare.txt`). What it showed:
  - Losses: the better joint fit is 90.49 nats below the planted loss on average at 300 (old 87.37) and 80.63 at 1200
    (old 77.41); convergence bought 3.1 and 3.2 nats on average (0.8 to 6.8 by world).
  - The gap between the two starts did not close: mean 2.95 nats (greatest 7.11) at 300, 5.50 (greatest 14.93, worlds
    6 and 7) at 1200; old 2.78 (5.62) and 4.88 (13.73). The neutral start is the lower in 4 and 2 of 10 worlds. So the
    two starts end at different points although both "converged"; 27 of the 40 stopped by the loss-change rule and 13
    by L-BFGS-B's own.
  - Convergence: 99 of 100 converged; the one at the cap is with_reach_step, world 9, 1200 (not one the layer is read
    at).
  - Gains link by link: correlation old/new 0.998 (300) and 0.9999 (1200); mean change +0.04 to +0.08 on planted
    links; more than 1 nat on 4+6+10 links at 300 and 2+4+9 at 1200 (0.9 / 0.3 / unplanted), more than 2 nats on 7
    links at 300 and none at 1200. Greatest unplanted gains: 300 old 7.95, 7.19, 7.08 new 7.21, 7.15, 6.90; 1200 old
    6.59, 4.82 new 7.37, 5.86, 4.93. Best chance gain per world mean 5.88 (was 5.70) and 4.47 (4.26).
  - Flat threshold at a's price: 0.3 links kept 23 to 31 at 300 (8 entered, none left), 54 to 58 at 1200.
  - New frontier: 0 chance links 84/5 at 300, 165/26 at 1200; 1 chance link 84/5 and 171/40; 2: 89/5 and 172/44.
  - R: changed by more than 0.5 nats on 19 and 5 of 1920 links; medians 1.70/1.30/1.58 at 300, 2.35/1.77/2.45 at
    1200 (0.9/0.3/unplanted); corr with gain 0.08, 0.04.
  - Module numbers: mean P_cancels 16.27 (was 8.41) and P_kept 21.78 (13.92) at 300; 18.76 (6.79) and 25.66 (13.69) at
    1200. Median per module 6.65 and 7.08 (old 6.31 and 6.80); greatest 186.68 and 1211.06 (old 38.00, 16.32). Over 20
    nats: 37 and 18 of 160 modules; over 50: 9 and 4 (in 5 and 4 worlds); mean without those over 20: 7.49 and 7.34.
    Modules over 50 nats have 0.44 and 0.25 planted 0.9 links on average against 1.21 and 1.22 for those under 20
    (6 of 9 and 3 of 4 have no 0.9 link). Gains on links of the over-20 modules moved by 0.10 and 0.17 nats in mean
    absolute value against 0.06 and 0.04 elsewhere.
  - 8.10 counts: under 0.1 nat 63 (8; 55) and under 1 nat 109 (15; 94) at 300; 27 (0; 27) and 59 (3; 56) at 1200.
  - Evidenced negatives: stored propensity 0.5 (used), 0.55 and 0.65 (as unlabelled). The used arm's totals moved a
    little with the refit (56/85/112 to 57/89/112 etc.); observed 111/162/186 (was 107/159/183), 227/241/253
    (228/244/253).
  - Not determinable drift (fitted only, truth only), 0.05: 300 mimic 0.9: 18, 27 (unchanged, 45); 300 oracle 0.3:
    37, 19 (56; was 59); 1200 0.9: 5 mimic, 2 oracle (unchanged); 1200 0.3: mimic 8, 23 (31; was 33), oracle 55, 4
    (59; was 58). Unplanted share not determinable 94.5% to 99.6% fitted; truth oracle at 300 87.3% (the record's "95%
    to 99%" was already loose for that cell: old 1383 of 1587 = 87.1%).
  Next: q3b on new (the layer-1 against layer-2 lines of sections 2, 3, 4 and 8.8).
- Step 7. q3b on old and new: the layer-1 against layer-2 lines are unchanged but for world 0 (layer 1 keeps 8 of 16
  0.9 links at 300, was 7; at 1200 it now admits 1 unplanted link, was 0). Trained head against layer 1, gate, per fit:
  300: opens 4 to 17 that layer 1 rejects (2 to 10 planted), misses 1 to 3; 1200: opens 0 to 3, misses 2 to 6 planted
  (median layer-1 gain of the missed 0.9 links 12.98, was 13.04). Layer 1 keeps 5 of 41 weak links at 1200 on worlds 0
  to 2 (unchanged) and admits 1 chance link over worlds 0 to 2 at 300 (unchanged).
- Step 8. Read the script's `joint_fit`, `one_number_cost`, `module_number_costs`, `static_layer`,
  `evidenced_negatives_propensity` at 076cf76. The joint fit has no penalty on scale or bias; the module's number cost
  varies one of the two with the other held. The JSON does not hold the fitted scales and biases, so wrote
  `relayer1_scales.py`, which repeats the two joint fits of one world with the script's own functions and prints
  them per module. Started for world 0 at 300 (module 14 costs 89.8 nats) and world 0 at 1200 (module 15 costs
  1211.06), in the background, outputs `relayer1/scales_0_300.txt` and `scales_0_1200.txt` in the scratchpad. Next:
  read them when they finish (about 5 and 15 minutes); meanwhile draft the addition.
- Step 9. `relayer1_scales.py 0 300` finished (scratchpad `relayer1/scales_0_300.txt`, fits saved as
  `fits_0_300.pt`); losses reproduce the JSON's to 4 decimals (1700.3429 from the truth, 1696.1266 from neutral; the
  layer is read at the neutral start). What it showed, which the JSON does not hold: in the fit the layer is read at,
  10 of 16 modules have a step for an activation (0 to 17 of 300 rows strictly between 0.01 and 0.99, where the
  planted activation has 235 to 288), with scales 22 to 113 against planted 2 to 15 and biases to -129. Rows active
  (activation over 0.5), truth against fit, by module: 0: 70/10; 1: 72/1; 2: 96/225; 4: 64/6; 9: 75/64; 10: 47/20;
  13: 78/6; 14: 63/6; 15: 61/14; soft modules 5: 68/158 and 12: 57/252. The four modules with no 0.9 link (1, 13, 14,
  15) are active on 1 to 14 rows. The two starts disagree in kind on some modules (11: scale 11.7 against 158.5; 13:
  bias -52.8 against +12.8). Module 14, the 89.8-nat one, has scale 41 and bias -129. So the converged joint fit's
  activations are not the planted ones, and the profile gains are measured at them.
  Next: (a) the same at 2000 iterations, to see whether the old fit already had this; (b) correlation of fitted and
  planted activation per module; (c) profile gains at the planted activations for all 20 world-sizes (needs no joint
  fit), against the page's, at the flat-threshold arms; (d) gains at the other start for world 0. Script
  `relayer1_activations.py`. World 0 at 1200 still running.
- Step 10. `relayer1_truth_gains.py` (profile gains at the planted activations, all 20 world-sizes, about 1 s each;
  scratchpad `relayer1/truth_gains.json`) and `relayer1_truth_gains_compare.py` (output `truth_gains_compare.txt`).
  Pooled over 10 worlds, old fit / new fit / planted activations:
  - 300: median gain 0.9 links 6.71 / 6.84 / 4.47; 0.3 links 0.52 / 0.61 / 0.05; best chance gain per world, mean
    (greatest) 5.70 (7.95) / 5.88 (7.21) / 2.48 (4.94); unplanted links over 1 nat 202 / 209 / 32. Flat threshold
    ln 192: 102/8/6 / 104/8/8 / 82/2/0 (0.9 kept / 0.3 kept / chance in). Flat (1/2) ln 300: 148/23/37 / 147/31/37 /
    119/7/3. Frontier at 0 chance links 79/3 / 84/5 / 86/2; at 3: 90/6 / 90/6 / 129/9; at 13: 122/13 / 113/12 /
    151/23. Kept at 2 chance links per world: 159 / 162 / 184 of 333.
  - 1200: median 27.91 / 28.03 / 26.44 and 1.93 / 2.10 / 1.49; best chance 4.26 (6.59) / 4.47 (7.37) / 2.15 (3.47);
    unplanted over 1 nat 123 / 135 / 33. ln 192: 172/40/1 / 172/43/2 / 169/34/0. (1/2) ln 1200: 173/55/13 /
    173/58/15 / 173/44/0. Frontier at 0: 168/29 / 165/26 / 173/44; at 3: 172/45 / 172/44 / 175/54; at 13: 173/56 /
    173/55 / 176/75. At 2 chance links per world: 244 / 241 / 257.
  - Converged fit minus planted activations, per link: 0.9 links +1.73 (300) and +2.02 (1200) on average; unplanted
    higher by over 1 nat on 169 and 85 of 1587, lower on 2 and 0. Correlation of the two gains on unplanted links 0.57
    and 0.64. At ln 192 the 8 and 2 chance links are all kept at the fit only.
  So the chance links of layer 1 come with the joint fit's free activations: with the activations known there is no
  chance link over ln 192 at either size. True of the old fit as much as the new. Next: world 0 detail
  (`relayer1_activations.py`): 2000-iteration fit, per-module agreement of activations, gains at the other start.
- Step 11. `relayer1_activations.py 0 300` (output scratchpad `relayer1/activations_0_300.txt`). Correction to step 9:
  9 of 16 modules are steps at the neutral start (under 30 of 300 rows between 0.01 and 0.99), not 10; 8 of 16 from
  the truth. Correlation of fitted with planted activation per module: from the truth median 0.92, least 0.54, none
  under 0.5; from neutral (the one read, 4.2 nats lower) median 0.77, four modules under 0.5 (0: 0.45, 1: 0.13,
  13: 0.31, 14: 0.31). After 2000 iterations (the old cap): 5 and 7 step modules, the same four modules under 0.5 at
  the neutral start (0.46, 0.13, 0.31, 0.33), losses 83.60 and 89.22 below planted against 88.27 and 92.49 converged.
  So the old fit already had these activations; convergence sharpened them. The page's gains reproduce exactly (max
  difference 0.0000) from the neutral start. Gains at the two converged starts, world 0 at 300: correlation 0.971,
  over 1 nat apart on 19 of 192 links (6 planted), the sets over ln 192 differ in 2 links (0.9 kept 11 against 10,
  chance 1 against 2), over (1/2) ln 300 in 7; above every chance link 11 against 7 of the 0.9 links. At the planted
  activations: 5 of 16 0.9 links over ln 192, 0 chance, best chance gain 4.94 (fit: 6.71 and 7.15).
  Next: the same for world 0 at 1200 when its fits finish; then write the addition.
- Step 12. `relayer1_scales.py 0 1200` finished (scratchpad `relayer1/scales_0_1200.txt`, fits `fits_0_1200.pt`);
  losses reproduce the JSON (6955.9173, 6948.9159; read at the neutral start; both stopped by the loss-change rule at
  50468 and 44014 iterations). At the fit read, 6 of 16 modules are steps (0 to 60 of 1200 rows between 0.01 and
  0.99; planted 932 to 1130): modules 1, 2, 13, 14, 15 (the five with no 0.9 link) and 4 (one 0.9 link, two 0.3).
  Rows active, truth/fit: 1: 271/19; 2: 312/899; 4: 269/12; 13: 292/16; 14: 282/154; 15: 290/6. Module 15: scale
  160.8, bias -577.0, number cost 1211.06 nats (the page's greatest). The other ten modules are soft and near the
  truth (scales 2.5 to 19 against 2.4 to 12). From the truth start modules 1, 4 and 13 differ in kind (1: scale 7.9,
  bias -0.6; 4: scale 320; 13: scale 11.3).
- Step 13. `relayer1_weak_only_modules.py` (output `weak_only.txt`): 41 of the 160 modules of the ten worlds have 0.3
  links only (every module has a planted link). Number cost over 20 nats: 17 of 41 against 20 of 119 at 300; 14 of 41
  against 4 of 119 at 1200 (medians 16.88 against 6.28; 11.91 against 7.04). Unplanted links gaining over 1 nat at
  the fit: 17.5% on those modules against 11.6% at 300, 14.3% against 6.4% at 1200; at the planted activations 2.6%
  and 1.8%, 2.1% and 2.1%. Both unplanted links over ln 192 at 1200 are on 0.3-only modules (greatest unplanted gain
  7.37 there against 4.41 on the others); at 300, 5 of 8. Of the 20 greatest unplanted gains, 8 (300) and 10 (1200)
  are on 0.3-only modules, which hold 27% of unplanted links. 0.3 links over ln 192, fit / planted activations: on
  modules with a 0.9 link 3/1 at 300, 24/19 at 1200; on 0.3-only modules 5/1 and 19/15.
  Next: `relayer1_activations.py 0 1200` (running), then the addition.
- Step 14. `relayer1_activations.py 0 1200` (output `relayer1_out_activations_0_1200.txt`). From the truth: 4 step
  modules, correlations with the planted activation 0.62 at least; from neutral (read; 7.0 nats lower): 6 step
  modules, four under 0.5 (1: 0.29, 4: 0.43, 13: 0.27, 15: 0.17). After 2000 iterations: 3 and 5 step modules, the
  same four under 0.5 (0.33, 0.42, 0.28, 0.31); losses 80.94 and 84.75 below planted against 84.58 and 91.58. Best
  chance gain: 6.59 at 2000 iterations, 7.37 converged, 7.03 from the truth start, 2.50 at the planted activations.
  Gains at the two converged starts: correlation 0.998, over 1 nat apart on 14 links (6 planted), sets over ln 192
  differ in 1 link. The page's gains reproduce exactly.
- Step 15. Copied the scripts' outputs from the scratchpad into the record's folder as `relayer1_out_*.txt` (the q
  outputs are the old scripts run on the new JSON), so a restarted pass has them. Next: write the dated addition in
  the record; register the progress log; regenerate the index pages; suite; commit; push to
  planted-head-checks-rerun-wip.
- Step 16. Wrote the dated addition at the end of the record (sections A, B, C), checked each figure in it against the
  outputs, registered this log in `configs/documentation_registry.json`. Next: regenerate status, README and file
  index; documentation tests; full suite; commit; push.
- Step 17. Regenerated `docs/status.md`, `docs/README.md` and `docs/file_index.md` (real changes: one more record,
  21 more files); the decision-history, amendment-history and registered-core pages changed only their stamp lines
  and were discarded. Committed as 5b9bf51. Full suite at 5b9bf51,
  `set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`: 2605 passed, 51 skipped, 4 warnings in
  388.19 s, exit 0. Next: commit this last entry, push to planted-head-checks-rerun-wip (fast-forward), hand back.
