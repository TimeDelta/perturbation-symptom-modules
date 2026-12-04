# Progress log: building decision 9.97 (Gi/o and G-beta-gamma to adenylyl cyclase edges), 4 December 2026

Engineering pass (Opus 5.5), started from `main` at `5461e1d` in a worktree on a local branch. Builds only what
row 9.97 of `docs/open_decisions.md` rules; interpreting a source is research and is not done here. This log is
appended after every step, so a stopped pass can be continued from it (CLAUDE.md, "Research passes keep their work on
disk").

## Steps

1. 2026-12-04: log started. Next: read rows 9.97, 9.86 and 9.80 to their last cell, and the code at
   `mechanistic_pathway_learning/graph/build_physiology_graph.py` around lines 299-303.
2. 2026-12-04: read rows 9.97 (14,625 characters, to its status cell), 9.86 and 9.80 of `docs/open_decisions.md`
   at `5461e1d`. What 9.97 rules (8 November 2026), as the row states it:
   - GNG2 into ADCY5 changes from `inhibits` to a conditional stimulation "in the G beta gamma class of Q2"; not
     removed.
   - Resting-Gs weight: option C, "the conditional G beta gamma stimulations a relation type of their own whose
     existing per-channel relation gain learns the weight from the data".
   - Q2 refined by the Fable check (row text): G beta gamma's conditional stimulation of AC2, AC4, AC5, AC6 (AC7 in
     prose) is the conjunction; its inhibition of AC1, AC3, AC8 "becomes plain negative edges at full weight, driven
     by Gi/o-derived G beta gamma". The status cell says "ruled 8 November 2026: both questions and the edge
     proposals". To check: which G beta gamma edges exist in the graph today (only GNG2 into ADCY5?), and whether the
     row says which G beta gamma genes are to be added as sources into which cyclases.
   - All 63 G-alpha-to-cyclase edges kept: 31 sourced (23 supported, 6 contradicted, 1 unresolved, 1 weakly sourced)
     and 32 unsourced marked under 9.99.
   - Evidence status enters 9.57's edge evidence as a family of its own; unsourced edges take the measured precision
     of the rule that made them (12 of 18 tested Gi/o edges supported); the 6 contradicted edges stay with a low
     prior. Affects the edge-gate arm, not the tested propagation.
   - 9.86: the three coupling relation types appended after `targets`; amendment item 8's factorised relations name
     `activates` and not the coupling types. 9.80: the relation gains are (R + 1) C; a new type adds C parameters.
   Next: rows 9.57, 9.99, 9.81; `docs/dessauer2017_cyclase_edges_2026-11-08.md` for the per-edge table; the code that
   implements 9.57's edge evidence.
3. 2026-12-04: read rows 9.57 (edge evidence, built 16 October 2026) and 9.99, and
   `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md` (the Fable pass of 8 November whose per-edge table
   the owner ruled on). Per-edge statuses as the record tables them (ruled counts 23/6/1/1/32):
   - supported (23): GNAS into ADCY1-9; GNAI1/2/3 into ADCY1, 5, 6; GNAO1 into ADCY1; GNAZ into ADCY1, ADCY5; GNAL
     into ADCY3, ADCY5.
   - contradicted (6): GNAI1/2/3 into ADCY2; GNAO1 into ADCY2, ADCY5, ADCY6.
   - unresolved (1): GNAZ into ADCY6. Weakly sourced (1): GNAI2 into ADCY3.
   - unsourced (32): GNAL into ADCY1, 2, 4, 6, 7, 8, 9; GNAI1 and GNAI3 into ADCY3; GNAI1/2/3 into ADCY4, 7, 8, 9;
     GNAO1 into ADCY3, 4, 7, 8, 9; GNAZ into ADCY2, 3, 4, 7, 8, 9.
   - The record's additions of 28 November 2026 (ADCY9 negatives of Baldwin 2019; Steiner 2006 on ADCY8) are
     proposals for the owner, not ruled; the build follows the 8 November counts.
   - The record's option-4 table lists G beta gamma into ADCY2, 4, 5, 6 (conditional +), ADCY7 (leave unsourced),
     ADCY1, 3, 8 (-, full weight), ADCY9 (no edge), with no source gene named; S96 p. 470 says beta/gamma subunit
     combinations behave alike, so which GNB/GNG genes would carry new edges is not settled by the row.
   - Edge evidence code: `mechanistic_pathway_learning/graph/edge_evidence.py`; tiers in `configs/edge_prior_tiers.csv`.
     The factor_below_detection row (9.76) is the precedent for a status that takes a tier row in place of the kind's
     only when the table has that row.
   Next: relation-type registration (registered rules, amendment item 8, the registration test) and the graph's
   current G beta gamma edges into cyclases.
