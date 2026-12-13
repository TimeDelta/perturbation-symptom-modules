"""Strict re-check of the path:line quotations in design.md (refute pass, 9 December 2026).

Differences from cite_check_design.py:
- every double-quoted string of 10+ characters and every backtick string of 20+ characters is taken, and paired with
  the FIRST citation that follows it within 260 characters of flattened text (not only a citation right after it);
- each fragment (split on '...') is looked for at the cited lines EXACTLY (strict) and at the cited lines +-2 (loose);
- a fragment found only in the loose window, or elsewhere, is printed with the lines that hold it;
- a quotation with no citation after it is listed (it may be the owner's words from the task, or an uncited quote).
Run with python -I. Argument: the report to check.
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
    "BPG": "mechanistic_pathway_learning/graph/build_physiology_graph.py",
    "MP": "mechanistic_pathway_learning/graph/membrane_potential.py",
    "DEN": "mechanistic_pathway_learning/graph/drug_entry_nodes.py",
    "ED": "mechanistic_pathway_learning/evaluation/experiment_data.py",
    "NTR": "mechanistic_pathway_learning/graph/neurotransmission_regulation.py",
    "MCS": "experiments/measure_complex_conjunction_semantics.py",
    "MDT": "mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py",
    "EQ": "docs/exploration_queue.md", "CED": "docs/records/2026-12/chronic_exposure_design_2026-12-05.md",
    "RI": "mechanistic_pathway_learning/graph/reactome_import.py",
    "CM": "mechanistic_pathway_learning/graph/curated_mechanisms.py",
}
files = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True).stdout.split()


def resolve(name):
    if name in ABBR:
        return ABBR[name]
    if name in files:
        return name
    hits = [f for f in files if f.endswith("/" + name)]
    return hits[0] if len(hits) == 1 else None


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[`*\"'#>]", "", s)
    s = s.replace("\\", "")
    s = re.sub(r"^\s*-\s+", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def joined(lines, a, b):
    # join lines a..b (1-based, inclusive), dropping a leading list/comment marker per line
    return norm(" ".join(re.sub(r"^\s*(?:#+|-|>|\*|//)?\s*", "", x) for x in lines[a - 1:b]))


text = REPORT.read_text()
# drop fenced code blocks (the drafts) from the check; they are checked separately
text = re.sub(r"```.*?```", "", text, flags=re.S)
flat = re.sub(r"\s*\n\s*", " ", text)
cite_re = re.compile(r"(?<![\w/])([A-Z]{2,3}|[\w./-]+\.(?:py|md|json|sh)):(\d+)((?:-\d+)?(?:, :?\d+(?:-\d+)?)*)")
quote_re = re.compile(r'"([^"]*)"|`([^`]*)`')  # every span, scanned left to right; short ones skipped below
cites = [(m.start(), m.end(), m.group(1), int(m.group(2)), m.group(3)) for m in cite_re.finditer(flat)]
out = []
n_q = n_frag = n_strict = n_loose = 0
nocite = []
for qm in quote_re.finditer(flat):
    q = qm.group(1) if qm.group(1) is not None else qm.group(2)
    if (qm.group(1) is not None and len(q) < 10) or (qm.group(2) is not None and len(q) < 20):
        continue
    if re.fullmatch(r"[\w./:-]+", q):  # an identifier or a path, not a quotation
        continue
    nxt = [c for c in cites if c[0] >= qm.end() and c[0] - qm.end() <= 260]
    if not nxt:
        nocite.append(q[:100])
        continue
    _, _, name, first, rest = nxt[0]
    path = resolve(name)
    if path is None:
        out.append(f"UNRESOLVED {name}: {q[:60]!r}")
        continue
    lines = (REPO / path).read_text().splitlines()
    ranges = []
    for part in f"{first}{rest}".split(", "):
        part = part.lstrip(":")
        a, _, b = part.partition("-")
        ranges.append((int(a), int(b) if b else int(a)))
    strict = " ".join(joined(lines, a, b) for a, b in ranges)
    loose = " ".join(joined(lines, max(1, a - 2), min(len(lines), b + 2)) for a, b in ranges)
    n_q += 1
    qq = q.replace("[compounds]", "drugs").replace("[compound]", "drug").replace("[compound's]", "drug's")
    for frag in re.split(r"\s*(?:\.\.\.|…)\s*", qq):
        f = norm(frag)
        if len(f) < 12:
            continue
        n_frag += 1
        if f in strict:
            n_strict += 1
            continue
        if f in loose:
            n_loose += 1
            hit = [i + 1 for i in range(len(lines)) if f[:30] in joined(lines, i + 1, min(len(lines), i + 3))]
            out.append(f"LOOSE {name}:{first}{rest}: {frag[:80]!r} -> lines holding its start {hit[:5]}")
            continue
        hit = [i + 1 for i in range(len(lines)) if f[:30] in joined(lines, i + 1, min(len(lines), i + 3))]
        out.append(f"MISS  {name}:{first}{rest}: {frag[:80]!r} -> {('start at ' + str(hit[:6])) if hit else 'NOT IN FILE'}")
print(f"quotations paired with a following citation: {n_q}; fragments: {n_frag}; at the exact lines: {n_strict}; "
      f"only within +-2: {n_loose}; elsewhere or missing: {n_frag - n_strict - n_loose}")
for o in out:
    print(o)
print(f"\nquotations with no citation within 260 characters after them: {len(nocite)}")
for q in nocite:
    print("  NOCITE", repr(q))
