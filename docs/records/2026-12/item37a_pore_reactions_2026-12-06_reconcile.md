# Pore reactions of amendment item 37a: reconciliation with the repository's records

Engineering pass, 6 December 2026 (about 17:23 to 17:40 UTC). Read only on the repository: nothing was edited in
`land-1204`, the main checkout or `data/raw`, and nothing was committed or pushed. It does not interpret the list for
any decision. Its progress log is `reconcile_report.md.progress.md`, beside this file. The working files are in
`reconcile/` (listed in section 9).

**Graphs the numbers were measured on (all on 6 December 2026, from the same inputs):**

- **Today's build** (the scratch build of `build_report.md`): code at `4fc91c9c`, written to
  `pores37a/build/graph_full_neuronal_pores`.
- **Three rebuilds of the neuronal step made by this pass.** Each takes the same base graph
  (`pores37a/build/graph_full_manganese`, built at `4fc91c9c`) and the same inputs: Reactome release 98 exports held on
  4 December 2026, ChEBI 258, UniProt 2026_04 (held copy), the GO GAF of 2026-05-21 and GO 2026-07-26, and
  `--membrane-potential pores_and_clamped_pools`. Each uses the code of one commit:
  - `22e7e6e9`, the commit decision 9.129's dry run of 12 November 2026 was made at. Output in
    `reconcile/build_22e7e6e9/`.
  - `18ce04cf`, the parent of `2c3696d1`. Output in `reconcile/build_18ce04cf/`.
  - `2c3696d1`. Output in `reconcile/build_2c3696d1/`.

The repository was read at `land-1204` HEAD `75f5d8bb`, which is `4fc91c9c` plus three commits that change no graph
code (`git diff --stat 4fc91c9c HEAD`).

## 1. In brief

- **Membership: no difference was found.** The code of 12 November (`22e7e6e9`) builds 56 pore reactions on today's
  inputs, and they are the same 56 reaction ids as today's build. Their signs, `voltage_gates` edges and pool edges
  are also the same.
- **The 12 November dry run's three recorded numbers are reproduced** by the 12 November code on today's inputs:
  - 56 pore reactions;
  - 685.2497 mV, which 9.129 records as "685.2 mV";
  - 267 distinct catalyst genes, counted in the graph;
  - and also the pool edges' 2.296 mV, the single-ion split (sodium 3, potassium 16, chloride 11, calcium 7) and the
    21 carriers the ion-matched test turned away (SLC1A4 17, SLC1A1 2, SLC17A3 1, SLC9C1 1).
- **267 became 260 genes, and 685.2 became 685.36 mV, through one code change: commit `2c3696d1` (27 November 2026).**
  The rebuild at its parent gives 267 genes and 685.2497 mV. The rebuild at `2c3696d1` gives 260 genes and
  685.3595 mV. The rebuild at `2c3696d1` and today's build agree on every pore reaction: weight, sign, catalyst genes,
  catalyst entities, gates and pools.
  - **Genes.** The commit's `REACTOME_ENTITY_MEMBERS_REMOVED` rows take 7 genes out of pore catalyst entities:
    - CHRNA1, CHRND, CHRNE and CHRNG (37a (iii));
    - TRPC4AP, TRPV5 and TRPV6 (37a (v)).
  - **Weights.** The commit's `MIXED_PORE_PERMEABILITIES` change (37d) moves two classes:
    - NALCN, 19.0854 to 19.1936 mV on 2 reactions;
    - the neuronal nicotinic class, 18.8317 to 18.7961 mV on 3 reactions.
    - The net change is +0.1097 mV.
- **Inputs.** The 12 November inputs are not on this machine: `data/raw/reactome` and `data/processed` are absent. So no
  input difference could be measured directly. What can be said:
  - The 12 November code reproduces the recorded counts on today's inputs.
  - The Neuronal System export, which holds 32 of the 56 pores, has the hash the 13 November pass recorded for it
    (section 5).
  - Whether the 12 November dry run's 56 were these same 56 ids cannot be established. No list of them is held
    anywhere in the repository or on this machine.
