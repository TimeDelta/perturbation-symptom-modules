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

## Round 2: the review's four findings (6 December 2026)

Started from `8c517e2e`. Read the review of round 1 (four minor findings) and checked each against the repository
before acting on it.

### (b) TRPC4AP's wording in `experiments/build_neuronal_graph_variant.py`

Read: section 5 of `docs/item37_rulings_draft_2026-11-13.md` (the session's proposal and the owner's "that makes way
more sense for c. confirm c split."; the text was first committed in `008b2f99`, "Keep the owner's rulings of 13
November 2026 on amendment item 37 in a registered draft"); row 13 of section 3 of
`docs/records/2026-11/item37a_pass_check_2026-11-28.md` ("TRPC4AP | UniProt Q8TEL6 | holds | Quotation found."); and,
read only, row 13 of the pass's untracked values table (`data/raw/public_pages/fable_passes_2026-11-27/item37a/
values.csv` in the main checkout and its `check_2026-11-28/values.checked.csv`): value "not a pore subunit: E3
ubiquitin ligase component", quotation from Q8TEL6's "Subunit structure" field, verdict "holds".
Found: the finding holds. Q8TEL6 is the source the 27 November pass read for the row, not the ruling's own source,
and its line backs "not a pore subunit (E3 ligase component)"; round 1's wording ("TRPC4AP's row rests on UniProt
Q8TEL6"; reason "its source, UniProt Q8TEL6") made it sound like the ruling's.
Done: the comment now says the owner's words are of 13 November 2026, that the removal was ruled then, that the pass
of 27 November then read Q8TEL6 for the row and that the check of 28 November found that entry's line, which supports
"not a pore subunit (E3 ligase component)", in the saved copy and the row holding (section 3, row 13); the bullet
rewrapped to 120 columns with no word lost (checked by script). The reason string says "ruled on 13 November 2026"
and that the pass and check of 27 and 28 November found Q8TEL6's line supports "not a pore subunit (E3 ligase
component)", keeping "37a (v)", the rulings draft path and the check record path that
`tests/test_reactome_import.py` asserts. No test reads the changed words, so no test changed; `git grep` finds no
copy of the old wording. The old wording was on this branch only, so no dated history line is added for it.
Tests: the eight test files that import the script: 144 passed, 6 skipped.
Next: commit; then (a), the registry entry and the topic.

Committed as the commit after `8c517e2e` ("37a (v) TRPC4AP: say the removal was ruled on 13 November and what Q8TEL6's
line supports").

### (a) Registering this log

Read: the entries the other branches of this round added for their logs (`v5-pore-flux-9112c` and
`v5-rebuild-wiring`), and `tests/test_docs_index.py`, which requires every registered document to have a topic.
Found: the finding holds; the log was committed unregistered, which is what
`test_every_tracked_document_is_registered_and_every_entry_is_tracked` failed on. `topic_of` gave the log "Other
documents", which `test_the_start_list_names_registered_documents_and_every_registered_document_has_a_topic` refuses
once the log is registered (the logs of `v5-pore-flux-9112c` and `v5-rebuild-wiring` get "Other documents" too, and
neither branch adds a rule; left to them).
Done: an entry under "documents" in `configs/documentation_registry.json` (class `draft`, recorded 2026-12-06, a
"what" in the form of the other logs), written with `json.dumps(indent=2, ensure_ascii=False)` and a trailing newline
after checking the file round-trips unchanged; and a rule `docs/v5_small_fixes_*.md` in `TOPICS` of
`experiments/generate_docs_index.py`, beside `docs/v5_small_items_*.md` under "Documentation and jobs".
Tests: `tests/test_docs_index.py`: 12 passed, 1 failed, `test_the_committed_page_is_current` (docs/README.md, a
generated page this pass does not regenerate).
Next: commit; then (c), the 9.114 addition.

Committed as `c1798821` ("Register the v5 small fixes pass's progress log as a draft and give it a topic"); step (b)
was `64cad551`.

### (c) The reach of the 9.114 addition

Read: the addition of 6 December 2026 in row 9.114 and sections 3 and 5 of
`docs/records/2026-12/ion_currency_constants_buffering_2026-12-05.md`.
Found: the finding holds. The addition said the record tabulates "regulation constants outside BRENDA for the
targets this row names"; the record finds none for ARSB and HAO1 (rows 3.23 and 3.24, "not found outside BRENDA",
and section 5, "ARSB and HAO1: no chloride constant in Europe PMC or PubMed (two indexes each)") and for ACE2 a fold
change, not a constant (row 3.20; section 5, "ACE2 (a fold change, no constant)").
Done: one anchored replacement in row 9.114 (anchor "regulation constants outside BRENDA for the targets this row
names, and elasticities", asserted once; a line-by-line comparison shows only that fragment changed), so it reads
"for some of the targets this row names and none for others (none for ARSB and HAO1 in Europe PMC or PubMed, and for
ACE2 a fold change, not a constant)". Row now 18,854 characters, under the 19,000 ceiling. Status entry re-stamped
with `check_decision_status.py --stamp 9.114`, class and reason unchanged (the reason does not state the coverage).
Committed alone with `configs/decision_status.json` as `20e79072`.
Tests: `tests/test_decision_log_integrity.py` and `tests/test_decision_status_current.py`: 18 passed.
Next: (d), the runbook's quotation of 9.153.

### (d) 9.153's status in `docs/confirmatory_runbook.md`

Read: the runbook's item 40 bullet and 9.153's status cell (the last cell of its row, split on unescaped pipes).
Found: the finding holds; the runbook quoted the cell as it read before 5 December 2026 ("owed before the build: the
pilot of item 40 (7), which proposes the tolerance and the time budget for the owner").
Done: the quotation replaced by the current cell verbatim, with the lead-in "Decision 9.153's status, as its row reads
on 6 December 2026:", as round 1 did for 9.132; the bullet rewrapped to 120 columns. The sentence after it (the
planted-network part built and run in `23aef69` and `d637572`; the confirmatory-graph part, the tolerance and the
time budget not done) is still true and kept. A script confirms each status the runbook quotes is in its row's cell:
9.132 and 9.153 verbatim and whole, and the quoted parts of 9.131 and 9.150. The commits and files the new quotation
and the bullet name exist on `origin/main`.

Committed as `32d3977d` ("Confirmatory runbook: quote 9.153's current status").

### Round 2 tests (6 December 2026, at `32d3977d`)

`tests/test_decision_log_integrity.py`, `tests/test_decision_status_current.py`, `tests/test_docs_index.py`,
`tests/test_reactome_import.py` and `tests/test_documentation_process.py` together: 140 passed, 2 skipped, 4 failed,
each on a generated page this pass does not regenerate: `test_the_committed_page_is_current` (docs/README.md),
`test_the_decision_history_is_current` (9.114 changed), `test_the_status_page_and_the_readme_block_are_current`
(docs/status.md and docs/README.md) and `test_the_file_index_is_current`. The registration test that failed in round
1 now passes. `tests/test_study_sheet_diagrams_current.py`: 61 passed, 1 failed, `a7538790-dcbd` on `decision:9.114`
as in round 1; what it shows ("Limit (9.114, open): BRENDA's Ca2+, Na+ and K+ regulation sits on currency copies that
send nothing.") stays true after (c), which changes the account of a literature record and no graph; the landing
session re-stamps it. The eight test files that import `experiments/build_neuronal_graph_variant.py`: 144 passed, 6
skipped (step (b)).
Left for the landing session: the generated pages and the stamp above. Not pushed.

## Round 3, after the second review (6 December 2026)

Four items from the round 2 review, each verified before it was done. Engineering only; no outside source read.

### (1) The 9.114 addition's list of targets without a constant

Read: the addition of 6 December 2026 in row 9.114 and sections 3 and 5 of
`docs/records/2026-12/ion_currency_constants_buffering_2026-12-05.md`.
Found: the finding holds. The parenthetical named ARSB, HAO1 and ACE2 and left out TTYH2 and TTYH3, which the record
also gives no constant (row 3.5, "none", "not anion channels; the Ca2+ they bind is extracellular"; section 5, "That
TTYH2/3 are not channels (two structural papers)"). The record's own list of the row's targets (its GtoPdb paragraph:
NALCN, RyR1-3, calmodulin, ANO1, the bestrophins, TTYH, MPO, ARSB, CA3, HAO1, ACE, ACE2) has a constant for every
other one (calmodulin 3.1-3.2, ANO1 3.3, BEST1 3.4, the RYRs 3.6-3.8, NALCN 3.11, ACE 3.18-3.19, MPO 3.21, CA3 3.22).
No other target the row names is listed in the record without a constant (the WNK kinases of row 3.25, a rank order
with no constant, are not named in the row).
Done: one anchored replacement in row 9.114 (anchor "(none for ARSB and HAO1 in Europe PMC or PubMed, and for ACE2 a
fold change, not a constant)", asserted once; a check confirmed the rest of the row is unchanged), so it reads "(none
for TTYH2 and TTYH3, which two structural papers find are not channels; none for ARSB and HAO1 in Europe PMC or
PubMed; and for ACE2 a fold change, not a constant)". Row now 18,931 characters, under the 19,000 ceiling. Status
entry re-stamped with `check_decision_status.py --stamp 9.114`, class and reason unchanged. Committed alone with
`configs/decision_status.json` as `b02bb5a1`. Its message says every other target "the row names" has a constant;
read that as the targets the record takes as the row's own (the list above), since the row also names proteins the
record did not take up (PMCA, CASR's route and others).
Tests: `tests/test_decision_log_integrity.py` and `tests/test_decision_status_current.py`: 18 passed.

### (2) The registry's description of the record

Found: the finding holds; the "what" of the record in `configs/documentation_registry.json` said "regulation
constants outside BRENDA for the targets the row names".
Done: one anchored replacement in the string (asserted once; the file still parses), so it reads "for some of the
targets the row names and none for others (none for TTYH2 and TTYH3, ARSB and HAO1, and for ACE2 a fold change, not
a constant)". Committed alone as `879b41f4`. `docs/README.md` shows this text and is a generated page, left for the
landing session.
Tests: `tests/test_docs_index.py` and `tests/test_documentation_process.py`: 74 passed, 4 failed, the same four
generated pages as round 2.

### (3) TRPC4AP's wording and the naming of the pass and its check

Read: row 13 of `data/raw/public_pages/fable_passes_2026-11-27/item37a/values.csv` in the main checkout, read-only
(value "not a pore subunit: E3 ubiquitin ligase component"; quotation from UniProt Q8TEL6's subunit structure); the
tracked check record, section 3, row 13 ("TRPC4AP | UniProt Q8TEL6 | holds | Quotation found.") and its status line
("the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026"). `git grep` finds the
row's value in no tracked file, so it is not quoted.
Found: both findings hold. "not a pore subunit (E3 ligase component)" was in quotation marks in the comment and the
reason string, and no file holds it; the TRPV5 and TRPV6 reasons said "Fable passes of 27 and 28 November 2026".
Done: in `experiments/build_neuronal_graph_variant.py` the comment now says the pass read Q8TEL6 for the row, "whose
value in the values table is that TRPC4AP is not a pore subunit but an E3 ubiquitin ligase component", and that the
check found the row's quotation of that entry in the saved copy and the row holding; the bullet is rewrapped to 120
columns with no word lost. The three 37a (v) reasons name "the Fable pass of 27 November 2026" and "its independent
Fable check of 28 November 2026"; TRPC4AP's says the value without quotation marks. The three literals are rewrapped
under 140 columns. `tests/test_reactome_import.py` asserts each 37a (v) reason names the pass and its check, and its
docstring says so. Committed as `b91a6db1`.
Tests: the eight test files that import the script and `tests/test_decision_log_integrity.py`: 153 passed, 6 skipped.

### Round 3 tests (6 December 2026)

Besides the above: `tests/test_study_sheet_diagrams_current.py`, `tests/test_decision_status_current.py` and
`tests/test_decision_log_integrity.py`: 79 passed, 1 failed, `a7538790-dcbd` on `decision:9.114`, as in rounds 1 and
2; its one 9.114 text stays true, and the landing session re-stamps it. The registry "what" of this log describes
rounds 1 and 2 and not this round; the landing session may extend it. Not pushed.

At landing on main on 6 December 2026 the commits were replayed and the hashes above rewritten to the commits on main.
