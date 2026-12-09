import json,re,html,sys
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
j=json.load(open(D+'batch8_check_pages/b8ef95ee16966e0b.txt'))
rec={r['pmid']:r for r in j['resultList']['result']}
print('epmc records',len(rec),'hitCount',j.get('hitCount'))
def norm(s):
    s=html.unescape(re.sub(r'<[^>]+>','',s))
    s=s.replace('’',"'").replace('′',"'")
    return re.sub(r'\s+',' ',s).strip()
def loose(s): return re.sub(r'[^a-z0-9]','',norm(s).lower())
u=json.load(open(D+'batch8_check_work/units.json'))
res={}
for i,x in enumerate(u):
    if not x['pmid'].isdigit() or not x['where'].startswith('PubMed abstract'): continue
    r=rec.get(x['pmid'])
    if not r: print(i,'NO RECORD',x['pmid']); continue
    ab=norm(r.get('abstractText',''))
    parts=[p.strip() for p in x['quotation'].split(' ... ')]
    st=[]
    for p in parts:
        if norm(p) in ab: st.append('exact')
        elif loose(p) in loose(ab): st.append('loose')
        else: st.append('MISSING')
    res[i]=st
    if set(st)!={'exact'}: print(i,x['receptor'],x['pmid'],st,[p[:80] for p,s in zip(parts,st) if s!='exact'])
print('units matched vs Europe PMC abstract:',len(res),'all exact:',sum(set(s)=={'exact'} for s in res.values()))
json.dump(res,open(D+'batch8_check_work/match_epmc.json','w'))
out=[]
for p,r in sorted(rec.items(),key=lambda kv:int(kv[0])):
    out.append(f"{p} | {r.get('authorString','')[:60]} | {r.get('title','')[:140]} | {r.get('journalInfo',{}).get('journal',{}).get('medlineAbbreviation','')} {r.get('pubYear','')};{r.get('journalInfo',{}).get('volume','')}:{r.get('pageInfo','')} | doi {r.get('doi','-')} | pmc {r.get('pmcid','-')} | {r.get('pubTypeList',{}).get('pubType','')}")
open(D+'batch8_check_work/epmc_records.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
