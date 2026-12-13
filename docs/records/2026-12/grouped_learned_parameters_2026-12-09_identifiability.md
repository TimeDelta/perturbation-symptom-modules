# Grouped learned parameters: what binary labels can identify

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** What binary labels can identify of grouped learned parameters, on synthetic graphs (checks I1 to
> I9). One of four passes of the session's answer of 9 December 2026 on grouped learned parameters; the filing note of
> `grouped_learned_parameters_2026-12-09.md` (the synthesis) says what the four are, what the owner said, and where each
> scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 17).
>
> **Independent check.** `grouped_learned_parameters_2026-12-09.check.md` (Opus 5.5) reproduced I1, I3, I5, I6 and the
> I8 and I9 forms within Monte Carlo noise, corrected I7's "no curvature", and found several claims of section 0 hold
> only for a depth-1 graph and a head the project does not have as built. The body is not corrected for it; the
> synthesis keeps what survived.
>
> **Since.** Later the same day the owner wrote: "Right. I wasn't suggesting to LEARN the aggregation operator. Just
> specifying it by type" (14:05 UTC); "also, for the future, i'm not going to be suggesting learning that many extra
> things in an already data-sparse setting" (14:25 UTC; made a rule in CLAUDE.md by commit `8b0bd2ed`); "but i mean the
> exact constants in the saturation function would be different per edge, physiologically" (15:03 UTC); and "yes please"
> (15:15 UTC) to the plan in which each edge's saturation constant is sourced and none is learned. That plan is recorded
> in `docs/open_decisions.md` separately from this filing (drafted as row 9.167); the draft of that row leaves to the
> owner whether an edge with no sourced resting concentration takes a value for a group or stays linear. The learned
> group values designed here answer the question as put at 07:15 UTC.
>
> **Paths.** Names of the session's scratch directory in it (`grouped_params_1209/`, `aggregators_1209/`, absolute
> `/tmp/...` paths) name its working copy, which is not kept; the filing note of
> `grouped_learned_parameters_2026-12-09.md` gives the filed name of each, and its scripts and outputs are under
> `grouped_learned_parameters_2026-12-09/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at `666599cc` (on `main`). Several of its scripts name the session's worktree
> or scratch folder by absolute path; to run one again, point those paths at a checkout of the commit read and at the
> work folder.

Identifiability pass, Opus 5.5, 9 December 2026. **This is not research.** No literature or web page was read, and
nothing physiological is asserted from memory. Every statement is one of three kinds:

- a reading of the repository, cited `path:line` with a short quotation (worktree `record-answers-1208` at `666599cc`
  = origin/main, read only and unchanged);
- mathematics derived here, marked "derived here" and checked numerically in
  `identifiability_checks.py` (checks I1 to I9; output in `identifiability_checks_output.txt`);
- an item marked **needs a Fable pass**.

**Every number below is a test value on a synthetic graph, not physiology.** The planted values (e = 0.5, gain 0.5,
head slope 5, the perturbation sizes and counts) were chosen here to make the arithmetic visible. What carries over to
the project is the *form* of each result (what can be identified at all, and how its standard error scales), not
the size of any standard error.

Files, all in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/grouped_params_1209/`:
this report `identifiability.md`; its log `identifiability.progress.md`; the checks `identifiability_checks.py` and
their output `identifiability_checks_output.txt`; two diagnostics, `fd_sensitivity.py` (finite-difference step) and
`_diag_I7.py` (the null direction in I7); `identifiability_cites.py` with `identifiability_cites_output.txt` (every
repository quotation here found at its cited lines, 21 of 21); `_dev_run.py` runs one section at a time. Other files in that directory
belong to sibling passes of this workflow and were not touched.

"[compound]" stands in quotations for the word the owner asked not to be used. Abbreviations: PR
`docs/preregistration.md`; OD `docs/open_decisions.md` (by line; a row is one line); LRE
`mechanistic_pathway_learning/models/linear_response_encoder.py`; NOH
`mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py`; AGG the previous workflow's
`aggregators_1209/report.md` (sections 0, 1.1 to 1.3, 2.1, 3.2, 3.6, 3.8, 6, 7 and 8 read) and AGG-math its
`math.md` (sections 1 and 2.6, candidate G, read), with refute_math's correction Q18. "SE" is a standard error.

## 0. The answer in brief

**Grouping fits the owner's words and the registered precedents, but binary labels identify a grouped value only
under conditions, and some quantities not at all.** Four derived facts decide most of it (section 2):

