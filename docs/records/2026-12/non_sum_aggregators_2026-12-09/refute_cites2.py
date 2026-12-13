"""Targeted exact-line checks of quotations in design.md that refute_cites.py could not pair (citation written before
the quotation, or a quotation of a non-repository document), and of the draft row's quotations. Run with python -I.
Each entry: (label, path relative to the worktree or absolute, first line, last line, fragment). Prints, for each,
whether the fragment is within the cited lines exactly, and where it is if not."""
import re
from pathlib import Path

REPO = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208")
SCR = Path("/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad")
PR, OD, SS, NI = "docs/preregistration.md", "docs/open_decisions.md", "docs/study_sheet.md", "docs/nonlinearity_inventory.md"
LRE = "mechanistic_pathway_learning/models/linear_response_encoder.py"
RF = "mechanistic_pathway_learning/models/root_finder.py"
MP = "mechanistic_pathway_learning/graph/membrane_potential.py"
NTR = "mechanistic_pathway_learning/graph/neurotransmission_regulation.py"
MCS = "experiments/measure_complex_conjunction_semantics.py"
BPG = "mechanistic_pathway_learning/graph/build_physiology_graph.py"
DEN = "mechanistic_pathway_learning/graph/drug_entry_nodes.py"
MDT = "mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py"
ED = "mechanistic_pathway_learning/evaluation/experiment_data.py"
PRIOR = str(SCR / "settle_point_decided_1208/report.md")
CHECKS = [
    ("row 7 SS:369", SS, 369, 369, "An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither"),
    ("3.2 NI:25", NI, 25, 25, "nothing in the graph tells them apart"),
    ("1.2 row 7 NI:25", NI, 25, 25, "nothing in the graph tells them apart"),
    ("3.1 heading PR:3153-3155", PR, 3153, 3155, "What this leaves owed"),
    ("3.1 PR:3153-3155", PR, 3153, 3155, "Decision 9.81's four counts, a count of positive-feedback cycles and the scoping of which node kinds can take a sourced headroom come before the build"),
    ("3.5 LRE:30-31", LRE, 30, 31, "the transition is a contraction in the max norm, the fixed point is unique"),
    ("3.5 LRE:583-590 a", LRE, 583, 590, "The contraction survives"),
    ("3.5 LRE:583-590 b", LRE, 583, 590, "it loses additivity, which linearity had supplied"),
    ("3.5 LRE:1667-1668", LRE, 1667, 1668, "The update is a contraction by construction"),
    ("3.5 LRE:1754", LRE, 1754, 1754, "a perturbation's response is the sum of its seeds' columns"),
    ("3.5 RF:13", RF, 13, 13, "nothing in it couples two columns"),
    ("3.5 RF:20", RF, 20, 20, "its response is their sum"),
    ("4.3 RF:20", RF, 20, 20, "under forward_cone a perturbation's columns are its seeds and its response is their sum"),
    ("3.5 RF:42-43", RF, 42, 43, "The check belongs with saturation inside the loop"),
    ("4.4 RF:38-43", RF, 38, 43, "Nothing here checks it"),
    ("3.5 NTR:9-10", NTR, 9, 10, "the linearisation of occupancy x expression around baseline is the sum of the two"),
    ("3.5 MP:14-15", MP, 14, 15, "the law is used in its linearised form"),
    ("row 1 MCS:9", MCS, 9, 9, "For an obligate complex it understates the loss"),
    ("row 5 MCS:17-19", MCS, 17, 19, "redundancy and not a conjunction, so the split's additive reading is right there"),
    ("row 7b MCS:7", MCS, 7, 7, "For a set that is close to right"),
    ("C1 PR:2234-2235", PR, 2234, 2235, "The graph build writes `stoichiometric_coefficient` on its reaction edges"),
    ("C2 PR:3144", PR, 3144, 3144, "Only stable roots enter a prediction, and several stable states combine by noisy-OR"),
    ("C2 PR:4045-4046", PR, 4045, 4046, "replaces 37f's noisy-OR over every stable state found"),
    ("C2 PR:4045", PR, 4045, 4045, "the branch from rest is read"),
    ("C2 PR:4129", PR, 4129, 4129, "reads the branch continued from rest"),
    ("C2 PR:4008-4009", PR, 4008, 4009, "at its full level alone, the steady state of 37f reached from rest"),
    ("2.1 SS:56", SS, 56, 56, "−1 for a loss"),
    ("1.2 row 13 SS:56", SS, 56, 56, "−1 for a loss"),
    ("2.1 PR:3308 (uncited in design)", PR, 3308, 3308, "at the compartment's sourced in vivo pH"),
    ("2.2 SS:345", SS, 345, 345, "a steady-state gain is an elasticity times a flux share"),
    ("2.3 SS:368", SS, 368, 368, "does nothing without its orthosteric ligand"),
    ("3.2 OD:201 opt a", OD, 201, 201, "a saturating map inside the loop at the nodes whose mechanism saturates, chosen by mechanism annotation rather than learned"),
    ("3.2 OD:201 reading", OD, 201, 201, "an operator chosen per relation type, linear by default and nonlinear only where a case of `docs/nonlinearity_inventory.md` names the mechanism"),
    ("3.2 OD:201 review ii", OD, 201, 201, "a product of two states has no 1-Lipschitz bound, so uniqueness is no longer guaranteed"),
    ("3.2 OD:201 two-pass", OD, 201, 201, "a two-pass gate"),
    ("3.2 OD:201 note 2", OD, 201, 201, "**The physiological map is not 1-Lipschitz on the falling branch.**"),
    ("3.2 OD:201 note 3", OD, 201, 201, "**Saturation belongs to the edge, not the node**"),
    ("3.2 OD:201 odd", OD, 201, 201, "a statistic taken across the messages into a node must be odd, because a non-odd one is sign-biased and silences the falling branch"),
    ("3.2 OD:201 note3 list", OD, 201, 201, "have no binding constant and stay linear"),
    ("3.2 OD:201 note3 per edge", OD, 201, 201, "per edge: relation, source and target; K; the source's resting concentration S0"),
    ("5.1 OD:201 replacement", OD, 201, 201, "option (a)'s 'at the nodes whose mechanism saturates' would read 'on the edges whose binding step saturates'"),
    ("5.1 OD:201 note 2 quote", OD, 201, 201, "It also needs the fractional reading of 9.110 for x to mean anything"),
    ("3.2 OD:201 count", OD, 201, 201, "per candidate operator, the (perturbation, node) pairs at which it fires"),
    ("3.2 OD:201 signed AND", OD, 201, 201, "is 'better handled by a different control'"),
    ("3.2 OD:201 nonneg", OD, 201, 201, "conjunction belongs on a non-negative availability quantity, as decision 4.2's complex gate already is, not on the signed response"),
    ("3.2 LRE:180", LRE, 180, 180, "The sign bias needs a set of messages in which an untouched neighbour contributes exactly zero"),
    ("3.2 OD:217 Q2", OD, 217, 217, "plain positive edges weighted by resting Gs activity, the linearisation of the conjunction at rest, the weight to be sourced"),
    ("3.2 OD:217 C", OD, 217, 217, "a relation type of their own whose existing per-channel relation gain learns the weight from the data"),
    ("3.2 OD:217 A", OD, 217, 217, "Option A, the two-pass row gate, is set out in 9.81; not yet ruled"),
    ("row 6 OD:217 costim", OD, 217, 217, "requires costimulation by alpha s-GTP"),
    ("row 6 OD:217 four", OD, 217, 217, "no sourced resting-Gs weight was found after four sources"),
    ("C3 OD:217 option c", OD, 217, 217, "the resting-Gs weight is option C, the conditional G beta gamma stimulations a relation type of their own whose existing per-channel relation gain learns the weight from the data (the owner: \"Option c\")"),
    ("row 6 NI:31", NI, 31, 31, "with no effect alone"),
    ("C6 NI:31 is case 9", NI, 31, 31, "Gs"),
    ("3.2 OD:232 g", OD, 232, 232, "(g) the conductance edges join `driving_force`, one relation for `VM_c`'s row"),
    ("3.2 OD:232 shunt", OD, 232, 232, "the shunt is a change in the gain of `VM_c`'s other inputs and no edge into a scalar `VM_c` represents it"),
    ("3.2 EQ:735-736", "docs/exploration_queue.md", 735, 736, "potentially non-architectural options"),
    ("3.2 RR:81", "configs/registered_rules.json", 81, 81, "the linearised parallel-conductance (Millman) equation"),
    ("3.2 OD:230", OD, 230, 230, "with the input weight fixed at 1 and the seed given as a fraction of activity (a knockout is -1), the field is a fractional deviation"),
    ("5.3 steady_state 45", "docs/records/2026-10/steady_state_readout_alternatives.md", 45, 45, "a self-edge of weight 1 at the integrating node (the integrator)"),
    ("5.3 CED:251", "docs/records/2026-12/chronic_exposure_design_2026-12-05.md", 251, 251, "An integrator without decay has no steady state under a held input"),
    ("5.3 BPG:437-438 self-loops", BPG, 437, 438, "self"),
    ("5.3 LRE:1305-1307 sigmoid", LRE, 1305, 1307, "torch.sigmoid"),
    ("5.3 LRE:1305-1307 max", LRE, 1305, 1307, "self.maximum_gain"),
    ("5.4 test :28", "tests/test_decision_log_integrity.py", 28, 28, "LINE_LENGTH_CEILING = 19_000"),
    ("5.4 test :25-27", "tests/test_decision_log_integrity.py", 25, 27, "a ratchet and not a target"),
    ("5.1 PR:3121", PR, 3121, 3121, "the headroom of each node `[P 13]`"),
    ("5.1 PR:3159-3160", PR, 3159, 3160, "(Moved by decision 9.157, 30 November 2026"),
    ("5.1 gen_amend:1", "experiments/generate_amendment_history.py", 1, 1, "Generate docs/amendment_history.md from Amends: trailers in the git log"),
    ("5.2 PR:3102", PR, 3102, 3102, "Headroom stays one value per node"),
    ("5.2 PR:3154-3155", PR, 3154, 3155, "which node kinds can take a sourced headroom"),
    ("5.6 SS:66", SS, 66, 66, "soft saturation, a floor at −1, a headroom per node"),
    ("5.6 msc:20-25", "experiments/measure_saturation_counts.py", 20, 25, "the sourced upward headroom per node, firing where the state is above the node's headroom"),
    ("2.2 LRE:127-128", LRE, 127, 128, "I don't want to accept a perturbation not being able to reverse the reaction"),
    ("2.2 PR:1341-1343", PR, 1341, 1343, "a fixed-point model cannot represent excitability"),
    ("2.2 PR:3133-3134", PR, 3133, 3134, "for every node"),
    ("1.2 row 10 LRE:1190", LRE, 1190, 1190, "takes the substrate edge's"),
    ("1.2 row 11 MP:232-233", MP, 232, 233, "g_i |E_i - V_rest| / g_total in millivolts"),
    ("C5 MP:494-495", MP, 494, 495, "every single-ion pore of one ion carries the same weight"),
    ("row 12 LRE:102-103", LRE, 102, 103, "holds its own input at every step"),
    ("row 15 LRE:1769", LRE, 1769, 1769, "state = state * self.compartment_ph_weight(settled)"),
    ("row 14 BCP:99-100", "experiments/build_combined_perturbations.py", 99, 100, "the node then carries the sum of their signed magnitudes"),
    ("row 1 bed:194", "mechanistic_pathway_learning/graph/brain_expression_descriptors.py", 194, 194, "minimum over 'and', maximum over 'or'"),
    ("row 1 BPG:209", BPG, 209, 209, "\"gene_reaction_rule\""),
    ("row 1 BPG:14-15", BPG, 14, 15, "the AND/OR structure of the rule is kept as a reaction attribute, not expanded"),
    ("row 1 LRE:56", LRE, 56, 56, "partial redundancy (losing one of k catalysts removes 1/k of the input)"),
    ("row 2 BPG:227", BPG, 227, 227, "\"stoichiometric_coefficient\": abs(float(coefficient))"),
    ("row 2 LRE:54", LRE, 54, 54, "substrate_of (metabolite -> reaction, +1, mass action)"),
    ("row 2 LRE:128-129", LRE, 128, 129, "Linearised mass action gives dv = k_f dS - k_r dP"),
    ("row 3 BPG:208 reversible", BPG, 208, 208, "reversible"),
    ("row 3 LRE:132-134", LRE, 132, 134, "An irreversible reaction gets none"),
    ("row 3 LRE:129", LRE, 129, 129, "dv = k_f dS - k_r dP: the product drives the net rate backwards"),
    ("row 6 BPG:311-312", BPG, 311, 312, "+1 Gs, -1 Gi/o"),
    ("row 11 MP:12", MP, 12, 12, "V_m = sum_ion ( g_ion / g_total ) * E_ion"),
    ("row 11 MP:14-15", MP, 14, 15, "in its linearised form"),
    ("row 12 PR:3300-3301", PR, 3300, 3301, "the weight is (1 - fu) times the carrier's share of the binding"),
    ("row - LRE:40", LRE, 40, 40, "carriers get no depletion edge"),
    ("row - LRE:34-35", LRE, 34, 35, "receive the response but do not pass it on"),
    ("3.3 PR:2546", PR, 2546, 2546, "occupancy is the magnitude"),
    ("3.3 PR:2488", PR, 2488, 2488, "occupancy = C / (C + Kd)"),
    ("3.3 PR:3367", PR, 3367, 3367, "the sourced-ratio version renormalised to 1 per drug"),
    ("3.3 PR:3278", PR, 3278, 3278, "The state dependence of the binding is a stated limit of a steady-state response"),
    ("3.3 PR:3391", PR, 3391, 3391, "the universal clearance node, stays registered and not built"),
    ("3.4 RR:28", "configs/registered_rules.json", 28, 28, "The registered reason is that only the linear-response encoder has a closed-form steady state"),
    ("3.4 RR:26", "configs/registered_rules.json", 26, 26, "confirmatory_v2_linear_response_noisy_or"),
    ("3.4 OD:201 tested", OD, 201, 201, "As the tested model it replaces the registered reason for the linear-response encoder, the closed form, so it needs a registration amendment"),
    ("3.1 PR:4123-4124", PR, 4123, 4124, "A fixed point of the encoder's round, h = P(sum_r gain_r S_r h + u), P being the extracellular pool's mean and the presence mask"),
    ("3.1 PR:4129-4130", PR, 4129, 4130, "from the saturation commit on the solver does not assume uniqueness"),
    ("4.2 PR:4130", PR, 4130, 4130, "does not assume uniqueness"),
    ("3.1 PR:4134-4135", PR, 4134, 4135, "with coefficients per perturbation (per seed column under the registered `forward_cone` normalisation)"),
    ("3.1 PR:3160-3162", PR, 3160, 3162, "leave in the commit that puts saturation inside the loop"),
    ("3.1 PR:4147-4148", PR, 4147, 4148, "while the gain clamp stands one round contracts by at most q = 0.9"),
    ("3.1 PR:4159-4160", PR, 4159, 4160, "This holds until the saturation commit, after which item 40 (4) replaces it"),
    ("3.1 PR:4028-4030", PR, 4028, 4030, "means the relaxation settles on the state; that is stability under equal response rates, which is the criterion registered"),
    ("3.1 PR:4042-4044", PR, 4042, 4044, "(4)'s stability test, once built, reads the continuous-time condition"),
    ("3.1 PR:4033-4034", PR, 4033, 4034, "read at the centre of the oscillation"),
    ("3.1 PR:3132-3133", PR, 3132, 3133, "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a chain of saturated steps keeps a nonzero gradient"),
    ("3.1 PR:3133-3134", PR, 3133, 3134, "a floor at -1 for every node, activity not being able to fall below zero"),
    ("3.1 PR:3134-3135", PR, 3134, 3135, "a sourced upward headroom per node wherever one can be sourced, by 37e, which is `[P 13]`"),
    ("3.1 PR:3135-3136", PR, 3135, 3136, "a learned headroom per relation type as the fallback where no value is sourced, and none where no ceiling exists"),
    ("3.1 PR:3139-3140", PR, 3139, 3140, "the bottleneck and the pH ceiling inside the loop"),
    ("4.3 PR:4135", PR, 4135, 4135, "The solve runs in float64, forward and backward"),
    ("4.5 PR:4140", PR, 4140, 4140, "w = g + J^T w"),
    ("4.3 LRE:1722", LRE, 1722, 1722, "index_add(0, self.row_target_index, row_messages)"),
    ("4.3 LRE:1890", LRE, 1890, 1890, "every entry's weight times its edge's gate"),
    ("row 5 DEN:94", DEN, 94, 94, "sign"),
    ("row 8 MDT:99", MDT, 99, 99, "action"),
    ("CED abbreviation", "docs/records/2026-12/chronic_exposure_design_2026-12-05.md", 1, 1, ""),
    ("prior B3", PRIOR, 1, 800, "**Closed by** no saturation at integrator nodes, which 37f allows"),
    ("prior O1", PRIOR, 1, 800, "edge saturation is 9.81's unruled reasoning (OD:201)"),
    ("prior O3", PRIOR, 1, 800, "a gain range that includes one"),
    ("prior section 0", PRIOR, 1, 800, "no saturation at integrator nodes with gains allowed to reach one, which gives exact adaptation"),
    ("CLAUDE.md pushing", "CLAUDE.md", 1, 2000, "A commit that records or acts on what the session understood the owner to say"),
    ("CLAUDE.md pushing 2", "CLAUDE.md", 1, 2000, "is written locally and shown to the owner first"),
    ("CLAUDE.md long row", "CLAUDE.md", 1, 2000, "A long row is edited by uniquely-anchored replacement"),
    ("CLAUDE.md code", "CLAUDE.md", 1, 2000, "search the code for the old version in the same turn"),
]


def norm(s):
    s = s.replace("’", "'").replace("‘", "'")
    s = re.sub(r"[`*\"]", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def body(lines, a, b):
    return norm(" ".join(re.sub(r"^\s*(?:#+|-|>|\*|//)?\s*", "", x) for x in lines[a - 1:b]))


bad = 0
for label, path, a, b, frag in CHECKS:
    p = Path(path) if path.startswith("/") else REPO / path
    lines = p.read_text().splitlines()
    f = norm(frag)
    if f in body(lines, a, b):
        print(f"ok    {label}")
        continue
    bad += 1
    where = [i + 1 for i in range(len(lines)) if f in body(lines, i + 1, min(len(lines), i + 3))]
    print(f"MISS  {label}: {frag[:70]!r} -> {'found starting near ' + str(where[:6]) if where else 'NOT IN FILE'}")
print(f"\n{len(CHECKS)} checked, {bad} not at the cited lines")
