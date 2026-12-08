import json,sys,csv,hashlib
from pathlib import Path
D=Path(sys.argv[1]); new={}; addrs=[]
for p in (D/"verify_G1/refetch_cache").glob("*.json"):
    d=json.loads(p.read_text()); addrs+=d["addresses"]; print(p.name,d["requested_at"],len(d["studies"]),"studies",len(d["addresses"]),"requests")
    old=json.loads((D/"ctgov/outcomes_cache"/p.name).read_text())
    print("   same NCT set as G1 cache:",{s["protocolSection"]["identificationModule"]["nctId"] for s in d["studies"]}=={s["protocolSection"]["identificationModule"]["nctId"] for s in old["studies"]}, "| identical studies json:", d["studies"]==old["studies"])
    for s in d["studies"]: new[s["protocolSection"]["identificationModule"]["nctId"]]=s
vals=list(csv.DictReader(open(D/"ctgov/item_values.csv")))
ncts=sorted({v['nct'] for v in vals if v['nct'] in new}); print(len(ncts),"census trials re-fetched:",ncts)
ok=bad=0
for v in vals:
    if v['nct'] not in new: continue
    o=new[v['nct']]["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][int(v['outcome_index'])]
    gt={x["id"]:x.get("title","") for x in o.get("groups",[])}
    hit=any((c.get("title") or "")==v['row'] and (k.get("title") or "")==v['category'] and gt.get(m["groupId"])==v['arm'] and (m.get("value") or "")==v['value'] and (m.get("spread") or "")==v['spread'] for c in o.get("classes",[]) for k in c.get("categories",[]) for m in k.get("measurements",[]))
    ok+=hit; bad+=not hit
print("values matched in fresh fetch:",ok,"not matched:",bad)
