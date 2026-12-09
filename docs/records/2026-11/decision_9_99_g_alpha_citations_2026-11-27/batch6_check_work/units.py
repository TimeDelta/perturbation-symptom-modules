import csv,collections,json,sys
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
r=list(csv.DictReader(open(D+'batch6.csv')))
recs=sorted(set(x['receptor_gene_symbol'] for x in r))
t=list(csv.DictReader(open('/home/user/perturbation-symptom-modules/configs/admitted_receptor_g_alpha_coupling.csv')))
print(t[0].keys())
tt=[x for x in t if x.get('receptor_gene_symbol') in recs]
print('table rows',len(tt))
exp=collections.Counter()
for x in tt:
    for p in x['primary_pubmed_id'].split('|'):
        exp[(x['receptor_gene_symbol'],x['g_alpha_gene_symbol'],x['g_alpha_family'],x['transducer_role'],p.strip())]+=1
got=collections.Counter((x['receptor_gene_symbol'],x['g_alpha_gene_symbol'],x['g_alpha_family'],x['transducer_role'],x['pubmed_id']) for x in r)
print('expected items',sum(exp.values()),'distinct',len(exp),'got',sum(got.values()),len(got))
print('missing',[k for k in exp if k not in got][:10]); print('extra',[k for k in got if k not in exp][:10]); print('dups',[k for k,v in got.items() if v>1][:5], [k for k,v in exp.items() if v>1][:5])
print('empty pmids',[x for x in tt if not x['primary_pubmed_id'].strip()])
# selection
sel=[];oth=0
for i,x in enumerate(r, start=2):  # file line number (header=1)
    v=x['verdict']
    if v in('does not support','not about this receptor'): sel.append((i,x,'all'))
    else:
        oth+=1
        if oth%5==0: sel.append((i,x,'fifth'))
print('selected',len(sel),'other',oth, collections.Counter(s[2] for s in sel))
units=collections.OrderedDict()
for i,x,why in sel:
    k=(x['receptor_gene_symbol'],x['pubmed_id'],x['g_alpha_family'],x['verdict'],x['quotation'],x['where_read'])
    units.setdefault(k,{'lines':[], 'genes':[], 'note':x['note'],'held':x['held'],'system':x['system'],'species':x['species']})
    units[k]['lines'].append(i); units[k]['genes'].append(x['g_alpha_gene_symbol'])
out=[]
for n,(k,v) in enumerate(units.items(),1):
    out.append(dict(unit=n,receptor=k[0],pmid=k[1],family=k[2],verdict=k[3],quotation=k[4],where_read=k[5],**v))
json.dump(out,open(D+'batch6_check_work/units.json','w'),indent=1)
print('units',len(out),'pmids',len(set(o['pmid'] for o in out)), sorted(set(o['pmid'] for o in out)))
print('all pmids in batch', len(set(x['pubmed_id'] for x in r)))
