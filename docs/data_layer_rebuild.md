# Rebuilding the data layer in a new container: what reproduced and what did not

Written 10 October 2026, by the session that followed the one of 6 to 10 October. `data/raw`, `data/processed` and
`runs/` are not in git, so a new container starts with none of them, and the confirmatory inputs had to be rebuilt
before anything else could be done. This file records each step, the check it was held to and the result. The commands
are in `scripts/fetch_raw_sources.sh` and `scripts/rebuild_data_layer.sh`.

The container had 2 cores and 7 GB of memory, against the 4 cores of the earlier one.

## The short version

- Every graph table reproduces its recorded node and edge counts, and every evidence table reproduces every recorded
  count.
- Three tables with a recorded SHA-256 match it byte for byte: the neuronal graph's `nodes.parquet`, the OnSIDES report
  table of v3 and the evidence report table of v3.
- Four recorded hashes do not reproduce: the neuronal graph's `edges.parquet`, for a cause that is found and fixed, and
  the evidence record tables and label selections of v3 and of v3 with parkinsonism, for a cause that is not found.
- Three sources had moved since they were first fetched. Two are now pinned to an archived copy that carries the
  recorded hash or content. The third is a live service whose change touches four identifiers and no table.
- Two defects in the builds made a table depend on Python's hash seed. One is fixed here. The other is worked around
  by copying the committed release, because fixing it would change the pinned row order.
- The node descriptors and the cell-class weights are rebuilt, with every recorded count, and the descriptor table is
  not the registered file: its SHA-256 is `0ba1f817029f32e0` against the registered `df38d78c78ffe6d4` (last section).
- On this container the confirmatory message-passing configuration trains at 9.4 s a step (11.4 minutes an epoch) and
  the linear-response one at 4.9 s (6.0 minutes); message passing with 6 or 9 layers is killed for memory at batch 16.

## Library versions

The tables of `data/releases/v0.4` were written by pandas 2.3.3 and pyarrow 25.0.1 (their parquet metadata says so).
A new container installs pandas 3 and a later pyarrow, and a parquet file written by another pyarrow has another hash
whatever its content. With pandas 2.3.3 and pyarrow 25.0.1 installed, the neuronal graph's `nodes.parquet` came out at
the recorded hash, `48ebf531`. Install those two before a rebuild that is to be compared by hash.

## Sources

| source | recorded | fetched on 10 October | result |
| --- | --- | --- | --- |
| Human-GEM | 2.0.1, model date 2026-03-26, no hash | the `main` branch held 2.1.1, dated 2026-10-07 | **moved**; pinned to the tag `v2.0.1` |
| HGNC complete set | 16,963,116 bytes, sha256 `2b4224ea` | the rolling URL served 16,973,159 bytes | **moved**; the monthly archive copy of 2026-10-02 has the recorded hash |
| RxNav (OnSIDES bridge) | bridge of 5 October in `data/releases/v0.4` | 4 of 1,866 ingredients had lost their UNII codes | **moved**; no other field of the bridge differs |
| HPO | release 2026-09-01, no hash | from the release tag `v2026-09-01` | no hash to check; pinned to the tag in place of `latest` |
| OmniPath | 126,124, 64,515 and 6,553 rows | 126,124, 64,515 and 6,553 rows | equal |
| GTEx v10 median TPM | 8,846,936 bytes | 8,846,936 bytes | equal |
| Human Protein Atlas, two files | sha256 `108fb699`, `a287c1ab` | the same | equal |
| OnSIDES v3.1.1 archive | 84,862,297 bytes; 6,928,666 mentions, 41,119 labels, 1,866 ingredients | the same | equal |
| ESM-2 weights and contact regression | sha256 `7f21e80e`, `16641e05` | the same | equal |
| UniProt reviewed proteome | release 2026_03, sha256 `35f4b89f` | the same | equal |
| GO annotations and ontology | sha256 `db472faf`, `b08d45b2` | the same | equal |
| HPO `hp-base.owl` | sha256 `42c7e775` | the same | equal |
| ChEBI | sha256 `72a9574f` | the same | equal |
| Reactome | release 97, 15 pathways, 12,086,097 bytes | release 97, 12,086,097 bytes | equal |
| UniProt plasma binders | sha256 `eab65502` | the same | equal |
| ChEMBL | ChEMBL_37, 7,561 mechanisms, 1,177 of 1,430 SIDER drugs mapped | the same | equal |
| Fraction-unbound database | sha256 `9fe90e80` | the same | equal |
| FDA label sentences (openFDA) | `docs/label_plasma_binders.md` | 154 drugs fetched | the document regenerates with no difference |

Human-GEM is the one that would have gone unnoticed. The README fetched the `main` branch, and a build from `main` on
10 October gave 12,748 reactions and 8,374 metabolites against the 12,877 and 8,460 of the release, with no error,
because every layer file is optional in the build. `scripts/fetch_raw_sources.sh` fetches the tag.

Seven inputs had a host in `docs/data_sources.md` and no URL anywhere in the repository: the two HPO annotation files
the evidence assembler reads when present (`phenotype.hpoa`, `genes_to_disease.txt`), the GTEx object, the Orphadata
product, the OnSIDES asset, the ESM-2 weights and the adult human brain atlas dissections. The fetch script now holds
them. Two inputs had no script at all and are written down for the first time:

- `data/raw/uniprot/uniprot_human_manganese_cofactor.tsv.gz`, which the manganese variant reads. A UniProt query for
  reviewed human entries whose cofactor annotation names ChEBI 29035 returns 281 entries on release 2026_03, and the
  variant reads them as 93 proteins requiring manganese alone and 188 accepting it among other metals, the two counts
  the earlier build recorded.
- `data/raw/onsides/v3.1.1/parquet/`, the OnSIDES tables as parquet. `scripts/convert_onsides_to_parquet.py` makes
  them. The conversion has to keep the literal string "NA" in `label_section`, which is OnSIDES' value for a non-US
  label: a reader that takes "NA" for a missing value drops every EU, UK and JP statement. That the conversion is the
  one the earlier build used is shown by the OnSIDES report table below, which matches its recorded hash.