4. 2026-12-04: registration checked. `configs/registered_rules.json` holds no relation list or relation count.
   Amendment item 8 (`docs/preregistration.md` line ~1345) names nine factorised relations by name
   (`experiments/run_main_model.REGISTERED_FACTORISED_RELATIONS`); every other relation owns a diagonal gain only, as
   9.86's three coupling types do (9.86's row says so). Conjunction relations are by name (`member_of` by default), so
   a new relation is not a conjunction. So an appended relation type changes no registered value; it adds one
   diagonal (MP) and one per-channel gain (LR), and moves the derived graphs' appended relations (`cofactor_of`
   onward) one index, as 9.86 did.
   Current OmniPath download (`data/raw/omnipath/omnipath_interactions.tsv`, 23 November 2026, main checkout) carries
   these G beta gamma to cyclase rows: GNB2>ADCY2 stimulation; GNB2>ADCY1, GNB5>ADCY1, GNB1>ADCY1, GNGT1>ADCY1
   inhibition; GNB1_GNG2>ADCY5 and GNB1_GNG2>ADCY6 inhibition (complex, expanded to GNB1 and GNG2); GNB5>ADCY5
   inhibition. More than the one edge (GNG2>ADCY5) the record found on v5. The ruling names GNG2>ADCY5 only; the other
   inhibitory edges into ADCY5/ADCY6 are not ruled (decided one by one) - to list, not to change.
   `configs/curated_edge_sign_overrides.csv` is the 9.10(a) GRK/arrestin table, and its test requires every row to be
   a desensitising enzyme, so the GNG2>ADCY5 change goes in the typing code, not there.
   Design taken: (a) new relation appended after `g_alpha_regulates_effector`, for a positively signed edge from a
   G beta gamma gene into ADCY2/4/5/6, under the same typed-relations switch as 9.86; (b) GNG2>ADCY5 written +1 into
   it whatever sign the source states; (c) G beta gamma into ADCY1/3/8 stays plain `inhibits` (no retype); (d) the
   evidence status as a column of the edge evidence table, read from a committed per-edge table, taking a
   (family, status) tier row in place of the kind's only where the tier table has it (the 9.76 precedent), and never
   an edge label. Tier values other than the ruled unsourced probability (12/18) are open: no tier rows added.
   Next: read `experiments/build_edge_evidence.py` and the HGNC beta/gamma groups.
5. 2026-12-04: the v0.4 release graph (`data/releases/v0.4/graph_full/edges.parquet`, main checkout; history, not the
   current graph) holds ten G beta gamma to cyclase edges, the same ten the current download yields: GNB2>ADCY2
   activates; GNB1, GNB2, GNB5, GNGT1 >ADCY1 inhibits; GNB1, GNG2, GNB5 >ADCY5 inhibits; GNB1, GNG2 >ADCY6 inhibits.
   So the record's "exactly one beta-gamma edge into a cyclase" (and 9.97's naming of GNG2>ADCY5 alone) did not
   describe the graph: GNB1>ADCY5 comes from the same OmniPath complex row (GNB1_GNG2) as GNG2>ADCY5. For the owner.
   HGNC (pinned 2026-10-02): group 1430 "G protein subunits beta" GNB1-5; group 1432 "G protein subunits gamma" GNG2,
   3, 4, 5, 7, 8, 10, 11, 12, 13, 14, GNGT1, GNGT2.
   Next: the build's CLI and summary, readers of relation_types.json in the derived builds, the rebuild preflight.
