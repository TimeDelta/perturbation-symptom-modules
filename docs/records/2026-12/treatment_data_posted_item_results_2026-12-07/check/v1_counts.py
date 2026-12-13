import json, sys, csv, collections
from pathlib import Path
D=Path(sys.argv[1]); C=D/"ctgov"/"outcomes_cache"
recs=0; ncts=set(); withres=set(); empty=[]; keys=None; times=[]; nreq=0
for p in sorted(C.glob("*.json")):
    d=json.loads(p.read_text())
    if keys is None: keys=list(d.keys()); print(keys); print({k:(d[k] if k!='studies' else '...') for k in d})
    recs+=len(d["studies"])
    if not d["studies"]: empty.append(d.get("drug"))
    for s in d["studies"]:
        n=s["protocolSection"]["identificationModule"]["nctId"]; ncts.add(n)
        if s.get("resultsSection"): withres.add(n)
print("files",len(list(C.glob('*.json'))),"records",recs,"distinct",len(ncts),"with resultsSection",len(withres),"empty",len(empty),empty)
for name in ("item_values.csv","item_analyses.csv","scan_candidates.csv"):
    r=list(csv.DictReader(open(D/"ctgov"/name))); print(name,len(r),"trials",len({x['nct'] for x in r}))
    if name=="item_values.csv":
        print(collections.Counter(x['tier'] for x in r)); t=collections.defaultdict(set)
        for x in r: t[x['tier']].add(x['nct'])
        print({k:len(v) for k,v in t.items()})
    if name=="item_analyses.csv":
        c=collections.Counter((x['nct'],x['tier']) for x in r); print(c)
        e=collections.Counter(x['nct'] for x in r if x['estimate'] and x['ci_low']); print("with estimate+ci",e, sum(e.values()))
