# Verification round 3 of `A_mar11311.md` (sheet Nos. 5 to 9)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`, the model this pass's system prompt states). Progress log:
`A_mar11311.verify_round3.progress.md`. Nothing was edited outside this folder; nothing was committed.

**Verdict: sound.** Nothing blocking remains. Round 2's blocking finding and its four minor ones were each resolved
correctly, every passage changed since was checked, and the five recommendations hold. Six minor points are below;
none changes a recommendation.

Graph: every measurement was repeated on the scratch build of 6 December 2026 (session scratch `pores37a/build/`,
Human-GEM v2.0.1 and Reactome release 98, `graph_full` and `graph_full_neuronal_pores`). It is not the v5 graph and
not a v2.1.1 graph.

## Blocking

None.

## Minor

1. **The worktree has moved again; `origin/main` has not.** The file says the worktree `land-partD-1208` is "now at
   `a317d31f`". Its head is `256831da`, three local commits past `a317d31f` (`07100428`, `7693803c`, `256831da`,
   18:10 to 18:15 UTC: the Nax recording in item 37a, a study-sheet diagram, the regenerated pages). `origin/main`
   is still `a317d31f` (fetched), so every statement about `origin/main` holds. Of code, the three commits change
   only `mechanistic_pathway_learning/graph/membrane_potential.py`, which the file does not cite;
   `docs/open_decisions.md` and `configs/human_gem_corrections.csv` are unchanged; `docs/preregistration.md` gained
   51 lines below the two lines cited, which are still 1749 and 2864, and item 37a (v)'s TRPV5 and TRPV6 sentence
   (line 2885) is unchanged.
2. **Nos. 5 and 8, "carry all 13 CaV and ORAI genes as catalysts".** Ten are direct `catalyzed_by` edges
   (`MAR_CAV1_CALCIUM` 4, `MAR_CAV3_CALCIUM` 3, `MAR_ORAI_CALCIUM` 3). CACNA1A, CACNA1B and CACNA1E reach
   `RCT_210420` as `member_of` the protein entity `RCTE_210378` ("Voltage Gated Ca2+ Channel"), which is that pore's
   one catalyst. All 13 are on the pores; three of them through the complex.
3. **No. 6, MAR09580 "one gene".** Its rule holds one gene (ENSG00000089060); on the scratch build it has no
   `catalyzed_by` edge (four edges, substrate and product only). The count of consumers is unaffected.
4. **No. 6, the build-log quotation.** "reversible and [has] no gene" is altered from "are reversible and have no
   gene, so they never enter the electrical pass" (`docs/drafts/v5_pore_flux_9112c_2026-12-06.progress.md` line 39,
   quoted in the record at line 245). The bracket marks the change; the file does not name the log.
5. **No. 6, the permeability figure rests on one abstract.** The file says so. No second quantitative source was
   found by any round; the recommendation does not turn on the number, since upstream's own statement and Jilka and
   Martonosi carry the qualitative point.
6. **The brief's "(Recommended)".** The head quotes "Back to me first (Recommended)" from the brief; row 9.151 has
   "Back to me first". Both are quoted as their sources have them.

## Round 2 findings, each checked

| Round 2 finding | Resolved? | Checked against |
| --- | --- | --- |
| B1, `origin/main` moved and row 9.151 records the answers | Yes | `origin/main` at `a317d31f`; the three row quotations in the head are substrings of row 9.151 there, "Yes, as you read it" among them; `df43906c..origin/main` is `e3eec057`, `fa57b29a`, `cb96c447`, `a317d31f`; the sheet is filed as `docs/records/2026-12/owner_question_sheet_2026-12-08.md`. No. 6 parts 2 and 5 and reason 4, the `ruling` cell line and No. 5 part 5 say what the row says; "the rebuild does not stop on MAR11311" is given as the row's and the record's wording, not the owner's |
| Minor 1, bibliography drafts | Yes | `A_mar11311.bib`: four routes in each note, `jilka1977effect` narrowed to the qualitative statement; fields match PubMed (read again) and the saved Europe PMC pages |
| Minor 2, the ScienceDirect refusal had no record | Yes | `A_mar11311_fix2_pages/sciencedirect_S0014483596901864_reader_output.txt`: 18:08:28 UTC, robots file none served, HTTP 403, not read; the round 1 refusal is bounded by 17:14:48 and 17:16:46 UTC |
| Minor 3, Golgi quotation | Yes | the Golgi pair record: "One merged reaction node per shared step", with the merge curated by P2, is "the session's reading of those words" |
| Minor 4, TRPV5 and TRPV6 edges | Yes | re-measured: `GENE:TRPV5` 11 `activates`, 6 `inhibits`, 2 `binds`; `GENE:TRPV6` 14, 9, 6 `regulates_transcription_of`, 2 `binds`; no catalysis edge |

