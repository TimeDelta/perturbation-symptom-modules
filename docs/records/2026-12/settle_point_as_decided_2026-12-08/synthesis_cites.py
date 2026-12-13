"""Check that each quoted fragment sits at the cited path:line range of the worktree (read only)."""
import re, sys
W = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
A = {"PR": "docs/preregistration.md", "OD": "docs/open_decisions.md", "SS": "docs/study_sheet.md",
     "LRE": "mechanistic_pathway_learning/models/linear_response_encoder.py",
     "ER": "mechanistic_pathway_learning/models/exposure_ramp.py",
     "DEN": "mechanistic_pathway_learning/graph/drug_entry_nodes.py",
     "CP": "mechanistic_pathway_learning/evidence/combined_perturbations.py",
     "BCP": "experiments/build_combined_perturbations.py", "EQ": "docs/exploration_queue.md",
     "NI": "docs/nonlinearity_inventory.md", "MP": "mechanistic_pathway_learning/graph/membrane_potential.py",
     "TS": "mechanistic_pathway_learning/evaluation/target_held_out_split.py",
     "RMM": "experiments/run_main_model.py", "CL": "CLAUDE.md", "RR": "configs/registered_rules.json",
     "HO": "docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md", "LR": "mechanistic_pathway_learning/models/laboratory_readout.py", "SC": "experiments/check_linear_response_signs.py", "PA": "docs/generated/physiology_audit.md", "DR": "docs/records/2026-11/design_review_2026-11-20.md", "PIL": "docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md", "PS": "mechanistic_pathway_learning/graph/perturbseq_responses.py", "RP": "docs/records/2026-12/receptor_plasticity_design_2026-12-05.md", "BPG": "mechanistic_pathway_learning/graph/build_physiology_graph.py"}
cites = [l.rstrip("\n") for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
norm = lambda s: re.sub(r"\s+", " ", s.replace("\\|", "|"))
ok = bad = 0
for c in cites:
    ref, frag = c.split(" ", 1)
    ab, rng = ref.split(":")
    a, b = (rng.split("-") + [rng])[:2]
    a, b = int(a), int(b)
    lines = open(W + A[ab]).read().split("\n")
    text = norm(" ".join(lines[a - 1:b]))
    if norm(frag) in text:
        ok += 1; print("OK  ", ref, "|", frag[:70])
    else:
        bad += 1
        hits = [i + 1 for i, l in enumerate(lines) if norm(frag[:40]) in norm(l)]
        print("MISS", ref, "|", frag[:70], "| found at", hits[:5])
print(ok, "ok", bad, "missing")
