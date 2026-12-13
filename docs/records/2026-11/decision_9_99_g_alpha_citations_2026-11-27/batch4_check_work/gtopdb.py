import json,glob,csv,collections,re
ids={'ADRA2B':26,'BDKRB1':41,'CNR1':56,'GNRHR':256,'GPR17':88,'GPR39':105,'HTR4':9,'MAS1':150,'MRGPRD':152,'QRFPR':333,'SUCNR1':166,'TACR1':360,'VIPR1':371}
r=list(csv.DictReader(open('batch4.csv')))
cfg=list(csv.DictReader(open('/home/user/perturbation-symptom-modules/configs/admitted_receptor_g_alpha_coupling.csv')))
cid={c['receptor_gene_symbol']:c['iuphar_target_id'] for c in cfg}
for rec,i in ids.items():
    j=json.load(open(f'batch4_pages/gtopdb_target_{i}_transduction.json'))
    b=set(x['pubmed_id'] for x in r if x['receptor_gene_symbol']==rec)
    print('\n##',rec,i,'cfg id',cid.get(rec),'batch pmids',len(b))
    allp=set()
    for m in j:
        p=set(str(x.get('pmid')) for x in m['refs']); allp|=p
        print('  ',re.sub('<[^>]+>','',m['transducers']),'| secondary',m['secondaryMechanism'],'| refs',sorted(p),'| == batch' if p==b else '| in batch: %s'%sorted(p&b))
        if m['comments']: print('     C:',m['comments'][:900])
    print('   batch not in any GtoPdb mechanism:',sorted(b-allp))
