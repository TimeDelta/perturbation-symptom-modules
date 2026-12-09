"""Find PMIDs in the saved Europe PMC responses; print fields and, per regex, the count of matching abstract sentences
(and optionally up to N matched sentences, truncated). Usage: pm.py PMID[,PMID] [regex] [nsent]"""
import json, re, sys, glob
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/pages/"
want = sys.argv[1].split(","); rx = re.compile(sys.argv[2], re.I) if len(sys.argv) > 2 else None; n = int(sys.argv[3]) if len(sys.argv) > 3 else 0
found = {}
for f in glob.glob(D + "*.txt"):
    try: d = json.load(open(f))
    except Exception: continue
    if not isinstance(d, dict): continue
    for r in d.get("resultList", {}).get("result", []):
        if r.get("pmid") in want and r["pmid"] not in found: found[r["pmid"]] = (f.split("/")[-1], r)
for p in want:
    if p not in found: print(p, "NOT IN SAVED PAGES"); continue
    f, r = found[p]; j = r.get("journalInfo", {})
    print(f"{p} | {f} | {r.get('authorString','')[:80]} | {r.get('title','')[:140]} | {j.get('journal',{}).get('isoabbreviation')} {j.get('yearOfPublication')};{j.get('volume')}({j.get('issue')}):{r.get('pageInfo')} | DOI {r.get('doi')} | PMCID {r.get('pmcid')} | types {r.get('pubTypeList',{}).get('pubType')}")
    if rx:
        ab = re.sub(r"<[^>]+>", " ", r.get("abstractText") or "")
        ss = [s for s in re.split(r"(?<=[.!?])\s+", ab) if rx.search(s)]
        print("   matches:", len(ss))
        for s in ss[:n]: print("   -", s.strip()[:330])
