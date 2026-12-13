import json,os,csv,collections,re,statistics,math
import pandas as pd
W=os.path.dirname(os.path.abspath(__file__)); D=os.path.dirname(W)
drugs=json.load(open(W+'/drugs_final.json'))
A=json.load(open(W+'/activities_all.json'))
docs=json.load(open(W+'/documents.json'))
T=json.load(open(W+'/targets.json'))
pairs=pd.read_csv(W+'/pairs_reconstructed.csv',dtype=str).fillna('')
gt=pd.read_csv(W+'/gtopdb_rows.csv',dtype=str).fillna('')
fam=pd.read_csv(D+'/pages/9e91ae4eed1e147f.txt',skiprows=1,dtype=str).fillna('')
famof=collections.defaultdict(set)
for _,r in fam.iterrows():
    if r['HGNC symbol']: famof[r['HGNC symbol']].add((r['Type'],r['Family name']))
# accession -> single protein human targets
sp=collections.defaultdict(set); ttype={}
for l in open('data/raw/chembl_37/chembl_uniprot_mapping.txt'):
    if l.startswith('#'): continue
    acc,tid,name,typ=l.rstrip('\n').split('\t'); ttype[tid]=typ
    if typ=='SINGLE PROTEIN': sp[acc].add(tid)
MUT=re.compile(r'mutant|mutation|\b[A-Z]\d{2,4}[A-Z]\b',re.I)
def ok(a):
    return a.get('standard_relation')=='=' and a.get('standard_units')=='nM' and a.get('pchembl_value') not in (None,'') 
