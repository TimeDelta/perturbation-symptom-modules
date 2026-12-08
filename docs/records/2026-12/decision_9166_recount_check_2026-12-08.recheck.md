# Recheck of `decision_9166_recount_check_2026-12-08.md` after the check's corrections

## Round 1, 8 December 2026

A verification on Fable (model stated by the system prompt: Fable 5.2, `claude-fable-5-2`), 8 December 2026, of the
record as corrected after the independent check (`decision_9166_recount_check_2026-12-08.check.md`). It wrote this
report and its progress log (`decision_9166_recount_check_2026-12-08.recheck.progress.md`) and nothing else in the
repository; its scratch script and output are in the session's scratchpad under `fable_queue_1208/S6_recheck_work/`
(`indep.py`, `indep_out.txt`, `pairs_rerun.txt`, `row.txt`). Nothing was committed.

**Verdict: sound.** Nothing blocking was found. Four minor points are listed in section 4; none changes a number or
the reading.

Every number below is a count or a correlation on the two input files (HPA `a6cd5e14...4340d`, GTEx
`b951fd32...8294`, both `sha256sum` today in the main checkout), taken on 8 December 2026, not on a built graph.

### 1. The six findings of the check

| finding | resolved in the record? | how it was verified |
| --- | --- | --- |
| 1. GTEx hash recorded elsewhere | yes, correctly | line 39 of `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md` holds `b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294` in the worktree and on `origin/main` (`5a6cd996`), equal to today's `sha256sum`; `scripts/fetch_raw_sources.sh` line 155 has no pin and line 169 pins HPA's `a6cd5e14...`; sections 2 and 8 say exactly this and the "no SHA-256 ... recorded anywhere" sentence is gone |
| 2. Option (c) | yes, correctly | section 7 question 1 now says (c) "leaves no wrong number in the row" and names the two inexact points; both agree with sections 1 and 5.1 |
| 3. Benchmark over every pair; "the methods" | yes, correctly | `recount_pairs.py` rerun on the two files, output byte-identical to the saved `recount_pairs_output.txt`; my own count (csv and scipy, not the record's code) gives 78 pairs 0.8724 to 0.9974 inside GTEx, 55 pairs 0.9303 to 0.9855 inside HPA, 143 pairs 0.7588 to 0.8600 across; margins 0.0124 and 0.0704; the two lowest GTEx pairs are the two cerebellar tissues against the spinal cord (both 0.8724); 7 GTEx pairs under 0.90, each with a cerebellar tissue; the 55 pairs with no cerebellar tissue 0.9052 to 0.9974; the largest across-source pair is hypothalamus against hypothalamus. "the difference between the two sources" is in the reading |
| 4. Examples in the proposed passage; "the pinned files" | yes, correctly | NANOG and SHOX are both among the 1,051 in my count; the passage now puts them after the 1,051; "the two files, hashes in the record" in the passage, "the two files of section 2" in the opening note and the heading of 5.3 |
| 5. "Renamed" | yes, correctly | of the 15: 12 carry another name in GTEx and 3 (AQP7B, CPHXL2, XNDC1N) carry the Ensembl id as description; the examples GATD3 (GATD3A), SMIM11 (SMIM11A), GPRASP3 (BHLHB9) are among the 12. The fixer's addition for the 51 holds too: 47 under another name and 4 (MSANTD7 12.4, PANO1 5.0, SYT15B 1.3, TUBA3FP 4.3) with the Ensembl id as description; BLTP2, MATCAP1, PHB1 and SKIC3 are among the 47 |
| 6. Filing | yes, as far as a pass can | the progress log beside the record is byte-identical (`cmp`) to the scratchpad's; the registry entry is noted in section 8 for the session |

No finding was disputed and no line was added under the check report (its file is unchanged since before the fix).

### 2. The text added or changed after the check

Found by a word diff of the record against the pre-fix copy in `fable_queue_1208/S6_round2_prefix/`. Every changed
passage was read: the opening note, the list of scripts, the last bullet of section 1, the GTEx cell of section 2, the
two rows of section 5.1, the heading, three table rows, new paragraph and reading of section 5.3, the proposed passage
and the shorter correction of section 6, option (c) of section 7, two notes of section 8, and the closing section.

- Counts: every number in the new text is reproduced by the rerun and by my own count (section 1 above). The base
  figures (2,833; 1,283; 1,051; 232; 51; 15; 166; 19,706) come out the same in my count, so "No count of the record
  changed" is true.
- Quotations: every quoted phrase of the row, including the two the fix newly quotes ("renamed genes", "the pinned
  files") and the status clause, occurs once in row 9.166 on `origin/main` (`5a6cd996`). The owner's words "20
  option a" and "record a with the infeasibility justification" are in the row as quoted.
- Identifiers: ENSG00000259916 (AQP7B), ENSG00000284484 (CPHXL2), ENSG00000254469 (XNDC1N), ENSG00000160221 (GATD3),
  ENSG00000111704 (NANOG), ENSG00000185960 (SHOX) are as the files give them.
- Licences, second sources, peer review: the new text reads no new source, relies on no licence newly, curates no
  value by hand and cites no paper. Nothing to verify.
- The corrections table's references hold: `recount_supplement_output.txt` line 4 is the line of the 15;
  `scripts/fetch_raw_sources.sh` lines 154, 155 and 169 are as described.

### 3. Rulings and the brief

The record rules nothing. The two questions of section 7 are put to the owner with options; the new remark in section
6 (whether the row's "renamed genes" and "the pinned files" deserve a word) is left to the owner in so many words.
The ruling of 7 December 2026 is not reopened. Every task of the brief is still answered: each figure marked
reproduced with its matching rule, TMSB15B named, the examples checked, the reading with the rank correlation, the
proposed wording, the questions, the files with hashes and dates, scripts and outputs in the folder.

### 4. Minor points (none blocking)

1. **The 47 and 4 split of the 51 has no saved script.** The corrections table says it was "taken inline"; neither
   `recount_pairs.py` nor the three earlier scripts print it, though `recount_supplement_output.txt` shows the GTEx
   descriptions of the first 12 only. It is right (my count: the four named genes and no others), so this is a gap
   of provenance, not of fact. A line in `recount_pairs.py` printing the unnamed members of the 51 would close it;
   or the session may cite this recheck's reproduction.
2. **"a search of `docs`, `scripts`, `configs` and `experiments` for the hash (that one file only)"** is true
   leaving aside this record's own files, which now hold the hash too (the record, its progress log, the check
   report, `recount_output.txt`). Worth three words ("apart from this record's files") if the record is touched again.
3. **The opening paragraph still says "No file but this record and its folder was written"**, while the closing
   section lists the progress-log copy and the fix's log beside the record. The closing section is accurate and
   dated; the opening sentence describes the first pass only.
4. **"Renamed"** for the 12 and the 47 means the gene sits in GTEx v10 under another symbol on the same Ensembl id.
   For a few that other symbol is a pseudogene or non-coding name and not an earlier name of a protein-coding gene
   in the usual sense (SPDYE10P, SPDYE12P, H2AL1QP, MCTS2P, HNRNPA1P48, LINC00634 for SMIM45). "Under another symbol
   in GTEx" would cover all; no count depends on it.

No page was fetched, no permission request was made (none unanswered), no licence is newly relied on, and no text
addressed to an AI assistant was met.
