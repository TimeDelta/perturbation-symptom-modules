# Progress log: building the settled items of the Human-GEM v2.1.1 adjudication

Engineering pass of 5 December 2026 (Opus 5.5; engineering only, no source read or interpreted). Branch
`humangem-v211-adjudicated`, from `16201d7` (the held branch: pin to v2.1.1, corrections re-anchored, Q4 merged) with
`origin/main` merged in. Source of every change: `docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04.md`
(Fable pass, 4 December 2026, decision 9.151 step (3)), plus chloride option A, which the owner ruled on 5 December
2026 ("I accept fix A for chloride"). Not built here: the five calcium-store reactions MAR20212-MAR20216, methylcobalamin
(CHEBI:28115), decision rows, `docs/preregistration.md`, the study sheet. No full graph build.

## Steps

1. Branch made from `16201d7`; `origin/main` merged (commit `cf7d65e`). Conflicts: `configs/documentation_registry.json`
   and `experiments/generate_docs_index.py` keep both sides' additions; `docs/README.md`, `docs/file_index.md`,
   `docs/status.md` take main's text, to be regenerated. Read the record in full. Next: the corrections table.
2. Data for the checks: copied into this worktree's ignored `data/raw/` the v2.1.1 model files, ChEBI 258 and Reactome
   v98 that the held branch's pass fetched (from `.claude/worktrees/agent-ade24a78065bb4d74/data/raw/`); the five
   Human-GEM SHA-256 equal `PINNED_HUMAN_GEM_SHA256`. `data/brenda/brenda_2026_1_human_regulation_subset.json.gz` is
   tracked (sha256 3f98badf..., the same in the main checkout).
3. Corrections table (record section 1), by content, with a scratch script that checks the csv round-trips byte for
   byte first: dropped `value,MAM03787c,metChEBIID`; `species_added MAM20076l` template MAM20076n -> MAM20076c and its
   note's passage rewritten as the record proposes (dated 5 December 2026, the day of the re-anchoring, where the
   record's draft said 4 December); `reaction_species MAR20096` participant column and pinned value MAM20076n ->
   MAM20076c, note re-worded as proposed; `reaction_gene_rule` of MAR20096 and MAR20097: `pinned_value` ->
   `ENSG00000104763 or ENSG00000138744 or ENSG00000177076 or ENSG00000188611` (the yml string; the SBML's
   geneProductRefs are in the same order), `corrected_value` unchanged, one dated clause added to each note. 53 rows.
   Checked on v2.1.1 (scratch `verify_table.py`): `corrections_without_their_row` is empty; the SBML text and the cobra
   model both apply the whole table; MAR20096 is `MAM02040l + MAM20076l --> MAM02674l + MAM02929l`, MAR20096 and
   MAR20097 `ENSG00000104763 or ENSG00000138744`; species in no reaction MAM03550c, MAM03977c, MAM20075c and now
   MAM20076c. Next: the module docstring and the guard tests.
4. Text and tests that described the five rows as pending, brought to the adjudicated state:
   `graph/human_gem_corrections.py` docstring (the five as dated history; MAM20076c now in no reaction; the gene rows'
   effect on v2.1.1 a removal of ASAH2 and ACER2); `tests/test_human_gem_corrections.py::test_the_repository_table_parses`
   (no MAM03787c row, MAM20076l copies MAM20076c, MAR20096 moves MAM20076c, pinned rule the four-gene string);
   `tests/test_human_gem_identifier_guards.py`: `ROWS_PENDING_ADJUDICATION`, `corrections_without_the_pending_rows` and
   the test that the full table stopped at the five are gone (their history in a dated comment), the fixtures apply the
   whole table, `test_every_correction_finds_its_row_in_the_pinned_files` checks every row and each reaction's rows on
   their own, MAR20096 asserted in the lysosome on MAM20076l, MAR20096/MAR20097 ASAH1 or NAAA with ACER2 and ASAH2 kept
   on MAR00716 and MAR00753, MAM20076c added to `SPECIES_IN_NO_REACTION_NOT_YET_ADJUDICATED`; the Q3 comment corrected
   to the record's section 5 (MAM03569 merged into MAM00008, not blank; the one-by-one check made) and the list renamed
   `ABSENT_FROM_CHEBI_NOT_YET_ADJUDICATED`. `docs/confirmatory_runbook.md`'s 9.151 paragraph brought to date. Both
   Human-GEM test files on v2.1.1 with ChEBI 258: 79 passed. Next: MAR07629 (record section 2).
