"""Check that each quoted fragment occurs at (or within +-W lines of) the cited path:line range. Read-only."""
import re, sys, os
ROOT = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208"
AB = {"PR": "docs/preregistration.md", "OD": "docs/open_decisions.md", "SS": "docs/study_sheet.md",
      "LRE": "mechanistic_pathway_learning/models/linear_response_encoder.py",
      "ER": "mechanistic_pathway_learning/models/exposure_ramp.py", "RR": "configs/registered_rules.json",
      "RMM": "experiments/run_main_model.py", "PILOT": "docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md",
      "MP": "mechanistic_pathway_learning/graph/membrane_potential.py",
      "BPG": "mechanistic_pathway_learning/graph/build_physiology_graph.py",
      "EQ": "docs/exploration_queue.md", "THS": "mechanistic_pathway_learning/evaluation/target_held_out_split.py",
      "FP": "docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md",
      "RT": "docs/records/2026-10/relation_timescale_ordering_2026-10-26.md",
      "PUL": "mechanistic_pathway_learning/models/positive_unlabelled_likelihood.py"}
cache = {}
def lines(p):
    if p not in cache:
        with open(os.path.join(ROOT, AB.get(p, p)), encoding="utf-8") as f:
            cache[p] = f.read().split("\n")
    return cache[p]
def norm(s):
    s = s.replace("drug", "[compound]").replace("[compound]", "X")
    return re.sub(r"\s+", " ", s).replace("**", "").replace("`", "").strip()
def check(key, p, a, b, frag, W=0):
    L = lines(p)
    seg = norm(" ".join(L[a-1-W:b+W]))
    ok = norm(frag) in seg
    where = ""
    if not ok:
        # find where it is, if anywhere
        full = [norm(" ".join(L[i:i+3])) for i in range(len(L))]
        hits = [i+1 for i, s in enumerate(full) if norm(frag) in s]
        where = f" found at {hits[:4]}" if hits else " NOT FOUND in file"
    print(f"{'OK ' if ok else 'BAD'} {key:10s} {p}:{a}-{b} '{frag[:70]}'{where}")
C = [l.split("|", 4) for l in open(sys.argv[1]).read().strip().split("\n") if l and not l.startswith("#")]
for key, p, a, b, frag in C:
    check(key.strip(), p.strip(), int(a), int(b), frag.strip())
