# synthesis.progress.md

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> The working log of the Opus 5.5 pass (not Fable) that wrote
> `docs/records/2026-12/settle_point_as_decided_2026-12-08.md`; the filing note of that file says whether the pass
> finished, what checked it, and where each scratch name it uses is filed. Paths in it to the session's scratch
> directory name its working copy, which is not kept.

Pass: synthesis (Opus 5.5, 8 December 2026). Not research: no literature or web pages read.
Worktree read only: /home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208 at HEAD 666599cc, git status clean at start.
Report: report.md in this folder, written section by section.

## Log

1. Listed the folder. Inputs present: departures.md, open_choices.md, held_out.md, refute.md, completeness.md, with their scripts and outputs. Next: read refute.md and completeness.md verdict sections, then spot-check key citations in the worktree.
2. Read refute.md in full (sections 1-8): verdicts per item, corrections, R-checks; noted refuted D18, D20, D25 and corrections to D1, D3, D5, D6, D7, D9, D14, D16, D21, D23, C1, C4, C17, C19 and held-out toys. Next: completeness.md.
3. Read completeness.md in full: N1-N9 (missing departures), clause table, 13 duplicate verdicts, 6 discrepancies. Noted for re-check: N1 touches per-class gains (excluded topic) and limiting_step is a code default; N6's cross-ion part depends on what 'perfect graph' covers. Next: verify citations for N-items and section 3 in the worktree.
4. Wrote synthesis_cites.py/.txt and checked 92 fragments in the worktree: 87 at the cited lines; 5 present but split by line breaks, comment markers or a Unicode minus (PR:3152-3153 floor-below-E_K; PR:3096-3097; LRE:349-353; SS:56; DEN:84-86). Read item 40 (PR:3998-4062) and item 42 (PR:4120-4170): registered fallback is the plain undamped iteration (PR:4138-4139), damping removed (PR:4139), oscillation read on 'the relaxation' (PR:4032-4034), stability test continuous-time once built (PR:4042-4044). Next: registered_rules check for class_weight_rule; then numeric checks.
5. Wrote and ran synthesis_checks.py (output synthesis_checks_output.txt), fresh code, test values only: S0 near-rest exactness (1e-16); S1 product (-0.25 vs 0 for every node map); S2 loss in loop (-0.5525/-0.9174/-0.7874); S3 conductance (single-channel edge MM exact 1.6e-14; two channels 60.57 vs 65.54 vs 10.82); S5 pool (-0.45 vs -0.25); S6 ring (8, 24.2; gain 10: +0.077 equal rates, -0.5 at (1,1,10)); S7 landings; S9 hysteresis (jump 0.175, stays 20); S11 dosing (0.8628 vs 0.9051); S12 G_eff off-graph entries, Hill mixture best error 0.014 with n free (not 0.049, which fixed n=2); S13-S24 as printed. Next: read held_out.md section 3 for the physiology checks, then write report sections.
6. Checked section-3 citations (synthesis_cites2.txt): 19 of 22 at the cited lines; the other three found at PR:3365-3366 (seed split), PR:2488 ('occupancy = C / (C + Kd)'), OD:263 (row 9.153, equal response rates). Next: last citation checks (LRE input weight, entry node, ER fold flag, PR:4147-4149, LRE:125-131), then write report.
7. Last citation checks (synthesis_cites3.txt): 18 of 19 at the cited lines; LRE:35-36 holds the currency sentence ('Currency metabolites ... receive the response but do not pass it on'). Input weight learned: LRE:1104-1107, 1486-1487. Starting report.md: header and section 0.
8. Checked 5 more fragments (synthesis_cites4.txt). Writing section 1 (a).
9. Wrote section 1a (A1-A13) to report.md.
10. Wrote section 1b (B1-B7).
11. Wrote sections 1c (C1-C7) and 1d (dropped, merged, corrected).
12. Wrote section 2 (table O1-O16, additions, what remains).
13. Confirmed on disk (main checkout): no data/processed; IMPC 564,423,904 bytes; Replogle 374,587,922 bytes; data/raw/hpo has no hp-base.owl; receptor_plasticity record 6.4 at :759; measure_saturation_counts.py and comparative_checks.csv exist. Writing section 3.
14. Wrote section 3 (3.1-3.4).
15. Checked 6 more fragments (synthesis_cites5.txt): all at the cited lines. Writing sections 4 and 5.
16. Wrote sections 4 (28 Fable items) and 5 (16 owner decisions, 5 discrepancies).
17. Fixed serial commas, two quotations with the avoided word ([compound]), and the citation count in the header (135 of 144).
18. Re-read section 0 and A1: corrected section 0's S1 sentence (0 only with physiological slopes; no setting gives -0.25 for both) and qualified the binding exception.
19. Re-read 1a and start of 1b; fixed the choice range (O1 to O16).
20. Re-read 1b to section 2; made O15 consistent with OD:238's named adaptive state (quoted), removed C14 from the merged list (dropped with D25).
21. Final read of sections 3-5; fixed item 13's wording and the IMPC phrasing. Worktree still clean at 666599cc. Report complete: report.md (759 lines). Files: synthesis_checks.py/_output.txt, synthesis_cites.py with synthesis_cites.txt and synthesis_cites2-5.txt.
