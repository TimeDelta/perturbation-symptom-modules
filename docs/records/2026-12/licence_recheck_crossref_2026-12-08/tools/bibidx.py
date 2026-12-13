import re, sys, glob, json
root = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
files = [root + "docs/references.bib"] + sorted(glob.glob(root + "docs/records/2026-12/*.bib"))
entries = []
for f in files:
    txt = open(f, encoding="utf-8").read()
    for m in re.finditer(r'@(\w+)\{([^,]+),(.*?)\n\}', txt, re.S):
        body = m.group(3)
        def fld(name):
            mm = re.search(r'\b' + name + r'\s*=\s*\{(.*?)\},?\s*\n', body + "\n", re.S)
            return mm.group(1).strip() if mm else ""
        entries.append(dict(file=f.replace(root, ""), key=m.group(2).strip(), doi=fld("doi").lower(), pmid=fld("pmid"),
                            year=fld("year"), title=fld("title")[:90], author=fld("author")[:60]))
q = sys.argv[1:]
for e in entries:
    for t in q:
        if t.lower() in (e["key"].lower(), e["pmid"], e["doi"]) or (t.startswith("~") and t[1:].lower() in e["key"].lower()):
            print(json.dumps(e))
