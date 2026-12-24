# Four decisions ruled on 24 December 2026: 9.14, 9.51, 9.166 and 9.7a

The owner asked on 24 December 2026 at 19:49 UTC for "open decisions that would be easy to resolve". The rows
below were found by reading the 55 rows that `configs/decision_status.json` classes `session`, which the
recommendation pass of 24 December did not cover: that pass worked the 57 rows classed `owner`, and a row classed
`session` never enters that list even when its own text says a question went to the owner and was not answered.

This record carries the measurements and the grounds. Each row carries its ruling and names this record.

## The rulings, in the owner's own words

| row | asked at | the owner's words |
|---|---|---|
| 9.14 | 20:04 UTC | **"Keep holding it"** |
| 9.51 | 22:51 UTC | **"It's owed on v5"** |
| 9.166 | 22:57 UTC | **"The fuller passage"** |
| 9.7a | 22:59 UTC | **"Record only"** |

## 1. Decision 9.14: the orphan layer, recounted, and the hold kept

Row 9.14 owed "the orphan layer re-counted on that graph, then the owner's ruling on paring it". The recount was
taken here on 24 December 2026 on the released `data/releases/v0.5/graph_full`, with a stdlib parquet reader
(nothing was installed), and it is this session's own measurement, not checked by another.

| quantity | the row's figure (15 October rebuild) | v0.5 release |
|---|---|---|
| proteins whose only incoming relation is `encodes` | 3,447 | **2,988** |
| `catalyzed_by` edges they emit | 11,314 | **8,385** |
| distinct reactions those edges reach | 4,886 | **3,849** |

Two further counts, taken the same way and new here:

- **1,523** of those 3,849 reactions keep no other catalyst, so paring the layer would leave them with none. The
  other 2,326 keep at least one. The graph holds 13,686 reaction nodes, 8,103 of which have a catalyst at all.
- **No protein node has no incoming edge**: the layer is defined by its only incoming relation being `encodes`,
  not by being unreachable.

**On the method.** Row 9.14's part (a) splits 3,157 `catalyzed_by` sources into 2,839 proteins, 316 complexes and
2 genes. The same split on v0.5 gives 2,873 `protein`, 315 `protein_entity` and 2 `gene`, which is 3,190, so the
counting here matches the row's. The two columns of the table above are not a strict before and after of one
pipeline: v0.4 cannot serve as the baseline, because it has no protein nodes at all and its `catalyzed_by` sources
are 2,848 genes, predating the gene and protein split, and the 15 October rebuild the row measured is not a release
in this repository.

**BRENDA is not behind the fall.** The owner asked whether the new BRENDA version had changed much. It has not.
Counting edges whose `evidence_source` names BRENDA in v0.5's `graph_full` gives **4,121**, against the **4,134**
row 9.14 records for the 15 October rebuild, a difference of 13 across the rebuilds; 9.88 records that the BRENDA
table was regenerated on the Human-GEM v2.1.1 graph on 14 December 2026 (commit `e82e8905`), which agrees. The fall
of 459 proteins therefore belongs to the v5 rebuild as a whole, between releases in which `graph` went from 24,185
nodes and 94,786 edges to 49,392 and 273,126. **Which part of the rebuild closed those 459 has not been traced**,
and nothing here attributes it to BRENDA. A caveat on the 4,121: it counts edges whose evidence string names
BRENDA, so a BRENDA edge carrying some other string would be missed.

**The ruling.** Shown the 1,523, the owner kept the hold: "Keep holding it". Paring was first held on
14 October 2026 ("Let's just wait on dropping the orphans though because you could find more labels from BRENDA"),
and the row's part (b) had already found that BRENDA gives inputs rather than labels, so what the hold protects is
the nodes a download is meant to connect.

## 2. Decision 9.51: the audits are owed on v5

The stored reason for 9.51 recorded that "whether they are owed again on a later build was put to the owner on
5 December 2026 and is not answered". It is now answered: **"It's owed on v5"**.

What was shown to the owner, read here at source:

- `docs/generated/physiology_audit.md` carries its generator's own stamp, "2026-10-17 at commit 4642a07", and names
  `data/processed/graph_full_neuronal_split_binders_drugs_v4` and `evidence_full_v4` as its inputs.
  `docs/generated/technology_audit.md` is stamped 2026-10-16.
- Release v0.5 of 15 December 2026 carries a different graph: 49,392 nodes and 273,126 edges in `graph`, against
  v0.4's 24,185 and 94,786.
- `docs/records/2026-12/v5_slice_physiology_audit_2026-12-14.md` says, under "Not seen", that
  `docs/generated/physiology_audit.md` "is stamped 17 October 2026 on the v4 graph, so no audit page exists for
  v5". That record is a hand read of a 2,138-edge slice of 273,126, under one per cent, and decisions 9.177 and
  9.178 came out of it.

**What the run needs, which is why it is owed and not done.** `experiments/audit_physiology.py` reads
`data/processed/...` and `data/raw/...`: the Human-GEM SBML, IntAct's non-interacting pairs, UniProt, SIDER's
indications and the HPO obo. This repository holds only `data/brenda` and `data/releases`, so the run belongs to a
machine that holds those inputs, not to a thread's container. Without `--skip-balance` it also needs cobra.

