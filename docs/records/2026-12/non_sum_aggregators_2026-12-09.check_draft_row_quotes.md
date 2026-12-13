# Check of draft row 9.167 v3: quotations, repository claims, and the plan the owner accepted

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** A check of the third draft of the decision row the session wrote from this work (headed 9.167 in the
> draft): its quotations, its claims about the repository, and the plan the owner accepted at 15:15 UTC on 9 December
> 2026. A check of a record, not research, made after the synthesis `non_sum_aggregators_2026-12-09.md`, whose filing
> note says where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It read no literature and no web page; it checked a draft against the repository and
> against the owner's messages as its brief gave them.
>
> **Finished.** Yes (its log, step 11). It found all 17 quotations hold, required corrections C1 to C6 and suggested C7
> to C9; the fourth draft (v4, 15:31 UTC) was written after it and the other check.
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

What was checked: the first line of `draft_row_9_167_v3.txt` (6,079 characters). It was checked against the worktree
`record-answers-1208` at 8b0bd2ed (= origin/main), read only, against the owner's ten messages of 9 December 2026 as
the brief gives them, and against the session's settle-point analysis of 8 December (`settle_point_decided_1208/report.md`).
This is a check of a record and not research. No literature or web page was read. It was done on Opus.
Script: `verify_967_quotes.py`. Output: `verify_967_quotes_output.txt`. Corrected copy with C1 to C9 applied:
`verify_967_corrected_row.txt`.

## 1. Quotations (17): all hold

| # | Quotation | Source | Verdict |
|---|---|---|---|
| 1 | "Per edge saturation ... Those are accepted." | owner, message 1 (exact substring) | holds |
| 2 | "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill)" | preregistration.md:3132-3133, 37f (1), line-wrapped | holds |
| 3 | "Saturation belongs to the edge, not the node" | open_decisions.md:201, 9.81 note (3) of 6 Nov | holds |
| 4 | "at the nodes whose mechanism saturates" | 9.81 option (a), and again in note (3) | holds |
| 5 | "on the edges whose binding step saturates" | 9.81 note (3), the session's rewording there | holds |
| 6 | "It can't be a separate param per edge though obviously" | owner, message 2 | holds |
| 7 | "I meant no learned per edge" | owner, message 3 | holds |
| 8 | "The edges could be grouped or something with learned params" | owner, message 4 | holds |
| 9 | "i'm worried though about the extra params needed to learn per-edge saturation" | owner, message 8 | holds |
| 10 | "but i mean the exact constants ... physiologically" | owner, message 9 | holds |
| 11 | "yes please" | owner, message 10 | holds |
| 12 | "one extraction away" | 9.81 note (3) | holds verbatim, but the claim is out of date (section 3, C1) |
| 13 | "S0 for brain tissue is not held" | 9.81 note (3) | holds |
| 14 | "a steady-state gain is an elasticity times a flux share" | study_sheet.md:345 | holds verbatim; the sentence using it is more than the plan (C3) |
| 15 | "slow adaptive state per receptor node driven by its integrated occupancy" | open_decisions.md:238, 9.118, among the points "raised by the session (Opus) and not settled" | holds (the row does not attribute it to the owner) |
| 16 | "none where no ceiling exists" | preregistration.md:3135-3136, 37f (4) | holds |
| 17 | "So what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?" | owner, message 1 (exact substring) | holds |

The row's guards hold: 18 emphasis markers, all paired; exactly 3 cells; 6,079 characters, against the 19,000 ceiling.
The word "drug" does not appear and there are no gendered pronouns. With no fetch made, the highest id on the local
refs is 9.166, so 9.167 and 9.168 are free.

## 2. Claims about what the repository registers or holds

- **37f (1) to (4)** hold. (1) "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a
  chain of saturated steps keeps a nonzero gradient" does not say where saturation acts. (2) "a floor at -1 for every
  node". (3) "a sourced upward headroom per node wherever one can be sourced, by 37e, which is `[P 13]`". (4) "a learned
  headroom per relation type as the fallback where no value is sourced, and none where no ceiling exists", with "the
  nine populations sourced as unbounded get no ceiling, which is what their measurements say". The row's reading of
  "none where no ceiling exists" as applying to nodes whose measurements show none holds.
- **9.81 note (2)** holds: "elasticity at rest e = K / (K + S0)", "f(x) = e x / (1 + (1 - e) x)", "f'(0) = e", and "f
  rises toward K / S0". The session's reading e = H / (1 + H) follows from that ceiling, since H = e / (1 - e).
