# Check of the registration side of the item 37a Nax recording (draft.md), 8 December 2026

Run on Fable (Fable 5.2, `claude-fable-5-2`). Read-only in the worktree `land-partD-1208` (branch `file-queue-1208`,
head `cb96c447`). Progress log: `verify_registration.progress.md` beside this file. No commit message or trailer is
written here.

## 1. Verdict

The draft does not say the node is built and does not choose between options (c) and (b) in so many words; it ends
"Not built.", its anchor is unique, and its place (after the second amendment of 7 December, before part (vi)) is
right. Two things should be settled before it goes in, and several smaller wordings lean toward option (c) or are
inexact. Nothing in `configs/registered_rules.json` is touched.

## 2. Exact texts the draft rests on

`docs/preregistration.md`, lines 2899 to 2909 (worktree): "**Amended 7 December 2026, a second time: Nax's conductance
is sourced before it takes a class** (the owner, 7 December 2026: "option d. physiology first not continuity", asked
which pore class the node of Nax that part (v)'s split of SCN7A out of `MAR_SODIUM_LEAK` makes should take: NALCN's
class as a flagged stand-in, a sodium-only pore, no conductance edge until Nax is sourced or a source first). [...] A
Fable pass reads Noland et al. 2022 (PMC8931054) and a second source for Nax's permeability and for whether it
conducts at resting extracellular sodium; the node's class, or its having no conductance edge, follows from what they
show, is recorded here with both sources and is built directly, without coming back to the owner first (the owner, 7
December 2026, asked whether the class the pass supports is built directly or brought back to them: "built"). NALCN's
class kept for continuity, "so that its weight stays as it was" (the reason a held build gave on 4 December 2026), is
not used. Not built."

`docs/open_decisions.md` holds neither quotation (0 matches for "physiology first not continuity"; no row names Nax,
SCN7A, MAR_NAX_SODIUM or "37a (v)"). The owner's words on Nax are in the preregistration alone.

The check (`nax_scn7a_pore_class_2026-12-08.check.md`, lines 57 to 59): "answer 7 lets the build take the finding
directly, but 7.3 is an open question whose answer changes what is built ((c) or (b)). The record says so; the session
should not read "built" as closing 7.3." The recheck, 3.8: "the session should put 7.3 to the owner before the wording
goes into the preregistration." The sheet on `main` repeats that under No. 69 ("What waits on it" and "Note for this
sheet").

## 3. Findings

### 3.1 (blocking) The sheet on `main` tells the owner the amendment wording waits on No. 69; the draft goes in before it