## Tables

| table | recorded | rebuilt | result |
| --- | --- | --- | --- |
| `graph_full` | release v0.4 | same rows; 16,056 `catalyzed_by` rows in another order | content equal; the release copy is used |
| `graph_full_manganese` | 93 and 188 proteins | 93 and 188; 9 nodes and 99 edges added | equal |
| `graph_full_neuronal` nodes | 36,865; sha256 `48ebf531` | 36,865; `48ebf531` | **hash equal** |
| `graph_full_neuronal` edges | 266,966; sha256 `78cf6c07` | 266,966; `b078e173` | count equal, hash not (below) |
| `graph_full_neuronal_split` | 49,574 nodes, 279,757 edges, 12,709 protein nodes, 22 shared, CALCA the one gene with several | the same | equal; no hash was recorded |
| `graph_full_neuronal_split_binders` | 279,784 edges; 27 `binds` edges, sign 0, 11 binders, 19 cargo | the same | equal; the generated part of `docs/plasma_binder_graph.md` regenerates |
| OnSIDES reports, v3 | sha256 `177557ed28a85c12` | `177557ed28a85c12` | **hash equal** |
| evidence reports, v3 | sha256 `35992a4155bb4429` | `35992a4155bb4429` | **hash equal** |
| evidence records, v3 | 5,604 rows (4,090 gene, 1,514 drug), 154 drugs, 22 symptoms, 1,066 clusters; `d4e81f7ca1f1b087` | the same counts; `ae73de729b4c6403` | counts equal, hash not (below) |
| label selection `better_v2` on v3 | 5,521 rows, 4,744 positive, 2,515 kept, 777 masked negatives; `2aebe4f7e677adbc` | the same counts; `a90d427696abfc13` | counts equal, hash not |
| evidence records, v3 with parkinsonism | `17955be91f06be8c` | `ce7391cc4b76c654` | `docs/parkinsonism_symptom.md` regenerates with these two hash rows as its only difference |
| label selection on v3 with parkinsonism | `8d61694e300f02a3` | `cc15a045d75ddb3d` | as above |

New hashes of this container, for the tables that had none: `graph_full_neuronal_split` nodes `cd6ad3e7f0f3974d`, edges
`cb70bc7890112946`, `gene_to_protein.parquet` `9cf02ccc84953b60`; `graph_full_neuronal_split_binders` nodes
`623321fec4c0b6b2`, edges `64d479b56934a6a6`. The split build gave the same three hashes under three hash seeds.

## Two builds depended on Python's hash seed

**The neuronal variant, fixed.** Two builds of the same inputs under `PYTHONHASHSEED=0` and `PYTHONHASHSEED=1` gave
two `edges.parquet` files with the same rows and 381 of them in another position: 311 `changes_redox_pool`, 53
`changes_ion_pool` and 17 `redox_capacity`. Both loops iterated over a set of strings
(`graph/redox_pools.py`, `set(consumed) | set(produced)`; `graph/reactome_import.py`, the ion set of
`ions_moved_inward`). They are sorted now, and three builds under three seeds give `b078e173`. The recorded `78cf6c07`
was one seed's order and cannot be reproduced except by chance. The rows are the same set either way.

Row order matters downstream in two places: the degree-preserving rewiring of the H2 control swaps edges by position,
so another order is another rewired graph for the same seed, and a sum over a node's incoming edges is taken in row
order, which moves the last digits of a float.

**The base graph, not fixed.** `build_physiology_graph.py` writes a reaction's `catalyzed_by` edges in the order
cobra's `reaction.genes` yields them, and that is a frozenset. A rebuild has the release's rows with 16,056 of them
moved. Sorting would make the build reproducible and would also give a third order that matches neither the release nor
any earlier run, so the rebuild copies `data/releases/v0.4/graph_full` and the builder is left alone. If the base graph
is ever rebuilt on purpose, the sort belongs in that change.

## The evidence record tables: the cause is not found

The report tables match their recorded hashes, so the inputs of the assembly are the earlier build's inputs byte for
byte. The record tables and the label selections reproduce every recorded count and not the recorded hash. What was
tried:

- The assembly is deterministic here: the same hash under two hash seeds and with one or two threads.
- The fitted column is not the whole cause. `reliability_posterior` comes from a scikit-learn logistic regression and
  could differ in its last digits between two installs. But the label selection does not read it: a record table with
  every posterior value perturbed gave the same selection file, `a90d427696abfc13`. So the earlier selection, whose
  hash differs, was built from records that differ from these in something the selection does read (a frequency, a
  grade or the row order).
- `docs/parkinsonism_symptom.md` compares the two tables column by column, and it regenerates with the two hash rows
  as its only difference, so no reported number moves.

Settling it needs the earlier files, which are on the disk of the earlier session and nowhere else. Until then the
statement that holds is narrower than "reproduced": the same reports, the same counts, another file.

This matters for one thing. `configs/lockbox_v2.json` pins the evidence table and the label selection by file hash, and
`read_lockbox` refuses a table with another hash. A lockbox drawn on v3 will pin files, so those files have to travel
with the repository as a data release. Rebuilding them in the next container will not give the pinned bytes.

## What the earlier session's disk still holds

Everything under `runs/` (the pilots, the module analyses, the job scripts the runbook describes in prose) and the
earlier `data/processed`, with the stored protein descriptors whose column signs every later descriptor step copies.
If that session can still be opened, a data release cut from its disk would settle the open hash question above and
save the descriptor rebuild below.

## Node descriptors and cell-class weights

Rebuilt on 10 October after the embeddings finished. The commands are the `descriptors` stage of
`scripts/rebuild_data_layer.sh`.