- a complete loss passes every edge map as -1, whatever e (OD:201's "f(-1) = -1");
- near rest, e is seen only through the edge's slope g w e;
- anything else that scales the response (a relation's gain, the head's readout slope) takes that slope away and
  leaves only the curvature, whose information grows like x^4;
- at rest, the invisible changes of (gains, e's) number the connected components of the relation-by-group graph.

The six questions, on synthetic graphs (test values; SE = standard error; e in (0, 1], planted 0.5):

- **(a) A per-edge learned e** (the excluded reference). Not identified:
  - SE 1.14 at moderate sizes and 0.25 at large ones, with 10 perturbations on the edge and the other edges' e known;
  - inf for an edge that only held-out perturbations move, or whose target reaches no module node;
  - inf for 92 to 97% of edges when every edge is learned, on a graph with loops.
- **(b) A group e shared by k edges.** SE = s / sqrt(edge-perturbation pairs) while something else pins the scale.
  - At k = 20 with 10 perturbations per edge: 1.29 (small), 0.28 (moderate), 0.08 (large).
  - When every edge's e is learned in groups, the groups' common level is not identified at small or moderate sizes:
    one group's SE stays about 75 whatever k, and at large sizes 90% of fits fall between 0.17 and 1.0.
  - Contrasts between groups are identified: the log-ratio has SE 0.71 at k = 20 and 0.44 at k = 50.
- **(c) A shared operator blend.** Q18 is reproduced: 0.504 and 0.252 at head slopes 3 and 10.
  - Sharing helps as 12.5 / sqrt(k n).
  - Only a perturbation that moves two inputs of one node at once informs it; one moving input gives exactly zero.
  - From single seeds reaching both inputs, SE is 0.5 to 6 at k = 100 with large sizes, and 5 to 130 with small or
    moderate ones.
  - A generalised-mean exponent is informed by one input too, but weakly (SE 0.42 at k = 100, large sizes).
- **(d) A group e with the gain per relation.** Near rest only their product is seen (correlation -0.999).
  - Large perturbations separate them, at a cost of a factor 1.4 to 6 on SE(e).
  - Complete losses separate them too, but only with the gain as a multiplier and the head's curve traced.
  - With e grouped by relation type, 37f (4)'s fallback headroom and that relation's gain are one quantity at rest.
- **(e) Shares from group logits.** Identified as contrasts between groups that meet at nodes. They are slopes at rest,
  so no curvature is needed.
  - SE 0.40 (moderate) and 0.135 (losses+large) at 100 mixed nodes.
  - Not identified from losses alone with the head learned.
- **(f) A group value standing in for spread-out true values.** It leaves an error that more data never removes: 17 to
  46% of the target here.
  - A sourced value within a factor 1.4 beats it everywhere tested.
  - Per-edge learning is worse than the group.
  - Shrinkage toward the group gives the group's error.

**Must be sourced or fixed**, because labels cannot identify it (section 10):

- per-edge e;
- the common level of the groups, unless sourced edges pin the scale;
- one of a relation's gain and that relation's group e wherever the data are mostly small, or else the grouping
  should cross relation types;
- operator blends;
- shares of groups that never meet another group;
- the spread within a group.

**For the owner** (section 11): whether "no learned per edge" bears on 37h's per-pair offset (PR:3219), with five
more questions.

## 1. Setting

### 1.1 What the owner's words allow, as this pass reads them

The owner, 9 December 2026 (from the task text; not yet in the repository): "It can't be a separate param per edge
though obviously"; asked what that meant, "I meant no learned per edge"; and "The edges could be grouped or something
with learned params". So a **sourced** per-edge constant is allowed, a **learned** parameter is not set edge by edge,
and a learned parameter **shared by a group of edges** is allowed. The registered precedents this pass builds on:

- 37f (4): "a learned headroom per relation type as the fallback where no value is sourced" (PR:3135). Since one
  edge's headroom is its map's ceiling e/(1 - e) = K/S0 (OD:201: "f rises toward K / S0"), a learned headroom per
  relation type is a group-learned e with groups = relation types (derived here from OD:201).
- The gain per relation and channel: `relation_gain` returns "self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)"
  of a logit per relation and channel (LRE:1302-1307).
- An operator already learned per group: the cross-relation statistic `power_mean`, "with a learned exponent per node
  type" (LRE:195-196; the parameter at LRE:613-614).
- 37g: a learned parameter "is clamped to whatever bound its own evidence supplies, and one with no bound of any kind
  stays fixed" (PR:3167-3168), with the owner's reason that "leaving it unbounded leaves the amount of error it absorbs
  unbounded" (PR:3170-3171).
- 37h: an unsourced affinity "starts at the median of the sourced pairs of its class in log space, with a per-pair
  offset shrunk toward the class value" (PR:3218-3219); 37j uses the same shape for carrier shares, "learned from the
  class median in log space with a per-[compound] offset and a soft clamp" (PR:3306-3307). 37h's per-pair offset is a
  learned quantity per `targets` edge. **Whether "no learned per edge" bears on it is a question for the owner, not
  answered here** (section 11, question 1).

### 1.2 The per-edge map and the readout

- The map is 9.81 note (2)'s: "For a Michaelis-Menten edge with elasticity at rest e = K / (K + S0), the fractional
  change of the rate for a fractional change x of the ligand is f(x) = e x / (1 + (1 - e) x), with f'(x) = e / (1 +
  (1 - e) x)^2: f(-1) = -1, f'(0) = e, and f rises toward K / S0" (OD:201).
- The readout is the noisy-OR head: "P(symptom s | perturbation p) = 1 - (1 - leak_s) * prod_k (1 - link_{k,s} *
  activation_k(p))" (NOH:16-17), each module's activation "torch.sigmoid(activation_logit)" of a learned readout
  weight times the gated pool of node values plus a learned bias (NOH:232-233). Labels are binary present/absent.
- Held-out perturbations are whole: "a [compound] is held out whole when any of its targets is in it" (PR:1875), and
  "no label of a held-out perturbation enters training" (PR:3608).

### 1.3 The synthetic designs (derived here; test values)

- **Head.** Two modules and four symptoms: module readout slopes +5 and -5 (15 as a check), biases -1, link logits 1
  (linked pairs, link 0.73) and -3 (others, 0.047), leak logits -2.5 (0.076). Where stated, Q18's logistic head
  (logit b0 + b1 y, b0 -1) is used instead to reproduce the earlier numbers.
- **Nuisance settings.** N0: head and gain known. N1: head learned, gain known. N2: head and gain learned. "Learned"
  means estimated jointly; its SE is the diagonal of the inverse Fisher information over all learned parameters.
  Where the Fisher information is singular and the null direction loads on the parameter, the SE is reported as inf.
