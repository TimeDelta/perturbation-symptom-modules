import csv,collections,json,subprocess,sys
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
rows=list(csv.DictReader(open(D+'batch8.csv')))
recs=sorted(set(r['receptor_gene_symbol'] for r in rows))
tab=[r for r in csv.DictReader(open('/home/user/perturbation-symptom-modules/configs/admitted_receptor_g_alpha_coupling.csv')) if r['receptor_gene_symbol'] in recs]
print('table rows',len(tab), collections.Counter(r['receptor_gene_symbol'] for r in tab))
exp=collections.Counter()
for r in tab:
    for p in r['primary_pubmed_id'].split('|'):
        exp[(r['receptor_gene_symbol'],r['g_alpha_gene_symbol'],r['g_alpha_family'],r['transducer_role'],p.strip())]+=1
got=collections.Counter((r['receptor_gene_symbol'],r['g_alpha_gene_symbol'],r['g_alpha_family'],r['transducer_role'],r['pubmed_id']) for r in rows)
print('expected items',sum(exp.values()),'got',sum(got.values()))
print('missing',[k for k in exp if k not in got][:20]); print('extra',[k for k in got if k not in exp][:20]); print('dups',[k for k,v in got.items() if v>1][:5],[k for k,v in exp.items() if v>1][:5])
print(set(r['primary_pubmed_id'] for r in tab if r['receptor_gene_symbol']=='P2RY6'))
chk=[];n=0
for i,r in enumerate(rows):
    line=i+2
    if r['verdict'] in('does not support','not about this receptor'): chk.append((line,r))
    else:
        n+=1
        if n%5==0: chk.append((line,r))
print('checked',len(chk),collections.Counter(r['verdict'][:20] for _,r in chk))
units=collections.OrderedDict()
for line,r in chk:
    k=(r['receptor_gene_symbol'],r['pubmed_id'],r['g_alpha_family'],r['verdict'],r['quotation'])
    units.setdefault(k,{'lines':[],'genes':[],'where':r['where_read'],'held':r['held'],'system':r['system'],'species':r['species'],'density':r['receptor_density'],'note':r['note'],'role':r['transducer_role']})
    units[k]['lines'].append(line);units[k]['genes'].append(r['g_alpha_gene_symbol'])
out=[dict(receptor=k[0],pmid=k[1],family=k[2],verdict=k[3],quotation=k[4],**v) for k,v in units.items()]
json.dump(out,open(D+'batch8_check_work/units.json','w'),indent=1)
print('units',len(out),'pmids',len(set(u['pmid'] for u in out)))
