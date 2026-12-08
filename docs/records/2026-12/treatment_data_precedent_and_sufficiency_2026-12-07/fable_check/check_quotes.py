import json, re, sys
arts = {}
for f in sys.argv[2:]:
    j = json.load(open(f))
    if isinstance(j, list): j = json.loads(j[0]["text"])
    for a in j["articles"]: arts[a["identifiers"]["pmid"]] = a
def norm(s): return re.sub(r"\s+", " ", s.replace("·", ".").replace(" "," ").replace(" "," ").replace("−","-").replace("–","-").replace("\\*","*")).strip().lower()
print(len(arts), "records")
for pm, a in arts.items():
    print(pm, "|", a.get("journal", {}).get("title") if isinstance(a.get("journal"), dict) else a.get("journal"), "|", a.get("publication_date") or a.get("pub_date"), "|", a["identifiers"].get("doi"), "|", a.get("publication_types"), "|", a["title"][:70])
report = open(sys.argv[1]).read().split("## 2. Precedent")[1].split("## 3. What a known")[0]
for line in report.splitlines():
    pmids = re.findall(r"PMID (\d+)", line)
    if not pmids or not line.startswith("|"): continue
    text = " ".join(norm((arts[p].get("abstract") or "") + " " + arts[p]["title"]) for p in pmids if p in arts)
    for q in re.findall(r'"([^"]+)"', line):
        parts = [norm(x) for x in q.split("[...]")]
        ok = all(p in text for p in parts if p)
        print(("OK  " if ok else "MISS"), pmids, "|", q[:110])
    # DOI check
    for d in re.findall(r"\[(10\.[^\]]+)\]", line):
        got = [arts[p]["identifiers"].get("doi") for p in pmids if p in arts]
        print(("OK  " if d.lower() in [g.lower() for g in got if g] else "DOI?"), d, got)
