# Refuting the aggregator design and its draft record of the two acceptances

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The refutation of the design (`non_sum_aggregators_2026-12-09_design.md`) and of its first draft of
> the decision row, one of the passes of the session's answer of 9 December 2026 on non-sum aggregators; the filing note
> of `non_sum_aggregators_2026-12-09.md` (the synthesis) says what the passes are, what the owner said, and where each
> scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 28).
>
> **Checked in turn.** No pass checked this check; the synthesis kept what it found and re-ran its script.
>
> **The draft rows.** The two rows the session drafted from this work (headed 9.167 and 9.168 in the drafts) are
> recorded in `docs/open_decisions.md` separately from this filing, on 9 December 2026; the rows there, not the drafts
> in the work folder nor the draft in any report here, are the record of what the owner accepted and proposed. The ids
> 9.167 and 9.168 are the drafts' headings (another draft of 8 December 2026 was also headed 9.167); where the log gives
> a row another id, the log's id is the one that stands.
>
> **Paths and words.** Names of the session's scratch directory in it (`aggregators_1209/`,
> `settle_point_decided_1208/`, absolute `/tmp/...` paths) name its working copy, which is not kept; the filing note of
> `non_sum_aggregators_2026-12-09.md` gives the filed name of each, and its scripts and outputs are under
> `non_sum_aggregators_2026-12-09/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at the commit its header names (`666599cc` or `8b0bd2ed`, both on `main`).
> Several of its scripts name the session's worktree or scratch folder by absolute path; to run one again, point those
> paths at a checkout of the commit read and at the work folder. Where a quotation reads "[compound]", the source has
> the word the owner asked replies not to use; the report says so.

Refute pass, Opus 5.5, 9 December 2026. **Not research**: no literature or web page was read, and nothing
physiological is asserted from memory. Every statement is one of: a reading of the repository, cited as path:line
with a short exact quotation; mathematics derived here, marked "derived here" and checked in `refute_checks.py`
(R1 to R9, output `refute_checks_output.txt`, run with `python -I`, exit 0); or an item marked **needs a Fable
pass**.

**What was read.** `design.md` and `repo_map.md` of this folder in full; the prior analysis
`settle_point_decided_1208/report.md`, sections 0, 1a (A1, A2), 1b (B1 to B7) and 2; `draft_row_9_167.txt`; and,
in the worktree `record-answers-1208` at `666599cc` (read only, no fetch, no edit), every line cited below. The
owner's words of 9 December 2026 are taken from the task text, since the repository does not hold them.

**Abbreviations** are design.md's: PR `docs/preregistration.md`; OD `docs/open_decisions.md`; SS `docs/study_sheet.md`;
NI `docs/nonlinearity_inventory.md`; RR `configs/registered_rules.json`; LRE `.../models/linear_response_encoder.py`;
RF `.../models/root_finder.py`; BPG `.../graph/build_physiology_graph.py`; RI `.../graph/reactome_import.py`; MP
`.../graph/membrane_potential.py`; DEN `.../graph/drug_entry_nodes.py`; ED `.../evaluation/experiment_data.py`; NTR
`.../graph/neurotransmission_regulation.py`; MCS `experiments/measure_complex_conjunction_semantics.py`; MDT
`.../perturbation/map_drug_targets_to_graph_nodes.py`; CM `.../graph/curated_mechanisms.py`. The word the owner asked
not to be used is written "[compound]" in prose and in quotations; file names keep it.

**Verdicts.** *Holds*: the claim stands as written. *Corrected*: it stands only with the change given. *Refuted*: it
does not stand.

## 0. Findings in brief

| Id | Claim of design.md or the draft row | Verdict | Where |
| --- | --- | --- | --- |
| F1 | Row 8 closes N5/S19 "at `RCPT_` nodes where the site is annotated" (Z6: -0.818) | **refuted** | 2.1 |
| F2 | Row 7: ALL-OF over a Complex's `member_of` edges, per-node class only | **corrected** (curated alternative members; 9.68) | 2.2 |
| F3 | Rows 7 and 10 cover entity and pool nodes | **corrected** (entities are reaction inputs and outputs) | 2.3 |
| F4 | C1 / row 2: the stoichiometric exponent meets (ii) | **corrected** (Human-GEM edges only) | 2.4 |
| F5 | Rows 2 and 11 at conductive pore reactions | **corrected** (one node, two readings) | 2.5 |
| F6 | Row 1: the gene rule is held per node | holds (engineering note) | 2.6 |
| F7 | Row 8 typing of `RCPT_` | holds (by id prefix, not node kind) | 2.6 |
| F8 | Rows 1 and 10 meet (ii) with shares "from the weights" | **corrected** (only with equal shares) | 3.1 |
| F9 | "a node with one such edge gives it e = H/(1 + H)"; Z10's split example | **corrected**; the example is **refuted** | 3.2 |
| F10 | Every row meets reading (i) | holds | 3.3 |
| F11 | The annotation-grain table (1.3) | holds, with F1 | 3.3 |
| F12 | Acceptance 2 is "within the registered text" | **corrected** (37f (4)'s "none" is by measurement) | 4.1 |
| F13 | "37f (2) to (4) stand as written" | **corrected** for (3) | 4.2 |
| F14 | Item 42 (1) is amended by the operators, not by per-edge saturation | **corrected** (inconsistent) | 4.3 |
| F15 | Registration consequences are complete | **corrected**: 9.81's owed count 2 missed | 4.4 |
| F16 | The draft's linear list follows 9.81 note (3) | **corrected**: note (3)'s `targets` and `binds` missed | 4.5 |
| F17 | Section 3.1's list of registered sentences | **corrected**: item 40 (6) missed | 4.6 |
| F18 | Study-sheet duties: "Passages: 13 of them" | **corrected**: 17; 19 more if 37f's note is added | 4.7 |
| F19 | No `Amends:` trailer; id 9.167; 9.81 at 18,650; anchor unique | holds | 4.8 |
| F20 | Corrections C2, C3, C5, C6, C7 | hold | 4.8 |
| F21 | Owner quoted exactly; 3,443 characters; markers pair; three cells | holds | 5.1 |
| F22 | The draft fixes the map as f(x) = e x / (1 + (1 - e) x) | **refuted** (reads in O2) | 5.2 |
| F23 | O3 "noted and not read in" | holds, but "did not accept" is **corrected** | 5.3 |
| F24 | "two of 9.81's choices" | **corrected** | 5.4 |
| F25 | Session readings marked as such | **corrected**: four are stated as fact | 5.5 |
| F26 | The row's references resolve in the repository | **corrected**: the 8 December analysis is not in it | 5.6 |
| F27 | The draft's typed definition of an integrator node | **corrected** | 5.7 |
| F28 | Conventions of rows 9.157 to 9.166 | nits | 5.8 |
| F29 | "113 fragments checked, all 113 at the cited lines" | **corrected**: 5 citations are a line off | 1 |

## 1. The citations, checked strictly (F29)

design.md's own check, `cite_check_design.py`, looks for each quoted fragment in the cited lines **plus or minus two**,
and only for a quotation written right before its citation (111 of 190). Two stricter checks were run here:

- `refute_cites.py design.md` (output `refute_cites_output.txt`): every double-quoted string of 10 or more characters
  and every backtick string of 20 or more, paired with the first citation after it within 260 characters, looked for
  at the cited lines exactly. 152 quotations, 155 fragments: 122 at the exact lines, 4 only within two lines, 29
  elsewhere. Every one of the 29 was read: they are the checker's pairing artefacts (a citation written before its
  quotation, "LRE:30-31: "..."") or quotations of non-repository text (math.md, the prior report, CLAUDE.md).
- `refute_cites2.py` (output `refute_cites2_output.txt`): 136 explicit (path, lines, fragment) entries, covering
  those 29, the draft row's quotations, the CLAUDE.md quotations and the prior report's. 128 at the exact lines.

**Every quotation is in its file.** Five citations are a line off (none changes a reading):

| design.md citation | Fragment | Where it is |
| --- | --- | --- |
| MCS:9 (row 1) | "For an obligate complex it understates the loss" | MCS:8 |
| MCS:17-19 (row 5) | "redundancy and not a conjunction, so the split's additive reading is right there" | MCS:19-20 |
| PR:2234-2235 (C1) | "The graph build writes `stoichiometric_coefficient` on its reaction edges" | PR:2235-2236 |
| PR:3144 (C2) | "Only stable roots enter a prediction, and several stable states combine by noisy-OR" | PR:3144-3145 |
| LRE:34-35 (row "-", from repo map 2a) | "receive the response but do not pass it on" | LRE:35-36 |

Two quotations of OD:201 render the row's inner double quotes as single quotes ("option (a)'s 'at the nodes whose
mechanism saturates' would read 'on the edges whose binding step saturates'"; "is 'better handled by a different
control'"); the words are there (checked by grep). The quotation label "What this leaves owed" is at PR:3149, the
sentence quoted after it at PR:3153-3155, as cited.

## 2. (a) Operator assignments against the typed structure

### 2.1 F1, refuted: no `targets` edge reaches an `RCPT_` node, so row 8's SITE has no competitor to hold

- Row 8 puts "A competitor at the ligand's site ... in a SITE group with the ligand" at the `RCPT_` node and claims
  "N5/S19 where annotated (Z6: -0.818 against -0.900)"; section 2.1 says "**Closed at `RCPT_` nodes where the site
  is annotated**", and 2.3 repeats it.
- The build puts a [compound]'s effect elsewhere. A mechanism edge runs "from the [compound] node to each node the
  [compound] would otherwise be seeded on" (DEN:6-7), and `RCPT_` ids are made only in
  `neurotransmission_regulation.py` (`git grep RCPT` over `mechanistic_pathway_learning` and `experiments` finds no
  other file). The `RCPT_` node is fed by "the gene ... (member_of, +1) and so does its endogenous ligand outside the
  cell (activates, +1 ...)" (NTR:8-10), the gene being its protein after the split. So a receptor blocker lands on the
  receptor protein. It reaches `RCPT_` through `member_of`, which is row 8's **expression** FACTOR.
- Derived here (R6): with the build's placement, a blocker at occupancy 0.9 gives the protein -0.900 and `RCPT_`
  -0.900, whatever the site annotation says. The competitive value -0.818 (Z6) needs the competitor to be an in-edge
  of `RCPT_`.
- **What it would take**: either a mechanism edge routed to `RCPT_` for each annotated pair, which is a build change
  and per-pair structure (it meets (i) if sourced, and fails (ii)); or a SITE group spanning two nodes, which the
  template of 1.1 does not have. design.md section 8 lists "Which node a receptor-targeting [compound] is seeded on
  was not traced". The trace is here, and it removes the closure. Case 2's "does nothing without its orthosteric
  ligand" still holds in form at `RCPT_` (ligand -1 gives -1 whatever the expression; Z6), because it needs no
  competitor in-edge.

### 2.2 F2, corrected: a Complex can hold a curated alternative member, which ALL-OF would make required

- Row 7 applies "ALL-OF over member availabilities" to a Complex entity, with "One categorical per node" as the only
  annotation.
- The build adds an alternative member as a plain `member_of` edge into the same entity: "it joins every entity the
  primary member belongs to, as a member, and the two split the primary's edge weight between them"
  (CM:122-123), and "The pair is also a disjunction for the complex gate of decision 4.2: within an entity the two
  count as one member whose raw expression is the larger of theirs" (CM:133-134). The pair is told apart only by the
  curated table `docs/curated_alternative_members.csv` (CM:137) and `alternative_member_groups` (CM:151-157), not by
  relation or node kind.
- Derived here (R5, test share s = 0.2): losing the alternative gives -1.000 under ALL-OF (minimum or product),
  against -0.200 with the pair grouped as one member and -0.100 under the decided share sum.
- **Correction**: row 7 must take the alternative groups as an OR inside the ALL-OF. They are held per pair, so the
  correction meets (ii) as well as (i).
- **Related decision missed.** CLAUDE.md names 9.68's VAMP1 membership and 9.81 as the pair to be decided "each ...
  on an individual basis", and row 9.68 records "**Related to 9.81, and decided apart from it**", one reason for
  setting VAMP1's backup edge aside being that it "would put a state-dependent product inside the loop" (OD:188).
  design.md 3.6 item 6 lists row 7 as relating "to 4.2 and to 9.81's signed-AND ruling" only. It should also record
  the relation to 9.68, so the two can be read together. It must not treat either as precedent.

### 2.3 F3, corrected: Reactome entities are reaction species, so rows 7 and 10 overlap and leave in-edges unassigned

- Reactome reactants and products that are proteins, complexes or sets are `protein_entity` nodes `RCTE_<id>`
  (RI:563-571). Each reactant gets `substrate_of` into the reaction and each product `product_of` out of it
  (RI:591-596). PR:2426-2427 states it for complexes: "A complex is a `protein_entity` node that its members reach by
  `member_of` and that reaches reactions by `catalyzed_by`, `activates`, `inhibits` and `substrate_of`".
- The encoder derives `depletes_substrate` for **every** `substrate_of` edge, with no test of the source's node
  type (LRE:1226-1236). The docstring's "(metabolite -> reaction)" (LRE:52) describes the common case, not a check.
- So an entity can hold `member_of` (row 7), `product_of` and `depletes_substrate` in-edges at once. Row 7 names only
  `member_of`. Row 10, the only row with a form for flux in-edges, is typed to "`metabolite`-kind" pools. 1.1 says
  "Each in-edge belongs to exactly one group g of its target", but no row says which group an entity's flux
  in-edges join. Derived here (R8, test values): members (-0.5, 0), production +0.4, consumption +0.2 give -0.450
  (ALL-OF times a flux SUM), -0.500 (ALL-OF alone) and -0.075 (the decided share sum).
- **Correction**: the table needs a rule for an entity that is also a reaction species. Row 10's integrator typing
  should state that it leaves entity pools out (or include them). Whether a complex's level is its members'
  availability, a formation-consumption balance, or both **needs a Fable pass**. No count was possible: the v5 graph
  is not on disk (repo map section 0).

### 2.4 F4, corrected: the stoichiometric coefficient is held on Human-GEM edges only

- C1 is right that BPG writes `"stoichiometric_coefficient": abs(float(coefficient))` on Human-GEM edges (BPG:227).
- Reactome edges are added by `add_edge(source, target, relation, sign, evidence, weight=1.0, carried=None)`
  (RI:502-503), and only a carried row keeps "its stoichiometric_coefficient" (RI:508-509), and "Only a Human-GEM
  pore edge turned round to the flux at rest is re-added this way" (RI:509-510). Reactome participants are added as `add_edge(..., "substrate_of", 1.0,
  "Reactome")` (RI:593), the count in `reaction.reactants` discarded (`for species_id, _ in reaction.reactants`,
  RI:591). The loader fills an absent value with 1.0 (ED:724-725).
- So row 2's "(ii) yes; the exponent too" holds for Human-GEM reactions. For Reactome reactions (and the curated ones
  "added in the same form", RI:22), an exponent would need Reactome's counts carried by the build: a new per-edge
  value, though from the source. That meets (i) and fails (ii) strictly.

### 2.5 F5, corrected: a conductive pore reaction is read twice

- Ruled 9.112 construction (b): the conductance edge's "source is the reaction node, a knockout or blocker reaching it
  through `catalyzed_by`" (OD:232). R2 (row 11) reads that node's state as the pore's conductance change.
- Rows 1 to 4 make the same node catalyst x substrate FACTORs x regulation. Under `pores_and_clamped_pools` a pore's
  ions are its `substrate_of` and `product_of` participants "turned to the direction they flow at rest" (RI:23). So
  row 2 would scale the pore's conductance by its permeant ion pool's level, while the pool route already moves
  `VM_c` through the ion's reversal potential.
- **Correction**: the table must say which factors of a pore reaction R2 reads (for example, the catalyst and gating
  groups only). Which reading is physiological **needs a Fable pass**. Pores are typed by the build ("(d) pores are classified by GO", OD:232), so
  the distinction meets (ii).

### 2.6 F6 and F7, hold

- **F6.** The gene rule is a reaction attribute, `"gene_reaction_rule": reaction.gene_reaction_rule` (BPG:209). It
  reaches model time through `nodes.parquet` (`rewired_gene_reaction_rules(nodes, ...)`,
  `experiments/run_main_model.py:430-438`), though `ExperimentData` carries no rule field (ED:712-730). Building row 1
  therefore needs a loader change, which is engineering. Reactome reactions carry no rule (their catalysts are
  entities, RI:597-600), so row 1's ROUTES and ALL-OF apply to Human-GEM reactions only; Reactome 'and' sits in row 7.
- **F7.** `RCPT_` nodes are written with `"node_type": "protein_entity"` (NTR:65), the same kind as Reactome
  entities, so row 8 is selected by the id prefix rather than by node kind. The id is held, so this meets (ii). The
  table should say it uses the id.

## 3. (b) Per-edge quantities the assignments need

The owner: "It can't be a separate param per edge though obviously". The readings are the task's: (i) no new
**learned** parameter per edge; (ii) no new per-edge quantity **of any kind** beyond what the as-decided design holds
per edge.

### 3.1 F8, corrected: shares "from the weights" are per-edge numbers, and the held weights are 1

- Row 1 forms isozyme ROUTES with "shares from the weights", row 3 reads pi = W/e "from the weights", and row 10
  uses "weights pi/lambda". The (ii) column says "yes" for each.
- The held `weight` column is 1 on these edges. "weight is the edge's own strength ... It is 1 for every edge but
  the driving-force edges of the computed membrane-potential build" (RI:506-507). "Absent column, or an absent value
  in it, means weight 1" (ED:688-689). The `targets` magnitudes are the other exception (ED:691-692).
- With unit weights, the shares are equal. Row 1 is then the decided "1/k" reading (LRE:56). design.md itself says
  the readings are then "meaningless" (2.2, B6).
- With physiological shares, a rule 'A or B or C' has one share per gene, which means one number per `catalyzed_by`
  edge (derived here, R7: losing A gives -0.60 at shares (0.6, 0.3, 0.1), against -0.333 at equal shares). The
  production shares into a pool are likewise one per `product_of` edge.
- **Correction.** Under (ii) taken strictly, these are new per-edge sourced quantities. They are the same numbers
  prior O4's physiological weights would put into the decided sum, so they are not added by the operators. The
  operators make them a prerequisite (B6), and the (ii) column should say "yes with equal shares; physiological shares
  are per-edge values (O4)". Row 3's rho and row 10's lambda are per node, as written, and hold.

### 3.2 F9, corrected: e = H/(1 + H) keeps a node's headroom only under three conditions; Z10's example is refuted

design.md 1.4 and 5.2, and the draft row ("a node with one such edge gives it e = H / (1 + H)"), move a node's sourced
headroom onto its one saturable in-edge. Derived here:

- **(R1) Other in-edges must not rise.** With H = 1, e = 0.5 on the saturable edge and a linear in-edge at +0.5, the
  node reaches 1.5 (SUM) or 2.0 (product). At +2.0 it reaches 3.0 or 5.0. The node's sourced maximum then no longer
  bounds it.
- **(R2) The gain and the weight must act inside the map.** With the relation gain g and the edge weight w outside
  the map, w g f(x), the ceiling is w g H: 0.5 at g = 0.5, and 0.8 at g = 2.0 with w = 0.4. Inside, f(w g x), it stays
  H. Where the learned gain sits relative to the edge map is not registered or ruled.
- **(R4) The map must be Michaelis-Menten.** A Hill edge with coefficient n and ceiling H has f(-1) = -1 but slope at
  rest n H/(1 + H): 1.0 at n = 2 against 0.5. 37e registers that "A ligand-gated population's Hill coefficient is
  sourced and not assumed to be 1" (PR:3094-3095). So for exactly the nodes 37e gives a headroom, e = H/(1 + H) is
  wrong wherever n is not 1.
- **(R3) Z10's split example is refuted.** Z10 says "(0.875, 0.0)" gives the same node ceiling as (0.5, 0.75). But
  e = 0 is a silent edge (slope 0 at rest; R3: the node never moves through it), not a linear one. design.md 5.2 then
  offers "the ceiling goes to the edge of the binding step, the others stay linear". A linear factor (e = 1) has no
  ceiling, so that rule leaves the node unbounded (R3: 7,999,951 at inputs of 1e6). No split that keeps a product
  node at H leaves another factor free to rise.

**Correction.** State e = H/(1 + H) as holding for a node whose only rising input is that edge, with the gain inside
the map and a Michaelis-Menten form, and otherwise as the open question of how a node's headroom constrains its
in-edges. The registered per-node ceiling is otherwise not enforced (F13).

### 3.3 F10 and F11, hold

- **F10, reading (i).** Every learned quantity the rows use is per relation and channel (gains, option C's gain,
  OD:217), per relation type (37f (4)'s fallback), or already registered per pair or per [compound]: "The affinities
  are learned from the first build, inside their clamps" (PR:3187-3188); "an unsourced share is learned from the class
  median in log space with a per-[compound] offset" (PR:3306-3307), which is row 12's s_c when unsourced. None is new,
  and none is fitted edge by edge. design.md does not mention that row 12's s_c may be learned (37j) rather than
  sourced; this changes nothing under (i), since it is already registered.
- **F11, the grain table of 1.3.** It holds. F1 adds that for rows 8 and 14 a per-pair site annotation is not
  sufficient: the competitor must also be an in-edge of the node holding the site.

## 4. (c) Registration consequences

### 4.1 F12, corrected: 37f (4)'s "none where no ceiling exists" is tied to measurements, not to a ruling

- design.md 5.1 and the draft row argue that acceptance 2 is within 37f, because "(4) already gives none "where no
  ceiling exists"".
- 37f (4) reads: "a learned headroom per relation type as the fallback where no value is sourced, and none where no
  ceiling exists ..., so the nine populations sourced as unbounded get no ceiling, which is what their measurements
  say" (PR:3135-3138). Its "none" is for nodes whose measurements show no ceiling. For a node with nothing sourced,
  (4) registers the learned fallback.
- Integrator nodes have nothing sourced (design.md 5.3: lambda = 0 "**needs a Fable pass**"). So as written, (4) would
  give their flux edges a learned fallback, and the owner's "no saturation at integrator nodes" removes it by ruling.
- **Correction.** Acceptance 2 is defensible within 37f (1), which does not require saturation everywhere, but it
  narrows (4)'s default. The record should say so, and the dated note (c) of design.md 5.5 should then be part of the
  record rather than optional, or the owner should say it is not wanted. Whether that is an amendment or a note is the
  owner's to say.

### 4.2 F13, corrected: 37f (3) does not "stand as written" once the headroom only constrains edge constants

- The draft row says "37f (2) to (4) stand as written", and in the same sentence that a node's sourced headroom "now
  constrains the constants of its saturable in-edges".
- 37f (3) registers "a sourced upward headroom per node" (PR:3134), 37e defines it as "(maximum - rest)/rest"
  (PR:3090), and the as-decided diagram draws "Upward headroom per node (37e)" as an input to the solve
  (`docs/study_sheet_figures/05b_encoder_as_decided.png`). Read so, it is a ceiling on the node.
- Under edge saturation alone, the node's state can pass H wherever it has another rising in-edge (F9, R1). So (3)'s
  role changes, though no word of it does.
- **Correction.** Present the edge-constant reading as the session's reading, with its consequence (the node's
  maximum is no longer enforced). The alternative, a node ceiling kept beside edge saturation, is the owner's to rule
  on. The owner accepted saturation on the edge and said nothing about the node's headroom.

### 4.3 F14, corrected: item 42 (1) is treated inconsistently

- design.md 3.1 says item 42 (1), "h = P(sum_r gain_r S_r h + u)" (PR:4123-4124), is "**Amended** twice over" by the
  operators. 5.1 says per-edge saturation needs no amendment.
- But a per-edge map changes "S_r h" to a sum of w f_e(h_source), as much as a product of groups does. Item 42 (1)'s
  own text bounds it: "**In this build only**, the 0.9 gain clamp and the `normalisation` divisor stay", and "from the
  saturation commit on the solver does not assume uniqueness" (PR:4126-4130). Its formula is the round of the build
  before saturation, since no form of 37f's saturation is in it either.
- **Correction.** Either item 42 (1)'s formula describes the round only up to the saturation commit, in which case
  the operators need no amendment of it, only of 37f (1); or it is the decided round, and per-edge saturation changes
  it too. design.md should take one reading for both. Row 13's seed factor in place of "+ u" is the one change that
  item 42 (1) may own either way, since 37f says nothing about how u enters.

### 4.4 F15, corrected: 9.81's owed count 2 changes grain under the per-edge ruling

- 37f registers as owed before the build "Decision 9.81's four counts" (PR:3153-3155). Count 2 is "per candidate
  operator, the (perturbation, node) pairs at which it fires" (OD:201).
- `experiments/measure_saturation_counts.py:20-25` implements count 2 with 37f's operators: the floor, and "the sourced
  upward headroom per node, firing where the state is above the node's headroom".
- Under saturation on the edge, the ceiling's firing is per edge. design.md 5.6 item 4 treats this as a stale comment
  to fix in the recording commit.
- **Correction.** It is also the definition of a registered owed count. The draft row should say that count 2's
  saturation operator becomes edge-level, or name that as open for the owner. The headroom part of the script then
  measures something the decided design no longer does.

### 4.5 F16, corrected: 9.81 note (3) also excludes `targets` and `binds`, and its fallback line is superseded

- The draft row: "An edge with no binding step stays linear (e = 1), as note (3) lists for `encodes`,
  `regulates_transcription_of`, `member_of`, `product_of` and `driving_force`". All five are in note (3), checked in R9.
- Note (3) also says: "Drug `targets` and `binds` already saturate through occupancy at the input (amendment item
  29)" (OD:201). A `targets` edge has a binding step. By the draft's own test it would saturate a second time, on top
  of item 29's occupancy.
- **Correction.** Name `targets` and `binds` as staying linear for that reason, or leave the list to the owner.
  Whether protein-protein `binds` edges belong with occupancy is note (3)'s claim, not a ruling.
- Note (3) also says "unannotated edges keep the relation's shared linear gain". 37f (4), registered later (23
  November against 6 November), gives them a learned headroom per relation type instead. The draft follows (4),
  which is right, but it cites note (3) for one list without saying that this line of the same note is superseded.

### 4.6 F17, corrected: item 40 (6) restates 37f (1) to (6)

- "37f (1) to (6) stand: saturation, the floor, the headroom and its fallback, the clamp removed, and the bottleneck
  and pH ceiling inside the loop" (PR:4054-4055).
- design.md 3.1 does not list it. Any note or amendment made to 37f (1), (3) or (4) (F12, F13, the operators) also
  bears on this sentence.

### 4.7 F18, corrected: the study-sheet entries flagged

- `configs/study_sheet_diagrams.json` declares 9.81 in 10 diagrams and **17** passages. design.md 5.6 item 3 says 13
  passages.
- If design.md's optional note (c) is added to 37f, the item's fingerprint changes too. Item 37f is declared by 10
  diagrams and 19 passages (`depicts.items`), all of which `tests/test_study_sheet_diagrams_current.py` would then
  flag. design.md does not say so.
- The as-decided encoder diagram (20cf5467-e80b, `05b_encoder_as_decided.png`) reads "Inside: soft saturation
  (Michaelis-Menten or Hill), floor at -1 for every node" and "Inside: headroom, sourced per node, learned per
  relation type where unsourced". It does not place the map on the node's sum, so the ruling adds to the diagram
  rather than contradicting it. F13 bears on its "Upward headroom per node (37e)" box.

### 4.8 F19 and F20, hold

- **No `Amends:` trailer.** "The rule id must appear in configs/registered_rules.json"
  (`experiments/generate_amendment_history.py`, docstring); RR has no key for 37f's saturation, floor or headroom.
  Commits `d2e746db` (item 40) and `8e3c6b27` (item 42) carry no `Amends:` line, read with `git log -1 --format=%b`.
- **Id 9.167.** CLAUDE.md's command, run over every local ref without the fetch (the worktree is read only), gives
  9.166 as the highest, as design.md says. The committing session must fetch and read it again.
- **9.81's length and anchor.** 18,650 characters; `LINE_LENGTH_CEILING = 19_000`
  (`tests/test_decision_log_integrity.py:28`), measured with `len(line)` as the test does. The anchor `moves the
  withdrawal to the commit that puts saturation inside the loop. |` occurs once, at the end of the status cell. The
  pointer adds 119, giving 18,769 (R9).
- **C2, C3, C5, C6 and C7 hold.** Case 9 is NI:31 and case 10 NI:32 (`grep -n '^| [0-9]* |'`). Item 40 (5) "replaces
  37f's noisy-OR over every stable state found" (PR:4045-4046), though 37f's own text still carries the replaced
  sentence (PR:3144-3145). C1 holds for Human-GEM only (F4).

## 5. (d) The draft decision record (`draft_row_9_167.txt`, design.md 5.5)

### 5.1 F21, holds: the mechanics

R9, using the regular expressions of `tests/test_decision_log_integrity.py`:

- the row is 3,443 characters;
- it holds 14 emphasis markers, which pair;
- it has three cells and parses as id 9.167;
- the owner's acceptance, "Per edge saturation and no saturation at integrator nodes makes sense. Those are
  accepted.", is quoted exactly, and so is "It can't be a separate param per edge though obviously";
- every other quotation in the row is in OD:201 or in PR.

### 5.2 F22, refuted: the row fixes the map's form, which the owner did not rule

- **What the row says.** "A saturable edge carries the map of 9.81 note (2), f(x) = e x / (1 + (1 - e) x)." That is
  the Michaelis-Menten form.
- **Why it reads in a choice.**
  - 37f (1) registers "soft (Michaelis-Menten or Hill)" (PR:3132-3133), and the row quotes it two sentences earlier.
  - The prior analysis lists the form as its own open choice, O2, "Michaelis-Menten; Hill; the pilot's stand-in".
  - 37e registers that "A ligand-gated population's Hill coefficient is sourced and not assumed to be 1"
    (PR:3094-3095).
  - OD:201 does not mention Hill at all (R9).
- **What it leaves wrong.** The owner accepted where the map acts, not its form. The row's parenthesis "(a node with one
  such edge gives it e = H / (1 + H))" holds only for Michaelis-Menten (R4).
- **Correction.** "A saturable edge carries a soft map, Michaelis-Menten or Hill as 37f (1) registers; its form (open
  choice O2 of the analysis) is not ruled. For a Michaelis-Menten edge, f(x) = e x / (1 + (1 - e) x) (9.81 note (2))."

### 5.3 F23: O3 is not read in (holds), but "The owner did not accept that" is a reading too (corrected)

- The row does not read O3 in. It says "**Not ruled with it**: exact adaptation also needs the loop's gains to reach
  one (open choice O3 ...)". That holds.
- **Why "did not accept" is itself a reading.** The row goes on to say "The owner did not accept that, and it stays
  open", which can be read as a refusal. The owner said nothing about it. The analysis's own summary joined the two
  halves into one bullet, "no saturation at integrator nodes with gains allowed to reach one, which gives exact
  adaptation" (`settle_point_decided_1208/report.md`, section 0). The owner's words repeat its first half. Whether
  they meant the whole bullet is not known.
- **Correction.** "The owner's words name the integrator half and not the gain range that the analysis's summary
  joined to it (O3); whether the acceptance covers the gain range is asked of the owner."
- **The same goes for the floor.** The prior B3 leaves "Whether an integrator must cross the floor at -1 needs a Fable
  pass", and the row keeps "the floor at -1 for every node" for integrators without saying so (F27).

### 5.4 F24, corrected: "two of 9.81's choices"

- Row 9.81 names no integrator node and no adaptation, except "receptor adaptation" among the inventory's cases
  (searched in OD:201).
- Saturation on the edge is 9.81's choice: option (a) and note (3). No saturation at integrator nodes is the first
  half of the analysis's B3, which it keyed to "Choices O2 and O3".
- The headline should say "two choices left open by 37f's saturation", or name each source.

### 5.5 F25, corrected: four session readings are stated as consequences of the ruling

1. "a node's sourced headroom, which now constrains the constants of its saturable in-edges". This is the session's
   reading, and it changes what 37f (3) does (F13). As written, it sits inside "37f (2) to (4) stand as written".
2. "An edge with no binding step stays linear (e = 1), as note (3) lists ...". Note (3) is "the session's reasoning on
   Opus ... not research" and unruled. design.md 5.2 itself says that confirming its list "**needs a Fable pass**",
   and the row leaves out note (3)'s `targets` and `binds` (F16).
3. "The owner's "It can't be a separate param per edge though obviously" bears on this". The owner said it of the
   aggregators. Applying it to the saturation constants is the session's inference. The row should say "the session
   reads it as bearing on this; the owner said it of the non-sum aggregators".
4. "the owner's question in the same message". The task relays the acceptance, then "Then asked: ... and, at once:
   ...". Whether that was one message is not known here, so "in the same exchange" is safer.

The question itself is paraphrased ("whether the nodes that sum where physiology multiplies or divides may take non-sum
operators") rather than quoted: "So what about letting those errant aggregators be non-sum-based (multiply, divide,
etc)?" Recent rows quote the owner's question (9.162: "The owner, reconsidering the trained task: "I'm thinking to
switch tasks ...""). The quotation should replace the paraphrase.

### 5.6 F26, corrected: the row cites an analysis the repository does not hold

- **What the row cites.** "The owner, on the open choices of the settle-point analysis of 8 December 2026" and "open
  choice O3 of the 8 December analysis".
- **Not in the repository.** `git grep -i` for "settle-point", "settle point analysis", "settle_point_decided" and
  "open choice O" over `docs` and `configs` finds nothing. The analysis is
  `settle_point_decided_1208/report.md` in the session's scratchpad.
- **The convention.** Recent rows name a committed path for what they rest on: 9.164
  (`docs/drafts/v5_blockers_for_the_owner_2026-12-06.md`), 9.162 and 9.166 (`docs/records/2026-12/...`).
- **Correction.** Commit the analysis, or its open-choice table, as a record and cite its path. Or drop the key "O3"
  and keep the words.

### 5.7 F27, corrected: the typed definition of an integrator node

- **The draft's definition.** "an integrator node is a pool whose every sink is in the graph, typed as a
  metabolite-kind node with a consumption in-edge (`depletes_substrate`, or `changes_ion_pool` or `changes_redox_pool`
  at -1)".
- **Two different things.** That definition joins:
  - a fact per node, that the pool has no sink outside the graph (lambda = 0), which design.md 5.3 says "**needs a
    Fable pass**";
  - a typed test, which cannot decide that fact.
- **The typed test is too wide.** `depletes_substrate` is derived for every `substrate_of` edge (LRE:1226-1236). So
  the test admits every substrate metabolite, the currency metabolites included, since they "receive the response but
  do not pass it on" (LRE:35-36).
- **The typed test is too narrow.** It leaves out entity pools (F3).
- **Correction.** "typed candidates are metabolite-kind nodes with a consumption in-edge (currency nodes excluded);
  which of them have every sink in the graph needs a Fable pass". Also note that the floor at -1 still applies at
  them (5.3).

### 5.8 F28, nits of convention (rows 9.157 to 9.166, read at OD:267-276)

- **The dated-addition form.** OD writes "**Added <date>:**" 10 times and "**Added <date>**:" 4 times (R9). 9.81's
  own latest is "**Added 8 December 2026:**". The pointer should use the majority form.
- **A continuation row.** 9.159 opens "This row continues 9.158, whose row is at the line-length ceiling of
  `tests/test_decision_log_integrity.py`". 9.167 exists for the same reason (350 characters left in 9.81), and could
  say so.
- **The status cell.** Recent status cells start plainly ("ruled 7 December 2026; ...", "ruled 6 December 2026: ...;
  open: ..."). 9.81 uses bold, so either form is accepted. The status parser reads only "**nothing owed**"
  (`mechanistic_pathway_learning/documentation.py:440-448`), so the bold form is safe.
- **The headline.** Recent headlines end "(the owner, <date>)." (9.163, 9.164, 9.165, 9.166).

## 6. What to change in design.md and the draft, by place

| Place | Change | Finding |
| --- | --- | --- |
| 0, 1.2 row 8, 2.1 (N5), 2.3 | Withdraw "closed at `RCPT_` nodes where the site is annotated". The competitor would need an in-edge at `RCPT_` (a build change, per pair) | F1 |
| 1.2 row 7, 1.3 (e), 3.6 item 6 | ALL-OF takes the curated alternative groups as an OR; record the relation to 9.68 (OD:188) | F2 |
| 1.1, 1.2 rows 7 and 10, 1.3 | Add a rule for an entity that is also a reaction species; say row 10 leaves entity pools out or include them; Fable question | F3 |
| 1.2 row 2, 1.5 C1 | The exponent meets (ii) for Human-GEM edges only; Reactome counts are not carried (RI:591-593) | F4 |
| 1.2 rows 2 and 11 | Say which factors of a conductive pore reaction R2 reads; Fable question | F5 |
| 1.2 rows 1, 3, 10, column (ii) | "yes with equal shares"; physiological shares are per-edge values (O4) | F8 |
| 1.4, 5.2, Z10, draft (1) | e = H/(1 + H) only with one rising input, gain inside the map, Michaelis-Menten; drop the "(0.875, 0.0)" and "others stay linear" example | F9 |
| 5.1, draft (2) | Acceptance 2 narrows 37f (4)'s default (its "none" is by measurement); the 37f note is then not optional, or the owner says so | F12 |
| 5.1, 5.2, draft (1) | 37f (3) does not "stand as written": mark the edge-constant reading as the session's; ask about a node ceiling beside edge saturation | F13 |
| 3.1 | Treat item 42 (1) alike for per-edge saturation and operators | F14 |
| 3.1, 5.6 item 4, draft | 9.81's owed count 2 changes grain (edge firing); say so in the record | F15 |
| draft (1) | Name `targets` and `binds` (note (3): already saturated at the input); say note (3)'s linear-gain fallback is superseded by 37f (4) | F16 |
| 3.1 | Add item 40 (6) (PR:4054-4055) | F17 |
| 5.6 item 3 | 17 passages declare 9.81; 10 diagrams and 19 passages declare 37f if note (c) is added | F18 |
| draft (1) | Do not fix the map's form; O2 stays open | F22 |
| draft (2) | "The owner's words do not name the gain range (O3) ...; asked"; note the floor at integrators | F23, F27 |
| draft headline | Not "two of 9.81's choices" | F24 |
| draft | Mark the four readings of 5.5; quote the owner's question | F25 |
| draft | Cite a committed path for the 8 December analysis, or drop "O3" as a key | F26 |
| draft (2) | Typed candidates (currency excluded), lambda = 0 by a Fable pass | F27 |
| draft and pointer | "**Added 9 December 2026:**"; a continuation sentence as in 9.159; "(the owner, 9 December 2026)" | F28 |
| 1.2 rows 1, 5, 7b, 2.2 rows; C2 | Line numbers: MCS:8, MCS:19-20, PR:2235-2236, PR:3144-3145, LRE:35-36 | F29 |

## 7. Checks run (all with `python -I`, exit 0, in this folder)

- `refute_cites.py design.md` -> `refute_cites_output.txt`: the strict, exact-line pairing check (section 1).
- `refute_cites2.py` -> `refute_cites2_output.txt`: 136 explicit exact-line checks, 128 exact, the other 8 read
  (section 1).
- `refute_checks.py` -> `refute_checks_output.txt`:
  - R1: other rising inputs pass H;
  - R2: gain and weight outside the map;
  - R3: Z10's silent edge, and "linear" leaves the node unbounded;
  - R4: Hill slope against ceiling;
  - R5: the curated alternative under ALL-OF;
  - R6: the compound on the protein against the SITE at `RCPT_`;
  - R7: 'or' shares are per edge;
  - R8: the entity with flux in-edges;
  - R9: the draft row's guards, quotations and conventions, and the pointer's length.
- Repository reads by `grep`, `sed` and `git log` at `666599cc`, recorded step by step in
  `refute_design.progress.md`. The repository is unchanged (no fetch, no edit, no branch).

## 8. Not established, and what was tried

- **How many entities are reaction species, and how many complexes hold a curated alternative (F2, F3)?** No count
  was taken: the v5 graph is not on disk (repo map section 0). The curated table `docs/curated_alternative_members.csv`
  was not counted against entities here.
- **Where the relation gain sits relative to an edge map (F9, R2).** It is not stated in 37f, items 40 and 42, or
  9.81 as read here. It is open.
- **The owner's meaning** of "no saturation at integrator nodes" with respect to the gain range and the floor (F23,
  F27). The owner's words are only in the task text.
- **Whether `binds` between proteins belongs with occupancy (F16).** That is note (3)'s claim. It needs a Fable pass if
  it is relied on.
- **Fable questions added by this pass** (none answered here):
  - F3: whether a Reactome complex's level is its members' availability, a balance of its formation and consumption,
    or both;
  - F5: which factors of a conductive pore reaction are its conductance;
  - F2: whether every curated alternative member is a disjunction inside every entity of its primary.
