# Human-GEM update (decision 9.151, steps 1 and 2) and the H+/3-MT/CoA merge (item 37o, Q4): progress log

Engineering pass started 4 December 2026 (Opus 5.5, worktree branch `worktree-agent-ade24a78065bb4d74`, from `main` at
`5461e1d`). Two ruled pieces, on separate commits: (1) decision 9.151, steps (1) and (2): the Human-GEM pin of
`scripts/fetch_raw_sources.sh` moves to the latest upstream release, with its SHA-256, and
`configs/human_gem_corrections.csv` is re-anchored to it; a row whose target changed or vanished in the new release is
listed for the adjudication of step (3), which is research and is not decided here; (2) amendment item 37o, question
Q4: the duplicate proton/hydron H+ nodes and the second 3-methoxytyramine and CoA nodes are merged as 37o rules.

This log is appended after every source read, file read or test run: what was read, what it showed, and the next step.

## Log

- Step 1. `bash scripts/resume_jobs.sh --status`: "resume_jobs: no registered jobs". Read row 9.151 of
  `docs/open_decisions.md` to its last cell ("ruled, not built"): (1) pin moves to the latest upstream release then
  published, not `develop`; (2) corrections table re-anchored, a row upstream now agrees with dropped and a row it
  still differs on kept, so the owner's earlier rulings (NAAA's compartment, MAR20093 under Q5d) stand against
  upstream. Read `scripts/fetch_raw_sources.sh` lines 1-145: the Human-GEM block (lines 123-129) fetches five files
  (`Human-GEM.xml`, `Human-GEM.yml`, `genes.tsv`, `metabolites.tsv`, `reactions.tsv`) from
  `raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.0.1/model/`, with no recorded SHA-256 (the third argument of
  `fetch` is left at "-"). Next: find the latest upstream release and its published download.
- Step 2. Read `docs/records/2026-11/item21_human_gem_sweep_2026-11-24.md` sections 1, 6, 9 and 10 (the Fable sweep of
  24 November 2026, which compared the corrections table with upstream 2.1.1). Its section 6 lists which rows upstream
  2.1.1 agrees with and which it still differs on; used here only as a cross-check of the mechanical comparison, which is
  redone below from the files.
