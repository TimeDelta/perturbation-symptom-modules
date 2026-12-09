# report_v2 progress log

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The working log of the second version of the synthesis
> (`research_gaps_2026-12-06.md`), Fable 5.2 throughout. The filing note of `research_gaps_2026-12-06.md` gives the
> models of the whole pass, its checks and where each scratch path named here is filed.

- 2026-12-06T20:28:16Z Start. Model: claude-fable-5-2 (Fable 5.2), per the session's environment statement. No fallback notice. Next: read inputs.
- 2026-12-06T20:28:25Z Read lens_medication.md (445-byte stub, zero gaps), lens_medication.bib (0 bytes), verify_medication2.md (no gap upheld because none asserted; lens still owed), lens_medication.progress.md (two fallback stops; four candidate angles, unappraised), critic.bib (Marques 2024, PMID 39111563). Consequence: there is no upheld medication gap to fold in; v2 applies the critic's changes and records the lens as still owed. Next: read report.md lines 120-end.
- Read report.md in full (sections 0 to 9). Section 9.7 has five items; 9.2 has eight points, 9.3 four.
- Repository checks at HEAD 108060bd (read-only; first version used e7dfc488; diff between them in docs/preregistration.md is one hunk at line 3585, so earlier line numbers hold):
  - docs/preregistration.md:386 reads "H1 first, and H2 only if that model's H1 is confirmed, at the same level". Confirmed.
  - docs/preregistration.md:541-548: H2 rewiring swaps every stored edge within its relation; "the null graph keeps every in- and out-degree per relation but not the symmetry"; the symmetric option keeps reverse pairs; line 543 gives "50 swaps per edge". Line 931: encodes is not rewired. Confirmed. The number of rewired graphs per seed is not stated in these passages.
  - docs/preregistration.md:115: October build "418 drug pairs over 61 drugs" (history). Lines 121 and 131: macro average takes symptoms with at least five positives. Lines 1133 and 1878: 222 medications on a later count, 14.5 percent held out by the target partition.
  - docs/preregistration.md:1989-1991: the nosology readout "carries **no** claim that the grouping predicts anything held out". 2095-2104 co-occurrence control. 3435-3442 H1/H2 (item 38b). 3446-3451 graph undated; "No time split is registered" now at 3724.
  - docs/exploration_queue.md:1453-1463 (item 25): heading and the owner's quote of 12 November 2026 present (one line later than the critic's 1452-1462).
  - docs/open_decisions.md:272 row 9.162: "whether that held-out test stays, as a supporting reading of model validity, is open"; "I'm thinking to switch tasks from the trained one"; "must be assignable at presentation"; "an inverse step no test covers yet". All present.
- pages_critic/PMC7617853_passages.txt: six McCutcheon 2025 phrases the critic quotes are each present once (cohort phenotyping; "In between these two extremes"; cross-sectional limit; history of manic symptoms; "probe of underlying"; "shift individuals across this latent space").
- report.bib: Marques 2024 (PMID 39111563) absent; Sutherland 2023 (PMID 37468498, doi 10.1038/s41467-023-40064-9) absent, contrary to critic 9.4 ("It is in report.bib"): the name appears only as a co-author of Ietswaart 2020. Elmore 2025, Ietswaart 2020, Huang 2026 present.
- No external source was read in this pass; no connector call was made, so no text addressed to an AI assistant was received here. The earlier passes' reports of such text (Consensus "IMPORTANT INSTRUCTIONS", PubMed connector legal notice) are carried into section 7.
- Next: write report_v2.md from a copy of report.md by anchored replacement, section by section.
- 20:30:03 report_v2.md: header, section 0 (lens bullet) and section 1 rewritten (9.7 items 1, 2, 4; 9.2.1, 9.2.3, 9.2.4, 9.3.2, 9.3.3, 9.3.4). Next: sections 2 and 3.
- 20:30:42 report_v2.md sections 2 and 3 edited: medication note and candidate table (no gap upheld), nosology 9 split, table-reading note, A fit/prior/novelty caveat, D Brucar qualification and second source, C fit, B order, L note. Scores unchanged. Next: section 4.
- 20:31:15 report_v2.md sections 4 (T1, C1) and 5 item 1 edited. C2 unchanged. Next: sections 6 to 8, then 10, then bib.
- 20:32:13 report_v2.md sections 6, 7, 8 edited and section 10 appended. Next: report_v2.bib, wording checks, section 9 identity check.
- 20:32:26 report_v2.bib written (149 active entries, 17 commented; Marques 2024 added; nothing dropped). Checks: section 9 byte-identical to report.md's; report.md md5 unchanged (7b4c85a2...); the everyday word for a pharmaceutical appears outside section 9 only inside quotations and one journal name; list commas fixed; repository git status clean. Done; returning.
