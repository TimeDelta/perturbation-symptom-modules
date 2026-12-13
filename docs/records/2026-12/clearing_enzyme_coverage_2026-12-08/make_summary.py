"""P5 pass tool (round 2): regenerate summary_table.md and print the counts the record quotes, from proposed_clears_rows.csv.
An asterisk marks an enzyme whose row rests on one source. Run from the worktree root."""
import csv, collections
from pathlib import Path
HERE = Path(__file__).parent
rows = list(csv.DictReader(open(HERE / "proposed_clears_rows.csv")))
edge = [r for r in rows if r["gives_a_candidate_edge"] == "True"]
by = collections.defaultdict(lambda: collections.defaultdict(list))
for r in edge: by[r["drug"]][r["role"]].append(r["enzyme_gene"] + ("*" if r["n_sources"] == "1" else ""))
lines = ["| Medication | Main | Contributing | Minor |", "|---|---|---|---|"]
for d in sorted(by, key=str.lower):
    lines.append(f"| {d} | " + " | ".join(", ".join(sorted(by[d][k])) for k in ("main", "contributing", "minor")) + " |")
(HERE / "summary_table.md").write_text("\n".join(lines) + "\n")
meds = {r["drug"] for r in rows}; emeds = {r["drug"] for r in edge}
print("rows", len(rows), "medications", len(meds), "edges", len(edge), "medications with an edge", len(emeds), "enzymes", len({r["enzyme_gene"] for r in edge}))
print("edge roles", dict(collections.Counter(r["role"] for r in edge)))
print("edges by number of sources", dict(sorted(collections.Counter(r["n_sources"] for r in edge).items())))
for role in ("main", "contributing", "minor"):
    print(role, "by sources", dict(sorted(collections.Counter(r["n_sources"] for r in edge if r["role"] == role).items())))
print("single-source edges by source", collections.Counter(r["sources"].split(" (")[0] for r in edge if r["n_sources"] == "1").most_common())
print("enzymes", collections.Counter(r["enzyme_gene"] for r in edge).most_common())
print("main enzyme counts", collections.Counter(r["enzyme_gene"] for r in edge if r["role"] == "main").most_common())
noedge = meds - emeds
kinds = collections.Counter()
for d in noedge:
    rs = [r for r in rows if r["drug"] == d]
    kinds["none" if any(r["role"] == "none" for r in rs) else ("family named, no member" if any(r["role"] in ("main", "contributing") for r in rs) else "unknown")] += 1
print("medications without an edge", len(noedge), dict(kinds))
print("edges with a label quote", sum(bool(r["fda_label_quote"]) for r in edge), "with an EMA quote", sum(bool(r["ema_quote"]) for r in edge), "with ChEMBL literature refs", sum(bool(r["chembl_literature_refs"]) for r in edge),
      "in FDA examples table", sum(bool(r["fda_examples_table"]) for r in edge), "with a CPIC level", sum(bool(r["cpic_level"]) for r in edge), "CPIC A/B", sum(r["cpic_level"] in ("A", "A/B", "B") for r in edge),
      "with a stated fraction or size", sum(bool(r["fraction_or_size"]) for r in edge))
print("edges that rest on CPIC alone", [(r["drug"], r["enzyme_gene"]) for r in edge if r["sources"].startswith("CPIC")])
