# Progress log: briefs update of 8 December 2026 (Opus; documentation in scratch only, no repository edits, no git)

Task: update P2 (q33 (ii) all 155; q29 merged nodes), P6 (Golgi pair alone), new P8 (9.76 region-only prior), new P9
(pitavastatin BBB evidence), README (P8, P9, P2/P6 lines, State).

## Steps

- 1. Read ../questions1207/owner_answers_1208.md and README.md. Owner answers: D5 "yes. All 155"; D3 merged node
  per shared step; D1 defer accepted for 9.76; D6 "leave to fable"; D4 "hold out" (MAR01389 held out); D2 "Option a".
  Next: read P2, P6 and the other briefs for structure.
- 2. Read P2, P6, P7 (structure), sheet questions 17-20 and 29-38, G.md sections 0 and G4 and "Other findings",
  partD_drafts/expression.md 0 and 3c (N1: the wider D4b case, a factor the gate keeps on other grounds; on main it
  carries `expression_below_detection`, prior 0.3, never an edge label; on item37b-ready it loses the flag, 0.85),
  final_wording.md row 9.76 text, pores_humangem.md section 0 (33 (ii) words of 7 Dec), E.verify.md C3 (155 removed of
  460), the 4 Dec adjudication record section 2 (MAR20212 ~ RCT_427910; MAR20214 ~ RCT_936883; MAR20215 ~ RCT_169683
  IP3R + RCT_2855020 RYR, TMCO1 nowhere in Reactome), rule 14 text (prereg line ~1556), and
  docs/records/2026-12/statin_kpuu_search_2026-12-04.progress.md (stopped Fable search: Sato 2021 0.242 monkey
  homogenate; Ose 2010 total Kp,brain "close to the capillary volume"; Kanamitsu 2017 total; Parvez 2023 Table 3 0.24
  monkey ref 104 unresolved; saved pages in a worktree, maybe not copied).
- 3. Counted from item21_work/out/classified_changes_refined.tsv (24 Nov classified diff; a cross-check, not a graph):
  155 rows "reaction removed upstream"; by PR #1090 34, #1106 30, #1105 18, #1107 12, #1041 10, #1121 8, #1096 8,
  #1095 6, #1040 5, #1028 4, #1094 3, others 1-3 incl. multi-PR. Of the 155, 13 already on the pass's list or taken
  up: 8 vesicular (MAR00052, 00058, 00065, 00334, 01396, 01442, 01555, 01314), MAR09604, MAR04696, MAR08544,
  MAR09941, MAR07629 (4 Dec record). v2.1.1 reactions.tsv has rxnRetired (twin lookup) and rxnREACTOMEID/rxnRheaID
  (empty for MAR20212, 20215; MAR20214 RHEA:18106). Next: grep code for the 9.76 prior; then write P2.
- 4. 9.76 facts: `configs/edge_prior_tiers.csv` row `transcription,factor_below_detection,0.3` (provisional; never an
  edge label); flag `expression_below_detection` set in build_physiology_graph.py, read by
  experiments/build_edge_evidence.py (post-graph). item37b-ready (9aa2b720) counts only the dropped case of question
  18 and `gene_nodes_brain_expressed_by_hpa_brain_region_alone`; job-37b-counts-1207 adds no 9.76 counter; D.md says
  compare_expression_rebuild.py does not count factors whose flag changes. Sources of the 1,283/2,833 count:
  D.verify.md section 5 item 7 (`Dv/regions_split.txt`); question 17's table gives 2,834 (D.verify section 4,
  `Dv/recount.txt`). A response was stopped by a safety classifier at this point (no reason given); nothing lost,
  facts are logged here. Next: write P2 edits.
- 5. P2 edited: update box, owner words (33 ii ruled), removed-reactions bullet, already-taken-up bullet, new sections '155 removed' and 'three merged steps'. Next: P2 What to return and Stop rule.
- 6. P2 done (What to return, Stop rule, already-read bullet). Next: P6.
- 7. P6 done: update box (three steps ruled, merged in P2; P6 is the Golgi pair alone; SPCA link), lines on the three-step part in the question, outcomes, why-not-gating, settled parts and stop rule. Next: P8.
- 8. Wrote P8_976_region_only_factor_prior.md. Checking tier file header. Next: P9.
- 9. Wrote P9_pitavastatin_bbb_evidence.md (reads stopped predecessor record; Kp,uu 0.242 monkey; transporters; lipophilicity; yes/no/unsettled finding; does not gate rebuild; does not rule 34/35/37/38). Next: README.
- 10. README updated: P2 line (155 + merged steps), P6 line (Golgi pair alone), P8 and P9 added under Queued-not-gating, Proposed order (P7/P8/P9 after gating; P8 waits on the count; P2 largest), State section (2961b5a5 root-finder; landing of fixes then records-partD-1207 with 9.107+Part C in progress; owner_answers_1208.md; D4/D2 pointers). Checking wording rule across all files.
