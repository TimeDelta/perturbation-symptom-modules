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

**5. E4 (9.167).** High. Reading-in: the factor-edge sentence is not in the plan as put to the owner and concerns 9.168's unruled operator; it moves to 9.168 (F2).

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
