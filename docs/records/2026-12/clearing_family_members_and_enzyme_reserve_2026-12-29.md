# Clearing-enzyme families and enzyme reserve: two questions from the owner (29 December 2026)

A record of a research pass. It rules nothing and changes no code, config, decision row or registered text. The
reading (repository, toy check and eight sources) was done by a predecessor pass on Fable 5.2, which stopped when its
model fell back; this report was written from its log by a restarted pass on Fable 5.2 (`claude-fable-5-2`). Log:
`clearing_family_members_and_enzyme_reserve_2026-12-29.progress.md`. Saved pages (out of git):
`data/raw/public_pages/fable_2026-12-29_reserve/`. Checkout: `main` at `5666b56a`.

## 1. The two recommended answers

**Question A** (the owner: "if only a family is ever named, shouldn't it be marked as all members of that family?").
Recommended: yes, but only where the family the source names for this step is a closed gene group whose members can
be listed (an HGNC gene group), decided row by row and marked on the row as named by family. That is not what decision
9.97 calls analogy, which is a gene borrowed from another step or another compound; but the rule's own sentence asks
that a source name the gene, so reading a family name as naming its members is a clarification only the owner can
give. It is not a blanket rule for the ten medications of option O11: "esterases" and "tissue esterases" are
functional classes spread over several gene groups, and expanding them would put edges on enzymes no source connects
to the compound. For rivastigmine the case is the strongest of the ten: the US label says "cholinesterase-mediated
hydrolysis", the HGNC cholinesterase family is exactly ACHE and BCHE, and Emre 2002 says the compound "is metabolised
by its target enzymes", which the same abstract names as the two. No source read gives either member's share or
phenotypes the reaction by member. Both edges would close a loop with the compound's own `targets` edges whose sign
is positive (the compound lowers the enzyme that clears it); that loop is governed by decisions not yet built, so the
pass recommends ruling the membership and the loop separately.

**Question B** (the owner: "it should be an OR operation ... enzyme reserve if that's a thing"). Enzyme reserve is a
real thing, under the names safety factor (Kacser and Burns), fraction metabolised (parallel routes) and flow-limited
clearance (high-extraction compounds). The owner is right on two points: an even split is an unsourced
equal-contribution assumption, and the total weight of a compound's clearing enzymes should be one unit. The
registered tested model does neither at present: on a toy graph at `5666b56a` each perturbed enzyme sends a full unit
whatever the number of `clears` edges, so two enzymes lowered together count double. But the OR itself is right
about the flux and not about the quantity the medication's node stands for. At steady state the remaining routes do
carry the whole dose, as the owner says, and they do it only because the concentration has risen until they can:
with parallel first-order routes, exposure rises by 1/(1 - f) when a route carrying the fraction f is lost. That is
what poor metabolisers show (Gibbs 2006: under 2.5-fold below 60% CYP2D6 involvement, 3.5- to 53-fold above). An OR
predicts no change from the loss of one enzyme, which the evidence at hand contradicts for every route with a
material share. Recommended: shares that sum to one unit, each share the sourced fraction where the row has one and
equal where it has none (marked as assumed), with the exact parallel-routes form (a shared denominator, one of the
candidates of decision 9.168) as the operator when the nonlinear form is built. No option needs a learned parameter.
None of this can be measured now: by item 37k the edges are silent in every perturbation of the study until combined
perturbations enter the confirmatory loss.

## 2. Question A: a family named, no member

### 2.1 What decision 9.97 bars and what it does not

The rule the owner invokes is CLAUDE.md's "No gene is chosen by analogy" and decision 9.97. The decision's own
wording (`docs/open_decisions.md` line 217): "ADCY4 takes no G beta gamma edge until a source names a dimer for AC4:
the sheet's option (a), not the recommended (c)" (the owner: "no choosing genes by analogy"), and, asked whether the
reason holds beyond that sheet, "general"; the reason CLAUDE.md records is "the gene network is too chaotic to use
that poorly vetted of an analogy". What that bars is putting a member on an edge because it is the usual or the
nearest one when the source names a different member, a sibling or nothing. It does not speak to the case the owner
raises: a source that names the family itself as doing the step. Reading "the cholinesterases clear it" as "ACHE and
BCHE clear it" is not borrowing a gene from elsewhere; it is expanding the group the source names to the genes the
group contains. That is a reading of the source, and because CLAUDE.md's rule is phrased as "a source names a gene",
only the owner can say the family name counts as naming its members. So A is a question for the owner, not something
9.97 settles either way.

