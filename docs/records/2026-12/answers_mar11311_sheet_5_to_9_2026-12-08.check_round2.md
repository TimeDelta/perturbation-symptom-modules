# Verification round 2 of `A_mar11311.md` (sheet Nos. 5 to 9)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`, the model this pass's system prompt states). Progress log:
`A_mar11311.verify_round2.progress.md`. Measuring script: `A_verify2_tools/measure.py`. Nothing was edited outside
this folder; nothing was committed.

**Verdict: fix.** One blocking point, a statement of current state that is no longer true and an owner quotation the
file does not have. The five recommendations hold, and every round 1 finding was resolved correctly.

Graph: every measurement below was repeated on the scratch build of 6 December 2026 (session scratch
`pores37a/build/`, Human-GEM v2.0.1 and Reactome release 98, `graph_full` and `graph_full_neuronal_pores`). It is
not the v5 graph and not a v2.1.1 graph.

## Blocking

**B1. `origin/main` has moved and row 9.151 now records the owner's answers; the file says it does not.** The file
says (lines 12-13) the owner's words are "not yet in any row; `origin/main` is at `df43906c`", (line 31) that the
worktree is at `df43906c`, and (lines 22-25, 243-245) that the reading of "Yes, option (i)" is "the session's, shown
to the owner under the pushing rule". Read by this check: `origin/main` is at `cb96c447`; the worktree
`land-partD-1208` is at `a317d31f`. Commit `e3eec057` (17:16:13 UTC, 8 December 2026, "Record the owner's answers to
Nos. 1 to 4 of the 8 December question sheet", a minute before the corrected file was finished) added to row 9.151 of
`docs/open_decisions.md`:

- "**MAR11311 takes no genes, as in v2.0.1** (... option (i), sheet No. 3: the owner, "accept suggestions", then,
  asked whether that is option (i), "Yes, option (i)")", "on the reading the owner confirmed (sheet No. 4,
  "confirm")", and "Q-B, the reaction's direction, falls away, and the rebuild does not stop on MAR11311."
- An owner quotation the file does not have, on exactly these five questions: the rebuild waits "not for those on
  MAR11311's remaining questions (Nos. 5 to 9) (the owner, asked: "Yes, as you read it")".
- "5-36 ask Fable" and "Back to me first".

The sheet is also filed on `main` now, as `docs/records/2026-12/owner_question_sheet_2026-12-08.md`.

What to restate, none of it changing a recommendation:

1. The head: the answers to Nos. 1 to 4 are recorded in row 9.151 on `origin/main` at `cb96c447` (commit
   `e3eec057`); quote the row for them, and add "Yes, as you read it" with what the row says it answers.
2. Lines 22-25 and No. 6 reason 4: the reading is now recorded in the row, not only the session's in the brief. The
   words "the rebuild does not stop on MAR11311" remain the row's and the record's, not the owner's.
3. No. 6, parts 2 and 5: say that by the row the rebuild does not wait for the ruling on Nos. 5 to 9, so keep or
   remove is open without holding the rebuild.
4. The row section, `ruling` cell (line 70): "4 confirm" is now in row 9.151, which the held branch's cell names.
5. The two "at `df43906c`" statements that still hold at `cb96c447` (no MAR11311 row and no emptied rule in
   `configs/human_gem_corrections.csv`; the store-step words "one node based on the two sources" not in
   `docs/open_decisions.md`, 0 hits) should carry the new hash. Code cited is unchanged between the two commits
   (only `experiments/generate_docs_index.py` and `CLAUDE.md` changed outside docs and configs).

## Minor

1. **Bibliography drafts.** `A_mar11311.bib` is unchanged from before round 1. Both notes still list two licence
   routes where the answers file lists four, and `jilka1977effect` still says "Second, independent source ... that a
   protein-free phospholipid bilayer barely passes calcium", which the corrected text narrowed to the qualitative
   statement. The file says the session should narrow it on filing; better corrected in the draft.
2. **The ScienceDirect refusal has no saved record.** The 403 is in the fix round's log only (logged 17:16:46 UTC;
   the answers file says 17:15); `A_mar11311_fix1_pages/` holds the two `linkinghub.elsevier.com` pages and nothing
   for the refused address. The address requested is in the log (`.../pii/S0014483596901864`).
3. **No. 8, Golgi quotation.** The record has "One merged reaction node per shared step" (capital O, line 33); the
   file quotes it in lower case.
4. **No. 5, TRPV5 and TRPV6.** "a gene node with regulatory edges only": on the scratch build they carry
   `activates`, `inhibits` and `binds` edges (TRPV6 also `regulates_transcription_of`); no catalysis edge, which is
   the point. "No catalysis edge" is the exact wording.

