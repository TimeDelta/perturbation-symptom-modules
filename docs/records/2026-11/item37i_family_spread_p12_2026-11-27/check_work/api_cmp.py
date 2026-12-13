import json,csv,io,collections,re,html,glob,os
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/'
I=list(csv.DictReader(io.StringIO(open('data/raw/gtopdb_2026/interactions.csv').read().split('\n',1)[1])))
tid2={}
for r in I:
  if r['Target Species']=='Human': tid2[r['Target ID']]=(r['Target Gene Symbol'],r['Target UniProt ID'])
M=json.load(open(D+'check_work/gt_mine.json'))
want=collections.defaultdict(list)   # lid -> (family, unit, vals)
for t,rows in M.items():
    for a in rows: want[a['lid']].append((t,a['unit'],a['vals'],a['common']))
def rng(s):
    s=s.replace('&ndash;','-').replace('–','-')
    p=[float(x) for x in re.split(r'\s+-\s+',s.strip())]
    return (sum(p)/len(p), len(p)>1)
tot=0;bad=0
for f in sorted(glob.glob(D+'check_pages/gtopdb_api_ligand_*_interactions.json')):
    lid=f.split('_ligand_')[1].split('_')[0]
    d=json.load(open(f))
    api=collections.defaultdict(list)
    for x in d:
        if x['targetSpecies']!='Human' or not x['affinity']: continue
        g=tid2.get(str(x['targetId']),('?','?'))[0]
        if '|' in tid2.get(str(x['targetId']),('',''))[1]: continue
        try: v,mid=rng(x['affinity'])
        except Exception as e: print('PARSE',lid,x['affinity']); continue
        api[(x['affinityParameter'],g)].append((v,mid,x['affinity'],{str(r['pmid']) for r in x['refs'] if r.get('pmid')},x['originalAffinityRelation']))
    for t,unit,vals,common in want.get(lid,[]):
        for g,v in vals.items():
            tot+=1
            a=api.get((unit,g))
            if not a: bad+=1; print('NO API ROW',lid,t,unit,g,v); continue
            import statistics as st
            av=st.median([z[0] for z in a])
            # API rounds to 1 dp
            if abs(av-v)>0.051: bad+=1; print('VALUE DIFF',lid,d[0]['ligandName'],t,unit,g,'download',round(v,2),'api',[z[2] for z in a])
        pm=[set().union(*[z[3] for z in api.get((unit,g),[])]) for g in vals]
        c=sorted(set.intersection(*pm)) if pm else []
        if c!=common: print('COMMON-PMID DIFF',lid,d[0]['ligandName'],t,unit,'download',common,'api',c)
print('member values compared',tot,'not matching',bad)
