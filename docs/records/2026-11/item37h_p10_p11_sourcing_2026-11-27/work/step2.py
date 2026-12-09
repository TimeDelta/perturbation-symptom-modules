import json,sys,collections,os
sys.path.insert(0,os.path.dirname(__file__))
from chembl_api import get
W=os.path.dirname(__file__)
ds=json.load(open(W+'/drugset.json'))
print(get('status.json','status'))
# resolve sider-only names
res={}
for cid,name,atc in ds['sider_only']:
    r=get('molecule.json?limit=5&pref_name__istartswith='+name.replace(' ','%20'),'molname_'+name.replace(' ','_'))
    res[cid]=[(m['molecule_chembl_id'],m['pref_name'],(m.get('molecule_hierarchy') or {}).get('parent_chembl_id')) for m in r['molecules']]
    print(cid,name,atc,res[cid])
json.dump(res,open(W+'/sider_only_resolved.json','w'),indent=1)
