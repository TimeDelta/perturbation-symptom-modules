import json,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from chembl_api import get
W=os.path.dirname(__file__)
drugs=json.load(open(W+'/drugs_final.json'))
F="molecule_chembl_id,parent_molecule_chembl_id,target_chembl_id,target_pref_name,target_organism,standard_type,standard_relation,standard_value,standard_units,pchembl_value,assay_chembl_id,assay_type,assay_description,document_chembl_id,document_year,document_journal,activity_id,data_validity_comment,bao_label,src_id,potential_duplicate,activity_comment"
out={}
for n,p in enumerate(sorted(drugs)):
    acts=[];off=0
    while True:
        r=get(f"activity.json?limit=1000&offset={off}&parent_molecule_chembl_id={p}&standard_type__in=Ki,Kd,IC50,EC50&target_organism=Homo%20sapiens&only={F}",f"act_{p}_{off}")
        acts+=r['activities'];off+=1000
        if off>=r['page_meta']['total_count']: break
    out[p]=acts
    print(n,p,drugs[p]['name'],len(acts),flush=True)
json.dump(out,open(W+'/activities_all.json','w'))
