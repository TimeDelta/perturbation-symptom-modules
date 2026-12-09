import csv, re, json, glob, collections as C, html
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
u=json.load(open("lit_use.json")); use=u["use"]; ch=u["ch"]
REC={}
for f in glob.glob(R+"pages/*.txt"):
    try: d=json.load(open(f))
    except Exception: continue
    if isinstance(d,dict):
        for x in d.get("resultList",{}).get("result",[]):
            if x.get("pmid"): REC.setdefault(x["pmid"],(f.split("/")[-1],x))
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
cpicp=set()
for r in rows: cpicp|=set(re.findall(r"\d{7,8}",r['cpic_pmids']))
read=[p for p in use if p in REC]; notread=[p for p in use if p not in REC]
def clean(s): return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",html.unescape(s or "")))).strip()
L=[]
for p in read:
    f,x=REC[p]; j=x.get("journalInfo",{}); au=x.get("authorString","").rstrip(".").split(", ")
    who=au[0].rsplit(" ",1)[0]+(" et al." if len(au)>2 else (" and "+au[1].rsplit(" ",1)[0] if len(au)==2 else ""))
    types=x.get("pubTypeList",{}).get("pubType",[])
    kind="review" if "Review" in types else "primary"
    lic=x.get("license") or "none in the record"
    L.append((who,j.get("yearOfPublication"),p,j.get("journal",{}).get("isoabbreviation"),j.get("volume"),j.get("issue"),x.get("pageInfo"),x.get("doi"),x.get("pmcid") or "",kind,lic,f,sorted(set(use[p])),clean(x.get("title"))))
L.sort(key=lambda t:(t[0].lower(),t[1]))
w=csv.writer(open(R+"literature_read.tsv","w"),delimiter="\t")
w.writerow("first_author year pmid journal volume issue pages doi pmcid kind europe_pmc_licence_field saved_page rows_used_on title".split())
for t in L: w.writerow(list(t[:12])+["; ".join(t[12]),t[13]])
out=["| Paper | Kind | Rows it is used on | Saved record |","|---|---|---|---|"]
for t in L:
    out.append(f"| {t[0]} {t[1]}, {t[3]} {t[4]}({t[5]}):{t[6]}, PMID {t[2]}{', '+t[8] if t[8] else ''} | {t[9]} | {', '.join(x.replace('/',' ') for x in t[12])} | `{t[11]}` |")
open("sec7_table.md","w").write("\n".join(out)+"\n")
print(len(L),C.Counter(t[9] for t in L),C.Counter(t[10] for t in L),"pmc",sum(bool(t[8]) for t in L))
nr=[(p,"CPIC" if p in cpicp else "", "ChEMBL" if p in ch else "",sorted(set(use[p]))[:3]) for p in notread]
print(nr)
json.dump(nr,open("notread.json","w"))
print([t[2] for t in L if t[1] and int(t[1])>=2025])
