"""sweep.py SHEET RECDIR ITEM21_FEE : for each question block, report tokens not covered by any 6-token window found
in the record family (record, check, recheck, files in the record's folder). Straight double quotes are removed on
both sides; emphasis marks and backticks are kept, so a dropped mark shows as an uncovered token."""
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(__file__))
from parse import parse
sheet, recdir, item21 = sys.argv[1:4]
K = 6
def toks(s):
    s = s.replace('"', ' ').replace('“', ' ').replace('”', ' ')
    return s.split()
def family(name):
    files = [f for f in glob.glob(os.path.join(recdir, name + '*.md'))]
    files += glob.glob(os.path.join(recdir, name, '**', '*.md'), recursive=True)
    texts = []
    for f in files:
        if name.startswith('item21_9151') and os.path.basename(f) == name + '.md':
            f = item21
        texts.append(open(f, encoding='utf-8').read())
    return texts
cache = {}
def grams(name):
    if name in cache: return cache[name]
    g = set()
    for t in family(name):
        tk = toks(t)
        for i in range(len(tk) - K + 1):
            g.add(tuple(tk[i:i+K]))
    cache[name] = g; return g
e = parse(sheet)
for n in sorted(e):
    v = e[n][0]
    m = re.search(r'Record: `([^`]+)`', v['text'])
    name = m.group(1)
    g = grams(name)
    tk = toks(v['question'])
    cov = [False] * len(tk)
    for i in range(len(tk) - K + 1):
        if tuple(tk[i:i+K]) in g:
            for j in range(i, i+K): cov[j] = True
    # group uncovered runs
    runs = []; cur = []
    for t, c in zip(tk, cov):
        if not c: cur.append(t)
        elif cur: runs.append(' '.join(cur)); cur = []
    if cur: runs.append(' '.join(cur))
    if runs:
        print(f'{n}: ' + ' || '.join(runs))
