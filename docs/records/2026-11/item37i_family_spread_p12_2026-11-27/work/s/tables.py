import json,collections,statistics as st,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r=json.load(open(W+'/s/chembl_spread2.json')); P=json.load(open(W+'/family_rows_proxy.json'))
cnt=collections.Counter(x[2] for x in P['rows'])
SH={'CHEMBL1806':'TOP2A','CHEMBL3396':'TOP2B','CHEMBL1833':'5-HT2B','CHEMBL224':'5-HT2A','CHEMBL3155':'5-HT7','CHEMBL1845':'Nav1.1','CHEMBL4187':'Nav1.2','CHEMBL5163':'Nav1.3','CHEMBL2072':'Nav1.4','CHEMBL1980':'Nav1.5','CHEMBL5202':'Nav1.6','CHEMBL4296':'Nav1.7','CHEMBL5451':'Nav1.8','CHEMBL3585':'Nax (SCN7A)',
'CHEMBL4641':'Cav3.1','CHEMBL1859':'Cav3.2','CHEMBL5558':'Cav3.3','CHEMBL1867':'a2A','CHEMBL1942':'a2B','CHEMBL1916':'a2C','CHEMBL229':'a1A','CHEMBL232':'a1B','CHEMBL223':'a1D',
'CHEMBL1907603':'GluN1/2B','CHEMBL1907604':'GluN1/2A','CHEMBL3038504':'GluN1/2C','CHEMBL3038505':'GluN1/2D','CHEMBL1914':'BChE','CHEMBL220':'AChE','CHEMBL1919':'a2d-1','CHEMBL3896':'a2d-2',
'CHEMBL1945':'MT1','CHEMBL1946':'MT2','CHEMBL1951':'MAO-A','CHEMBL2039':'MAO-B','CHEMBL2056':'D1','CHEMBL217':'D2','CHEMBL234':'D3','CHEMBL219':'D4',
'CHEMBL1962':'GABRA1','CHEMBL4956':'GABRA2','CHEMBL3026':'GABRA3','CHEMBL2472':'GABRA4','CHEMBL5112':'GABRA5','CHEMBL2579':'GABRA6',
'CHEMBL2094120':'a3b3g2','CHEMBL2094121':'a1b3g2','CHEMBL2094122':'a5b3g2','CHEMBL2094130':'a2b3g2','CHEMBL2095172':'a1b2g2','CHEMBL2095190':'a6b3g2','CHEMBL2111339':'a3b2g2','CHEMBL2111370':'a6b2g2','CHEMBL2111392':'a1b1g2','CHEMBL2111413':'a2b2g2','CHEMBL3430899':'a4b3d','CHEMBL4296046':'a4b2d','CHEMBL4523641':'a5b2g2','CHEMBL5291949':'a2b1g2',
'CHEMBL2009':'GluA1','CHEMBL4016':'GluA2','CHEMBL3595':'GluA3','CHEMBL3190':'GluA4','CHEMBL221':'COX-1','CHEMBL230':'COX-2','CHEMBL226':'A1','CHEMBL251':'A2A','CHEMBL255':'A2B','CHEMBL256':'A3',
'CHEMBL233':'mu','CHEMBL236':'delta','CHEMBL237':'kappa','CHEMBL2476':'Kv7.2','CHEMBL2684':'Kv7.3','CHEMBL3576':'Kv7.4','CHEMBL2925':'Kv7.5','CHEMBL2221348':'Kv7.2/7.3',
'CHEMBL254':'PDE4A','CHEMBL275':'PDE4B','CHEMBL291':'PDE4C','CHEMBL288':'PDE4D','CHEMBL4792':'OX2','CHEMBL5113':'OX1'}
SRC={1:'literature',15:'DrugMatrix',37:'patent (src 37)',38:'src 38',55:'PDSP',65:'src 65'}
def q(v):
    v=sorted(v)
    if len(v)==1: return (v[0],v[0],v[0])
    qs=st.quantiles(v,n=4,method='inclusive'); return (st.median(v),qs[0],qs[2])
def perdrug(gs):
    bd=collections.defaultdict(list)
    for x in gs: bd[x['parent']].append(x['spread'])
    return {p:st.median(v) for p,v in bd.items()}
def cell(gs):
    pd=perdrug(gs)
    if not pd: return 'n=0'
    v=list(pd.values()); md,a,b=q(v)
    if len(v)==1: return 'n=1 (%d groups): %.2f'%(len(gs),md)
    return 'n=%d (%d groups): %.2f (%.2f-%.2f), range %.2f-%.2f'%(len(v),len(gs),md,a,b,min(v),max(v))
