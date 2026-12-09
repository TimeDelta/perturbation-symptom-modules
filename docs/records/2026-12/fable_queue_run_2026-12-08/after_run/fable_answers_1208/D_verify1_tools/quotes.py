import re,sys,glob,os,unicodedata
ans=open(sys.argv[1]).read()
srcs={}
for p in sys.argv[2:]:
    for f in (glob.glob(p+'/*') if os.path.isdir(p) else [p]):
        if os.path.isfile(f) and not f.endswith('.json'):
            try: srcs[f]=open(f,errors='replace').read()
            except Exception as e: pass
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('−','-').replace('−','-').replace('`','').replace('**','').replace('*','')
    s=re.sub(r'\s+','',s)
    return s.lower()
N={f:norm(t) for f,t in srcs.items()}
a=re.sub(r'\n',' ',ans); idx=[m.start() for m in re.finditer('"',a)]
qs=[a[i+1:j] for i,j in zip(idx,idx[1:]) if j-i>12]
for q in qs:
    parts=[p for p in re.split(r'\s*\.\.\.\s*',q) if len(p)>8]
    for part in parts:
        n=norm(part)
        hits=[os.path.basename(f) for f,t in N.items() if n in t]
        print(('OK   ' if hits else 'MISS ')+part[:110]+' || '+','.join(hits[:4]))