6. 2026-12-04: the derived builds (manganese, neuronal, split, plasma binders, drug entry) read the base graph's
   `relation_types.json` and append, so an appended relation flows to every graph. The rebuild's base-graph and
   edge-evidence steps call `build_physiology_graph` and `experiments/build_edge_evidence.py` with their defaults, so
   both pick up the change; the preflight (`experiments/check_rebuild_inputs.py`, INPUTS_OF_OUTPUT) is where a new
   committed input table is named. Study sheet: entries depicting 9.97/9.86/9.57 or the changed files are
   `mtp7zsmsxgy.13026` (concept 3, declares 9.97), `e45d7aa9-175e` and `a2c305c9-428b` (arms, 9.57),
   `mtp7zsmsxgy.37414` (9.57), `d282955a-f81a` and `64d7b2e6-81e2` (rebuild script). Not declaring it but drawing a
   relation count: `15448121-6479` and `a93e9443-3774` (gains 476 = 28 relations x 17 channels) and the prose of
   `docs/study_sheet.md` line 165.
   Found on the way (not changed): `experiments/build_gene_protein_split.entries_named_by_sources` keys OmniPath rows by
   `interaction_sign`'s relation, so an edge whose relation the build retyped (9.86's types) or re-signed (9.10(a))
   matches no row there; it matters only at a gene with several reviewed entries (GNAS among the cyclase edges).
   Next: write the code (relation type, GNG2>ADCY5, evidence status table and column), then tests.
7. 2026-12-04: measured before the change (code at `5461e1d`, signalling layer alone built from the OmniPath download
   of 23 November 2026, sha256 ce72177f...cd54a, with the committed override and coupling tables; not a full graph):
   118,027 signalling edges; `g_alpha_regulates_effector` 63 (18 at +1 from GNAS and GNAL, 45 at -1 from GNAI1-3,
   GNAO1, GNAZ), plus one unsigned `binds` G alpha-cyclase edge; G beta gamma into cyclases 10 edges (GNB2>ADCY2
   activates; nine `inhibits`, listed in step 5). Output kept at the scratchpad `before.json`.
8. 2026-12-04: built in `mechanistic_pathway_learning/graph/build_physiology_graph.py`: relation
   `g_beta_gamma_conditionally_stimulates_effector` appended to RELATION_TYPES (index 11); G_BETA_GAMMA_GENE_SYMBOLS
   (HGNC 1430, 1432); G_BETA_GAMMA_CONDITIONALLY_STIMULATED_CYCLASES (ADCY2, 4, 5, 6); G_BETA_GAMMA_STIMULATION_RULED_EDGES
   ({GNG2>ADCY5: sourced inhibits -1}), applied in build_signaling_layer with counts and passed by
   build_physiology_graph; typed_coupling_relation retypes a positive G beta gamma edge into ADCY2/4/5/6; the comment
   that called the uniform signs "decision 9.97's open correction" is rewritten to the ruling. The coupling-filter
   test's RELATION_TYPES[-3:] check now reads positions 8-10.
   Wrote `configs/g_protein_cyclase_edge_evidence.csv` (63 rows, the record's per-edge dispositions as ruled:
   supported 23, contradicted 6, unresolved 1, weakly_sourced 1, unsourced 32; sources by name and PMID, notes from
   the record). Generator kept in the scratchpad (`write_status_table.py`), not committed.
   Next: edge_evidence.py (status column, tier lookup, labels, summary), build_edge_evidence.py, preflight, tests.
9. 2026-12-04: built in `mechanistic_pathway_learning/graph/edge_evidence.py`: CYCLASE_EVIDENCE_FAMILY
   (`g_protein_cyclase`), CYCLASE_EVIDENCE_STATUS_COLUMN (`cyclase_evidence_status`), the five statuses,
   UNSOURCED_CYCLASE_EDGE_PRECISION = 12/18, read_cyclase_edge_evidence, cyclase_evidence_status (signalling edges of a
   named pair, by gene symbol, any relation but binds), has_cyclase_evidence_status; tier_of_edge takes the
   (g_protein_cyclase, status) row first where the tier table has it; curated_edge_labels never takes such an edge as
   known; summarise counts by status. `experiments/build_edge_evidence.py` writes the column
   (`--cyclase-edge-evidence`, default the committed table). `experiments/check_rebuild_inputs.py` names the table as
   an input of every edge_evidence output. No row added to `configs/edge_prior_tiers.csv` (values open).
   Tests: `tests/test_cyclase_edges_9_97.py`, 16 tests; with the raw downloads linked in, all 16 pass (the HGNC and
   pinned-OmniPath ones skip without them).
   Measured after (same download and tables as step 7, code of this branch): 118,027 signalling edges (unchanged);
   `g_alpha_regulates_effector` 63 (unchanged, all 63 carry a status); `g_beta_gamma_conditionally_stimulates_effector`
   2 (GNG2>ADCY5 +1, made stimulatory by the ruling, and GNB2>ADCY2 +1, typed by the class); `inhibits` 18,072 ->
   18,071; `activates` 68,544 -> 68,543. The other eight G beta gamma edges into cyclases stay `inhibits`.
   Registered this log in `configs/documentation_registry.json`.
   Next: commit; then the full suite and the generators.