- **Depth-1 design** (I2 to I4, I6 B, I8): 100 edges, each from its own source to its own target, one relation, held
  weight 1 (the held `weight` is "1 for every edge but the driving-force edges of the computed membrane-potential
  build", `mechanistic_pathway_learning/graph/reactome_import.py:506-507`), target i read by module i mod 2; each perturbation
  moves one source by x, held as a seed; the target is gain x f(x, e).
- **Depth-2 chains** (I6 C): s -> a -> b; module 0 reads b, module 1 reads a; half the perturbations seed s and half seed
  a, so seeds enter at two depths.
- **Random graph** (I9): 80 nodes, 197 edges with loops, 4 relation types, 70% positive signs, gain 0.4 and e 0.5,
  settled by iteration to a tolerance of 1e-14 with the floor at -1; 400 single-seed perturbations, of which those
  seeding 12 held-out nodes are held out whole (71) and the rest train (329).
- **Perturbation regimes** for x (the seed's fractional change): small U(-0.1, 0.1); moderate U(-0.5, 0.5); large
  U(-0.95, 3); losses (x = -1 only); losses+small and losses+large (half complete losses, half the other regime).
- **Method.** Fisher information of binary labels, J^T diag(1/(p(1 - p))) J, with J by central finite differences
  (the step does not matter: `fd_sensitivity.py` gives the same near-null eigenvalues at h = 1e-5, 1e-6 and 1e-7). I4
  checks the asymptotics by simulated labels, maximum-likelihood fits, profile likelihoods and replicate fits. Medians
  over 10 to 50 random draws of the design are reported.

## 2. Four facts that decide most of the answers (derived here; I1, I3, I6 A)

1. **A complete loss passes every edge map unchanged in e.** f(-1, e) = -1 at every e (OD:201 states "f(-1) = -1";
   I1 prints -1 at e = 0.1, 0.3, 0.5, 0.8, 1). So a gene loss held at -1 says nothing about the e of its own
   out-edges. In the multiplier form (message g w f(x, e), the gain placed as the encoder places it today) the message
   of a complete loss is exactly -g w, so the loss reads the gain alone (I6 B).
2. **Near rest, e is read only through the slope.** d f / d e = x (1 + x) / (1 + (1 - e) x)^2 (I1: matches finite
   differences to 4e-11). It vanishes at x = 0 and at x = -1, and is about x near rest, so the Fisher information
   about e grows like x^2: with two observations at +-x and unit noise, SE(e) x |x| = 0.707 at every small x (I1).
3. **Anything else that scales the response takes the slope from e, leaving only the curvature.** If a free scale
   multiplies the response (a head's readout slope, a gain), the part of d f / d e that the scale cannot absorb is
   d f / d e - f / e = e x^2 / (1 + (1 - e) x)^2 (I1: matches to 4e-17). Its information grows like x^4, so SE(e)
   grows like 1/x^2: SE x x^2 = 1.414 at every small x, that is 141 at x = +-0.1 against 7.1 with the scale known.
   **One complete loss restores the slope reading** (141 falls to 7.1), because by fact 1 it pins the scale and not e.
4. **At rest, (gain, e) enter only through each edge's slope W = g_r w e_G** (from f'(0) = e, OD:201). A change of
   the gains and the e's that keeps every W is invisible to every small perturbation, in any graph. The number of such
   invisible directions is the number of connected components of the graph whose vertices are relation types and
   e-groups, joined wherever some edge has that relation and that group (derived here: the log-slope is log g_r +
   log e_G, a two-way layout whose rank deficiency is its number of components). I6 A checks it on four layouts:
   groups equal to relation types, 3 invisible directions of 3 (one per relation, its g x e); two groups inside each
   of 3 relations, 3; groups crossing relations (each group in two relations, or every pair present), 1. The Fisher
   information at x = +-0.003 has exactly that many eigenvalues below 1e-3 of the largest in each case.
   A head's readout slope per module joins this layout in a graph of depth 1 (a module that reads only first-hop
   targets): there the label sees c_k g_r e_G, and a common scale of everything a module reads is invisible at rest.
   With 100 edges learned one by one, the Fisher information has two near-null eigenvalues (1.1e-9 and 1.5e-9 of the
   largest), one per module, the same at finite-difference steps 1e-5 to 1e-7 (`fd_sensitivity.py`). Where seeds
   enter at different depths, the head's slope is separated from W (I6 C), but g and e never are at rest.

## 3. (a) A per-edge learned e (the reference the owner excluded)

I2, depth-1 design, one edge's e learned, the other 99 known; noisy-OR head slope 5; medians over 10 draws.

| Perturbations moving the edge | small | moderate | large | losses | losses+small | losses+large |
| --- | --- | --- | --- | --- | --- | --- |
| n = 2, head learned (N1) | 10.5 | 2.98 | 0.629 | inf | 28.9 | 2.84 |
| n = 10, N1 | 5.32 | 1.14 | 0.252 | inf | 7.16 | 0.314 |
| n = 50, N1 | 2.45 | 0.501 | 0.113 | inf | 3.29 | 0.164 |

- **With e in (0, 1] and a planted 0.5, an SE above about 0.25 means the labels do not locate e.** Only large
  perturbations, about 10 or more of them on the one edge, bring a single edge's SE to 0.25; small or moderate ones
  never do at n <= 50.
- **When every edge's e is learned edge by edge** (with the head learned), the median SE over edges is inf (small),
  115 (moderate) or 2.76 (large, n = 10): fact 4's per-module scale is then free. Within one module, the log-ratio of
  two edges' e is identified: SE 3.28 (moderate), 0.732 (large) (I3, last block, k = 1).
- **An edge that no training perturbation moves has no information at all** (I2; I9 finds 11 of 197 such edges in the
  random graph, and 8 to 10 edges moved only by held-out perturbations). Under per-edge learning its value stays where
  it was initialised. Held-out perturbations are whole (PR:1875), so this is the common case for the edges nearest a
  held-out seed.
- **An edge whose target reaches no module node has no information either** (I9: 12 of 197).
- I8 shows what this does to held-out predictions (section 8): per-edge learning is the worst of the options tested.

## 4. (b) A group-learned e shared by k edges

### 4.1 While something else pins the scale (I3)

Depth-1 design, n = 10 perturbations per edge, the group's k edges among 100, the other edges' e known (sourced),
head learned (N1; N2 gives the same numbers in depth 1, because there the gain is a multiple of the head's slope).
Medians over 10 draws.

| Regime | head slope | k = 1 | k = 5 | k = 20 | k = 100 (every edge; nothing else pins the scale) | k = 100, head known (N0) |
| --- | --- | --- | --- | --- | --- | --- |
| small | 5 | 5.06 | 2.36 | 1.29 | inf | 0.521 |
| moderate | 5 | 1.18 | 0.531 | 0.281 | 75.6 | 0.110 |
| large | 5 | 0.245 | 0.138 | 0.0796 | 1.81 | 0.0311 |
| losses only | 5 | inf | inf | inf | inf | inf |
| losses+small | 5 | 7.37 | 3.54 | 1.87 | inf | 0.742 |
| losses+large | 5 | 0.351 | 0.189 | 0.110 | 1.57 | 0.0449 |
| small | 15 | 1.78 | 0.835 | 0.435 | inf | 0.174 |
| moderate | 15 | 0.502 | 0.191 | 0.111 | 4.03 | 0.0436 |
| large | 15 | 0.262 | 0.139 | 0.0823 | 0.472 | 0.0327 |
| losses+large | 15 | 0.438 | 0.200 | 0.114 | 0.519 | 0.047 |

- **The scaling law (derived here: Fisher information adds over edges and perturbations).** While the scale is
  pinned, SE(e_G) = s / sqrt(sum over the group's edges of the perturbations that move them), with s a constant of the
  regime and the head. I3 checks it: SE x sqrt(k n) = 3.65 to 3.95 (moderate), 1.40 to 1.67 (losses+large), 15.6 to
  18.5 (small), across (k, n) = (1, 10), (5, 10), (20, 10), (20, 2), (20, 50). So to bring SE(e_G) to 0.1 in this
  design needs about (s/0.1)^2 edge-perturbation pairs: about 1,500 at moderate sizes, 230 with half losses and half
  large, and 30,000 at small sizes (test values; s falls as the head's slope rises: at slope 15, moderate, s is about
  1.6).
- **Small perturbations barely identify a group e** even at k = 20 (SE 1.29 at slope 5, 0.435 at slope 15): fact 2.
- **Complete losses add nothing at the seed's own out-edge** (fact 1): "losses only" is inf at every k, and
  losses+large is worse than large alone (0.110 against 0.0796 at k = 20) because half of its perturbations are spent on
  losses.

### 4.2 When every edge is in a learned group (I3, last block)

100 edges in 100/k groups of k, all learned, head learned, slope 5:

| Regime | SE(one group's e), k = 5 / 20 / 50 / 100 | SE(log e_G1 - log e_G2), k = 1 (same module) / 5 / 20 / 50 |
| --- | --- | --- |
| small | inf / inf / inf / inf | 15.8 / 6.98 / 3.36 / 2.10 |
| moderate | 76.3 / 76.7 / 75.0 / 75.5 | 3.28 / 1.47 / 0.711 / 0.441 |
| large | 1.80 / 1.75 / 1.82 / 1.76 | 0.732 / 0.397 / 0.198 / 0.124 |
| losses+large | 1.60 / 1.66 / 1.60 / 1.56 | 1.09 / 0.572 / 0.272 / 0.176 |

- **The level of the group values is then not identified at small or moderate sizes, and only weakly at large ones,
  whatever k**: one group's SE does not fall with k (75 to 77 at moderate). This is fact 4: the head's readout slope
  absorbs a common scale of everything it reads.
- **Contrasts between groups are identified, and improve as 1/sqrt(k)**: the log-ratio of two groups' e has SE 0.71
  at k = 20 and 0.44 at k = 50 (moderate).
- So in a graph of depth 1, a group e is identified **relative to** whatever else pins the head's scale: sourced
  values on other edges (section 4.1), or seeds entering at different depths (I6 C), or complete losses read through
  a known head (fact 3). In the project's graph, how much pins the scale is a property of the real graph and data;
  section 10 names the measurement.

### 4.3 Profile likelihood and replicate fits (I4)

Labels simulated from the planted model; maximum-likelihood fits with the head learned; the 95% profile interval is
where twice the drop in log-likelihood is at most 3.84, searched over e in [0.01, 1].

| Case | e_hat | Fisher SE | Wald 95% | Profile 95% |
| --- | --- | --- | --- | --- |
| k 20, small | 0.455 | 1.29 | +-2.5 | [0.01, 1.00], the whole range |
| k 20, moderate | 0.284 | 0.291 | +-0.57 | [0.01, 0.70] |
| k 20, losses+large | 0.436 | 0.116 | +-0.23 | [0.20, 0.75] |
| k 100, losses+large (scale free) | 0.452 | 1.59 | +-3.1 | [0.20, 0.70] |
| k 100, large (scale free) | 0.212 | 1.96 | +-3.8 | [0.10, 1.00] |

Replicates, 30 label draws on one design each:

- k 20, losses+large: quantiles (5, 25, 50, 75, 95%) 0.341, 0.456, 0.521, 0.592, 0.991. IQR/1.349 = 0.101 against
  the Fisher SE 0.111. The SD is 0.187 because 7% of fits sit at the bound e = 1 (a linear edge).
- k 100, losses+large: 0.167, 0.483, 0.589, 0.768, 1.0; IQR/1.349 = 0.211 against a local Fisher SE of 1.62; 10% at
  e = 1.
- k 100, large: 0.29, 0.409, 0.491, 0.659, 0.968; IQR/1.349 = 0.186 against 1.71.

Reading: where the scale is pinned, the Fisher SE is right in the core and the estimate has a tail to e = 1. Where the
scale is free, the local Fisher overstates the spread, because the head can follow a change of e only locally, but
the fits still spread over most of (0, 1] (5 to 95% from 0.17 to 1.0). **Either way, a group e is not located by
labels unless it is large perturbations, many edges and a pinned scale together.**

## 5. (c) A group-learned operator blend shared by k nodes (I5)

The blend is AGG-math 2.6's mixture y = (1 - lambda)(m1 + m2) + lambda((1 + m1)(1 + m2) - 1), lambda 0 the decided sum
and 1 the product of factors; and the generalised mean of the factors, 1 + y = (sum_i pi_i (1 + m_i)^p)^(1/p).

**Reproduced.** One node, both inputs moved together, m ~ U(-0.5, 0.5), N = 500, planted lambda 1, logistic head
b0 = -1, medians over 50 draws: SE(lambda) 1.229 (head slope b1 = 1), 0.504 (b1 = 3) and 0.252 (b1 = 10) with the
head known; 1.302, 0.561 and 0.339 with it learned. refute_math's Q18 gave 1.24, 0.506 (0.563 learned) and 0.253.
So the earlier correction stands: the SE depends on the head slope, and at b1 = 3 the labels cannot tell sum from
product at moderate sizes (an SE of 0.5 on a quantity whose two candidate values are 0 and 1).

**Extended with k** (combined perturbations: each of n perturbations per node moves both inputs; b1 3, head learned):

| n per node | k = 1 | k = 5 | k = 20 | k = 100 | SE x sqrt(k n) |
| --- | --- | --- | --- | --- | --- |
| 10 | 5.14 | 1.74 | 0.875 | 0.398 | 12.3 to 12.6 (16.2 at k = 1, where 10 labels hardly pin the head) |
| 50 | 1.78 | 0.784 | 0.395 | 0.178 | 12.4 to 12.6 |

- **Sharing helps exactly as 1/sqrt(k n)**: a lambda shared by 100 nodes, each moved 50 times by perturbations that
  move both its inputs, has SE 0.18 here.
- **But a perturbation that moves only one input of a node says nothing about lambda: the information is exactly 0**
  (I5: d y / d lambda = 0 to machine precision with m2 = 0). Lambda acts only through the cross term m1 m2
  (AGG-math 2.6 (d)). In the project, a single-target perturbation moves two inputs of one node only where its seed
  reaches both by two paths, or where a combined perturbation or a compound with two targets is presented.
- **Convergent paths** (one seed reaching both inputs through edges of gain 0.5 and e 0.5, so each input moves by
  0.5 f(x, 0.5) and the cross term is its square): SE at k = 100, n = 10 is 128 (small), 4.79 (moderate), 0.896
  (large) and 0.514 (losses+large) with the logistic head, and 106, 5.66 and 5.79 (moderate, large, losses+large) with
  the noisy-OR head. **So a blend shared by 100 nodes is not identified from single-seed perturbations at these test
  values, except at large sizes with a steep head.** Every extra hop multiplies the cross term by the square of a
  slope below one (derived here).
- **The generalised mean is different: one moving input informs p**, because its second order is (p - 1)/2 times the
  share-weighted variance of the messages (AGG-math 2.6 (a)), and that variance is not zero when one message moves.
  SE(p) at k = 100, n = 10, planted p = 1: 2.50 (one input, moderate), 0.42 (one input, large), 0.949 and 0.13 (both
  inputs); planted p = 0 (the geometric mean): 2.55, 0.323, 1.03, 0.132. It needs large perturbations and about a
  hundred nodes to reach an SE of 0.1 to 0.4. (The generalised mean does not contain the product of required factors:
  AGG-math 2.6 (a), M18.)
- **The encoder's existing group-learned exponent** (`power_mean`, "with a learned exponent per node type",
  LRE:195-196) behaves differently again. Its value is "sum_r m_r |m_r|^(p-1) / sum_r |m_r|^(p-1)" with each
  magnitude clamped at 1e-30 (LRE:701-704). With one moving message of 0.37 and two zero messages, it is 0.1233 at
  p = 1 (the mean), 0.1839 at 1.01, 0.2446 at 1.02, 0.3469 at 1.05, and 0.37 from about p = 1.1 on (I5). So one moving
  message informs p only through the 1e-30 clamp and only within about 0.1 of p = 1 (derived here; an observation
  about code that is not in the decided design, recorded because it is the one group-learned operator already built).

## 6. (d) A group-learned e together with the gain per relation and channel (I6)

**At rest, only their product is identified** (fact 4). The gain multiplies the message today (`relation_gain`,
LRE:1302-1307), and whichever of three places it takes on a saturating edge, its slope at rest is g w e:

- multiplier: g w f(x, e) (the encoder's place today);
- exponent: (1 + w f(x, e))^g - 1 (the only place that keeps the floor, AGG 1.2, "Only the exponent keeps the floor");
- inside the map: f(g w x, e).

So with the e-groups equal to the relation types, as 37f (4)'s "learned headroom per relation type" would make them
(PR:3135), **each relation's g and e are one quantity at rest**, and a crossing grouping leaves one invisible direction
per connected component (I6 A).

**What separates them** (I6 B: depth 1, one relation and one group of 100 edges, n = 10 each, head known to isolate
the pair; I6 C: depth-2 chains with seeds at two depths and the head learned). SE(e) with g known, then with g
learned, and the correlation of the two estimates:

| Regime | multiplier (B) | exponent (B) | inside (B) | multiplier, head learned (C) |
| --- | --- | --- | --- | --- |
| small | 0.525 -> 13.7 (corr -0.999) | 0.519 -> 26.6 (-1.000) | 0.524 -> 13.6 (-0.999) | 0.843 -> 23.4 (-0.999) |
| moderate | 0.111 -> 0.523 (-0.977) | 0.108 -> 1.02 (-0.994) | 0.108 -> 0.563 (-0.982) | 0.191 -> 0.906 (-0.978) |
| large | 0.031 -> 0.091 (-0.937) | 0.036 -> 0.215 (-0.986) | 0.030 -> 0.073 (-0.914) | 0.120 -> 0.172 (-0.731) |
| losses only | inf -> inf; SE(g) 0.029 | inf -> inf; SE(g) inf | 0.044 -> inf | inf -> inf |
| losses+small | 0.746 -> 0.747 (-0.056) | 0.733 -> 37.6 (-1.000) | 0.062 -> 1.46 (-0.999) | 1.08 -> inf |
| losses+large | 0.044 -> 0.053 (-0.547) | 0.052 -> 0.311 (-0.985) | 0.035 -> 0.062 (-0.825) | 0.140 -> 0.142 (-0.159) |

- **Near rest the pair is confounded**: the correlation of the two estimates is -0.999 or -1.000 and learning g
  multiplies SE(e) by 14 to 50.
- **Large perturbations separate them through the curvature** (fact 3), at a cost of a factor 1.4 to 6 on SE(e).
- **Complete losses separate them in the multiplier form, and only there.** A loss sends exactly -g w (fact 1), so it
  reads g alone (SE(g) 0.029 from losses only) and leaves the small perturbations to read e: with half losses and half
  small perturbations, learning g costs nothing (0.746 -> 0.747, correlation -0.06). In the exponent form a loss
  gives the factor 0^g = 0 whatever g and e, so it carries nothing (inf). Inside the map a loss reads f(-g, e), one
  number for two unknowns.
- **The separation by losses needs the head's curve pinned.** With the head learned in the depth-2 design, losses plus
  small perturbations leave the pair unidentified (inf), because the head is then seen only at a few module values
  and can bend to fit them; losses plus large perturbations, which trace the head's curve, separate the pair fully
  (0.140 -> 0.142, correlation -0.16).
- **In the random graph with loops (I9)**, grouping e by relation type with the four gains also learned: SE 2.2 to
  3.8 at moderate sizes (against 0.45 to 0.78 with the gains known), and 0.23 to 0.29 with half losses and half large
  (against 0.19 to 0.23). A grouping that crosses relation types (three groups by the target node's kind) leaves one
  invisible direction instead of four, and gives 1.26 to 1.37 at moderate sizes with the gains learned.

**So the pair is identifiable, but not from labels near rest.** It needs large perturbations whose sizes spread
enough to trace the head's curve, or, in the multiplier form only, complete losses together with such perturbations.
If the gain moves to the exponent (the place AGG 1.2 found keeps the floor), complete losses stop helping, and only
large partial perturbations separate g from e. If e is grouped by relation type, as 37f (4)'s fallback has it, then
the fallback headroom and the relation's gain are the same quantity at rest. **One of the two would have to be fixed
or sourced wherever the training perturbations are mostly small**, or the grouping of e chosen to cross relation types
(fact 4). Which perturbations the data hold is a property of the data, not of this synthetic test (section 10).

## 7. (e) Per-node shares from group logits, normalised at each node (I7)

The form tested (derived here): at a ROUTES node (AGG 1.1 row 1: isozymes as routes, whose shares "come from the
weights"), route i's share is pi_i = omega_i exp(theta_G(i)) / sum over the node's routes of omega_j exp(theta_G(j)),
with omega a held or sourced per-edge weight (1 here) and theta one learned logit per group; 1 + y = sum_i pi_i (1 +
m_i), so the loss of route i gives y = -pi_i.

- **A node whose routes all belong to one group says nothing**: its shares are 1/n whatever theta (I7: the largest
  derivative of any label probability is 5.6e-11, finite-difference noise).
- **A common shift of all logits is invisible** (softmax invariance; I7: the two derivatives cancel exactly), so one
  group is the reference, fixed at 0.
- **Only contrasts between groups that meet at a node are identified**, and only within each connected component of
  the graph of groups joined by shared nodes (derived here; I7: with A and B meeting, C alone and D meeting C, SE(B -
  A) 0.381 and SE(D - C) 0.364, while C - A and D - A are inf).
- **Shares are slopes at rest**, unlike e: a partial change of route i moves the node by pi_i x. So no curvature is
  needed. The SE of the contrast Delta = theta_B - theta_A (planted 0.5) from k mixed nodes (two A and two B routes
  each), n = 5 perturbations per route, with 20 single-group nodes beside them, head learned (head known in brackets):

| Regime | k = 1 | k = 5 | k = 20 | k = 100 |
| --- | --- | --- | --- | --- |
| small | inf (15.4) | inf (6.92) | inf (3.56) | inf (1.57) |
| moderate | 3.52 (3.17) | 1.65 (1.46) | 0.858 (0.718) | 0.399 (0.322) |
| losses only | inf (1.63) | inf (0.497) | inf (0.234) | inf (0.104) |
| losses+small | 4.96 (2.33) | 1.75 (0.723) | 0.981 (0.330) | 0.654 (0.148) |
| losses+large | 1.15 (1.14) | 0.521 (0.481) | 0.283 (0.240) | 0.135 (0.107) |

- **Losses alone identify the shares only if the head is known.** With losses only, the module values take three
  levels, and a learned head can bend to fit them: the Fisher information is singular to machine precision, along a
  direction that is mostly the head's parameters with a loading of 0.0046 on Delta (`_diag_I7.py`). With a spread of
  sizes the head's curve is traced and the contrast is identified, at 1/sqrt(k) (0.135 at k = 100 with half losses and
  half large).
- So group logits for shares meet "no learned per edge" and are identifiable as contrasts, provided the groups meet
  at many nodes and the perturbations' sizes spread. A group whose routes never share a node with another group's
  routes needs a sourced value or a fixed one.

## 8. (f) A group value standing in for heterogeneous true per-edge values (I8)

Design: 100 edges in one group, true logit e_i ~ N(0, sigma^2), so each edge's headroom e/(1 - e) = K/S0 (OD:201)
spreads by a factor exp(sigma) per SD; gain 0.5, head known, n = 10 training perturbations per edge. The group value e*
is the one the labels converge to (the minimiser of the expected negative log-likelihood under the true values). A
held-out perturbation moves an edge by x, and the error is in the target's value. Compared:

- the group value e*;
- a sourced per-edge value with an error of tau on logit e, that is a factor exp(tau) on K/S0 (tau 0.35: about 1.4;
  tau 0.7: about 2);
- per-edge learning (excluded; the reference): the true value plus its own Fisher SE, clipped to [0.01, 1];
- shrinkage toward the group, 37h's shape: a precision-weighted mean in logit space, with sigma assumed known (an
  upper bound on what it can gain).

RMS error over the 100 edges, trained on moderate perturbations (the other training regimes agree to the third
decimal); the RMS target value is given for scale:

| Held-out x | RMS target | group | sourced tau 0.35 | sourced tau 0.7 | per-edge learned | shrunk to group |
| --- | --- | --- | --- | --- | --- | --- |
| sigma 0.5: -1.0 | 0.500 | 0 | 0 | 0 | 0 | 0 |
| -0.5 | 0.167 | 0.029 | 0.018 | 0.034 | 0.112 | 0.029 |
| +0.1 | 0.025 | 0.0064 | 0.0037 | 0.0079 | 0.022 | 0.0065 |
| +0.5 | 0.106 | 0.031 | 0.020 | 0.037 | 0.105 | 0.031 |
| +2.0 | 0.281 | 0.102 | 0.066 | 0.146 | 0.493 | 0.102 |
| sigma 1.0: -1.0 | 0.500 | 0 | 0 | 0 | 0 | 0 |
| -0.5 | 0.179 | 0.040 | 0.015 | 0.033 | 0.112 | 0.041 |
| +0.1 | 0.029 | 0.0092 | 0.0036 | 0.0072 | 0.022 | 0.0092 |
| +0.5 | 0.127 | 0.046 | 0.021 | 0.034 | 0.102 | 0.046 |
| +2.0 | 0.368 | 0.168 | 0.065 | 0.128 | 0.450 | 0.173 |

- **A group value leaves an error that more data does not remove.** Its size is set by the spread within the group:
  17 to 29% of the target at |x| <= 0.5 with sigma 0.5 and 22 to 36% with sigma 1, and 36% and 46% at x = +2,
  where the headrooms differ most. Training on more perturbations shrinks only the group's own SE (section 4), not this.
- **Complete losses at the edge carry no error at all**: f(-1, e) = -1 for every e (fact 1). A held-out gene loss is
  predicted exactly at its seed's out-edges whatever value e takes; the error enters one hop further on.
- **A sourced value within a factor 1.4 beats the group everywhere; within a factor 2 it beats the group at sigma 1
  and is close to it at sigma 0.5** (worse at x = +2: 0.146 against 0.102).
- **Per-edge learning is the worst option at these test values**, because each edge's SE (median 1.11 at moderate,
  0.55 with half losses and half large) is larger than the spread it is trying to resolve: 0.493 against 0.102 at
  x = +2.
- **Shrinkage toward the group gives the group's error**, for the same reason: the per-edge data are too weak to pull
  any edge away from the group value. 37h's per-pair offset would earn its place only where an edge's own information
  is comparable to the spread (derived here: the weight on the data is sigma^2 / (sigma^2 + SE^2) in logit units; at
  the median edge, with SE in logit units about 4 times the SE in e near e = 0.5, it is 0.01 to 0.05 at sigma 0.5 and
  0.05 to 0.16 at sigma 1).
- An edge moved only by held-out perturbations (8 to 10 of 197 in I9) takes the group value under grouping, and its
  initial value under per-edge learning.

## 9. The same questions on a random graph with loops (I9)

80 nodes, 197 edges with loops, 4 relation types, gain 0.4 and e 0.5, settled to its fixed point (27 iterations at
moderate sizes, 34 with half losses and half large; 0.6% of node values at the floor in the latter); 329 training
perturbations and 71 held out whole by seed node; noisy-OR head learned.

| | moderate | losses+large |
| --- | --- | --- |
| training perturbations moving an edge's source by more than 0.02 (median over edges) | 12 | 32 |
| edges with exactly zero information | 23 of 197 (12 whose target reaches no module node, 11 whose source no training perturbation moves) | the same 23 |
| edges moved only by held-out perturbations | 10 | 8 |
| (a) every edge's e learned one by one: share of edges with SE inf | 0.97 | 0.92 |
| (a) one edge learned, the rest known: median SE (10th percentile) | 17 (1.9) | 5.91 (0.636) |
| (b) e grouped by relation type (44 to 53 edges each), gains known | 0.45 to 0.78 | 0.19 to 0.23 |
| (b) the same, gains learned | 2.2 to 3.8 | 0.23 to 0.29 |
| (b) e grouped by the target's kind, crossing relations (63 to 70 edges), gains known | 0.36 to 0.48 | 0.15 to 0.19 |
| (b) the same, gains learned | 1.26 to 1.37 | 0.17 to 0.21 |

The graph with loops behaves as the depth-1 and depth-2 designs predict. Per-edge learning is unidentified almost
everywhere. Groups of about 50 edges reach SEs of about 0.2 only with large perturbations. Learning the gains costs a
factor of 3 to 5 at moderate sizes and little at large ones. A crossing grouping costs less than a grouping by
relation type when the gains are learned. **Even the best case here (SE about 0.2 on a planted 0.5) locates e only
roughly.**

## 10. What labels cannot identify, and so must be sourced or fixed

| Quantity | Identified from binary labels? | What it takes | Otherwise |
| --- | --- | --- | --- |
| A per-edge e, learned (excluded by the owner) | No. SE above 0.25 at n <= 10 except at large sizes; inf for an edge no training perturbation moves or whose target reaches no module node | Ten or more large perturbations on that edge with the scale pinned | Sourced (9.81 note (3)'s K and S0, OD:201) or grouped |
| The level of a group e, when every edge's e is learned in groups | No at small or moderate sizes; weakly at large ones (90% of fits between 0.17 and 1.0) | Something that pins the head's scale: sourced e on other edges, seeds entering at different depths, or complete losses read through a pinned head | Sourced on enough edges, or fixed |
| A group e relative to sourced edges or to another group | Yes at moderate to large sizes; no at small ones | SE = s / sqrt(edge-perturbation pairs); s about 4 (moderate), 1.5 (losses+large), 17 (small) at head slope 5 | - |
| A group e together with the gain of the same relation type | Only their product near rest (corr -0.999); separated by large perturbations, and in the multiplier form also by complete losses with the head's curve traced | Large perturbations with a spread of sizes | Fix or source one of the two, or group e across relation types (one invisible direction per connected component) |
| An operator blend (sum to product) shared by k nodes | Only from perturbations that move two inputs of one node at once; exactly nothing from one moving input; SE 0.5 to 6 at k = 100 from convergent single seeds | Combined perturbations, or many convergent paths with large sizes | Fixed by node kind from the physiology (AGG's operator table), which is what "the version closest to physiology" asks |
| A generalised-mean exponent shared by k nodes | Weakly: SE 0.42 (one input) to 0.13 (two) at k = 100 with large sizes; 1 to 2.5 at moderate | Large sizes, about a hundred nodes | Fixed |
| Shares from group logits | Contrasts only, within groups that meet at nodes; slopes at rest, so no curvature needed; not from losses alone with the head learned | A spread of sizes; many mixed nodes (SE 0.135 at k = 100) | A group that never meets another: sourced or fixed |
| The spread within a group | Never removed by more data: it sets the group's error floor for held-out perturbations (17 to 46% of the target here) | - | Per-edge sourced values where the spread matters (within a factor 1.4 they beat the group everywhere tested) |

## 11. Questions only the owner can answer

1. **Does "no learned per edge" bear on 37h's per-pair offset** ("a per-pair offset shrunk toward the class value",
   PR:3219), a learned quantity per `targets` edge, and on 37j's per-[compound] offset for carrier shares (PR:3307)?
   Both were ruled before 9 December. This pass does not answer it. It records only that, at the test values of I8,
   shrinkage toward the group gave the group's own error, because per-edge information was weak.
2. **Where e is grouped by relation type** (37f (4)'s "learned headroom per relation type", PR:3135), the relation's
   gain and its fallback headroom are one quantity at rest. Is one of them fixed, or sourced? Or is the grouping of e
   to cross relation types?
3. **The gain's place.** In the multiplier form, complete losses read the gain apart from e. In the exponent form,
   which AGG 1.2 found to be the only one that keeps the floor, they read nothing. Should identifiability weigh in
   that choice? Under CLAUDE.md's modelling rule it would be a numerical reason, needing the stated justification.
4. **Learned blends.** Is a learned blend between operators wanted at all, given that its information comes only from
   perturbations that move two inputs of one node at once? The alternative is AGG's fixed table, chosen per node kind
   from the physiology.
5. **37g and a group e whose level the labels cannot locate.** 37g's rule is that "one with no bound of any kind stays
   fixed" (PR:3167). Does the map's own range, e in (0, 1], count as a bound that its "own evidence supplies"? Or does
   a group e with no sourced range stay fixed?
6. **The real graph's numbers.** For each group, a script can count the training perturbations that move its edges and
   compute the Fisher information on the current graph. That is engineering. Interpreting it for a decision is
   research (CLAUDE.md "Models"). Should it be run, and on which graph build?

## 12. Needs a Fable pass

1. How homogeneous e (K/S0) is within each candidate grouping: relation type, target family, node kind. The spread
   sigma sets the group's error floor (section 8), and the choice of groups should make it small.
2. Which edges' K and S0 can be sourced. 9.81 note (3) already sends "Compiling the list" to research (OD:201).
   Sourced values on part of the graph are also what pins the scale for the groups (section 4.2).
3. Whether any physiology has a blend between a sum and a product of factors (AGG-math 2.6 (b)), and which operator
   each node kind takes (AGG section 7).
4. Whether routes that share a group logit (isozymes of one family, for example) have similar shares in the
   physiology, so that a group logit is a fair stand-in.

## 13. Checks run, and what could not be established

| Check | What it tests | Result in brief |
| --- | --- | --- |
| I1 | The map's derivatives, the part a free scale cannot absorb, the SE scaling near rest, the effect of one loss | f(-1, e) = -1; SE times abs(x) = 0.707 (scale known), SE times x^2 = 1.414 (scale free); one loss 141 -> 7.1 |
| I2 | (a) per-edge e | Table in section 3 |
| I3 | (b) group e against k, n, regime, head slope; every edge grouped; contrasts | Section 4.1 and 4.2 |
| I4 | Profile likelihoods; 30 replicate fits in three cases | Section 4.3 |
| I5 | (c) Q18 reproduced; blend shared by k; one input; convergent paths; generalised mean; LRE power_mean | Section 5 |
| I6 | (d) rank of the at-rest layout; the pair (g, e) under three gain placements; depth-2 with the head learned | Section 6 |
| I7 | (e) shares from group logits | Section 7 |
| I8 | (f) group against sourced, per-edge and shrunk values for held-out perturbations | Section 8 |
| I9 | All of it on a random graph with loops and a whole-perturbation split | Section 9 |

The full run took 279 s and exited 0. `identifiability_cites.py` finds all 21 repository quotations at their cited
lines. `fd_sensitivity.py` shows the near-null eigenvalues do not depend on the
finite-difference step. `_diag_I7.py` names the null direction behind I7's inf entries.

**Not established:**

- **Any number for the project's graph.** Every SE here belongs to a synthetic design and planted test values. The
  per-edge counts of informative perturbations, the head's fitted slopes and the mix of losses and partial
  perturbations in the project's data decide the real SEs. None was measured: there is no build of the current graph
  in this pass, and CLAUDE.md asks that a number carry its graph.
- **Channels.** The gain is per relation *and channel* (LRE:1302-1307), and the head reads every channel. Whether e
  is per channel is not ruled. The designs here have one channel. More channels add gains and head weights, and so,
  by fact 4, more invisible directions at rest, unless e is shared across channels.
- **Asymptotics.** The Fisher SEs are asymptotic. I4 shows they hold in the core where the scale is pinned (IQR/1.349
  0.101 against 0.111), with a tail to e = 1, and overstate the spread where the scale is free.
- **The hard floor** in I9 binds on 0.6% of node values. Its kink is not differentiable and was left as is.
- **Multiple stable states** (PR:3144-3145: "several stable states combine by noisy-OR") were not modelled; every
  design here has one fixed point.
