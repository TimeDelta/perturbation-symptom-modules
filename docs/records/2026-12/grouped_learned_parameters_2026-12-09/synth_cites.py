"""synth_cites.py: every repository quotation in report.md, checked at its cited path:line. Run from the worktree root.
Normalises whitespace, backticks and bold markers; "[compound]" is read as the word it stands for."""
import re, sys
P = "mechanistic_pathway_learning"
AB = dict(PR="docs/preregistration.md", OD="docs/open_decisions.md", SS="docs/study_sheet.md", NI="docs/nonlinearity_inventory.md",
          LRE=f"{P}/models/linear_response_encoder.py", NOH=f"{P}/models/noisy_or_pathway_module_model.py",
          ED=f"{P}/evaluation/experiment_data.py", RI=f"{P}/graph/reactome_import.py", MP=f"{P}/graph/membrane_potential.py",
          BPG=f"{P}/graph/build_physiology_graph.py", RMM="experiments/run_main_model.py", CL="CLAUDE.md",
          REC="docs/records/2026-12/item37a_pore_reactions_2026-12-06.md")
C = [
 ("OD", 201, 201, "fixed weight with no nonlinearity"), ("OD", 201, 201, "adding no learned parameter"),
 ("RI", 590, 590, 'reversible=False, subsystem="Reactome"'), ("CL", 1, 400, "the closest version to physiology is used"),
 ("OD", 201, 201, "relation's shared linear gain"), ("SS", 160, 160, "one global ratio"),
 ("OD", 201, 201, "one extraction away"), ("OD", 201, 201, "S0 for brain tissue is not held"),
 ("OD", 201, 201, "unannotated edges keep the relation's shared linear gain"),
 ("RI", 506, 507, "1 for every edge but the driving-force edges"), ("SS", 160, 160, "each shared by every edge of their relation"),
 ("OD", 201, 201, "encodes, regulates_transcription_of, member_of, product_of and the electrical driving_force"), ("OD", 201, 201, "stay linear"),
 ("PR", 3219, 3219, "a per-pair offset shrunk toward the class value"), ("PR", 3226, 3226, "The fallback is not used for receptor ligands at all"),
 ("PR", 3227, 3227, "no value for receptor ligands: send to sourcing"), ("LRE", 56, 56, "losing one of k catalysts removes 1/k of the input"),
 ("MP", 492, 492, "the project holds no conductance for an individual channel"), ("REC", 116, 117, "52 populations over the 56 pore reactions"),
 ("REC", 117, 117, "is held nowhere"), ("MP", 226, 226, "E_i already carries the valence through its 1/z"),
 ("OD", 217, 217, 'whose existing per-channel relation gain learns the weight from the data (the owner: "Option c")'),
 ("PR", 3094, 3095, "sourced and not assumed to be 1"), ("PR", 3095, 3096, "a population whose coefficient cannot be sourced keeps 1 with that stated in its row"),
 ("OD", 264, 264, "A value whose source states no spread stays fixed"), ("PR", 3134, 3134, "(3) a sourced upward headroom per node wherever one can be sourced"),
 ("PR", 3135, 3135, "(4) a learned headroom per relation type as the fallback where no value is sourced"),
 ("OD", 201, 201, "f(-1) = -1"), ("LRE", 614, 614, "torch.zeros(num_node_types, propagation_channels)"), ("NI", 78, 78, "is not in the registered model"),
 ("OD", 242, 242, "harvest more labels for localized perturbations of any two properties with a path between on this graph so that things are better constrained"),
 ("NOH", 44, 44, "One learnable [0, 1] gate per (pathway module, graph node)"), ("SS", 160, 160, "Under 9.158 (adopted 30 November 2026, not built) the supports go"),
 ("OD", 268, 268, "Each module's readout weight of D entries becomes a scale and a bias"), ("OD", 268, 268, "an attention over the members"),
 ("PR", 3144, 3145, "several stable states combine by noisy-OR"),
 ("PR", 3135, 3136, "(4) a learned headroom per relation type as the fallback where no value is sourced, and none where no ceiling exists"),
 ("PR", 3137, 3137, "per-relation-type. and only for the unsourced values is good for that per-relation learned fallback"),
 ("PR", 3134, 3134, "a sourced upward headroom per node"), ("PR", 4123, 4123, "h = P(sum_r gain_r S_r h + u)"),
 ("PR", 3167, 3168, "A learned parameter is clamped to whatever bound its own evidence supplies, and one with no bound of any kind stays fixed"),
 ("PR", 3172, 3173, "the published range where only a range exists, a depletion null where one exists, and a measured occupancy where one exists"),
 ("PR", 3175, 3176, "a bounded transform rather than by projection after each step"),
 ("PR", 3170, 3171, "leaving it unbounded leaves the amount of error it absorbs unbounded"), ("PR", 3170, 3170, "there's no data on its bounds"),
 ("LRE", 1303, 1303, "all below the contraction bound"), ("PR", 4126, 4126, "In this build only"),
 ("OD", 217, 217, "Ruled later on 8 November 2026"), ("PR", 3168, 3168, "The owner, 18 November 2026"),
 ("PR", 3187, 3188, "The affinities are learned from the first build, inside their clamps"),
 ("PR", 3195, 3195, "elsewhere a learned affinity is clamped to its own published range"),
 ("PR", 3197, 3197, "is learned inside its measured occupancy range the same way"),
 ("PR", 3218, 3219, "a pair with no sourced value starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk toward the class value"),
 ("PR", 3220, 3221, "the GtoPdb family of the protein, pinned release, crossed with the pair's mode of action"),
 ("PR", 3218, 3218, "1-4. go with recommendations"), ("OD", 242, 242, "one categorical gate per contested pair"),
 ("OD", 200, 200, "already a learned per-edge multiplier of this kind (one logit per gated edge, pulled to its evidence prior), but they are not registered"),
 ("PR", 3306, 3307, "learned from the class median in log space with a per-[compound] offset and a soft clamp, as 37h has it"),
 ("OD", 256, 256, "there are already per-edge parameters for certain relationships per the physiology so that also breaks it"),
 ("SS", 160, 160, "was withdrawn on 7 December 2026 (9.135)"),
 ("PR", 3267, 3268, "whether one gate per [compound] shared across the central isoforms should replace the per-isoform gates"),
 ("PR", 3269, 3269, "So the registered form is one binary gate per [compound]"),
 ("PR", 3274, 3275, "stay subject to its identifiability screen after the held-out draw"),
 ("OD", 200, 200, "the secondary coupling gain constrained to at most the primary"), ("OD", 200, 200, "couples_primary gain times sigmoid(theta)"),
 ("OD", 200, 200, "(c) per-edge strengths (668, or 668 C)"),
 ("OD", 264, 264, "one bounded offset per shared error source applied across every edge that source supplied"),
 ("OD", 264, 264, "apply each single param as a half width across applicable edges"), ("OD", 264, 264, "Yes please"),
 ("OD", 264, 264, "Recorded 27 November 2026 without the owner having read the row"),
 ("OD", 264, 264, "what counts as one source (a publication, a method within a publication, a laboratory across publications, or a method across laboratories) is the owner's to rule"),
 ("SS", 160, 160, "The operator's 476 gains (28 relations × 17 channels) are each shared by every edge of their relation"),
 ("OD", 201, 201, "enters as a share"), ("OD", 201, 201, "only e relative to the node's other inputs would survive, not its absolute size"),
 ("OD", 201, 201, "Compiling the list is research and goes to a Fable pass"), ("PR", 3215, 3216, "no uniform fallback. it's too non-physiological"),
 ("PR", 3226, 3226, "not used for receptor ligands at all"), ("PR", 3217, 3217, "strict definition"),
 ("OD", 256, 256, "does not bar a per-protein parameter"), ("PR", 4123, 4123, "What is solved"),
 ("ED", 742, 742, "node_compartment=nodes.compartment"), ("ED", 715, 715, "node_types=nodes.node_type.to_numpy()"),
 ("RMM", 1988, 1988, '"--channels-per-cell-class", type=int, default=1'),
 ("LRE", 1307, 1307, "self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)"),
 ("LRE", 1719, 1719, "row_messages.view(-1, num_columns, self.propagation_channels) * row_gain"),
 ("LRE", 1708, 1708, "torch.sigmoid(self.entry_gain_logit)[self.entry_edge_relation]"),
 ("SS", 345, 345, "a steady-state gain is an elasticity times a flux share"),
 ("MP", 233, 233, "what one pore of this ion and this conductance weighs at VM_c"),
]


def norm(t):
    t = t.replace("[compound]", "drug").replace("`", "").replace("**", "")
    return re.sub(r"\s+", " ", t).strip()


lines = {}
ok = 0
for ab, a, b, q in C:
    path = AB[ab]
    if path not in lines:
        lines[path] = open(path, encoding="utf-8").read().split("\n")
    text = norm(" ".join(lines[path][a - 1:b]))
    hit = norm(q) in text
    ok += hit
    if not hit:
        where = [i + 1 for i in range(len(lines[path])) if norm(q)[:40] in norm(" ".join(lines[path][i:i + 2]))][:3]
        print(f"MISS {ab}:{a}-{b}: {q[:90]}  (found starting at {where})")
    else:
        print(f"ok   {ab}:{a}-{b}: {q[:90]}")
print(f"\n{ok} of {len(C)} found at their cited lines")
