# Check of draft row 9.167 v3 (reading-in, consistency, conventions, clarity), with draft 9.168

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** A check of the third draft of the decision row the session wrote from this work (headed 9.167) and
> of the draft row on the owner's proposal (headed 9.168): reading-in, consistency, conventions and clarity. A check of
> a record, not research, made after the synthesis `non_sum_aggregators_2026-12-09.md`, whose filing note says where
> each scratch name is filed. It was assembled from a head and an edits section generated from
> `non_sum_aggregators_2026-12-09/verify_967_edits.json` (its log, step 8); the two parts, as they stood before its last
> additions, are in the work folder as `non_sum_aggregators_2026-12-09/verify_967_report_head.md` and
> `non_sum_aggregators_2026-12-09/verify_967_report_edits.md`.
>
> **Model.** Opus 5.5, not Fable. It read no literature and no web page; it checked drafts against the repository and
> against the owner's messages as its brief gave them.
>
> **Finished.** Yes (its log, step 8). It found the tests pass on both drafts, four places where a session reading was
> stated as fact or as ruled, and three conflicts; the fourth draft of 9.167 and the second of 9.168 (15:31 UTC) were
> written after it and the other check.
>
> **The draft rows.** The two rows the session drafted from this work (headed 9.167 and 9.168 in the drafts) are
> recorded in `docs/open_decisions.md` separately from this filing, on 9 December 2026; the rows there, not the drafts
> in the work folder nor the draft in any report here, are the record of what the owner accepted and proposed. The ids
> 9.167 and 9.168 are the drafts' headings (another draft of 8 December 2026 was also headed 9.167); where the log gives
> a row another id, the log's id is the one that stands.
>
> **Paths.** Names of the session's scratch directory in it (`aggregators_1209/`, `settle_point_decided_1208/`, absolute
> `/tmp/...` paths) name its working copy, which is not kept; the filing note of `non_sum_aggregators_2026-12-09.md`
> gives the filed name of each, and its scripts and outputs are under `non_sum_aggregators_2026-12-09/` with their names
> unchanged. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at the commit its
> header names (`666599cc` or `8b0bd2ed`, both on `main`). Several of its scripts name the session's worktree or scratch
> folder by absolute path; to run one again, point those paths at a checkout of the commit read and at the work folder.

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
12, 3: both pass. E-numbers are 9.167, F-numbers 9.168, P1 the 9.81 pointer. The exact strings are also in `verify_967_edits.json`.

**1. E1a (9.167).** High. Reading-in and consistency: (2)'s narrowing of 37f (4) made conditional on 37f (4) staying and marked as the session's.

- old: `37f (1) does not ask for saturation at every node, so this is within it, but it narrows 37f (4), whose "none where no ceiling exists" is for nodes whose measurements show none: a node with nothing sourced would otherwise take the learned fallback.`
- new: `(2) fits 37f (1), which does not ask for saturation at every node. If 37f (4) stays (asked above), (2) narrows it, on the session's reading: 37f (4)'s "none where no ceiling exists" is for nodes whose measurements show none, so an integrator node with nothing sourced would otherwise take the learned fallback.`

**2. E1b (9.167).** High. Consistency: "read without changing a registered sentence" against E1a and against the plan's constant per edge, which 37f does not register (design.md 5.1: "becomes an amendment").

- old:

      37f and item 40 (6), which restates 37f (1) to (6), read without changing a registered sentence;

- new:

      37f and item 40 (6), which restates 37f (1) to (6): this row changes no registered sentence, but once built, (2)'s narrowing of 37f (4), if 37f (4) stays, and the plan's constant per edge, which 37f does not register (its `[P 13]` is the headroom of each node), may need an amendment (the session's reading; open);

**3. F1a (9.168).** High. Cross-row: 9.168's v2-era framing of unsourced constants beside 9.167's plan (smallest fix: a dated parenthesis).

- old: `a constant sourced for one edge may be held on that edge, and an unsourced one is learned once for a group of edges.`
- new: `a constant sourced for one edge may be held on that edge, and an unsourced one could be learned once for a group of edges. (Later the same day, for the saturation constants of 9.167's edge maps, which are the factors here, the owner accepted a plan that learns none: see 9.167.)`

**4. F1b (9.168).** High. Cross-row: the status cell's "group-learned values are allowed".

- old: `group-learned values are allowed.`
- new: `group-learned values are allowed, but not for the saturation constants, which 9.167's plan sources.`

**5. E4 (9.167).** High. Reading-in: the factor-edge sentence is not in the plan as put to the owner and concerns 9.168's unruled operator; it moves to 9.168 (F2). The old fragment starts with one space (the one after the preceding full stop); the new fragment is empty, so the sentence and that space are deleted.

- old:

       At a factor edge e is also the slope at rest, so the same sourcing gives the physiological weight there ("a steady-state gain is an elasticity times a flux share", `docs/study_sheet.md`).

- new:

      

**6. F2 (9.168).** High. Consistency: replaces the session's option B, which the owner's message 9 answered, with the sentence moved from 9.167, its quotation now naming e as the elasticity half.

- old:

      Read as each factor edge's elasticity, the existing gain per relation and channel needs no second parameter there.

- new:

      A factor's slope at rest is its edge's elasticity e, which 9.167's plan sources per edge, so where e is sourced the factor needs no learned parameter (the session's earlier reading, the existing gain per relation and channel as e, is the one the owner answered in 9.167); e is the elasticity half of the study sheet's "a steady-state gain is an elasticity times a flux share" (`docs/study_sheet.md`).

