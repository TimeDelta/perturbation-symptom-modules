<!-- A record: corrected by a dated addition, not by an edit. -->

# Recheck of the fix to `settle_loops_reversal_and_sign_2026-12-12.md`

12 December 2026. Research, run on Fable 5.2 (`claude-fable-5-2`). It verifies the dated additions the fix pass made
for the one blocking finding of the mechanical check (`.mech.md`) and the four of the substance check (`.check.md`),
against the repository, the saved copies of the sources and, for three abstracts, PubMed. Log:
`settle_loops_reversal_and_sign_2026-12-12.recheck.progress.md`. This pass edited nothing but its report and log.

## Verdict

All five findings are met by the additions. **One fault that the fix introduced is still blocking**, under finding 2:
the additions call Kersante et al. 2013 and Savtchenko et al. 2015 two laboratories, and they share two authors; the
restated owner question 3 carries the error. It is a three-line correction (section "Still blocking").

The record was changed by additions alone: `git diff --numstat` against `cef1675e` gives 354 lines added, 0 removed.
Each addition sits beside the text it corrects, and the header says an addition holds where the two disagree.

## Finding by finding

| # | Finding | Met? | What was verified |
| --- | --- | --- | --- |
| 1 | mechanical B1, the BRENDA tyrosine row | **met** | `configs/brenda_metabolite_enzyme_regulation.csv` line 3972 is `MAM03101,P07101,inhibits,-1.0,3,1.14.16.2,3,...,L-tyrosine`, in the working tree, at `551e61aa` and at `origin/main` (`7b93828f`); first held by `39af2986` (14 October 2026); line 3754 is L-phenylalanine `inhibits` P07101 (1 record); 15 rows on P07101, 11 `inhibits`. `brenda_enzyme_regulation.py`: "every pair enters at sign alone", one edge per pair from the cytosolic copy; no constant column. Every statement that rested on the absence has an addition: 5.4, 5.6, the section-0 Q5 cell, S4, question 9. The addition says what is still missing (the constant; a rule combining the path through the enzyme with `substrate_of`), and records the phenylalanine row against the Fernstrom sentence (present word for word in `585b728aa2c68b4a.txt`) as a disagreement not settled. |
| 2 | substance B1, GAT-3 and Wu 2001 | **met, with one new fault (blocking, below)** | Savtchenko full text (`1f8c1b8867f70933.txt`): both sentences, "the GAT-1 inhibitor", and "GAT-3-mediated GABA uptake ... in the absence of GAT-1 activity" present; its near-equilibrium sentence does cite Richerson and Wu. Wu 2001 abstract (`5cd5fff40c285407.txt`): "GAT-1" absent; the 4-day, untreated-cell and 47% sentences present. According to PubMed, the abstracts of Heja et al. 2009 ([10.1371/journal.pone.0007153](https://doi.org/10.1371/journal.pone.0007153)), Heja et al. 2012 ([10.1186/1741-7007-10-26](https://doi.org/10.1186/1741-7007-10-26)) and Kersante et al. 2013 ([10.1113/jphysiol.2012.246298](https://doi.org/10.1113/jphysiol.2012.246298)) hold every sentence quoted from them. Gene rules read on the held v2.1.1 file: `MAR04691` SLC6A13 or SLC6A12 or SLC6A11 or SLC6A1; `MAR09613` SLC6A13 or SLC6A11 or SLC6A1. "None read names GAT-3" and "On SLC6A1 alone, as the sources name?" are withdrawn; V1, V2, question 3 and the Q6 cell are restated. The fix log's answer on SKF-89976a holds: Savtchenko does call it "the GAT-1 inhibitor", and the record states the identification as two sources put together. |
| 3 | substance B2, loops share nodes, R1, direction | **met** | The check's `scope_checks_output.txt` holds the numbers the additions give (T1 527 and 166; T2 +0.2 at a largest weight of 2.4; T3 gains 5, 3 and 1; T4 189 of 20,000, 177 changed). The counts are no longer read as exempt loops; result 3's bound and the solver remark are limited to an isolated loop; "its usual direction given" is withdrawn in 3.5, the Q21 cell, R2 and section 7 item 7; R1 is restated as the spectrum of D (J - I) on strongly connected components at equal and sourced rate sets, and R6 and question 5 follow it. T2 and T4 are reported as test values, which is the right standing. |
| 4 | substance B3, "in the thousands" and R3 | **met; the log's answer holds** | Novak and Tyson full text: the "< 10 min" sentence is there word for word and follows the inequalities at p = 2, Kd/Km = 10, so marking it a model prediction is right; "must be properly balanced" is of Figure 2f. "In the thousands", "about 27" and "about 10,000" are withdrawn for loop proteins in 3.2 and 3.5; the ratio 27 is marked as two systems; R3 is stated as the less physiological choice needing a recorded justification, and R4's gap is widened. Loop-protein half-lives and Schwanhausser's full text are recorded as not sourced and not settled; that is a new literature step and not a fault of the fix. |
| 5 | substance B4, reversal | **met; the log's answers hold** | Park full text: the textbook passage, "2% to 20% backward-to-forward flux" and "sufficiently forward driven ..." present; the 0.3 kJ/mol row and the slopes are re-labelled worked examples. The twofold bound is limited to medications, gene losses stated as not settled. The size argument was redone by hand here: y = (s - rho p)/(1 - rho) - 1; with s = 0 the depth below -1 is rho p/(1 - rho); for a one-site saturable step the reverse flux with the substrate removed is rho p (1 + a + b)/(1 + p b) of the resting forward flux. The table's eight values match (rho at 310 K: 0.212, 0.0206, 0.0064, 0.00006). "Majority" is withdrawn; 5,668 of 12,748 is in `loops_output.txt`. The three systems are stated as cultured cells, none brain. Question 2, V3, V4, 4.3 (e), 4.4 and the Q6 cell carry the narrowed statement. |

## Still blocking

**Under finding 2: the additions count Kersante et al. 2013 and Savtchenko et al. 2015 as two laboratories; they
share two authors.** According to PubMed, the authors of Kersante et al. 2013
([10.1113/jphysiol.2012.246298](https://doi.org/10.1113/jphysiol.2012.246298)) are Kersante, Rowley, Pavlov,
Gutierrez-Mecinas, Semyanov, Reul, Walker and Linthorst. The saved XML of Savtchenko et al. 2015 lists Savtchenko,
Megalogeni, Rusakov, Walker and Pavlov. Pavlov and Walker are on both. Three statements of the additions are
therefore wrong, and one of them is in a question put to the owner:

1. Section 8, addition (record line 1208): "Kersante et al. 2013 is independent of it and of works 15 to 18." It is
   independent of Heja's laboratory and of works 15 to 17; it is not independent of work 18.
2. 4.3 (c), the new table, row "takes GABA up, where release was looked for" (line 664): "two laboratories, two
   conditions". Read: two papers with shared authors, two conditions.
3. Question 3, restated (line 1091): "GAT-3 is shown taking GABA up during evoked activity by two." Two things are
   off. The count, as above. And the condition: only Kersante's finding is during evoked activity (K(+)-induced
   depolarization, in vivo); Savtchenko's sentence is about the holding current in slices with GAT-1 blocked
   ("GAT-3-mediated GABA uptake regulates [GABA]e around pyramidal cells in the absence of GAT-1 activity"). The fix
   log says the table row was corrected for this; the question was not.

Why it blocks: question 3 asks the owner to rule on a gene under "No gene is chosen by analogy", and the evidence
against GAT-3 reversal is given more weight than it has. Fix: a dated addition (the record's rule) correcting the
three statements, such as "GAT-3 is shown taking GABA up by two papers that share two authors (Pavlov, Walker):
during evoked activity in vivo (Kersante et al. 2013) and in slices with GAT-1 blocked (Savtchenko et al. 2015)".

## Not blocking

1. **527 + 166 = 693, not 701.** The check's T1 uses the record's generator settings with another seed (its own
   comment says so), so it does not split the record's 701 cases; it splits 693 of its own. The addition to 3.1,
   item 4 ("splits them") reads as if it were the same cases. The three-to-one direction is unaffected.
2. **Where the BRENDA edge lands.** The module lands an edge on the enzyme's protein node after the gene and
   protein split and on its gene node before it. The addition says "protein node" without the condition; it is the
   right statement for a graph built after the split, and the addition already says no v5 graph was read.
3. **"A second laboratory" for the near-equilibrium statement** is qualified in the new table (Savtchenko cites
   the first laboratory's review) while the original "Reading" bullet stands unmarked; the header's rule that the
   addition holds covers it.
4. **The back-flux script is in the scratchpad**, not beside `derivation_checks.py`:
   `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/FIX-SETTLE-LOOPS/back_flux_bound.py`
   and `back_flux_bound_output.txt`, likewise the check's `scope_checks.py` and the fix pass's
   `pubmed_abstracts_fix_pass.md`. The record cites all three by scratchpad path; a session filing the record should
   move them into `settle_loops_reversal_and_sign_2026-12-12/` first, since the scratchpad can be cleared.
5. **Section 1's "30 works"** is left as written and corrected in section 8 (33 works, 27 abstracts); section 1 has
   no addition pointing there.
6. **Still owed, as the fix log says:** half-lives of the oscillators' proteins and Schwanhausser's full text;
   pool changes under complete gene losses; free energies in brain; the Ki of tyrosine at human tyrosine
   hydroxylase and what BRENDA's phenylalanine record reports. On Opus: bib entries and licences for works 31 to
   33 and the word-for-word recheck of the introduced quotations (this pass checked 20 of them against the saved
   copies and the three abstracts against PubMed; all were present). The twenty non-blocking findings of the two
   checks are not applied.
7. `tests/test_documentation_process.py` was not run by this pass; the `.fix.progress.md`, `.recheck.md` and
   `.recheck.progress.md` files are not registered in `configs/documentation_registry.json`.

## What this pass did not do

It did not re-derive results 1 to 3 of section 3.1 or re-run `scope_checks.py` (the fix pass's rerun file
`scope_checks_rerun.txt` exists; the output read here is the check's). It read no full text beyond the saved copies.
No reply was stopped by a classifier and the model did not change.
