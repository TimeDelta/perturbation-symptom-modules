# Restarted pass: own analysis of the predecessor's ChEMBL harvest (work/chembl_act_*.json). Adds to
# chembl_analyse.py: project (proxy) flag by ChEMBL id, one-assay-per-member flag, radioligand-differs flag,
# potential-duplicate flag, per-type summaries.
import json,glob,math,collections,statistics as st,os,re,sys
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(W+'/family_rows_proxy.json'))
m=json.load(open(W+'/../../../item14_chembl/mechanisms.json'))
par={}
for r in m: par[r['molecule_chembl_id']]=r['parent_molecule_chembl_id']
proxy=collections.defaultdict(dict)   # family -> parent id -> project name
import csv
corr={}   # cache ChEMBL id -> correct parent (configs/chembl_parent_corrections.csv)
for row in csv.DictReader(open('/home/user/perturbation-symptom-modules/configs/chembl_parent_corrections.csv')):
    for c in row['cache_chembl_ids'].split(';'):
        if c: corr[c]=row['correct_parent_chembl_id']
for d,ch,t,*_ in P['rows']:
    proxy[t][par.get(ch,ch)]=d; proxy[t][ch]=d
    if ch in corr: proxy[t][corr[ch]]=d; proxy[t][par.get(corr[ch],corr[ch])]=d
order=[]; seen=set()
for d,ch,t,*_ in P['rows']:
    pass
RL=re.compile(r'\[\s*(?:3\s?H|125\s?I|35\s?S|11\s?C|18\s?F)\s*\]\s*-?\s*([A-Za-z0-9()+,\-]{2,30}(?: \d[\d,\-]*)?)',re.I)
def radiolig(desc):
    return frozenset(re.sub(r'[^a-z0-9]','',x.lower()) for x in RL.findall(desc or ''))
res={}
for f in sorted(glob.glob(W+'/chembl_act_*.json')):
    F=os.path.basename(f)[11:-5]; d=json.load(open(f))
    g=collections.defaultdict(lambda:collections.defaultdict(list)); names={}; tn={}
    nrec=0; drop=collections.Counter()
    for a in d['records']:
        if a['target_organism']!='Homo sapiens': drop['not human']+=1; continue
        if a['standard_units']!='nM' or a['standard_value'] in (None,''): drop['no nM value']+=1; continue
        v=float(a['standard_value'])
        if v<=0: drop['value<=0']+=1; continue
        if a.get('data_validity_comment'): drop['data_validity_comment']+=1; continue
        if re.search(r'mutant|mutation|chimer',a['assay_description'] or '',re.I): drop['mutant/chimera']+=1; continue
        nrec+=1
        p=par.get(a['molecule_chembl_id'],a.get('parent_molecule_chembl_id') or a['molecule_chembl_id'])
        names[p]=a['molecule_pref_name'] or names.get(p,p); tn[a['target_chembl_id']]=a['target_pref_name']
        g[(p,a['document_chembl_id'],a['standard_type'],a['assay_type'])][a['target_chembl_id']].append(a)
    groups=[]
    for (p,doc,ty,at),mem in g.items():
        ex={}; ce={}
        for t,xs in mem.items():
            e=[9-math.log10(float(x['standard_value'])) for x in xs if x['standard_relation']=='=']
            if e: ex[t]=st.median(e)
            else: ce[t]=(xs[0]['standard_relation'],9-math.log10(float(xs[0]['standard_value'])))
        if len(ex)+len(ce)<2 or not ex: continue
        lo=min(ex.values()); hi=max(ex.values()); bound=False
        for t,(rel,v) in ce.items():
            if rel in ('>','>=') and v<lo: lo=v; bound=True
            elif rel in ('<','<=') and v>hi: hi=v; bound=True
        if len(ex)<2 and not bound: continue
        multi=any(len({x['assay_chembl_id'] for x in xs})>1 for xs in mem.values())
        rls={t:frozenset().union(*[radiolig(x['assay_description']) for x in xs]) for t,xs in mem.items()}
        rset=[v for v in rls.values()]
        rdiff=all(rset) and len(set(rset))>1
        x0=next(iter(mem.values()))[0]
        groups.append(dict(drug=names[p],parent=p,project=proxy[F].get(p),doc=doc,year=x0['document_year'],journal=x0['document_journal'],src=x0['src_id'],
            type=ty,assay_type=at,
            exact={t:round(v,2) for t,v in ex.items()},censored={t:rel+' p'+str(round(v,2)) for t,(rel,v) in ce.items()},
            assays={t:sorted({x['assay_chembl_id'] for x in xs}) for t,xs in mem.items()},
            activities={t:sorted({x['activity_id'] for x in xs}) for t,xs in mem.items()},
            descs={t:xs[0]['assay_description'] for t,xs in mem.items()},
            n_members=len(ex)+len(ce),spread=round(hi-lo,2),lower_bound=bound,multi_assay_member=multi,radioligands_differ=rdiff,
            radioligands={t:sorted(v) for t,v in rls.items()},
            all_potential_duplicate=all(x['potential_duplicate'] for xs in mem.values() for x in xs)))
    res[F]=dict(name=d['name'],members=d['members'],complexes=d['complexes'],tn=tn,
        n_drugs_queried=len({par.get(x,x) for x in d['drugs']}),n_records=len(d['records']),n_usable=nrec,dropped=dict(drop),groups=groups)
