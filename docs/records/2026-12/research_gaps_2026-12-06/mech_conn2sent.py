import sys,json,re,hashlib
F=sys.argv[1]
for f in sys.argv[2:]:
    j=json.load(open(f))
    for a in j['articles']:
        ids=a.get('identifiers',{}); pmc=ids.get('pmcid') or ids.get('pmc') or 'unknown'
        ft=a.get('full_text') or ''
        if not isinstance(ft,str): ft=json.dumps(ft)
        head=f"SOURCE: PubMed connector full-text tool, read 6 December 2026\nPMCID: {pmc} PMID: {ids.get('pmid')} DOI: {a.get('doi')}\nTITLE: {a.get('title')}\n\nABSTRACT\n{a.get('abstract')}\n\nFULL TEXT\n"
        raw=head+ft
        open(f"{F}/{pmc}.connector.txt",'w').write(raw)
        n=0; out=[]
        for para in raw.split('\n'):
            para=para.strip()
            if not para: continue
            for s in re.split(r'(?<=[.!?])\s+(?=[A-Z(])',para):
                out.append(f"[{n}] {s.strip()}"); n+=1
        open(f"{F}/{pmc}.sent.txt",'w').write('\n'.join(out)+'\n')
        print(pmc, ids.get('pmid'), len(ft), hashlib.sha256(raw.encode()).hexdigest()[:16], (a.get('title') or '')[:60])
