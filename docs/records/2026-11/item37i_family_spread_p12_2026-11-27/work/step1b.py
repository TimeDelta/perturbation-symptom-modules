import json,sys,os,collections,urllib.parse
sys.path.insert(0,os.path.dirname(__file__)); from rd import js,D
S=os.path.dirname(os.path.dirname(D))
m=json.load(open(S+'/item14_chembl/mechanisms.json'))
tids={r['target_chembl_id'] for r in m if r['target_chembl_id']}
T={}
for ty in ['PROTEIN FAMILY','PROTEIN COMPLEX GROUP','PROTEIN COMPLEX','SELECTIVITY GROUP','CHIMERIC PROTEIN','PROTEIN-PROTEIN INTERACTION']:
    off=0
    while True:
        p=js(f'https://www.ebi.ac.uk/chembl/api/data/target.json?limit=1000&offset={off}&only=target_chembl_id,target_type,pref_name,organism&target_type='+urllib.parse.quote(ty))
        for t in p['targets']: T[t['target_chembl_id']]=t
        off+=1000
        if off>=p['page_meta']['total_count']: break
    print(ty,p['page_meta']['total_count'],flush=True)
json.dump(T,open(D+'/work/targets_multi_min.json','w'))
c=collections.Counter(T[t]['target_type'] for t in tids if t in T); print(c)