10. 2026-12-04: committed `d46a1d1` (the build) and `4015788` (the log's index topic in
    `experiments/generate_docs_index.py`, and docs/README.md, docs/file_index.md, docs/status.md regenerated; the
    decision and amendment history and registered core pages changed only in their stamps and were not committed).
    `tests/test_documentation_process.py` and `tests/test_docs_index.py`: 78 passed.
    Next: the full suite.
11. 2026-12-04: full suite started (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`, in the
    worktree, where data/raw is absent so the raw-data tests skip). A comment rewrap fixed in build_physiology_graph.py
    meanwhile. Checked, for the report: the G beta gamma genes that feed a cyclase take their signed inputs mostly as
    `activates` from receptors and other sources (GNB1 36, GNB2 31, GNB5 7, GNG2 25, GNGT1 19 signed in-edges; one from
    GNAI1 into GNB1, one from GNAS into GNG2), so nothing in the graph makes them follow Gi/o activation specifically;
    the row describes the inhibitory beta-gamma as "driven by Gi/o-derived G beta gamma" and asks no build of it.

## Left to the owner (stopped, not built)

- Tier rows of the `g_protein_cyclase` family. Ruled: the unsourced probability, 12/18. Not ruled: the prior of a
  contradicted edge ("a low prior", no number), of a supported, unresolved or weakly sourced edge, and the unit
  strength of every status; also whether the strength should count the edge's OmniPath records, as every tier does,
  or the record's sources. Until rows exist the 63 edges keep their signalling tier; they are no longer edge labels.
- The other G beta gamma edges OmniPath states as inhibition of AC5 or AC6: GNB1>ADCY5 (same complex row,
  GNB1_GNG2, as the ruled GNG2>ADCY5), GNB5>ADCY5, GNB1>ADCY6, GNG2>ADCY6. Left `inhibits`.
- GNB2>ADCY2 (`activates` in the source) is typed into the new relation by the class rule; the ruling was taken when
  the record believed GNG2>ADCY5 the only beta-gamma edge, so this is flagged for confirmation.
- G beta gamma into ADCY3, ADCY4 or ADCY8: no source edge exists; adding one needs source genes the row does not name.
- AC7 outside the conditional class (the record: "leave unsourced / mark"); no edge exists today.
- GNG2>ADCY5 carries no evidence status (none ruled for it).
- The record's proposals of 28 November 2026 (ADCY9 negatives, Steiner 2006 on ADCY8) are unruled; the table and a
  test pin the 8 November counts.
12. 2026-12-04: the first full-suite run was stopped: its log file in the session scratchpad (`full_suite.log`) was
    overwritten by other agents' suite runs writing to the same name, so its output could not be read. Rerun on
    `397f9b2` with a log of its own name (`agent_ad1bb_cyclase_9_97_full_suite.log` in the scratchpad). Meanwhile:
    `tests/test_study_sheet_diagrams_current.py` and `tests/test_study_sheet_copy_current.py` pass (74), since no
    registered diagram declares a file this build changed.
13. 2026-12-04: full suite on `397f9b2` (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`,
    worktree without data/raw): "2715 passed, 53 skipped, 4 warnings in 1327.01s (0:22:07)", exit 0. Then one
    docstring paragraph of `edge_evidence.py` rewrapped (no code change) and the three edge-evidence test files rerun
    (46 passed, 2 skipped). Pass complete; branch `worktree-agent-ad1bb3625b6b60fc4`, not pushed.

## Follow-up: the split's row matching (asked by the coordinator, 4 December 2026)

