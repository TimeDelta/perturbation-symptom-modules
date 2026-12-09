"""Print the sentences of a saved page that match a regular expression. Usage: sent.py <file> <regex> [max]"""
import re, sys, html
p, rx = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 40
t = open(p, encoding='utf-8', errors='replace').read()
if p.endswith('.html'):
    t = re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
t = re.sub(r'\s+', ' ', t)
print('chars', len(t))
ss = re.split(r'(?<=[.!?])\s+(?=[A-Z(\[])', t)
n = 0
for i, s in enumerate(ss):
    if re.search(rx, s, re.I):
        n += 1
        print(f'[{i}] {s[:900]}')
        if n >= mx: break
print('matches', n)