- Step 3. Latest upstream release. `git ls-remote --tags https://github.com/SysBioChalmers/human-gem` (4 December 2026):
  the highest tags are `v2.0.1` (annotated, peels to `93e8d292a0cbf9944c15614205dabc47770c07a4`), `v2.1.0`
  (`d1364df7d8bf`) and `v2.1.1` (lightweight, `6812be2a5c1504a89ea9e84d770786a84f5f3ce2`); no tag after `v2.1.1`. The
  read-only upstream clone at `/home/user/sysbiochalmers/human-gem` (left by the item 21 pass) is checked out at
  `6812be2a`. Its `README.md` at that commit: "Clone the [main branch] of this repository, or [download the latest
  release](https://github.com/SysBioChalmers/Human-GEM/releases/latest)", "The model is available as `.xml`, `.xlsx`,
  `.txt`, `.yml`, and `.mat` in the `model/` directory", and "Starting from Human-GEM v1.5.0, all the releases are
  also archived in [Zenodo](https://doi.org/10.5281/zenodo.4099692)". `LICENSE.md` at that commit opens "Attribution
  4.0 International" (Creative Commons); the licence is not verified here (research), only located.
- Step 4. Robots files, read with curl 4 December 2026 (copies in the session scratchpad `hg_update/robots/`):
  `raw.githubusercontent.com` answers 404 (no robots file, so no restriction); `github.com` and
  `codeload.github.com` are refused by this session's proxy (403 "sessions are bound to their configured
  repositories"), not by the sites, so the release archive cannot be fetched from this session; `zenodo.org` serves a
  robots file that disallows `/search`, `/api` (but allows `/api/records/*/files`), `/records/*/preview` and others,
  crawl delay 10. So the route the script already uses, the model files at the release tag on
  `raw.githubusercontent.com`, is kept; it needs no robots exception. Next: fetch the five files at `v2.1.1` and hash
  them, and compare with the git objects of the tag in the upstream clone.
- Step 5. Fetched the five model files at `v2.1.1` from
  `https://raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.1.1/model/<file>` (4 December 2026, scratchpad
  `hg_update/v2.1.1/model/`). SHA-256 and bytes: `Human-GEM.xml` dc0efd8009a8b680bde7040440f2e3592027dd118833445092ebd8d7bc425ddf
  (50,689,543); `Human-GEM.yml` daee00ca38930ffbfd2739b6c3be5e58dde4c11dd36b192b0b30ff7ee2c5a904 (7,514,158);
  `genes.tsv` 3d56ce634b26f7d327702e0bee2b309533e9e4b75435b9d2b063af8238ccf0e4 (1,092,372); `metabolites.tsv`
  0b7509a37fe4e92bea3d1cbf2d0e7f87183ecf7bda81173770fa4a1a1ee32a96 (2,499,013); `reactions.tsv`
  fc24110e552538a88a0c40fbdcae4be4adc00485824b0d6c8773a08a3420405e (953,268). Each equals the SHA-256 of the same
  path read from the git objects of commit `6812be2a` in the upstream clone (a second route, git protocol rather than
  the raw host). The same check at `93e8d292a0cb` gives the hashes of the v2.0.1 files held in the main checkout's
  `data/raw/Human-GEM/model/` (6ce49b62..., 3b944902..., 7b37ce03..., c31439f9..., e47947c5...). Next: Zenodo's record
  of the concept DOI, as a second source that 2.1.1 is the latest release.
- Step 6. Zenodo, read with `experiments/read_public_page.py` (4 December 2026; saved `hg_update/pages/355c7df3489a87cf.html`,
  sha256 355c7df3489a87cf537f1ba105c4056e1d8bd7045ba0f916df6fa2e4ce927fa7): the concept record `zenodo.org/records/4099692`
  redirects to `records/12523225`, "Published June 24, 2024 | Version v1.19.0". So Zenodo has archived no 2.x release
  and is not a second source for the latest release; the README's sentence is stale upstream. The second route
  taken instead: `version.txt` at `6812be2a` reads `2.1.1`; that commit is "Merge pull request #1146 from
  SysBioChalmers/release/2.1.1" (2026-10-07 23:59:23 +0200); `git ls-remote --heads` shows `main` at the same commit and
  no release branch after it (`develop` at `3c5fe86d`, as on 18 November). The GitHub release page and REST API could
  not be read from this session (proxy 403). Conclusion for the pin: v2.1.1, commit `6812be2a5c15`. Next: read
  `mechanistic_pathway_learning/graph/human_gem_corrections.py` and its tests, then re-anchor the table.
- Step 7. Read `mechanistic_pathway_learning/graph/human_gem_corrections.py` (all), `tests/test_human_gem_identifier_guards.py`
  (all) and `tests/test_human_gem_corrections.py` (outline and `test_the_repository_table_parses`). Each row carries a
  `pinned_value`; a cell that no longer holds it raises, an absent row is skipped (and reported by
  `corrections_without_their_row`). The guard tests read `data/raw/Human-GEM/model` relative to the working directory
  and skip when it is absent; the main checkout holds the v2.0.1 files there (hashes as in step 5), the worktree held
  none. Copied the v2.1.1 files into the worktree's ignored `data/raw/Human-GEM/model/` to measure against them.
- Step 8. Classified each of the 82 rows against both releases with a scratch script
  (`hg_update/classify_rows.py`, output `hg_update/row_classes.tsv`): carry (the new release holds the row's pinned
  value at the same identifier), agrees (it holds the corrected value), changed, vanished. Result: 48 carry by
  identifier (rows of lines 2-7, 9, 29-32, 36, 39, 42, 45, 46, 47, 49-59, 61-69, 71-73, 75-78, 80-83; the reaction
  rows of MAR20093 and MAR20096 among them sit in reactions whose equation differs between the releases only by the
  renamed participant); 26 agree (lines 10, 11, 12, 15-28, 33-35, 37, 38, 40, 41, 43, 44); 4 vanished (8, 13, 14, 60);
  4 changed (48, 70, 74, 79). Old and new records read with `hg_update/inspect_targets.py`:
  - line 8, MAM03787c metChEBIID: v2.0.1 holds CHEBI:137735 on "Octadecadienoate (N-C18:2)"; v2.1.1 has no MAM03787
    row in any compartment.
  - lines 13, 14 (MAM03652c name and metBiGGID): MAM03652c is absent from v2.1.1 because upstream made the rename of
    line 12; v2.1.1's MAM03885c is named "Palmitoylethanolamide" with metBiGGID `pmeth`, the two corrected values, and
    the same InChI and ChEBI id as v2.0.1's MAM03652c. So upstream holds both corrected values, at the id line 12
    gives the row.
  - line 48, MAR20093 participant MAM03652c: v2.1.1 writes MAR20093 `MAM02040c + MAM03885c -> MAM01797c + MAM02674c`,
    the participant under the id line 12 (Q5a) gives it.
  - lines 60 and 70, MAM20076n (template of the added MAM20076l, and MAR20096's substrate): v2.1.1 has no MAM20076n;
    its MAM20076c holds the same name ("N-hexadecanoylsphing-4-enine"), ChEBI (CHEBI:72959), HMDB, InChI and MetaNetX
    cells, compartment c, and is MAR20096's substrate. The table's own note and the guard test record that this rename
    was "the alternative ... not chosen" on 20 November 2026 for the v2.0.1 pin.
  - lines 74, 79, gene rules of MAR20096 and MAR20097: pinned NAAA alone (ENSG00000138744); v2.1.1 holds ASAH1 or
    ACER2 or ASAH2 or NAAA (ENSG00000104763, ENSG00000177076, ENSG00000188611, ENSG00000138744); corrected ASAH1 or
    NAAA. The rows' own notes record that ASAH2 and ACER2 of upstream's rule were left off.
  Model sizes read from the SBMLs: v2.0.1 8,460 species, 12,877 reactions, 2,848 gene products; v2.1.1 8,374 species,
  12,748 reactions, 2,870 gene products. Neither release has a species in no reaction.
- Step 9. Item 37o (`docs/preregistration.md` line 3351) and the rulings draft section 21 (Q4, lines 1777 and 1875):
  "Human-GEM's proton (CHEBI:24636) and Reactome's hydron (CHEBI:15378) become one node per compartment", with the
  second nodes of 3-methoxytyramine (3 edges) and coenzyme A (4 edges). The second nodes come from the Reactome import
  (`graph/reactome_import.py`): a Reactome small molecule whose ChEBI id the bridge of
  `evidence/laboratory_abnormality_labels.map_definition_to_metabolites` does not map becomes `CHEBI<number><letter>`.
  metChEBIID of the three in the two releases: MAM02039 (H+, 9 rows) CHEBI:24636 in both; MAM00821 (3-methoxytyramine)
  CHEBI:742324 in v2.0.1, CHEBI:192089 in v2.1.1; MAM01597 (CoA) CHEBI:1146900 in v2.0.1, CHEBI:57287 in v2.1.1. So
  the release move itself may change whether the CoA and 3-methoxytyramine duplicates arise; measuring that needs the
  Reactome exports and ChEBI, neither on disk in either checkout. Started `experiments/fetch_reactome_pathways.py` and a
  curl of `ftp.ebi.ac.uk/pub/databases/chebi/ontology/chebi_core.obo.gz` into the worktree's ignored `data/raw/`.
- Step 10. Fetches done: Reactome release 98 (`experiments/fetch_reactome_pathways.py`, 15 pathways, `data/raw/reactome/current`
  -> `v98`) and ChEBI `chebi_core.obo.gz` "data-version: chebi/258", dated 04:12:2026, 35,867,425 bytes, sha256
  24b3211eda5f4f1201cb59a50de12ed09efa70d2395933033a5a774a09fdf76b (the copy of the November rebuild was 257), both in
  the worktree's ignored `data/raw/`.
- Step 11. Re-anchored `configs/human_gem_corrections.csv` (scratch script `hg_update/reanchor_table.py`, checked first
  that a read and write of the csv round-trips byte for byte): 28 rows dropped (the 26 "agrees" and lines 13 and 14, whose
  corrected values v2.1.1 holds at MAM03885c, the id of the agreed rename of line 12); line 48 re-anchored from MAM03652c
  to MAM03885c with a dated sentence in its note (CHOICE, mechanical: the participant is the species ruling Q5a renamed
  to MAM03885c, and v2.1.1 holds it under that id; flagged in the report in case the coordinator reads it as step 3);
  line 81's note given a dated sentence (MAM03885c is upstream's own row from v2.1.1); the five lines 8, 60, 70, 74 and
  79 left exactly as written against v2.0.1 (not decided). 54 rows remain. Checked with `hg_update/verify_table.py` on
  v2.1.1: the full table's metabolite table applies, `corrections_without_their_row` reports `value MAM03787c` and
  `species_added MAM20076l`, and the SBML raises at MAR20096 ("the SBML reaction has MAM20076n 0 times"); each pending
  reaction row alone raises; the table without the five and without MAR20096's three coupled moves applies with nothing
  missing, MAM03885c is in MAR90001 alone, and the species in no reaction are MAM03550c, MAM03977c and MAM20075c.
- Step 12. `scripts/fetch_raw_sources.sh`: tag `v2.1.1`, the five SHA-256 of step 5, comment rewritten (release,
  README's wording, no robots file on the host, v2.0.1 as history), and a held file of another release moved aside to
  `<file>.sha256-<12 digits>` with a SUPERSEDED report row before the pinned one is fetched (without it fetch() keeps a
  held v2.0.1 file as DRIFT and the build reads it). Tested on a scratch copy holding four v2.1.1 files and the v2.0.1
  metabolites.tsv (`hg_update/test_fetch_block.sh`): the old file moved aside as `metabolites.tsv.sha256-c31439f997a6`,
  the pinned one fetched, a second run reports every file `present`.
- Step 13. `graph/human_gem_corrections.py`: `PINNED_HUMAN_GEM_RELEASE` and `PINNED_HUMAN_GEM_SHA256` added; docstring
  rewritten for v2.1.1 (the 28 dropped, 48 carried, line 48, the five pending, and the v2.0.1 renames as history).
  Guard values measured on v2.1.1 with ChEBI 258 and RDKit (`hg_update/guard_values.py`): no metChEBIID absent from
  ChEBI 258 after the corrections; labelled only MAM02039 CHEBI:24636 (the proton, Q4); on the uncorrected v2.1.1 table
  the four deuterated ids of MAM03323, MAM02505, MAM02973 and MAM03796; no Q5c disagreement with or without the
  corrections; MAR02567 and MAR02577 still +2 in charge. Ruling Q3's 17 ids of v2.0.1 and what v2.1.1 holds for each
  base (name as ChEBI 258 gives it): MAM00341 CHEBI:80549 (13,16,19-docosatrienoic acid); MAM00604 CHEBI:34461
  (5-alpha-THDOC); MAM00623 CHEBI:76591 ((25R)-cholest-5-ene-3beta,26-diol); MAM00664 CHEBI:86366
  (N-(2-methylbutanoyl)glycine); MAM00821 CHEBI:192089 (3-methoxytyraminium); MAM01161 CHEBI:2198 (6-hydroxymelatonin);
  MAM01315 CHEBI:76451 (alloxan); MAM01450 CHEBI:16113 (cholesterol); MAM01597 CHEBI:57287 (coenzyme A(4-)); MAM01766
  CHEBI:4743 (ecgonine); MAM02744 CHEBI:18067 (phylloquinone); MAM03136 CHEBI:20106 (vanillylmandelic acid); MAM03142
  CHEBI:28940 (calciol); MAM03155 CHEBI:17151 (xylitol); MAM03569 blank; MAM03630 CHEBI:70744 (Gly-Pro); MAM03813
  CHEBI:74340 (1-heptadecanoyl-sn-glycero-3-phosphocholine). Q3's check of each one by one has not been made; these are
  adopted with the pin on upstream's authority, and listed for the coordinator.
- Step 14. Tests: `tests/test_human_gem_identifier_guards.py` (guards run only on files that are the pinned release by
  SHA-256; `ROWS_PENDING_ADJUDICATION` with each row's v2.0.1 and v2.1.1 records; the fixtures read the model through
  the table without the five and MAR20096's coupled moves; new tests that the fetch script pins the same tag and hashes
  and that the full table stops exactly at the pending rows; v2.0.1 expectations rewritten for v2.1.1 or framed as
  history) and `tests/test_human_gem_corrections.py::test_the_repository_table_parses`. Both files on v2.1.1 data with
  ChEBI 258: 78 passed. Comments updated: `graph/build_physiology_graph.py` (header), `graph/edge_evidence.py`
  (confidence score 0 for 12,699 of 12,748 reactions in v2.1.1, counted in the yml; 12,828 of 12,877 in v2.0.1),
  `evidence/record_identifiers.py`, `experiments/fetch_record_identifier_crosswalk.py` and
  `tests/test_record_identifiers.py` (v2.1.1 also writes nine "PubMed:" tokens, counted), and
  `experiments/measure_blocked_reactions.py` (cache keyed on neither table nor release). Living documents: `README.md`
  (fetch command at v2.1.1), `docs/confirmatory_runbook.md` and `docs/exploration_queue.md` item 21 (dated addition).
  Left as history: `docs/data_layer_rebuild.md` (table of the 10 October fetch), `docs/research_summary.md` and
  `docs/experiment_design.md` (measurements and environment of their dates), `docs/records/`. Not edited, as briefed:
  `docs/open_decisions.md`, `docs/preregistration.md`, `docs/data_sources.md`, the study sheet. Registered this log in
  `configs/documentation_registry.json`. Next: generators, documentation test, full suite, commit 1.
- Step 15. Generators run with `PYTHONPATH=.` (`generate_status.py`, `generate_decision_history.py`,
  `generate_amendment_history.py`, `generate_registered_core.py`, `generate_file_index.py`, `generate_docs_index.py`):
  `docs/README.md`, `docs/file_index.md` and `docs/status.md` regenerated with this log; the stamp-only changes to
  `docs/decision_history.md`, `docs/amendment_history.md` and `docs/registered_core.md` reverted, since no decision or
  amendment changed. Full suite started on the commit-1 state with the v2.1.1 files on disk.
- Step 16. Q4 counts measured (`hg_update/measure_duplicate_nodes.py`: Human-GEM metabolic layer of the corrected model,
  ChEBI 258, Reactome v98 at `data/raw/reactome/current`, the build's own ion, transmitter, curated-reaction and
  catalysis tables; second nodes found by base id). On v2.0.1 with the table as of 5461e1d: 62 Reactome small-molecule
  nodes whose base is a ChEBI id; hydron (CHEBI:15378, "H+") 7 nodes, CHEBI15378 in c, e, i, l, m, r and v, 90 edges
  (46 substrate_of, 44 product_of); 3-methoxytyramine (CHEBI:1582, Reactome's "3MT") 1 node, CHEBI1582c, 3 edges (2
  product_of, 1 substrate_of); coenzyme A (CHEBI:57287, "CoA-SH") 2 nodes, CHEBI57287c and CHEBI57287n, 4 edges (all
  product_of). The inventory's 7 nodes and 90 edges hold. Human-GEM's own nodes: MAM02039 in c, e, g, i, l, m, n, r and
  x; MAM00821 in c and e; MAM01597 in c, e, g, l, m, n, r and x. Why each is unmapped, read with
  `hg_update/bridge_check.py`: v2.0.1 annotates MAM02039 CHEBI:24636 (proton), MAM00821 CHEBI:742324 and MAM01597
  CHEBI:1146900, the last two among the 17 ids absent from ChEBI; v2.1.1 keeps CHEBI:24636 on MAM02039 and gives
  MAM00821 CHEBI:192089 and MAM01597 CHEBI:57287, so on v2.1.1 the bridge maps 3MT and CoA-SH itself and leaves
  hydron unmapped. The v2.1.1 run of the same script stops at the importer: `catalysis_removed names ATP2A1 ->
  MAR07629, which the graph does not hold` (upstream #1116 removed MAR07629; item 21 record, section 5).
- Step 17. Ids the code and configs name, checked against both releases (`hg_update/scan_ids.py` over the tracked
  files of experiments/, mechanistic_pathway_learning/, configs/ and scripts/). In v2.0.1 and not in v2.1.1, beyond the
  corrections table's own: MAR07629 (`HUMAN_GEM_CATALYSIS_REMOVED`, five rows: SERCA ATP2A1-3 and SPCA ATP2C1-2;
  the importer raises on it); MAM02144 (Reactome's chloride: `IONS_WITHOUT_A_HUMAN_GEM_CHARGE`, `ION_POOL_ALIASES`,
  `ION_CHEBI_TERM_OF_BASE`, and 22 rows of `configs/brenda_metabolite_enzyme_regulation.csv`, BRENDA's "Cl-"); MAM00653
  (2-hydroxyglutarate) and MAM03322 (methylcobalamin) in `MANUAL_HUMAN_GEM_MAPPINGS`
  (`evidence/laboratory_abnormality_labels.py`), MAM03322 also in one BRENDA row; MAM00625 and MAM01391 in one BRENDA
  row each. On v2.1.1 MAM01442 is
  annotated CHEBI:17996 (chloride) where v2.0.1 had CHEBI:29311 (chlorine radical), and MAM02144 (CHEBI:17883,
  hydrogen chloride, compartment c only in v2.0.1) is gone, so the bridge maps Reactome's chloride and hydrogen
  chloride to MAM01442: the two entities decision 9.4 kept apart would become one. None of these is decided here; all
  are listed for step (3).
- Step 18. Full suite on the commit-1 state with the v2.1.1 files and ChEBI 258 on disk (`set -o pipefail;
  PYTHONPATH=. python -m pytest -q -p no:cacheprovider`): "1 failed, 2714 passed, 37 skipped, 4 warnings in 1395.04s
  (0:23:15)", the one failure `test_every_tracked_document_is_registered_and_every_entry_is_tracked`, this log being
  registered and not yet added to git. No diagram-stamp failure. Next: add this log, regenerate, documentation test,
  commit 1; then Q4.
- Step 19. Commit 1 made, `a987ef1` (generators run again with this log added; the stamp-only changes to the three
  history pages reverted; `tests/test_documentation_process.py`, `tests/test_docs_index.py` and the two Human-GEM test
  files: 156 passed). Q4 built: `REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM` (CHEBI:15378 -> MAM02039, CHEBI:1582 ->
  MAM00821, CHEBI:57287 -> MAM01597) and `reactome_small_molecule_mapper` in `experiments/build_neuronal_graph_variant.py`,
  the merges taken before the ChEBI bridge, and a merge target missing from the metabolite table raising. Each target
  is the one base id with its KEGG id (C00080, C05587, C00010) and BiGG id (h, 3moxtyr, coa) in both releases. Not
  put in `MANUAL_HUMAN_GEM_MAPPINGS`, which the HPO labels also read. The proton's annotation (CHEBI:24636) is left as
  Human-GEM gives it, since another id would be a curated identifier; the guard's exemption is renamed
  `LABELLED_LEFT_AS_HUMAN_GEM_GIVES_IT`. Two tests added (the mapper with and without data); both pass on v2.1.1 with
  ChEBI 258. Measured from the import's own output: the Reactome hydron nodes were already currency by the name rule
  (all seven, "H+"), so the 13 October sentence of `graph/compartment_ph.py` that only the Reactome copy propagated was
  stale; that docstring and `docs/cell_state_representation.md` (which also named `v` the vacuole; the importer's `v`
  is a vesicle lumen) rewritten with the history dated. The CoA-SH second nodes were not currency and MAM01597 is, so
  CoA's 4 Reactome edges now reach a node that sends nothing. Next: merged measurement on both releases.
- Step 20. Merged measurement (`hg_update/measure_duplicate_nodes.py --merge`, which calls the build's own
  `reactome_small_molecule_mapper`; outputs `hg_update/merged_v2.0.1.json`, `merged_v2.1.1.json`,
  `nomerge_v2.1.1.json`). v2.0.1, table as of 5461e1d: second nodes 62 -> 52, the import's nodes 26,911 -> 26,902
  (ten second nodes gone, `MAM02039v` added) and edges 83,400 -> 83,400 (every edge re-pointed, none lost to the
  de-duplication); no CHEBI15378, CHEBI1582 or CHEBI57287 node; the 90 hydron edges (46 substrate_of, 44 product_of)
  on MAM02039 c 43, m 14, v 14, e 8, i 6, l 3, r 2; MAM00821c 3 edges (2 product_of, 1 substrate_of); MAM01597 c 3
  and n 1 (all product_of); `MAM02039v` named "H+" and currency like the other nine. v2.1.1 with the table less the
  five pending rows and MAR20096's coupled moves, and less the five MAR07629 rows of `HUMAN_GEM_CATALYSIS_REMOVED`
  for this measurement only (the importer raises on them): without the merge 57 second nodes, hydron 7 nodes and 90
  edges, 3MT and CoA-SH already on MAM00821 and MAM01597 through v2.1.1's ids; with it 50 second nodes, nodes 26,710
  -> 26,704, edges 82,421 -> 82,421, and the same per-node counts as v2.0.1. Next: generators, full suite, commit 2.
- Step 21. Generators run (stamp-only changes, reverted). Full suite on the commit-2 state: "3 failed, 2714 passed, 37
  skipped, 4 warnings in 1281.58s (0:21:21)", the three being
  `test_study_sheet_diagrams_current.py` for diagram 081c3c6e-6907 and passages mtp7zsmsxgy.20783 and
  mtp7zsmsxgy.28782, which depict `graph/compartment_ph.py` (its docstring changed; the computation did not). Left to
  the coordinator, as briefed. Next: commit 2, report.
