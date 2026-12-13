"""Sentence search with Unicode normalisation. argv: file, regex, [max], [min sentence index]"""
import re, sys, unicodedata
t = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', open(sys.argv[1], encoding='utf-8', errors='replace').read()))
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 40
lo = int(sys.argv[4]) if len(sys.argv) > 4 else 0
ss = re.split(r'(?<=[.!?])\s+(?=[A-Z(\[])', t)
print('chars', len(t), 'sentences', len(ss)); n = 0
for i, s in enumerate(ss):
    if i >= lo and re.search(sys.argv[2], s, re.I):
        n += 1; print(f'[{i}] {s[:800]}')
        if n >= mx: break