### 2.2 What is already built that expands a family to its members

Two precedents expand a named family to its member genes, so the mechanism and the idea are not new to the graph:

- `mechanistic_pathway_learning/graph/build_physiology_graph.py` lines 324 to 330, `G_ALPHA_FAMILY_MEMBERS`, under
  decision 9.23: GtoPdb's transducer annotation, "expanded from a G-protein family to its member genes" (the comment
  at `load_admitted_receptor_g_alpha_coupling`, lines 408 to 411). Gs becomes GNAL and GNAS, Gi/o its eight members
  and so on, and `tests/test_receptor_g_alpha_coupling_filter.py` holds the mapping to HGNC.
- `drug_entry_nodes.py` line 110, `CARRIER_GENES`: "orosomucoid" expands to ORM1 and ORM2, "both" to ALB, ORM1 and
  ORM2. This is the `sequesters` relation, the carrier twin of `clears` (the two share
  `CHANGE_CARRYING_RELATIONS`, line 90), so it is the closest precedent of all: a plasma-protein family named in a
  label becomes its member genes on the same kind of edge.

The difference between these and the `clears` rows is that 9.23's expansion rests on a source (GtoPdb) that annotates
at the family level and a ruling (the owner's "yes on the primary and secondary"), and `CARRIER_GENES` on the user's
ruling of 11 October 2026. The `clears` family rows have neither yet. That is what A would supply.

### 2.3 What "family" has to mean for the rule to be well defined

A blanket "all members of the family" is ambiguous until "family" is pinned to a closed, listable set. The pass's
HGNC check (saved pages `50aea8161554c6b3.txt`, `0ab8508568523e6f.txt`, group-member pages `8261a4f2ab0b5372.txt`
and `e98ea799b53e1180.txt`, all 29 December 2026) gives the test: ACHE (HGNC:108) and BCHE (HGNC:983) are the whole
of the HGNC gene group "Cholinesterase family" (id 3435), and MAOA (HGNC:6833) and MAOB (HGNC:6834) the whole of
"Monoamine oxidase family" (id 4072). Those are closed two-member groups, so "all members" is well defined for them.
"Esterases", "nonspecific esterases", "plasma carboxyesterase", "UGT", "cytochrome P450 isoenzymes" and "cytosolic
reductases" are not single HGNC groups: they span many groups or are functional classes with no gene group at all, so
"all members" is either enormous or undefined. The workable form of A is therefore: expand only where the family the
source names is one HGNC gene group, decided row by row, and mark the row as named by family.

### 2.4 The rule on each of the ten medications of option O11

Option O11 is in `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` (lines 982 to 994); the wording each
row carries is section 9.2's list (lines 712 to 812) and `proposed_clears_rows.csv`. The table below reads the rule
of 2.3 against each. "HGNC group?" asks whether the family named is one closed gene group.

| Medication | Family as the source names it | HGNC group? | A would add |
| --- | --- | --- | --- |
| articaine | plasma carboxyesterase (label) | no (carboxylesterase class, several genes) | nothing clean |
| etomidate | ester hydrolysis, enzyme not named (label) | no (no enzyme named at all) | nothing |
| hydroxybutyrate | GHB dehydrogenase, transhydrogenase, by activity (label) | no (activities, no gene group) | nothing; row correction and a gene search owed first |
| naratriptan | a wide range of CYP isoenzymes (label) | no (explicitly many) | nothing clean |
| oxcarbazepine | cytosolic reductases and UGT (label) | no (two broad classes) | nothing clean |
| oxymorphone | UGT, isoform not named (label) | no (UGT is many genes) | nothing clean |
| phenelzine | monoamine oxidase (label) | yes: MAOA, MAOB | MAOA and MAOB, and it is the compound's own target |
| pyridostigmine | cholinesterases (label) | yes: ACHE, BCHE | ACHE and BCHE |
| remifentanil | nonspecific esterases, >95%, not plasma cholinesterase (label) | no (esterase class, and the label excludes cholinesterase) | nothing clean |
| rivastigmine | cholinesterases, its own target (label) | yes: ACHE, BCHE | ACHE and BCHE, and they are the compound's own targets |

So of the ten, only three (phenelzine, pyridostigmine, rivastigmine) name a family that is a closed HGNC group, and
two of those three name the compound's own target. The other seven name a class that does not resolve to one group,
so for them A changes nothing and the rows stay as they are under 9.97.

### 2.5 Rivastigmine in particular

The sources at hand for rivastigmine, with the sentences quoted word for word:

- The US label (set id `0044f1d7-613c-4611-8481-13032c8cb390`, openFDA, saved 28 December 2026,
  `data/raw/public_pages/fable_2026-12-28_answers/de7fa0174178583f.txt`, SHA-256
  `de7fa0174178583f40183b6234e50cd8a07b5ef913f571f87f09d5f019a2e3b8`): under Metabolism, "Rivastigmine is rapidly and
  extensively metabolized, primarily via cholinesterase-mediated hydrolysis to the decarbamylated metabolite."; and
  under Drug Interaction Studies, "Rivastigmine is primarily metabolized through hydrolysis by esterases." So the
  label names a family ("cholinesterase") in one place and a wider class ("esterases") in the other.
- Farlow 2003 (PMID 14587496, Neurologist 9:230, doi 10.1097/01.nrl.0000087724.73783.5f, a review, abstract read):
  "Metabolism of rivastigmine occurs at the synapse rather than at the liver and previous studies have demonstrated
  no drug-drug interactions." Names the site, not the enzyme members.
- Onor et al. 2007 (PMID 18044073, PMC2684084, full text saved `08643e72d88e3c6a.txt`, SHA-256
  `08643e72d88e3c6ab77ac7e9e4a2421ef818ba766528f59d0b1937326b58fc08`): names no hydrolysing enzyme for the compound,
  saying only "Rivastigmine is not significantly metabolized by the hepatic microsomal cytochrome P450 system".
- Emre 2002 (PMID 12139369, Int J Clin Pract Suppl 127:64, a review, no DOI in the record, abstract read through the
  PubMed connector): "Donepezil and galantamine are metabolised by the hepatic CYP450 system, whereas rivastigmine is
  metabolised by its target enzymes." The same abstract names those target enzymes as "a dual inhibitor of
  acetylcholinesterase (AChE) and butyrylcholinesterase". (According to PubMed; the connector's licence notice
  attaches.)

