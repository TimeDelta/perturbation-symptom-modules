<!-- A record: corrected by a dated addition, not by an edit. -->

# Progress log: second fix pass on `settle_loops_reversal_and_sign_2026-12-12.md`

12 December 2026. Research, run on Fable 5.2 (`claude-fable-5-2`). Task: apply the one blocking finding of the
verification (`settle_loops_reversal_and_sign_2026-12-12.recheck.md`, "Still blocking"). Edits: the record only, by
dated additions. No commit.

- Step 1. Read the record's 4.3 (c) addition and table (line 664), question 3 restated (line 1091), the section 8
  addition (line 1208), the verification report and the first fix log. Next: check the author lists.
- Step 2. Author lists checked.
  - Kersante et al. 2013, PMID 23381899, https://doi.org/10.1113/jphysiol.2012.246298: according to PubMed
    (connector, `get_article_metadata`), the authors are Kersante F, Rowley SCS, Pavlov I, Gutierrez-Mecinas M,
    Semyanov A, Reul JMHM, Walker MC, Linthorst ACE. The abstract holds "in vivo microdialysis in freely moving
    rats" and "sustained neuronal activation by K(+)-induced depolarization ... significantly potentiated by sole
    blockade of GAT-3", so its condition is evoked activity in vivo.
  - Savtchenko et al. 2015, PMID 25798861, https://doi.org/10.1038/ncomms7597: according to PubMed, the authors are
    Savtchenko L, Megalogeni M, Rusakov DA, Walker MC, Pavlov I. The saved full-text XML
    (`.../scratchpad/fable_queue_1212/SETTLE-LOOPS_pages/1f8c1b8867f70933.txt`) lists the same five surnames in the
    same order. Its GAT-3 sentence, re-read there: SNAP5114 "applied following inhibition of the GAT-1 transporter
    resulted in a rapid significant ... increase in the inward current, indicating that GAT-3-mediated GABA uptake
    regulates [GABA]e around pyramidal cells in the absence of GAT-1 activity". That is the holding current in
    slices with GAT-1 blocked, not evoked activity.
  - So Pavlov and Walker (same initials, I and MC) are on both papers. The finding holds on all three statements.
  Next: write the additions.
- Step 3. Record changed by additions alone (1,232 lines before, 1,261 after; `diff` against a copy taken before the
  change shows no line removed or altered). Each is headed "Addition, 12 December 2026 (verification of the fix)":
  1. 4.3 (c), after the last bullet of the earlier addition: the standing of the table's GAT-3 uptake row reads "two
     papers that share two authors, two conditions"; both author lists given; the row's two conditions stand; the
     other rows (Savtchenko as a second laboratory with respect to works 15 to 17) are not affected.
  2. 6.5, under question 3 restated: the last clause reads "GAT-3 is shown taking GABA up by two papers that share
     two authors (Pavlov, Walker): during evoked activity in vivo (Kersante et al. 2013) and in slices with GAT-1
     blocked (Savtchenko et al. 2015)"; uptake during evoked activity rests on one paper, read as an abstract.
  3. Section 8, at the end of the earlier addition: work 33 is independent of works 31 and 32 and of works 15 to
     17, and not of work 18.
  4. Section 9: a status paragraph naming the verification report, this log and the three additions.
  The table row itself was not edited (a table row cannot carry an addition beside it; the addition follows the
  bullets under the table).

## Finding by finding

| Finding | Fixed in the record | Where |
| --- | --- | --- |
| 1 (substance, verification of 12 December 2026): Kersante 2013 and Savtchenko 2015 counted as two independent laboratories; question 3 also wrong on the condition | yes | additions in 4.3 (c), question 3 of 6.5, section 8; status paragraph in section 9 |

## Answered here and not fixed in the record

- Nothing of the finding was left unfixed.
- Not touched, as outside this task: the verification's non-blocking notes, and the findings of the second
  mechanical check (`settle_loops_reversal_and_sign_2026-12-12.mech2.md`).
- Checked and left as written: line 628's "Two laboratories agree that GAT-1 sits near equilibrium at rest" and
  line 1183's "work 18 is the independent one" compare Savtchenko et al. with works 15 to 17 (Wu and Richerson), who
  share no author with it on the lists read; the finding does not reach them.

## Citations and quotations

No quotation was added or changed. No citation of the earlier text was changed. Added: the DOI link of Savtchenko et
al. 2015 beside its author list (the DOI was already in section 8's table, work 18), and the two author lists. No
work was added to section 8's table.

No reply was stopped by a classifier and the model did not change. No commit was made.

Finished, 12 December 2026.