**7. E5 (9.167).** High. Status cell: the plan's owed work (promised "into draft row 9.167's open item"), the S0 group value, the amendment question, and the form of 9.160 to 9.166.

- old: `| ruled 9 December 2026 (the owner), not built: (1) saturation on the edge; (2) none at integrator nodes. (1)'s constants sourced and not learned, by the plan in this row. Open for the owner: what a node's headroom does, and so whether 37f (4) stays; the class for a median Km; (2)'s meaning of an integrator node, and whether it covers the gain range |`
- new: `| ruled 9 December 2026, not built: (1) saturation on the edge; (2) none at integrator nodes; and, accepted the same day, the plan for (1)'s constants: sourced, not learned; owed by the plan: the Km extraction (engineering), its mapping to edges, resting concentrations per node, and whether a class median predicts Km and which edges are single binding steps (Fable passes); open for the owner: what a node's headroom does, and so whether 37f (4) stays; the class for a median Km; whether an edge with no sourced S0 takes a group value or stays linear; which nodes (2)'s integrator nodes are, and whether the acceptance covers the loop gain reaching one; whether the plan and (2) need an amendment of 37f |`

**8. E2 (9.167).** Medium-high. Reading-in: what (2) means for a pool is the session's reading (design.md 5.3).

- old: `For a pool, no saturating map sits on the flux edges into it, while its edges into its consumers keep theirs.`
- new: `If a pool is what the owner meant, the session reads (2) as no saturating map on the flux edges into it, while its edges into its consumers keep theirs.`

**9. E2b (9.167).** Medium-high. Reading-in: that the floor is not a saturation is the session's reading.

- old: `The floor at -1 still applies at these nodes.`
- new: `The session reads 37f (2)'s floor at -1 as not a saturation, so it still applies at these nodes.`

**10. E6 (9.167).** Medium. Consistency with the plan (a sourced headroom can only check sourced constants; count 2's ceiling stays at nodes on the second branch) and clarity (numbered readings).

- old:

      37f (3)'s sourced headroom per node no longer bends the node's sum, so either it constrains the constants of the node's saturable in-edges (exactly, e = H / (1 + H), only for a node whose one rising input is a Michaelis-Menten edge with the gain inside the map) or it is kept as a ceiling on the node beside the edge maps; under the plan below no learned constant sits on an edge, so 37f (4)'s learned fallback per relation type does not attach to edges, and whether it stays turns on whether the node keeps a ceiling; and 9.81's owed count 2 (the pairs at which each operator fires) then counts the ceiling on edges, not on nodes (`experiments/measure_saturation_counts.py`).

- new:

      (i) 37f (3)'s sourced headroom per node is no longer a map on the node's summed input. Either it ties to the constant of the node's saturating in-edge (exactly e = H / (1 + H), but only where the node's one rising input is a Michaelis-Menten edge with its gain inside the map), and since the plan below sources that constant from K and S0, the headroom would then check it; or it stays as a ceiling on the node beside the edge maps. (ii) Under the plan below no learned constant sits on an edge, so 37f (4)'s learned fallback per relation type cannot move to the edges, and whether it stays turns on whether the node keeps a ceiling. (iii) 9.81's owed count 2 (the pairs at which each operator fires; `experiments/measure_saturation_counts.py` counts the floor and the ceiling at nodes) would count the edge maps at edges, and the ceiling at nodes only if the node keeps one.

**11. E7 (9.167).** Medium. Consistency and clarity: note (3)'s line moved out of the "Not ruled" list; the missing-K case named.

- old:

      `targets` and `binds` already saturated through occupancy at the input), and its line that unannotated edges keep the relation's shared linear gain, which the plan below keeps for an edge whose S0 is not sourced.

- new:

      `targets` and `binds` already saturated through occupancy at the input). Note (3)'s line that unannotated edges keep the relation's shared linear gain is taken up by the plan below for an edge whose S0 is not sourced; an edge whose K alone is missing takes a class median instead.

**12. E8 (9.167).** Medium. Headline names the plan the status records as ruled.

- old: `two choices that 37f's saturation left open (the owner, 9 December 2026).**`
- new: `two choices that 37f's saturation left open; and an edge's saturation constant is sourced, not learned (the owner, 9 December 2026).**`

**13. F3 (9.168).** Medium. Reading-in: the session's reading of "by type" taken out of the owner's framing.

