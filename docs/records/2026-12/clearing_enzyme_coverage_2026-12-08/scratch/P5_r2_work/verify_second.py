"""Round 3: print each second-source line with, for every PMID it cites, the record as saved from Europe PMC
(title, journal, year, volume, pages) and the abstract sentences naming an enzyme. Args: start end (line numbers among data lines)."""
import json, re, sys, glob
from pathlib import Path
R = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08")
F = sys.argv[3] if len(sys.argv) > 3 else "second_sources_round2.txt"
recs = {}
for p in glob.glob(str(R / "pages/*.txt")):
    try: d = json.loads(Path(p).read_text())
    except Exception: continue
    if not isinstance(d, dict): continue
    for r in d.get("resultList", {}).get("result", []):
        if r.get("pmid"): recs.setdefault(r["pmid"], (r, Path(p).name))
lines = [l.rstrip("\n") for l in (R / F).open() if l.strip() and not l.startswith("#")]
a, b = int(sys.argv[1]), int(sys.argv[2])
tok = re.compile(r"CYP ?\d[A-Z]\d+|UGT ?\d[AB]\d+|P-?450 ?\d[A-Z]\d+|esterase|oxidase|reductase|decarboxylase|glucuronid", re.I)
for i, l in enumerate(lines[a:b], a):
    print(f"[{i}] {l[:520]}")
    for pm in dict.fromkeys(re.findall(r"PMID (\d+)", l)):
        if pm not in recs: print(f"   PMID {pm}: NOT IN SAVED PAGES"); continue
        r, page = recs[pm]; j = r.get("journalInfo", {})
        print(f"   PMID {pm} [{page}] {r.get('authorString','')[:50]} | {r.get('title','')[:150]} | {j.get('journal',{}).get('isoabbreviation')} {j.get('yearOfPublication')};{j.get('volume')}({j.get('issue')}):{r.get('pageInfo')}")
        ab = re.sub(r"<[^>]+>", " ", r.get("abstractText") or ""); n = 0
        for s in re.split(r"(?<=[.!?])\s+", ab):
            if tok.search(s) and n < 3: print("        - " + s.strip()[:230]); n += 1