So the sources name a family (cholinesterases) and a target (AChE, BuChE) and tie the two together, but none
phenotypes ACHE or BCHE for the hydrolysis reaction, gives either member's share or states a Km or a fraction. The
identification is by family plus target, which is exactly the owner's observation. If A rules that a closed HGNC
group counts as naming its members, rivastigmine gets ACHE and BCHE.

The consequence of that is a structural one the owner should weigh with A. Rivastigmine's `targets` edges already run
from the compound to ACHE and BCHE: it inhibits them (that is its therapeutic action). A `clears` edge runs from the
enzyme to the compound with sign -1 (`drug_entry_nodes.py`, `CLEARANCE_SIGN = -1.0`). So adding the clearance edges
closes a loop: the compound lowers the enzyme (its `targets` edge, a positive effect of the compound on inhibition),
and the enzyme lowers the compound (the `clears` edge). The sign of the loop is positive (a compound that suppresses
its own clearing enzyme raises its own level), which is self-reinforcing, and a positive loop whose gain approaches
one is where the encoder's fixed point can blow up. The toy loop confirms the amplification: on the toy graph at
`5666b56a` (not a release graph), a compound node whose target is its own single clearing enzyme settles at 1.367 per
unit input under forward_cone, an implied loop gain of 0.27, and with two clearing edges under total_in_degree at
1.155. The decisions that govern that loop are 9.167 (saturation on the edge, to be built) and 9.168 (the
aggregation operator), with 9.107 (whether a compound's effect may depend on the genome through the clearing enzyme)
the row that most directly concerns the clearance edge. The pass's recommendation: rule the membership (A) and the
loop treatment separately, because the loop's behaviour turns on 9.167 and 9.168, which are not built.

## 3. Question B: enzyme reserve and the OR

Sections 3 to 6 were written by a third pass on Fable 5.2 (`claude-fable-5-2`) from the log's steps 1 to 22, with the
toy check and the arithmetic re-run on 29 December 2026 at `5666b56a` before they are stated here.

The owner, 29 December 2026: "doesn't splitting it evenly across every available clearing enzyme act more like an
equal affinity though? it would leave vulnerable the potential that knocking out 1 enzyme doesn't slow down metabolism
so it should be an OR operation: it needs to be able to split its full unit weight across the enabled clearing
enzymes. does that make sense? i guess what i'm getting at is enzyme reserve if that's a thing".

### 3.1 What the graph does today with two or more `clears` edges

A `clears` edge runs from an enzyme to a medication's node with sign -1 and carries only the enzyme's change from its
unperturbed state (`mechanistic_pathway_learning/graph/drug_entry_nodes.py`, `CHANGE_CARRYING_RELATIONS`, line 90;
`experiments/run_main_model.py`, `sequestration_inputs`, lines 672 to 694). What reaches the medication's node when
one of n enzymes is lowered depends on the model and its normalisation, and the even split the owner describes is
what only some of them do:

- **The registered tested model** (`configs/registered_rules.json`: `tested_models` is the linear-response encoder,
  `normalisation` is `forward_cone`, "counting only the edges whose source the seed can reach, per seed"). `clears` is
  not an entry relation, so it sits in the normalised adjacency, and the divisor at the medication's node is read per
  seed (`linear_response_encoder.py`, the comment at lines 504 to 512 and `cone_columns`, line 1394). A second
  clearing enzyme is outside the first one's cone unless the first regulates it, so it does not divide. Each perturbed
  enzyme therefore sends a full unit and a perturbation's response "is the sum of its seeds' columns": **no split at
  all, and a sum over the enzymes perturbed.**
- **`forward_cone_union`** reads one divisor per perturbation from the union of the seeds' cones: a mean over the
  perturbed enzymes only.
- **`total_in_degree` and `in_degree`** divide by every entering edge: the even 1/n split.
- **The message-passing encoder** (the robustness model) counts the in-degree per relation and target, "so each
  relation's messages are a mean" (`relational_message_passing_encoder.py`, line 231): the even 1/n split.

The toy check (`/tmp/reserve_check/toy.py`, a graph of one medication, one target and n enzymes, one channel,
seed 0; **a toy at `5666b56a`, not a measurement on any release graph**; first run and re-run 29 December 2026, the
two agreeing to the fourth decimal) gives the medication node's extra response, in units where a sole clearing enzyme
lowered gives 0.3844:

| Normalisation | one of 1, 2, 4 lowered | all of 1, 2, 4 lowered |
| --- | --- | --- |
| `forward_cone` (registered) | 0.3844, 0.3844, 0.3844 | 0.3844, 0.7689, 1.5378 |
| `forward_cone_union` | 0.3844, 0.3844, 0.3844 | 0.3844, 0.3844, 0.3844 |
| `total_in_degree`, `in_degree` | 0.3844, 0.1922, 0.0961 | 0.3844, 0.3844, 0.3844 |

So the owner's premise holds for the message-passing encoder and not for the tested model, whose fault is the opposite
one: the clearing enzymes of one medication carry n units between them, not one. Two facts bound how much this
matters now. In the committed table (`configs/drug_clearing_enzymes.csv`, 44 rows, 23 marked `gives_an_edge`) this
pass counts one medication with two edge-giving enzymes, doxepin (CYP2C19 and CYP2D6); the log's step 4 says five, a
count this pass could not reproduce, and the proposed rows of the coverage pass would add more. And by item 37k
(`docs/preregistration.md`, lines 3443 to 3487) "the edges are silent in every perturbation of the study, none of
which moves an enzyme together with a medication", until the combined perturbations of decision 9.107 (a) enter the
confirmatory loss. No operator below can be told from another on the study's data until then.

### 3.2 The physiology: enzyme reserve is real, under three names

**Parallel routes and the fraction metabolised (a derivation, checked against the sources).** Let a compound be
eliminated by routes in parallel, each first-order at the concentrations met, with clearances CL_1 ... CL_n and a
remainder CL_o the graph does not hold (renal, unlisted enzymes). At a steady dosing rate R the level is
C = R / (CL_1 + ... + CL_n + CL_o). Write f_i = CL_i / CL_total, the fraction metabolised by route i, and a_i for the
fraction of route i's activity that remains. Then

    C / C_0 = 1 / (f_o + sum_i f_i a_i),

so losing route i outright raises exposure by 1 / (1 - f_i), and near rest d ln C = - f_i d ln a_i: the sensitivity
of the level to an enzyme is that enzyme's share, and the shares, the unlisted remainder included, sum to one. Ito et
al. 2005 state the same dependence for inhibition, the exposure ratio "depends largely on the fraction of substrate
metabolized by the particular P450 enzyme (fmCYPi) that is inhibited", with shares that are far from equal:
"fmCYP2D6 values of 0.37 to 0.94 ... for nine substrates". Gibbs et al. 2006 give the check in people who lack the
enzyme: "For drugs having <60% CYP2D6 involvement in vivo, a modest difference between EM and PM exposure was
observed (<2.5-fold)" and "For major CYP2D6 substrates (>60%), more dramatic exposure differences were observed (3.5-
to 53-fold)", "A nonlinear relationship". The relation gives 2.5-fold at f = 0.60 exactly, and 3.5- and 53-fold
correspond to f = 0.71 and 0.98; Ito's range 0.37 to 0.94 gives 1.6- to 17-fold (re-computed 29 December 2026). So
reserve is the remainder 1 - f_i: real, graded and never complete while f_i is above zero.

**Saturating kinetics: reserve can be negative.** The derivation assumes each route far from saturation. For one
Michaelis-Menten route carrying a rate R, C = Km R / (Vmax - R), so d ln C / d ln Vmax = -1 / (1 - s) with s = R/Vmax:
at half saturation a 1% loss of enzyme raises the level 2%. The rivastigmine label says the compound is in that
regime: "Rivastigmine shows linear pharmacokinetics up to 3 mg twice a day but is nonlinear at higher doses. Doubling
the dose from 3 mg to 6 mg twice a day results in a 3-fold increase in area under the curve (AUC)." (the label of
section 2.5, same saved copy and SHA-256). On the idealisation of a single saturable route at steady state a 3-fold
rise for a doubled dose is s = 0.25 at the lower dose and 0.5 at the higher. That figure is this pass's arithmetic,
not the label's, and a compound that inhibits its own clearing enzymes has a second reason to be nonlinear (the loop
of section 2.5) which the label does not separate from the first. Either way, for this compound the evidence points
away from spare capacity, not towards it.

