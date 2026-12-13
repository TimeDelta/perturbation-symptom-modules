# Check of draft row 9.167 v3 (reading-in, consistency, conventions, clarity), with draft 9.168

Checked 9 December 2026 on Opus, as a check of a record, not research: no literature or web page read. Repository read
only: worktree `record-answers-1208` at `8b0bd2ed` (= origin/main). Drafts read:
`draft_row_9_167_v3.txt` (line 1 the row, lines 3-4 the 9.81 pointer) and `draft_row_9_168.txt`. Repository text
read: row 9.81 (line 201 of `docs/open_decisions.md`), rows 9.160 to 9.166 (lines 270 to 276), amendment items 37e
(`[P 13]`), 37f, 37h, 40 (6) of `docs/preregistration.md`, `docs/study_sheet.md` lines 76, 192, 195, 345,
`experiments/measure_saturation_counts.py` (header), `tests/test_decision_log_integrity.py`, and the CLAUDE.md bullet
of `8b0bd2ed`. Scratch analysis read for what the session itself wrote: `design.md` sections 5.1 to 5.3,
`completeness.md` (labels O4, O6). Scripts: `verify_967_tests.py` (output `verify_967_tests_output.txt`) and
`verify_967_edits.py` (output `verify_967_edits_output.txt`; applied copies `verify_967_applied_9_167.txt`,
`verify_967_applied_9_168.txt`, `verify_967_applied_9_81_pointer.txt`). Progress log:
`verify_967_reading.progress.md`.

## 1. Verdict in short

- **Tests pass** on both drafts and on 9.81 with the pointer: 9.167 v3 6,079 characters, 18 markers, 3 cells; 9.168
  4,084, 12, 3; 9.81 18,650 now and 18,769 with the pointer (231 under the 19,000 ceiling), 68 markers, 3 cells; the
  anchor "moves the withdrawal to the commit that puts saturation inside the loop. |" occurs once in the log, at the
  end of 9.81. The word the owner asked not to be used is absent from both rows and the pointer (row 9.81 already holds
  "Drug `targets`", committed text that keeps it). Every owner quotation is verbatim (messages 1 to 5 and 8 to 10);
  every repository quotation is found. 9.166 is the highest id on all 309 local refs (read without fetching, the brief
  being read-only); re-read it with the fetch before committing.
