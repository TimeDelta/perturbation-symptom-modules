import json,sys,os,collections
sys.path.insert(0,'/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work'); from rd import js,read
P=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/family_rows_proxy.json'))
m=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/item14_chembl/mechanisms.json'))
single={}  # accession -> human single-protein targets
allT=collections.defaultdict(lambda:{'acc':[]})
for l in open('data/raw/chembl_37/chembl_uniprot_mapping.txt'):
    if l.startswith('#'): continue
    a,t,n,ty=l.rstrip('\n').split('\t'); allT[t]['acc'].append(a); allT[t]['name']=n; allT[t]['type']=ty
for t,v in allT.items():
    if v['type']=='SINGLE PROTEIN': single.setdefault(v['acc'][0],[]).append(t)
ONLY='activity_id,molecule_chembl_id,parent_molecule_chembl_id,molecule_pref_name,target_chembl_id,target_pref_name,target_organism,standard_type,standard_relation,standard_value,standard_units,pchembl_value,assay_chembl_id,assay_type,assay_description,document_chembl_id,document_year,document_journal,data_validity_comment,potential_duplicate,src_id'
import time
def jsr(u):
    for k in range(12):
        try: return js(u)
        except RuntimeError as e:
            print('retry',k,str(e)[-160:],flush=True); time.sleep(30)
    raise
fams=sys.argv[1:] or list(P['T'])
out={}
for F in fams:
    if os.path.exists('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/chembl_act_%s.json'%F): continue
    acc=P['T'][F]['acc']
    members=sorted({t for a in acc for t in single.get(a,[])})
    # subtype-defined complexes: complex targets whose components are all family members
    cset=set(acc)
    complexes=sorted(t for t,v in allT.items() if v['type']=='PROTEIN COMPLEX' and set(v['acc'])<=cset and t!=F)
    drugs=sorted({r[k] for r in m if r['target_chembl_id']==F for k in ('parent_molecule_chembl_id','molecule_chembl_id')})
    recs=[]
    tg=members+complexes
    for i in range(0,len(drugs),25):
      for j in range(0,len(tg),30):
        off=0
        while True:
            u=('https://www.ebi.ac.uk/chembl/api/data/activity.json?limit=1000&offset=%d&standard_type__in=Ki,IC50,Kd,EC50&target_chembl_id__in=%s&molecule_chembl_id__in=%s&only=%s'%(off,','.join(tg[j:j+30]),','.join(drugs[i:i+25]),ONLY))
            p=jsr(u); recs+=p['activities']; off+=1000
            if off>=p['page_meta']['total_count']: break
    out[F]=dict(name=P['T'][F]['name'],members=members,complexes=complexes,drugs=drugs,records=recs)
    print(F,P['T'][F]['name'],'members',len(members),'complexes',len(complexes),'drugs',len(drugs),'records',len(recs),flush=True)
    json.dump(out[F],open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/chembl_act_%s.json'%F,'w'))
