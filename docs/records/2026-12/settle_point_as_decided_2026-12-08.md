# Would the as-decided settle point be the physiological one?

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The synthesis of the session's second answer to the owner's settle-point worry, made after the
> owner's reply of 8 December 2026 (21:58 UTC) to the first (`settle_point_as_built_2026-12-08.md`): "As for your
> analysis: ignore the gain per relation issue that's not what I mean. For the build loop, you criticized the wrong
> version. I'm talking about the as-decided one but I think the conclusion is the same. As for the registered test, I
> would argue that a better fit to the true physiology is what's needed for the task." Six passes, all filed here: three
> analyses (`settle_point_as_decided_2026-12-08_departures.md`, `settle_point_as_decided_2026-12-08_open_choices.md` and
> `settle_point_as_decided_2026-12-08_held_out.md`), two checks of them (`settle_point_as_decided_2026-12-08.check.md`,
> adversarial, and `settle_point_as_decided_2026-12-08.check_completeness.md`), and this synthesis.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 21).
>
> **Checks.** It keeps what survived the two checks of its sources, both on Opus 5.5 the same night. The adversarial
> check found 156 of 160 quoted fragments at their lines and every number reproduced except where its section 6 says; of
> the 26 departures it held 11, partly held 12 and refuted 3 (D18, D20 and D25); of the 19 open choices it held 15 and
> partly held 4, and it found the open-choices report's "not structural" headline does not hold against the registered
> text; of the 16 held-out items it held 8 and partly held 8. The completeness check found nine departures missing (N1
> to N9). No pass checked this synthesis itself. Its numbers are recomputed by its own
> `settle_point_as_decided_2026-12-08/synthesis_checks.py` (S0 to S24), and its citations were re-read (135 of 144
> fragments at the cited lines, the other 9 a line or two away).
>
> **Since.** At 01:44 UTC on 9 December 2026 the owner accepted two of the open choices this report lists: "Per edge
> saturation and no saturation at integrator nodes makes sense. Those are accepted." That acceptance is recorded in
> `docs/open_decisions.md` separately from this filing (drafted as row 9.167), and the analysis it led to is
> `non_sum_aggregators_2026-12-09.md`. The other questions of section 5 had no answer from the owner as of 16:40 UTC on
> 9 December 2026, by the session's own inventory of what stayed open.
>
> **Paths and words.** Names of the session's scratch directory name its working copy, which is not kept.
> `settle_point_1208/` is filed as `settle_point_as_built_2026-12-08*`: `inventory.md` as
> `settle_point_as_built_2026-12-08.md`, `definition.md` as `settle_point_as_built_2026-12-08_definition.md`,
> `history.md` as `settle_point_as_built_2026-12-08_history.md`, `refute_evidence.md` as
> `settle_point_as_built_2026-12-08.check_evidence.md` and `refute_counter.md` as
> `settle_point_as_built_2026-12-08.check_counter.md`. In this folder, `departures.md`, `open_choices.md` and
> `held_out.md` are filed as `settle_point_as_decided_2026-12-08_departures.md`,
> `settle_point_as_decided_2026-12-08_open_choices.md` and `settle_point_as_decided_2026-12-08_held_out.md`; `refute.md`
> as `settle_point_as_decided_2026-12-08.check.md`; `completeness.md` as
> `settle_point_as_decided_2026-12-08.check_completeness.md`; `report.md` as `settle_point_as_decided_2026-12-08.md` and
> `synthesis.progress.md` as `settle_point_as_decided_2026-12-08.progress.md`; each other `*.progress.md` beside its
> report; and every script, its output and the citation lists (`*.py`, `*_output.txt`, `*.out`, `*_cites*.txt`) under
> `settle_point_as_decided_2026-12-08/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at `666599cc` (on `main`), and line numbers are that commit's. Several of its
> scripts name the session's worktree or scratch folder by absolute path; to run one again, point those paths at a
> checkout of the commit read and at the work folder. Where a quotation of the repository reads "[compound]", the
> repository has the word the owner asked replies not to use; the pass says so in its header.

Synthesis for the owner. Opus 5.5, 8 December 2026. This is not research: no literature or web page was read, and
nothing physiological is asserted from memory. Every statement is one of three kinds:

- a reading of the repository, cited as path:line with a short quotation;
- mathematics derived here, marked "derived here" and checked numerically (check ids S0 to S24 refer to
  `synthesis_checks.py`, output in `synthesis_checks_output.txt`; other ids name the sibling reports' checks);
- an item marked "needs a Fable pass".

**What was read.** The worktree `record-answers-1208` at HEAD `666599cc`, read only and unchanged. The five reports
of this workflow in this folder: `departures.md`, `open_choices.md` and `held_out.md`, and the two checks of them,
`refute.md` and `completeness.md`. Every repository citation used below was re-checked at its line
(`synthesis_cites.py` with `synthesis_cites.txt` and `synthesis_cites2.txt` to `synthesis_cites5.txt`: 135 of 144
fragments at the cited lines, the other 9 present a line or two away or split by a line break or a comment marker;
the cited lines below are the corrected ones).

**Abbreviations.** PR `docs/preregistration.md`; OD `docs/open_decisions.md`; SS `docs/study_sheet.md`; LRE
`mechanistic_pathway_learning/models/linear_response_encoder.py`; ER `mechanistic_pathway_learning/models/exposure_ramp.py`;
DEN `mechanistic_pathway_learning/graph/drug_entry_nodes.py`; CP `mechanistic_pathway_learning/evidence/combined_perturbations.py`;
BCP `experiments/build_combined_perturbations.py`; RMM `experiments/run_main_model.py`; RR `configs/registered_rules.json`;
TS `mechanistic_pathway_learning/evaluation/target_held_out_split.py`. Quotations keep the repository's text, except
that the word the owner asked not to be used is written "[compound]".

**Scope, as the owner set it.**

1. One gain per relation, and every parameter-count or dimension-count argument, are left out.
2. Only the as-decided design is analysed: amendment items 37f, 37g, 37h, 37k, 40 and 42 of PR; rows 9.81, 9.112,
   9.118, 9.138, 9.153, 9.157 and 9.158 of OD; the study sheet's as-decided passages. Row 9.107 (a) is read too,
   because it puts combined perturbations into the confirmatory loss by default (OD:227).
3. The owner's view that "a better fit to the true physiology is what's needed for the task" is section 3.

**What "perfect" means here.** Every node and edge is present and right. Every weight the decided form lets one set
edge by edge is at its physiological value. Every learned parameter is at the value that best matches the physiology
within the decided form, including the choices the registration leaves open. A registered rule that fixes a form or a
weight (for example 9.112's construction of the membrane-potential row, or the currency rule) is kept, because it is
part of the decided design. Whether the owner's "graph perfectly constructed" overrides such rules is theirs to say
(section 5, item 1).

**What "the physiological settle point" means here.** The steady state the body reaches under the same sustained
perturbation, from the same reference state.

## 0. The answer in brief

**The owner's conclusion holds for the as-decided design.** On the registered text as it stands, a perfect graph and
perfect parameters would still not give the physiological settle point. "The conclusion is the same" is right.

**Where it comes closest.** Near rest, with small perturbations, the design can match physiology. Derived here
(S0): any linear steady-state response in which every node has a decay of its own can be written exactly as
(I - G)^-1 u, with G nonzero only on the graph's edges. So with every edge weight at its physiological value, the
decided round gives the physiological answer to first order. Even near rest, four kinds of exception remain:

- nodes with no decay of their own (conserved pools), which need a loop gain of exactly one that the registered
  stability test refuses;
- quantities the design averages or holds that physiology lets interact (the shared pool's equal-weight mean, cell
  classes that share one routing, pools held at rest, one clearance state for every compound, one structure for every
  perturbation);
- plasma binding's effect under constant dosing, which is zero if elimination acts on the free form while the
  decided edge moves the free level;
- stability judged at equal response rates, which can misread even rest.

**Away from rest, three properties keep it apart, whatever the parameters.**

1. **A node adds, then bends.** Each node is one sum of its inputs passed through one bending function. Physiological
   steady states multiply and divide: a rate is enzyme times a substrate term, and a membrane potential is a
   conductance-weighted average. No bend, weight or gain turns a sum into a product. Example (S1): enzyme up 50 per
   cent with substrate down 50 per cent gives a rate change of -25 per cent, and so does the mirror case. The decided
   node gives 0 for both with the physiological slopes, and no setting of its parameters gives -25 per cent for both.
2. **The state is chosen by rules, not by rates and history.** Where several stable states exist, the model picks by
   equal response rates, one slow rise from rest and its solver. The body picks by its true rates and its history.
3. **Some things are fixed that physiology lets move.** The occupancy split is computed before the loop. Ion state is
   read at resting pH and gating at -72.6 mV. Cell classes share one routing. Nodes are well mixed. The structure is the
   same for every perturbation. Only the subthreshold steady state is claimed.

**What open choices can fix.** Some earlier-listed departures close under options the registration leaves open:

- saturation on each edge rather than on the node's sum, which makes a single channel's block exact;
- no saturation at integrator nodes with gains allowed to reach one, which gives exact adaptation;
- where the bottleneck and the pH gate act;
- occupancy recomputed at each ramp level.

The core departures need amendments: a product form inside the loop, a clamp for a complete loss, sourced response
rates and more than one history.

**On the owner's third point.** It holds for the registered task wherever a settle-point error belongs to one
perturbation, differs between the members of a module, or sits in something only held-out perturbations use. Fitting
cannot absorb those, and item 25's split is built to produce them. It holds fully for the project's purpose, which
reads the state and the modules. It needs three qualifications:

- the held-out label score does not need errors that are uniform over a module's members to be right;
- a better physiological fit does not guarantee a better label score, and the score cannot detect one;
- nothing registered measures physiological fit today (the one built check is switched off).

## 1. The departures that survive

Each entry gives a one-line statement, a small worked example (test values, not physiology), the kind of error, and
whether fitting can absorb it for a perturbation held out of training whole. "Absorbed" is the secondary question
(section 3 explains why). The sibling reports give longer derivations; their keys (D1 to D26, the open choices C1 to
C19, the missing items N1 to N9) are given in brackets so each entry can be traced.

The decided round, for reference: "h = P(sum_r gain_r S_r h + u), P being the extracellular pool's mean and the presence
mask" (PR:4123-4124), with "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill)" and "a floor at -1
for every node" (PR:3132-3134).

### 1a. Structural in what is registered

**A1. A node is one sum through one bend, so a steady state that multiplies or divides cannot be represented.**
[D1, D4's node part, C15; D2 and N5 are instances]

- **Why (derived here).** For a node F = N(a x + b y), the ratio of its two slopes, F_x/F_y, is a/b at every state.
  For a product (1 + x)(1 + y) - 1 the ratio is (1 + y)/(1 + x), which changes with the state. A sum of per-edge
  bends, f1(x) + f2(y), has no cross term, and the product has one. A bend applied over edge bends, N(f1(x) + f2(y)),
  is exact only when N is exponential and the edge bends logarithmic (refute R1; S1), and neither is Michaelis-Menten
  or Hill.
- **Worked example (S1).** A rate is enzyme times a substrate term. Enzyme +50 per cent with substrate -50 per cent
  gives (1.5)(0.5) - 1 = -0.25. Enzyme -50 per cent with substrate +50 per cent also gives -0.25. A decided node with
  slopes a and b at rest gives N(0.5a - 0.5b) and N(-0.5a + 0.5b). Matching both forces a = b, and then N(0) = -0.25,
  while a node at rest must give 0. So no setting matches. With the physiological slopes (a = b = 1) the decided node
  gives 0 for both.
- **Registered.** 37f adds no product term: "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill)"
  (PR:3132-3133). Decision 9.81's review: "a product of two states has no 1-Lipschitz bound" (OD:201). Case 9 was
  ruled as "the linearisation of the conjunction at rest" (OD:217). The study sheet: "A pure PAM does nothing without
  its orthosteric ligand: a product, not a sum" (SS:368). The only product inside the decided loop is the pH gate
  (B4).
- **Kind.** Size away from rest, second order near rest. Sign where the two factors move in opposite directions.
- **Held out whole.** Not absorbed: the size depends on how far that perturbation moves both factors. At most partly,
  for small perturbations through cones that training shares.
- **Instances in the registered text.**
  - *A complete loss inside a loop* [D2]. A knocked-out enzyme enters as an additive input (PR:4123; the seed is "−1
    for a loss", SS:56), and the reaction's own substrate loop undoes part of it. Derived here: y_v = -1/(1 + e d),
    against an exact -1 (S2): -0.5525 at e = d = 0.9, -0.917 at e = d = 0.3, -0.787 at e = 0.9, d = 0.3. The
    attenuation differs reaction by reaction, so it reorders knockouts. The floor at -1 does not bind at -0.55. A clamp
    at -1 would be an amendment, since the additive input is registered (refute, C4).
  - *Quantities computed before the loop* [N5]. "occupancy can be a per-[compound] input weight computed before the loop"
    (SS:371). Against an endogenous agonist the block is smaller than the occupancy: input -0.900, exact change of the
    agonist's occupancy -0.818 (S19). Also registered as fixed: "The state dependence of the binding is a stated limit"
    (PR:3278); "ion state is taken at the compartment's sourced in vivo pH" (PR:3308), though 37f (6) makes pH a state
    of the loop; and a ceiling cut to "the share of the population that can open without first hyperpolarising"
    (PR:3096-3097), read at -72.6 mV (PR:3092), though the membrane potential is a state of the loop. Completeness
    check K6 gives numbers for each.
  - *Two compounds at one site* [N4 (a)]. Built: "the node then carries the sum of their signed magnitudes"
    (BCP:99-100). With affinity ratios 9 and 4, summed occupancies give 1.70; joint occupancy is 0.929 (S18).
    Combined perturbations enter "the confirmatory loss by default" (OD:227).
  - *Several conductances changing at once* [D3]. The membrane potential is a conductance-weighted average. With one
    channel fully blocked and another half blocked (test values), the exact change is 60.57 mV, the sum of exact
    single-channel edge maps 65.54 mV and the linearised row 10.82 mV (S3). The shunt is not carried: "no edge into a
    scalar `VM_c` represents it" (OD:232).

**A2. A steady-state dependence whose sign changes with the state cannot be represented.** [D7, state-dependent part]

- **Why (derived here).** With an increasing bend N and a fixed sign on each edge, dPhi_i/dh_j = N'(s_i) W_ij keeps the
  sign of W_ij at every state.
- **Worked example (S24).** A relation y = x - x^2 gives +0.19 at x = 0.25 and -0.75 at x = 1.5. Any y = N(w x) has the
  same sign at both.
- **Exception.** The pH gate is non-monotone in the proton node by construction (w = exp(-(dpH/width)^2), SS:221).
- **Kind.** Sign. **Held out whole.** Not absorbed: the level at which the sign turns is set by that perturbation's
  input.
- **Dropped half.** D7's other half, one learned sign shared by all `binds` edges ("the learned gain carries the sign",
  LRE:1262-1264), is the one-gain-per-relation issue the owner excluded.

**A3. The floor at -1 on every node forbids a net flux from reversing.** [D8]

- **Worked example (S4).** Net flux v = v_f - v_r with v_f = 2. If v_r goes from 1 to 3, the net flux goes from 1 to
  -1, a fractional change of -2. The floor is at -1.
- **Registered.** "a floor at -1 for every node" (PR:3133-3134). Against it, item 27: "A perturbation can drive a
  reversible reaction backwards" (PR:2143-2144). The code says the reaction "runs in reverse against its baseline"
  (LRE:125-131). The two conflict if reversal means the net flux changes sign, and not if it means a negative
  deviation. That reading is the owner's (section 5).
- **Kind.** Sign of the net flux and size. **Held out whole.** Not absorbed.

**A4. Expression enters as one positive number per node, so cell classes cannot differ in routing.** [N1; D9's
bottleneck part]

- **Registered.** One adjacency S for every lane; "inside the loop the classes differ only in their learned
  per-channel gains ... The rule therefore conditions the magnitude of a class's response on its expression and no
  longer conditions the route" (LRE:349-353; SS:244). The bottleneck is "b = max over routes of min over nodes", moved
  inside the loop by 37f (SS:220). "no per-node scalar can hold a different minimum for each" (LRE:340-342). The rule,
  `limiting_step`, is the code default (LRE:731) and has no entry in RR; it is as-decided through SS:220 and SS:244.
- **Worked example (S23; gains set aside, as the owner asks).** A node T has an activating input X and an inhibiting
  input Y from one upstream node. In class A, X is expressed at 0.8 and Y at 0.2; in class B the reverse. Weighting
  routes by expression gives +0.60 in A and -0.60 in B. The decided form gives b (w_X - w_Y) with b > 0 and shared w,
  so the sign is the same in both classes.
- **The max-min rule itself** (derived here, under a premise that needs a Fable pass: each step's throughput scales
  with its expression). Two steps in series each limited to 0.5 give 0.25 as a product; the rule gives 0.5. Two
  parallel routes of 0.4 each give 0.8 as a sum; the rule gives 0.4.
- **Kind.** Sign, size and rank across classes. **Held out whole.** Not absorbed.

**A5. The pool shared between cell classes is an equal-weight mean of each class's copy.** [D10, C18]

- **Registered.** "P being the extracellular pool's mean" (PR:4123-4124); `.mean(dim=2` (LRE:1881-1887).
- **Worked example (S5).** Class A supplies 90 per cent of a pool's turnover and class B 10 per cent. A's release falls
  by half. With linear clearance the pool falls by 45 per cent; the equal-weight mean gives 25 per cent.
- **Open part.** Whether the mean is taken before or after the bend is not stated. Under saturation the order changes
  the size: lane sums (2, 0) give 0.482 for the mean of bent values, 0.762 for the bend of the mean and 0.947 for a
  0.9/0.1 turnover-weighted sum (departures C6, reproduced by refute).
- **Kind.** Size. **Held out whole.** Not absorbed: turnover shares differ from pool to pool.

**A6. Feedback through a node held at rest is cut.** [D11, corrected]

- **Registered.** "a currency node's outgoing edges are dropped" (PR:1749); currency metabolites "receive the response
  but do not pass it on" (LRE:35-36). The outside ion pools are kept as inputs at weight 0 at the steady-state readout
  (OD:232, ruled 7 November 2026).
- **Worked example (derived here).** A negative loop of gain -0.5 through a held node: with the loop, x = u - 0.5x, so
  x = 0.667u; cut, x = u.
- **Kind.** Size; sign where the cut loop dominated. **Held out whole.** Not absorbed.
- **Corrected.** The earlier "symptoms do not feed back" is dropped: under a perfect graph a symptom's physiological
  consequences would be graph nodes (refute, D11). If the owner's "perfectly constructed graph" overrides the currency
  rule, the currency part goes too (section 5, item 1).

**A7. Plasma binding, clearance and the occupancy split each sit in one fixed form.** [N2, N3, D23]

- **Binding at steady state** [N2]. One `sequesters` edge of sign -1 from carrier to compound node (DEN:13-14); weight
  "(1 - fu) times the carrier's share ... with fu an attribute of the [compound] node" (PR:3298-3301). Derived here, in
  a stated mass-balance model (S16; fu = 0.1 at rest, carrier halved): the edge gives +0.45; with the total held fixed
  the free level rises +0.818; under constant dosing with elimination of the free form it does not move (0). Which
  model applies to which medication needs a Fable pass.
- **One clearance node** [N3]. "one universal clearance node ... a separate edge from clearing enzyme to the clearance
  node for each substrate" (PR:3355-3358). A node holds one number, so the per-substrate edges collapse. Example (S17):
  an enzyme that clears 80 per cent of compound A and none of B is lost; at constant dosing A's level rises +4.0 and
  B's is unchanged, while one clearance state carries the same change to both. Shared enzyme capacity is not
  represented: "adding a second substrate changes nothing" (`docs/exploration_queue.md:1490-1492`).
- **The occupancy split fixed before the loop** [D23]. When the compound's own level moves inside the loop, the change
  reaches its targets in the fixed shares theta/sum(theta), while d theta/d ln C = theta(1 - theta). Example (S13,
  theta = 0.9, 0.5, 0.1): decided shares 0.600, 0.333, 0.067; physiological shares 0.209, 0.581, 0.209. This arises
  only where the compound's level moves: in combined perturbations, since the `clears` edges are silent only "Until the
  combined perturbations enter the confirmatory loss by default, as decision 9.107 (a) rules" (PR:3390-3395), and in
  loops through the compound's own carrier or enzyme, the edges being "silent in a perturbation that leaves the carrier
  or the enzyme at rest" (DEN:84-86).
- **Kind.** Sign (0 against nonzero) and size. **Held out whole.** Not absorbed: each belongs to its compound.

**A8. The membrane-potential row leaves out what row 9.112 itself lists.** [N6; D3's remainder]

- **Registered (OD:232, 9.112 ruled).** Electrogenic carriers get "a pool route that (3) clamps to near zero, turning a
  wrong sign into an absent one". Every option misses "the pump's own current", "the cross-ion chloride shift", volume
  and calcium (calcium pores later got edges, OD:233), and bicarbonate is "a stated limit". One generic neuron's
  constants serve every class; the thalamic T-type window current "would weigh about 3.3 mV" (OD:233). The row is the
  linearised parallel-conductance law (`mechanistic_pathway_learning/graph/membrane_potential.py:10-16`).
- **Derived here.** Pool edges are one per pool, so they carry only the diagonal of the pools' response matrix; a
  current in one ion moving another ion's pool has no edge, whatever the weights.
- **Definitional note.** A physiologically complete graph might add current edges for carriers and cross-ion edges.
  The ruled construction does not make them. Which reading the owner means is section 5, item 1.
- **Kind.** Presence (a wrong sign became an absent one) and size. **Held out whole.** Not absorbed.

**A9. Only the subthreshold steady state is claimed, so whatever depends on firing is read from a settled potential.**
[N7]

- **Registered.** "a fixed-point model cannot represent excitability" (PR:1341-1343); "It must not be read as showing
  excitability" (PR:1553-1556); item 42: "the subthreshold steady state, stands" (PR:4168).
- **Worked example (S20).** An output r = max(0, V - 10 mV). A settled change of +5 mV gives r = 0. With a 5 mV spread
  around it the mean output is 0.417; at +8 mV, 0 against 1.152; at +12 mV, 2 against 3.152.
- **Kind.** Presence and size downstream of firing. **Held out whole.** Not absorbed.

**A10. Every node is well mixed.** [N8]

- **Registered.** One headroom per node: "Headroom stays one value per node" (PR:3102). Regions beyond item 37n's
  groups are open: 9.136 lists "regional pools in general ... and the connectivity between regions" (OD:257).
- **Worked example (S21).** Release doubles along a concentration profile c(x) = exp(-x), receptor half-saturation
  0.5. At the release site occupancy goes 0.667 to 0.800 (+20 per cent); three length constants away, 0.091 to 0.166
  (+83 per cent); a well-mixed node at the mean concentration, 0.167 to 0.286 (+71 per cent).
- **Kind.** Size; rank where receptors sit differently. **Held out whole.** Not absorbed.

**A11. One structure serves every perturbation.** [N9]

- **Registered.** For germline labels the model reads the "full fixed point", and what is missing is "developmental
  residue" (SS:355). S, the class weights and the expression gates do not change with the perturbation.
- **Worked example (S22).** Chain 1 -> 2 -> 3 with weights 0.5 and 0.5 and input 1 at node 1 gives (1, 0.5, 0.25). If
  development weakens the first edge to 0.1, the state is (1, 0.1, 0.05). On the fixed graph that needs an extra input
  of -0.4 at node 2, which the seed does not supply.
- **Kind.** Presence and sign for labels that arise through development. **Held out whole.** Not absorbed.

**A12. One parameter set stands for heterogeneous cells within a lane.** [D22, parts (a), (b), (d)]

- **Worked example (S12).** Two subtypes with ring gains 0.9 and 0.2 on the same three edges. Their mean response is
  (I - G_eff)^-1 only with G_eff having self-edges (-0.058) and entries on non-edges (-0.105 and +0.105). The mean of two
  Hill curves (half-saturation 0.5 and 2) is fitted by a single Hill curve, with its coefficient free, to within 0.014
  at worst on a range of 1, not exactly. (Departures' 0.049 fixed the coefficient at 2.)
- **Registered.** One headroom per node (PR:3102), with gating read at one resting potential, -72.6 mV (PR:3092).
- **Kind.** Size. **Held out whole.** Partly: the head absorbs spread that acts as one monotone map for every
  perturbation, not spread that varies by perturbation.
- **Dropped part.** D22's tail-share part concerns labels pooled over people, which is the head and the labels, not
  the settle point (refute, D22).

**A13. A conserved pool needs a loop gain of exactly one, which the stability test refuses.** [D5, corrected]

- **Why (derived in departures D5, re-checked).** Take two forms A <-> B with a fixed total, resting shares a and
  b = 1 - a, and perturb the forward enzyme by y1. In fractional units the decided form of the loop is
  G = [[0, 1], [1, 0]], with eigenvalues +1 and -1; the eigenvalue 1 is the conservation. The test asks for every real
  part "below one" (PR:4040-4044), so it refuses the exact loop. No moiety node is registered.
- **What the form can do (refute R4).** Leaky edges of 1 - eps a and 1 - eps b pass the test and approach the
  share-weighted answer to first order as eps goes to 0. So the linear part of the error can be made small with
  per-edge weights.
- **What remains.** The exact answer is nonlinear: y_A = -b y1/(1 + b y1), which is +4.0 at a = 0.2, y1 = -1, against
  +0.8 linearised. That remainder is A1's product. With the exact edges kept, the undamped round two-cycles and the
  oscillation rule reads (0.5, -0.5), the unweighted answer.
- **Corrected.** Departures' "4.0 against 0.5" mixed the product (4.0 against 0.8) with a symmetric-leak choice (0.8
  against 0.5). "The floor caps y_A at 1" could not be derived (refute, D5) and is not used.
- **Kind.** Size near the limit of conservation. **Held out whole.** Not absorbed.

### 1b. Closed or reduced by an open choice

The choices are named O1 to O16; section 2 tabulates them.

**B1. Saturation on the node's sum cannot represent converging routes that bend differently.** [D4, C2; D3's
single-channel part, C17] Choice O1 (node or edge).

- **Why (derived here).** If N(a x + b y) = f1(x) + f2(y) for all x and y, then a N' = f1'(x) and b N' = f2'(y), so N is
  affine and both routes are straight lines.
- **Worked example (S3, test conductances 1, 0.3 and 0.1).** Blocking the largest conductance, whose share is 0.714,
  the linearised edge gives 1/3.5 of the exact change in potential. An edge-level Michaelis-Menten map with
  e = 1 - 0.714 reproduces every single-channel block or opening exactly (largest error 1.6e-14), and its slope at
  rest is 9.112's ruled weight (refute R3).
- **Registered.** "a floor at -1 for every node", a headroom "per node" and a fallback "per relation type"
  (PR:3133-3138). Decision 9.81's reasoning, not ruled: "Saturation belongs to the edge, not the node" (OD:201).
- **Closed by** saturation on each edge. That leaves A1 (products) and several channels at once (A1).
- **Held out whole.** Not absorbed under node saturation: which routes a held-out perturbation saturates is set by its
  own seeds.

**B2. The bend's form decides whether a complete loss reaches -1, how slope relates to ceiling, and whether switches
exist.** [C1, C3, C4 (i)] Choice O2 (form) and O10 (floor).

- **Michaelis-Menten edge** (the form OD:201 gives, f(x) = e x/(1 + (1 - e) x)): f(-1) = -1, so a single input's
  complete loss is exact; the slope at rest e and the ceiling are tied, e = H/(1 + H) (K1). Activating loops of such
  edges have no second stable state above a stable rest (concave maps). A loop of two repressions with the floor can
  switch: loop slope at rest 0.979 and a second stable state at (-1, 1.9) (refute R16).
- **Hill edge**: f(-1) = -1, and the coefficient frees the slope from the ceiling, so slopes above one and switches
  above rest are possible.
- **The pilot's stand-in**, labelled "test values, not sourced, registered or physiological"
  (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:45-47`), applied to fractional changes, sends -1 to -0.462
  at H = 1, n = 1 and to -0.762 at n = 2 (K7; checks C1). So a complete loss at the seed is read as partial.
