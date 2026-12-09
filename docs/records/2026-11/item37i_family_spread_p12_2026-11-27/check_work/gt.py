import csv,io,json,re,collections,statistics as st
S='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/'
D=S+'fable_passes_2026-11-27/family_spread_p12/'
fam=json.load(open(D+'check_work/famlist_mine.json'))
tt={}
for l in open('data/raw/chembl_37/chembl_uniprot_mapping.txt'):
    if l[0]=='#': continue
    a,t,n,ty=l.rstrip('\n').split('\t'); tt.setdefault(t,set()).add(a)
mech=json.load(open(S+'item14_chembl/mechanisms.json'))
famch=collections.defaultdict(set)
for r in mech: famch[r['target_chembl_id']]|={r['molecule_chembl_id'],r['parent_molecule_chembl_id']}
lig2ch={r['Ligand id']:r['ChEMBl ID'] for r in csv.DictReader(io.StringIO(open('data/raw/gtopdb_2026/ligand_id_mapping.csv').read().split('\n',1)[1]))}
I=list(csv.DictReader(io.StringIO(open('data/raw/gtopdb_2026/interactions.csv').read().split('\n',1)[1])))
out={}
for t in fam:
    acc=tt[t]; g=collections.defaultdict(lambda:collections.defaultdict(list))
    for r in I:
        if r['Target Species']!='Human': continue
        u=r['Target UniProt ID']
        if not u or '|' in u or u not in acc: continue
        if r['Affinity Median']: v=float(r['Affinity Median']); mid=False
        elif r['Affinity High'] and r['Affinity Low']: v=(float(r['Affinity High'])+float(r['Affinity Low']))/2; mid=True
        else: continue
        g[(r['Ligand ID'],r['Ligand'],r['Affinity Units'])][r['Target Gene Symbol']].append((v,mid,r['Original Affinity Relation'],set(x for x in r['PubMed ID'].split('|') if x)))
    rows=[]
    for (lid,name,unit),mem in g.items():
        if len(mem)<2: continue
        vals={k:st.median([x[0] for x in vs]) for k,vs in mem.items()}
        pms=[set().union(*[x[3] for x in vs]) for vs in mem.values()]
        common=set.intersection(*pms)
        rows.append(dict(lid=lid,name=name,unit=unit,vals=vals,spread=max(vals.values())-min(vals.values()),common=sorted(common),mid=any(x[1] for vs in mem.values() for x in vs),cens=any(x[2] not in('=','') for vs in mem.values() for x in vs),famrow=lig2ch.get(lid,'') in famch[t] and lig2ch.get(lid,'')!='',ch=lig2ch.get(lid,''),nrows={k:len(vs) for k,vs in mem.items()}))
    out[t]=rows
json.dump(out,open(D+'check_work/gt_mine.json','w'),indent=1)
def q(x):
    if not x: return 'n=0'
    if len(x)==1: return f'n=1, {x[0]:.2f}'
    qs=st.quantiles(x,n=4,method='inclusive'); return f'n={len(x)}, {st.median(x):.2f} ({qs[0]:.2f}-{qs[2]:.2f}), max {max(x):.2f}'
def q2(x): return 'n=0' if not x else f'n={len(x)}, {st.median(x):.2f} ({min(x):.2f}-{max(x):.2f})'
rep=open(D+'report.md').read().split('\n')
# summary table
ns=0;bad=0
for l in rep:
    m=re.match(r'\| (.*?) \((CHEMBL\d+)\) \| (\d+) \| (.*?) \| (.*?) \| (.*?) \|$',l)
    if not m: continue
    t=m.group(2); rows=out[t]; ns+=1
    mine=(q([round(a['spread'],2) for a in rows]),q2([round(a['spread'],2) for a in rows if a['famrow']]),q([round(a['spread'],2) for a in rows if a['common'] and not a['mid']]))
    theirs=(m.group(4),m.group(5),m.group(6))
    if mine!=theirs or int(m.group(3))!=len(tt[t]): bad+=1; print('SUMMARY DIFF',t,m.group(1),'\n  report',theirs,'\n  mine  ',mine)
print('summary rows',ns,'diff',bad)
# per-drug table
name2t={fam[t][0]:t for t in fam}
n=0;bad=0;arith=0
for l in rep:
    m=re.match(r'\| (.*?) \| (.*?) \(GtoPdb (\d+), (CHEMBL\d+)?\) \| (\w+) \| (.*?) \| ([\d.]+) \| (\d+) \| (.*?) \| (.*?) \|$',l)
    if not m: continue
    n+=1; t=name2t[m.group(1)]; lid=m.group(3); unit=m.group(5)
    vals={a.rsplit(' ',1)[0]:float(a.rsplit(' ',1)[1]) for a in m.group(6).split(', ')}
    sp=float(m.group(7))
    # arithmetic on displayed values
    d=round(max(vals.values())-min(vals.values()),2)
    if abs(d-sp)>0.0051 or int(m.group(8))!=len(vals): arith+=1; print('ARITH',m.group(2),unit,vals,'displayed spread',sp,'from displayed values',d)
    mm=[a for a in out[t] if a['lid']==lid and a['unit']==unit]
    if len(mm)!=1: bad+=1; print('NOT FOUND',l[:120]); continue
    a=mm[0]
    ok=all(abs(a['vals'].get(k,-99)-v)<=0.0051 for k,v in vals.items()) and len(a['vals'])==len(vals) and abs(a['spread']-sp)<=0.0051
    pm='PMID '+', '.join(a['common']) if a['common'] else 'none'
    fl=m.group(10)
    okf = (pm==m.group(9)) and (('midrange' in fl)==a['mid']) and (('censored' in fl)==a['cens']) and (('not a ChEMBL family-row drug' in fl)==(not a['famrow'])) and (a['ch']==(m.group(4) or ''))
    if not ok or not okf: bad+=1; print('ROW DIFF',m.group(2),unit,'\n  report',vals,sp,m.group(9),fl,'\n  mine',{k:round(v,3) for k,v in a['vals'].items()},round(a['spread'],3),pm,'mid',a['mid'],'cens',a['cens'],'famrow',a['famrow'],a['ch'])
print('per-drug rows',n,'diff',bad,'arith',arith)
# rows the report should list but does not: family-row drugs
listed=collections.Counter()
for t in out:
    print(t,fam[t][0],'famrow ligands',sum(a['famrow'] for a in out[t]))
