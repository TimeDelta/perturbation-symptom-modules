"""List every [bracketed] piece inside a question block of the sheet and say whether the record family holds it."""
import re, sys, glob, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'fix_verify_round1_work', 'tools'))
from parse import parse
SHEET, RECDIR, I21 = sys.argv[1:4]
def norm(t): return ' '.join(t.split())
def fam(name):
    if name.startswith('item21_9151'):
        paths = [I21] + sorted(glob.glob(os.path.join(RECDIR, name + '.*.md')))
    else:
        paths = sorted(glob.glob(os.path.join(RECDIR, name + '*.md')))
    return ' '.join(norm(open(p, encoding='utf-8').read()) for p in paths)
for e in parse(SHEET):
    name = re.search(r'Record: `([^`]+)`', '\n'.join(e['body'])).group(1)
    B = norm(' '.join(l[1:].strip() for l in e['q']))
    for m in re.finditer(r'\[[^\]]*\]', B):
        s = m.group(0)
        if s.startswith('[') and '](' in B[m.start():m.end()+2]: pass
        ok = s in fam(name)
        print('REC ' if ok else 'NOT ', e['n'], s[:100])