- **9.81 note (3)** holds:
  - The linear list is `encodes`, `regulates_transcription_of`, `member_of`, `product_of` and the electrical
    `driving_force`.
  - On `targets` and `binds`, the row says "already saturated through occupancy at the input". Note (3) says "already
    saturate through occupancy at the input (amendment item 29)", and the row correctly leaves out the word before
    `targets`.
  - The note's actual wording on coverage is "Coverage will be partial, so unannotated edges keep the relation's shared
    linear gain, and the mixed model is disclosed". The row paraphrases it without quotation marks, which holds.
  - The note is "the session's reasoning on Opus ... not research", as the row says.
- **"one extraction away" is out of date**: refuted as a statement of the current state.
  - Note (3) dates from 6 November. On 20 November 2026 the extraction was written:
    `experiments/extract_brenda_kinetics.py`, commit 9166c568, which reads `km_value`.
  - That commit also records: "The release is not on this machine: decision 9.88 records that data/raw died with the
    earlier container", and "So the extraction waits on the owner's copy, or on the owner accepting the licence again."
  - 9.88 says the same thing: "`data/raw` is gitignored, so both died with that container and this one holds neither".
  - The only committed BRENDA file is `data/brenda/brenda_2026_1_human_regulation_subset.json.gz`, which drops Km
    (`tests/test_brenda_human_subset.py:47`, `assert "km_value" not in subset`).
  - A search of this machine on 9 December 2026 found no copy of the release.
  - The extractor's docstring also leaves "its check for these fields" (the licence) as a Fable step.
  - So "comes from the BRENDA release the project holds" and "Owed: the Km extraction (engineering)" are both wrong as
    written. The session's message 9 to the owner carried the same out-of-date "one extraction away".
  - Corrections: C1 and C2.
- **37h** holds: "a pair with no sourced value starts at the median of the sourced pairs of its class in log space,
  with a per-pair offset shrunk toward the class value", under "takes a learned fallback". So "37h's pattern without its
  learned per-pair offset" is accurate. For the record, 37h's class is GtoPdb family by mode of action, for occupancy,
  and 37h withholds the fallback from receptor ligands. A class for Km is a separate question, which the row already
  leaves undefined.
- **Item 40 (6)** holds: "37f (1) to (6) stand: saturation, the floor, the headroom and its fallback, the clamp
  removed, and the bottleneck and pH ceiling inside the loop". Item 40 (4) also cites "(37f (1) to (6))".
- **9.118** holds as quoted (quotation 15). It is a session alternative inside 9.118, not a ruling.
- **`experiments/measure_saturation_counts.py`** counts count 2 as "(perturbation, node) pairs", for the floor at -1
  and a headroom per node (`--ceiling` takes a table with columns node_id and headroom). It holds nothing per edge. The
  row's parenthesis "(`experiments/measure_saturation_counts.py`)" after "counts the ceiling on edges, not on nodes"
  reads as if the script counted on edges, and it does not. 9.81 words count 2 as "per candidate operator, the
  (perturbation, node) pairs at which it fires". Correction C5.
- **Study sheet** holds: line 345 reads "Metabolic control analysis says this is the physical reading: a steady-state
  gain is an elasticity times a flux share."
- **9.81 near the ceiling** holds: 18,650 characters against `LINE_LENGTH_CEILING = 19_000`
  (`tests/test_decision_log_integrity.py:28`).
- **"The graph has no node kind called an integrator"** holds: the word appears in no code or config file.
- **"the repository's words fit three kinds of node"** is corrected:
  - The gain-one loop has a repository source, `docs/records/2026-10/steady_state_readout_alternatives.md` 1.1: "a
    self-edge of weight 1 at the integrating node (the integrator)".
  - The adaptive state is in 9.118.
  - The pool whose every sink is in the graph appears in no repository document. It comes from the session's design
    report of 9 December (`aggregators_1209/design.md:112`). Correction C6.
- **The settle-point analysis** (scratch, not the repository) holds. The two-node device is S15
  (`report.md:341-344`). The summary joins the two halves at `report.md:78`: "no saturation at integrator nodes with
  gains allowed to reach one, which gives exact adaptation". The analysis also leaves a question open at
  `report.md:349`: "Whether an integrator must cross the floor at -1 needs a Fable pass". The row omits it (optional
  C9).
- **There is a tension** between "it narrows 37f (4)" in (2) and "read without changing a registered sentence" in
  Related. Both are literally true. But by this log's convention a ruling that narrows a registered item is registered
  by amendment, as item 40 did for 37f (7), and the status cell does not mention it. Suggested fixes: C7 and C8.

## 3. The row against the plan the owner accepted (session messages 8 and 9)

Point by point, the plan holds:
- sourced, not learned;
- e = K / (K + S0);
- K per pair;
- S0 per node, perhaps per compartment or cell class, shared by every edge leaving the node;
- a sourced class median where K is missing, "37h's pattern without the learned per-pair offset";
- where S0 is missing the edge stays linear, or the owner rules a group value with the spread's error stated;
- the four owed items.

