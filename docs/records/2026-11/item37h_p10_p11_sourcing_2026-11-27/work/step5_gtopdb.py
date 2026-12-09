import pandas as pd,json,os,sys
W=os.path.dirname(os.path.abspath(__file__))
drugs=json.load(open(W+'/drugs_final.json'))
pairs=pd.read_csv(W+'/pairs_reconstructed.csv',dtype=str).fillna('')
g=pd.read_csv('data/raw/gtopdb_2026/interactions.csv',skiprows=1,dtype=str).fillna('')
m=pd.read_csv('data/raw/gtopdb_2026/ligand_id_mapping.csv',skiprows=1,dtype=str).fillna('')
bychembl={r['ChEMBl ID']:r['Ligand id'] for _,r in m.iterrows() if r['ChEMBl ID']}
byinn={}
for _,r in m.iterrows():
    for k in (r['INN'],r['Name']):
        if k: byinn.setdefault(k.lower(),r['Ligand id'])
lig={}
for p,d in drugs.items():
    l=bychembl.get(p); how='ChEMBL id'
    if not l:
        l=byinn.get(d['name'].lower()); how='INN/name'
    if l: lig[p]=(l,how)
print('drugs with a GtoPdb ligand',len(lig),'of',len(drugs))
json.dump(lig,open(W+'/gtopdb_ligand_map.json','w'),indent=1)
g=g[g['Affinity Units'].isin(['pKi','pKd','pIC50','pEC50'])]
rows=[]
pg=pairs[pairs.gene!=''].drop_duplicates(['drug_chembl_id','gene'])
for _,pr in pg.iterrows():
    if pr.drug_chembl_id not in lig: continue
    l=lig[pr.drug_chembl_id][0]
    sub=g[(g['Ligand ID']==l)]
    for _,r in sub.iterrows():
        genes=[x.strip() for x in r['Target Gene Symbol'].split('|')]
        if pr.gene.upper() in [x.upper() for x in genes]:
            rows.append(dict(drug_chembl_id=pr.drug_chembl_id,drug=pr.drug,gene=pr.gene,gtopdb_ligand_id=l,ligand_match=lig[pr.drug_chembl_id][1],gtopdb_target=r['Target'],gtopdb_target_id=r['Target ID'],target_genes=r['Target Gene Symbol'],species=r['Target Species'],
              type=r['Type'],action=r['Action'],units=r['Affinity Units'],high=r['Affinity High'],median=r['Affinity Median'],low=r['Affinity Low'],orig_units=r['Original Affinity Units'],orig_median_nm=r['Original Affinity Median nm'],relation=r['Original Affinity Relation'],assay=r['Assay Description'],pmid=r['PubMed ID']))
o=pd.DataFrame(rows); o.to_csv(W+'/gtopdb_rows.csv',index=False)
print(len(o), o.drop_duplicates(['drug_chembl_id','gene']).shape[0],'pairs of',len(pg)); print(o.species.value_counts()); print(o.units.value_counts())