Sheet No. 69, "What waits on it": "What is built for MAR_NAX_SODIUM, (c) or (b) [...] and the section 10 amendment
wording for item 37a (v) going into the preregistration", and "Note for this sheet: The recheck asks that this go to
the owner before the item 37a (v) amendment wording goes into the preregistration." The draft is not section 10's
wording and leaves the choice open, so an interim recording can be defended (the 7 December text owes "is recorded
here with both sources"). But it is a reading the drafter's list does not name: that an interim recording may go in
ahead of the answer the sheet says it waits for. Fix: name this to the owner when the text is shown (the reading-of-
the-owner rule already holds the commit until then), and give the sheet a dated addition under No. 69 saying an
interim recording that leaves (c) or (b) open was made, so the sheet and the preregistration do not contradict each
other.

### 3.2 (blocking) The registered text would carry two claims and a bracket from a copy whose reading is an open owner question

"that the evoked current reverses near the sodium equilibrium potential, and that the paper measures no Nax current
at baseline" and "(and the rat reversal potential held as above)" rest on the author-site PDF alone, read after three
refusals, licence not verified on a licence sentence; whether it may be read is sheet No. 70, not answered. The draft
says so, but the preregistration is the registered text, and nothing in the recording needs these clauses (the draft
itself: "the choice below does not rest on it"; the record, section 3: the choice "does not change either way").
Fix: leave the two clauses and the bracket out until No. 70 is answered, keeping the abstract's two quotations and the
sentence that the full text is held only from the author's posting and is put to the owner; or show the owner the
clauses as a separate reading. The second support for "sodium-only" then reads "Matsumoto et al.'s sequence" alone.

### 3.3 (minor) Indicative wording that leans toward option (c)

- "the node of Nax keeps its own population and takes no conductance edge and no weight, flagged as ..." is in the
  indicative in a registered text; a reader of item 37a can take it as the registered outcome. Use "would keep ... and
  would take".
- "This stands on the threshold ..." reads as a standing outcome; "That reading rests on ..." says the same without it.
- "If an edge is ever built for Nax" presupposes that none is built now; under option (b) one is. "If an edge is built
  for Nax, under option (b) or later" is neutral.
- The heading "the one choice that waits on the owner": sheet Nos. 70, 175, 176 and 204 to 207 also come from the Nax
  record and wait on the owner (the sheet counts eight Nax questions); "the one choice about what is built" is exact.

### 3.4 (minor) "The build gives its other gated pores a conductance edge" is inexact

Conductance edges exist only under the `pores_and_clamped_pools` build of item 37, which is coded and carried by no
graph (`membrane_potential.py`, lines 74 to 77: "no graph carries item 37 yet"; lines 308 to 309: "the registered
computed_from_the_pools build does not change"). The registered current build gives no pore a conductance edge. Fix:
"Item 37 as registered and coded (the `pores_and_clamped_pools` build, decisions 9.112 and 9.129; part (iv), "One
weight per pore population") gives ...". The same sentence can then say what the draft leaves unsaid: option (c) is
an exception to part (iv)'s "One weight per pore population" and part (vii)'s "One counted unit per population",
foreseen by the 7 December text's "or its having no conductance edge".

### 3.5 (minor) "Matsumoto et al. report no Nax signal in that nucleus" passes over the legend the recheck's 3.2 is about

Their main text says "We did not detect any Nax signals in the MnPO in the rat or mouse brain (S4 Fig)"; the S4 legend,
in the original article's saved XML and reprinted by the Correction, reads "Neither rat nor mouse MnPO was negative
for Nax (A)", which the record reads as a slip (section 2; recheck 3.2). The clause rests on the passage 3.2 corrects.
Fix: "Matsumoto et al.'s text reports no Nax signal in that nucleus (their S4 legend is worded the other way; the
record, section 2)".

### 3.6 (minor) "Amended" without an owner's ruling departs from the file's form

Every bold "Amended" heading in the file (lines 1793, 2494, 2887, 2899, 3681) carries the owner's words with the
question asked. This text carries no new ruling. "Added 8 December 2026" has precedent for an addition without one
(line 1531). Since the text also changes what the 7 December amendment said happens next ("built directly, without
coming back to the owner first" becomes "waits on that answer"), that change is the session's reading and is the
part the owner must confirm; with "Added" and the owner's confirmation quoted once given, the form is met.

### 3.7 (minor) The comment edit in `membrane_potential.py` trips four registry entries, not one

`configs/study_sheet_diagrams.json` fingerprints the whole file (sha256 of its bytes). It is a depicted file of
diagrams `236f9823-56fb` ("What the graph holds, as decided"), `7d950678-d77c` ("Membrane potential, as built"),
`88631e83-33d4` ("Membrane potential, as decided") and of passage `mtp7zsmsxgy.37074` ("membrane potential terms").
The drafter's "one re-stamp covers both" is wrong: all four go stale and each is checked and re-stamped. None shows
Nax (section 5). If the comment is left for the build's commit instead, only `88631e83-33d4` goes stale now (item
37a's text), and the staleness of the comment is recorded in the commit, as the code rule allows.

### 3.8 (minor) No decision row holds the open choice

`docs/open_decisions.md` is "every decision, open or closed"; the choice between (c) and (b) blocks a build and is
recorded only in a sheet under `docs/records/`, which `docs/status.md` does not list. The 7 December amendment took no
row either, so there is precedent for none; the session should decide and say which, and a row or an addition to
9.132 (which "holds, in one place, what this registration leaves owed") would be the place. A new id is taken by the
CLAUDE.md command.

### 3.9 (minor) The session's note of the unrecorded answers says nothing of Part D waits on the owner

`questions1207/owner_answers_1208.md`, "Still open": "Nothing of Part C or Part D waits on the owner now except what
the Fable passes bring back: 27 (P1), GNB5 into ADCY5 (P4), 9.107 (c) (P7), the Golgi pair (P6), the 9.76 tier [...],
pitavastatin (34, the BBB pass)." Sheet question 28 (Nax) was Part D and its pass (P3) brought back section 7.3; the
list omits it. These are the session's words, not the owner's. Nothing in the file's quoted answers bears on Nax,
SCN7A, pores or No. 69, and the sheet's answers section covers Nos. 1 to 4 and 5 to 36 only ("Nos. 37 to 210 are not
answered yet, except as section 5 states"; section 5 has no Nax line). So No. 69 is unanswered, as the draft says.

## 4. What holds

- Anchor: `stays as it was" (the reason a held build gave on 4 December 2026), is not used. Not built.` occurs once
  (line 2909), directly before "(vi)". The insertion stays inside item 37a (`ITEM_END` is `^(?:Amendment, |To fill
  in:)`), so only `item:37a` changes.
- Layout: 40 lines, none over 118 columns, no line opens a markdown block, the banned word is absent.
- "Not built." closes it; nothing says the node, a class or an edge is built. `MAR_NAX_SODIUM` is in no code in the
  worktree (grep of `experiments/`, `mechanistic_pathway_learning/`, `tests/`).
- `configs/registered_rules.json`: 0 matches for Nax, SCN7A, NALCN, the sodium leak or 37a; `Amends:` trailers name
  rule ids of that file and none is touched. `configs/decision_status.json`: two "37a" strings, both inside hashes.
- No code, config or living document cites a line of `docs/preregistration.md` beyond 2909, so the shift of 40 lines
  breaks no citation.
- The draft's source clauses agree with the record's sections 1 to 4 as corrected (cells, laboratories, 160 and 190
  mM, the threshold, "speculate" rendered "suggest", three refusals as "the journal and two other hosts").

## 5. Study-sheet registry entries

| Entry | Trips on | What it shows of Nax |
|---|---|---|
| diagram `88631e83-33d4`, "Membrane potential, as decided (9.112, 9.113)" | item 37a's text (always); `membrane_potential.py` if the comment is edited | nothing by name; the line "Pore populations (item 37a): one node and one unit per co-assembled population, from a curated same-pore table" stays true while No. 69 is open, and under option (c) Nax would be a population without a unit (a change for the turn that records the ruling) |
| diagram `7d950678-d77c`, "Membrane potential, as built" | `membrane_potential.py` only | nothing (pool edges, a K+ channel example) |
| diagram `236f9823-56fb`, "What the graph holds, as decided" | `membrane_potential.py` only (it also lists `experiments/build_neuronal_graph_variant.py`, which the build will change) | nothing by name (viewed `04_graph_as_decided.png`): the dashed edge "decided (9.112): pore reactions → membrane potential, the conductance term" is general; its items are 37i to 37o, not 37a |
| passage `mtp7zsmsxgy.37074`, "membrane potential terms" | `membrane_potential.py` only | `docs/study_sheet.md` has no mention of Nax, SCN7A, NALCN or a sodium leak |

`docs/study_sheet.md` has no checklist line on Nax or the question sheet, so the rule on lines waiting on the owner is
not engaged.

## 6. Other texts: this recording against the build

Changed or owed by this recording, beyond the drafter's list:

- `docs/records/2026-12/owner_question_sheet_2026-12-08.md`, No. 69 ("What waits on it", "Note for this sheet"): a
  dated addition that an interim recording was made (finding 3.1). No. 70: if the PDF-only clauses stay in the
  registered text, a dated addition that they are there.
- `configs/study_sheet_diagrams.json`: the three further entries of finding 3.7, if the comment is edited now.
- `questions1207/owner_answers_1208.md` (scratch, the session's): the "Still open" list omits Nax (finding 3.9).
- `docs/open_decisions.md`: a row or an addition to 9.132 for the open choice, if the session so decides (3.8).

Confirmed as the drafter has them (no change): `docs/membrane_potential_constants.md` line 603; item 37i (lines 3183
to 3187); `docs/item37_rulings_draft_2026-11-13.md` lines 348 to 349 and 789 to 790 (dated draft);
`docs/records/2026-11/item37a_pass_check_2026-11-28.md` rows 44 and 273 ("Noland 2022 not read": a record, history);
`docs/README.md` line 180 and `configs/documentation_registry.json` line 2232 (the record's description);
`docs/research_summary.md`, `docs/exploration_queue.md`, `docs/study_sheet.md`, `docs/status.md`,
`docs/registered_core.md` (0 matches). Generated pages are regenerated after the commit.

The build's alone (not this recording): the record's section 9 items 1 to 7 on the held branch, and on `main`
`experiments/build_neuronal_graph_variant.py` line 278 ("NALCN and the atypical SCN7A are a leak") and line 323
(`MAR_SODIUM_LEAK` with catalysts NALCN and SCN7A), `membrane_potential.py` lines 451 to 453, the constants page's
line 603, diagram `88631e83-33d4`'s "one unit per ... population" line if option (c) is ruled, and the pore list's
row 50.

## 7. Corrections owed to the filed record (recheck 3.1 to 3.8, none applied)

The drafter's list is complete for 3.1 to 3.8 and I confirm each against the recheck. Where the recording rests on a
corrected passage: 3.2 (finding 3.5 above; not followed by the draft), 3.3 (followed, subject to finding 3.2), 3.4
(followed), 3.7 (followed: the draft says only that no standing current is isolated), 3.8 (followed: no "Built
directly"). 3.1 bears on how No. 69 is put to the owner: the sheet's own No. 69 context repeats "open already at the
147 mM baseline" and notes the rewording was not applied. 3.5 and 3.6 do not touch the draft. One addition: section
13's short answer 4 states option (c) flatly, as section 10 does, and takes the same supersession note as 3.8.
