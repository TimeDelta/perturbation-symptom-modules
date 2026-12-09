# Gate recount for item 37a, 7 December 2026

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also").
>
> What is true of it, read from its own log and the workflow journal (`gate-recount-and-draw-deadlines`,
> `wf_b86b3674-c06`, started 7 December 2026 at 03:33 UTC): an engineering measurement on Opus 5.5 (`claude-opus-5-5`),
> as it says of itself. It interprets nothing for a decision. It finished (its log's step 6, and the workflow returned it).
> No independent check of it exists. The workflow's two Fable agents wrote and verified the list of draw deadlines, not
> this recount.
>
> The progress log and scripts it names under the session's scratch directory (`/tmp/claude-0/...`) are filed: the log
> as `item37a_gate_recount_2026-12-07.progress.md`, and `gate_recount_tools/` (`hpa_max.py`, `hpa_rows.tsv`,
> `gtex_max.py`, `gtex_out.txt`, `run_gate.py`, `run_gate_out.txt`) in `item37a_gate_recount_2026-12-07/`. Not filed:
> `gate_recount_tools/code37b/`, a `git archive` of `item37b-ready` at `9aa2b720`, which is on origin as
> `backup/2026-12-08/item37b-ready`. `run_gate.py` imports from it, so it must be extracted again before that script
> runs. The inputs under `data/raw/` are the pinned downloads the body names.
>
> Known since, dated: `docs/preregistration.md` on `main`, item 37a, "Amended 7 December 2026: part (iii)'s test reaches a
> pore from every source", gives these values (GABRR2 1.8 TPM, KCNK18 1.2, KCNK17 1.2, TRPA1 2.2) as "a count made on
> the file on 7 December 2026 and not on a built graph". It also says the extension is "Not built", and that the count
> "is taken again on the first graph built under 37b".

This was an engineering measurement run on Opus 5.5. It only read the repository and its branches through `git show` and `git archive`, and it edited, committed and pushed nothing. It does not interpret the numbers for a decision, which would be research for Fable. The progress log is at `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gate_recount_1207.md.progress.md`. Scripts and their outputs are in `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gate_recount_tools/`.

**Graph and code:** no graph was built.
- Values are read directly from the pinned input files.
- The gate was evaluated with the `item37b-ready` branch's own `brain_expressed_symbols`. That branch is at commit 9aa2b720 and was extracted with `git archive`.
- `origin/main` was at cbdc395a.

## Inputs and hashes

| Input | Path on disk | SHA-256 | Against the pin |
|---|---|---|---|
| HPA regional bulk | `/home/user/perturbation-symptom-modules/data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip` (2,096,025 bytes; member `rna_brain_region_hpa.tsv` dated 2026-11-10, 10,888,262 bytes) | a6cd5e1423085c56f673ee4771f5dbca9a0ef4ecb257d7efa3f06b7887b4340d | Matches the pin in `scripts/fetch_raw_sources.sh` line 169 on `origin/main` (address `https://www.proteinatlas.org/download/tsv/rna_brain_region_hpa.tsv.zip`). This is the only copy under the repository or its worktrees, so nothing was fetched. |
| GTEx v10 median TPM | `/home/user/perturbation-symptom-modules/data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz` (8,846,936 bytes) | b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294 | `fetch_raw_sources.sh` line 155 fetches this file with **no hash pin**. Line 154 records only the byte count, which matches. The hash equals the one recorded in `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md` line 39. |
| Reactome v98 SBML (held copies) | `/home/user/perturbation-symptom-modules/data/raw/_held_copies_2026-12-04/reactome_v98/R-HSA-112316.sbml` and `R-HSA-983712.sbml` | 9f6c17cf2724e5ff6efdefd7853eee935e1bdf66e031350bf098274fe043b66e and 94bfb70b0de714428207e1a583dbc6fd8b325cdba2502427b9e64371cdd8a2f3 | All 15 `.sbml` files match both `SHA256SUMS` and their `.pin.json` files (fetched 2026-12-04T21:04Z). |
| HGNC (UniProt to symbol) | `/home/user/perturbation-symptom-modules/data/raw/hgnc/hgnc_complete_set.txt` | 2b4224ea847df2fc6982f5b2a52804c5d92fbb8810b134afb636f6029452dc03 | Matches its `pin.json` (monthly release of 2026-10-02). |

## Catalysts, read from the SBML exports

The catalysts are the SBO:0000013 modifiers of each reaction. Their UniProt accessions were mapped to genes through HGNC's `uniprot_ids` column. The Ensembl IDs match the HPA rows.

| Reaction | Catalyst entity | Members | Genes |
|---|---|---|---|
| RCT_975449, GABRR pentamers:GABA transport Cl- in | R-HSA-975448, "GABRR pentamers:GABA" (Complex) | 5xP28476, 5xA8MPY1, 5xP24046, CHEBI:59888 | GABRR2, GABRR3, GABRR1 |
| RCT_1299338, Activation of TRESK | R-HSA-1299256, "TRESK homodimer" (Complex) | 2xQ7Z418 | KCNK18 |
| RCT_1299359, Activation of TALK | R-HSA-1299271, "TALK 1and 2" (DefinedSet) | Q96T55, Q96T54 | KCNK16, KCNK17 |
| RCT_9701055, TRPA1 tetramer transports Ca2+ in | R-HSA-9701182, "TRPA1 tetramer" (Complex) | 4xO75762 | TRPA1 |

- RCT_9701055 also has a positive regulator, which is not a catalyst: R-HSA-5357794, made of RIPK1, RIPK3 and MLKL.
- **Comparison with the record of 6 December:** this agrees with section 4 point 1 of `docs/records/2026-12/item37a_pore_reactions_2026-12-06.md` on `origin/main`. It also agrees with that record's CSV, which lists the same genes and the entities RCTE_975448, RCTE_1299256, RCTE_1299271 and RCTE_9701182.
- **TRPA1 in a second pore:** TRPA1 also catalyses RCT_3295579 (TRPs transport Ca2+, 17 genes). That reaction has other catalysts and is not one of the four.

## Expression, maximum over brain regions

The HPA file reports values to one decimal and has 11 regions, spinal cord included. The GTEx file has 13 `Brain_` columns, spinal cord c-1 included. The build's readers take the maximum over all of these regions, and spinal cord is never the HPA maximum for these genes.

| Gene | HPA TPM | HPA pTPM | HPA nTPM | GTEx max TPM (tissue) |
|---|---|---|---|---|
| TRPA1 | **2.2** hippocampal formation | **3.2** hippocampal formation | **2.5** hippocampal formation | 0.069235 (Cortex) |
| GABRR1 | 0.6 cerebellum | **1.0** cerebellum | 0.8 cerebellum | 0.0843585 (Cerebellum) |
| GABRR2 | **1.8** cerebellum | **3.0** cerebellum | **2.1** cerebellum = cerebral cortex | 0.562788 (Cerebellum) |
| GABRR3 | 0.5 cerebellum | 0.9 cerebellum | 0.6 cerebellum | 0 (all 13) |
| KCNK16 | 0.3 medulla oblongata | 0.5 medulla oblongata | 0.3 medulla = midbrain = thalamus | 0.031613 (Spinal cord c-1; 0.016398 without it) |
| KCNK17 | **1.2** midbrain | **1.7** midbrain | **1.3** thalamus | 0.538113 (Putamen) |
| KCNK18 | **1.2** hypothalamus | **1.7** hypothalamus | **1.6** hypothalamus | 0.188421 (Nucleus accumbens) |

Bold marks values of 1 or more. These are the regions at 1 or more for each gene and column:

| Gene | TPM | pTPM | nTPM |
|---|---|---|---|
| TRPA1 | cortex 1.9, hippocampal formation 2.2, medulla 1.0 | amygdala, basal ganglia, cortex, hippocampal formation, medulla | amygdala, cortex, hippocampal formation, medulla |
| GABRR2 | all 11 regions | all 11 regions | all 11 regions |
| KCNK18 | hypothalamus only | hypothalamus only | hypothalamus only |
| KCNK17 | hypothalamus 1.0, midbrain 1.2 | 7 regions | 5 regions |
| GABRR1 | none | cerebellum at exactly 1.0 | none |

No catalyst of the four reactions reaches 1 TPM in any GTEx brain tissue, TRPA1 included. This agrees with the record's values of 0.069, 0.084, 0.563, 0, 0.188, 0.032 and 0.538.

## The gate in the code (`item37b-ready`, 9aa2b720)

The gate is read in `experiments/build_neuronal_graph_variant.py`, lines 495 to 500:

```
    base_is_annotated = "brain_expression_known" in nodes.columns
    expression_tables = load_expression_tables(
        arguments.brain_expression, arguments.hpa_brain_region, arguments.hpa_brain_region_column,
        arguments.cell_class_expression if base_is_annotated else None, arguments.geo_pineal_dir, arguments.siletti_aggregate, arguments.siletti_splatter)
    expression = expression_tables.gtex  # GTEx's table, which the alternative members' share reads (curated_mechanisms.alternative_share)
    brain_expressed_genes = brain_expressed_symbols(expression_tables, arguments.minimum_brain_tpm)
```

The defaults are set at lines 415 and 418:

```
    parser.add_argument("--hpa-brain-region-column", choices=HPA_BRAIN_REGION_VALUE_COLUMNS, default=HPA_BRAIN_REGION_THRESHOLD_COLUMN,
    parser.add_argument("--minimum-brain-tpm", type=float, default=BRAIN_EXPRESSION_MINIMUM_TPM,
```

`mechanistic_pathway_learning/graph/build_physiology_graph.py` on the branch sets these at lines 522, 538 and 539:

```
BRAIN_EXPRESSION_MINIMUM_TPM = 1.0
HPA_BRAIN_REGION_VALUE_COLUMNS = ("TPM", "pTPM", "nTPM")
HPA_BRAIN_REGION_THRESHOLD_COLUMN = "TPM"
```

Lines 776 to 784 hold the rule itself:

```
def brain_expressed_symbols(tables: ExpressionTables, minimum_tpm: float) -> set[str]:
    """... at least minimum_tpm in a brain tissue of GTEx or in a brain region of HPA's regional bulk. The neuronal
    variant's gate on Human-GEM reactions (graph/reactome_import.py, brain_expressed_genes) reads it."""
    symbols = set(tables.gtex.loc[tables.gtex.brain_median_tpm_max >= minimum_tpm, "gene_symbol"])
    ...
        symbols |= set(hpa.loc[hpa[HPA_BRAIN_REGION_NODE_COLUMN] >= minimum_tpm, "gene_symbol"])
```

So the gate reads the region rule. The default column is **TPM**, the threshold is 1.0, and the comparison is `>=`, which includes 1.0 itself. The code comment at lines 533 to 537 says the column is the default of a question that is still open (decision 9.155 (3)), not a ruling.

**The task assumed this gate also applies to Reactome and curated pores. On this branch it does not.** In `mechanistic_pathway_learning/graph/reactome_import.py` on `item37b-ready`:
- Reactome reactions enter at line 579 with no expression test: `reaction_records[node_id] = (participants, catalyst_genes, reactant_nodes, product_nodes, "Reactome")`.
- Curated reactions enter at line 621 with no expression test either.
- The only gate is at lines 656 to 658, and it covers Human-GEM reactions alone:
  ```
      for reaction_id, participants in human_gem_participants.items():
          genes = catalysts_of.get(reaction_id, set())
          if reaction_id in letter_of_node and genes & brain_expressed_genes:
  ```

Three further checks support this:
- The 37b branch does not change `reactome_import.py`; its diff against the merge-base with `main`, 567c1ff, leaves it untouched.
- `origin/main` has the same structure, with its gate at line 682.
- `git grep` finds no other place on the branch where `brain_expressed_genes` gates or removes reactions.

## Conclusion for each reaction

| Reaction | Before 37b (GTEx brain ≥ 1 TPM): fails the test? | Removed as coded (`main` and `item37b-ready`) | 37b rule, TPM | 37b rule, pTPM | 37b rule, nTPM |
|---|---|---|---|---|---|
| RCT_975449 (GABRR1/2/3) | Yes, no catalyst passes | No: the gate does not reach Reactome | Passes (GABRR2 1.8) | Passes (GABRR2 3.0, GABRR1 1.0) | Passes (GABRR2 2.1) |
| RCT_1299338 (KCNK18) | Yes | No | Passes (1.2) | Passes (1.7) | Passes (1.6) |
| RCT_1299359 (KCNK16/17) | Yes | No | Passes (KCNK17 1.2) | Passes (KCNK17 1.7) | Passes (KCNK17 1.3) |
| RCT_9701055 (TRPA1) | Yes | No | Passes (2.2) | Passes (3.2) | Passes (2.5) |

"Passes" means the reaction would not be removed even if the gate were applied to every source. The columns for the 37b rule come from running the branch's own `brain_expressed_symbols` on the pinned files; the output is in `gate_recount_tools/run_gate_out.txt`. Under that rule the four reactions take these genes:

| Column | Brain-expressed set | Genes it holds from the four reactions |
|---|---|---|
| GTEx alone (before 37b) | 20,706 symbols | none |
| TPM | 23,539 symbols | GABRR2, KCNK17, KCNK18, TRPA1 |
| pTPM | 23,943 symbols | GABRR1, GABRR2, KCNK17, KCNK18, TRPA1 |
| nTPM | 23,703 symbols | GABRR2, KCNK17, KCNK18, TRPA1 |

The 37b set is the GTEx set plus the HPA set, so every reaction that passed the GTEx test still passes. If the gate were applied to every source, the record's "would hold 52" becomes 56 under any of the three columns. This follows by set inclusion from the record's statement that only these four fail the GTEx test; it was not rebuilt.

## Where this differs from the drafted claim

1. **All the numbers are confirmed** to the file's own precision:
   - TRPA1 2.2 / 3.2 / 2.5
   - GABRR2 1.8 / 3.0 / 2.1
   - KCNK18 1.2 / 1.7 / 1.6
   - KCNK17 1.2 / 1.7 / 1.3
   - "No catalyst reaches 1 TPM in any GTEx brain tissue (TRPA1 included)" is confirmed.
2. **Wording:** the claim says "the catalysts of four Reactome pore reactions reach 1". What is true is that at least one catalyst of each reaction reaches 1. GABRR3 and KCNK16 reach 1 under no column.
3. **Not in the draft:** GABRR1 reaches exactly 1.0 pTPM in the cerebellum, which `>=` admits. This changes no reaction's outcome, because GABRR2 already carries RCT_975449.
4. **The premise behind the comparison:** as coded on `item37b-ready` and on `main`, no expression gate applies to Reactome or curated reactions. Under either test these four are not removed today. The comparison only bites if the gate is extended to every source, the case the record of 6 December leaves unsettled ("Which is intended is not settled here").
5. **A stale docstring:** `reactome_import.py` says "A Human-GEM reaction counts only when a catalysing gene is expressed in brain (GTEx)" (line 44 on `item37b-ready`, line 52 on `main`). That is accurate on `main`, but on the 37b branch the gate reads GTEx or HPA. It should be corrected when 37b lands.

## What could not be checked

- **GTEx has no hash pin in the fetch script**, so the GTEx file was checked only by its byte count and against the hash in the build record of 6 December. Both match.
- **No graph was built.** The verdict that these reactions are not removed as coded rests on reading the code and running the gate function, not on a built graph.
- **The 52-to-56 statement covers the 6 December scratch build only.** It holds for that build's other inputs and was not re-measured.
- **Pre-existing changes in the worktree:** the worktree `land-1204` shows modifications this pass did not make, in `configs/decision_status.json`, `docs/data_sources.md` and `docs/drafts/ctd_notice_draft.md`. They were left as they are.