| step | recorded | rebuilt | result |
| --- | --- | --- | --- |
| ESM-2 embeddings | 20,431 reviewed proteins | 103 batches, 20,431 proteins; 2 hours 55 minutes on two cores | count equal |
| protein descriptors | 1,880 targets, 19,628 proteins in the fit, rank 64, coverage 12,460 of 12,627 | the same | the report regenerates with no difference from `docs/protein_descriptor_report.md`, every held-out R squared included |
| complex descriptors | 1,681 entities, 1,527 with a vector; median correlation with a single member's protein descriptor 0.818 | 1,527 with a vector; 0.816 | counts equal; the one fitted figure the report prints differs in the third decimal |
| node descriptors, merged neuronal graph | 84 columns | 84 columns | equal |
| brain atlas dissections | four files, SHA-256 prefixes in `docs/data_sources.md` | the four prefixes match | equal |
| dopaminergic class | 872 nuclei of cluster 395 | 872 (581, 192, 62 and 37 in the four dissections) | equal |
| brain expression descriptors | 9,962 gene nodes without an Ensembl id, 9,783 resolved by symbol, 12,626 of 12,810 gene nodes and 7,752 of 7,759 reactions with expression | the same | equal |
| expression tables | the script refuses to write unless the recomputed reaction rows equal the stored ones | largest difference 0.0 in both tables | equal |
| split descriptor table | 138 columns; SHA-256 `df38d78c78ffe6d4` | 49,574 rows, 138 columns; `0ba1f817029f32e0` | **shape equal, hash not** |
| split cell-class weights | none recorded | 49,574 rows, 12 classes; `84976a5e15a9867a` | no hash to compare |
| drug entry variant | new | 49,728 rows in both tables, a zero row per drug node in the descriptors and a row of ones in the weights | new |

**The descriptor table is not the registered file.** The preregistration names
`full_neuronal_split_descriptors_brain_expression.parquet` by its SHA-256. The rebuilt table has the registered shape
and every recorded count, and other bytes. The 64 protein columns are a fit to embeddings computed on another machine,
so their last digits differ, as the complex report's 0.816 against 0.818 shows, and the sign of each direction is not
fixed by the fit. Whether the rebuilt directions agree in sign with the registered ones cannot be checked without the
registered table, which is on the earlier session's disk. A model does not care about a column's sign, since the
first layer can absorb it, so a run on the rebuilt table is a run of the registered configuration on equivalent
inputs and not on the registered file. A confirmatory run needs one of two things: the registered table itself, or
an amendment that pins the table it will read.

**What a new container costs now.** About three hours for the embeddings, 1.24 GB for the brain atlas, 45 minutes for
the OnSIDES identifier bridge and a few minutes for each other step. A data release that carries the processed tables
would remove all of it and would settle which file a pin refers to.

## What training costs on this container

`run_main_model.py --timing-batches 6` on the drug entry variant with the rebuilt tables, the noisy-OR head and the
confirmatory fitting arguments, on 2 cores with about 6 GB usable. It runs six training steps and exits: no split
directory, no validation, no score.

| configuration | seconds a step | minutes an epoch (69 steps) |
| --- | --- | --- |
| message passing, 3 layers | 9.4 | 11.4 |
| message passing, 3 layers, mechanism also before the first layer | 9.7 | 11.7 |
| message passing, 6 layers | killed for memory at 6.1 GB | |
| message passing, 9 layers | killed for memory at 6.1 GB | |
| linear response, 8 steps | 4.9 | 6.0 |

No lockbox was passed, so the step count is for 1,089 training perturbations of the 1,568; with the held-out
perturbations left out an epoch is shorter. A deeper message-passing variant needs gradients through its last rounds
only, or a smaller batch, to run here at all.

## The rebuild of 15 October 2026

A second new container (2 cores, 7.8 GB, Python 3.13, pandas 2.3.3 and pyarrow 25.0.1 pinned), the same scripts, with
the BRENDA layer (decision 9.5), lithium (9.7a) and the chloride charge guard (090f001) now in the code. The graphs
stage took about 1 hour 45 minutes, the OnSIDES identifier bridge most of it. What it found:

- **Every raw file with a recorded hash matched it**, and the OmniPath, GTEx, HGNC and OnSIDES files matched their
  recorded sizes or row counts. **OmniPath had moved once more**: the service now rejects the field `n_references`
  ("Unknown values for argument `fields`") and serves the rejection as a 282-byte body with a success status, which
  `fetch_raw_sources.sh` recorded as fetched. The field is left out of both queries (no reader uses the column) and the
  downloads then hold the recorded 126,124 and 64,515 rows. A fetched file smaller than a few hundred bytes is worth a
  look before anything is built on it; the script does not check for that.
- **The neuronal variant failed on first run**: `build_neuronal_graph_variant.py` handed `add_brenda_enzyme_regulation`
  the pre-split table, whose gene nodes carry no `uniprot_entry` column (the split writes it, on protein nodes), and
  the lookup raised. The 4,134-edge count of decision 9.5 had been measured on the split graph through
  `experiments/map_brenda_regulation_to_graph.py`. Fixed by resolving an accession through UniProt's accession ->
  primary gene name map before the split (commit c78f4df); the pre-split run then gives the same counts, 4,134 edges of
  4,143 rows (1,552 `inhibits`, 482 `activates`, 2,100 `cofactor_of`), 9 already present, none unmatched, 501
  metabolites and 1,361 enzymes, with `accession_resolution` recorded in `neuronal_variant_summary.json`.
- **The v3 tables reproduce the 10 October rebuild byte for byte**: evidence records v3 `ae73de729b4c6403`, v3 with
  parkinsonism `ce7391cc4b76c654`, label selections `a90d427696abfc13` and `cc15a045d75ddb3d`, the same four hashes
  the table above records for 10 October. So the assembly is deterministic across containers with the two libraries
  pinned, and the earlier session's hashes (`d4e81f7c`, `2aebe4f7`, `17955be9`, `8d61694e`) remain the only ones not
  reproduced. v3 holds 5,604 rows (4,090 gene, 1,514 drug) over 154 drugs and 22 symptoms, as recorded.
- **The v4 table and its label selections are new since 10 October**: 6,683 rows (4,289 gene, 2,394 drug) over 222
  drugs and 24 symptoms; `better_v2_full_v4` `1d0cde3b1292217c` and `better_v2_full_v4_placebo_negative`
  `3f4decacd783ab08`, 6,536 rows each.
