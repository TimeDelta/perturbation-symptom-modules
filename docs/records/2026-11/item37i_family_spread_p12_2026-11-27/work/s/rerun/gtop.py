import json,csv,collections,re,statistics as st
P=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/s/rerun/family_rows_proxy.json'))
m=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/item14_chembl/mechanisms.json'))
f=open('data/raw/gtopdb_2026/ligand_id_mapping.csv'); next(f)
lig2ch={}
for r in csv.DictReader(f):
    if r['ChEMBl ID']: lig2ch[r['Ligand id']]=r['ChEMBl ID']
f=open('data/raw/gtopdb_2026/interactions.csv'); next(f)
I=list(csv.DictReader(f))
famdrugs=collections.defaultdict(set)
for r in m:
    if r['target_chembl_id'] in P['T']:
        famdrugs[r['target_chembl_id']]|={r['molecule_chembl_id'],r['parent_molecule_chembl_id']}
proxy_ch=collections.defaultdict(set)
for d,ch,t,*_ in P['rows']: proxy_ch[t].add(d.lower())
res={}
for t,info in P['T'].items():
    acc=set(info['acc'])
    by=collections.defaultdict(lambda:collections.defaultdict(list))
    for r in I:
        if r['Target Species']!='Human': continue
        ups=set(r['Target UniProt ID'].split('|'))
        hit=ups&acc
        if not hit: continue
        if not r['Affinity Median']:
            if r['Affinity High'] and r['Affinity Low']: r=dict(r); r['Affinity Median']=(float(r['Affinity High'])+float(r['Affinity Low']))/2; r['Original Affinity Relation']='range'
            else: continue
        if '|' in r['Target UniProt ID']: continue  # heteromer-defined target; handled apart
        by[(r['Ligand ID'],r['Ligand'],r['Affinity Units'])][r['Target Gene Symbol']].append((float(r['Affinity Median']),r['PubMed ID'],r['Original Affinity Relation'],r['Action']))
    rows=[]
    for (lid,name,unit),mem in by.items():
        if len(mem)<2: continue
        vals={g:round(st.median([v[0] for v in vs]),2) for g,vs in mem.items()}
        cens=any(v[2] not in ('=','','range') for vs in mem.values() for v in vs); rng=any(v[2]=='range' for vs in mem.values() for v in vs)
        pm=[set(p for v in vs for p in v[1].split('|') if p) for vs in mem.values()]
        common=set.intersection(*pm) if all(pm) else set()
        ch=lig2ch.get(lid,'')
        rows.append(dict(ligand=name,ligand_id=lid,chembl=ch,unit=unit,n_members=len(vals),values=vals,range=round(max(vals.values())-min(vals.values()),2),sd=round(st.pstdev(vals.values()),2),one_pmid=sorted(common),censored=cens,midrange=rng,has_family_row=ch in famdrugs[t],proxy_drug=name.lower() in proxy_ch[t]))
    res[t]=rows
json.dump(res,open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/s/rerun/gtopdb_spread.json','w'),indent=1)
def summ(x):
    if not x: return 'n=0'
    r=[a['range'] for a in x]; return f"n={len(r)} median range {st.median(r):.2f} IQR {st.quantiles(r,n=4)[0] if len(r)>1 else r[0]:.2f}-{st.quantiles(r,n=4)[2] if len(r)>1 else r[0]:.2f} max {max(r):.2f}"
for t,rows in sorted(res.items(),key=lambda kv:-len(P['fam'][kv[0]])):
    info=P['T'][t]
    print('##',t,info['name'],info['type'],'members',len(info['acc']),'proxy drugs',len(P['fam'][t]))
    print('   all ligands:',summ(rows)); print('   family-row drugs:',summ([a for a in rows if a['has_family_row']])); print('   one-PMID:',summ([a for a in rows if a['one_pmid']]))
    for a in rows:
        if a['has_family_row'] or a['proxy_drug']:
            print('    ',a['ligand'],a['unit'],a['values'],'range',a['range'],'PMID-common',a['one_pmid'],'CENSORED' if a['censored'] else '','MIDRANGE(multi-paper)' if a['midrange'] else '','proxy' if a['proxy_drug'] else '')