14. 2026-12-04: asked to fix `experiments/build_gene_protein_split.entries_named_by_sources`, which keys OmniPath rows
    by `interaction_sign`'s relation, so an edge the build retyped (9.86, 9.97) or re-signed (9.10(a)) matches no
    row at a gene with several reviewed entries. Plan: one function in build_physiology_graph gives the corrections
    (overrides, then 9.97's ruled edge) and build_signaling_layer uses it; the split keys each OmniPath member pair under
    every relation a graph built from the row may carry it with (as stated, as corrected, as corrected and typed), so
    an edge neither retyped nor re-signed keeps exactly its one key. On disk: no built graph but the v0.4 release
    (6 October 2026, before 9.10(a) and 9.86), and no UniProt reviewed proteome (`data/raw/uniprot` holds only the
    manganese cofactor file); fetching the proteome to the scratchpad (`agent_ad1bb_raw/`) with the project's
    `download_and_pin` for the measurement.
15. 2026-12-04: built. `build_physiology_graph.corrected_signalling_relation` holds the overrides and 9.97's ruled
    edge (build_signaling_layer now calls it, counts unchanged); `relations_a_built_edge_may_carry` gives the stated,
    corrected and typed relations of a member pair; `gene_protein_split.entries_named_by_interaction_rows` takes
    `relations_of_member_pair` and keys a row under each; `experiments/build_gene_protein_split.py` passes
    `omnipath_relations_of_member_pair` (new arguments `--curated-edge-sign-overrides`,
    `--admitted-receptor-g-alpha-coupling`, defaulting to the tables the graph build reads). CollecTRI rows keep their
    one relation. UniProt reviewed proteome fetched to the scratchpad: release 2026_04, 2026-12-04T21:46:36Z,
    sha256 2e424af8c40e..., 8,297,806 bytes.
16. 2026-12-04: measured on the v0.4 release `graph_full` (data/releases/v0.4, 6 October 2026, built before 9.10(a)
    and 9.86), UniProt 2026_04, the raw OmniPath, CollecTRI, Reactome and ChEMBL files on disk: named keys 1,640 before
    and 1,698 after; keys matching a graph edge 1,604 and 1,604; 0 matched edge ends changed; 0 genes regrouped; split
    edges 267,909 before and after, identical. So nothing changes on a graph built before the corrections.
17. 2026-12-04: built a current base graph from this branch into the scratchpad (`agent_ad1bb_graph_full_2026-12-04`,
    without HPA, GEO and Siletti, which are not on disk; 245,229 edges; signalling counts: 33 overrides applied, typed
    707 couples_primary, 110 couples_secondary, 90 g_alpha_regulates_effector, 2 conditional, 1 ruled edge made
    stimulatory; 580/86/63/2 typed edges after deduplication). Measured: named keys 1,640 and 1,698; keys matching a
    graph edge 1,541 before and 1,599 after; 58 matched edge ends changed, all at GNAS: 41 couples_primary and 8
    couples_secondary target ends (receptor to GNAS) and 9 g_alpha_regulates_effector source ends (GNAS to ADCY1 to
    ADCY9), each from no row matched to all four GNAS entries (O95467, P63092, P84996, Q5JWF2); 0 genes
    regrouped (genes_with_several_protein_nodes 0 before and after); split edges 257,771 before and after, identical.
    So on today's graph the fix corrects the records of 58 GNAS ends but routes no edge differently, because the rows
    name all of GNAS's entries together and no gene of this graph has several protein nodes.
18. 2026-12-04: test added to `tests/test_gene_protein_split.py` (GNAS with two entries told apart by two ChEMBL
    targets; a retyped GNAS -> ADCY5 edge and a re-signed GNAS -> X edge go to every protein node without the fix and to
    the named entry with it; the real tables' relations; keys of untouched rows identical with and without). 9 passed.
    Not changed: `experiments/check_rebuild_inputs.py` does not list the two tables as inputs of the split outputs
    (the slice's `graph_split` is not covered by its "neuronal" entry); left to the coordinator.
19. 2026-12-04: full suite on the uncommitted fix (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`):
    "2716 passed, 53 skipped, 4 warnings in 1055.08s (0:17:35)", exit 0. Committed on the branch, not pushed.