- **Not on the table.** A node whose level is set against a saturable consumer has a convex form with slope
  1/(1 - rho) above one (1.25, 2 and 10 at rho = 0.2, 0.5 and 0.9; open_choices checks4). Neither Michaelis-Menten nor
  Hill has it, so it would be an addition.
- **How the floor is enforced** (an asymptote, the exact value of an edge map or a hard clip) is open. A hard clip
  works against 37g's reason, "vanishing better than dead gradients" (PR:3172).
- **Held out whole.** Partly: a common rescaling can be absorbed for ranking; a loss read as -0.46 or a switch one form
  has and another lacks cannot.

**B3. Perfect adaptation is exact only with no saturation on the integrator and a gain that can equal one.** [D6,
corrected] Choices O2 and O3.

- **Worked example (S15).** A regulated node x = u - z, with z = g w + x and w = z (a two-node integrator; the graph
  build skips self-loops, `mechanistic_pathway_learning/graph/build_physiology_graph.py:437-438`). At loop gain 1,
  x = 0 for every u, and the round's Jacobian has eigenvalues 0, which pass the test. At gain 0.98, x/u = 0.0196; at
  0.81, x/u = 0.160. A Michaelis-Menten bend (e = 0.9) on z and w leaves x = 0.062 at u = 0.3.