- **Named in the records and absent today:** no pore reaction. One reaction the records name is a pore that the build
  deletes in both versions of the code: `MAR01527`, Human-GEM's lumped "Sodium Transport (Uniport)" (section 6).
- **Present today and named in no tracked file:** 23 of the 56 (section 7).

## 2. What the repository records

| What | Value | Graph and date | Where |
|---|---|---|---|
| Conductance edges into `VM_c` | 56, "weighing 685.2 mV"; pool edges 2.296 mV; 59 edges in all | dry run at `22e7e6e9`, neuronal variant of `data/processed/graph_full_manganese` of 4 Nov 2026, 12 Nov 2026 | `docs/open_decisions.md` 9.129, "Added 12 November 2026, later" |
| Single-ion split | "sodium 3, potassium 16, chloride 11 with GABA_A and the glycine receptor, calcium 7" | the same dry run | 9.129 |
| Carriers turned away by the ion-matched test | 21 sodium reactions, "SLC1A4 17, SLC1A1 2, SLC17A3 1, SLC9C1 1"; the 10 November pass's 26 on v5 included five of SLC5A8's, below the 1 TPM threshold | the dry run; and v5 of 5 Nov 2026 (10 Nov pass) | 9.129 |
| Catalyst genes | "the 267 catalyst genes of the 56 pore reactions" (screen of 13 Nov against TCDB and UniProt) | not stated; the 28 Nov check says "on the v5 graph and the item-37 dry-run build" | 9.129 (23 Nov addition); `docs/preregistration.md` 37a (vi); rulings draft s.10 |
| Same-pore table | "52 populations over the 56 pore reactions (65 pore nodes after the ruled splits), 11 of them holding more than one reaction" | table of 17 Nov 2026 | `docs/item37_rulings_draft_2026-11-13.md` s.11 |
| Populations | 47 (37a (vii), the conductance pass of 16 Nov 2026) | not stated | `docs/preregistration.md` 37a (vii); rulings draft s.10 |
| Reaction list | **not held**: "No same-pore row and no complete population list exists, because the 56 pore reactions and their 267 catalyst genes are on the v5 graph and the item-37 dry-run build, neither on this machine" | 28 Nov 2026 | `docs/records/2026-11/item37a_pass_check_2026-11-28.md` s.1; the same in `docs/drafts/item37_pass_checks_for_the_owner_2026-11-28.md` |

The 17 November same-pore table is not in the repository. The 27 November pass found no copy on disk, and neither did
this pass: `data/raw/public_pages/fable_passes_2026-11-27/item37a/` holds that pass's report, its values and its check,
not the table. So no reaction-level comparison with the table is possible. The table's own reaction count, 56, equals
today's.

Reaction ids the records name in a pore context, collected by `git grep` over every tracked file and by a keyword
window (`reconcile/context_scan.py`, output `reconcile/pore_context_ids.tsv`):

- **Decision rows.**
  - 9.112 names `RCT_975340`, `RCT_975389`, `RCT_975449` and `MAR05433` as 4 of "the 10 conductive-channel reactions",
    measured on `graph_full_neuronal` of 4 Nov. It also names `RCT_1296046` as written as influx, and "the six
    chloride channels Reactome writes as efflux" without ids.
  - 9.113 names, on v5 of 5 Nov: the calcium pores `MAR_CAV1_CALCIUM`, `MAR_CAV3_CALCIUM`, `RCT_210420`,
    `MAR_ORAI_CALCIUM`, `RCT_9701055`, `RCT_9701141` and `RCT_3295579`; and the calcium-written mixed reactions
    `RCT_432164`, `RCT_622326`, `RCT_629595`, `RCT_975311`, `RCT_9648983`, `RCT_451311` and `RCT_399712`.
