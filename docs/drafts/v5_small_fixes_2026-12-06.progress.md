# Progress log: v5 small fixes (6 December 2026)

Engineering pass on branch `v5-small-fixes` (worktree
`/home/user/perturbation-symptom-modules/.claude/worktrees/wf_f8d10e0b-43c-4`), started from `origin/main` at
`e41c10d8`. Three stale statements found by the v5 blocker sweep, each its own commit: (1) the 9.114 row and its
status entry, (2) the item 37a removal comment and reason strings in `experiments/build_neuronal_graph_variant.py`,
(3) the quotation of 9.132's status in `docs/confirmatory_runbook.md`. No outside source is read.

## Step 0 (6 December 2026)

Done: checked out `v5-small-fixes` from `origin/main`; `git log --oneline -1` shows `e41c10d8 Regenerate the pages
after registering the 9.161 (g) reading`.
Next: read row 9.114, its status entry and the record
`docs/records/2026-12/ion_currency_constants_buffering_2026-12-05.md`.

## Step 1: decision 9.114 (6 December 2026)

Read: the whole row 9.114 of `docs/open_decisions.md` (17,208 characters; it ended with the 7 November addition,
"reading the constants and buffering capacities from the literature does not depend on the graph and may go ahead");
its entry in `configs/decision_status.json` (class `session`, reason "the literature reading of constants and
buffering (Fable) may go ahead; the graph counts wait for the signalling layer, then your ruling"); the record
`docs/records/2026-12/ion_currency_constants_buffering_2026-12-05.md` (committed in `b619b7ea` and `c6e88b51`,
registered in `b7df4571`): its summary, sections 1-2 tables, its two "for the owner" findings (section 3c, five named
targets that do not see the cytosolic pool; section 4 (iii) note, Na+ and K+ not saturating at the membrane targets
read, bearing on option (a')) and section 5 (well and weakly measured).
Done: a dated addition of 6 December 2026 at the end of the row's text, by one uniquely-anchored replacement (anchor
"... may go ahead. | open |", asserted once; script in the session scratchpad), naming the record, what it holds in two
sentences taken from it, and what remains (the graph counts after the signalling layer, then the owner's ruling, with
the record's two findings for the owner). Row now 18,733 characters, under the 19,000 ceiling. Status entry set with
`check_decision_status.py --set 9.114 session "..."`: class kept `session`, since the row still says the graph counts
wait on the signalling layer before the owner's ruling.
Found: `tests/test_decision_log_integrity.py` and `tests/test_decision_status_current.py` pass (18). The diagram test
flags `a7538790-dcbd` ("What the graph holds, as built") on `decision:9.114`; it shows "Limit (9.114, open): BRENDA's
Ca2+, Na+ and K+ regulation sits on currency copies that send nothing.", which stays true (the addition records a
literature reading and changes no graph). Not re-stamped, as the brief says. Copies of the old reason remain only in
dated drafts and records (`docs/drafts/status_cell_sweep_2026-12-05.progress.md` line 196,
`docs/records/2026-11/open_decision_triage_2026-11-24.md`), which are history, and in generated pages left to the
landing session.
Next: commit the row and the status entry; then step 2, `experiments/build_neuronal_graph_variant.py` lines 115-150.

Committed as `5d263243` ("9.114: record that the constants and buffering reading is done").

## Step 2: the 37a (v) rows of `experiments/build_neuronal_graph_variant.py` (6 December 2026)

Read: the comment and `REACTOME_ENTITY_MEMBERS_REMOVED` (lines 100-146 before the change); the record
`docs/records/2026-11/item37a_pass_check_2026-11-28.md` (status paragraph, section 1 item 3, section 3 rows 13, 25
and 90-92, section 4 item 4, section 5 rows new10 and new11 and its second-source table, section 7 item 11, section 8
question 3); `docs/drafts/item37_pass_checks_for_the_owner_2026-11-28.md`, the 37a section; the rulings draft's
section 5 and `docs/preregistration.md` 37a (v), to keep the ruled wording.
Found: the check gives TRPC4AP's row (pass row 13, UniProt Q8TEL6) the verdict "holds", "Quotation found"; the
quotation itself is in the pass's untracked values table, not in the repository. For TRPV5 and TRPV6 the pass (Kumar
et al.) and the check (Dong et al. 2012, Jeong et al. 2024) found rodent evidence that splits; no current, no human
tissue; question 3 of section 8 asks the owner whether it meets 37a (v). No later ruling on it in the repository
(`git grep TRPV6` outside the record and the drafts finds only the ruled wording of 20 November 2026).
Done: the comment now names the pass and the check and says what they found, with a dated line that until
6 December 2026 it said the rows rested on the rulings alone; the TRPC4AP reason names its source and the check's
verdict; TRPV5 and TRPV6 now have one reason each (they differ), each keeping "37a (v)" and the rulings draft path,
naming the record, and saying the evidence and that whether it meets 37a (v) is the owner's question, so it stays
out as ruled. `tests/test_reactome_import.py::test_the_member_removals_of_amendment_37a_are_the_ruled_rows_and_no_others`
reads these strings (it asserts "37a (v)" and the rulings draft path in each); it gains an assertion that each 37a (v)
row names the check record, and its docstring says so. No generated file holds the strings (`git grep` of "scaffold
rather than a pore subunit" finds only the script and `docs/preregistration.md`'s ruled text).
`git grep -n 'owed to a Fable check\|no source read for it\|no pass has shown'` now finds nothing.
Tests: the eight test files that import the script (`test_chebi_charge_guard`, `test_chloride_charge_fix`,
`test_curated_mechanisms`, `test_mixed_pore_weights`, `test_organelle_channel_annotations`, `test_reactome_import`,
`test_reactome_release_link`, `test_registration_matches_the_code`): 144 passed, 6 skipped. No study-sheet diagram
or passage depicts the script or the test (the diagram test still flags only `a7538790-dcbd` on `decision:9.114`).
Left as history: the rulings draft's dated addition of 20 November 2026 ("Whether either channel sits on any central
cell class is to be checked on Fable"), which is framed with its date.
Next: commit; then step 3, `docs/confirmatory_runbook.md` lines 80-90 and 9.132's status cell.

Committed as `2cb1f315` ("37a (v) removal rows: say what the Fable check of 28 November found").

## Step 3: 9.132's status in `docs/confirmatory_runbook.md` (6 December 2026)

Read: the runbook's list of items registered after 7 November 2026 (lines 80-100) and 9.132's status cell (the last
cell of its row in `docs/open_decisions.md`, split on unescaped pipes). The runbook quoted "registered 23 Nov 2026;
open: the eight `[R n]` rules (`[R 7]` withdrawn), the nineteen `[P n]` values, and the records and rebuild listed
here"; the cell now names `[R 8]` alone as open, with `[R 1]`-`[R 6]` filled, ruled or answered, and the ChEMBL
identifier-cache repair built (commit `f71a3aa`, which exists).
Done: the quotation replaced by the current cell, verbatim (checked by script: the cell, in quotes, is a substring of
the runbook with its line wraps joined), and the lead-in made "Decision 9.132's status, as its row reads on 6 December
2026 ("here" being the row):", so the sentence stays true after the row changes again and the cell's "listed here"
is not read as the runbook.
Found, not fixed (outside this step): the runbook's quotation of 9.153's status (item 40, lines 97-99 now) no longer
matches its cell, which since 5 December 2026 reads "owed before the build: the rest of the pilot of item 40 (7), the
timing of a level and a cycle on the confirmatory graph, which waits on the v5 rebuild ...". The quotations of 9.131
(the part dated 23 November) and 9.150 are still in their cells.
Tests: `tests/test_decision_log_integrity.py` passes (9). `tests/test_documentation_process.py`: 70 passed, 4 failed,
each for a page this pass does not regenerate or for this unregistered log:
`test_every_tracked_document_is_registered_and_every_entry_is_tracked` (this progress log),
`test_the_decision_history_is_current` (the 9.114 row changed), `test_the_status_page_and_the_readme_block_are_current`
(9.114's status entry changed) and `test_the_file_index_is_current` (this progress log is a new file).
`tests/test_study_sheet_diagrams_current.py`: 61 passed, 1 failed, `a7538790-dcbd` on `decision:9.114` only (step 1).
Next: commit; return the result.
