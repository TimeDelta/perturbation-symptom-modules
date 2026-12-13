"""Check every path:line citation in repo_map.md against the repository at the worktree.

A citation is checked when a quotation ends right before it: "..." or `...` followed by at most a comma, a space and
an opening parenthesis (the report's form: "quote" (PR:12) or "quote", PR:12). The quotation is split on '...' and
each fragment of at least 12 characters is searched for in the cited lines +-2 (whitespace, backticks, ** and quote
characters normalised; '[compound]' read as the word it replaces). A fragment not found there is searched for in the
whole file, and the lines that hold its first 40 characters are printed.
"""
import re, subprocess, sys
from pathlib import Path

REPO = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208")
REPORT = Path(sys.argv[1])
ABBR = {
    "PR": "docs/preregistration.md", "OD": "docs/open_decisions.md", "SS": "docs/study_sheet.md",
    "NI": "docs/nonlinearity_inventory.md", "RR": "configs/registered_rules.json",
    "LRE": "mechanistic_pathway_learning/models/linear_response_encoder.py",
    "RF": "mechanistic_pathway_learning/models/root_finder.py",
    "ER": "mechanistic_pathway_learning/models/exposure_ramp.py",
    "BPG": "mechanistic_pathway_learning/graph/build_physiology_graph.py",
    "RI": "mechanistic_pathway_learning/graph/reactome_import.py",
    "MP": "mechanistic_pathway_learning/graph/membrane_potential.py",
    "DEN": "mechanistic_pathway_learning/graph/drug_entry_nodes.py",
    "GPS": "mechanistic_pathway_learning/graph/gene_protein_split.py",
    "NVB": "experiments/build_neuronal_graph_variant.py",
    "ED": "mechanistic_pathway_learning/evaluation/experiment_data.py",
    "RMM": "experiments/run_main_model.py", "GS": "docs/graph_summary.md",
    "CED": "docs/records/2026-12/chronic_exposure_design_2026-12-05.md", "EQ": "docs/exploration_queue.md",
    "MCS": "experiments/measure_complex_conjunction_semantics.py",
    "MDT": "mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py",
    "NTR": "mechanistic_pathway_learning/graph/neurotransmission_regulation.py",
}
files = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True).stdout.split()

def resolve(name):
    if name in ABBR:
        return ABBR[name]
    if name in files:
        return name
    hits = [f for f in files if f.endswith("/" + name)]
    return hits[0] if len(hits) == 1 else None

def strip_marker(line):
    # a line's leading comment, list or quote marker is layout, not text
    return re.sub(r"^\s*(?:#+|-|>|\*)?\s*", "", line)

def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[`*\"']", "", s)
    s = s.replace("\\", "")
    return re.sub(r"\s+", " ", s).strip().lower()

text = REPORT.read_text()
# drop section 7 (the check's own results) from what is checked
text = text.split("\n## 7.")[0]
flat = re.sub(r"\s*\n\s*(?:> )?", " ", text)
cite_re = re.compile(r"\b([A-Z]{2,3}|[\w./-]+\.(?:py|md|json|sh)):(\d+)((?:-\d+)?(?:, \d+(?:-\d+)?)*)")
quote_re = re.compile(r'"([^"]{10,}?)"|`([^`]{25,}?)`')
prev_end = 0
results = []
n_cites = n_quoted = 0
unresolved = []
for m in cite_re.finditer(flat):
    name, first, rest = m.group(1), int(m.group(2)), m.group(3)
    path = resolve(name)
    window = flat[prev_end:m.start()]
    prev_end = m.end()
    n_cites += 1
    if path is None:
        unresolved.append(name)
        continue
    ranges = []
    spec = f"{first}{rest}"
    for part in spec.split(", "):
        a, _, b = part.partition("-")
        ranges.append((int(a), int(b) if b else int(a)))
    lines = [strip_marker(x) for x in (REPO / path).read_text().splitlines()]
    near = " ".join(lines[max(0, a - 3): b + 2] for a, b in ranges for _ in [0]) if False else " ".join(
        " ".join(lines[max(0, a - 3): b + 2]) for a, b in ranges)
    near_n = norm(near)
    # a citation may itself sit in backticks, so an opening backtick right before it is allowed
    tail = (re.search(r'"([^"]{10,})"\s*[,;]?\s*\(?\s*`?$', window)
            or re.search(r'(?<![\w`])`([^`]{20,})`\s*[,;]?\s*\(\s*`?$', window))
    quotes = [tail.group(1)] if tail else []
    n_quoted += bool(quotes)
    for q in quotes:
        q = q.replace("[compounds]", "drugs").replace("[compound]", "drug").replace("[compound's]", "drug's")
        for frag in re.split(r"\s*(?:\.\.\.|…)\s*", q):
            f = norm(frag)
            if len(f) < 12:
                continue
            ok = f in near_n
            where = ""
            if not ok:
                found = [i + 1 for i in range(len(lines)) if f[:40] in norm(" ".join(lines[i:i + 3]))]
                where = f"found at {found[:6]}" if found else "NOT IN FILE"
            results.append((ok, f"{name}:{spec}", frag[:90], where))
n_ok = sum(r[0] for r in results)
print(f"citations parsed: {n_cites}; with a quotation right before them: {n_quoted}")
print(f"fragments checked: {len(results)}; at the cited lines: {n_ok}; elsewhere or missing: {len(results) - n_ok}")
for ok, c, frag, where in results:
    if not ok:
        print(f"MISS {c}: {frag!r} -> {where}")
print("unresolved names:", sorted(set(unresolved)))