"whether they differ by compartment or cell class" and "the class not yet defined" follow from the plan.

Where the row does not match the plan:
- **More**: "At a factor edge e is also the slope at rest, so the same sourcing gives the physiological weight there
  (...)". This is not in the session's message 9.
  - "Factor edge" is 9.168's unruled operator, and 9.167 does not define it.
  - The quotation it cites makes a gain an elasticity times a flux share, so e alone is that gain only where the share
    is one.
  - Delete it (C3), or move it to the session's readings with that qualification.
- **Less**: message 8 offered A (sourced only, with unsourced edges linear) and B (the existing gain per relation and
  cell class read as e at factor edges, with sum edges linear), and recommended A where sourced and B elsewhere. The row
  names only B (C4).
- **Out of date**: the BRENDA status (C1, C2). The owner should be told that "one extraction away" was out of date when
  the session said it. The extractor exists, and Km now waits on the owner's copy of BRENDA release 2026.1 or on the
  owner accepting its licence again.
- **Left out, acceptable**: the session's reason that learned per-edge constants would not be recovered ("92-97%
  unidentified on synthetic graphs"). If it is added, the number needs the graphs and run it was measured on.
- **The status cell**: "(1)'s constants sourced and not learned, by the plan in this row" is a fair record of "yes
  please". The session had offered to write the plan "into draft row 9.167's open item", and the row records it as the
  accepted plan with open items, which is consistent. The open list leaves out the S0 group value, which the plan
  leaves to the owner (C8).

## 4. Corrections (old fragment copied exactly from the row, then the new fragment)

Required: C1 to C6. Suggested: C7 to C9. Each old fragment occurs once in the row. With all nine applied, the row has
6,962 characters, paired markers and 3 cells, and every quotation is still found.

- **C1** old: `splits into K, the binding constant of one ligand at one protein, which is per pair and comes from the BRENDA release the project holds (note (3): "one extraction away"), and S0`
  new: `splits into K, the saturation constant of one ligand at one protein, which is per pair and, at an enzyme, is the Km of BRENDA's release 2026.1 (note (3) of 6 November: "one extraction away"; the extraction has been written since 20 November 2026, `experiments/extract_brenda_kinetics.py`, but the release it reads was not on this machine on 9 December 2026 (9.88), and the committed human subset drops Km, so it waits on the owner's copy of the release or on the owner accepting BRENDA's licence again), and S0`
- **C2** old: `**Owed**: the Km extraction (engineering);`
  new: `**Owed**: the Km extraction (engineering; the extractor is written and waits on the release from the owner);`
- **C3** old: ` At a factor edge e is also the slope at rest, so the same sourcing gives the physiological weight there ("a steady-state gain is an elasticity times a flux share", `docs/study_sheet.md`).`
  new: (empty; delete)
- **C4** old: `after the session proposed reading the existing gain per relation and cell class as the constant at factor edges:`
  new: `after the session proposed sourced constants where a source exists and, elsewhere, the existing gain per relation and cell class read as the constant e at factor edges (9.168), with sum edges linear:`
- **C5** old: `and 9.81's owed count 2 (the pairs at which each operator fires) then counts the ceiling on edges, not on nodes (`experiments/measure_saturation_counts.py`).`
  new: `and 9.81's owed count 2 (per candidate operator, the (perturbation, node) pairs at which it fires, which `experiments/measure_saturation_counts.py` counts for the floor and a headroom per node) then counts the edge maps at (perturbation, edge) pairs, beside whatever ceiling a node keeps.`
- **C6** old: `the repository's words fit three kinds of node: a node on a loop of gain one (the analysis's two-node device); a pool whose every sink is in the graph (typed candidates:`
  new: `three kinds of node fit the word: a node on a loop of gain one (the analysis's two-node device, and the integrator of `docs/records/2026-10/steady_state_readout_alternatives.md` 1.1, "a self-edge of weight 1 at the integrating node"); a pool whose every sink is in the graph (the session's reading of 9 December, held by no repository document; typed candidates:`
- **C7** (suggested) old: `37f and item 40 (6), which restates 37f (1) to (6), read without changing a registered sentence;`
  new: `37f and item 40 (6), which restates 37f (1) to (6), read without changing a registered sentence, though (2) narrows 37f (4) as above;`
- **C8** (suggested) old: `the class for a median Km; (2)'s meaning of an integrator node, and whether it covers the gain range |`
  new: `the class for a median Km; any group value for S0 where none is sourced; (2)'s meaning of an integrator node, and whether it covers the gain range; whether (2)'s narrowing of 37f (4) is registered by amendment |`
- **C9** (suggested) old: `The floor at -1 still applies at these nodes.`
  new: `The floor at -1 of 37f (2), registered for every node, still applies at these nodes; whether an integrator must cross it is left by the analysis to a Fable pass.`
