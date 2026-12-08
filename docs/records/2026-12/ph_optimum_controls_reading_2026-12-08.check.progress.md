# Check of ph_optimum_controls_reading_2026-12-08.md: progress log

- 8 Dec 2026. Model stated by system prompt: Fable 5.2 (claude-fable-5-2). Proceeding. Read brief S2_9135_controls_2_3_reading.md. Next: read the pass progress log, the record, the folder of scripts.
- Quotations of row 9.135 checked on origin/main 5a6cd996 (saved fable_queue_1208/S2chk_open_decisions_5a6cd996.md): all found in the row. Results-page, report E and verify quotes located (one not yet: "35 of 36").
- Reran the four record scripts into fable_queue_1208/S2_check_work/out: all 13 outputs byte-identical to the record folder. Next: independent recomputation with my own code.
- Own recomputation of control 2 (fable_queue_1208/S2_check_work/mine/chk2.py, chk2.out): record tables 2.2 (648 cells), 2.3 (72), 2.4 (36) agree; 2.5 first table agrees to its 2-3 significant figures; 36 cells move at 1e-2, 3 at 1e-4; second solutions 23 of 36 (8/7/8); unsettled 16-20 at c=r_p+1. Pooled SE medians mine 247.1 / 809.1 / 820.3 vs record 248 / 810 / 821 (checking convention). Next: control 3 own recomputation.
- Own recomputation of control 3 (S2_check_work/mine/chk3.py, chk3.out): record tables 3.2 (144 cells), 3.3 (351 cells), M4 (48) agree to rounding; pooled counts 335/675, 188/324, 164/270 etc. agree; counts table (12/22/9/23; 4/20/8/17; 10/-/12/26; 9/27/6/22; 8/20/6/13) agrees; B clean at least half of A fitted = 27 (record: "not computed"). 20 rising fits at the page's threshold (more than 1e-6); 29 with no threshold (9 normalised inert fits rise by 1e-13). Expected-label two-value "nearer than r_p" is 251/324 = 0.775, record prints 0.78.
- Reran rerun_one_configuration.py in worktree wf_3b89a48a-18f-1 (head 4b3b3806): identical differences to the record's log.
- Quotes: page line 1112 holds "35 with the gates on"; the record's "run below the planted model in training" for world B is not on the page (the page says the gates lowered the training loss against gates off). Verification M1 quote found (bold markers aside). eb838355 docstring holds both criteria word for word, committed 15:25:18 UTC.
- Checked: repository table has c, n, r, i at 7.2; Rothenberg 1971 entry with DOI is in ph_optimum_identifiability_controls_2026-12-07.bib; no source in E or the design pass A for "can only lower the multi-value share".
- Barred word: 0 occurrences in the record and its folder.
- Next: write the check report.
- Report written: ph_optimum_controls_reading_2026-12-08.check.md. Verdict fix: 1 blocking (wording of short answers 2 and 5 and section 3.6), 6 minor. DONE.
