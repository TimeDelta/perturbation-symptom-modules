import json,sys,os
import pandas as pd
sys.path.insert(0,os.path.dirname(__file__))
from chembl_api import get
W=os.path.dirname(os.path.abspath(__file__)); D=os.path.dirname(W)
S=pd.read_csv(D+'/pairs_summary.csv').fillna('')
need=sorted(set(S[~S.status.isin(['two or more primary documents'])].drug_chembl_id))
print(len(need),'drugs',flush=True)
F="molecule_chembl_id,parent_molecule_chembl_id,target_chembl_id,target_pref_name,target_organism,standard_type,standard_relation,standard_value,standard_units,pchembl_value,assay_chembl_id,assay_type,assay_description,document_chembl_id,document_year,document_journal,activity_id,data_validity_comment,bao_label,src_id,potential_duplicate,activity_comment"
out={}
for n,p in enumerate(need):
    acts=[]
    for org in ('Rattus%20norvegicus','Mus%20musculus','Cavia%20porcellus','Bos%20taurus','Sus%20scrofa'):
        off=0
        while True:
            r=get(f"activity.json?limit=1000&offset={off}&parent_molecule_chembl_id={p}&standard_type__in=Ki,Kd,IC50,EC50&target_organism={org}&pchembl_value__isnull=false&only={F}",f"actnh_{p}_{org[:3]}_{off}")
            acts+=r['activities'];off+=1000
            if off>=r['page_meta']['total_count']: break
    out[p]=acts
    print(n,p,len(acts),flush=True)
json.dump(out,open(W+'/activities_nonhuman.json','w'))
tids=sorted({a['target_chembl_id'] for v in out.values() for a in v})
T={}
for i in range(0,len(tids),25):
    r=get('target.json?limit=100&target_chembl_id__in='+','.join(tids[i:i+25]),'nh_targets_batch_%03d'%(i//25))
    for t in r['targets']:
        T[t['target_chembl_id']]=dict(name=t['pref_name'],type=t['target_type'],organism=t['organism'],genes=[next((s['component_synonym'] for s in c['target_component_synonyms'] if s['syn_type']=='GENE_SYMBOL'),None) for c in t['target_components']])
json.dump(T,open(W+'/targets_nonhuman.json','w'),indent=1)
print('done',len(T))
