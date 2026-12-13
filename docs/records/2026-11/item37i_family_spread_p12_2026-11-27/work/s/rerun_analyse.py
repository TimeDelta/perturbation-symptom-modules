import json,glob,math,collections,statistics as st,os,re
P=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/family_rows_proxy.json'))
m=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/item14_chembl/mechanisms.json'))
par={}
for r in m: par[r['molecule_chembl_id']]=r['parent_molecule_chembl_id']
proxy=collections.defaultdict(set)
for d,ch,t,*_ in P['rows']: proxy[t].add(d.lower())
res={}
for f in sorted(glob.glob('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/chembl_act_*.json')):
    F=os.path.basename(f)[11:-5]; d=json.load(open(f))
    g=collections.defaultdict(lambda:collections.defaultdict(list)); names={}; tn={}
    nrec=0
    for a in d['records']:
        if a['standard_units']!='nM' or a['standard_value'] in (None,'') : continue
        v=float(a['standard_value'])
        if v<=0: continue
        if a.get('data_validity_comment'): continue
        if re.search(r'mutant|mutation|chimer',a['assay_description'] or '',re.I): continue
        nrec+=1
        p=par.get(a['molecule_chembl_id'],a.get('parent_molecule_chembl_id') or a['molecule_chembl_id'])
        names[p]=a['molecule_pref_name'] or names.get(p,p); tn[a['target_chembl_id']]=a['target_pref_name']
        g[(p,a['document_chembl_id'],a['standard_type'],a['assay_type'])][a['target_chembl_id']].append((9-math.log10(v),a['standard_relation'],a['assay_chembl_id'],a['document_year'],a['document_journal'],a['src_id']))
    groups=[]
    for (p,doc,ty,at),mem in g.items():
        ex={t:round(st.median([x[0] for x in xs if x[1]=='=']),2) for t,xs in mem.items() if any(x[1]=='=' for x in xs)}
        ce={t:(xs[0][1],round(xs[0][0],2)) for t,xs in mem.items() if t not in ex}
        if len(ex)+len(ce)<2 or not ex: continue
        vals=list(ex.values()); lo=min(vals); hi=max(vals); bound=False
        for t,(rel,v) in ce.items():
            if rel in ('>','>=') and v<lo: lo=v; bound=True   # IC50 > x: p < v, spread at least hi - v
            elif rel in ('<','<=') and v>hi: hi=v; bound=True
        if len(ex)<2 and not bound: continue
        any1=next(iter(mem.values()))[0]
        groups.append(dict(drug=names[p],parent=p,doc=doc,year=any1[3],journal=any1[4],src=any1[5],type=ty,assay_type=at,exact={tn[t]+' ['+t+']':v for t,v in ex.items()},censored={tn[t]+' ['+t+']':rel+' p'+str(v) for t,(rel,v) in ce.items()},assays=sorted({x[2] for xs in mem.values() for x in xs}),n_members=len(ex)+len(ce),spread=round(hi-lo,2),lower_bound=bound,proxy=names[p].lower() in proxy[F] if names[p] else False))
    res[F]=dict(name=d['name'],members=d['members'],complexes=d['complexes'],n_drugs_queried=len({par.get(x,x) for x in d['drugs']}),n_records=len(d['records']),n_usable=nrec,groups=groups)
json.dump(res,open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/s/chembl_spread_rerun.json','w'),indent=1)
for F,r in res.items():
    gs=r['groups']; bd=collections.defaultdict(list)
    for x in gs: bd[x['drug']].append(x['spread'])
    per=[st.median(v) for v in bd.values()]
    print(F,r['name'],'| member targets',len(r['members']),'+',len(r['complexes']),'complexes | drugs queried',r['n_drugs_queried'],'| records',r['n_records'],'| one-doc groups',len(gs),'| drugs with a group',len(bd),'| median of per-drug median spread',round(st.median(per),2) if per else None,'| range',(round(min(per),2),round(max(per),2)) if per else None)
