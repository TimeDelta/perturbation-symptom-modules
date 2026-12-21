# W18 and W19 rechecked on the released v5 graph (21 December 2026)

Decision 9.88, item (3). The ruling of 15 December 2026 on the eight uncertain BRENDA activator rows left W18 and W19
with the owner, because the check made that day found the reading differed from what the draft had proposed and the
check had been taken on `data/releases/v0.4/graph_full`, the only graph on that session's disk. A measurement carries
the graph it was taken on (CLAUDE.md), so the check was owed again on the v5 graph. This record is that repetition.

The owner ruled on 21 December 2026, "W18,19 accepted": neither row is written.

## What was measured, and on what

`data/releases/v0.5/graph` (`graph_full_neuronal_split_binders`, 49,392 nodes and 273,126 edges), the v5 rebuild of
14 December 2026, released on 15 December 2026 at commit `8027483`. The release manifest's own note names the build
date. Read with pandas from `edges.parquet` and `nodes.parquet` on 21 December 2026.

| what the row would need | v0.4, 15 December 2026 | v0.5 (v5), 21 December 2026 |
| --- | --- | --- |
| MAR04503, 5,10-methenyltetrahydrofolate 5-hydrolase (decyclizing), compartment | cytosolic | cytosolic |
| MAR04503 `reversible` | `True` | `True` |
| MAR04503 subsystem | folate metabolism | `Folate metabolism` |
| metabolite node for 2',5'-ADP | none | none |
| metabolite node for 5'-ADP | none; 5'-ADP maps to ADP | none; 5'-ADP maps to ADP |
| ADP node reached instead | MAM01285, `is_currency = True` | `MAM01285c`, `is_currency = True` |

The v5 numbers reproduce the v0.4 reading in every line, so the conclusion carries over unchanged.

## Why neither row is written

Two reasons, either of which is enough.

1. **The reaction is reversible and the negative table cannot say which direction an absence is about.** The negative
   table's key is a metabolite and an accession, so a row against MAR04503 would assert an absence over a reaction the
   graph holds as one node in both directions. MTHFD1 carries five reactions in the v5 graph, four of them reversible,
   so the key does not name the reaction either.
2. **Neither compound can reach a live edge.** 2',5'-ADP has no metabolite node at all. 5'-ADP maps to ADP
   (`MAM01285c`), a currency metabolite, and `graph/cofactor_edges.py` records that currency metabolites already stop
   the response from passing on.

So none of the eight uncertain activator rows changes anything in the graph.

## What this record does not settle

Item (c) of decision 9.88, the rebuilds, is still owed by a session. The BRENDA table is regenerated next on the
Human-GEM v2.1.1 graph alone, under the owner's answer of 6 December 2026, and the four absences that sit beside an
edge are counted again at that regeneration.

## Provenance

Measured in this session on Opus 5 (`claude-opus-5`) from the committed release tables, on `8773bd1f`. Nothing was
built and no table was changed by the ruling or by this record. The earlier check of 15 December 2026 is recorded in
decision 9.88 itself and its grounds in `docs/drafts/bio_decision_recommendations_batch2_2026-12-14.md`, section 2.
