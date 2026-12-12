<!-- A record: corrected by a dated addition, not by an edit. -->

# Second verification of the fix to `settle_loops_reversal_and_sign_2026-12-12.md`

12 December 2026. Research, run on Fable 5.2 (`claude-fable-5-2`). Scope: the one blocking finding of the first
verification (`settle_loops_reversal_and_sign_2026-12-12.recheck.md`, "Still blocking") and the fix logged in
`settle_loops_reversal_and_sign_2026-12-12.fix2.progress.md`. Log:
`settle_loops_reversal_and_sign_2026-12-12.recheck2.progress.md`. Nothing but this report and its log was written.

**Result: the finding is met. Nothing is still blocking.**

## Finding 1: Kersante et al. 2013 and Savtchenko et al. 2015 counted as two independent laboratories

**Met.**

**The premise, checked again.** According to PubMed, the authors of Kersante et al. 2013
([10.1113/jphysiol.2012.246298](https://doi.org/10.1113/jphysiol.2012.246298)) are Kersante, Rowley, Pavlov,
Gutierrez-Mecinas, Semyanov, Reul, Walker and Linthorst, and those of Savtchenko et al. 2015
([10.1038/ncomms7597](https://doi.org/10.1038/ncomms7597)) are Savtchenko, Megalogeni, Rusakov, Walker and Pavlov.
The saved XML `1f8c1b8867f70933.txt` lists the same five surnames. Pavlov (I) and Walker (MC) are on both.

**The conditions, checked again.** Kersante's abstract (according to PubMed): the rise of extracellular GABA under
"K(+)-induced depolarization" was "significantly potentiated by sole blockade of GAT-3", in "in vivo microdialysis
in freely moving rats". Savtchenko's full text (saved XML): SNAP5114 "applied following inhibition of the GAT-1
transporter resulted in a rapid significant ... increase in the inward current, indicating that GAT-3-mediated GABA
uptake regulates [GABA]e around pyramidal cells in the absence of GAT-1 activity". So only Kersante's finding is
during evoked activity.

**The three statements, each now corrected by an addition headed "Addition, 12 December 2026 (verification of the
fix)":**

| Statement | Where | Addition | Verdict |
| --- | --- | --- | --- |
| "two laboratories, two conditions" (4.3 (c) table, GAT-3 uptake row) | line 664 | lines 681-690: reads "two papers that share two authors, two conditions"; both author lists, with the DOI links; the two conditions stand | met |
| "GAT-3 is shown taking GABA up during evoked activity by two" (question 3, restated) | line 1101 | lines 1105-1110: the wording the finding proposed, word for word; adds that uptake during evoked activity rests on one paper, read as an abstract | met, on the count and on the condition |
| "Kersante et al. 2013 is independent of it and of works 15 to 18" (section 8) | line 1224 | lines 1234-1238: independent of works 31, 32 and 15 to 17; not independent of work 18 | met |

Section 9 carries a status paragraph (lines 1255-1261) that names the first verification, the three additions and
the fix log.

**Append-only.** `git diff --numstat` on the record against the worktree's HEAD gives 29 lines added and 0 removed.
The table row is left as written and its correction follows the bullets under the table; the record's header rule
(an addition holds where the two disagree) covers it. The fix log's answer on this holds.

**No other statement of the same count.** A search of the record for "laborator", "by two" and "GAT-3" finds the
count only at the three lines above.

**The independence statements the additions make, checked.** According to PubMed, the author lists of works 15 to 17
(Wu, Wang and Richerson 2001, [10.1523/JNEUROSCI.21-08-02630.2001](https://doi.org/10.1523/JNEUROSCI.21-08-02630.2001);
Wu, Wang, Diez-Sampedro and Richerson 2007, [10.1016/j.neuron.2007.10.021](https://doi.org/10.1016/j.neuron.2007.10.021);
Richerson and Wu 2003, [10.1152/jn.00317.2003](https://doi.org/10.1152/jn.00317.2003)) and of works 31 and 32 (Heja
et al. 2009, [10.1371/journal.pone.0007153](https://doi.org/10.1371/journal.pone.0007153); Heja et al. 2012,
[10.1186/1741-7007-10-26](https://doi.org/10.1186/1741-7007-10-26)) share no name with work 18 or work 33. So "work
33 is independent of works 31 and 32 and of works 15 to 17" holds, and so does the fix log's answer that line 628
("Two laboratories agree that GAT-1 sits near equilibrium at rest") and line 1199 ("work 18 is the independent one")
are not reached by the finding. Independence here is by author lists only; the qualification already in the table
(Savtchenko cites Richerson and Wu's review for the resting equilibrium) stands.

## Still blocking

Nothing.

## Not blocking

1. **The fix log and the fix pass's summary disagree on one point.** The log says works 15 to 17 "share no author
   with it on the lists read"; the summary says the author lists of works 15 to 17 were not re-read in that pass. The
   statement itself is right (checked here, above).
2. **Kersante's abstract also holds the second condition, in vivo.** It reports a contribution of GAT-3 "during
   simultaneous blockade of GAT-1 by NNC-711" in the freely moving rat. So uptake by GAT-3 with GAT-1 blocked is in
   both papers (in vivo and in slices), and uptake during evoked activity in one. The additions do not say this;
   nothing they say is wrong for it, and the two papers still share two authors.
3. **Carried over, untouched by this fix:** the six non-blocking notes of the first verification and the findings of
   the second mechanical check (`settle_loops_reversal_and_sign_2026-12-12.mech2.md`).
