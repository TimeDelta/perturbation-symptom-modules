# Amendment item 37o, ruling Q4 (the duplicate proton merge) on main's Human-GEM v2.0.1 pin: working log (6 December 2026)

Engineering pass on Opus 5.5 (not research: no outside source is read). Branch `v5-proton-merge-37o` from
`origin/main` at `e41c10d8`, in the worktree `.claude/worktrees/wf_f8d10e0b-43c-3`. Ports commit `16201d7d` (local, on
the branch `humangem-v211-ready`, whose parent `a987ef1d` moves the pin to v2.1.1); neither the pin move nor step (3)
of decision 9.151 is taken. Committed locally, not pushed.

## Log

- 2026-12-06, step 0: branch created from `origin/main` (`e41c10d8`); read item 37o of `docs/preregistration.md`
  (line 3351), `git show 16201d7d` in full (message and diff of five files: the build script,
  `graph/compartment_ph.py`, `docs/cell_state_representation.md`, `tests/test_human_gem_identifier_guards.py` and
  that branch's `docs/drafts/human_gem_update_2026-12-04.progress.md`) and main's
  `tests/test_human_gem_identifier_guards.py`. Main's test file differs from the commit's parent: it keeps 17 rows in
  `ABSENT_FROM_CHEBI_PENDING_Q3`, names ChEBI 257 and six deuterated annotations, and does not import
  `PINNED_HUMAN_GEM_RELEASE`. Next: apply the code and doc hunks with `git apply --check`.
- step 1: `git show 16201d7d -- experiments/build_neuronal_graph_variant.py mechanistic_pathway_learning/graph/compartment_ph.py docs/cell_state_representation.md`
  passed `git apply --check` and applied cleanly (no hunk ported by hand). The commit's only other non-test file is
  that branch's progress log, which is not ported (absent on main). Checked that the code does not depend on v2.1.1:
  `reactome_small_molecule_mapper` reads `metsNoComp` of `read_human_gem_metabolites`, which main has; the three
  targets are on the v2.0.1 table on disk (`data/raw/Human-GEM/model/metabolites.tsv`, `version: 2.0.1` in
  `Human-GEM.yml`): MAM02039 (BiGG h, KEGG C00080, CHEBI:24636, nine compartments c g l m n x r e i), MAM00821
  (3moxtyr, C05587, CHEBI:742324, c and e), MAM01597 (coa, C00010, CHEBI:1146900, c g l m n x r e). The importer
  (`graph/reactome_import.py` about line 531) keys a small molecule's node on the base the mapper returns plus
  Reactome's compartment letter, so the merge needs no importer change. Next: fix the new comments for main.
- step 2: comments fixed for main. `experiments/build_neuronal_graph_variant.py`: the comment above
  `REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM` now dates the second nodes to "every build before this merge landed on main
  on 6 December 2026", frames the 4 December 2026 measurement as history, cites the message of commit `16201d7d` (and
  this log, which copies its counts below) in place of the absent `docs/drafts/human_gem_update_2026-12-04.progress.md`,
  and says that on the v2.0.1 release `scripts/fetch_raw_sources.sh` pins the bridge reaches neither 3MT nor CoA (the
  Q3 rows), with v2.1.1's ids named as upstream's. `graph/compartment_ph.py`: "4 December 2026" as the date of the
  merge becomes 6 December 2026 (on main), the 4 December measurement kept as dated history, the build commit named.
  `docs/cell_state_representation.md`: the same. Next: port the test hunks by hand.

  The counts of commit `16201d7d`'s message, copied here so that a file on main holds them (measured on 4 December
  2026 by that session; Human-GEM metabolic layer, ChEBI 258, Reactome v98, the build's own ion, transmitter,
  curated-reaction and catalysis tables): v2.0.1 before the merge, hydron 7 nodes (CHEBI15378 c, e, i, l, m, r, v)
  and 90 edges (46 substrate_of, 44 product_of); 3MT 1 node (CHEBI1582c) and 3 edges; CoA-SH 2 nodes (CHEBI57287c,
  n) and 4 edges. After: second nodes 62 -> 52, nodes 26,911 -> 26,902 (ten gone, MAM02039v added), edges unchanged
  at 83,400; the 90 hydron edges on MAM02039 c 43, m 14, v 14, e 8, i 6, l 3, r 2. v2.1.1: only hydron had second
  nodes (7 nodes, 90 edges); after the merge 57 -> 50 second nodes, edges unchanged.
