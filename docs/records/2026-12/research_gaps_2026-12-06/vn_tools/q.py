import sys,os,re,json,unicodedata,glob
G=sys.argv[1]
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('\\"','"').replace('\\n',' ')
    s=re.sub(r'[‘’“”"\'`]','',s)
    s=re.sub(r'[‐-―-]','-',s)
    s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'\s+',' ',s).lower()
    return s
files={}
for p in glob.glob(G+'/pages_nosology/**/*',recursive=True):
    if os.path.isfile(p):
        try: files[os.path.relpath(p,G)]=norm(open(p,errors='replace').read())
        except Exception as e: pass
quotes=[l.rstrip('\n') for l in open(sys.argv[2]) if l.strip()]
for q in quotes:
    tag,_,text=q.partition('\t')
    parts=[norm(x).strip() for x in text.split(' ... ')]
    hits=None
    for part in parts:
        h={f for f,t in files.items() if part in t}
        hits=h if hits is None else hits&h
    print(('OK  ' if hits else 'MISS'),tag,'|',text[:70],'|',sorted(hits)[:3])
