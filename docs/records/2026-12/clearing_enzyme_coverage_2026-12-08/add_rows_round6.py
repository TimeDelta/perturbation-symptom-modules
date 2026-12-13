"""P5 pass tool (round 6, 8 Dec 2026, on Fable): write curation_batch10.txt, the rows the pass read out of the literature sweep
for medications that had no candidate edge (unsourced_sweep_digest.txt; the saved Europe PMC responses under pages/).
The pass supplies one line per row in curation_batch10_spec.txt:
    medication | gene | role | PMID ~ kind of study ~ quoted sentence [~ second quoted sentence] [;; PMID ~ kind ~ quote ...] | note
The script takes each paper's citation fields from the saved Europe PMC record and REFUSES a quotation that is not literally in
the saved abstract (or, where marked "T", in the saved title). It rewrites curation_batch10.txt whole on every run.
Run: python add_rows_round6.py   (then build_rows.py from the worktree root)."""
import glob, json, re
from pathlib import Path
HERE = Path(__file__).parent
REC = {}
for f in sorted(glob.glob(str(HERE / "pages/*.txt"))):
    try: d = json.load(open(f))
    except Exception: continue
    if isinstance(d, dict):
        for r in d.get("resultList", {}).get("result", []):
            if r.get("pmid"): REC.setdefault(r["pmid"], (Path(f).name, r))
norm = lambda s: " ".join(re.sub(r"<[^>]+>", " ", s).split())
def cite(pmid, kind, quotes):
    page, r = REC[pmid]
    ab = norm(r.get("abstractText") or ""); ti = norm(r.get("title") or "")
    shown = []
    for q in quotes:
        if q.startswith("T:"):
            assert norm(q[2:]) in ti, (pmid, q); shown.append(f'title "{norm(q[2:])}"')
        else:
            assert norm(q) in ab, (pmid, q); shown.append(f'"{norm(q)}"')
    au = [a.strip() for a in r["authorString"].rstrip(".").split(",")]
    sur = [" ".join(a.split()[:-1]) for a in au]
    who = sur[0] if len(sur) == 1 else f"{sur[0]} and {sur[1]}" if len(sur) == 2 else f"{sur[0]} et al."
    j = r["journalInfo"]; pmc = f", {r['pmcid']}" if r.get("pmcid") else ""
    where = f"{j['journal'].get('isoabbreviation')} {j.get('volume')}({j.get('issue')}):{r.get('pageInfo')}"
    return f"{who} {j.get('yearOfPublication')}, {where} (PMID {pmid}{pmc}), {kind}, abstract read in saved page {page}: " + " and ".join(shown)
out = ["# P5 curation, batch 10 (round 6, 8 Dec 2026, on Fable): rows read out of the literature sweep for medications that had no candidate edge. Written by add_rows_round6.py from curation_batch10_spec.txt; same format as curation_batch1.txt. Every row rests on abstracts only."]
n = 0
for line in (HERE / "curation_batch10_spec.txt").read_text().split("\n"):
    if not line.strip() or line.startswith("#"): continue
    drug, gene, role, papers, note = [p.strip() for p in line.split(" | ")]
    assert role in ("main", "contributing", "minor"), line
    cites = []
    for p in papers.split(" ;; "):
        bits = [b.strip() for b in p.split(" ~ ")]
        cites.append(cite(bits[0], bits[1], bits[2:]))
    kinds = "; ".join(sorted({p.split(" ~ ")[1].strip() for p in papers.split(" ;; ")}))
    out.append(f"{drug} | {gene} | {role} | {kinds}; no fraction of total clearance stated unless quoted in the note | - | " + "; ".join(cites) + (f"; note: {note}" if note and note != "-" else "") + f"; {'one paper, one source' if len(cites) == 1 else str(len(cites)) + ' papers'}; no label sentence names the enzyme (round 6)")
    n += 1
(HERE / "curation_batch10.txt").write_text("\n".join(out) + "\n"); print("rows written", n)
