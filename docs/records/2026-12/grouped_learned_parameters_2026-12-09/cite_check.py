"""Checks that each quotation design.md cites is on the cited line(s). Run from the worktree root."""
import sys
R = sys.argv[1]
PR = "docs/preregistration.md"; OD = "docs/open_decisions.md"; SS = "docs/study_sheet.md"
LRE = "mechanistic_pathway_learning/models/linear_response_encoder.py"
ED = "mechanistic_pathway_learning/evaluation/experiment_data.py"
BPG = "mechanistic_pathway_learning/graph/build_physiology_graph.py"
RI = "mechanistic_pathway_learning/graph/reactome_import.py"
MP = "mechanistic_pathway_learning/graph/membrane_potential.py"
DEN = "mechanistic_pathway_learning/graph/drug_entry_nodes.py"
MDT = "mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py"
BEW = "mechanistic_pathway_learning/graph/brain_expression_weights.py"
RMM = "experiments/run_main_model.py"; NI = "docs/nonlinearity_inventory.md"
CM = "mechanistic_pathway_learning/graph/curated_mechanisms.py"
checks = [
    (PR, 3135, 3135, "a learned headroom per relation type as the fallback where no value is sourced"),
    (PR, 3137, 3137, "per-relation-type. and only for the unsourced values is good for that per-relation learned"),
    (PR, 3139, 3139, "(5) the 0.9 gain clamp removed"),
    (PR, 3167, 3168, "one with no bound of any kind"),
    (PR, 3170, 3171, "there's no data on its bounds and leaving it\nunbounded leaves the amount of error it absorbs unbounded"),
    (PR, 3175, 3175, "is enforced by a bounded transform rather than by projection after each step"),
    (PR, 3218, 3219, "a pair with no sourced value starts at the median of the\nsourced pairs of its class in log space, with a per-pair offset shrunk toward the class value"),
    (PR, 3218, 3218, "1-4. go with recommendations"),
    (PR, 3217, 3218, "needs a strict definition that should be addressed by a fable\npass"),
    (PR, 3306, 3307, "with a\nper-drug offset and a soft clamp, as 37h has it"),
    (PR, 3300, 3300, "(1 - fu) times the carrier's share"),
    (PR, 3094, 3096, "A ligand-gated population's Hill coefficient is sourced and not\nassumed to be 1"),
    (PR, 3095, 3096, "a population whose coefficient cannot be sourced keeps 1 with that\nstated in its row"),
    (PR, 2864, 2864, "One weight per pore population, with a curated, sourced table of which reactions are the same pore"),
    (PR, 2474, 2474, "computed where its inputs exist, calibrated where they do not"),
    (PR, 4123, 4123, "h = P(sum_r gain_r S_r h + u)"),
    (PR, 4126, 4126, "In this build only**, the 0.9 gain clamp and the `normalisation` divisor stay"),
    (OD, 201, 201, "unannotated edges keep the relation's shared linear gain"),
    (OD, 201, 201, "S0 for brain tissue is not held"),
    (OD, 201, 201, "`encodes`, `regulates_transcription_of`, `member_of`, `product_of` and the electrical `driving_force` have no binding constant and stay linear"),
    (OD, 200, 200, "already a learned per-edge multiplier of this kind (one logit per gated edge, pulled to its evidence prior), but they are not registered"),
    (OD, 200, 200, "the secondary coupling gain constrained to at most the primary"),
    (OD, 200, 200, "`couples_primary` gain times sigmoid(theta)"),
    (OD, 256, 256, "there are already per-edge parameters for certain relationships per the physiology so that also breaks it"),
    (OD, 264, 264, "one bounded offset per shared error source applied across every edge that source supplied"),
    (OD, 264, 264, "apply each single param as a half width across applicable edges"),
    (OD, 264, 264, "A value whose source states no spread stays fixed, on 37g's own ground"),
    (OD, 217, 217, "whose existing per-channel relation gain learns the weight from the data (the owner: \"Option c\")"),
    (SS, 160, 160, "476 gains (28 relations × 17 channels)"),
    (SS, 232, 232, "a marker for processes of different speed"),
    (SS, 345, 345, "a steady-state gain is an elasticity times a flux share"),
    (SS, 56, 56, "−1 for a loss"),
    (LRE, 56, 56, "losing one of k catalysts removes 1/k"),
    (LRE, 196, 196, "with a learned exponent per node type"),
    (LRE, 1064, 1064, "self.maximum_gain = contraction"),
    (LRE, 1303, 1303, "all below the contraction bound"),
    (LRE, 1307, 1307, "self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)"),
    (LRE, 1708, 1708, "torch.sigmoid(self.entry_gain_logit)[self.entry_edge_relation]"),
    (LRE, 1719, 1719, "* row_gain"),
    (ED, 688, 689, "Absent column, or\n    # an absent value in it, means weight 1"),
    (ED, 715, 715, "node_types=nodes.node_type.to_numpy()"),
    (ED, 722, 722, "edge_relation=edges.relation_type.map(relation_index)"),
    (BPG, 14, 15, "the AND/OR\n                 structure of the rule is kept as a reaction attribute, not expanded"),
    (BPG, 227, 227, "\"stoichiometric_coefficient\": abs(float(coefficient))"),
    (RI, 506, 507, "It is 1 for every edge but the\n        driving-force edges"),
    (RI, 591, 591, "for species_id, _ in reaction.reactants"),
    (MP, 233, 233, "what one pore of this ion and this conductance weighs at VM_c"),
    (MP, 226, 226, "E_i already carries the valence through its 1/z"),
    (MP, 492, 492, "the project holds no conductance for an individual channel"),
    (MP, 494, 494, "every single-ion pore of one ion carries the same weight"),
    (DEN, 7, 7, "one mechanism edge, relation targets, from the drug node to each node the drug would otherwise be seeded on"),
    (DEN, 94, 94, "(\"perturbation_id\", \"drug_node_id\", \"target_node_id\", \"sign\", \"magnitude\")"),
    (MDT, 69, 69, "occupancy weighting of amendment item 37 (37h, 37i), which is not built and which nothing reads yet"),
    (BEW, 15, 15, "w_k(g) = x_k(g) / (max_j x_j(g) + 1)"),
    (RMM, 1988, 1988, "\"--channels-per-cell-class\", type=int, default=1"),
    (RMM, 2031, 2031, "\"--propagation-channels\", type=int, default=4"),
    (NI, 78, 78, "The mixture is not in the registered model"),
    (CM, 143, 143, "def read_alternative_members"),
]
bad = 0
for path, a, b, quote in checks:
    lines = open(f"{R}/{path}", encoding="utf-8").read().split("\n")
    text = "\n".join(lines[a - 1:b])
    ok = quote in text
    bad += not ok
    print(("ok  " if ok else "MISS") + f" {path}:{a}-{b} {quote[:70]!r}")
print(f"{len(checks) - bad} of {len(checks)} found")
