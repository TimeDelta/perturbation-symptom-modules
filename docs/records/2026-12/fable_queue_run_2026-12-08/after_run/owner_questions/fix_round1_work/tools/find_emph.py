"""For each piece of a quotation that differs from its record only by emphasis marks, print the record's own text."""
import re, os, sys, json
CW = sys.argv[1]
sys.path.insert(0, CW); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_entries import load
from qlib import norm, corpus
entries, E = load()
ids = sys.argv[2].split(',')
for i in ids:
    e = E[i]
    full = norm(corpus(e['record']))
    q = norm(e['question_verbatim'])
    for p in re.split(r'"|\.\.\.', q):
        p = p.strip()
        if len(p) < 25 or p in full: continue
        core = norm(p, False)
        pat = r'[*`]*'.join(re.escape(c) for c in core)
        m = re.search(pat, full)
        if m:
            print(i, '\n  SHEET :', p, '\n  RECORD:', m.group(0), '\n')