- step 3: test hunks ported by hand to `tests/test_human_gem_identifier_guards.py`. Kept main's 17 rows of
  `ABSENT_FROM_CHEBI_PENDING_Q3` and main's "ChEBI 257" wording (Q3 rides with the pin move). The rename of
  `LABELLED_PENDING_Q4` to `LABELLED_LEFT_AS_HUMAN_GEM_GIVES_IT` is taken: its reasoning holds on v2.0.1, since
  MAM02039 carries CHEBI:24636 on every one of its nine rows and no row of `configs/human_gem_corrections.csv` gives it
  another ChEBI id (its only mentions there are as a participant of MAR02560 and MAR02571). The comment says "since 6
  December 2026" and "on main"; main's comment that the merge "is not yet built" is replaced. The module docstring's
  paragraph on listed cases now says the proton's case is listed for good, which the commit had left saying every
  listed case waits on a ruling. Added the mapper test as the commit has it, and the data test rewritten for v2.0.1:
  the bridge alone gives None for all three ids, with a docstring that says why (hydron: CHEBI:24636; 3MT and CoA:
  the Q3 rows, now asserted to be in `ABSENT_FROM_CHEBI_PENDING_Q3`) and that the expectation changes with the pin
  move of 9.151; the test is renamed to say so. The module-level import of `human_gem_metabolites_by_chebi` makes the
  function-local one in the pristanic-acid test redundant, so that one is removed. Next: run the tests on the data.
- step 4: `data/raw/Human-GEM` linked to the main checkout's (v2.0.1), `data/raw/chebi` to
  `data/raw/_held_copies_2026-12-04/chebi` (`data-version: chebi/258`, dated 04:12:2026). Before the test port main's
  file gave "14 passed in 15.85s"; after it, `PYTHONPATH=. python -m pytest -q -p no:cacheprovider -rs
  tests/test_human_gem_identifier_guards.py` gave "16 passed in 18.23s", none skipped (checked with -v: both
  ChEBI-dependent data tests and the new data test PASSED). So on v2.0.1 with ChEBI 258 the bridge alone maps none of
  CHEBI:15378, CHEBI:1582, CHEBI:57287, and each KEGG id C00080, C05587, C00010 is held by its target base alone.
  Next: the second-node measurement, if the commit gives a command.