## 3. Decision 9.166: the fuller passage

`docs/records/2026-12/decision_9166_recount_check_2026-12-08.md` offered three wordings in its question 1. The
owner took the first: **"The fuller passage"**, the draft of that record's section 6, with the rank correlation as
the support for the sentence.

What the row said before, and why a correction was wanted at all: every figure then in the row was right as worded
under its stated rule, so none was false. What was inexact was the impression. Of the 232 genes with no GTEx row
under their HPA symbol, the row explained 51 as renamed and left the other 181 to be read as disagreements, when
15 are disagreements and 166 have no GTEx row under either key and are undetermined; and the parenthesis "one gene
matching differently" described what is a difference in the unit HPA's genes are counted in, TMSB15B sitting on two
Ensembl ids in HPA's file.

The passage from "GTEx and HPA's regional bulk disagree gene by gene:" to "so the bias is not plainly a common
monotone transform." is replaced by section 6's draft verbatim, and the status cell's clause "the justification's
counts reworded on 8 December 2026 (recounted on Opus) are owed a Fable check before they are relied on" becomes
"the justification's counts checked on Fable on 8 December 2026" with that record's path. Later in the row, "not
even for the 1,283" stands as it is.

**Still open on the row**, and not touched by this ruling: question 2 of the same record, what is done for gene
nodes that GTEx holds under an older symbol. Under 9.166 the encoders' value is GTEx's, so where a node is matched
by symbol and GTEx holds the gene under an older one the feature becomes log1p(0) although GTEx has a value: BLTP2
would read 0 where GTEx's KIAA0100 row says 50.9. Over the whole HPA file 113 Ensembl ids have a GTEx row under the
Ensembl id and none under the HPA symbol, 59 of them at 1 TPM or more. Its three options stand as that record puts
them.

## 4. Decision 9.7a: record only

Row 9.7a was closed on 15 October 2026 with "Unbuilt: the Ki and the exception flag need writing into the drug
table at the rebuild". Read here at source on 24 December 2026:

- The three lithium rows of `configs/psychiatric_drug_additions_v4_draft.csv` (GSK3A, GSK3B, IMPA1) have
  `p_affinity`, `p_affinity_type` and `p_affinity_source` all empty, and still carry the note row 9.7a corrected,
  "no source holds an affinity for lithium at any target".
- **That config has no exception-flag column.** Its columns are perturbation_id, drug, drug_node_id,
  target_node_id, gene, role, action_type, sign, magnitude, p_affinity, p_affinity_type, p_affinity_source,
  target_chembl_id, target_is_graph_node, source, note. A search of `configs/` and `experiments/` for
  `occupancy_exception` finds nothing.
- v0.5's `graph_full/edges.parquet` carries lithium's three edges (IMPA1, GSK3A, GSK3B), all at sign -1.0, weight
  empty, evidence "drug mechanism (ChEMBL or a ruled addition), moved from the perturbation's seeds". Its columns
  are source_id, target_id, relation_type, sign, evidence_source, stoichiometric_coefficient and weight, so the
  released edge table has **no affinity column and no flag column**. This settles the one point the status
  reconciliation of 24 December marked unverified for 9.7a, the edge columns of that file: reading them does not
  change its finding.
- Decision 1.3(c) ruled on 13 October 2026 that occupancy is not required of every drug, and 9.7a itself puts
  lithium with the covalent binders of 1.3(c), where "an equilibrium occupancy is the wrong model for them rather
  than a missing number".

**The ruling.** Offered the three courses (record only; the Ki written into the affinity column as well; a flag
column added to the drug table), the owner ruled **"Record only"**. So the occupancy exception is recorded in the
row, the affinity columns stay empty, and no column is added. The Ki of 1.0 mM at IMPA1 and its four sources
(Gee 1988, Leech 1993, Sherman 1980, Faraci 1993) are already carried in the row's body and in
`docs/references.bib`, so nothing is lost by leaving the table's columns empty.

**The note is corrected either way**, the owner having been told so before he ruled: the three lithium rows' note
asserted what the row disproved, and now records the Ki, its scope and the reason the affinity column is empty.

## What this pass did not do

- Rows 9.117 to 9.130, which the status reconciliation of 24 December could not read because a safety check stopped
  it, were not swept here either.
- Decision **9.133** is struck, and the Fable pass it owed, `clearance_narrowing_dispersion_2026-12-12.md`, found
  that the oral carrier row reverses under the registered dispersion form, wrote four options A to D in its
  section 7 and left six questions in its section 9. A search of the repository for that record's filename finds
  only `configs/documentation_registry.json`, `docs/README.md`, `docs/file_index.md` and the record's own
  companions: **no decision row and no registration item carries those questions**. They were reported to the owner
  on 24 December and are not ruled.
- Rows judged not easy and left: 9.54 (a curation pass), 9.150 (a threshold judgement, with "dominated" undefined
  on the row), 9.132 (a tolerance whose options are written nowhere), 9.159 (two questions now ripe, their rerun
  having run on 2 and 3 December, but research judgements beside 9.158 and 9.160), 9.44(c) and 9.176.
