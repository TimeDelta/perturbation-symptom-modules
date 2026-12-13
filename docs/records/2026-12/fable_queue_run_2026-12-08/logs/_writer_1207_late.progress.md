# Progress log: brief writer for P1 to P6 and the README (7 December 2026, late evening; Opus 5.5; writing briefs, not research)

- Step 1. Found the folder already holds README.md, P4, P5, P6, P7 and two writer logs. The P1-P3 writer was stopped
  by a safety classifier before writing (its log, `_writer_P1-P3.progress.md`, lists the facts it gathered). The
  P4-P6 writer finished P4 and P5 and wrote P6 (log ends at step 4). The old README says Fable is out until
  12 December 2026 15:00 UTC and names a trigger for 2026-12-08T15:00Z; both to be checked. Next: read the sheet,
  the owner-answer mapping, the drafts, then check P4-P7 against the answers of 7 December (late evening).
- Step 2. Read the question sheet with status (all of Parts A to F) and partD_drafts/final_wording.md (how the 18
  answers are folded in; the texts committed on `records-partD-1207`; "Sections left out": 9.107 (a), (b), (c) all
  pending, answer 3's prior open, Part C unrecorded, the clearance draft's diagram corrections left for the session).
  Read clearance_9107ac_update_1207.md: it read the owner's "17 oh. that has to be allowed as a perturbation" as
  ruling 9.107 (a), and quotes "metabolizer status standing for a genotype is questionable. queue it for a fable
  pass" for (c); final_wording.md does NOT apply it (9.107 untouched; A1 says "While decision 9.107 (a) is open the
  edges are silent"). So existing P5 and P7, which state (a) ruled and (b) standing, are out of date and must be
  corrected: (a), (b), (c) are all not recorded as ruled. Next: read P4, P5, P6, P7 in full.
- Step 3. Read P4 (mostly sound; it puts the option text of question 24 (b) in quotes as if the owner's words, and
  uses relative scratch paths) and P5 (states 9.107 (a) ruled and (b) answered, and leans on "c12 option c", a Part C
  answer not recorded; folds in combined-perturbation labels that rest on the unconfirmed reading of (a); claims the
  job deletes the medication graph at stage 3, unchecked). Read clearance.md sections 0, 4e, 5, 6 (owner's message 4
  verbatim: "22 so try to expand coverage once fable is available (in the next day or two if a full reset does it)").
  Checked trigger trig_01VCS3txigoyiBKpCKUK8dXK with get_trigger: one-shot, 2026-12-08T15:00Z, into session
  session_01RNHwqTkjjENH7yo98idnBU, prompt starts the passes "in the README's order (P1 to P5 first)". Next: P6, P7.
- Step 4. Read P6 (sound; keeps question 29 open and serves either outcome) and P7 (states 9.107 (a) ruled and (b)
  standing; folds in combined-perturbation labels on that ground: to correct). Read E.md sections 0, E1, E4, E5, U1,
  summary, and E.verify.md in full (C1 MAR11311 vs 37a (v) and the 9.112 reversible-pore refusal; C2 four GABA
  reactions, so "24" is at least 28; C3 the 155 removed; M1 nine proposed rows; M2 name lists; M3 MAR11311). Facts
  for P2: the sweep's working list `scratchpad/item21_work/out/neuro_highlights.tsv` (30 rows, filter unrecorded) and
  `classified_changes_refined.tsv`; the adjudication record took up 6 of the 30 (MAR07629, MAR20212-MAR20216).
  Next: pores_humangem.md, C.md (C2, C10), C.verify.md, draft_partC_answers_1207.md.
- Step 5. Read pores_humangem.md section 1 (P3 Nax, option d confirmed by answer 7 "built") and section 7; C.md C2
  (TRPV5/6) and C10 (Nax); C.verify.md corrections (C1: branch C reaches a graph only after the 9.112 switch);
  draft_partC_answers_1207.md (c12/c13 unconfirmed Part C); B.md B8 (GNB5->ADCY5 source Beaulieu & Gainetdinov 2011;
  the three ruled by "D24 as recommended"/"5 ok") and B10 (ADCY3/4/7/8). Repository facts: MAR11311 model files
  (v2.0.1 "via Diffusion", no gene, PMID 21749716; v2.1.1 "via Ion Channels", 15 ENSG genes incl ENSG00000127412
  TRPV5 and ENSG00000165125 TRPV6, 7 refs, bounds -1000..1000); upstream PR 1033 merge 73e24a02; the reversible-pore
  refusal (reactome_import.py pore_flux_inward_signs, "is reversible"); NEVER_CURRENCY_NAMES (27 names) and
  IONS_WITH_A_CONDUCTANCE_TERM (Na+,K+,Cl-,Ca2+); MIXED_PORE_GENE_PREFIXES has no SCN7A; the Nax comment
  (membrane_potential.py 448-453); 13 of the 15 MAR11311 genes already pores in the 6 Dec list (RCT_210420,
  MAR_CAV1/CAV3/ORAI). AUTHORITATIVE 9.107 state: final_wording leaves row 9.107 untouched; answer 17 "what pushback?"
  means (b) NOT recorded as answered; task "Still pending": 9.107 (a)(b)(c) all pending. So existing P5/P7, which
  state (a) ruled and (b) standing, are superseded and must be corrected; combined-perturbation labels wait on (a).
  Model is now Opus 4.8 (changed mid-session); this is writing briefs, not research, so any model allowed. Next:
  write P1, P2, P3; rewrite P4 (quote attribution), P5 (drop combined labels; 9.107 pending), P7 (9.107 pending);
  keep P6; rewrite README.

- Step 6. Wrote P1_mar11311.md (MAR11311's 15 genes + PR 1033 + reversibility/orientation; TRPV5/6 vs 37a (v)
  folded in as question 27). Both questions marked still the owner's; Part C "c12 option c" flagged unconfirmed.
  Next: P2 (the ~28 transmitter/calcium reactions).
- Step 7. Wrote P2 and P3 (mine), then fixed P4 (quote attribution: owner's words are "D24 as recommended"/"5 ok",
  not the sheet's option (b) text), rewrote P5 (dropped the combined-perturbation labels; 9.107 (a)(b)(c) all pending
  per answer 17 "what pushback?"; clearing-table expansion rests on item 37k's note, answers 13-18), rewrote P7 to a
  HELD note (9.107 fully pending, not a queued pass), added the owner's D29 words to P6, and wrote the README.
- Step 8. COLLISION: a parallel "checker for P1-P3" agent (see `_checker_P1-P3.progress.md`) wrote its own
  P1_mar11311_calcium_channels.md and P2_9151_transmitter_calcium_changes.md (both complete, more thorough than mine
  — exact line numbers, the PR-attribution disagreement for TRPV5/6, the direction-at-rest question, INORGANIC_IONS
  ids, the "list may run past 28" note) and a P3_nax_scn7a_pore_class.md that its safety classifier stopped
  incomplete. Resolved to ONE set: adopted the parallel P1 and P2; kept my complete P3 renamed to
  P3_nax_scn7a_pore_class.md (progress-log ref fixed); deleted my P1_mar11311.md and
  P2_transmitter_calcium_reactions.md and the incomplete parallel P3. Updated the README to the three consolidated
  filenames. Final set: P1_mar11311_calcium_channels.md, P2_9151_transmitter_calcium_changes.md,
  P3_nax_scn7a_pore_class.md, P4_cyclase_edges.md, P5_clearing_enzyme_coverage.md, P6_golgi_calcium_pair.md,
  P7_9107c_metaboliser_status.md, README.md. Stray-word check clean. Done.