- **Graph counts moved by the layers added since 10 October, not by anything unexplained**: `graph_full_neuronal`
  36,865 nodes as recorded and 271,103 edges, which is the 4,134 BRENDA edges plus three from the commits of 12 to 14
  October (84cc176, e66ebc6, b387b33) over the recorded 266,966; the split 49,574 nodes and 283,894 edges; the drug
  entry variants 49,728 nodes (v3) and 49,796 (v4). The base graph is the release copy, 33,964 nodes and 255,367 edges,
  the manifest's counts.
- **The chloride charge-sum fix showed in the rebuilt graph**: GABA_A and the glycine receptor each carry
  `changes_membrane_potential` at -1 and NKCC1 and KCC2 carry none, so the two tests of
  `tests/test_chloride_charge_sum.py` that pinned the defect are inverted as they asked. The chloride pool is still
  not fed by any MAM02144 reaction.
- `ijson`, which `experiments/extract_brenda_enzyme_regulation.py` imports and the regex audit test imports from it,
  was in no extra, so test collection stopped until it was added to `dev`. With it, 810 tests pass and 8 skip (the
  monogenic slice directories and the GtoPdb release, neither of which this rebuild makes).

The descriptors stage was started after the graphs stage, as the registered job `rebuild_descriptors`
(`runs/jobs/`, `scripts/resume_jobs.sh --status`).

## The rebuild of 16 October 2026

A third new container (2 cores, Python 3.13, pandas 2.3.3 and pyarrow 25.0.1 pinned), on a repository that had gained
the three absence sources, the two audits and the soft priors. The container was replaced once mid-run, which is why
the chain's log holds four `stage graphs started` lines. What it found:

- **The base graph was the release copy, and the copy had kept five approved changes out of every run** (decision
  9.53, commit 31f9422). The physiology audit reported `stoichiometric_coefficient` absent from
  `graph_full_neuronal_split_binders_drugs_v4`, which is item 20 inert exactly as decision 8.6 warned; the cause was
  this document's own rule, that the rebuild copies `data/releases/v0.4/graph_full` to keep the release's row order.
  A fresh build with the current builder has the same 33,964 nodes and differs by the approved changes alone: the
  15,853 mirror edges of reversible reactions gone (8,540 `product_of`, 7,313 `substrate_of`), the 33 GRK and arrestin
  edges corrected from `activates` +1 to `inhibits` -1, 282 receptor-to-G-alpha OmniPath edges dropped by the coupling
  filter, `is_currency` changed on 41 nodes, and the coefficient column present. 255,367 edges become **239,232**.
  `build_physiology_graph.py` now sorts a reaction's catalysing genes by id, so the row-order defect this document
  recorded on 10 October is fixed rather than avoided, and the rebuild builds the base graph.
- **The evidence tables do not depend on the graph's edges, measured rather than assumed.** Built on the new base
  graph, every evidence hash is the one the copied graph gave: v3 records `ae73de729b4c6403`, v3 reports
  `35992a4155bb4429`, v3 selection `a90d427696abfc13`, v3 parkinsonism `ce7391cc4b76c654` and `cc15a045d75ddb3d`, v4
  records `e0206dbe181747e8`, v4 selection `1d0cde3b1292217c`. The assembly reads the node table, not the edges.
- **The v3 tables still reproduce the 10 October rebuild byte for byte**, as they did on 15 October, so the assembly
  stays deterministic across three containers.
- **The OnSIDES v3 report table moved** (`177557ed28a85c12` to `c64294a9807bc3de`) while the 1,578 of its rows that
  reach the assembled report table are identical: the bridge was refetched against ChEMBL_37, and the difference is
  among the 5,853 rows of drugs that do not qualify. One bridge lookup failed after five attempts (indacaterol, not a
  study drug) and is recorded under `errors`.
- **Rebuilt graph counts and edge hashes** (nodes, edges, sha256 prefix of `edges.parquet`): `graph_full` 33,964 /
  239,232 / `26a3216ae3fa6fc5`; `graph_full_neuronal` 36,865 / 254,977 / `ba7ccdf4185abb13`;
  `graph_full_neuronal_split` 49,574 / 267,768 / `ae0f3acaa51c7370`;
  `graph_full_neuronal_split_binders_drugs_v4` 49,796 / 268,954 / `55937989531bd83f`; the enzyme variant 49,796 /
  268,977 / `eac0079a6d831bec`. The slice tables, which the slice stage copies from the release and rebuilds the
  variants of: `graph` 24,185 / 94,786, `graph_neuronal` 28,118 / 109,892, `graph_split` 27,022 / 97,622. **Every
  graph hash differs from any earlier run**, because the base graph is built rather than copied; a rewiring control
  drawn on a copied graph is not comparable to one drawn on these.
- **Item 20 is live**: 6,652 of 58,054 metabolic edges of the confirmatory graph carry a coefficient other than 1.
- **The three absence sources built**: trial arms 3,565 reports (2,792 above placebo, 773 absences) over 121 drugs;
  FAERS 2,369 (2,252 signals, 117 absences) over 208 drugs; IMPC release 24.0 22,346 (1,255 calls, 21,091 measured
  absences) over 5,361 mouse genes with a one-to-one human orthologue in the graph.
- **FAERS died once on a transient HTTP 500** from openFDA during the background counts; a probe a minute later
  answered 200. Both that fetch and the trial-arm fetch now retry a 5xx with backoff, as they already did a 429.
- **GtoPdb was on disk and invisible**: `scripts/fetch_raw_sources.sh` wrote `data/raw/gtopdb` and the five readers
  look in `data/raw/gtopdb_2026`, so its test kept skipping. The fetch now writes the expected directory and adds
  `ligand_id_mapping.csv`, which two readers need and no step fetched.
- **The suite has no skips left**: 972 pass. `data/processed/label_review/drug_names.csv` has a script
  (`experiments/label_review/build_drug_names.py`, 222 drugs, 203 with RxNorm names, 219 with a PubChem title), the
  slice stage builds the slice tables, and GtoPdb is where its readers look.

