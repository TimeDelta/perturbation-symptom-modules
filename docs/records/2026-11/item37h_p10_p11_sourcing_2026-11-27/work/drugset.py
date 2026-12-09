import json,collections,sys,csv
out=sys.argv[1]
b=json.load(open('data/releases/v0.4/onsides/ingredient_identifier_bridge.json'))['ingredients']
mech=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/item14_chembl/mechanisms.json'))
byp=collections.defaultdict(list)
for x in mech: byp[x['parent_molecule_chembl_id']].append(x)
drugs={}
for v in b.values():
    if v['nervous_system_atc'] and v['chembl_parent']:
        drugs[v['chembl_parent']]=dict(pid=v['perturbation_id'],name=v['ingredient_name'],atc=';'.join(v['atc_codes']),via='OnSIDES bridge')
unified={v['sider_pubchem_cid'] for v in b.values() if v['sider_pubchem_cid']}
names=dict(l.rstrip('\n').split('\t') for l in open('data/raw/sider_4.1/drug_names.tsv'))
atc=collections.defaultdict(list)
for l in open('data/raw/sider_4.1/drug_atc.tsv'):
    c,a=l.split(); atc[c].append(a)
sider_only=[(c,names.get(c),a) for c,a in atc.items() if any(x.startswith('N') for x in a) and int(c[4:]) not in unified and c not in unified]
print('onsides N drugs with parent',len(drugs),'with mech',sum(1 for p in drugs if p in byp))
print('sider-only N',len(sider_only))
json.dump(dict(drugs=drugs,sider_only=sider_only),open(out,'w'),indent=1)
print(list(unified)[:5], sider_only[:10])