- step 5: `git grep` for "not yet built", "LABELLED_PENDING_Q4", "Q4", "hydron", "second H+", "37o", "CHEBI15378",
  "two pools", "vacuole". Code comment fixed: `tests/test_linear_response_encoder.py`
  `test_the_governing_proton_node_is_the_pool_the_reactions_use` said in the present tense that "Two pools describe one
  species" and called `v` the vacuole; now dated to graphs built before the merge reached main and `v` named the
  vesicle lumen, as `graph/reactome_import.compartment_letter` makes it ("vesicle lumens become v"). Test passes. No
  decision row, `configs/decision_status.json` entry or status cell states Q4 unbuilt as a fact (9.132's status names
  "the records and rebuild listed here" and its row does not mention the proton; 9.151's only "merge" is upstream's
  merge commits), so no decision-log commit. Left as they are and listed for the owner: `docs/preregistration.md`
  item 22a (line 1743, registered text: two pools, "only the Reactome copy propagates", Reactome's node governing "the
  vacuole") and 37o (line 3361, "the build carries a second H+", the state the ruling changes); study-sheet diagrams
  `236f9823-56fb` and `64d7b2e6-81e2`, which list the H+ merge under "Also decided, not built" and whose registry
  entries do not list `experiments/build_neuronal_graph_variant.py`, so the guard does not flag them;
  `docs/exploration_queue.md` lines 545-566 (dated 7 and 20 November 2026 measurements on the v5 graph of 12
  November, naming `CHEBI15378l`); `docs/research_summary.md` row of 13 October 2026 ("a second Reactome pool ... was
  the only one propagating"); `mechanistic_pathway_learning/graph/compartment_resting_ph.py`, whose "v" entry calls the
  compartment the vacuole and holds it at the lysosome's 4.7, where the importer's `v` is a vesicle lumen (a value
  needs a source, so not touched). Next: study-sheet guard, documentation tests, commit.
- step 6: `PYTHONPATH=. python -m pytest -q -p no:cacheprovider tests/test_study_sheet_diagrams_current.py`: "3 failed,
  59 passed", the three being diagram `081c3c6e-6907` and passages `mtp7zsmsxgy.20783` and `mtp7zsmsxgy.28782`, each
  for `file:mechanistic_pathway_learning/graph/compartment_ph.py` (its docstring and one comment changed; its
  computation did not). Read: `081c3c6e-6907.jsx` shows "h × exp(−(ΔpH / width)²), ΔpH = −log10(1 + s · proton
  deviation)", "Learns s, and width in 0.7–2.8 (seed 1.5), per compartment; s uncalibrated, ≈ 1" and "Currency
  metabolites receive but do not send", all still true. The passage titled "bottleneck and pH facts" is, by its title,
  `docs/study_sheet.md` line 87 ("The pH multiplier has learned parameters, but its sensitivity starts at 1 and
  `calibrate_ph_sensitivity` is never called ..."), still true. The "equations table" (line 216 on) has the row
  "Compartment pH weight | ΔpH = −log10(1 + s·δ), w = exp(−(ΔpH/width)²) | s sensitivity (never calibrated, so ≈ 1),
  δ proton deviation; applied after the loop as built, inside it under item 37f (not built)", still true. None is
  re-stamped (left to the session). Other tests run: the eight files that name the build script or the importer
  (`test_chebi_charge_guard`, `test_chloride_charge_fix`, `test_curated_mechanisms`, `test_mixed_pore_weights`,
  `test_organelle_channel_annotations`, `test_reactome_import`, `test_reactome_release_link`,
  `test_registration_matches_the_code`): "147 passed, 3 skipped"; `test_linear_response_encoder.py -k "ph or
  proton"`: "10 passed". The second-node measurement is not repeated: commit `16201d7d`'s message gives no command
  (it cites that branch's progress log, which names `hg_update/measure_duplicate_nodes.py --merge`, a script in no
  file on main or in this worktree).
- step 7: `PYTHONPATH=. python -m pytest -q -p no:cacheprovider tests/test_decision_log_integrity.py
  tests/test_documentation_process.py` before this log was tracked or registered: "74 passed in 158.58s". This log is
  then registered as a draft in `configs/documentation_registry.json` (CLAUDE.md: a new document is registered before
  it is committed), which makes the generated index pages stale until the session regenerates them at landing; no
  generator is run here. Next: commit, then the documentation tests again on the committed state.
- step 8: committed as `d2f49c97`. On the committed state: `tests/test_decision_log_integrity.py` and
  `tests/test_documentation_process.py` gave "2 failed, 72 passed in 162.19s", the two being
  `test_the_status_page_and_the_readme_block_are_current` and `test_the_file_index_is_current`, both generated pages
  this pass does not regenerate (the new draft is registered and tracked, so `docs/status.md`, the README block and
  `docs/file_index.md` would list it); `tests/test_human_gem_identifier_guards.py` and
  `tests/test_study_sheet_diagrams_current.py` gave "3 failed, 75 passed", the three the study-sheet entries of
  step 6. Nothing pushed. Done; the session regenerates the pages, checks and re-stamps the three study-sheet entries
  and runs the full suite at landing.
- step 9, 6 December 2026, fix round after the review of the port (engineering on Opus 5.5, no source read). Each
  finding was checked before it was acted on.
  - Citations. Commit `16201d7d` is on no remote ref (`git branch -a --contains 16201d7d`: `humangem-v211-ready`,
    `humangem-v211-adjudicated` and one worktree branch, all local) and is not an ancestor of `origin/main`, so a
    comment citing it would not resolve on main. The comments of `graph/compartment_ph.py`,
    `docs/cell_state_representation.md`, `experiments/build_neuronal_graph_variant.py` and the docstring of
    `test_on_the_pinned_release_the_bridge_alone_reaches_no_target_and_each_target_is_one_species` now say the merge
    was first built on 4 December 2026 on a branch main does not hold, and cite this log, which holds its counts as
    history (step 2), in place of the hash. This log keeps naming `16201d7d` as the commit it ported, which is the
    record of what was done. The registry line of this log in `configs/documentation_registry.json` also names it; it
    is not a code comment and is left for the session to decide.
  - Two consequences of the merge, as that commit's message stated them for the 4 December 2026 measurement on
    Human-GEM v2.0.1 (recorded here so a file on main holds them). First, a node Human-GEM does not describe appears:
    `MAM02039v`, the vesicle lumen's proton, currency like the other nine proton nodes, carrying 14 of the 90 hydron
    edges. Second, coenzyme A's 4 Reactome edges move from `CHEBI57287c` and `CHEBI57287n` (Reactome's "CoA-SH",
    which were not currency) onto `MAM01597c` and `MAM01597n`, which are, so the coenzyme A of those Reactome reactions
    receives and no longer sends. Checked against the code: Human-GEM's SBML names `M_MAM01597c` "CoA", which
    `tag_currency_metabolites.normalised_names` lowers to "coa", a member of `DEFAULT_CURRENCY_METABOLITE_NAMES`; and
    the importer keys a mapped small molecule's node as the base plus Reactome's compartment letter
    (`graph/reactome_import.py`, `f"{base}{letter}"`), so `MAM02039v` is made though Human-GEM describes no `v`.
    The same message gave, for upstream's v2.1.1: "the bridge already reaches 3MT and CoA-SH through upstream's new
    ids, so only hydron had second nodes". Both consequences are now also in the comment beside
    `REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM`.
  - `graph/reactome_import.py` module docstring: it said every Reactome small molecule maps through the ChEBI bridge.
    It now says the map the build passes in (`reactome_small_molecule_mapper`) takes the merges of
    `REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM` first and the bridge after, and that the compartment is Reactome's even
    where Human-GEM does not describe the species there.
  - Build-script comment: it said hydron is "the one" the bridge cannot reach and then that on v2.0.1 the bridge
    reaches neither 3-methoxytyramine nor coenzyme A "either". It now says the bridge reaches none of the three on the
    pinned v2.0.1, hydron on neither v2.0.1 nor v2.1.1, and the other two not on v2.0.1 for the Q3 rows.
  - `tests/test_human_gem_identifier_guards.py`: the module docstring said the proton's case is listed "for good" and
    that ruling Q4 "repairs" the annotation. Item 37o rules only that the duplicates "become one node per compartment"
    (`docs/preregistration.md`, line 3362). It now says the case is listed while Human-GEM annotates H+ as CHEBI:24636,
    that leaving the annotation is a choice of the session that first built the merge (4 December 2026), kept on main,
    not a ruling, and that a release annotating H+ otherwise fails the test until the list is shortened. The comment
    above `LABELLED_LEFT_AS_HUMAN_GEM_GIVES_IT` says the same in one sentence.
  - Tests: `PYTHONPATH=. python -m pytest -p no:cacheprovider -v -rs tests/test_human_gem_identifier_guards.py`: "16
    passed in 17.11s", none skipped, on `data/raw/chebi` (`data-version: chebi/258`, the held copy of 4 December 2026)
    and `data/raw/Human-GEM` (`version: 2.0.1`); every ChEBI-dependent test PASSED. The eight files naming the build
    script or the importer: "147 passed, 3 skipped" (as in step 6). `tests/test_reactome_import.py` with
    `tests/test_linear_response_encoder.py -k "ph or proton or reactome or import"`: "58 passed, 2 skipped".
    `tests/test_study_sheet_diagrams_current.py`: "5 failed, 57 passed", the three of step 6 and two more, diagrams
    `7d950678-d77c` ("Membrane potential, as built") and `a7538790-dcbd` ("What the graph holds, as built"), both for
    `file:mechanistic_pathway_learning/graph/reactome_import.py`, whose docstring alone changed. Read: neither depicts
    how a small molecule is mapped. `7d950678-d77c` shows the ion pools, their weights and VM_c on the graph of 4
    November 2026; `a7538790-dcbd` shows the node and relation counts of the v5 drug graph of 5 November 2026
    ("metabolite 8,585, ion pools among them"), which no graph built since has replaced. Both stay true; none is
    re-stamped (left to the session).
  - `PYTHONPATH=. python -m pytest -q -p no:cacheprovider tests/test_decision_log_integrity.py
    tests/test_documentation_process.py`: "2 failed, 72 passed in 160.25s", the same two as step 8
    (`test_the_status_page_and_the_readme_block_are_current`, `test_the_file_index_is_current`), generated pages this
    pass does not regenerate. No row of `docs/open_decisions.md` and no entry of `configs/decision_status.json` is
    changed. Committed locally, not pushed.
- step 10, 6 December 2026, second fix round after the round-2 review (engineering on Opus 5.5, no source read). Each
  finding was checked against the files before it was changed; all three held.
  - `configs/documentation_registry.json`, the `what` of this log: it named the ported commit by its hash, which no
    remote ref holds and which the generated index would copy. It now says the pass ported the merge "first built on
    4 December 2026 on the held Human-GEM branch", and "the counts of that first build's 4 December 2026 measurement".
    This log keeps the hash, said here to be local (header and step 9).
  - `docs/cell_state_representation.md`, the protons bullet: it restated item 22a with "the vesicle lumen (`v`)" where
    registered item 22a (`docs/preregistration.md`, about line 1746) says "the vacuole". It now says that Reactome's
    node governs compartment `v`, that registered item 22a calls `v` the vacuole, that the importer's `v` is a vesicle
    lumen (`reactome_import.compartment_letter`: "vesicle lumens become v"), and that the section uses the importer's
    meaning. The registered text is not changed.
  - `mechanistic_pathway_learning/graph/compartment_ph.py`, module docstring, "It goes nowhere": the count of
    currency proton nodes said ten "in a graph built from main since 6 December 2026". `MAM02039v` is made only in
    `reactome_import.import_reactome_layer` (`f"{base}{letter}"` with Reactome's compartment letter), which
    `experiments/build_neuronal_graph_variant.py` runs. It now says nine in the base graph, and a tenth only in a graph
    that goes through the Reactome import from main since 6 December 2026 and only while the chosen Reactome pathways
    name hydron in a vesicle lumen (those of Reactome v98 did, on the 4 December 2026 measurement whose counts are in
    the note under step 2).
  - Tests: `PYTHONPATH=. python -m pytest -q -p no:cacheprovider tests/test_decision_log_integrity.py
    tests/test_documentation_process.py tests/test_move_documents.py tests/test_study_sheet_diagrams_current.py`: "7
    failed, 135 passed in 158.69s". The failures are the two generated pages of step 8
    (`test_the_status_page_and_the_readme_block_are_current`, `test_the_file_index_is_current`, not regenerated by
    this pass) and the five study-sheet stamps of step 9 (`081c3c6e-6907`, `7d950678-d77c`, `a7538790-dcbd`,
    `mtp7zsmsxgy.20783`, `mtp7zsmsxgy.28782`, not re-stamped by this pass); no new failure.
    `tests/test_linear_response_encoder.py -k "ph or proton or reactome or import"`: "10 passed". No row of
    `docs/open_decisions.md` is changed. Committed locally, not pushed.
