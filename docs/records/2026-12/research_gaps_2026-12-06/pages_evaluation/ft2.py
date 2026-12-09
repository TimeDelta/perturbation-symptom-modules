# saves each article of a PubMed connector full-text result file as pages_evaluation/<PMCID>.txt (overwrites a Europe PMC copy of the same id only if absent)
import json,sys,os,textwrap,hashlib
P=os.path.dirname(os.path.abspath(__file__))+'/'
for f in sys.argv[1:]:
    for a in json.load(open(f))['articles']:
        i=a['identifiers']; pmc=i.get('pmcid'); out=P+pmc+'.txt'
        if os.path.exists(out): print(pmc,'exists, kept'); continue
        t=f"SOURCE: PubMed connector full-text tool, read 6 December 2026\nPMCID: {pmc} PMID: {i.get('pmid')} DOI: {a.get('doi')}\nTITLE: {a.get('title')}\n\nABSTRACT\n{a.get('abstract')}\n\nFULL TEXT\n{a.get('full_text')}"
        t='\n'.join(textwrap.fill(l,200) if len(l)>200 else l for l in t.split('\n'))
        open(out,'w').write(t); print(pmc,i.get('pmid'),len(t),hashlib.sha256(t.encode()).hexdigest()[:16],(a.get('title') or '')[:70])