vals=[]; summ=[]; cens=[]
pg=pairs[pairs.gene!=''].copy()
grp=pg.groupby(['drug_chembl_id','gene'],sort=True)
for (p,gene),g in grp:
    acc=g.uniprot.iloc[0]; drug=g.drug.iloc[0]
    mech_t=sorted(set(g.target_chembl_id)); actions=sorted(set(g.action_type)); ttypes=sorted(set(g.target_type))
    single=sp.get(acc,set())
    acts=A.get(p,[])
    sub=[a for a in acts if a['target_chembl_id'] in single]
    cplx=[a for a in acts if a['target_chembl_id'] in mech_t and a['target_chembl_id'] not in single]
    rows=[]
    for level,lst in (('subunit-specific (single-protein target)',sub),('complex/family-level target, not subunit-specific',cplx)):
        for a in lst:
            d=docs.get(a.get('document_chembl_id') or '',{})
            flag=[]
            if a.get('data_validity_comment'): flag.append('ChEMBL validity flag: '+a['data_validity_comment'])
            if str(a.get('potential_duplicate'))=='1': flag.append('ChEMBL potential_duplicate=1')
            if MUT.search(a.get('assay_description') or ''): flag.append('assay description may name a mutant/variant')
            if not ok(a):
                cens.append(dict(drug=drug,drug_chembl_id=p,gene=gene,level=level,type=a['standard_type'],relation=a.get('standard_relation'),value=a.get('standard_value'),units=a.get('standard_units'),activity_id=a['activity_id'],assay=a['assay_chembl_id'],document=a.get('document_chembl_id'),pmid=d.get('pubmed_id'),assay_description=a.get('assay_description'),comment=a.get('activity_comment')))
                continue
            rows.append(dict(src='ChEMBL',level=level,type=a['standard_type'],p=float(a['pchembl_value']),nm=a['standard_value'],act=a,doc=d,flag=flag,species='Homo sapiens',pmid=str(d.get('pubmed_id') or '')))
    gg=gt[(gt.drug_chembl_id==p)&(gt.gene==gene)]
    for _,r in gg.iterrows():
        lvl='subunit-specific (single-gene GtoPdb target)' if '|' not in r.target_genes else 'complex target in GtoPdb, not subunit-specific'
        try: pv=float(r['median'] or r['high'] or r['low'])
        except: continue
        rows.append(dict(src='GtoPdb',level=lvl,type={'pKi':'Ki','pKd':'Kd','pIC50':'IC50','pEC50':'EC50'}[r.units],p=pv,nm='%.4g'%(10**(9-pv)),g=r,flag=([] if r.relation in ('','=') else ['GtoPdb relation '+r.relation])+([] if r.species=='Human' else ['non-human target species: '+r.species]),species=r.species,pmid=r.pmid))
    # pair summary
    def med(sel):
        v=[x['p'] for x in sel]; return (round(statistics.median(v),2),round(min(v),2),round(max(v),2),len(v)) if v else None
    clean=[x for x in rows if not any('validity' in f or 'duplicate' in f or 'mutant' in f for f in x['flag'])]
    hum_sub=[x for x in clean if x['level'].startswith('subunit') and x['species'] in ('Homo sapiens','Human')]
    def docid(x):
        if x['src']=='GtoPdb': return {('pmid:'+q.strip()) for q in x['pmid'].split('|') if q.strip()} or {'gtopdb:noref:'+x['g'].gtopdb_target_id}
        return {('pmid:'+x['pmid']) if x['pmid'] else 'doc:'+str(x['act'].get('document_chembl_id'))}
    ndocs=set().union(*[docid(x) for x in hum_sub]) if hum_sub else set()
    bytype={t:med([x for x in hum_sub if x['type']==t]) for t in ('Ki','Kd','IC50','EC50')}
    ch=med([x for x in hum_sub if x['src']=='ChEMBL']); gp=med([x for x in hum_sub if x['src']=='GtoPdb'])
    hs=set(map(id,hum_sub)); other=[x for x in clean if id(x) not in hs]
    if hum_sub: status='two or more primary documents' if len(ndocs)>=2 else 'one primary document'
    elif other: status='only complex-level or non-human value'
    elif rows: status='only flagged records'
    else: status='no value in ChEMBL_37 or GtoPdb 2026.3.1'
    f=sorted(famof.get(gene,[]))
    summ.append(dict(drug=drug,drug_chembl_id=p,perturbation_id=g.perturbation_id.iloc[0],gene=gene,uniprot=acc,chembl_mechanism_targets=';'.join(mech_t),mechanism_target_types=';'.join(ttypes),chembl_action_types=';'.join(actions),
        gtopdb_type=';'.join(sorted({x[0] for x in f})),gtopdb_family=';'.join(sorted({x[1] for x in f})),has_single_protein_chembl_target=bool(single),
        status=status,n_primary_documents=len(ndocs),
        **{f'{t}_median_p_n':('%s (min %s, max %s, n=%d)'%bytype[t]) if bytype[t] else '' for t in bytype},
        chembl_median_p=ch[0] if ch else '',chembl_n=ch[3] if ch else 0,gtopdb_median_p=gp[0] if gp else '',gtopdb_n=gp[3] if gp else 0,
        gtopdb_minus_chembl=round(gp[0]-ch[0],2) if (ch and gp) else '',
        spread_log10=round(max(x['p'] for x in hum_sub)-min(x['p'] for x in hum_sub),2) if hum_sub else '',
        mixed_quantity_types=len({x['type'] for x in hum_sub})>1,
        n_complex_or_nonhuman=len(other),n_flagged=len(rows)-len(clean)))
    s=summ[-1]
    for x in rows:
        if x['src']=='ChEMBL':
            a=x['act'];d=x['doc']
            cit='ChEMBL_37 activity %s, assay %s, document %s (%s %s; %s)'%(a['activity_id'],a['assay_chembl_id'],a.get('document_chembl_id'),d.get('journal') or a.get('document_journal') or 'no journal',d.get('year') or a.get('document_year') or '',(d.get('title') or '')[:120])
            pm=('PMID '+str(d['pubmed_id'])) if d.get('pubmed_id') else (d.get('doi') or 'none in record')
            quote=a.get('assay_description') or ''
            where='ChEMBL REST API activity.json?parent_molecule_chembl_id=%s (saved pages/chembl/act_%s_*.json), read 2026-11-27'%(p,p)
            method='%s, ChEMBL assay type %s'%(x['type'],a.get('assay_type')); prep=a.get('bao_label') or ''
            second='GtoPdb median p%s' % ('=%s (n=%d)'%(s['gtopdb_median_p'],s['gtopdb_n']) if s['gtopdb_n'] else ': no row')
        else:
            r=x['g']
            cit='GtoPdb 2026.3.1 interactions.csv, ligand %s, target %s (%s), %s %s'%(r.gtopdb_ligand_id,r.gtopdb_target_id,r.gtopdb_target,r['type'],r.action)
            pm=('PMID '+r.pmid) if r.pmid else 'none in record'
            quote=r.assay or '(record has no assay description) %s median %s [low %s, high %s]'%(r.units,r['median'],r.low,r.high)
            where='data/raw/gtopdb_2026/interactions.csv (pinned release 2026.3.1, published 2026-10-12)'
            method='%s (GtoPdb %s)'%(x['type'],r.units); prep=r.assay or 'not in the database record'
            second='ChEMBL median p%s' % ('=%s (n=%d)'%(s['chembl_median_p'],s['chembl_n']) if s['chembl_n'] else ': no record')
        vals.append(dict(quantity=x['type'],entity='%s (%s) | %s'%(drug,p,gene),value=x['nm'],unit='nM',source_citation=cit,pmid_or_doi=pm,quotation=quote,where_read=where,held='database record',method=method,preparation=prep,species=x['species'],temperature='not in the database record',second_source=second,
            agreement=('pair spread %s log10 over %d primary documents; GtoPdb minus ChEMBL median %s'%(s['spread_log10'],s['n_primary_documents'],s['gtopdb_minus_chembl'])) if s['n_primary_documents']>=2 else ('single primary document' if s['n_primary_documents']==1 else 'no human subunit-specific value'),
            note='; '.join([x['level'],'p=%.2f'%x['p']]+x['flag']+(['pair mixes quantity types: method-dependent under 37e'] if s['mixed_quantity_types'] else []))))
pd.DataFrame(summ).to_csv(D+'/pairs_summary.csv',index=False)
pd.DataFrame(cens).to_csv(D+'/censored_or_unstandardised_records.csv',index=False)
pd.DataFrame(vals).to_csv(W+'/values_database.csv',index=False)
S=pd.DataFrame(summ)
print(len(S),'pairs;',len(vals),'value rows;',len(cens),'censored'); print(S.status.value_counts()); print(S.mixed_quantity_types.sum())
