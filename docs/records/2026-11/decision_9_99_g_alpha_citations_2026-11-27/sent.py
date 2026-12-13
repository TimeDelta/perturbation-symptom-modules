import re,sys,html
raw=open(sys.argv[1],encoding='utf-8',errors='replace').read()
raw=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',raw)
i=raw.find('<section class="body')
t=html.unescape(re.sub(r'<[^>]+>',' ',raw)); t=re.sub(r'\s+',' ',t)
j=t.find('References'); 
pat=re.compile(sys.argv[2])
seen=set()
for s in re.split(r'(?<=[.!?])\s+(?=[A-Z(])', t):
    if pat.search(s) and s not in seen and len(s)<1500:
        seen.add(s); print('-', s.strip())