5. MAR07629 (record section 2): the five `(gene, "MAR07629")` rows of `HUMAN_GEM_CATALYSIS_REMOVED` deleted, the
   `("SLC8B1", "MAR09580")` row kept; the comment above the table rewritten (NCLX's row current, the SERCA/SPCA rows and
   MAR07629 as dated v2.0.1 history, PR #1116, the doubled PMCA catalysis of v2.0.1 graphs, MAR20212-MAR20216 left as
   v2.1.1 gives them for the owner). Checked on the corrected v2.1.1 SBML (scratch `calcium_reactions.py`): no
   MAR07629; MAR00119 "transport of Ca2+ (cytosol to extracellular), PMCA", ATP2B1-4, Ca2+ c -> e; MAR09580 SLC8B1
   alone. `tests/test_reactome_import.py` asserts `set(HUMAN_GEM_CATALYSIS_REMOVED) == {("SLC8B1", "MAR09580")}`.
   `graph/reactome_import.py`: the docstring's catalysis_removed example and the ORGANELLE_CALCIUM_STORES comment
   (the Golgi reason was v2.0.1's; v2.1.1 adds Human-GEM Golgi uptake and release on currency nodes) brought to date.
   How the code treats MAR20212-MAR20216 (read from the code and the corrected SBML, no graph built): each stays a
   Human-GEM reaction of the metabolic layer, catalysed by its genes (MAR20212 and MAR20213 ATP2A1-3; MAR20214
   ATP2C1-2; MAR20215 ITPR1-3, RYR1-3, TMCO1; MAR20216 ITPR1-3, RYR1-3), its calcium on MAM01413c, MAM01413r and
   MAM01413g, all named "Ca2+" and so currency by name; the Reactome import gives none of them a pool, store,
   membrane-potential, conductance or voltage-gating edge (`ions_moved_inward` counts only cytosol/extracellular
   moves, so it is empty for all five; no catalyst matches the voltage-gated patterns), so `NEURON_MAM01413r` is still
   filled and emptied by Reactome's reactions alone and no Golgi store exists.
6. Chloride, option A (record section 3): `IONS_WITHOUT_A_HUMAN_GEM_CHARGE` and `ION_POOL_ALIASES` now `{}` and
   `ION_CHEBI_TERM_OF_BASE` without MAM02144; their comments rewritten with the v2.0.1 state as dated history naming
   9.4, 9.17, 9.75 and 9.151; `graph/reactome_import.py` docstring, the alias comment of the conductance test and the
   changes_ion_pool comment brought to date; `main()`'s comment on the Reactome-only ions. Checked on the pinned files
   (scratch `chloride_check.py`): the build's mapper sends CHEBI:17996 to MAM01442 (and CHEBI:17883 too; CHEBI:29311
   to nothing); SBML charge of MAM01442 -1, the guard's -1; Reactome's chloride species are 6 (c 1, e 1, l 3, v 1),
   all on MAM01442; 23 Reactome reactions carry MAM01442 (the 23 the 9.75 comment counted on MAM02144);
   GABA-A RCT_975340 -1, glycine receptor RCT_975389 -1, NKCC1 RCT_426086 0, KCC2 RCT_426155 0. Tests adapted:
   `tests/test_chloride_charge_fix.py` (written-participant arithmetic with MAM01442, plus a data-gated test of the
   same four reactions through the build's own mapper and guard), `tests/test_chebi_charge_guard.py` (MAM01442 in the
   GABA-A sum; v2.0.1 annotations as history), `tests/test_chloride_charge_sum.py` (graph-reading, skips here: no
   MAM02144 node, GABA-A and glycine receptor draw on `NEURON_MAM01442e` and fill `NEURON_MAM01442c` by their own
   edges), `tests/test_reactome_import.py` (Reactome chloride on CHLORIDE by default; a test of option A; the alias
   mechanism kept and tested on the v2.0.1 arrangement; `ION_POOL_ALIASES == {}`). 65 tests of these files pass, 6
   skip (graphs not built). A consequence to report: Reactome's three lysosomal and one vesicular chloride species
   land on MAM01442l (Human-GEM's node, named "chloride", not on the currency name list) and MAM01442v (new, "Cl-",
   currency by name), where on v2.0.1 they were MAM02144 nodes named "Cl-"; whether MAM01442l is currency is the base
   graph's degree rule, unmeasured here. Next: the BRENDA table.
