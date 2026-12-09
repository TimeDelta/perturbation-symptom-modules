import csv, re, json, glob, collections as C
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
use=C.defaultdict(list)
for r in rows:
    txt=r['curation_note']+" "+r['fraction_or_size']
    for p in re.findall(r"PMIDs? ((?:\d{7,8}(?:, | and )?)+)",txt):
        for q in re.findall(r"\d{7,8}",p): use[q].append(r['drug']+"/"+(r['enzyme_gene'] or '-'))
ch=C.defaultdict(list)
for r in rows:
    for q in re.findall(r"\d{7,8}",r['chembl_literature_refs']): ch[q].append(r['drug']+"/"+r['enzyme_gene'])
REC={}
for f in glob.glob(R+"pages/*.txt"):
    try: d=json.load(open(f))
    except Exception: continue
    if isinstance(d,dict):
        for x in d.get("resultList",{}).get("result",[]):
            if x.get("pmid"): REC.setdefault(x["pmid"],(f.split("/")[-1],x))
print("pmids in notes",len(use),"saved",sum(p in REC for p in use),"not saved",[p for p in use if p not in REC])
print("chembl-ref pmids",len(ch),"overlap",len(set(ch)&set(use)))
json.dump({"use":use,"ch":ch},open("lit_use.json","w"))
lic=C.Counter(); 
for p in use:
    if p in REC: x=REC[p][1]; lic[(x.get('license'),x.get('isOpenAccess'),bool(x.get('pmcid')))]+=1
print(lic)
print(C.Counter(tuple(REC[p][1].get('pubTypeList',{}).get('pubType',[]))[:2] for p in use if p in REC).most_common(8))