json.dump(res,open(W+'/s/chembl_spread2.json','w'),indent=1)
def q(v):
    v=sorted(v)
    if not v: return None
    if len(v)==1: return (v[0],v[0],v[0])
    qs=st.quantiles(v,n=4,method='inclusive'); return (st.median(v),qs[0],qs[2])
def summ(gs):
    bd=collections.defaultdict(list)
    for x in gs: bd[x['parent']].append(x['spread'])
    per=[st.median(v) for v in bd.values()]
    if not per: return 'n=0'
    md,a,b=q(per)
    return 'n=%d drugs, %d groups; %.2f (%.2f-%.2f); range %.2f-%.2f'%(len(per),len(gs),md,a,b,min(per),max(per))
out=open(W+'/s/analyse2_output.txt','w')
fo=[t for t in dict.fromkeys(r[2] for r in P['rows'])]
cnt=collections.Counter(r[2] for r in P['rows'])
fo=sorted(res,key=lambda t:-cnt[t])
for F in fo:
    r=res[F]; gs=r['groups']
    strict=[x for x in gs if not x['multi_assay_member'] and not x['lower_bound']]
    kib=[x for x in strict if x['type']=='Ki' and x['assay_type']=='B']
    mt={t for x in gs for t in list(x['exact'])+list(x['censored'])}
    print(F,r['name'],'| targets queried',len(r['members']),'+',len(r['complexes']),'| targets with data in a group',len(mt),'| drugs queried',r['n_drugs_queried'],'| records',r['n_records'],'usable',r['n_usable'],'dropped',r['dropped'],file=out)
    print('   ALL   ',summ(gs),'| lower-bound groups',sum(x['lower_bound'] for x in gs),'| multi-assay-member groups',sum(x['multi_assay_member'] for x in gs),'| radioligand-differs',sum(x['radioligands_differ'] for x in gs),'| all-potential-duplicate',sum(x['all_potential_duplicate'] for x in gs),file=out)
    print('   STRICT',summ(strict),file=out)
    print('   STRICT Ki/B',summ(kib),file=out)
    print('   STRICT project',summ([x for x in strict if x['project']]),file=out)
    for ty in ('Ki','IC50','EC50','Kd'):
        for at in ('B','F'):
            s=[x for x in strict if x['type']==ty and x['assay_type']==at]
            if s: print('      ',ty,at,summ(s),file=out)
out.close()
print(open(W+'/s/analyse2_output.txt').read())
