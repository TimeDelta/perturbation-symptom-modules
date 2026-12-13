"""List the papers of digest sections (PMID, year, journal, review flag, title) without printing abstract text.
Usage: list_sec.py digestfile med[,med...]"""
import json, re, sys
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
t = open(D + sys.argv[1]).read()
for med in sys.argv[2].split(","):
    m = re.search(rf"^### {re.escape(med)} \|.*saved (\S+)", t, flags=re.M)
    if not m or m.group(1) == "None": print("##", med, "no saved page"); continue
    d = json.load(open(D + "pages/" + m.group(1)))
    print("##", med, "hits", d.get("hitCount"), m.group(1))
    for r in d.get("resultList", {}).get("result", []):
        j = r.get("journalInfo", {}); ty = r.get("pubTypeList", {}).get("pubType") or []
        print("  ", r.get("pmid"), j.get("yearOfPublication"), (j.get("journal", {}).get("isoabbreviation") or "")[:22], "REV" if "Review" in ty else "", "|", (r.get("title") or "")[:115])