- **Preregistration 37a, the rulings draft and the 27 November pass with its check.** These name `RCT_629595`,
  `RCT_3295579`, `RCT_2684901`, `MAR_SODIUM_LEAK`, `MAR06534` and `RCT_432164`; the three nicotinic reactions
  `RCT_622325`, `RCT_622326` and `RCT_629595`; `RCT_1296043` and `MAR_HCN_CURRENT`; `RCT_2730664`; `RCT_3295580`;
  `RCT_2671885`; `MAR_P2X_CATION_ENTRY`; `MAR_ENAC_SODIUM`; `MAR_NAV_SODIUM`; and `MAR05433` "and two Reactome
  reactions not named in the repository" for K_ATP.
- **Other records.**
  - `docs/membrane_potential_constants.md` names `RCT_2671885`, `RCT_3295580`, `RCT_9701141`, `RCT_9701055`,
    `RCT_3295579`, `RCT_432164` and `MAR_SODIUM_LEAK`.
  - `docs/records/2026-10/missing_physiology_review.md` names `RCT_1296045`.
  - `docs/references.bib` names `RCT_1299304`, from the 9.112 single-ion check of 5 November.

**Every one of these is among today's 56.** Where each of the 56 is named is in `reconcile/today_ids_where.txt` and in
the last column of `reconcile/reaction_comparison.csv`.

## 3. How the comparison was made

1. Each tree was extracted with `git archive <commit> | tar -x` into `reconcile/src_<commit>`. This reads the repository
   and writes nothing to it. Its `data/raw` is a symlink mirror made with `cp -rs` (real directories, symlinked files),
   so any file a build writes there lands in the scratchpad. After every run, `find data/raw -newer <start>` on the real
   `data/raw` found nothing.
2. `PYTHONPATH=. python experiments/build_neuronal_graph_variant.py` was run from each tree, with the arguments of
   `build_report.md` section 3 step 5 and the output directory changed. Run times and results:
   - `22e7e6e9`: 17:27:23Z to 17:27:33Z, exit 0.
   - `18ce04cf`: about 17:28Z, exit 0.
   - `2c3696d1`: about 17:28Z, exit 0.
   - The logs are `reconcile/build_<commit>/neuronal.log`.
3. `reconcile/tools/pores_of_graph.py` reads each graph and writes `reconcile/pores_<commit or today>.json`:
   - every `driving_force` edge into `VM_c` from a reaction node, with its sign, weight and `evidence_source`;
   - catalyst genes found by `catalyzed_by` from a gene, or by `member_of` into a `catalyzed_by` entity, which is the
     same reading as `build_report.md` section 9;
   - the pool edges, and the `voltage_gates` targets.
   - The script's first version read a column that does not exist (`evidence`) and recorded empty evidence strings. It
     was corrected to `evidence_source` and rerun on all four graphs; the counts were unchanged.

| graph | pore reactions | distinct catalyst genes (graph) | conductance weight sum, mV | pool edges, mV | voltage_gates |
|---|---|---|---|---|---|
| code `22e7e6e9`, today's inputs | 56 | 267 | 685.2497 | 2.2960 | 9 |
| code `18ce04cf` (`2c3696d1`^) | 56 | 267 | 685.2497 | 2.2960 | 9 |
| code `2c3696d1` | 56 | 260 | 685.3595 | 2.2960 | 9 |
| today's build, code `4fc91c9c` | 56 | 260 | 685.3595 | 2.2960 | 9 |

`22e7e6e9` and `18ce04cf` agree on every pore reaction, as do `2c3696d1` and today's build: same ids, sign, weight,
catalyst genes and entities, gates and pools.

## 4. The differences, reaction by reaction

The 56 ids are identical in the two code versions, so no reaction joins or leaves. Nine reactions differ in weight or
catalyst genes. All nine changes come from commit `2c3696d1`. The other 47 are unchanged in every field compared.

