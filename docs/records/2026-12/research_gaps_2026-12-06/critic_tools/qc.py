import sys,os,re,html
G=sys.argv[1]
def norm(s):
    s=html.unescape(s)
    s=re.sub(r'<[^>]+>','',s)
    s=s.replace('\\n',' ').replace('\\"','"')
    s=re.sub(r'[‘’“”"\'`]','',s)
    s=re.sub(r'[‐-―]','-',s)
    s=re.sub(r'\s+',' ',s).lower()
    return s
quotes=[l.rstrip('\n') for l in open(sys.argv[2]) if l.strip()]
docs={}
for d in os.listdir(G):
    if d.startswith('pages_'):
        for r,_,fs in os.walk(os.path.join(G,d)):
            for f in fs:
                if f.endswith(('.txt','.json','.out','.xml','.html')):
                    p=os.path.join(r,f)
                    try: docs[p]=norm(open(p,errors='replace').read())
                    except Exception as e: pass
for q in quotes:
    nq=norm(q)
    hits=[p for p,t in docs.items() if nq in t]
    print(('FOUND %d'%len(hits)) if hits else 'MISSING', '|', q[:70], '|', ';'.join(h.replace(G+'/','') for h in hits[:3]))