The descriptors stage was running when this entry was written; the ESM protein embeddings are the long pole on two
cores (103 batches a shard, about four minutes a batch). Nothing in this entry waits on them.

## Addition, 17 October 2026: what training costs on the v5 graph

`run_main_model.py --timing-batches 4` on `graph_full_neuronal_split_binders_drugs_v5` with the v5 tables
(`evidence_full_v5`, `better_v2_full_v5`), the v5 node descriptors and cell-class weights, the registered v4 model
flags, fold 0 and batch 16, on two CPU threads with 7 GB of memory (1,702 training perturbations, 107 steps an epoch):

| configuration | seconds a training step | seconds a prediction batch | minutes an epoch (estimate) |
| --- | --- | --- | --- |
| linear response, registered settings, no edge priors | 33.9 | 3.6 | 61.5 |
| the same with edge priors (hard gates, curated edges with human evidence taken as known) | 31.5 to 34.4 | 25.6 (steady) | 63.0 to 68.4 |
| message passing, registered settings (fixed point, at most 60 rounds), with or without edge priors | killed, no Python error | | |

Reading the numbers. The registered linear-response model computes each perturbation's limiting-step bottleneck once
(`LinearResponseEncoder.cached_class_bottleneck`) and keeps it, so these first steps carry that cost: about 22 s of a
batch, the gap between a prediction batch whose bottleneck is cached (3.6 s) and one whose cache was emptied (25.6 s).
With hard gates the cache is emptied whenever the read-out changes, which is why the gated prediction batches cost
25.6 s, why the binary pass costs about a training epoch per binary epoch, and why one closure's exact evidence costs
about 46 minutes (107 forward batches after a rebuild). Memory: each cached bottleneck is a [nodes, classes] float32
array, 49,797 x 12 x 4 bytes = 2.4 MB, so the 1,702 training perturbations alone would hold about 4.1 GB, and the
validation perturbations more, against the 7 GB this container has before the model's own memory; a full run of the
registered linear-response model on v5 may not fit here. The message-passing runs were killed with no Python error, which on this container has
been the memory limit (the table above for 6 and 9 layers).

## Addition, 17 October 2026, later: the cost after the drug-bottleneck fix

The table of the previous addition was measured before commit 600abc7, which added a drug's 1,062 mechanism edges to
the limiting-step bottleneck (decision 9.66). Repeated after it and after the currency fix of 4642a07 (decision 9.67),
with the same flags, on the same container and with no other job running, the registered linear-response model without
edge priors takes 28.5 s a training step (first step 28.9 s), 3.1 s a prediction batch with its bottleneck cached (first
batch 3.4 s) and an estimated 51.7 minutes an epoch. The fix did not raise the cost. The two runs were not made under
the same load, so the difference from the 33.9 s recorded above is not read as a speed-up.

## The rebuild of 12 November 2026

Started at the owner's request ("Yes") on the code and configs of commit `452cadb0`, as job `rebuild_v5_november_12`
(`runs/rebuild/rebuild_v5_november_12.sh`, whose header carries the same reasoning). It does **not** build amendment
item 37: both calls to `experiments/build_neuronal_graph_variant.py` keep `--membrane-potential
computed_from_the_pools`, the value then registered (`pores_and_clamped_pools` since 13 December 2026).

Why it was needed. Every graph directory on the disk was from 4 and 5 November 2026 while the fine-stage configs were
from 8 and 9 November, and the step rule of `scripts/rebuild_data_layer.sh` skips an output that exists, so the stale
directories had to be deleted rather than waited out. `experiments/check_rebuild_inputs.py` did not catch this and
could not: it compares file modification times, and a fresh clone stamps every tracked file with the checkout time, so
a config committed on 9 November looks older than a table built on the 5th.

What was rebuilt, and why (each checked against commit `1e98f5db`, the one the 5 November build ran on):

- `graph_full_neuronal` and every variant below it, because the substring fix of 9 November 2026 in
  `graph/oxidative_regulation.py` ("nitrite" matching inside "peroxynitrite") removes 8 spurious nitrite edges;
- every v5 table, because of the fine-stage configs of decisions 9.117, 9.121 and 9.124 (`admitted_atc_prefixes.csv`,
  `atc_code_supplements.csv`, `perturbation_identity_overrides.csv`, `excluded_drug_perturbations.csv`,
  `curated_drug_targets.csv`, `psychiatric_drug_additions_v4_draft.csv`, `rejected_sider_indications.csv`,
  `curated_label_events.csv`, `impc_symptom_crosswalk_fine.csv`, `trial_outcome_scale_crosswalk.csv` and
  `docs/symptom_crosswalk_fine.csv`);
- `faers_v5` in particular, because `experiments/fetch_faers_disproportionality.py` gained the background supplement
  that queries a reaction term the cached background lacks, which is what the tardive dyskinesia terms needed.

What was kept rather than rebuilt, and on what evidence:

- `graph_full` and `graph_full_manganese`. The only changes to the code they run are `graph/reactome_import.py` and
  `graph/membrane_potential.py`, and both are inert for the registered build: `driving_force_edge_weights()` returns
  the same six entries as at `1e98f5db`, value for value (checked by running both versions side by side), and the new
  `if not weight: continue` skip is unreachable because none of those six weights is zero.
- The v3 and v4 evidence tables, their label selections and their absence sources. Every new argument of
  `assemble_evidence_table.py` and `build_onsides_reports.py` defaults to `None`, which those docstrings record as
  building "as every table before 8 November 2026 was built", and `docs/symptom_crosswalk.csv` did not change.
- `node_descriptors/protein_descriptors*.parquet` and `complex_descriptors.parquet`, which are keyed on UniProt
  entries and Reactome entities rather than on a graph, and whose code changed by addition only. Keeping them keeps
  the ESM-2 embeddings, the three hours of the descriptors stage.

