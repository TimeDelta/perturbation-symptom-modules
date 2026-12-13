"""refute_cites.py: checks every repository quotation in design.md and identifiability.md at its cited path:line.
Run from the worktree root. Normalises whitespace, backticks and bold markers; "[compound]" is read as "drug"."""
import re, sys
P = "mechanistic_pathway_learning"
AB = dict(PR="docs/preregistration.md", OD="docs/open_decisions.md", SS="docs/study_sheet.md", NI="docs/nonlinearity_inventory.md",
          LRE=f"{P}/models/linear_response_encoder.py", NOH=f"{P}/models/noisy_or_pathway_module_model.py",
          ED=f"{P}/evaluation/experiment_data.py", BPG=f"{P}/graph/build_physiology_graph.py", RI=f"{P}/graph/reactome_import.py",
          MP=f"{P}/graph/membrane_potential.py", CM=f"{P}/graph/curated_mechanisms.py", DEN=f"{P}/graph/drug_entry_nodes.py",
          MDT=f"{P}/perturbation/map_drug_targets_to_graph_nodes.py", BEW=f"{P}/graph/brain_expression_weights.py",
          RMM="experiments/run_main_model.py", REC="docs/records/2026-12/item37a_pore_reactions_2026-12-06.md")
C = [  # (report, abbreviation, first line, last line, quotation)
 ("D", "SS", 345, 345, "a steady-state gain is an elasticity times a flux share"),
 ("D", "OD", 264, 264, "apply each single param as a half width across applicable edges"),
 ("D", "OD", 264, 264, "one offset per error source"),
 ("D", "OD", 264, 264, "one bounded offset per shared error source applied across every edge that source supplied"),
 ("D", "OD", 264, 264, "Yes please"),
 ("D", "PR", 3094, 3095, "sourced and not assumed to be 1"),
 ("D", "PR", 3095, 3096, "a population whose coefficient cannot be sourced keeps 1 with that stated in its row"),
 ("D", "LRE", 1307, 1307, "self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)"),
 ("D", "LRE", 1064, 1064, "self.maximum_gain = contraction"),
 ("D", "PR", 3139, 3139, "(5) the 0.9 gain clamp removed"),
 ("D", "OD", 201, 201, "unannotated edges keep the relation's shared linear gain"),
 ("D", "OD", 201, 201, "encodes, regulates_transcription_of, member_of, product_of and the electrical driving_force"),
 ("D", "OD", 201, 201, "stay linear"),
 ("D", "MP", 494, 494, "every single-ion pore of one ion carries the same weight"),
 ("D", "ED", 722, 722, "edge_relation=edges.relation_type.map(relation_index)"),
 ("D", "BPG", 227, 227, '"stoichiometric_coefficient": abs(float(coefficient))'),
 ("D", "RI", 591, 591, "for species_id, _ in reaction.reactants"),
 ("D", "ED", 688, 689, "Absent column, or an absent value in it, means weight 1"),
 ("D", "ED", 715, 715, "node_types=nodes.node_type.to_numpy()"),
 ("D", "BPG", 14, 15, "the AND/OR structure of the rule is kept as a reaction attribute, not expanded"),
 ("D", "RMM", 1988, 1988, '"--channels-per-cell-class", type=int, default=1'),
 ("D", "RMM", 2031, 2031, '"--propagation-channels", type=int, default=4'),
 ("D", "PR", 2864, 2864, "One weight per pore population, with a curated, sourced table of which reactions are the same pore"),
 ("D", "MDT", 69, 69, "occupancy weighting of amendment item 37 (37h, 37i), which is not built and which nothing reads yet"),
 ("D", "DEN", 94, 94, '("perturbation_id", "drug_node_id", "target_node_id", "sign", "magnitude")'),
 ("D", "PR", 3167, 3168, "one with no bound of any kind"),
 ("D", "PR", 3170, 3171, "there's no data on its bounds and leaving it unbounded leaves the amount of error it absorbs unbounded"),
 ("D", "PR", 2474, 2474, "computed where its inputs exist, calibrated where they do not"),
 ("D", "PR", 3300, 3300, "(1 - fu) times the carrier's share"),
 ("D", "RI", 506, 507, "is 1 for every edge but the driving-force edges"),
 ("D", "PR", 4126, 4126, "the 0.9 gain clamp and the normalisation divisor stay"),
 ("D", "PR", 4126, 4126, "In this build only"),
 ("D", "LRE", 56, 56, "losing one of k catalysts removes 1/k"),
 ("D", "MP", 492, 492, "the project holds no conductance for an individual channel"),
 ("D", "MP", 226, 226, "E_i already carries the valence through its 1/z"),
 ("D", "OD", 217, 217, 'whose existing per-channel relation gain learns the weight from the data (the owner: "Option c")'),
 ("D", "LRE", 1708, 1708, "torch.sigmoid(self.entry_gain_logit)[self.entry_edge_relation]"),
 ("D", "NI", 78, 78, "is not in the registered model"),
 ("D", "PR", 3135, 3135, "a learned headroom per relation type as the fallback where no value is sourced"),
 ("D", "PR", 3135, 3135, "[P 13]"),
 ("D", "SS", 232, 232, "a marker for processes of different speed"),
 ("D", "OD", 200, 200, "the secondary coupling gain constrained to at most the primary"),
 ("D", "OD", 200, 200, "couples_primary gain times sigmoid(theta)"),
 ("D", "MP", 233, 233, "g_i |E_i - V_rest| / g_total in millivolts: what one pore of this ion and this conductance weighs at VM_c"),
 ("D", "PR", 3137, 3137, "per-relation-type. and only for the unsourced values is good for that per-relation learned fallback"),
 ("D", "PR", 4123, 4123, "h = P(sum_r gain_r S_r h + u)"),
 ("D", "LRE", 1303, 1303, "below the contraction bound"),
 ("D", "PR", 3175, 3175, "enforced by a bounded transform rather than by projection after each step"),
 ("D", "PR", 3218, 3219, "a pair with no sourced value starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk toward the class value"),
 ("D", "PR", 3218, 3218, "1-4. go with recommendations"),
 ("D", "DEN", 7, 7, "one mechanism edge, relation targets, from the drug node to each node the drug would otherwise be seeded on"),
 ("D", "PR", 3306, 3307, "from the class median in log space with a per-drug offset and a soft clamp, as 37h has it"),
 ("D", "OD", 200, 200, "already a learned per-edge multiplier of this kind (one logit per gated edge, pulled to its evidence prior), but they are not registered"),
 ("D", "OD", 177, 177, "| built;"),
 ("D", "OD", 256, 256, "there are already per-edge parameters for certain relationships per the physiology so that also breaks it"),
 ("D", "SS", 160, 160, "476 gains (28 relations × 17 channels)"),
 ("D", "PR", 3217, 3218, "needs a strict definition that should be addressed by a fable pass"),
 ("D", "SS", 56, 56, "−1 for a loss"),
 ("D", "LRE", 196, 196, "with a learned exponent per node type"),
 ("D", "LRE", 614, 614, "log_power_mean_exponent = nn.Parameter"),
 ("I", "OD", 201, 201, "f rises toward K / S0"),
 ("I", "OD", 201, 201, "f(-1) = -1"),
 ("I", "OD", 201, 201, "For a Michaelis-Menten edge with elasticity at rest e = K / (K + S0), the fractional change of the rate for a fractional change x of the ligand is f(x) = e x / (1 + (1 - e) x), with f'(x) = e / (1 + (1 - e) x)^2: f(-1) = -1, f'(0) = e, and f rises toward K / S0"),
 ("I", "OD", 201, 201, "Compiling the list"),
 ("I", "LRE", 1302, 1307, "self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)"),
 ("I", "LRE", 195, 196, "with a learned exponent per node type"),
 ("I", "PR", 3167, 3168, "is clamped to whatever bound its own evidence supplies, and one with no bound of any kind stays fixed"),
 ("I", "PR", 3167, 3167, "one with no bound of any kind stays fixed"),
 ("I", "PR", 3170, 3171, "leaving it unbounded leaves the amount of error it absorbs unbounded"),
 ("I", "PR", 3218, 3219, "starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk toward the class value"),
 ("I", "PR", 3219, 3219, "a per-pair offset shrunk toward the class value"),
 ("I", "PR", 3306, 3307, "learned from the class median in log space with a per-drug offset and a soft clamp"),
 ("I", "PR", 3307, 3307, "per-drug offset"),
 ("I", "NOH", 16, 17, "P(symptom s | perturbation p) = 1 - (1 - leak_s) * prod_k (1 - link_{k,s} * activation_k(p))"),
 ("I", "NOH", 232, 233, "torch.sigmoid(activation_logit)"),
 ("I", "PR", 1875, 1875, "a drug is held out whole when any of its targets is in it"),
 ("I", "PR", 3608, 3608, "no label of a held-out perturbation enters training"),
 ("I", "RI", 506, 507, "1 for every edge but the driving-force edges of the computed membrane-potential build"),
 ("I", "LRE", 701, 704, "sum_r m_r |m_r|^(p-1) / sum_r |m_r|^(p-1)"),
 ("I", "LRE", 701, 704, "clamp_min(1e-30)"),
 ("I", "PR", 3144, 3145, "several stable states combine by noisy-OR"),
 ("I", "PR", 3135, 3135, "learned headroom per relation type"),
 # quotations this refutation relies on
 ("R", "PR", 3187, 3188, "The affinities are learned from the first build, inside their clamps"),
 ("R", "PR", 3194, 3195, "elsewhere a learned affinity is clamped to its own published range"),
 ("R", "PR", 3226, 3227, "The fallback is not used for receptor ligands at all"),
 ("R", "PR", 3227, 3227, "no value for receptor ligands: send to sourcing"),
 ("R", "PR", 3215, 3215, "no uniform fallback. it's too"),
 ("R", "RI", 590, 590, 'reversible=False, subsystem="Reactome"'),
 ("R", "ED", 742, 742, "node_compartment=nodes.compartment"),
 ("R", "NOH", 44, 44, "One learnable [0, 1] gate per (pathway module, graph node)"),
 ("R", "SS", 160, 160, "Under 9.158 (adopted 30 November 2026, not built) the supports go"),
 ("R", "SS", 160, 160, "The design rule that once ruled out every per-node parameter was withdrawn on 7 December 2026 (9.135)"),
 ("R", "OD", 256, 256, "The rule against per-node parameters does not bar a per-protein parameter"),
 ("R", "OD", 264, 264, "A value whose source states no spread stays fixed"),
 ("R", "OD", 264, 264, "what counts as one source (a publication, a method within a publication, a laboratory across publications, or a method across laboratories) is the owner's to rule"),
 ("R", "OD", 264, 264, "Recorded 27 November 2026 without the owner having read the row"),
 ("R", "OD", 200, 200, "(c) per-edge strengths"),
 ("R", "LRE", 140, 140, 'UNSIGNED_RELATIONS = ("binds",)'),
 ("R", "LRE", 614, 614, "torch.zeros(num_node_types, propagation_channels)"),
 ("R", "PR", 3134, 3135, "(3) a sourced upward headroom per node wherever one can be sourced"),
 ("R", "OD", 268, 268, "Each module's readout weight of D entries becomes a scale and a bias"),
 ("R", "OD", 268, 268, "replaced on 1 December 2026 by an attention over the members"),
 ("R", "PR", 3267, 3268, "asked whether one gate per drug shared across the central isoforms should replace the per-isoform gates: \"Yes\""),
 ("R", "PR", 3269, 3269, "So the registered form is one binary gate per drug"),
 ("R", "PR", 3274, 3275, "stay subject to its identifiability screen after the held-out draw"),
 ("R", "OD", 242, 242, "one categorical gate per contested pair"),
 ("R", "OD", 242, 242, "which will improve the identifiability of the gates"),
 ("R", "REC", 116, 117, "52 populations over the 56 pore reactions"),
 ("R", "REC", 117, 117, "is held nowhere either"),
 ("R", "PR", 3220, 3221, "Class is the GtoPdb family of the protein, pinned release, crossed with the pair's mode of action"),
 ("R", "NI", 78, 78, "The mixture is not in the registered model"),
 ("R", "OD", 217, 217, "Ruled later on 8 November 2026"),
 ("R", "PR", 3168, 3168, "The owner, 18 November 2026"),
 ("R", "PR", 3172, 3173, "the published range where only a range exists, a depletion null where one exists, and a measured occupancy where one exists"),
 ("R", "PR", 3215, 3216, "no uniform fallback. it's too non-physiological"),
 ("R", "NOH", 56, 56, "In eval mode the gate is the mean of the training gate distribution"),
 ("R", "BEW", 15, 15, "w_k(g) = x_k(g) / (max_j x_j(g) + 1)"),
]


def norm(s):
    s = s.replace("[compound]", "drug").replace("`", "").replace("**", "")
    return re.sub(r"\s+", " ", s).strip()


lines = {}
bad = 0
for rep, ab, a, b, q in C:
    path = AB[ab]
    if path not in lines:
        lines[path] = open(path, encoding="utf-8").read().split("\n")
    seg = norm(" ".join(re.sub(r"^\s*#\s?", "", x) for x in lines[path][a - 1:b]))  # a comment's '#' at a line start is not text
    ok = norm(q) in seg
    # where is it really, if not there?
    where = ""
    if not ok:
        bad += 1
        whole = [norm(" ".join(lines[path][i:i + 3])) for i in range(len(lines[path]))]
        hits = [i + 1 for i, w in enumerate(whole) if norm(q) in w]
        where = f"  (found at lines starting {hits[:5]})" if hits else "  (not found within any 3-line window)"
    print(f"{'OK ' if ok else 'BAD'} [{rep}] {ab}:{a}-{b}: {q[:90]}{where}")
print(f"\n{len(C) - bad} of {len(C)} found at their cited lines")