**Flow-limited clearance (a derivation from the well-stirred form).** The well-stirred relation the repository
already holds (`docs/records/2026-12/clearance_narrowing_dispersion_2026-12-12.md`, line 67 on; item 58) is
CL_h = Q f_u CLint / (Q + f_u CLint) with extraction E = f_u CLint / (Q + f_u CLint). Then
d ln CL_h / d ln CLint = 1 - E, and with CLint the sum of the enzymes' intrinsic clearances the sensitivity of
systemic clearance to enzyme i is f_i (1 - E). At E = 0.9 halving the whole intrinsic clearance raises intravenous
exposure 1.1-fold: blood flow is the limit and the enzymes are in excess, which is reserve in the owner's sense.
Wilkinson and Shand 1975 is the source of the classification (it "allows prediction and interpretation of the effects
of individual variations in drug-metabolizing activity, route of administration"); its abstract does not state this
limit, so it is given here as a derivation. The reserve does not survive oral dosing: oral exposure is
Dose (1 - E) / (Q E) = Dose / (f_u CLint), whose sensitivity to enzyme i is f_i at every E, because what the liver
spares on later passes it loses on the first. Under the parallel-tube form the oral sensitivity is larger still
(x / (1 - e^-x) with x = f_u CLint / Q: 2.6 at E = 0.9), and item 37k's registered dispersion form lies between the
two. The well-stirred form is used here only because it is closed-form and gives the bound most favourable to
reserve; the conclusion (reserve for intravenous dosing of a high-extraction compound, none for oral exposure) holds
under all three. Extraction ratios are not tabulated in the repository (`experiments/tabulate_drug_routes.py`, line
8), so this case cannot be applied row by row today.

**Kacser and Burns 1981, and its limit.** For the flux through a pathway, the control coefficients of the enzymes sum
to one ("It can be shown that the sum of all such coefficients equals unity"), so with many enzymes each is small:
"The effect of making a large change in enzyme activity therefore usually results in only a negligible change in
flux", "A reduction to 50% activity in the heterozygote ... is therefore not expected to be detectable in the
phenotype", and "such safety factors are automatically present in almost all enzymes without selection". This is the
strongest general statement of enzyme reserve and it supports the owner's intuition. Its limit: it is about a flux
through enzymes in series, not a concentration and not parallel routes. The flux holds up because the substrate
upstream of the lowered enzyme rises until the enzyme carries the flux again (for v = k E S at fixed v, S = v / (k E));
the medication is that upstream substrate. The abstract read does not state this for concentrations, so it is given
as a derivation, not as Kacser and Burns's finding.

### 3.3 The judgement of the OR

**What the OR is right about.** The flux. At a steady dosing rate everything dosed is eliminated whatever enzymes are
enabled, and the owner's rule, the full unit split across the enabled enzymes, is exactly what the flux shares do:
with route i lost, route j carries f_j / (1 - f_i) of the dose. The owner is also right that an even split is an
unsourced equal-contribution assumption (Ito's shares run from 0.37 to 0.94 for one enzyme) and that the weight should
total one unit. **What it is not right about.** The level, which is what the medication's node stands for and what
its `targets` edges read (items 37h and 37k: the seed split is an occupancy split and "Dose enters through concentration"). The remaining routes carry the whole dose only
because the level has risen by 1 / (1 - f_i) to make them. An OR sets that rise to zero for every single enzyme and
to the full effect for all of them together; no set of shares does that, since it needs each f_i = 0 while their sum
is one. It is the right picture in two cases only: an enzyme whose share is small, and intravenous dosing of a
high-extraction compound (3.2), neither of which can be assumed for a row without a source.

Each operator against the physiology, for n listed enzymes, as the first-order effect on the medication's level in
units where a sole clearing enzyme lowered gives 1 (physiology: one lowered gives its share f_i; all lowered give
the listed total, 1 - f_o):

| Operator | one of n lowered | all n lowered | Verdict |
| --- | --- | --- | --- |
| full-unit sum (tested model today) | 1 | n | wrong both ways: n units, not one |
| even 1/n mean (message-passing encoder, `total_in_degree`) | 1/n | 1 | right if shares are equal and f_o = 0 |
| mean over the perturbed (`forward_cone_union`) | 1 | 1 | says one lost equals all lost |
| the owner's OR | 0 | 1 | right for the flux; for the level only as f_i goes to 0 |
| shares by sourced fraction | f_i | 1 - f_o | right near rest; exact with the shared denominator of 3.2 |

**Closest to the physiology.** With a sourced fraction: shares f_i that sum to one with the unlisted remainder, and
for large changes the form C / C_0 = 1 / (f_o + sum f_i a_i). The remainder f_o is the reserve the owner asks for,
entering as a sourced number and not as an operator. Without a sourced fraction nothing is physiological and the
choice is between assumptions: equal shares are one member of the family the physiology allows, the OR and the
mean over the perturbed are not members of it, and the sum of n units is excluded by the owner's own unit-weight
point. One caution from the registration: for the seed split of item 37k the owner withdrew a uniform fallback ("no
uniform fallback. it's too non-physiological"). That ruling is on another split and is not precedent here (related
decisions are decided one by one), but an equal-share fallback is the same kind of assumption, so it is put to the
owner as an option and not adopted by this pass.

**Decisions 9.167 and 9.168.** A share is the "flux share" of the study sheet's "a steady-state gain is an elasticity
times a flux share" (quoted in row 9.168); 9.167's plan sources the elasticity half per edge (K and S0, an unsourced
S0 leaving the edge linear), and a sourced f_i is the other half, held on its edge as 9.168 allows ("a constant
sourced for one edge may be held on that edge"). The exact form is among 9.168's candidates, "a shared denominator",
and is nearly its "balance at pools whose every sink is in the graph", except that a medication's sinks are not all
in the graph, which is why f_o is needed. 9.168 is not ruled or built, and its row notes that "Near rest each
operator has the sum's slope, except a minimum, a maximum and a pure balance": an OR is of the minimum or maximum
kind, so in the linear tested model it cannot be written as edge weights at all, while sourced or equal shares can.
Whether shares survive the `forward_cone` divisor as built was not checked (section 6). Where 9.167 gives a `clears`
edge a sourced saturation, the negative reserve of 3.2 comes with it. **Learned parameters.** None of the five
operators needs one: each is set by type, by count or by a sourced number. A class fallback for unsourced shares,
like 37h's, would be learned and is not proposed, on the owner's rule of 9 December 2026.

## 4. The case against each recommendation

**Against the family answer (A).** The rule's sentence is that a gene goes on an edge "only where a source names it
for that step", and a family name is not a gene name; the owner's reason, a gene network "too chaotic" for a poorly
vetted inference, applies to the step from "the family does it" to "each member does it", since members of one group
differ in substrates. The G alpha precedent rests on a curated database that annotates at family level by design; a
label's wording is looser, and the same label says "esterases" two sections later, Noetzli and Eap 2013 say
"esterases in liver and intestine" and Farlow 2003 says "at the synapse", so the sources do not agree on where the
hydrolysis happens, let alone on which member does it. For a carbamate the hydrolysis by the target may be the act of
inhibition itself and not a route of bulk elimination; that is this pass's reasoning and no source read settles it.
And the edges gained are ones whose only present effect is the loop of section 5.

**Against the operator answer (B).** Kacser and Burns say safety factors are present "in almost all enzymes", and for
enzymes with small shares or for intravenous high-extraction compounds the OR is the better first guess; the evidence
against it here is from CYP2D6 alone (Ito, Gibbs), and carrying it to esterases is this pass's step. Linear shares are
themselves wrong for a knockout: at f = 0.94 the level rises 17-fold while a linear share says 0.94 of a unit, so
until 9.168's operator is built shares and the OR err in opposite directions and neither is exact. The equal fallback
is the kind of assumption the owner called "too non-physiological" in item 37k. Fractions are sourced for few
compounds, and the sourcing would be spent on edges that item 37k says are silent in the study for now.

## 5. The options left to the owner

**The family (each row still decided on its own).**
- **A1.** 9.97 stands as written: a family names no member, and the ten rows of O11 stay without an edge.
- **A2 (where the pass leans).** A family named for the step counts as naming its members where it is one closed HGNC
  gene group; the row is marked as named by family. Candidates: phenelzine (MAOA, MAOB), pyridostigmine and
  rivastigmine (ACHE, BCHE), each put to the owner as its own row.
- **A3.** As A2, and only where a second source ties the family to its members for that compound. Rivastigmine has
  one (Emre 2002); for pyridostigmine and phenelzine none was looked for in this pass.
- **A4.** Any named family expands to all its members. Not recommended: seven of the ten name no closed group.

**The loop, where a clearing enzyme is also the medication's target** (rivastigmine, pyridostigmine and phenelzine
under A2 or A3). Unlike other `clears` edges these would not be silent: the medication alone moves its target, so the
edge carries (toy at `5666b56a`: the node settles at 1.367 per unit input, 1.155 with two edges under
`total_in_degree`), and item 37k's sentence that the edges are silent would need correcting in the landing commit.
- **L1.** Build the edges with the membership; the loop runs linear under the gain clamp of 0.9 (item 40 (4)).
- **L2 (where the pass leans).** Record the membership now and hold these edges out of the graph until 9.167's
  saturation is built. The loop is physiological and its linear form is not: a real enzyme cannot be inhibited past
  zero, a linear loop can amplify without that ceiling. Holding an edge out is a choice against the physiological
  version, so it needs the justification CLAUDE.md asks for, recorded with the decision; if the owner does not
  accept that justification, L1 is what the rule gives.
- **L3.** Build no clearance edge onto a medication's own target until a source phenotypes the reaction.

**The operator.**
- **B1.** Leave it as built: n units in the tested model, 1/n in the message-passing encoder. Not recommended.
- **B2.** The owner's OR: no effect until every listed enzyme is lowered.
- **B3.** Equal shares that sum to one unit in every model.
- **B4 (where the pass leans).** Shares by sourced fraction, with the unlisted remainder f_o as the reserve; the
  shared-denominator form when 9.168 is built; a sourcing pass for the fractions owed. The fallback for a row with
  no sourced fraction is the owner's choice: **B4a** equal shares marked as assumed (the pass's lean, against the
  caution of 3.3), or **B4b** the row's edges carry nothing until a fraction is sourced.