Ordering. The brenda stage runs **first**, against the split graph of 5 November, and not after the graphs stage as
the script's own comment orders it. `experiments/map_brenda_regulation_to_graph.py` reads `nodes.parquet` alone
(`uniprot_entry` and the metabolite nodes) and the peroxynitrite fix changes edges only, so the table it derives is
the same from either split graph; running it first means the graphs stage builds the neuronal graph on a current table
whether or not the table moved. Then the deletion, then the graphs, descriptors and fine stages, each with its own
marker under `runs/rebuild/november_12/` so a relaunch after the container is reclaimed resumes where it stopped.

The brenda stage finished at 21:02 UTC and reported "the derived BRENDA table is unchanged; the neuronal graph
already describes it and nothing below it needs rebuilding", so `configs/brenda_metabolite_enzyme_regulation.csv` did
not move and no committed table needed a commit of its own. That is the answer the ordering above predicted.

Two corrections made while the graphs stage ran, both to the deletion list rather than to the running script:

- `graph_full_neuronal_binders` was not on the list. It did not need to be:
  `experiments/build_plasma_binder_variant.py` takes both graph directories in one run, creates each output directory
  with `exist_ok=True` and writes its files unconditionally, so the step the deleted `graph_full_neuronal_split_binders`
  triggers rewrites `graph_full_neuronal_binders` as well. It was rebuilt at 21:03 UTC and holds no stale file.
- `brain_expression/gene_expression_for_descriptors.parquet` and `class_expression_for_weights.parquet` were not on the
  list and did need to be. `experiments/write_expression_tables.py` reads
  `full_neuronal_descriptors_brain_expression.parquet` and `full_neuronal_cell_class_weights.parquet`, which the list
  deletes, but its own two outputs are its step's marker, so the step would have been skipped and the tables left
  describing the 5 November descriptors. They were deleted at 21:05 UTC, before the descriptors stage reached them.
  `brain_expression/dopaminergic_siletti_cluster395.parquet` is kept: it is built from the Siletti atlas files alone.

**The result (12 November 2026).** The job finished at 21:42 UTC with every stage marker and no failure marker. A
read-only check of what the rebuild was meant to change (a script in that session's scratchpad,
`verify_rebuild_2026-11-12.py`), on the graphs and tables it wrote:

| what | 5 November build | this build |
| --- | --- | --- |
| nitrite (`MAM02588`) oxidant edges in `graph_full_neuronal` | 8, spurious | 0 |
| peroxynitrite (`MAM02714`) oxidant edges | 8 | 8 |
| `graph_full_neuronal_split_binders_drugs_v5`, nodes / edges | 49,834 / 275,006 | 49,864 / 275,194 |
| FAERS v5 rows on `tardive_dyskinesia` | 0 | 29 |
| `evidence_full_v5`: rows, perturbations, drugs | not recounted | 9,819, 2,802, 260 |
| trial outcome measures on a crosswalked scale; mean comparisons | 6,997; 924 | 7,100; 927 |

FAERS's background, which the fine-level reader supplements, holds TARDIVE DYSKINESIA (28,241 reports) and
EXTRAPYRAMIDAL DISORDER (24,860) of 21,054,159; the per-reaction totals live in `data/raw/faers/_background.json`, and
`faers_summary.json` records only the total. The trial-outcome increase is the AIMS row added to
`configs/trial_outcome_scale_crosswalk.csv`; the relief, worsening and no-effect counts (231, 74, 12) did not move.
Of the 9.117 and 9.121 wiring, every perturbation of `configs/atc_code_supplements.csv` (15) and
`configs/curated_drug_targets.csv` (11) and all three identity splits reach the table, and both exclusions stay out.