Round 1's findings were checked again where round 2's edits touched them (No. 6 reason 4, the held-branch row, the
`ruling` cell); they stay resolved.

## What else was checked and holds

- **Questions.** Nos. 5 to 9 are quoted exactly from the sheet (lines 113-196) with its options; all five are
  answered.
- **The owner's words.** The six quotations at the head match the brief. No answer rules: No. 5 ends in a question
  for the owner, No. 6 leaves keep or remove to the owner, Nos. 7 and 9 are moot under "Yes, option (i)", No. 8 is
  settled by it. The store-step words are not in `docs/open_decisions.md` on `origin/main` (0 hits).
- **Held branch.** `humangem-v211-ready` at `68ef14da` (16:41:22 UTC), line 55 of its corrections table: the
  15-id pinned value, empty corrected value, the ruling cell and note as quoted; the table test expects
  `"MAR11311": (mar11311_pinned, "")`. `humangem-v211-adjudicated` at `ac43b9ba` has no row. Both are on the remote
  only under `backup/2026-12-08/`. `origin/main` has no MAR11311 row and five `reaction_gene_rule` rows.
- **Code**, at the worktree's present head: `human_gem_corrections.py` 154-155, 577-588, 726, `parse_gene_rule`
  returning `None` for an empty rule, the equal-values refusal; `build_neuronal_graph_variant.py` 383-385;
  `reactome_import.py` 472 and 936; `tests/test_reactome_import.py` 380; `report_build_exclusions.py` 811;
  `linear_response_encoder.py` 35-36, 1227-1237, 1259-1260; `leakage_only_adversary.py` 79-81;
  `configs/registered_rules.json`, `normalisation` `forward_cone`, with the words quoted.
- **Graph.** MAR11311: reaction, empty rule, reversible, two edges, in both builds; both calcium nodes currency,
  `NEURON_MAM01413c` not; producers of `MAM01413c` MAR01529 and MAR11311; seven consumers as listed, with the names
  and reversibility given; 21 by any edge, 14 inward and `RCT_418309` outward; three `voltage_gates` edges and four
  `driving_force` edges over the four pores, none of either on MAR11311; 13,804 reaction nodes and 2,736 gene-less
  transport reactions; MAR08976 "K Transport", reversible, no gene.
- **Sources re-opened.** The 15 UniProt flat files: the alpha-1 sentence on CACNA1A, 1B, 1D, 1E and 1F; ORAI1's two
  sentences; the three tissue phrases; the Rhea direction on the three ORAI files; the CC BY 4.0 footer on 15 of 15.
  Pull request 1033's two quotations and issue 1001's in the saved pages named. The record's and the Golgi record's
  quoted sentences. Human-GEM v2.1.1: name, bounds of -1000 and 1000, the 15-id rule, seven references;
  `origin/develop` (`3c5fe86d`) has lower bound 0.
- **Papers.** According to PubMed, read again through the connector: Zeng, Borchman and Paterson 1997
  ([doi](https://doi.org/10.1006/exer.1996.0186)) has the coefficient and the "4 fold" sentence; Jilka and Martonosi
  1977 ([doi](https://doi.org/10.1016/0005-2736(77)90208-5)) has the "several orders of magnitude" sentence and no
  coefficient; Catterall 2011 ([doi](https://doi.org/10.1101/cshperspect.a003947)) has the three subfamily
  sentences. Copyright tool: "not_available" for the first two, "Copyright © 2011 Cold Spring Harbor Laboratory
  Press; all rights reserved" for the third. The two new papers' licences stay unverified after four routes, each
  listed with what it showed and the address for the owner; the saved Europe PMC, Crossref and redirect pages say
  what the file says.
- **Arithmetic.** 8.92e-19 mol per cm2 per second, 5.4 ions a second, 1.72e-13 A per cm2; with the potential, u
  4.86, factor 4.90, 4.37e-18, 26 ions a second.
- **Physiology.** Nos. 5 and 8 choose the physiological form on MAR11311's own case. No. 6 is a choice between two
  statements of the graph, says so, gives the case for removal and the condition that flips it. No answer is chosen
  for a numerical reason.
- **Wording.** The avoided word is in none of the answers file, the bibliography drafts or the logs.
- No page carried text addressed to an AI assistant. This check made no request outside the PubMed connector, which
  answered a rate limit once and was read on the retry. Nothing of the owner's went into a request.