- **B5.** Rule nothing until 9.168 is ruled, since outside the loop the edges are silent in the study.

Whichever is chosen, the tested model's n units and the encoder's 1/n are two different operators for one edge type
today; that mismatch is a finding the owner may want fixed on its own. No option adds a learned parameter.

## 6. What was not checked

- **The Europe PMC second rendering**, owed since the first stop, was retried once at 15:43:54Z on 29 December 2026 and
  answered 200 (saved `dd1030fbff82c8a8.txt`, SHA-256
  `dd1030fbff82c8a8b70838b70280a9f8cf125c14af90ee4c2dd23170b77ed4b9`). All 13 sentences the connector file holds
  for PMIDs 14587496, 15897600, 16763018, 7297851 and 1164821 are in Europe PMC's abstracts word for word. Emre 2002
  (PMID 12139369) was not in that request, so its quotation rests on the PubMed connector alone.
- **The full-text search for a sentence phenotyping rivastigmine's hydrolysis**, retried once at 15:44:08Z, answered
  200 (saved `2e12e029e75b8345.txt`, SHA-256
  `2e12e029e75b8345d4264a768da851c64bd9a8c3502168bf4e9e5e0c73249413`): 64 open-access hits. The first 25 titles are
  reviews and inhibitor screens and none is, by its title, a phenotyping study. Their sentences were not read, so
  "no source phenotypes the reaction by member" stands on the eight sources of the log and not on this search.