fo=sorted(r,key=lambda t:(-cnt[t],t))
fam=['| family (ChEMBL target) | member targets with a value in a group / queried | family-row drugs queried | drugs with a group | all one-document groups: per-drug median spread | strict groups | strict, Ki in a binding assay | strict, project (proxy) drugs only | groups: lower bound / member in >1 assay / radioligand differs / all records potential duplicates |','|---|---|---|---|---|---|---|---|---|']
drug=['| family | drug (ChEMBL parent) | project (proxy) | documents | strict groups by type (n: median spread) | per-drug median spread, strict (min-max) | representative group: document, type, member pChEMBL-scale values [assay] | its spread | flags |','|---|---|---|---|---|---|---|---|---|']
tsv=['family\tfamily_name\tdrug\tparent\tproject_proxy\tdocument\tyear\tjournal\tsource\tstandard_type\tassay_type\tmembers_exact\tmembers_censored\tassays\tactivities\tn_members\tspread\tlower_bound\tmember_in_more_than_one_assay\tradioligands_differ\tall_potential_duplicate']
pooled=collections.defaultdict(dict)
for F in fo:
    v=r[F]; gs=v['groups']
    strict=[x for x in gs if not x['multi_assay_member'] and not x['lower_bound']]
    mt={t for x in gs for t in list(x['exact'])+list(x['censored'])}
    fam.append('| %s (%s) | %d / %d | %d | %d | %s | %s | %s | %s | %d / %d / %d / %d |'%(v['name'],F,len(mt),len(v['members'])+len(v['complexes']),v['n_drugs_queried'],len(perdrug(gs)),cell(gs),cell(strict),cell([x for x in strict if x['type']=='Ki' and x['assay_type']=='B']),cell([x for x in strict if x['project']]),sum(x['lower_bound'] for x in gs),sum(x['multi_assay_member'] for x in gs),sum(x['radioligands_differ'] for x in gs),sum(x['all_potential_duplicate'] for x in gs)))
    for x in gs:
        tsv.append('\t'.join(str(c) for c in [F,v['name'],x['drug'],x['parent'],x['project'] or '',x['doc'],x['year'],x['journal'],SRC.get(x['src'],x['src']),x['type'],x['assay_type'],'; '.join('%s %.2f'%(SH[t],p) for t,p in x['exact'].items()),'; '.join('%s %s'%(SH[t],p) for t,p in x['censored'].items()),'; '.join('%s %s'%(SH[t],'+'.join(a)) for t,a in x['assays'].items()),'; '.join('%s %s'%(SH[t],'+'.join(map(str,a))) for t,a in x['activities'].items()),x['n_members'],x['spread'],x['lower_bound'],x['multi_assay_member'],x['radioligands_differ'],x['all_potential_duplicate']]))
    bd=collections.defaultdict(list)
    for x in gs: bd[x['parent']].append(x)
    rows=[]
    for p,xs in bd.items():
        sx=[x for x in xs if not x['multi_assay_member'] and not x['lower_bound']]
        use=sx or xs
        bt=collections.defaultdict(list)
        for x in use: bt[(x['type'],x['assay_type'])].append(x['spread'])
        pri=sorted(bt,key=lambda k:(-(k==('Ki','B')),-len(bt[k])))[0]   # Ki binding first, else the commonest type
        cand=[x for x in use if (x['type'],x['assay_type'])==pri]
        med=st.median(bt[pri])
        rep=sorted(cand,key=lambda x:(x['all_potential_duplicate'],-x['n_members'],abs(x['spread']-med),x['doc']))[0]
        allmed=st.median([x['spread'] for x in use])
        fl=[]
        if not sx: fl.append('no strict group: figures from all groups')
        if rep['radioligands_differ']: fl.append('radioligand differs between members')
        if rep['lower_bound']: fl.append('lower bound')
        if rep['multi_assay_member']: fl.append('a member in >1 assay')
        if rep['src']!=1: fl.append(SRC.get(rep['src'],str(rep['src'])))
        pooled[F][p]=allmed
        rows.append((not xs[0]['project'],xs[0]['drug'],'| %s | %s (%s) | %s | %d | %s | %.2f (%.2f-%.2f) | %s%s, %s/%s: %s | %.2f | %s |'%(v['name'],xs[0]['drug'].lower(),p,'yes: '+xs[0]['project'] if xs[0]['project'] else '',len({x['doc'] for x in xs}),'; '.join('%s/%s %d: %.2f'%(k[0],k[1],len(s),st.median(s)) for k,s in sorted(bt.items(),key=lambda kv:-len(kv[1]))),allmed,min(x['spread'] for x in use),max(x['spread'] for x in use),rep['doc'],' (%s %s)'%(rep['journal'],rep['year']) if rep['journal'] else ' (%s)'%SRC.get(rep['src'],rep['src']),rep['type'],rep['assay_type'],', '.join(['%s %.2f [%s]'%(SH[t],pv,'+'.join(rep['assays'][t])) for t,pv in rep['exact'].items()]+['%s %s [%s]'%(SH[t],c,'+'.join(rep['assays'][t])) for t,c in rep['censored'].items()]),rep['spread'],'; '.join(fl))))
    for _,_,row in sorted(rows): drug.append(row)
open(W+'/s/table_family.md','w').write('\n'.join(fam)+'\n'); open(W+'/s/table_drug.md','w').write('\n'.join(drug)+'\n'); open(W+'/s/chembl_groups.tsv','w').write('\n'.join(tsv)+'\n')
json.dump(pooled,open(W+'/s/perdrug_strict.json','w'),indent=1)
print(len(drug)-2,'drug rows',len(tsv)-1,'groups'); print('\n'.join(fam))