**One gap: tianeptine's hand-curated label rows do not reach the table.** `configs/curated_label_events.csv` holds rows
for seven drugs and six arrive. The assembler seeds a curated label row on the drug's curated `mechanism` targets
only, and drops a row whose drug has none, as it drops a SIDER drug with no mapped target; tianeptine's one target
row, OPRM1 in `configs/psychiatric_drug_additions_v4_draft.csv`, has role `other` ("DrugCentral:PDSP, measured, no
action named"), which `docs/psychiatric_drug_additions.md` records. So its 21 rows, from the ANSM and AEMPS labels,
are curated and unused until it has a mechanism target, which is curation and so the owner's and a Fable pass's.

**The commit the build carries.** The last step's generated page is stamped `d606255e`, not `452cadb0`, because two
commits landed while the job ran. Every Python line that differs between them is in a docstring, a comment or a test,
and the one config that differs (`configs/study_sheet_diagrams.json`) is read by no build step, so the outputs are
those `452cadb0` builds.

## Addition, 27 November 2026: the raw fetch of 23 November 2026, and a Human Protein Atlas release the build cannot read

What `data/raw/` on this container holds after the raw fetch of 23 November 2026, measured read-only on 27 November
2026. No rebuild has run on it.

**The job.** `scripts/fetch_raw_sources.sh` ran as the job `fetch_raw_sources` on 23 November 2026, launched at 15:40
UTC and relaunched at 16:04 and 16:14; its third pass exited with status 1 at 16:17:24 UTC
(`runs/jobs/fetch_raw_sources.failed.2026-11-23`), on the ChEMBL rat-behaviour manifest. The report
`data/raw/fetch_raw_sources_report.tsv` and the done marker `runs/jobs/fetch_raw_sources.done` are dated 24 November
2026, 18:49 UTC, after a retry of that manifest outside the job: the report's row for it reads `fetched (retried
2026-11-24)`, a status the script does not write. The report holds 75 rows: 66 `present`, 8 `DRIFT` and that one. The
two Human Protein Atlas files were downloaded at 15:42 UTC on 23 November.

**The eight DRIFT rows** (measured SHA-256 against the one the script passes):

| file | measured | recorded | the script's comment |
| --- | --- | --- | --- |
| `hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip` | `a6cd5e14` | `108fb699` | not marked rolling |
| `hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip` | `b24e46d4` | `a287c1ab` | not marked rolling |
| `gene2phenotype/G2P_all_panels.csv` | `46de5a15` | `6c93384d` | made on the fly, reports DRIFT |
| `chembl_37/src1src7.txt.gz` | `c70ab011` | `7974d208` | rolling |
| `mgi/MGI_PhenoGenoMP.rpt` | `a2fbfc8f` | `952b04f1` | rolling |
| `mgi/MGI_PhenotypicAllele.rpt` | `6f5c632c` | `ef322cdf` | rolling |
| `zfin/phenotype_fish.txt` | `c82e5e75` | `a71bfd55` | rolling |
| `zfin/fish_components_fish.txt` | `0072e255` | `962f9ef4` | rolling |

**The Human Protein Atlas files are a new release, and the build cannot read the cluster-type file.** The zip
members are dated 10 November 2026 (`rna_brain_region_hpa.tsv`) and 25 October 2026
(`rna_single_nuclei_cluster_type.tsv`).

- The region file holds 221,782 rows over 20,162 genes, with columns TPM, pTPM and nTPM, in 11 brain regions: amygdala,
  basal ganglia, cerebellum, cerebral cortex, hippocampal formation, hypothalamus, medulla oblongata, midbrain, pons,
  spinal cord and thalamus. `docs/data_sources.md` records 13 regions for the file of hash `108fb699`. `hpa_region_table`
  (`mechanistic_pathway_learning/graph/brain_expression_descriptors.py`) reads any set of regions, so the descriptors
  would be built with 11 region columns in place of 13.
- The cluster-type file holds 939,840 rows over 19,580 genes in 48 cluster types, written in lower case (`astrocytes`,
  `dopaminergic`, `medium spiny neurons (msn)` and 45 more). `CELL_CLASS_OF_CLUSTER_TYPE` in the same module has 34
  keys, the cluster types of the earlier release; none of the 48 is one of them, and one (`bergmann glia`) matches
  only when case is ignored. `hpa_cell_class_table` raises `ValueError: cluster types with no cell class: [...]`.
  `load_cell_class_expression` (`mechanistic_pathway_learning/graph/build_physiology_graph.py`) calls it whenever the
  file exists, from the base-graph step of `scripts/rebuild_data_layer.sh`, which every stage runs first. So a rebuild
  on this disk stops at its base graph, and it does so whichever stage is asked for.

**Inputs absent from this disk**, and why: the two Open Targets files, whose fetch lines entered the script in
`51ed9d1` (24 November 2026, 01:50 UTC), after the job's passes; GEO GSE100472, the pineal input the owner downloads
by hand (the script's comment says why it cannot be fetched); the Fenckova et al. 2019 supplement and the Negatome 2.0
pair files, which the script names as placed by hand.

**OmniPath**, a live service checked by its counts: `omnipath_interactions.tsv`, `collectri_interactions.tsv` and
`small_molecule_protein.tsv` hold 126,125, 64,516 and 6,554 rows, one more each than the 126,124, 64,515 and 6,553 of
10 October 2026 (table above); the two evidences files hold 126,125 and 64,516 interactions, the counts the script's
comment records for their first download on 17 October 2026.

## Addition, 27 November 2026, later: the pinned inputs fetched for the skipped tests

What was added to `data/raw/` on this container on 27 November 2026, between 22:17 and 22:29 UTC, at `1e77cfa`, and
what the suite gave afterwards. `scripts/fetch_raw_sources.sh` and `scripts/rebuild_data_layer.sh` were not run, so
`data/raw/fetch_raw_sources_report.tsv` still reads as on 24 November 2026 and holds no row for the files below; this
section is their record. No rebuild has run, no tracked file changed, and no download was deleted (36 GB free before and
after).

**Fetched, each checked against its pin.**

| file under `data/raw/` | address | bytes | SHA-256 | pin |
| --- | --- | --- | --- | --- |
| `opentargets_curation/adverse_effects.tsv` | `https://raw.githubusercontent.com/opentargets/curation/1ddf04e7c998bf599746777a3c022b97e1c6888f/target_safety/adverse_effects.tsv` | 668,163 | `4dc79e2ede729feed3e913ee6a901a72ace55165ef903601bd45a8a09f821615` | equals the hash `scripts/fetch_raw_sources.sh` passes |
| `opentargets_curation/secondary_pharmacology.json` | `https://raw.githubusercontent.com/opentargets/curation/1ddf04e7c998bf599746777a3c022b97e1c6888f/target_safety/secondary_pharmacology.json` | 83,542 | `4a6dcf6b9d12b9d25c854b55cdf83c0cf25723c23002c74cf745ae76ece01844` | equals the hash `scripts/fetch_raw_sources.sh` passes |
| `plasma_protein_binding/fraction_unbound_database.xlsx` | `https://ndownloader.figshare.com/files/44611381` (figshare article 25243138, by `experiments/fetch_fraction_unbound_database.py`) | 48,117 | `9fe90e80100483caae3b6fe8de6e58e1c3a5253eaf4e895782b8a92b03e1f420` | md5 `e1458c9b73dcf2174e36429df2c41e66` equals the one figshare publishes; bytes and SHA-256 equal `docs/data_sources.md` (fetched 2026-10-09) |

The two Open Targets files were fetched with curl from the addresses at lines 220-222 of `scripts/fetch_raw_sources.sh`,
with the flags of its `fetch()`, to the destinations it names.

**Converted locally.** `scripts/convert_onsides_to_parquet.py` wrote `onsides/v3.1.1/parquet/` from
`onsides/v3.1.1/onsides-v3.1.1.zip` (84,862,297 bytes, SHA-256
`7739c73336786c92e73ca383af92d3f2814caf5e94206e08475b86d5a5ec22b9`, fetched 23 November 2026): `product_adverse_effect`
6,928,666 rows, `product_label` 41,119, `product_to_rxnorm` 64,310, `vocab_rxnorm_ingredient_to_product` 8,598,
`vocab_rxnorm_ingredient` 1,866, `vocab_rxnorm_product` 10,469, `vocab_meddra_adverse_effect` 6,423 and
`high_confidence` 342.

