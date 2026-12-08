# Progress log: recheck of decision_9166_recount_check_2026-12-08 (round 1, 8 December 2026)

Model stated by system prompt: Fable 5.2 (claude-fable-5-2). Proceeding.

- Step 1: listing files; next read brief, check, record, diff against pre-fix copy.
- Step 2: read brief, check report, record, fix log; record vs pre-fix copy differs; progress-log copy byte-identical to scratchpad's; GTEx hash b951fd32...7a98294 on line 39 of item37a build record (worktree and origin/main 5a6cd996) equals sha256sum today; HPA a6cd5e14... equals pin at fetch script line 169; line 155 no pin. Next: rerun recount_pairs.py and independent count.
- Step 3: reran recount_pairs.py on the two files: output byte-identical to saved recount_pairs_output.txt. Own count (scratchpad S6_recheck_work/indep.py, csv+scipy, output indep_out.txt): 2,833/1,283/1,051/232; 51/15/166; NANOG and SHOX among the 1,051; 15 = 12 renamed + 3 unnamed (AQP7B, CPHXL2, XNDC1N); 51 = 47 renamed + 4 unnamed (MSANTD7, PANO1, SYT15B, TUBA3FP); pairs 78: 0.8724-0.9974, 55: 0.9303-0.9855, 143: 0.7588-0.8600; 7 GTEx pairs under 0.90 all cerebellar; 55 non-cerebellar 0.9052-0.9974. All as record. Next: word diff vs pre-fix, quotations vs origin/main row.
- Step 4: word diff vs pre-fix copy read in full; all quoted phrases occur once in row 9.166 on origin/main 5a6cd996 (saved scratchpad S6_recheck_work/row.txt). Report written: verdict sound, four minor points. Done.
