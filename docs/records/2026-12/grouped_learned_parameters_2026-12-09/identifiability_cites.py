"""Check every repository quotation in identifiability.md at its cited lines (whitespace-normalised)."""
import re
ROOT = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
PR, OD = "docs/preregistration.md", "docs/open_decisions.md"
LRE = "mechanistic_pathway_learning/models/linear_response_encoder.py"
NOH = "mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py"
RI = "mechanistic_pathway_learning/graph/reactome_import.py"
CITES = [
    (PR, 3135, 3135, "a learned headroom per relation type as the fallback where no value is sourced"),
    (LRE, 1307, 1307, "self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)"),
    (LRE, 1302, 1302, "def relation_gain(self)"),
    (LRE, 195, 196, "with a learned exponent per node type"),
    (LRE, 613, 614, "log_power_mean_exponent = nn.Parameter"),
    (PR, 3167, 3168, "is clamped to whatever bound its own evidence supplies, and one with no bound of any kind stays fixed"),
    (PR, 3170, 3171, "leaving it unbounded leaves the amount of error it absorbs unbounded"),
    (PR, 3218, 3219, "starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk toward the class value"),
    (PR, 3219, 3219, "a per-pair offset shrunk toward the class value"),
    (PR, 3306, 3307, "learned from the class median in log space with a per-drug offset and a soft clamp"),
    (PR, 3307, 3307, "per-drug offset"),
    (OD, 201, 201, "For a Michaelis-Menten edge with elasticity at rest e = K / (K + S0), the fractional change of the rate for a fractional change x of the ligand is f(x) = e x / (1 + (1 - e) x), with f'(x) = e / (1 + (1 - e) x)^2: f(-1) = -1, f'(0) = e, and f rises toward K / S0"),
    (OD, 201, 201, "Compiling the list is research"),
    (NOH, 16, 17, "P(symptom s | perturbation p) = 1 - (1 - leak_s) * prod_k (1 - link_{k,s} * activation_k(p))"),
    (NOH, 232, 233, "torch.sigmoid(activation_logit)"),
    (PR, 1875, 1875, "a drug is held out whole when any of its targets is in it"),
    (PR, 3608, 3608, "no label of a held-out perturbation enters training"),
    (LRE, 701, 701, "sum_r m_r |m_r|^(p-1) / sum_r |m_r|^(p-1)"),
    (LRE, 703, 703, "clamp_min(1e-30)"),
    (PR, 3144, 3145, "several stable states combine by noisy-OR"),
    (RI, 506, 507, "1 for every edge but the driving-force edges of the computed membrane-potential build"),
]


def norm(t):
    return re.sub(r"\s+", " ", t.replace("\\|", "|")).strip()


bad = 0
for path, a, b, q in CITES:
    lines = open(ROOT + path, encoding="utf-8").read().split("\n")
    seg = norm(" ".join(lines[a - 1:b]))
    ok = norm(q) in seg
    bad += not ok
    print(("OK  " if ok else "MISS") + f" {path}:{a}-{b}: {q[:80]}")
print(f"{len(CITES) - bad} of {len(CITES)} quotations found at their lines")
