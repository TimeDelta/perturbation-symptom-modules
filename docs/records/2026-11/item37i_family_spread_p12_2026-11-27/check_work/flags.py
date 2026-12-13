import json,csv,io,re,collections,statistics as st
S='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/'
D=S+'fable_passes_2026-11-27/family_spread_p12/'
M=json.load(open(D+'check_work/gt_mine.json')); fam=json.load(open(D+'check_work/famlist_mine.json'))
mech=json.load(open(S+'item14_chembl/mechanisms.json'))
L=list(csv.DictReader(io.StringIO(open('data/raw/gtopdb_2026/ligand_id_mapping.csv').read().split('\n',1)[1])))
cid2=collections.defaultdict(set); nm2=collections.defaultdict(set); inn={}
for r in L:
    inn[r['Ligand id']]=(r['Name'],r['INN'],r['ChEMBl ID'],r['PubChem CID'])
    if r['ChEMBl ID']:
        for c in re.split(r'[|;, ]+',r['PubChem CID']):
            if c: cid2[c].add(r['ChEMBl ID'])
        nm2[r['Name'].lower()].add(r['ChEMBl ID'])
for r in csv.DictReader(open('configs/chembl_parent_corrections.csv')):
    cid2[r['pubchem_cid']].add(r['correct_parent_chembl_id'])
    for x in r['cache_chembl_ids'].split(';'):
        if x: cid2[r['pubchem_cid']].add(x)
drug_ch={}; drug_cid={}
for x in csv.DictReader(open('configs/centrally_acting_drugs.csv')):
    if not(x['already_admitted']=='True' or x['verdict']=='admitted'): continue
    chs=set(); m=re.fullmatch(r'CID1(\d+)',x['perturbation_id'])
    if m: chs|=cid2.get(str(int(m.group(1))),set()); drug_cid[x['drug']]=str(int(m.group(1)))
    chs|=nm2.get(x['drug'].lower(),set()); drug_ch[x['drug']]=chs
famch=collections.defaultdict(set); par={}
for r in mech:
    famch[r['target_chembl_id']]|={r['molecule_chembl_id'],r['parent_molecule_chembl_id']}
for t,(name,typ,n,drugs) in fam.items():
    pch={c:d for d in drugs for c in drug_ch[d]}; pcid={drug_cid.get(d):d for d in drugs}
    for a in M[t]:
        byname=a['name'].lower() in [d.lower() for d in drugs]
        byid=a['ch'] in pch
        bycid=any(c in pcid for c in re.split(r'[|;, ]+',inn[a['lid']][3]) if c)
        if (byid or bycid) and not byname: print('PROXY DRUG NOT FLAGGED (name differs):',name,'| GtoPdb',a['lid'],a['name'],a['ch'],a['unit'],'-> project drug',pch.get(a['ch']) or [pcid[c] for c in re.split(r'[|;, ]+',inn[a['lid']][3]) if c in pcid],'| famrow flag',a['famrow'],'| spread',round(a['spread'],2))
        if byname and not a['famrow']: print('PROXY DRUG WITH TABLE-1 ROW BUT famrow False:',name,a['name'],'GtoPdb chembl',a['ch'],'| mechanism-row ids of the project drug:',sorted(drug_ch[[d for d in drugs if d.lower()==a['name'].lower()][0]]&famch[t]),'| spread',round(a['spread'],2),a['unit'])