| reaction | class | what changed (12 Nov code to today's) | cause |
|---|---|---|---|
| `RCT_2730664` UNC79:UNC80:NALCN transports Na+ | NALCN | weight 19.0854 to 19.1936 mV; E_rev in the evidence string +2.2 to +4.0 mV | `2c3696d1`, 37d: NALCN `{"Na+": 1.0, "K+": 1.0}` to `{"Na+": 1.3, "K+": 1.2}` |
| `MAR_SODIUM_LEAK` | NALCN | the same | the same |
| `RCT_622325` sodium-permeable nicotinic | nicotinic, neuronal | weight 18.8317 to 18.7961 mV; E_rev -2.1 to -2.7 mV; catalyst genes 7 to 4 (CHRND, CHRNE, CHRNG out) | `2c3696d1`, 37d (P_K/P_Na 1.2 to 1.23) and 37a (iii) (out of RCTE_629590 and RCTE_629576) |
| `RCT_622326` calcium-permeable nicotinic | nicotinic, neuronal | weight as above; genes 9 to 8 (CHRNA1 out) | `2c3696d1`, 37d and 37a (iii) (RCTE_629600, RCTE_629586) |
| `RCT_629595` calcium-permeable postsynaptic nicotinic | nicotinic, neuronal | weight as above; genes 11 to 10 (CHRNA1 out) | `2c3696d1`, 37d and 37a (iii) (RCTE_629592, RCTE_629581) |
| `RCT_3295579` TRPs transport extracellular Ca2+ | single ion (Ca2+) | genes 20 to 17 (TRPC4AP, TRPV5, TRPV6 out of RCTE_3295582) | `2c3696d1`, 37a (v) |

The nine are `RCT_2730664`, `MAR_SODIUM_LEAK`, `RCT_622325`, `RCT_622326` and `RCT_629595`, which changed in weight,
and `RCT_3295579`, `RCT_622325`, `RCT_622326` and `RCT_629595`, which changed in genes. They overlap, so they are six
distinct rows above.

**Counts.**

- **Distinct catalyst genes, 267 to 260.** The genes found only under the 12 November code are CHRNA1, CHRND, CHRNE,
  CHRNG, TRPC4AP, TRPV5 and TRPV6. No gene is new today.
  - GABRD's `member_of` edge to `RCTE_975268` (curated dead-end mechanism, decision 9.71) is in both graphs. So both
    graph-based counts include it: 267 and 260.
  - At build time, which is the set the pore test sees, today's count is 259 (`build_report.md` section 5). By the same
    subtraction the 12 November code's would be 266. That was not captured by a run.
  - Which of the two counts the 13 November screen's "267" was is not stated in the repository. 267 equals the
    graph-based count.
- **Weight, 685.2497 to 685.3595 mV.** 2 x (+0.10827) + 3 x (-0.03560) = +0.10974 mV. Signs are unchanged.
- **Unchanged:** the 9 `voltage_gates` edges, the 3 pool edges (2.2960 mV), the 21 excluded carriers and the 9 pores
  without a conductance edge (the two summaries' lists are equal).

**Code changes since 12 November that change none of the above.** On the five files named in the brief, the later
commits are these:

- `reactome_import.py`: `d448c58d`, `7412ae63`, `450fa62c`, `6504b452`, `08779e7d`, `6d8a19e6`.
- `membrane_potential.py`: `5c50c3d7`, `b6f3b8d7`, `7412ae63`, `3002bf58`, `450fa62c`.
- `build_neuronal_graph_variant.py`: `4c9ec119` (Human-GEM corrections), `8cd37276`, `450fa62c`, `d2f49c97` (37o
  merge), `6d8a19e6`, `2cb1f315`, `64cad551`, `b91a6db1`.
- `protein_descriptors.py` and `curated_mechanisms.py`: no commit after `22e7e6e9`.

Since the `2c3696d1` graph equals today's on everything compared, these commits change no pore membership, weight,
sign or gene set.

They do change the summary and the ion edges:

- `pores_reoriented_to_the_flux_at_rest`: the 9 re-orientations of construction (c), from `450fa62c` on 6 December.
- `human_gem_pore_edges_turned`: 0 today.
- `reactome_small_molecules_merged_into_human_gem`.
- `entity_members_removed`: 3 to 16, of which 13 are `2c3696d1`'s rows.

The "after (c)" directions in `build_report.md` section 7 are therefore new since 12 November. The graph of 22e7e6e9
has no `pores_reoriented_to_the_flux_at_rest` key.

## 5. Inputs: what can and cannot be compared

| input | 12 November dry run | today | comparable? |
|---|---|---|---|
| Reactome | release 98 from `data/raw/reactome/current`, fetched 4 Nov 2026 (decision 9.111; `docs/data_sources.md`) | release 98 exports held on 4 Dec 2026 (`_held_copies_2026-12-04/reactome_v98`) | Partly. `data/raw/reactome` is not on this machine. The rulings draft appendix records the 13 November pass's "pinned export `R-HSA-112316.sbml` (Reactome v98, sha256 `9f6c17cf...b66e`)", and today's held R-HSA-112316 is `9f6c17cf2724...b66e`. The shown characters agree; the full 13 November hash is not recorded. 32 of the 56 pores come from that export. No 4 November hash is recorded for R-HSA-983712 (13 pores) or the other 13 exports. |
| UniProt | release 2026_04, fetched 4 Nov 2026 by paged search, 8,376,727 bytes, sha256 `7314cf58...` (`docs/data_sources.md`, UniProt row) | release 2026_04, fetched 4 Dec 2026 by stream, 8,297,806 bytes, sha256 `2e424af8...` (held pin) | Same release, different bytes. The 4 November file is absent from `data/raw/uniprot`. |
| GO | "GO of that day" (the brief); no hash recorded for the dry run | GAF `db472faf...` (2026-05-21), ontology `b08d45b2...` (2026-07-26), both equal to the hashes `docs/data_sources.md` records for the fetch of 2026-10-07 (`build_report.md` section 2) | Not directly. |
| Base graph | `data/processed/graph_full_manganese` of 4 Nov 2026 | built today at `4fc91c9c` | No. `data/processed` is not on this machine. |
| Human-GEM | v2.0.1 | v2.0.1, the same pinned tag | Yes, by tag. |

**What this leaves.**

- The 12 November code on today's inputs reproduces every count the dry run recorded: 56, 685.2 mV, 2.296 mV, the
  single-ion split, the 21 carriers by gene, and 267 genes.
- So no input difference shows in those counts.
- The 10 November pass's 26 carriers on v5 (5 Nov) against 21 is explained in 9.129 by SLC5A8, five of whose
  reactions never reach the test. On today's graph, `GENE:SLC5A8` has `brain_median_tpm_max` 0.2718 and
  `brain_expressed` False, with 6 `catalyzed_by` edges. That is consistent with the explanation and with today's 21.
- Whether the dry run's 56 ids were today's 56 cannot be checked against the dry run itself. Its reactions were never
  listed, and its inputs are gone.

## 6. Reactions the records name that are absent today

**No pore reaction.** Every pore id in section 2 is among today's 56.

Every other reaction id found in a pore context (61 ids; `reconcile/pore_context_windows_not_today.txt`) was read in
context. None is named as a member of the conductance-edge set.

- **One is a pore reaction the build deletes in both versions of the code:** `MAR01527`, Human-GEM "Sodium Transport
  (Uniport)".
  - It is in `REPLACED_HUMAN_GEM_REACTIONS` at `22e7e6e9` and at `4fc91c9c`, and it is absent from both graphs.
  - Today it passed the pore test and its edge was refused (`build_report.md` section 5).
  - It is named in `experiments/build_neuronal_graph_variant.py`, `tests/test_reactome_import.py` and
    `docs/drafts/v5_pore_flux_9112c_2026-12-06.progress.md`.
- **The rest fall into these groups:**
  - **Carriers or pumps.** `MAR04956` NKCC1, `MAR05990` KCC2, `MAR05429`, `MAR00119`, `MAR07629`, `MAR07630`,
    `MAR07631`, `MAR07632`, `MAR01529` and `RCT_8949703`.
  - **Organellar channels, store releases or SERCA.** `RCT_2855020`, `RCT_169683`, `RCT_2685505`, `RCT_427910`,
    `MAR_TRIC_A_POTASSIUM`, `MAR_TRIC_B_POTASSIUM`, `MAR_TMEM175_POTASSIUM` and `MAR_TRPML_CALCIUM_RELEASE`.
  - **Binding or release reactions.** `RCT_420724`, `RCT_210430`, `RCT_210444` and `MAR_HISTAMINE_*`.
  - **Gene-free reversible Human-GEM reactions.** `MAR08976` and `MAR11311`.
  - **Human-GEM upstream-change records**, not this build's reactions.
  - **Synthetic test ids.** `RCT_500`, `RCT_700` to `RCT_705`, `MAR_TEST*`, `MAR_KIR`, `MAR_NAV` and `MAR_HCN_SODIUM`.

**The 17 November table's ids are unknown** (section 2). The populations the rulings draft and 37a say it touched all
rest on reactions present today:

| what it touched | reactions today |
|---|---|
| the three nicotinic reactions | `RCT_622325`, `RCT_622326`, `RCT_629595` |
| HCN | `RCT_1296043`, `MAR_HCN_CURRENT` |
| NALCN | `RCT_2730664`, `MAR_SODIUM_LEAK` |
| K_ATP | `MAR05433` and the two Reactome reactions named "Activation of ATP sensitive Potassium channels in neuroendocrine cells" (`RCT_1296024`) and "... in muscle cells" (`RCT_1369017`) |
| the TRP set | `RCT_3295579` |
| the anoctamins | `RCT_2684901` |
| the GIRK entity | `RCT_1013020` "Activation of GIRK/Kir3 Channels" |
| the split Human-GEM chloride reaction | `MAR06534` |
| NMDA | `RCT_432164` |
| kainate | `RCT_451310`, `RCT_451311` |
| AMPA | `RCT_399711`, `RCT_399712`, `RCT_420980`, `RCT_438037` |

The table pairs reactions with the populations by the reactions' names and the rulings' wording only. Which reaction
holds which population is not settled here.

## 7. Reactions present today that no tracked file names

These 23 of the 56 are named in no tracked file of `land-1204` (`git grep -w`, `docs/study_sheet_figures` checked
separately: it names only `MAR05433`):

- **Human-GEM:** `MAR06058` "transport of chloride (cytosol to extracellular)".
- **AMPA:** `RCT_399711`, `RCT_420980`, `RCT_438037`.
- **Kainate:** `RCT_451310`.
- **Chloride:** `RCT_2744228` CLCN1/2/KA/KB, `RCT_2744242` TTYH2/3, `RCT_2744349` TTYH1, `RCT_2744361` BESTs,
  `RCT_9659568` ANO1.
- **Potassium:**
  - `RCT_1013020` GIRK/Kir3;
  - `RCT_1296024` and `RCT_1369017` (ATP-sensitive potassium channels);
  - `RCT_1296035`, `RCT_1296037` and `RCT_1296039` (Ca2+-activated K+ channels of intermediate, large and small
    conductance);
  - `RCT_1296127` (voltage-gated K+);
  - `RCT_1296348` TREK, `RCT_1299297` THIK, `RCT_1299318` TASK, `RCT_1299338` TRESK, `RCT_1299359` TALK.
- **Sodium:** `RCT_2672334` "SCNN channels transport extracellular Na+ to cytosol".

The remaining 33 are named somewhere. The files for each are in `reconcile/reaction_comparison.csv`.

- Two of them, `RCT_1296045` and `RCT_1299304`, are named only once: in an October record and in a `references.bib`
  note.
- `RCT_1296043` is named in records and not in code.
- Of the six chloride reactions re-oriented today, only `RCT_2684901` is named by id. 9.112 refers to the six together
  as "the six chloride channels Reactome writes as efflux".

## 8. Other counts in the repository, beside today's (history, other graphs)

These were measured on other graphs or by other rules, and are not evidence about today's graph:

- **9.112, on `graph_full_neuronal` of 4 Nov 2026.**
  - "10 conductive-channel reactions", by a catalyst gene-symbol rule. Four are named, all present today.
  - "77 reactions are GO:0005216-catalysed".
- **9.113, on v5 of 5 Nov.** Seven calcium-only reactions of mixed pores, against eight that "9.112 counted ... on
  `graph_full_neuronal`, the difference not traced". This pass did not trace it either.
- **The 10 November pass, on v5.** 26 carrier reactions, explained in 9.129 (section 5 above).
- **Population counts.** 47 (16 Nov) against 52 (17 Nov), and 65 pore nodes after the ruled splits. The repository
  gives both counts and holds neither table, so this pass cannot reconcile them.

## 9. Failures, limits and files

**Failures and limits.**

- **Failed:** a whole-chain rebuild at `22e7e6e9` (base, manganese, neuronal) on today's raw inputs, into
  `reconcile/build_22e7e6e9_full/`.
  - The base build exited 1: `ValueError: cluster types with no cell class: ['astrocytes', 'bergmann glia',
    'brainstem vglut2+ excitatory', ...]`, from `brain_expression_descriptors.hpa_cell_class_table`. The HPA file on
    disk is the release decision 9.155 moved to on 27 November, which the 12 November code does not map.
  - The manganese and neuronal steps then exited 1 for want of a base.
  - So the effect of base-graph code changes since 12 November is not isolated. Every comparison in sections 3 and 4
    uses today's base.
- **Not possible:** a direct comparison of inputs or of the dry run's reaction ids. The 12 November Reactome, UniProt
  and base graph are not on this machine (section 5).
- **Not measured:** the 266 build-time gene count under the 12 November code (section 4).

**Files written** (all under `pores37a/`):

| file | contents |
|---|---|
| `reconcile_report.md` | this report |
| `reconcile_report.md.progress.md` | the progress log |
| `reconcile/reaction_comparison.csv` | sha256 `ab3713ed...d2a5`. The 56 rows, each with: weight under the 12 Nov code and today, sign, gene counts, genes lost, cause, and the repository files naming it |
| `reconcile/pores_today.json`, `pores_22e7e6e9.json`, `pores_18ce04cf.json`, `pores_2c3696d1.json` | sha256 `ddffaed4...`, `6bac33d2...`, `48635a98...`, `8db588bd...`. Measured on today's build and on the three rebuilds |
| `reconcile/build_22e7e6e9/`, `build_18ce04cf/`, `build_2c3696d1/` | each with `graph_full_neuronal_pores/` and `neuronal.log` |
| `reconcile/build_22e7e6e9_full/` | the failed whole-chain run's logs |
| `reconcile/src_22e7e6e9/`, `src_18ce04cf/`, `src_2c3696d1/` | the archived trees, with symlink mirrors of `data/raw` |
| `reconcile/tools/pores_of_graph.py` | the graph reader |
| `reconcile/context_scan.py` | the repository scan |
| `reconcile/today_ids_where.txt`, `pore_context_ids.tsv`, `pore_context_windows_not_today.txt` | where each id is named |
| `reconcile/row_9.112.txt`, `row_9.113.txt`, `row_9.129.txt`, `row_9.132.txt` | the decision rows as read |
| `reconcile/today_ids.txt` | today's 56 ids |
