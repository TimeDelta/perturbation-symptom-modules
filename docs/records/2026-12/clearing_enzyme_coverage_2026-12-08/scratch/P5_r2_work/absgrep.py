"""print sentences of a saved Europe PMC abstract (by PMID) matching a regex. usage: absgrep.py PMID regex [max]"""
import json, re, sys, glob
from pathlib import Path
R = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08")
pm, rx = sys.argv[1], re.compile(sys.argv[2], re.I); mx = int(sys.argv[3]) if len(sys.argv) > 3 else 4
for p in glob.glob(str(R / "pages/*.txt")):
    try: d = json.loads(Path(p).read_text())
    except Exception: continue
    if not isinstance(d, dict): continue
    for r in d.get("resultList", {}).get("result", []):
        if r.get("pmid") == pm:
            j = r.get("journalInfo", {})
            print(f"PMID {pm} [{Path(p).name}] {r.get('authorString','')[:60]} | {r.get('title','')[:140]} | {j.get('journal',{}).get('isoabbreviation')} {j.get('yearOfPublication')};{j.get('volume')}({j.get('issue')}):{r.get('pageInfo')} | doi {r.get('doi')} | pmc {r.get('pmcid')}")
            ab = re.sub(r"<[^>]+>", " ", r.get("abstractText") or ""); n = 0
            for s in re.split(r"(?<=[.!?])\s+", ab):
                if rx.search(s) and n < mx: print("   - " + s.strip()[:330]); n += 1
            sys.exit()
print("PMID", pm, "not in saved pages")
