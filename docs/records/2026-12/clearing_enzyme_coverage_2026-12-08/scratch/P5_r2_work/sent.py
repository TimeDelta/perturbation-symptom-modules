"""Print the sentences of one saved abstract that match a regex (clipped). Usage: sent.py PMID regex [max]"""
import glob, json, re, sys
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/pages/"
for f in sorted(glob.glob(D + "*.txt")):
    try: d = json.load(open(f))
    except Exception: continue
    if not isinstance(d, dict): continue
    for r in d.get("resultList", {}).get("result", []):
        if r.get("pmid") == sys.argv[1]:
            ab = " ".join(re.sub(r"<[^>]+>", " ", r.get("abstractText") or "").split()); n = 0
            print(r.get("authorString", "")[:60], "|", (r.get("title") or "")[:90])
            for s in re.split(r"(?<=[.!?])\s+", ab):
                if re.search(sys.argv[2], s, re.I) and n < int(sys.argv[3] if len(sys.argv) > 3 else 3): print("  -", s[:330]); n += 1
            sys.exit()
print("not found")
