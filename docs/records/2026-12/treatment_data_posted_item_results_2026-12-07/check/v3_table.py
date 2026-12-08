import csv, collections, sys, json, re
from pathlib import Path
D=Path(sys.argv[1]); sys.path.insert(0,str(D)); import g1_scan as g
seen,rows=g.scan()
vals=list(csv.DictReader(open(D/"ctgov/item_values.csv")))
by=collections.defaultdict(list)
for v in vals: by[v['nct']].append(v)
for nct,vs in by.items():
    st=seen[nct]["study"]; ps=st["protocolSection"]; oms=st["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    d=ps.get("designModule",{}).get("designInfo",{})
    print("==",vs[0]['tier'],vs[0]['scale'],nct,ps["identificationModule"].get("briefTitle","")[:90],"|",ps.get("statusModule",{}).get("resultsFirstPostDateStruct",{}).get("date"),"|",d.get("allocation"),d.get("maskingInfo",{}).get("masking"),ps.get("designModule",{}).get("studyType") if ps.get("designModule") else "", "| cached under",sorted(seen[nct]["compounds"]))
    for i in sorted({int(v['outcome_index']) for v in vs}):
        o=oms[i]; sub=[v for v in vs if int(v['outcome_index'])==i]
        den=[(c["groupId"],c["value"]) for dn in o.get("denoms",[])[:1] for c in dn.get("counts",[])]
        gt=[x.get("title") for x in o.get("groups",[])]
        nrows=len({(v['row'],v['category']) for v in sub})
        print("   o%d %s | %s/%s | rows %d vals %d | groups %s | denoms %s | analyses %d | tf %s"%(i,o['title'][:100],o.get('paramType'),o.get('dispersionType'),nrows,len(sub),gt,den,len(o.get('analyses',[])),(o.get('timeFrame') or '')[:80]))
