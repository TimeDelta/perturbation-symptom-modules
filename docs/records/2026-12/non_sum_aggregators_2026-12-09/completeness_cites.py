"""Exact-line check of the repository quotations new in completeness.md (run with python -I -B)."""
import re
R = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
E = [
 ("mechanistic_pathway_learning/graph/brenda_enzyme_regulation.py", 43, 44, "enzyme without its cofactor does not turn over"),
 ("mechanistic_pathway_learning/graph/brenda_enzyme_regulation.py", 4, 5, "2,109 `cofactor_of`"),
 ("mechanistic_pathway_learning/graph/brenda_enzyme_regulation.py", 119, 120, "enzyme_of_accession"),
 ("mechanistic_pathway_learning/graph/build_physiology_graph.py", 25, 29, "so dopamine reaches DRD1-5"),
 ("mechanistic_pathway_learning/graph/build_physiology_graph.py", 25, 29, "every edge, binds included, runs metabolite -> gene only"),
 ("mechanistic_pathway_learning/graph/build_physiology_graph.py", 21, 22, "binds edges are added in both directions"),
 ("mechanistic_pathway_learning/graph/neurotransmission_regulation.py", 8, 10, "the gene feeds it"),
 ("experiments/extract_brenda_enzyme_regulation.py", 91, 93, "competitive"),
 ("docs/study_sheet.md", 370, 370, "Desensitisation scales a receptor's gain by its own occupancy, a product of states"),
 ("docs/study_sheet.md", 370, 370, "integral feedback gives perfect adaptation"),
 ("docs/study_sheet.md", 369, 369, "An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither"),
 ("docs/study_sheet.md", 369, 369, "a live difference between the two registered encoders"),
 ("docs/open_decisions.md", 238, 238, "slow adaptive state per receptor node driven by its integrated occupancy, read twice, once acute and once adapted"),
 ("experiments/measure_complex_conjunction_semantics.py", 7, 8, "For a set that is close to right: k interchangeable members, one gone, a fraction of the pool gone"),
 ("experiments/measure_complex_conjunction_semantics.py", 5, 6, "both encoders aggregate a node's incoming edges additively"),
 ("mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py", 29, 29, "A complex target's magnitude 1 is spread over its subunits' nodes"),
 ("mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py", 13, 14, "every compartment of each"),
 ("mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py", 3, 4, "blocker is a negative sign on the target nodes"),
 ("docs/open_decisions.md", 195, 195, "the luminal side of the nine reactions above routed to them"),
 ("docs/open_decisions.md", 195, 195, "w = max(0, 1 + s x store deviation)"),
 ("docs/open_decisions.md", 195, 195, "off until registered"),
 ("mechanistic_pathway_learning/models/linear_response_encoder.py", 405, 406, "which a linear propagation cannot carry"),
 ("mechanistic_pathway_learning/graph/reactome_import.py", 502, 502, "weight: float = 1.0"),
 ("mechanistic_pathway_learning/graph/reactome_import.py", 871, 871, "\"voltage_gates\""),
 ("docs/preregistration.md", 3134, 3134, "activity not being able to"),
 ("docs/preregistration.md", 3132, 3133, "so that a chain of saturated steps keeps a nonzero gradient"),
 ("docs/preregistration.md", 3171, 3172, "vanishing better than dead gradients"),
 ("docs/preregistration.md", 3094, 3096, "A ligand-gated population's Hill coefficient is sourced and not assumed to be 1"),
 ("docs/preregistration.md", 3153, 3155, "a count of positive-feedback cycles"),
 ("docs/preregistration.md", 4123, 4124, "h = P(sum_r gain_r S_r h + u)"),
 ("docs/preregistration.md", 3139, 3140, "the bottleneck and the pH ceiling inside the loop"),
 ("docs/preregistration.md", 4042, 4044, "(4)'s stability test, once built, reads the"),
 ("mechanistic_pathway_learning/models/linear_response_encoder.py", 97, 99, "one positive gain per channel for each entry relation"),
 ("mechanistic_pathway_learning/models/linear_response_encoder.py", 1106, 1107, "log_input_weight"),
 ("mechanistic_pathway_learning/models/linear_response_encoder.py", 1302, 1307, "torch.tanh(gain_logit)"),
 ("mechanistic_pathway_learning/models/linear_response_encoder.py", 1881, 1887, ".mean(dim=2"),
 ("mechanistic_pathway_learning/graph/redox_pools.py", 24, 25, "redox_capacity +1"),
 ("mechanistic_pathway_learning/graph/membrane_potential.py", 265, 266, "S_i is the pump-clamped pool sensitivity, d ln[ion]_i per uA/cm2"),
 ("mechanistic_pathway_learning/models/exposure_ramp.py", 80, 81, "has no reading, so read_symptom_peaks refuses a ramp that holds one"),
 ("mechanistic_pathway_learning/models/root_finder.py", 184, 184, "def anderson_by_column"),
 ("tests/test_combined_perturbations.py", 102, 102, "test_a_node_two_parts_seed_carries_the_sum_of_their_signed_magnitudes"),
 ("tests/test_combined_perturbations.py", 112, 112, "an input of nothing"),
 ("tests/test_linear_response_root_finder.py", 320, 320, "the response is their sum"),
 ("experiments/build_combined_perturbations.py", 99, 100, "the node then carries the sum of their signed"),
 ("docs/exploration_queue.md", 833, 834, "a slow per-node gain driven by integrated occupancy and read"),
 ("mechanistic_pathway_learning/graph/curated_mechanisms.py", 133, 134, "the two count as one member whose raw expression is the larger of theirs"),
 ("mechanistic_pathway_learning/graph/drug_entry_nodes.py", 6, 7, "to each node the drug would otherwise be seeded on"),
]
norm = lambda t: re.sub(r"\s+", " ", t.replace("#", " "))
ok = 0
for path, a, b, frag in E:
    lines = open(R + path).read().split("\n")
    text = norm(" ".join(lines[a - 1:b]))
    hit = norm(frag) in text
    near = hit or norm(frag) in norm(" ".join(lines[max(0, a - 3):b + 2]))
    ok += hit
    print(("OK   " if hit else ("NEAR " if near else "MISS ")) + f"{path}:{a}-{b} | {frag[:70]}")
print(f"{ok} of {len(E)} at the exact lines")