- old: `each node's operator is specified by type, read from the node's kind and the relation types of its in-edges, and is not learned;`
- new: `each node's operator is specified by type (on the session's reading, from the node's kind and the relation types of its in-edges) and is not learned;`

**14. E10 (9.167).** Medium-low. Clarity: the class median tied to its owed check; the S0 group value in plainer words.

- old: `Where K is not sourced, a sourced class median stands in, 37h's pattern without its learned per-pair offset, the class not yet defined; where S0 is not sourced, the edge stays linear unless the owner rules a group value, with the error of the spread within the group stated.`
- new: `Where K is not sourced, a sourced class median stands in (37h's pattern without its learned per-pair offset); the class is not yet defined, and whether a median predicts Km well enough is owed below. Where S0 is not sourced, the edge stays linear, unless the owner rules a value for a group, stated with how far the sourced values within the group spread.`

**15. E9 (9.167).** Medium-low. Fidelity to 9.81 note (3), which calls K a saturation constant (Km, Ka, Ki), not a binding constant.

- old: `splits into K, the binding constant of one ligand at one protein,`
- new: `splits into K, the saturation constant (Km, Ka or Ki) of one ligand at one protein,`

**16. E12 (9.167).** Medium-low. Clarity of the gain-range sentence.

- old: `**Not read in either way:** exact adaptation also needs the loop's gains to reach one; the owner's words name the integrator half and not that gain range, which the analysis's summary joined to it, and whether the acceptance covers it is asked.`
- new: `**Left open, and not read in:** exact adaptation needs, besides an integrator, a loop gain that reaches one. The analysis's summary put the two together; the owner's words accept the integrator half and do not mention the gain, and whether their acceptance covers the gain is asked.`

**17. E13 (9.167).** Low. Clarity: the integrator kinds in plainer words; the first kind is the analysis's, not only the repository's.

- old:

      the repository's words fit three kinds of node: a node on a loop of gain one (the analysis's two-node device); a pool whose every sink is in the graph (typed candidates: metabolite-kind nodes with a consumption in-edge, currency nodes excluded;

- new:

      the repository's words and the analysis's fit three kinds of node: a node on a feedback loop whose gain is exactly one (the analysis's two-node example); a pool whose every sink is in the graph (typed candidates: metabolite-kind nodes with an in-edge that consumes them, such as `depletes_substrate`, currency nodes excluded;

**18. E14 (9.167).** Low. Message 8's proposal given in full (A and B), "factor edges" glossed, gain indexed by channel as in 9.168 and the study sheet.

- old: `after the session proposed reading the existing gain per relation and cell class as the constant at factor edges:`
- new: `after the session proposed sourced constants where they exist and, elsewhere, the existing gain per relation and channel read as the constant at the edges a product multiplies (9.168's factor edges):`

**19. E15 (9.167).** Low. Where the analysis is, as 9.168 says.

- old: `the session's settle-point analysis of 8 December 2026:`
- new: `the session's settle-point analysis of 8 December 2026 (scratch reports, not in the repository):`

**20. F4 (9.168).** Low. O4 and O6 are the scratch analysis's labels, found nowhere in the log.

- old: `open choices O4 (physiological edge weights) and O6 (absolute occupancy), which come first;`
- new: `the settle-point analysis's open choices O4 (physiological edge weights) and O6 (absolute occupancy), which come first;`

**21. F5 (9.168).** Low. Order: 9.167's plan was accepted after this question.

- old: `After ruling 9.167 the owner asked:`
- new: `In the message that accepted 9.167 (1) and (2), the owner asked:`

**22. F6 (9.168).** Low. Overlap with 9.167's owed passes.

- old: `each edge's Km and S0, and how far`
- new: `each edge's Km and S0 (owed under 9.167's plan), and how far`

**23. F7 (9.168).** Low. Plainer word for "bends".

- old: `adds its inputs and then bends the sum,`
- new: `adds its inputs and then applies one saturating map to the sum,`

**24. P1 (the 9.81 pointer, draft line 4).** Low-medium. 9.81's note (3) still says "the per-edge list waits on a Fable pass the owner has not yet asked for"; the pointer can say the accepted plan takes it up. 9.81 becomes 18,869 characters (131 under the ceiling), 68 markers, 3 cells.

- old:

      saturation on the edge and none at integrator nodes, ruled by the owner; recorded as 9.167. |

- new:

      saturation on the edge and none at integrator nodes, ruled by the owner, with a plan for each edge's constant (sourced, not learned) that takes up note (3)'s per-edge list; recorded as 9.167. |

## 7. Not changed, and why

- The owner's quotations, all verbatim; the 9.118 and 37h references, both accurate ("37h's pattern without its
  learned per-pair offset" matches 37h's class median, per-pair offset and soft clamp).
- E6 (i)'s "the headroom would then check it" is a content correction forced by the plan; the alternative (H supplying
  S0 where only K is sourced) is left to the session as a possible question, not written in.
- No edit proposes a ruling: every added sentence is marked as the session's reading or names an open question.
