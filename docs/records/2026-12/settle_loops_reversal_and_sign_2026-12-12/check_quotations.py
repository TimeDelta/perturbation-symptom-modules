"""Pass SETTLE-LOOPS. Mechanical check that every quotation of 20 characters or more in the record is word for word
in a saved page of the pass folder or in a repository file (whitespace and line-wrap normalised; markup tags of the
saved XML removed). Arguments: record, pass folder, repository root. Prints the quotations it does not find."""
import sys, re, glob, os, html, json
record, pages, repo = sys.argv[1:4]
def norm(t): return re.sub(r"\s+", " ", t).strip()
corpus = []
for f in sorted(glob.glob(os.path.join(pages, "*.txt"))):
    raw = open(f, encoding="utf-8", errors="replace").read()
    texts = [raw]
    try:
        d = json.loads(raw)
        def walk(o):
            if isinstance(o, str): texts.append(o)
            elif isinstance(o, dict): [walk(v) for v in o.values()]
            elif isinstance(o, list): [walk(v) for v in o]
        walk(d)
    except Exception:
        pass
    stripped = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<xref[^>]*>.*?</xref>", "", raw, flags=re.S)))
    texts.append(stripped)
    corpus.append((os.path.basename(f), norm(" ".join(texts))))
repo_files = ["docs/open_decisions.md", "docs/preregistration.md", "docs/nonlinearity_inventory.md", "CLAUDE.md",
              "mechanistic_pathway_learning/models/linear_response_encoder.py", "mechanistic_pathway_learning/graph/membrane_potential.py",
              "mechanistic_pathway_learning/graph/build_physiology_graph.py", "docs/records/2026-12/settle_point_as_decided_2026-12-08.md",
              "docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md", "experiments/audit_physiology.py"]
for f in repo_files:
    t = open(os.path.join(repo, f), encoding="utf-8").read()
    t = re.sub(r"\n\s*#\s*", " ", t)  # comment continuation lines
    corpus.append((f, norm(t)))
text = norm(open(record, encoding="utf-8").read())
quotes = [q for i, q in enumerate(text.split('"')) if i % 2 == 1 and len(q) >= 20]  # odd segments are inside quotation marks
missing = 0
for q in quotes:
    parts = [p.strip() for p in re.split(r"\s*(?:\.\.\.|\[\.\.\.\])\s*", q) if len(p.strip()) >= 12]
    for part in parts:
        hits = [name for name, c in corpus if part in c]
        if not hits:
            missing += 1; print("NOT FOUND:", part[:160])
print(len(quotes), "quotations checked;", missing, "parts not found")
