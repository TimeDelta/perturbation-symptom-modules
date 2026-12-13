"""Emphasis comparison by maximal common runs. For each question block, strip * and ` from both the block and the
record family's text; find maximal runs (>= MINLEN chars) of the block that occur in the record; widen each run on
both sides over adjacent emphasis markers; compare the marker counts in the sheet's span and the record's span."""
import re, sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from parse import parse
SHEET, RECDIR, I21 = sys.argv[1], sys.argv[2], sys.argv[3]
MINLEN = 14
MARK = set('*`')
def norm(t): return ' '.join(t.split())
def strip_map(t):
    out = []; mp = []
    for i, c in enumerate(t):
        if c in MARK: continue
        out.append(c); mp.append(i)
    return ''.join(out), mp
fam = {}
def family(name):
    if name in fam: return fam[name]
    if name.startswith('item21_9151'):
        paths = [I21] + sorted(glob.glob(os.path.join(RECDIR, name + '.*.md')))
    else:
        paths = [os.path.join(RECDIR, name + '.md')] + [p for p in sorted(glob.glob(os.path.join(RECDIR, name + '*.md'))) if not p.endswith(name + '.md')] + sorted(glob.glob(os.path.join(RECDIR, name, '**', '*.md'), recursive=True))
    t = ' \n '.join(norm(' '.join(l.strip() for l in open(p, encoding='utf-8').read().split('\n'))) for p in paths)
    s, mp = strip_map(t)
    fam[name] = (t, s, mp); return fam[name]
def widen(t, a, b):
    while a > 0 and t[a-1] in MARK: a -= 1
    while b < len(t) and t[b] in MARK: b += 1
    return a, b
def counts(x): return (x.count('**'), x.replace('**', '').count('*'), x.count('`'))
for e in parse(SHEET):
    name = re.search(r'Record: `([^`]+)`', '\n'.join(e['body'])).group(1)
    R, Rs, Rm = family(name)
    B = norm(' '.join(l[1:].strip() for l in e['q']))
    Bs, Bm = strip_map(B)
    i = 0
    while i < len(Bs):
        lo, hi = 0, len(Bs) - i
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if Rs.find(Bs[i:i+mid]) >= 0: lo = mid
            else: hi = mid - 1
        if lo >= MINLEN:
            sa, sb = widen(B, Bm[i], Bm[i+lo-1] + 1)
            ss = B[sa:sb]
            k = Rs.find(Bs[i:i+lo]); anyok = False; first = None
            while k >= 0:
                ra, rb = widen(R, Rm[k], Rm[k+lo-1] + 1)
                if first is None: first = R[ra:rb]
                if counts(R[ra:rb]) == counts(ss): anyok = True; break
                k = Rs.find(Bs[i:i+lo], k+1)
            rs = first
            if not anyok:
                print('N%d' % e['n'], 'sheet', counts(ss), 'record', counts(rs))
                print('   SHEET :', ss[:220])
                print('   RECORD:', rs[:220])
            i += lo
        else:
            i += 1