**The ChEMBL cache, `chembl/`.** `experiments/fetch_chembl_drug_targets.py` ran four times, from 22:18 to 22:28 UTC,
against `https://www.ebi.ac.uk/chembl/api/data` and UniChem's `https://www.ebi.ac.uk/unichem/api/v1/compounds`.
`chembl_release.json` reads `ChEMBL_37`, release date 2026-05-01, after each pass, so the cache was kept. The last
three passes printed the same line, "mechanisms 7561; SIDER drugs mapped 1177/1430; targets 389; release ChEMBL_37".
The files: `mechanisms.json` 5,815,975 bytes, `369ff0ee07e62742b2c02e4cafeacb6ebceeac60832d90210c98e7a6c5bb09c0`;
`unichem_pubchem_to_chembl.json` 37,058, `8dc0a57d884442cb126378ef07a4497e8a1329fdf805af4b8cf692ab03bf61d4`;
`molecule_parents.json` 62,497, `fdac76efb929e8f12f7d0c606984acfe5ed49fdd583e633908ce5fe9399cb98c`;
`pubchem_to_chembl_with_parents.json` 37,544, `91fcadcfe78ceb89490156cf74140c233f6c6de515942788e33d088c82a1c5b1`;
`targets.json` 81,214, `191eee51959be580639dc44b6047c83aa82cfbd91cd89a7f6ac0eed1e14a2b04`; `chembl_release.json`
212, `29dc1fb09487a8d2962253a4d0d92c4ded0aa0d831effab42445d0c3483d4740`. No hash is recorded for these files, so the
release is the only pin checked. UniChem's mappings are as served on 27 November 2026. The marker `chembl/.complete`,
which `scripts/rebuild_data_layer.sh` writes after its own four passes and reads to skip them, was written by the pass
and then removed, so a rebuild on this disk still runs the four passes and takes UniChem's mappings on its own day.

**Not fetched.**

- ChEBI release 257. `experiments/read_public_page.py` read `https://ftp.ebi.ac.uk/pub/databases/chebi/archive/` at
  22:28:48 UTC (3,460 bytes, SHA-256 `5abf252b4e23c96eb4c7a96e76193b31c168a7271578f5d613f0e52ce58b05cd`): it lists
  `rel245/` to `rel256/`, the last dated 2026-11-04 15:48, and no `rel257/`. So no archive address for release 257
  exists, and the file of SHA-256 `0c2b406d8abc3e96217e3f798963422c7319ba0762dcad5d39591e6ac81a649e` that
  `docs/data_sources.md` records is not on this disk. The current `ontology/chebi_core.obo.gz` is listed at 2026-11-05
  18:33 (`https://ftp.ebi.ac.uk/pub/databases/chebi/ontology/`, read at 22:29:12 UTC, SHA-256
  `59b5b618611fa73061af1ad7172ff5824525a9f1772c99b359d78c81f6614ae2`) and was not fetched.
- The UniProt proteome, GO, Reactome, the organelle channel annotations and the OnSIDES identifier bridge
  (`experiments/fetch_node_descriptor_sources.py`, `fetch_reactome_pathways.py`,
  `fetch_organelle_channel_annotations.py`, `fetch_onsides_identifier_bridge.py`), which fetch the release a provider
  serves on the day. They are left for the held rebuild to fetch at its own time, as this pass's brief set it, citing
  decisions 9.111 and 9.151. The SFARI and ChEMBL rat-behaviour data were not touched either.

**The suite.** `set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider -rs` at `1e77cfa`: 2174 passed,
27 skipped, 0 failed, in 214 s. The run earlier on 27 November 2026 at `cdd1a49`, before these fetches, gave 2078
passed and 35 skipped. The eight tests that ran now and were skipped then are the ChEMBL-cache tests, and all eight
passed:

- `tests/test_chembl_parent_corrections.py::test_every_correction_points_at_a_mechanism_parent_of_the_pinned_release`
- `tests/test_drug_target_additions.py::test_on_the_pinned_cache_cocaine_carries_its_sodium_channel_family_and_the_three_transporters`
- `tests/test_drug_target_additions.py::test_on_the_pinned_cache_no_addition_names_a_target_its_drug_has_a_chembl_mechanism_row_for`
- `tests/test_drug_target_exclusions.py::test_on_the_pinned_cache_acamprosate_keeps_its_nmda_row_and_loses_the_gaba_a_complex`
- `tests/test_drug_target_exclusions.py::test_on_the_pinned_cache_levodopa_loses_drd3_and_is_seeded_on_the_l_dopa_compound`
- `tests/test_drug_target_exclusions.py::test_on_the_pinned_cache_scn7a_sits_in_one_target_only`
- `tests/test_endogenous_drug_merge.py::test_on_the_pinned_cache_the_committed_listing_moves_melatonin_s_agonism_and_nothing_else`
- `tests/test_endogenous_drug_merge.py::test_on_the_pinned_cache_levodopa_stays_the_plain_graph_compound_of_daeff3b6`

The 27 that still skip: five ChEBI guards (`tests/test_chebi_charge_guard.py`, three, and
`tests/test_human_gem_identifier_guards.py`, two), two that need the OnSIDES identifier bridge
(`tests/test_chembl_parent_corrections.py` and `tests/test_curated_drug_wiring.py`), one each for the UniProt dump
(`tests/test_brenda_regulation_mapping.py`) and the organelle channel annotations
(`tests/test_organelle_channel_annotations.py`), and 18 that need built graphs or processed tables
(`tests/test_chloride_charge_sum.py`, `test_currency_tagging.py`, `test_drug_name_resolution.py`,
`test_endogenous_drug_merge.py`, `test_one_hop_degree_strata.py` and `test_reactome_import.py`). No test depends on the
Open Targets files, the OnSIDES parquet tables or the fraction-unbound database by itself; they are inputs of the
rebuild.

Added 14 December 2026: amendment item 43 of `docs/preregistration.md` pins the table the confirmatory configuration
reads, the v5 table of 146 columns (SHA-256 `a00eab5cc8e68a6a`), with its cell-class weights and the expression tables
of the rewired control, so the 138-column file this record compares the rebuild against (`df38d78c78ffe6d4`, under
"The descriptor table is not the registered file") is no longer the registered one.
