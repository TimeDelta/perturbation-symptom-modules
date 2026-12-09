"""Compact view of unsourced-sweep sections: per paper PMID/year/journal/title and only sentences that carry an enzyme token and a
conclusion word, clipped. Usage: view.py med[,med...] [maxsent]"""
import json, re, sys
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
t = open(D + "unsourced_sweep_digest.txt").read()
TOK = re.compile(r"CYP ?\d[A-Z]\d*|P-?450 ?\d[A-Z]\d*|P-?450 ?II?I?[A-E]\d*|UGT ?\d[AB]\d+|CES-?\d|carboxylesterase|cholinesterase|AKR\d[A-Z]\d+|carbonyl reductase|aldehyde oxidase|MAO-?[AB]|\b[1-3][A-E]\d{1,2}\b", re.I)
CON = re.compile(r"major|main|primar|predomin|responsible|catalyz|catalys|mediat|contribut|exclusive|principal|involve|formed by|metabolized by|metabolised by|highest|inhibit", re.I)
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 3
for med in sys.argv[1].split(","):
    ms = re.findall(rf"^### {re.escape(med)} \|.*read True.*saved (\S+)", t, flags=re.M)
    if not ms: print("##", med, "NOT READ"); continue
    d = json.load(open(D + "pages/" + ms[-1]))
    print("##", med, "hits", d.get("hitCount"), ms[-1])
    for r in d.get("resultList", {}).get("result", []):
        j = r.get("journalInfo", {}); ty = r.get("pubTypeList", {}).get("pubType") or []
        print(" ", r.get("pmid"), j.get("yearOfPublication"), (j.get("journal", {}).get("isoabbreviation") or "")[:20], "REV" if any("eview" in x for x in ty) else "", "|", (r.get("title") or "")[:100])
        ab = re.sub(r"<[^>]+>", "", r.get("abstractText") or ""); n = 0
        for s in re.split(r"(?<=[.!?])\s+", ab):
            if TOK.search(s) and CON.search(s) and n < mx: print("     -", s.strip()[:300]); n += 1
