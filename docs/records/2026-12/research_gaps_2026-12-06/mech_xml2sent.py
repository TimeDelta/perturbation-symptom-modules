import sys,re,html
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
t=re.sub(r'<ref-list.*?</ref-list>','',t,flags=re.S)
t=re.sub(r'<xref[^>]*>.*?</xref>','',t,flags=re.S)
t=re.sub(r'<(title|p|sec|abstract|caption)[^>]*>',' \n',t)
t=re.sub(r'<[^>]+>','',t); t=html.unescape(t); t=re.sub(r'[ \t]+',' ',t)
n=0
for para in t.split('\n'):
    para=para.strip()
    if not para: continue
    for s in re.split(r'(?<=[.!?])\s+(?=[A-Z(])',para):
        print(f"[{n}] {s.strip()}"); n+=1