- **Closed by** no saturation at integrator nodes, which 37f allows ("at the nodes whose mechanism saturates", OD:201),
  together with a gain range that includes one. As built, gains are a maximum times tanh or sigmoid (LRE:1302-1307);
  if that transform stays and only the 0.9 goes, the range is still below one. An unbounded or evidence-bounded
  transform includes one.
- **Remaining.** Whether an integrator must cross the floor at -1 needs a Fable pass.
- **Corrected.** Departures counted D6 among the departures that survive; it does not under these choices.

**B4. Where the bottleneck and the pH gate act inside the loop.** [C8, C9; D9's pH part] Choice O5.

- **Registered.** "the bottleneck and the pH ceiling inside the loop" (PR:3139-3140), with no place stated.
- **Bottleneck (K4).** Multiplying after the bend, b N(x), moves the floor to -b, so a complete loss at a node with
  b = 0.4 cannot fall below -0.4. Multiplying before it, N(b x), keeps the floor: at x = -5, -0.827 against -0.396.
- **pH gate.** As built it multiplies the deviation (LRE:1769), so with w the activity kept the change is h w, not
  (1 + h) w - 1: at h = 0 and w = 0.5, 0 against -0.5; at h = +0.4, +0.2 against -0.3 (checks_b C15). A pH shift
  alone then moves nothing. Multiplying the activity or the throughput closes this; it is then a product of two states
  (A1), the only one in the loop.
- **Held out whole.** Not absorbed where the floor moves or the gate's sign is wrong.

**B5. The input's size and the ramp's direction.** [C10, C11, D24; D21's first step] Choices O6 to O8.

- **Registered, in tension.** Item 29: "occupancy is the magnitude" (PR:2546), with "occupancy = C / (C + Kd)"
  (PR:2488). 37k: "the sourced-ratio version renormalised to 1 per [compound]" (PR:3367). The input weight is learned as
  built (LRE:1104-1107, 1486-1487), while 9.110's fractional reading needs "the input weight fixed at 1" (OD:230, open).
- **Worked example (S14).** Renormalised to 1, a single-target compound at occupancy 0.9 and one at 0.09 enter alike.
  With affinities 1, 10 and 100 and full concentration 10, the shares are 0.606, 0.333 and 0.061. Levels "evenly
  spaced in the input's own units" (PR:4004-4005) keep those shares at every level; occupancy recomputed at a tenth of
  the concentration gives 0.832, 0.151 and 0.017. 37k also says "Dose enters through concentration" (PR:3368), so the
  input's unit may already be concentration (refute, D24).
- **Mean dose, first step (S11).** Concentration alternating 0.5 and 2 (K = 1) gives a mean occupancy of 0.5;
  occupancy at the mean concentration is 0.556; an effective concentration of 1 gives 0.5 exactly. So the first
  saturating step closes under O8. The second step does not (C7 below).
- **Closed by** absolute occupancy recomputed at each concentration, with the input weight fixed at 1.
- **Held out whole.** Not absorbed: renormalisation removes information the input no longer holds.

**B6. Edge weights once the divisor goes.** [C7] Choice O4.

- **Registered.** "R7 I'm just saying it's no longer needed so unregister it" (PR:3156); the rule leaves in the
  saturation commit, since "a linear map without the divisor can have no stable state" (PR:3160-3162).
- **Worked example (K6).** With unit weights and no divisor, a node's response grows with its curated in-degree: -0.4,
  -1.6 and -16 at 1, 4 and 40 inputs.
- **Closed by** per-edge physiological weights (a flux share times an elasticity, SS:345: "a steady-state gain is an
  elasticity times a flux share"). This is also what lets the near-rest result S0 hold.
- **Held out whole.** Not absorbed: an in-degree artefact differs node by node.

**B7. A positive loop through nodes with no ceiling has no steady state when its slope exceeds one.** [C5] Choices O3
and O11.

- **Registered.** A headroom per node and "none where no ceiling exists" (PR:3134-3138).
- **Worked example (K5b).** Loop slope 0.9 settles at 0.526; slope 1.1 grows by 1.21 per round without limit.
- **Closed by** a ceiling on some node of every such loop, or gains held below one there. Whether the nine populations
  sourced as unbounded stay unbounded over the exposures read needs a Fable pass.

### 1c. About which state or which time is read

**C1. Stability is judged at equal response rates, which misclassifies in both directions, rest included.** [D12, C13]

- **Registered.** "that is stability under equal response rates, which is the criterion registered" (PR:4029-4030);
  once built the test "reads the continuous-time condition" (PR:4042-4044); row 9.153, confirmed (OD:263).
- **Why (derived here).** Where a steady state lies does not depend on the rates; whether it is stable does.
- **Worked example (S6).** A three-node negative ring is stable below loop gain 8 at equal rates and below 24.2 at
  rates 1, 1 and 10. At loop gain 10, rest itself has largest real part +0.077 at equal rates (the model reads an
  oscillation) and -0.5 at rates 1, 1 and 10 (the body stays at rest). The reverse also occurs: -0.841 at equal rates
  against +0.248 at rates 0.061, 5.97 and 0.726 (refute R7), so the model reads a steady state the body leaves.
- **Kind.** Which state is read. **Held out whole.** Not absorbed: the model holds no rates.

**C2. Where a jump at a fold lands depends on the rates and on the solver.** [D13]

- **Registered.** At a fold "the next level's relaxation lands on another stable state" (PR:4030-4031), the relaxation
  "accelerated by Anderson mixing" (PR:4026). A fold whose bistable range lies between two levels "is crossed, and the
  jump kept, without the flag" (ER:45-50).
- **Worked example (S7).** A mutual-inhibition pair started at (0.30, 0.27) lands at (+0.986, -0.986) at rates 1, 1 and
  1, 10, and at (-0.986, +0.986) at rates 10, 1.
- **Kind.** Which state is read. **Held out whole.** Not absorbed.

**C3. An oscillating level is read at its midrange, from a relaxation whose cycles need not be the body's.** [D14,
corrected]

- **Registered.** A level that does not settle "is read at the centre of the oscillation" (PR:4033-4034). The solver's
  fallback "is run by the plain undamped iteration from rest" (PR:4138-4139), and "Damping is removed" (PR:4139).
- **Worked example (S8).** A level at 1 for 10 per cent of each cycle and 0 otherwise has midrange 0.5 and time mean
  0.1. For a real cycle the midrange also moves with the rates (departures D14: 0.040, 0.243, 0.681 at equal rates
  against 0.012, 0.075, 0.318 at rates 1, 1 and 10; not re-run by refute).
- **Solver part (choice O9).** The undamped map can cycle around a state the continuous-time test calls stable:
  departures' two-node loop has a stable state (0.081, 0.160), while the undamped round cycles with midrange (0.036,
  0.006) (reproduced by refute). Anderson reached that state in 17 evaluations, so the registered path reads it
  correctly unless Anderson fails. Anderson "can converge on a fixed point the relaxation itself moves away from"
  (ER:38-39); in a toggle it converged to the saddle, and the fallback's two-cycle has the saddle as its midrange. What
  is read when Anderson lands on a state the test rejects is not registered.
- **Kind.** Which state is read; size. **Held out whole.** Not absorbed.

**C4. Only one history is read: a slow rise from rest.** [D15, D17, D16 corrected, N4 (b)]

- **Registered.** "Left out is a state only another history reaches, such as an earlier dose or a stressor"
  (PR:4050-4052). 9.138's search is deferred (OD:259). A gene "is read at its full level alone, the steady state of 37f
  reached from rest" (PR:4008-4009). Item 40 gives no rule for a combination whose gene part is lifelong.
- **Worked example (S9).** A two-node positive loop jumps to its upper state (20) at input 0.175 on the rise. Lowered
  back to zero input it stays at 20, while rest is 0. The model never reads the fall, so a state that outlasts the
  compound is not represented.
- **Combinations (completeness K5).** In a mutual-inhibition pair with an allele on one node and a compound on the
  other, holding the allele first then ramping the compound ends at (1, -1); ramping both together ends at (-1, 1).
- **Corrected.** D16's planted example of a gene's root depending on the solver is a coarse-step artefact: the flow
  from rest and a ramp relaxed by the flow agree (refute R10). Only the undamped iteration and steps of 0.5 or more
  reach the other root, so the registered fallback could still reach it where Anderson fails. What survives is that a
  gene has no developmental history.
- **Kind.** Which state is read. **Held out whole.** Not absorbed: history is not a model input.

**C5. Each level is a fully settled state; transient and partly adapted states are not read.** [D26, C16]

- **Registered.** "The network is taken to settle quickly compared with how fast a [compound]'s exposure changes"
  (PR:4019-4020), a registered limitation; "Chronic adaptation ... is represented only where the graph holds its
  edges" (PR:4022-4023). 9.118: "the design is open" (OD:238).
- **Why (derived here).** With integral feedback (B3) the regulated node returns to its set point while upstream nodes
  stay moved, so the acute and the adapted state can differ in sign. A steady state carries only one of them.
- **Kind.** Which time is read; sign where adaptation reverses an acute effect. **Held out whole.** Not absorbed.

**C6. Rest is the untreated reference, while labels come from treated people.** [D19, corrected]

- **Registered.** Headroom is "(maximum - rest)/rest" (PR:3090-3091), at one resting potential (PR:3092).
- **Worked example (S10).** Through a tanh bend, a push of -0.5 gives -0.462 from rest and -0.282 from a baseline
  already at -0.5.
- **Corrected.** For the reference physiology this is not an error. It is a departure only if "the physiological
  settle point" means the treated population's (section 5, item 2).

**C7. The full exposure is one concentration, and a second saturating step keeps a mean-dose gap.** [D21, corrected]

- **Registered.** The full exposure is "the [compound]'s therapeutic input" (PR:4005); the study sheet's label-class
  table reads "full fixed point of the mean dose" (SS:356), not marked as-decided.
- **Worked example (S11).** With occupancy swinging between 0.333 and 0.667, a second step tanh(3 theta) has time mean
  0.863 against 0.905 at the mean occupancy. The first step's gap closes under O8 (B5).
- **Kind.** Size. **Held out whole.** Not absorbed: the swing depends on each compound's half-life and interval.

### 1d. Dropped, merged or corrected after checking

**Dropped as departures of the perfect-parameter settle point.**

- **D18** (rest unstable under fitted gains): caused by fitting, by its own text. It stays a fitting risk with no
  guard registered (section 5, item 12). Rest can still fail the equal-rate test under physiological parameters; that
  is C1.
- **D20** (a cycling rest): its scalar example is reproduced for every input by one effective rate (0.6005, 0.8502 and
  1.0), the scalar-averaging kind withdrawn earlier (refute, D20).
- **D25 and C14** (settle tolerance near folds): a property of the solver's tolerance, which is engineering. Item 42's
  guarantee holds only "while the gain clamp stands" (PR:4147-4149) and its non-settling rule "holds until the
  saturation commit" (PR:4160), so a rule for the saturating build is owed (section 5, item 13).

**Out of scope by the owner's exclusion.** D7's `binds` half (A2) and any per-edge against per-relation contrast in C3.

**Not about the settle point.** D11's "symptoms do not feed back" (graph scope; A6) and D22's tail shares (head and
labels; A12).

**Removed by an open choice, so moved to 1b.** D3's single-channel part (B1), D6 (B3) and D9's pH part (B4).

**Claims corrected.**

- D5's "4.0 against 0.5" (A13).
- D16's root choice, a step artefact (C4).
- C1's "MM loops cannot give a switch above a stable rest", true for activating loops only (B2).
- The main finding of `open_choices.md`, "It is not structural". Many of its closest options are additions needing
  an amendment, not open choices: a product of edge factors, a clamp for a complete loss, a state-dependent minimum, an
  explicit integrator, the conductance law as a node function and the consumer law's inverse. Its own section 3.3 is
  the defensible reading (refute, main finding).
- Two held-out claims: the toy's exact absorption and its decided examples (section 3).

**Merged** (completeness, section 4):

- C4 and the held-out complete-loss item into A1;
- C15 into A1, and D4 into B1;
- C17's ratio into A1 and A8;
- C18 into A5, and C13 into C1 and C3;
- C12 into C4, and D17 into C4 as its example;
- C10, C11 and the held-out units item into B5;
- D26 into C5 and C19 into A7.

## 2. The open choices

"Closest in form" is derived here from the rate laws' shapes. Whether the physiology follows that shape is a
physiological judgement and **needs a Fable pass** in every row; the specific question is in section 4.

| Choice | What is registered | Options | Departures each option closes | Closest in form |
| --- | --- | --- | --- | --- |
| O1. Where the bend acts | a floor "for every node", a headroom per node, a fallback "per relation type" (PR:3133-3138); edge saturation is 9.81's unruled reasoning (OD:201) | node; edge | edge closes B1 and a single channel's block; neither closes A1 | edge (a sum of products of edge factors would be closer, but is an addition) |
| O2. The bend's form | "Michaelis-Menten or Hill" (PR:3132-3133); no form written | Michaelis-Menten; Hill; the pilot's stand-in (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md:45-47`) | Michaelis-Menten or Hill on an edge: a complete loss at one input reaches -1 (B2); Hill: slopes above one and switches above rest | per edge class: Michaelis-Menten for one binding step, Hill where cooperative |
| O3. Gains once the 0.9 clamp goes | "the 0.9 gain clamp removed" (PR:3139); 37g: "no bound of any kind stays fixed" (PR:3167-3168) | bounded below one (tanh or sigmoid, LRE:1302-1307); unbounded; bounded by evidence; fixed | a range that includes one: B3; a bound where a loop would diverge: B7 | bounded by the sourced range of steady-state slopes |
| O4. Edge weights once the divisor goes | "unregister it" (PR:3156; PR:3160-3162) | no divisor with unit weights; no divisor with physiological weights; total in-degree; in-degree; spectral; cone union | physiological weights: B6 and the near-rest result S0 | no divisor, weight = flux share times elasticity (SS:345) |
| O5. Place of the bottleneck and the pH gate | "inside the loop" (PR:3139-3140) | b N(x); N(b x); on messages. pH gate on the deviation (as built, LRE:1769), on the activity or on the messages | N(b x): keeps the floor (B4); pH gate on activity or throughput: B4 | pH gate on the gated protein's throughput, centred at its optimum (OD:256 calls a fixed resting optimum "a defect to repair") |
| O6. The input's size and weight | "occupancy is the magnitude" (PR:2546) against "renormalised to 1 per [compound]" (PR:3367); input weight learned (LRE:1104-1107) against "the input weight fixed at 1" (OD:230, open) | absolute occupancy or renormalised share; weight learned or fixed at 1 | absolute occupancy with weight 1: B5 | the target's fractional activity change at the therapeutic exposure |
| O7. The ramp's levels | "evenly spaced in the input's own units" (PR:4004-4005); "a concentration sweep gives the multiple readouts" (PR:3368-3369) | scaled input; occupancy recomputed at each concentration | recomputed: B5's direction | recomputed, C / (C + Kd) (PR:2488) |
| O8. Which concentration is the full exposure | "the [compound]'s therapeutic input" (PR:4005) | mean; effective (the time-mean occupancy); peak | effective: B5's first step; C7's second step stays | effective concentration |
| O9. What the solver's readings mean without a contraction | Anderson from rest, fallback "the plain undamped iteration" (PR:4138-4139); test "reads the continuous-time condition" once built (PR:4042-4044) | which relaxation's cycle is read; what is read when Anderson lands on a state the test rejects (not registered) | readings that follow the continuous-time flow remove C3's and C4's solver parts | follow the flow (engineering) |
| O10. How the floor is enforced | "a floor at -1 for every node" (PR:3133-3134) | asymptote; exact value of an edge map; hard clip | exact edge value: B2 | exact edge value (a clamp for a complete loss would be an addition) |
| O11. Headroom where a node has several input types, or none | a fallback per relation type; "none where no ceiling exists" (PR:3134-3138) | which type's fallback; the map above rest where there is no ceiling | a ceiling on every positive loop: B7 | the ceiling of the process that saturates; the identity where none |
| O12. A medication's node: held or a state | "An entry node with no incoming edge holds its own input at every step" (LRE:102-103); `clears` live in combinations (PR:3390-3395) | held; a state moved by its in-edges | state: lets A7's loops act at all | a state in its own unit |
| O13. Where the pool's mean sits | P in the round, not placed relative to the bend (PR:4123-4124) | mean before or after the bend | before: A5's open part (the equal weights stay) | turnover-weighted sum of fluxes before the bend (the weights would be an addition) |
| O14. Regions | 9.136 open (OD:257) | regional pools, readouts and connectivity | A10's regional part | as 9.136 lists |
| O15. Adaptation | 9.118: "the design is open" (OD:238); the row names "a slow adaptive state per receptor node driven by its integrated occupancy, read twice, once acute and once adapted" | full steady state (registered); acute; both; the row's adaptive state (a new mechanism, so its build would be an amendment) | the adaptive state read twice: C5 | that adaptive state, with the readout matched to the label's observation time |
| O16. A combination's ramp | item 40 silent (PR:4004-4009) | gene part held then compound ramped; both ramped | either: C4's combination part has a rule | the history the labelled people had |

**Not open: additions that would need an amendment.** Each is closer in form than any registered option, but the
registration does not name it (refute, main finding):

- a sum over parallel routes of products of required edge factors (closes most of A1; case 9 is ruled linearised,
  OD:217);
- a clamp at -1 for a complete loss (the additive input is registered, PR:4123);
- the consumer law's inverse for consumer-limited nodes (B2);
- a state-dependent minimum over a route's required inputs, in place of b (B4);
- the parallel-conductance law as the node function of the membrane potential (A1, A8; 9.112 ruled linearised edges);
- an explicit adaptive state (C5; named in 9.118 but a new mechanism);
- sourced response rates in the stability test (C1; equal rates were confirmed, OD:263);
- a moiety node holding the total (A13; proposed and unruled, `docs/exploration_queue.md:453-456`);
- turnover weights for the pool (A5).

**If every open choice took its closest option**, what would remain is A1 (products, which only an addition fixes),
A2, A3, A4, A5's weights, A6, A7, A8, A9, A10's within-compartment part, A11, A12, A13, C1, C2, C4's history, C5 unless
9.118 adds its adaptive state, C6 (a definitional question) and C7's second step. So the owner's conclusion holds even
then.

## 3. The owner's third point: a better fit to the physiology

The owner: "As for the registered test, I would argue that a better fit to the true physiology is what's needed for
the task."

### 3.1 What item 38 claims and tests

- **The claim** is held-out prediction for "perturbations held out of training whole": genes by disease cluster,
  compounds by item 25's target rule. "The claim is about labels" (PR:3587-3591), and "It does not cover the graph"
  (PR:3609).
- **The test** is H1, "decided by the paired interval with no magnitude floor" (PR:3598-3600), on held-out labels.
- **What it can see (derived in held_out 1.1).** Within one symptom, AUPRC depends only on the order of the held-out
  perturbations' scores. A change to the settle point that keeps that order changes nothing H1 reads.

### 3.2 Where the owner's point holds

1. **H1 cannot certify the physiology.** An error that acts on each module's value as one increasing (or one
   decreasing) map, the same for every perturbation, leaves the ranking as it is. The decided head keeps a scale per
   module (9.158, OD:268), so a per-module scale or sign error is of this kind: wrong in the state, invisible in the
   score.
   - *Corrected.* In the held-out toy a state 70 per cent wrong scored exactly like the true one, but that exactness
     comes from the toy's construction (one module per symptom, a one-feature head). Its decided-design examples do
     not hold: with saturation inside the loop, a wrong input weight is not a uniform scale, since h(0.3u)/h(u) ranges
     from -0.23 to 0.43 across nodes and perturbations (refute R18). So the absorbed class is narrower in the decided
     design than the toy suggested, but it is not empty.
2. **For the registered task, the errors fitting cannot absorb are the ones most of section 1 describes.**
   - *Errors that belong to one perturbation*: the complete-loss attenuation (A1), two compounds at one site (A1),
     binding, clearance and the occupancy split (A7), fold landings, oscillation readings and history (C2 to C4).
     Shared parameters cannot undo them, and corrections fitted on training perturbations do not transfer (held_out
     toy B: -0.04 to -0.17 of held-out AUPRC as the spread grows; B2: -0.041).
   - *Errors that differ between a module's members*: class routing (A4), heterogeneity (A12), node saturation (B1).
     Shared parameters cannot undo them except through the per-node output gate, "not changed by item 37"
     (LRE:1113-1117), as far as node features predict the error (refute correction). Toy A2: -0.046.
   - *Quantities only held-out compounds use.* 37h's per-pair offsets, "shrunk toward the class value" (PR:3218-3219),
     get no gradient from a compound with no training row (derived here), and neither does an affinity at a receptor
     no training compound reaches. Item 25 is built for this: "this is what puts a mechanism the model never trained
     on into every held-out [compound]" (PR:1888-1889).
   - *Corrected.* Shared parameters such as the per-relation-type headroom fallback are mostly exercised by training
     elsewhere. Only target-specific quantities are unexercised by construction (refute).
   - So for these classes, being right before fitting is the only remedy. That is the owner's point.
3. **The project's purpose reads the state, not only the ranking.**
   - The tested model was chosen because it has a "closed-form steady state" (RR:28). The owner's reason was
     "mechanistically identifiably predictive nosology" (PR:2644). `CLAUDE.md` makes it the rule: "The version closest
     to physiology is used" (CLAUDE.md:25).
   - The modules are grown from settle-point profiles over training rows (9.158, OD:268). Growth reads |cos| between
     node profiles. That is blind to a per-node scale (an identity), but not to a per-node nonlinear distortion
     (largest change 0.40) or a perturbation-specific factor (0.13) (held_out toy F).
   - Members are flipped "to agree in sign with the module's centroid" (OD:268). An odd monotone distortion of the
     state still changed 28 of 800 such signs (refute R18b).
   - So an error the score absorbs can still change the modules, the nosology and the pathways read from them.

### 3.3 Where it needs qualifying

1. **H1 does not need every error right.** Errors of the module-uniform kind in 3.2 (1) cost nothing on H1.
2. **A better physiological fit does not guarantee a better H1.**
   - Labels are "present or absent" (SS:204), and "labels not being dose-resolved" is registered (PR:3369). A label is
     a union over doses, times and people.
   - In held_out toy G', a settle point displaced along a reporting variable scored 0.044 above the exact physiology.
     That toy left out the registered propensity with "one popularity slope" (PR:2665-2666), so it shows the effect
     only for reporting structure the propensity misses. Whether any remains is unmeasured.
3. **H1 cannot detect a better physiological fit, and nothing registered measures one.** The only built check that
   scores held-out perturbations against measured physiology, the laboratory readout, is off: `--laboratory-label-weight`
   defaults to 0 (RMM:1970-1971), and it is "not implemented with" the refit (RMM:2523-2524).
4. **Sizes cannot be compared until the units are ruled.** Row 9.110's fractional reading needs "the input weight
   fixed at 1" (OD:230), and the row is open; the input weight is learned (LRE:1104-1107). Directions can be compared
   now.
5. **A leak changes how much H1 leans on physiology.** On the split graph, a held-out compound's target can be driven
   in training by its own gene's loss, and of the options that would close it "none is ruled" (TS:20-35).
6. **The claim's wording is the owner's.** Item 38's wording was "accepted" by the owner (PR:3578). Whether the task
   should add a measured physiological fit is theirs to decide (section 5).

### 3.4 Checks against physiology directly, and the ground truth each would use

The current graph is not on this machine. There is no `data/processed`, and the v5 build exists only as test fixtures
(checked 8 December 2026). By `CLAUDE.md`'s rule, a number from an earlier graph is history, not evidence about v5.

| Check | Status | Ground truth | What it could see in the decided settle point |
| --- | --- | --- | --- |
| Sign check, `experiments/check_linear_response_signs.py` ("Does the untrained linear response predict the direction ...", line 1) | ran once, on the slice graph of 7 October 2026 (history); retired: "should not be counted as evidence" (`docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md:17`) | directions of HPO laboratory abnormalities in monogenic disease; needs `hp-base.owl`, not in `data/raw/hpo` | sign errors at metabolites for gene losses, unfitted |
| Laboratory readout, `mechanistic_pathway_learning/models/laboratory_readout.py` (held-out "sign agreement", lines 1-10) | built, off (RMM:1970-1971) | as above | node- and perturbation-specific direction errors on held-out genes; not a global sign or scale (one shared linear readout) |
| 9.81's count 2, `experiments/measure_saturation_counts.py` | coded; owed on v5 before the build (PR:3153-3155) | 37e's sourced headrooms, "(maximum - rest)/rest" (PR:3090-3091) | how often the bounds are active; not how far the state is off |
| Receptor-plasticity node tests (`docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:759-772`) | proposed; 9.118 open (OD:238) | sourced plasticity sizes in the record | whether an adaptive loop settles where the sources say (C5) |
| Departure from -1 at each knockout | proposed in an earlier report; not in the repository | the repository's own definition of a complete loss | A1's complete-loss attenuation and its spread |
| Comparative checks, `configs/comparative_checks.csv` | built; "Only the two-[compound] kind is a test of a model" (PR:1331-1333) | quoted labels and papers | symptom-level directions only, through the head |
| Physiology audit (`docs/generated/physiology_audit.md:3`) | built; reads the graph and evidence, not the model | 60 cited chains and negatives | nothing about the state as built. Its PET-occupancy rows could ground a dose check of item 40's ramp (held_out's suggestion, not in the repository) |
| Route benchmark and faithfulness test (`docs/records/2026-11/design_review_2026-11-20.md:227-238`) | proposed; routes would have to be "frozen" | curated routes | which nodes carry a held-out perturbation's effect |
| A planted mechanistic system on the model's own graph (inventory G1) | proposed | synthetic physiology | the owner's thought experiment run directly: how far "perfect graph, best parameters" sits from a known nonlinear system. Choosing the planted forms is research |

**Ground truth on disk that no check uses** (each needs a Fable pass for its meaning):

- IMPC knockout clinical chemistry in `data/raw/impc/statistical-results-ALL.csv.gz` (564 MB): measured direction and
  size at circulating metabolites, from one pipeline, in line with `CLAUDE.md`'s uniform-method rule. Mouse and peripheral.
- Genome-wide knockdown transcriptomes in `data/raw/replogle2022/K562_gwps_normalized_bulk_01.h5ad` (375 MB): only
  direct edges are used today. K562 is not neural (`mechanistic_pathway_learning/graph/perturbseq_responses.py:25`).
- No compound-perturbation omics or microdialysis table was found in `data/raw` (a search, not a proof of absence).

## 4. Needs a Fable pass

None of these is answered here. Each is research under `CLAUDE.md`'s Models rule.

1. **Products and ratios (A1).** Which steady-state relations in the graph are products or ratios (enzyme and
   substrate, modulator and ligand, conductance-weighted potential), and how far the study's perturbations move both
   factors at once.
2. **Complete losses in loops (A1).** Which knocked-out reactions sit in reaction-substrate loops, and those loops'
   gains, which set the attenuation and its spread.
3. **Quantities fixed before the loop (A1).** Endogenous tone at the study's targets and how far perturbations move it;
   state-dependent binding at therapeutic exposure; which compartments' pH the perturbations move; whether openable
   shares move over the settled membrane-potential range.
4. **Combinations (A1, C4).** Which labelled combinations share a target or a clearing enzyme, with affinities; whether
   metaboliser status can stand for a genotype (9.107 (c), OD:227).
5. **Sign changes with state (A2).** Whether any steady-state dependence in the graph changes sign with the state.
6. **Reversal (A3).** Which reversible reactions reverse their net flux under the study's perturbations.
7. **Class routing and the bottleneck (A4, O5).** Whether cell classes differ in the relative expression of opposing
   inputs enough to reverse a net response; whether an expression-limited step is a requirement (a minimum) or a
   capacity (a ceiling); whether each step's throughput scales with its expression.
8. **Shared pools (A5).** Each class's share of each shared pool's turnover.
9. **Held nodes (A6).** Which sensors read currency pools, and the outside ion pools' true steady-state sensitivity.
10. **Binding and clearance (A7).** For each study medication, whether elimination acts on the free form or the
    total; which share clearing enzymes with each other or with endogenous substrates.
11. **Membrane potential (A8, B1).** The size of electrogenic-carrier currents the perturbations move; the cross-ion
    response matrix; per-class constants; whether channel and other binding edges are single-site, so that an edge
    Michaelis-Menten map is the physiology.
12. **Firing (A9).** Which `voltage_gates` targets depend on firing rather than on the settled potential.
13. **Space (A10).** Whether synaptic and extrasynaptic receptors of the study's targets see different steady-state
    changes.
14. **Structure (A11).** Which germline labels arise through developmental or structural change, and which
    perturbations change cell-class composition.
15. **Heterogeneity (A12).** The spread across subtypes, regions and people of the quantities that set a response.
16. **Conserved pools (A13).** Which moieties are conserved on the timescale read, and their resting shares.
17. **The bend's form (B2).** Which edges have one binding step, with their constants and Hill coefficients (the list
    9.81 (3) already sends to Fable, OD:201); which nodes are set against a saturable consumer; whether mutually
    repressing pairs operate near their floor, where a Michaelis-Menten switch lives.
18. **Adaptation (B3, C5).** Where perfect or near-perfect adaptation holds, whether its integrator needs a node with no
    ceiling, and which nodes are slow against the exposure's rise (9.118's queued passes, OD:238).
19. **Unbounded loops (B7).** Whether the nine populations sourced as unbounded stay unbounded over the exposures read.
20. **Slopes (O3).** The physiological range of steady-state slopes, to supply 37g's bound.
21. **Rates (C1 to C3).** Relative response rates and loop gains in the graph's loops; which systems are bistable or
    oscillate at the labels' exposures.
22. **History (C4).** Which labels record states that persist after stopping, and the treated populations' histories.
23. **Reference state (C6).** How far treated populations sit from the reference rest.
24. **Dosing swing (C7).** Peak-to-trough ratios at target sites.
25. **Input meaning (O6).** Whether occupancy times efficacy equals a target's fractional activity change at the
    therapeutic exposure.
26. **Ground truth (3.4).** Whether IMPC clinical chemistry or K562 transcriptomes can stand for the modelled human
    brain states, and how to map them to graph nodes; whether the PET-occupancy rows can ground a dose check.
27. **Labels (3.3).** Whether the labels carry reporting structure beyond what one popularity slope captures.
28. **Spread on v5 (3.2).** How widely perturbation-specific factors spread, such as the occupancy errors of 37h's
    class fallback against sourced values.

## 5. For the owner

These are decisions only the owner can make. None is ruled here.

1. **What "the graph was perfectly constructed" means.** Either the graph the registered rules would build from
   perfect evidence, or a physiologically complete graph that overrides those rules. Under the second, the currency
   rule's cut (A6) and 9.112's missing carrier and cross-ion edges (A8) go. The form departures (A1, A2, A4, A5, C1 to
   C5) stay under either reading.
2. **What "the physiological settle point" means.** The reference rest or the treated population (C6), and the acute
   or the adapted state (C5).
3. **Whether to amend 37f and item 42 to add a product form inside the loop** (a sum over routes of products of edge
   factors) and a clamp for a complete loss. Without such additions A1 remains whatever the open choices take.
4. **Whether to keep equal response rates** (9.153, confirmed, OD:263) or move to sourced rates (C1 to C3).
5. **Item 27 against 37f (2).** Whether "drive a reversible reaction backwards" (PR:2143-2144) means a sign change of
   the net flux, which "a floor at -1 for every node" (PR:3133-3134) forbids (A3).
6. **Item 29 against 37k.** "occupancy is the magnitude" (PR:2546) against "renormalised to 1 per [compound]"
   (PR:3367), and whether the ramp's "input's own units" (PR:4004-4005) are concentration (B5).
7. **Row 9.110's unit reading**, with "the input weight fixed at 1" (OD:230), before any comparison of sizes (B5, 3.3).
8. **Node or edge saturation** (9.81 (3), unruled, OD:201), the bend's form (O1, O2), and whether "unregister it"
   (PR:3156) means no divisor at all (O4).
9. **The gain range after the clamp** and whether 37g's "no bound of any kind stays fixed" (PR:3167-3168) reaches the
   relation gains and the headroom fallback (O3).
10. **A combination's ramp** (item 40 is silent, O16), and whether 9.107 (a) covers carrier and two-compound
    combinations as well as an enzyme allele with a medication (OD:227; CP:3-5).
11. **The universal clearance node's outgoing route.** Figure 04b draws edges into it and none out (completeness,
    section 5); the registered text does not say how it reaches a compound's level (A7).
12. **A guard that fitted gains keep rest stable.** Nothing in 37f, 37g, 40 or 42 registers one (D18, dropped as a
    departure but kept as a fitting risk).
13. **What the solver's readings mean without a contraction** (O9): what is read when Anderson lands on a state the
    test rejects; which relaxation's cycle the oscillation rule reads now that damping is removed; and a settle rule
    and guarantee for the saturating build, since item 42's guarantee holds only "while the gain clamp stands"
    (PR:4147-4149).
14. **Whether the task should include a measured physiological fit beside H1**, for example the laboratory readout as
    a descriptive reading or as a loss (3.3, 3.4). A loss would move the fitted parameters, so it changes the tested
    model.
15. **Whether to close the gene/protein leak** of item 25 (TS:20-35, options built, none ruled).
16. **The open designs** that close parts of section 1: regions (9.136, OD:257) and adaptation (9.118, OD:238).

**Discrepancies in the registered text, recorded and not fixed** (this pass is read only):

- Item 40 (4) says "**Stable** means the relaxation settles on the state" (PR:4029) and, added 7 December, that the
  test "reads the continuous-time condition" (PR:4042-4044). With "Damping is removed" (PR:4139), the relaxation is the
  undamped map, whose settling is the magnitude test the same paragraph says does not match.
- `limiting_step` is the code default (LRE:731) and has no entry in `configs/registered_rules.json`; it is as-decided
  only through SS:220 and SS:244 (A4).
- The study sheet's reason for computing occupancy before the loop, that "each [compound] enters at one therapeutic
  concentration" (SS:371), predates item 40's ramp and the combined perturbations (completeness, section 5).
- OD:232's sentence on the ratio between the conductance and pool routes refers to a share normalisation the decided
  design withdraws (PR:3160-3162); what sets that ratio without a divisor is unstated.
- `docs/generated/laboratory_label_coverage.md` names no graph build or date, against `CLAUDE.md`'s rule that a
  measurement carries its graph. It was first added in `7b778077` on 7 October 2026 (refute).
