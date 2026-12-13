import json,csv,collections,re,sys
S='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/'
D=S+'fable_passes_2026-11-27/family_spread_p12/'
tt={}
for l in open('data/raw/chembl_37/chembl_uniprot_mapping.txt'):
    if l[0]=='#': continue
    acc,tid,name,typ=l.rstrip('\n').split('\t')
    tt.setdefault(tid,{'name':name,'type':typ,'acc':[]})['acc'].append(acc)
mech=json.load(open(S+'item14_chembl/mechanisms.json'))
lines=open('data/raw/gtopdb_2026/ligand_id_mapping.csv').read().split('\n',1)[1]
import io
cid2=collections.defaultdict(set); nm2=collections.defaultdict(set)
for r in csv.DictReader(io.StringIO(lines)):
    ch=r['ChEMBl ID']
    if not ch: continue
    for c in re.split(r'[|;, ]+',r['PubChem CID']):
        if c: cid2[c].add(ch)
    nm2[r['Name'].lower()].add(ch)
for r in csv.DictReader(open('configs/chembl_parent_corrections.csv')):
    cid2[r['pubchem_cid']].add(r['correct_parent_chembl_id'])
    for x in r['cache_chembl_ids'].split(';'):
        if x: cid2[r['pubchem_cid']].add(x)
bym=collections.defaultdict(dict)
for r in mech:
    bym[r['molecule_chembl_id']][r['mec_id']]=r; bym[r['parent_molecule_chembl_id']][r['mec_id']]=r
rows=[x for x in csv.DictReader(open('configs/centrally_acting_drugs.csv')) if x['already_admitted']=='True' or x['verdict']=='admitted']
print('proxy rows',len(rows), 'distinct drug names',len({x['drug'] for x in rows}))
pid=collections.Counter(x['perturbation_id'][:4] for x in rows); print(pid)
MULTI={'PROTEIN FAMILY','PROTEIN COMPLEX GROUP','PROTEIN COMPLEX','SELECTIVITY GROUP'}
fam=collections.defaultdict(set); unm=[]; anyf=set(); allf=set(); notin=collections.Counter()
for x in rows:
    p=x['perturbation_id']; chs=set()
    m=re.fullmatch(r'CID1(\d+)',p)
    if m: chs|=cid2.get(str(int(m.group(1))),set())
    chs|=nm2.get(x['drug'].lower(),set())
    if not chs: unm.append(x['drug']); continue
    mr={}
    for c in chs: mr.update(bym.get(c,{}))
    if not mr: continue
    ty=[]
    for r in mr.values():
        t=r['target_chembl_id']
        if t not in tt: notin[t]+=1; ty.append('NA'); continue
        ty.append(tt[t]['type'])
        if tt[t]['type'] in MULTI: fam[t].add(x['drug'])
    if any(t in MULTI for t in ty): anyf.add(x['drug'])
    if all(t in MULTI for t in ty): allf.add(x['drug'])
print('unmapped',len(unm),sorted(unm)); print('any',len(anyf),'all',len(allf),'targets',len(fam)); print('mechanism targets absent from mapping file',dict(notin))
mine={t:(tt[t]['name'],tt[t]['type'],len(tt[t]['acc']),sorted(d)) for t,d in fam.items()}
# parse report table
rep={}
for l in open(D+'report.md'):
    m=re.match(r'\| (CHEMBL\d+) \| (.*?) \| (.*?) \| (\d+) \| (\d+) \| (.*?) \|$',l.strip())
    if m: rep[m.group(1)]=(m.group(2),m.group(3).split(' (')[0],int(m.group(4)),int(m.group(5)),[s.strip() for s in m.group(6).split(',')])
print('report rows',len(rep))
for t in sorted(set(rep)|set(mine)):
    a=rep.get(t); b=mine.get(t)
    if not a or not b: print('ONLY ONE SIDE',t,a,b); continue
    ok = a[0]==b[0] and a[1]==b[1] and a[2]==b[2] and a[3]==len(b[3]) and a[4]==b[3] and a[3]==len(a[4])
    if not ok: print('DIFF',t,a,b)
print('compared')
json.dump(mine,open(D+'check_work/famlist_mine.json','w'),indent=1)