7. BRENDA table (record sections 3 and 4): NOT regenerated. Its generator, `experiments/map_brenda_regulation_to_graph.py`
   (the rebuild's `brenda` stage), reads a gene-and-protein split graph (`data/processed/graph_full_neuronal_split`,
   for `nodes.uniprot_entry` and the metabolite display names) and `data/raw/uniprot/uniprot_human_reviewed.tsv.gz`.
   Neither is on disk: no `data/processed` in this worktree, in the main checkout or in any worktree under
   `.claude/worktrees/` (searched to depth 6 under /home/user), and the main checkout's `data/raw/uniprot` holds only
   the manganese cofactor table. The ChEBI ontology, the v2.1.1 metabolites table and the BRENDA human subset are on
   disk. A split graph would need a graph build, which this pass was told not to run, so the table is left as committed
   (not hand-edited). It holds 25 rows on ids v2.1.1 lacks: 22 on MAM02144 (BRENDA's "Cl-"), one each on MAM00625,
   MAM01391 and MAM03322; `graph/brenda_enzyme_regulation.add_brenda_enzyme_regulation` skips such rows and counts them
   as `metabolite_absent`, so a v2.1.1 build does not fail on them, and the `brenda` stage then regenerates the table and
   names the graphs to rebuild. `docs/confirmatory_runbook.md` says so.
8. Vanished ids (record section 4), checked on v2.1.1 with ChEBI 258 (scratch `manual_mapping_check.py`):
   `MANUAL_HUMAN_GEM_MAPPINGS["CHEBI:32797"]` repointed MAM00653 -> MAM03188, its comment rewritten with v2.0.1 as dated
   history (this is the comment at line 84 the record named as stale). The bridge's equivalent route already sends
   CHEBI:32797 to MAM03188 (`map_definition_to_metabolites` -> ({MAM03188}, 'equivalent')), so the manual entry is not
   read on v2.1.1; kept, as the record leaves keep-or-drop to the coordinator. MAM03188 is "(S)-2-hydroxyglutarate"
   (c, e, m; CHEBI:16782) and the substrate of MAR00718 (L2HGDH, ENSG00000087299) in m; MAM20012 is the R form.
   MAM00625 -> MAM00623: no code or config but the BRENDA table names MAM00625 (one row), so nothing is changed until the
   table is regenerated (step 7). Left for the owner, untouched: `CHEBI:28115` -> MAM03322 (methylcobalamin), and
   MAM01391. What the code now does with CHEBI:28115: no v2.1.1 metabolite carries it or an equivalent, so
   `map_definition_to_metabolites` falls to the manual entry and returns ({MAM03322}, 'manual'); MAM03322 is in neither
   v2.1.1's metabolite table nor its model, so a label row on it reaches no graph node, and the Reactome import would
   name a node MAM03322<letter> only if a Reactome species carried CHEBI:28115. The entry's comment ("methylcobalamin ->
   methylcobalamin") is stale on v2.1.1 and left as briefed; recorded in the commit message. Manual targets not in
   v2.1.1: MAM03322 (above) and MN2 (the manganese variant's node, by design).
9. `docs/data_sources.md` row 8: licence cell "open" replaced with the record's section 6 text ("**CC BY 4.0,
   verified**: `LICENSE.md` at tag v2.1.1, ..."); the version cell, which still described the v2.0.1 pin as current
   ("not built"), rewritten for v2.1.1 with the v2.0.1 state as dated history. Not done (outside the brief): the
   record's proposal to add the licence quote and addresses to `docs/label_source_review.md` section 11.
10. Correction to step 8's last sentence on CHEBI:28115: no Reactome v98 export carries CHEBI:28115 (grep of the 15
    exports), so the import makes no node of it at all. Related tests before committing: the two Human-GEM files, the
    chloride, charge-guard and Reactome-import files, BRENDA mapping and regulation, config CSVs, laboratory labels,
    neuronal regulation and rebuild-input checks: 209 passed and 1 skipped in one run, 59 passed and 6 skipped in the
    other (graph-reading tests skip: no graph built). Next: commit the work, regenerate the pages, full suite.
11. Committed locally (1b98e2e the build, 8c9c06f the regenerated index pages; nothing pushed). Full suite on 8c9c06f,
    5 December 2026 (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`): 6 failed, 2725 passed,
    37 skipped in 342 s. Every failure is one the brief allows: `test_documentation_process.py::
    test_every_tracked_document_is_registered_and_every_entry_is_tracked` names this log alone (unregistered, as
    briefed); and five study-sheet stamps. Two depict `graph/reactome_import.py`, whose change here is comments and
    docstrings only: diagrams 7d950678-d77c ("Membrane potential, as built", 4 November 2026 graph) and a7538790-dcbd
    ("What the graph holds, as built", v5 graph of 5 November 2026); both stand for graphs built before this change, so
    their numbers are unchanged until a rebuild (option A will move Reactome's chloride off changes_ion_pool onto
    substrate_of and product_of, which a v2.1.1 build's counts will show). Three were already stale at the base 16201d7,
    on `graph/compartment_ph.py`, which this branch does not touch: diagram 081c3c6e-6907 and passages
    mtp7zsmsxgy.20783 and mtp7zsmsxgy.28782. None was restamped (the study sheet is not this pass's). Done.
