import json,csv,collections,re
T=collections.defaultdict(lambda:{'acc':[]})
for l in open('data/raw/chembl_37/chembl_uniprot_mapping.txt'):
    if l.startswith('#'): continue
    a,t,n,ty=l.rstrip('\n').split('\t'); T[t]['acc'].append(a); T[t]['name']=n; T[t]['type']=ty
m=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/item14_chembl/mechanisms.json'))
# name/cid -> chembl from GtoPdb mapping
f=open('data/raw/gtopdb_2026/ligand_id_mapping.csv'); next(f)
cid2ch=collections.defaultdict(set); name2ch=collections.defaultdict(set)
for r in csv.DictReader(f):
    ch=r.get('ChEMBl ID') or r.get('ChEMBL ID') or ''
    if not ch: continue
    for c in re.split(r'[|;, ]+',r.get('PubChem CID','')):
        if c: cid2ch[c].add(ch)
    name2ch[r['Name'].lower()].add(ch)
for r in csv.DictReader(open('configs/chembl_parent_corrections.csv')):
    cid2ch[r['pubchem_cid']].add(r['correct_parent_chembl_id'])
    for x in r['cache_chembl_ids'].split(';'):
        if x: cid2ch[r['pubchem_cid']].add(x)
mech_mols=collections.defaultdict(list)
for r in m:
    for k in ('molecule_chembl_id','parent_molecule_chembl_id'):
        mech_mols[r[k]].append(r)
rows=[x for x in csv.DictReader(open('configs/centrally_acting_drugs.csv')) if x['already_admitted']=='True' or x['verdict']=='admitted']
print('proxy drugs',len(rows))
MULTI={'PROTEIN FAMILY','PROTEIN COMPLEX GROUP','PROTEIN COMPLEX','SELECTIVITY GROUP'}
fam=collections.defaultdict(set); mapped=0; nomap=[]; anyfam=set(); allfam=set(); nomech=[]
out=[]
for x in rows:
    cid=str(int(x['perturbation_id'][4:])) if x['perturbation_id'].startswith('CID1') else None
    chs=set()
    if cid: chs|=cid2ch.get(cid,set())
    chs|=name2ch.get(x['drug'].lower(),set())
    if not chs: nomap.append(x['drug']); continue
    mapped+=1
    mr={r['mec_id']:r for c in chs for r in mech_mols.get(c,[])}
    if not mr: nomech.append(x['drug']); continue
    types=[T[r['target_chembl_id']]['type'] if r['target_chembl_id'] in T else 'NA' for r in mr.values()]
    for r in mr.values():
        t=r['target_chembl_id']
        if t in T and T[t]['type'] in MULTI:
            fam[t].add(x['drug']); out.append((x['drug'],sorted(chs)[0],t,T[t]['name'],T[t]['type'],r['action_type'],r['mec_id']))
    if any(t in MULTI for t in types): anyfam.add(x['drug'])
    if all(t in MULTI for t in types): allfam.add(x['drug'])
print('mapped',mapped,'unmapped',len(nomap),nomap[:60]); print('no mechanism row',len(nomech),nomech[:40])
print('drugs with any multi-member row',len(anyfam),'all rows multi-member',len(allfam))
bytype=collections.Counter()
for t,ds in sorted(fam.items(),key=lambda kv:-len(kv[1])):
    print(t,T[t]['type'],'|',T[t]['name'],'| members',len(T[t]['acc']),'| drugs',len(ds),'|',', '.join(sorted(ds))[:150])
json.dump({'fam':{t:sorted(d) for t,d in fam.items()},'T':{t:T[t] for t in fam},'rows':out},open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/s/rerun/family_rows_proxy.json','w'),indent=1)
