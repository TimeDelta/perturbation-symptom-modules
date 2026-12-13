import json,re,sys
sys.path.insert(0,sys.argv[1])
from pubmed_fields import PM
ep=json.load(open(sys.argv[2]))
def parse(path):
    out={}
    txt=open(path,encoding='utf-8').read()
    for m in re.finditer(r'@article\{(\w+),\n(.*?)\n\}\n',txt,re.S):
        f={}
        for line in m.group(2).split('\n'):
            mm=re.match(r'\s*(\w+)\s*=\s*\{(.*)\},?\s*$',line)
            f[mm.group(1)]=mm.group(2)
        out[m.group(1)]=f
    return out
dr={}
for p in sys.argv[3:]: dr.update(parse(p))
json.dump(dr,open(sys.argv[1]+'/../drafts_parsed.json','w'),indent=1,ensure_ascii=False)
def expand(pm,epp):
    a,b=pm.split('-') if '-' in pm else (pm,None)
    if b and len(b)<len(a): b=a[:len(a)-len(b)]+b
    return a+('-'+b if b else '')
for k,f in dr.items():
    p=f['pmid']; pm=PM[p]; e=ep[p]; diffs=[]
    pa=[tuple(x.split('|')) for x in pm[0].split(';')]
    ea=[(a[0],a[1]) for a in e['authors']]
    da=[tuple(s.strip() for s in x.split(',',1)) for x in f['author'].split(' and ')]
    if pa!=ea: diffs.append(f'authors PM({len(pa)}) vs EPMC({len(ea)})')
    if pa!=da: diffs.append(f'authors PM({len(pa)}) vs draft({len(da)})')
    for name,pv,ev,dv in [('journal',pm[1],e['journal'],f['journal']),('year',pm[2],str(e['year']),f['year']),('volume',pm[3],e['volume'],f['volume']),('issue',pm[4],e['issue'],f.get('number') or None),('doi',pm[6],e['doi'],f['doi']),('pmc',pm[7],e['pmcid'],f.get('pmcid'))]:
        if not (pv==ev==dv): diffs.append(f'{name}: PM {pv!r} EPMC {ev!r} draft {dv!r}')
    pp=expand(pm[5],e['pages']) if pm[5] else None
    if not (pp==e['pages']==f['pages']): diffs.append(f"pages: PM {pm[5]!r} EPMC {e['pages']!r} draft {f['pages']!r}")
    print(k,p,'OK' if not diffs else diffs)
