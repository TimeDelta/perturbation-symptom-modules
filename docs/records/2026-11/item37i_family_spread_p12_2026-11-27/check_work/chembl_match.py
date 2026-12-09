import json,csv,io,re,collections,math
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/'
M=json.load(open(D+'check_work/gt_mine.json')); fam=json.load(open(D+'check_work/famlist_mine.json'))
I=list(csv.DictReader(io.StringIO(open('data/raw/gtopdb_2026/interactions.csv').read().split('\n',1)[1])))
g2u={r['Target Gene Symbol']:r['Target UniProt ID'] for r in I if r['Target Species']=='Human' and '|' not in r['Target UniProt ID']}
u2t={}
for l in open('data/raw/chembl_37/chembl_uniprot_mapping.txt'):
    if l[0]=='#': continue
    a,t,n,ty=l.rstrip('\n').split('\t')
    if ty=='SINGLE PROTEIN': u2t[a]=t
rep=open(D+'report.md').read().split('\n'); name2t={fam[t][0]:t for t in fam}
res=[]
for l in rep:
    m=re.match(r'\| (.*?) \| (.*?) \(GtoPdb (\d+), (CHEMBL\d+)?\) \| (\w+) \| (.*?) \| ([\d.]+) \| (\d+) \| (.*?) \| (.*?) \|$',l)
    if not m or not m.group(4): continue
    t=name2t[m.group(1)]; ch=m.group(4); unit=m.group(5); st={'pKi':'Ki','pIC50':'IC50','pKd':'Kd','pEC50':'EC50','pKB':'Kb'}[unit]
    vals={a.rsplit(' ',1)[0]:float(a.rsplit(' ',1)[1]) for a in m.group(6).split(', ')}
    H=json.load(open(D+'work/chembl_act_%s.json'%t))
    recs=[r for r in H['records'] if ch in (r['molecule_chembl_id'],r['parent_molecule_chembl_id']) and r['standard_type']==st]
    bydoc=collections.defaultdict(lambda:collections.defaultdict(list))
    for r in recs:
        if r['standard_value'] is None or r['standard_units']!='nM': continue
        p=9-math.log10(float(r['standard_value'])) if float(r['standard_value'])>0 else None
        bydoc[r['document_chembl_id']][r['target_chembl_id']].append((p,r))
    best=None
    for doc,bt in bydoc.items():
        hit=[]
        for g,v in vals.items():
            tc=u2t.get(g2u.get(g,''))
            c=[(abs(p-v),p,r) for p,r in bt.get(tc,[]) if p is not None]
            if c:
                c.sort(key=lambda z:z[0])
                if c[0][0]<=0.06: hit.append((g,v,c[0][1],c[0][2]))
        if best is None or len(hit)>len(best[1]): best=(doc,hit)
    res.append((m.group(1),m.group(2),unit,vals,float(m.group(7)),m.group(9),len(recs),best))
n_all=0;n_part=0
out=[]
for famn,drug,unit,vals,sp,pm,nrec,best in res:
    k=len(best[1]) if best else 0
    tag='ALL' if k==len(vals) else ('PART' if k else 'NONE')
    if tag=='ALL':
        n_all+=1
        ps=[h[2] for h in best[1]]
        s=f"{tag} | {famn} | {drug} | {unit} | GtoPdb spread {sp:.2f} | ChEMBL doc {best[0]} ({best[1][0][3]['document_journal']} {best[1][0][3]['document_year']}) spread {max(ps)-min(ps):.2f} | "+'; '.join(f"{g}: GtoPdb {v:.2f}, ChEMBL {h[3]['standard_relation']}{h[3]['standard_value']} nM = {p:.2f}, activity {h[3]['activity_id']}, assay {h[3]['assay_chembl_id']}" for g,v,p,_ in [(h[0],h[1],h[2],0) for h in best[1]] for h in [x for x in best[1] if x[0]==g])
    else:
        if k: n_part+=1
        s=f"{tag} | {famn} | {drug} | {unit} | ChEMBL records of that type in harvest: {nrec}"+(f" | partial doc {best[0]}: "+'; '.join(f"{h[0]} {h[1]:.2f}~{h[2]:.2f} act {h[3]['activity_id']} assay {h[3]['assay_chembl_id']}" for h in best[1]) if k else '')
    out.append(s)
open(D+'check_work/chembl_match_output.txt','w').write('\n'.join(out)+'\n')
print(len(res),'rows; all members matched in one ChEMBL document:',n_all,'partial:',n_part)
for s in out:
    if s.startswith('ALL'): print(s[:900])