- Sources 4 to 7 (Ito, Gibbs, Kacser and Burns, Wilkinson and Shand) and Farlow and Emre were read at their abstracts
  only. Onor's licence was not read. No licence was verified by this pass.
- The saturation figure s = 0.25, the oral and parallel-tube sensitivities, the statement about substrate levels under
  Kacser and Burns and the remark on carbamates are derivations or reasoning of this pass, not sourced findings.
- Every graph number here is from a toy at `5666b56a`. Not measured on a release graph: how many medications have two
  or more `clears` edges (this pass counts one in the committed table, the log's step 4 says five), whether any
  existing `clears` edge already closes a loop through its medication's targets and so is not silent, and whether
  per-edge shares survive the `forward_cone` divisor as built.
- Fractions metabolised and extraction ratios for the study's medications were not sourced. Second sources for
  pyridostigmine and phenelzine were not looked for. `origin/main` is not present locally, so `5666b56a` was not
  compared with the remote.

## 7. Addition, 29 December 2026: option O6 was not read, and the owner's ranking

Two things came to light after this record was filed, and are added here rather than written into the sections above.

**Option O6 of the 8 December coverage record went unread by all three passes.** The owner asked why no pass had
suggested shares set by the `role` column; the answer is that the brief for these passes pointed them at option O11,
the family question, and named no other option, and the word "role" does not appear in sections 1 to 6 above. Option
O6 of `docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md` had already put both of the candidates this record
reaches for: O6 (b), "The role sets an ordinal weight by rule (`main` above `contributing` above `minor`), specified
and not learned. The roles come from the label's wording for most rows, so the method is nearly uniform", and O6 (c),
stated shares where they exist, against which that pass leaned because its 137 figures come in three kinds that are
not comparable. So section 3's operator comparison is incomplete as written: a role-weighted share belongs in it, and
the reason the 8 December pass gave against stated shares belongs beside option B4. A brief for a pass that continues
this work names every lettered option of the predecessor record that touches the question, not only the one that
raised it.

**The ranking that decided it.** Told that the uniform-method rule argued against using the sourced fractions, the
owner ruled: "uniform method rule is less important than the closest physiology rule", and chose to record that as a
standing rule rather than for the clearance shares alone. That is decision 9.207, and it settles option O6 the other
way from the 8 December lean: a sourced fraction is used where one exists, role weights stand where none does, and the
kind of each figure is marked on its row. The counts the owner's balance rested on, taken from the thirteen proposal
files on 29 December 2026: of the 94 medications naming two or more member genes, 3 state a share for every enzyme
(agomelatine, almotriptan, tapentadol), 3 state one for some, and 88 state none, which is 276 member-gene edges; every
one of those 88 rows carries a sourced role and 47 carry more than one, so for 41 an even split is what the source
itself implies.
