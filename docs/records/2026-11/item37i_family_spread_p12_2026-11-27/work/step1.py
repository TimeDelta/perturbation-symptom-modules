import json,sys,os
sys.path.insert(0,os.path.dirname(__file__)); from rd import js,D
S=os.path.dirname(os.path.dirname(D))
m=json.load(open(S+'/item14_chembl/mechanisms.json'))
tids=sorted({r['target_chembl_id'] for r in m if r['target_chembl_id']})
print(len(tids))
T={}
for i in range(0,len(tids),80):
    b=tids[i:i+80]
    p=js('https://www.ebi.ac.uk/chembl/api/data/target.json?limit=100&target_chembl_id__in='+','.join(b))
    for t in p['targets']:
        T[t['target_chembl_id']]={'type':t['target_type'],'name':t['pref_name'],'organism':t['organism'],'genes':sorted({s['component_synonym'] for c in t['target_components'] for s in c.get('target_component_synonyms',[]) if s['syn_type']=='GENE_SYMBOL'}),'n_components':len(t['target_components']),'accessions':[c['accession'] for c in t['target_components']]}
json.dump(T,open(D+'/work/targets.json','w'),indent=0)
import collections
print(collections.Counter(v['type'] for v in T.values()))
