import json,sys,collections,os,csv
sys.path.insert(0,os.path.dirname(__file__))
from chembl_api import get
W=os.path.dirname(__file__)
ds=json.load(open(W+'/drugset.json'))
res=json.load(open(W+'/sider_only_resolved.json'))
names={c:n for c,n,a in ds['sider_only']}
atcs={c:a for c,n,a in ds['sider_only']}
drugs=dict(ds['drugs'])
fix={'nitrous':'NITROUS OXIDE','lithium':'LITHIUM','gamma-aminobutyric':'GAMMA-AMINOBUTYRIC ACID'}
for cid,ms in res.items():
    want=fix.get(names[cid],names[cid].upper())
    hit=[m for m in ms if m[1]==want]
    if hit:
        p=hit[0][2] or hit[0][0]
        drugs.setdefault(p,dict(pid=cid,name=names[cid],atc=';'.join(atcs[cid]),via='SIDER 4.1 name -> ChEMBL pref_name'))
    else: print('unresolved',cid,names[cid])
mech=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/item14_chembl/mechanisms.json'))
byp=collections.defaultdict(list)
for x in mech: byp[x['parent_molecule_chembl_id']].append(x)
tids=sorted({x['target_chembl_id'] for p in drugs for x in byp.get(p,[]) if x['target_chembl_id']})
print(len(drugs),'drugs',len(tids),'targets')
T={}
for i in range(0,len(tids),25):
    r=get('target.json?limit=100&target_chembl_id__in='+','.join(tids[i:i+25]),'targets_batch_%03d'%(i//25))
    for t in r['targets']:
        T[t['target_chembl_id']]=dict(name=t['pref_name'],type=t['target_type'],organism=t['organism'],
            genes=[ (next((s['component_synonym'] for s in c['target_component_synonyms'] if s['syn_type']=='GENE_SYMBOL'),None), c['accession']) for c in t['target_components']])
json.dump(T,open(W+'/targets.json','w'),indent=1)
rows=[]
for p,d in sorted(drugs.items()):
    for x in byp.get(p,[]):
        t=T.get(x['target_chembl_id'])
        if not t: rows.append([p,d['name'],d['pid'],x['target_chembl_id'],'','','','',x['action_type'],x['mec_id']]);continue
        for g,acc in t['genes'] or [(None,None)]:
            rows.append([p,d['name'],d['pid'],x['target_chembl_id'],t['name'],t['type'],t['organism'],g or '',acc or '',x['action_type'],x['mec_id']])
w=csv.writer(open(W+'/pairs_reconstructed.csv','w'))
w.writerow('drug_chembl_id drug perturbation_id target_chembl_id target_name target_type organism gene uniprot action_type mec_id'.split())
w.writerows(rows)
import pandas as pd
df=pd.read_csv(W+'/pairs_reconstructed.csv')
print(len(df), df.drop_duplicates(['drug_chembl_id','gene']).shape, df.drug_chembl_id.nunique(), df.gene.nunique())
print(df.drop_duplicates(['drug_chembl_id','target_chembl_id']).target_type.value_counts())
print(df.drop_duplicates(['drug_chembl_id','target_chembl_id']).organism.value_counts().head())
json.dump(drugs,open(W+'/drugs_final.json','w'),indent=1)