- **Reading-in: mostly well marked**, with four places where a session reading is stated as fact or as ruled: (2)'s
  "it narrows 37f (4)" (unconditional, unmarked); "For a pool, no saturating map sits on the flux edges into it" and
  "The floor at -1 still applies at these nodes" (the session's readings, called so in its own analysis, design.md
  5.3); and the factor-edge sentence inside "The plan", which is not in the plan as put to the owner (per the brief's
  summary of the session's message) and concerns 9.168's unruled operator.
- **Internal consistency: three real conflicts.** (a) "read without changing a registered sentence" against (2)'s
  "narrows 37f (4)" and against the plan's constant per edge, which 37f does not register (its `[P 13]` is "the
  headroom of each node"); the session's own analysis said sourcing a constant per edge "becomes an amendment"
  (design.md 5.1). (b) 9.168 still carries v2's framing, "an unsourced one is learned once for a group of edges" and
  "group-learned values are allowed", which a reader will set against 9.167's "sourced, not learned" for the very
  constants of 9.168's factors. (c) 9.168's "Read as each factor edge's elasticity, the existing gain per relation and
  channel needs no second parameter there" is the session's option B, which the owner's message 9 answered.
- **Status cell:** omits the plan's owed work (the session told the owner it would write the plan "into draft row
  9.167's open item"), omits the open S0 group value, and differs in form from 9.160 to 9.166.

## 2. Reading-in, point by point

| Point the brief names | What the row does | Verdict |
| --- | --- | --- |
| Gain range for exact adaptation (not ruled) | "Not read in either way: ... whether the acceptance covers it is asked"; status lists it | Not read in. Phrasing hard to follow: E12 |
| Which nodes are integrators (asked) | "Which the owner meant is asked"; status lists it | Asked, but the next sentences state the pool consequence and the floor as fact: E2, E2b |
| What a node's headroom becomes (asked) | Under "The session's readings, which the owner has not yet confirmed"; status lists it | Marked. The "constrains the constants" branch predates the plan: E6 |
| Whether 37f (4) stays | Marked in the readings; open in the status | But (2)'s "it narrows 37f (4)" is unmarked and unconditional: E1a |
| Class for a median Km (not defined) | "the class not yet defined"; status lists it | Not read in. Tie it to its owed check: E10 |
| Group value for unsourced S0 | "unless the owner rules a group value" | Not read in; missing from the status: E5 |
| Ruled items left out or weakened | The plan is in the status as ruled; the headline names only (1) and (2); the plan's owed work is in the body only | E8 (headline), E5 (owed work in the status) |

Other reading-in found:
- **The factor-edge sentence** ("At a factor edge e is also the slope at rest, so the same sourcing gives the
  physiological weight there") sits inside "The plan", which the row introduces as what the owner said yes to. The
  plan as relayed has no such sentence. It also concerns 9.168's product operator (not ruled), uses a term defined
  nowhere in the log ("factor edge" occurs elsewhere only as "transcription-factor edges"), would answer at factor
  edges the analysis's open choice O4 (physiological edge weights) that 9.168 lists as open, and cites a quotation
  naming two factors ("an elasticity times a flux share") for one (e). Move it to 9.168: E4 with F2.
- **Message 8's context** names only option B; the session proposed A where sourced and B elsewhere. Minor: E14.
- **9.168, "The proposal as the owner framed it"**, includes "read from the node's kind and the relation types of its
  in-edges", the session's reading of "by type": F3.
- **"on the edges whose binding step saturates"** is 9.81's own replacement wording, whose "binding step" criterion
  is part of what the next sentence says is not ruled; the next sentence covers it, so no edit is proposed.
- **Not recorded, optional:** the session's reason that learning would not recover the constants ("labels left 92-97%
  unidentified on synthetic graphs"). If it is added, CLAUDE.md requires the graphs it was measured on and the date.
  The CLAUDE.md bullet of `8b0bd2ed` (message 6) could be cited beside "not learned"; not needed.

## 3. Internal consistency

1. **"read without changing a registered sentence" (Related)** against **(2) "it narrows 37f (4)"** in the same row,
   and against item 40 (6), which registers that "the headroom and its fallback" stand. If 37f (4) stays, narrowing it
   changes what a registered item says. And the plan sources a constant per edge, which 37f does not register (37e:
   "the headroom of each node `[P 13]`"); the session's analysis of 9 December says it "becomes an amendment
   (registered text changes) only if an edge's constant is sourced per edge" (design.md 5.1). Fix: E1a, E1b, and the
   question in the status (E5).
2. **The session's reading (i) against the plan.** "either it constrains the constants of the node's saturable
   in-edges (exactly, e = H / (1 + H) ...)" was apt when v2 let unsourced constants be learned per group. Under v3's
   plan those constants are sourced from K and S0, so a sourced headroom at the node can only check them. (The algebra
   holds: the map's ceiling is e/(1-e) = K/S0, so e = H/(1+H).) Observation, not an edit: where K is sourced and S0 is
   not, H could supply S0 = K/H at a node with one rising Michaelis-Menten input; the plan instead leaves that edge
   linear. Whether to put this to the owner is the session's call. Fix: E6.
3. **Count 2.** "then counts the ceiling on edges, not on nodes" holds only on the first branch of (i); on the second
   the ceiling stays at nodes. `experiments/measure_saturation_counts.py` counts the floor and the per-node headroom at
   (perturbation, node) pairs. Fix: inside E6 (iii).
4. **Note (3)'s line about unannotated edges** sits in the "Not ruled with it" list and is then said to be kept by the
   accepted plan, which also replaces it for a missing K (class median). Fix: E7.
5. **Status against body.** Body: plan with four owed items, an S0 group value the owner may rule, the class median's
   check. Status: none of the owed items, no S0 group value. Fix: E5.
6. **9.167 against 9.168.** A reader can confuse them. 9.168's body says "an unsourced one is learned once for a group
   of edges" and its status says "group-learned values are allowed"; 9.167 says "an edge's constant is sourced, not
   learned". They concern different quantities in the session's intent (9.168: whatever an aggregator would learn;
   9.167: the saturation constants K, S0 and e), but 9.168's factors are exactly 9.167's edge maps ("a product of the
   per-edge factors 9.167 places"), so its sentence reads as covering their constants. 9.168 (14:08) predates
   messages 8 to 10 and v3 (15:15); v2 of 9.167 said the same as 9.168 ("where none is sourced it is learned for a
   group of edges, never for one edge"), and v3 removed it. Smallest fix, in 9.168: F1a and F1b. Also 9.168's option-B
   sentence: F2.
7. **Gain index.** 9.167 says "the existing gain per relation and cell class", 9.168 and 9.81 "per relation and
   channel"; the study sheet indexes gain_r by channel (C = Q x channels per class). Aligned inside E14.

## 4. Conventions

- Headline: bold full sentence ending "(the owner, 9 December 2026)." as in 9.163 to 9.165. It names two rulings and
  not the plan the status records as ruled: E8.
- Owner quoted verbatim, with the question asked ("asked whether that excluded sourced constants too", "Asked whether
  what follows is the plan"), as 9.164 to 9.166 do. "Recorded on Opus as a reading of the repository, not research"
  matches 9.81's notes. The settle-point analysis is cited without saying where it is; 9.168 says "scratch reports,
  not in the repository": E15.
- Status cell: 9.160 to 9.166 write "ruled <date>: ...; open: ...; not built" in one run of semicolons, lower-case
  "open:", no "(the owner)"; 9.164 and 9.81 name owed work as "owed:". The draft has "(the owner)", a full stop and a
  capitalised "Open for the owner:", and no "owed": E5. 9.168's status has the same capitalised form (nit, no edit).
- Long-row rule: the 9.81 change is one uniquely anchored replacement (anchor found once). If the pointer is extended
  (P1 below), 9.81 is 18,869 characters, 131 under the ceiling.

## 5. Clarity for the owner

Sentences hard to follow, each with a plainer version of the same content in the edits below: the "Not ruled with it"
sentence (E7: split, and the last clause's status made clear); "no longer bends the node's sum" and the three-part
readings sentence (E6: numbered (i) to (iii)); "37f (1) does not ask ..., so this is within it, but it narrows ..."
(E1a: three pronouns with unclear referents); "Not read in either way" (E12); "the analysis's two-node device",
"consumption in-edge" (E13); "with the error of the spread within the group stated" (E10); "factor edges" undefined
(E14); in 9.168 "bends the sum" (F7).

## 6. Proposed edits, ranked by importance

Each old fragment is copied exactly from the draft and occurs there exactly once (checked by `verify_967_edits.py`).
Applied together in the order of that script, 9.167 becomes 7,291 characters, 18 markers, 3 cells, and 9.168 4,726,
12, 3: both pass. E-numbers are 9.167, F-numbers 9.168, P1 the 9.81 pointer.
