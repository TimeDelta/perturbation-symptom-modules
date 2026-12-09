"""Round 9 (Opus 5.5, waiver): masked sentence view of one saved Europe PMC abstract. Prints sentence indices and the
sentences matching a regex, clipped to 200 characters, with the medication name masked as [M], so the transcript holds
only what is needed to check an enzyme claim. Usage: msent.py PMID regex mask_regex [max]"""
import glob, json, re, sys
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/pages/"
pmid, pat, mask = sys.argv[1], sys.argv[2], sys.argv[3]
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 3
for f in sorted(glob.glob(D + "*.txt")):
    try: d = json.load(open(f))
    except Exception: continue
    if not isinstance(d, dict): continue
    for r in d.get("resultList", {}).get("result", []):
        if r.get("pmid") == pmid:
            ab = " ".join(re.sub(r"<[^>]+>", " ", r.get("abstractText") or "").split())
            ss = re.split(r"(?<=[.!?])\s+", ab); n = 0
            print(pmid, r.get("pubYear"), "n_sent", len(ss), "| page", f.split("/")[-1])
            for i, s in enumerate(ss):
                if re.search(pat, s, re.I) and n < mx:
                    print(f"  [{i}]", re.sub(mask, "[M]", s, flags=re.I)[:200]); n += 1
            sys.exit()
print(pmid, "not found")
