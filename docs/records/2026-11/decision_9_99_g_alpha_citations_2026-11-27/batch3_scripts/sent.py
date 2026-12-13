"""Prints the sentences of a saved page that match a pattern. Usage: python -I sent.py <page> <regex> [maxlen]"""
import re,sys,html
raw=open(sys.argv[1],encoding='utf-8',errors='replace').read()
raw=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',raw)
t=html.unescape(re.sub(r'<[^>]+>',' ',raw)); t=re.sub(r'\s+',' ',t)
pat=re.compile(sys.argv[2]); mx=int(sys.argv[3]) if len(sys.argv)>3 else 1200
seen=set()
for s in re.split(r'(?<=[.!?])\s+(?=[A-Z(])', t):
    if pat.search(s) and s not in seen and len(s)<mx:
        seen.add(s); print('-', s.strip())
