import re,sys,html
raw=open(sys.argv[1],encoding='utf-8',errors='replace').read()
raw=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',raw)
t=html.unescape(re.sub(r'<[^>]+>',' ',raw)); t=re.sub(r'\s+',' ',t)
print('LEN',len(t))
pat=re.compile(sys.argv[2])
seen=set()
for s in re.split(r'(?<=[.!?])\s+(?=[A-Z(\[])', t):
    if pat.search(s) and s not in seen and len(s)<1200:
        seen.add(s); print('-', s.strip())
