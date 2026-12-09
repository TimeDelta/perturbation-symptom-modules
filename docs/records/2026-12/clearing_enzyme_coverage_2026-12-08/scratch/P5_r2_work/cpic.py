import csv, json, collections as C
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
names={r['drug'] for r in rows}|{'vortioxetine','selegiline','valproic acid'}
P=json.load(open(R+"pages/91d430837db351bc.txt"))
G={'CYP2D6','CYP2C19','CYP2C9','NAT2'}
on=[p for p in P if p['drugname'].lower() in names and p['genesymbol'] in G]
print("pairs 4 genes on study meds",len(on),C.Counter(p['genesymbol'] for p in on))
keys={(r['drug'],r['enzyme_gene']):r for r in rows}
alias={'vortioxetine':'Lu','selegiline':'deprenyl','valproic acid':'valproate'}
miss=[];lev=C.Counter()
for p in on:
    d=alias.get(p['drugname'].lower(),p['drugname'].lower()); r=keys.get((d,p['genesymbol']))
    if r is None or r['gives_a_candidate_edge']!='True': miss.append((d,p['genesymbol'],p['cpiclevel']))
    else: lev[p['cpiclevel']]+=1
print("with a row edge",sum(lev.values()),dict(lev)); print("no row",len(miss),miss)
oth=[(p['drugname'],p['genesymbol'],p['cpiclevel']) for p in P if p['drugname'].lower() in names and p['genesymbol'] not in G]
print("other genes",C.Counter(g for _,g,_ in oth))