## Round 1 findings, each checked

| Round 1 finding | Resolved? | Checked against |
| --- | --- | --- |
| B1, owner's words in No. 6 reason 4 | Yes: now the record's words and the session's reading, "not the owner's" | record line 448; and see B1 above for what has since been recorded |
| B2, held branch carries the row | Yes | `humangem-v211-ready` still `68ef14da` (16:41:22 UTC), line 55, ruling cell as quoted, empty corrected value; `humangem-v211-adjudicated` `ac43b9ba`, none; test line 343 `"MAR11311": (mar11311_pinned, "")` |
| Minor 1, TRPV5 and TRPV6 | Yes, in Nos. 5 and 8 | scratch graph; record lines 209 and 446 |
| Minor 2, "the two sources agree" | Yes: removed; the number is Zeng's alone; membrane potential added | abstracts re-read (below); arithmetic recomputed: 8.92e-19 mol per cm2 per second, 5.4 ions a second, 1.72e-13 A per cm2; RT/F 26.73 mV, u 4.86, factor 4.90, 4.37e-18, 26 ions a second |
| Minor 3, the encoder and the normalisation | Yes | `linear_response_encoder.py` 1227-1260; `configs/registered_rules.json`, `normalisation` `forward_cone`, "counting only the edges whose source the seed can reach, per seed" |
| Minor 4, counts | Yes | re-measured: 21 by any edge, 14 inward and `RCT_418309` outward; consumers MAR00119, MAR07629 to MAR07632, MAR09580, MAR10371; producers MAR01529 and MAR11311 |
| Minor 5, licence routes | Yes: four routes, still unverified, addresses given | Crossref pages (Elsevier BV, `tdm` entries); the two saved redirect pages (`tdm-reservation` "1"); see minor 2 |
| Minor 6, the five gene-rule rows | Yes | the table on `origin/main` |
| Minor 7, item 37a (iv) | Yes | `docs/preregistration.md` line 2864 |
| Minor 8, No. 5 part 5 | Yes: now a question for the owner | the brief; row 9.151 does not say "confirm" answers No. 5 |
| Minor 9, comment and summary key | Yes | `build_neuronal_graph_variant.py` 383; `reactome_import.py` 936; `report_build_exclusions.py` 811 |

## What else was checked and holds

- **Questions.** Nos. 5 to 9 are quoted exactly from the sheet (lines 113-196) with its options; all five are
  answered. The sheet's note on No. 7 and the record's sentence on Q-B (line 480) are as quoted.
- **Sources re-opened.** According to PubMed, read again through the connector: Zeng, Borchman and Paterson 1997
  ([doi](https://doi.org/10.1006/exer.1996.0186)) has the permeability sentence and the "4 fold" sentence; Jilka and
  Martonosi 1977 ([doi](https://doi.org/10.1016/0005-2736(77)90208-5)) has the "several orders of magnitude"
  sentence and no coefficient; Catterall 2011 ([doi](https://doi.org/10.1101/cshperspect.a003947)) has the three
  subfamily sentences. The copyright tool gives "not_available" for the first two and "Copyright © 2011 Cold Spring
  Harbor Laboratory Press; all rights reserved" for the third. Both bibliography drafts match PubMed field for field.
- **UniProt and GitHub saved pages.** The alpha-1 sentence is on CACNA1A, 1B, 1D, 1E and 1F and on no other of the
  15; ORAI1's two sentences, the three tissue phrases and the Rhea direction on three ORAI files are there; the CC BY
  4.0 footer is on 15 of 15. Pull request 1033's two quotations and issue 1001's are in the saved pages named.
- **Human-GEM v2.1.1** (read-only clone): MAR11311's name, bounds of -1000 and 1000, the 15-id rule and seven
  references.
- **Code.** Every line cited is as quoted at the worktree's present head, the leakage adversary's lines 79-81
  included.
- **Physiology and delegation.** No. 5 and No. 8 choose the physiological form on MAR11311's own case. No. 6 is a
  choice between two statements of the graph, says so, gives the case for removal and the condition that flips it,
  and leaves the choice to the owner. Nos. 7 and 9 are moot under "Yes, option (i)". Nothing is recorded as a ruling.
- **Wording.** The avoided word is in none of the answers file, the bibliography drafts or the logs.
- No page carried text addressed to an AI assistant. This check met no refusal and no check on the visitor, and
  made no request outside the PubMed connector. Nothing of the owner's went into a request.
