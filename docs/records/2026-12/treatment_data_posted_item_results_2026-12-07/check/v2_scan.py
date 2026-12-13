"""Independent re-scan of G1's cache with a different, wider rule. No request."""
import json, re, sys, collections, pickle
from pathlib import Path
D=Path(sys.argv[1]); C=D/"ctgov"/"outcomes_cache"
sys.path.insert(0,str(D)); import g1_scan as g
FOUND=set("NCT02942004 NCT02942017 NCT02614547 NCT03672175 NCT02978326 NCT03000530 NCT00296517 NCT00330616 NCT00406848 NCT00536471 NCT01138007 NCT01370499 NCT01185340 NCT01155661 NCT01173601 NCT01187407 NCT01299272 NCT04829318 NCT00616655 NCT00931723 NCT00840034 NCT02191397 NCT00824291 NCT00420641 NCT01833897 NCT00775203 NCT00105989 NCT00985504 NCT00384033 NCT02094898 NCT01507181 NCT03395314 NCT02106325 NCT00789854 NCT01256177 NCT00388973 NCT01118780 NCT03256162 NCT00672490 NCT01667926 NCT00844194".split())
seen={}
for p in sorted(C.glob("*.json")):
    d=json.loads(p.read_text())
    for s in d["studies"]:
        seen.setdefault(s["protocolSection"]["identificationModule"]["nctId"],(s,set()))[1].add(d["drug"])
out=[]
for nct,(s,cs) in seen.items():
    oms=s.get("resultsSection",{}).get("outcomeMeasuresModule",{}).get("outcomeMeasures",[])
    # A: any outcome, scale in title or description or unit, >=3 item names among labels (class+category)
    for i,o in enumerate(oms):
        txt=" ".join([o.get("title",""),o.get("description","") or "",o.get("unitOfMeasure","") or ""])
        labels=[c.get("title","") or "" for c in o.get("classes",[])]+[k.get("title","") or "" for c in o.get("classes",[]) for k in c.get("categories",[])]
        for sc,pat in g.SCALE.items():
            if not re.search(pat,txt,re.I): continue
            hits={n for n,rx in g.ITEMS[sc].items() if any(re.search(rx,l,re.I) for l in labels)}
            numbered=sum(bool(re.search(r"\b(item|question|q)\s*#?\d+|\b[PNG]\d{1,2}\b",l,re.I)) for l in labels)
            if len(hits)>=3 or numbered>=3:
                out.append(("A",nct,sc,i,len(hits),numbered,len(labels),o.get("title","")[:110],";".join(sorted(cs))[:40]))
    # B: per study, per scale, outcome titles naming distinct items (one registered outcome per item)
    for sc,pat in g.SCALE.items():
        t=[o.get("title","") for o in oms if re.search(pat,o.get("title","")+" "+(o.get("description","") or ""),re.I)]
        hits={n for n,rx in g.ITEMS[sc].items() if any(re.search(rx,x,re.I) for x in t)}
        nums={m.group(2) for x in t for m in [re.search(r"\b(item|question|no\.?)\s*#?(\d+)\b(?!-)",x,re.I)] if m}
        if len(hits)>=4 or len(nums)>=3:
            out.append(("B",nct,sc,-1,len(hits),len(nums),len(t),"; ".join(sorted(hits))[:110],";".join(sorted(cs))[:40]))
    # C: any outcome with 'item' word in title and scale in title/desc
    for i,o in enumerate(oms):
        t=o.get("title","")
        if re.search(r"\bitems?\b",re.sub(r"\d+[- ]items?","",t),re.I):
            for sc,pat in g.SCALE.items():
                if re.search(pat,t+" "+(o.get("description","") or ""),re.I):
                    out.append(("C",nct,sc,i,0,0,len(o.get("classes",[])),t[:110],";".join(sorted(cs))[:40]))
new=[r for r in out if r[1] not in FOUND]
print(len(out),"hits;",len({r[1] for r in out}),"trials;",len({r[1] for r in new}),"trials not in G1's 41")
for r in sorted(new,key=lambda r:(r[0],r[2],r[1],r[3])): print(*r,sep=" | ")
print("G1 trials not re-found:",FOUND-{r[1] for r in out})
