import csv,collections,json
r=list(csv.DictReader(open('batch2.csv')))
for i,x in enumerate(r): x['line']=i+2  # file line number (header = 1)
cfg=list(csv.DictReader(open('/home/user/perturbation-symptom-modules/configs/admitted_receptor_g_alpha_coupling.csv')))
recs=sorted(set(x['receptor_gene_symbol'] for x in r))
want=set()
for c in cfg:
    if c['receptor_gene_symbol'] in recs:
        for p in c['primary_pubmed_id'].split('|'):
            want.add((c['receptor_gene_symbol'],c['g_alpha_gene_symbol'],c['g_alpha_family'],c['transducer_role'],p.strip()))
have=collections.Counter((x['receptor_gene_symbol'],x['g_alpha_gene_symbol'],x['g_alpha_family'],x['transducer_role'],x['pubmed_id']) for x in r)
print('cfg rows for receptors',sum(1 for c in cfg if c['receptor_gene_symbol'] in recs),'pairs wanted',len(want),'have',len(have),'dups',[k for k,v in have.items() if v>1][:5])
print('missing',sorted(want-set(have))[:20]); print('extra',sorted(set(have)-want)[:20])
sel=[];n=0
for x in r:
    if x['verdict'] in('does not support','not about this receptor'): sel.append(x)
    else:
        n+=1
        if n%5==0: x['fifth']=True; sel.append(x)
print('selected',len(sel),'of which fifth',sum(1 for x in sel if x.get('fifth')))
u=collections.OrderedDict()
for x in sel:
    k=(x['receptor_gene_symbol'],x['pubmed_id'],x['g_alpha_family'],x['verdict'][:40],x['quotation'])
    u.setdefault(k,[]).append(x)
print('units',len(u))
out=[]
for k,v in u.items():
    out.append(dict(receptor=k[0],pmid=k[1],family=k[2],verdict=v[0]['verdict'],quotation=k[4],where=v[0]['where_read'],held=v[0]['held'],note=v[0]['note'],system=v[0]['system'],species=v[0]['species'],density=v[0]['receptor_density'],lines=[y['line'] for y in v],genes=[y['g_alpha_gene_symbol'] for y in v],fifth=any(y.get('fifth') for y in v)))
json.dump(out,open('batch2_check_work/units.json','w'),indent=1,ensure_ascii=False)
for o in out: print(o['receptor'],o['pmid'],o['family'],'|',o['verdict'][:30],'|',len(o['lines']),'|',o['where'][:50],'|',o['quotation'][:70])
