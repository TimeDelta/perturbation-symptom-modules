"""Check every question block of the sheet against its record family, emphasis marks kept.
A block is split at its labels (text ending in ': "' that names lines); each piece, with its closing quotation mark
removed, must occur in the record family (whitespace normalised). A block without labels must occur whole.
Usage: python -I qcheck.py SHEET RECDIR I21"""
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
    return '\n'.join(norm(open(p, encoding='utf-8').read()) for p in paths)
LAB = re.compile(r'(?:^|(?<=" )|(?<=\. )|(?<=; )|(?<=": ))'
                 r'((?:[A-Z](?:[^"]|"[^"]{1,60}")*?)?(?:\((?:lines?|l\.|line)[^)]*\)|\b(?:[Ll]ines?|line) \d+(?:-\d+)?(?: and \d+(?:-\d+)?)?)'
                 r'(?:[^"]{0,80}?|, after "[^"]*" \([^)]*\)))(: ")')
bad = 0; n_pieces = 0
for e in parse(SHEET):
    name = re.search(r'Record: `([^`]+)`', '\n'.join(e['body'])).group(1)
    F = fam(name)
    blk = []; inq = False
    for l in e['body']:
        if l.startswith('Question:'): inq = True; continue
        if inq and l.startswith('>'): blk.append(l[1:].strip()); continue
        if inq and blk: break
    B = norm(' '.join(blk))
    labs = list(LAB.finditer(B))
    if not labs:
        pieces = [B[1:-1] if B.startswith('"') and B.endswith('"') and B.count('"') % 2 == 0 and B[1:-1] not in F else B]
    else:
        assert labs[0].start() == 0, (e['n'], B[:80])
        pieces = []
        for k, m in enumerate(labs):
            end = labs[k + 1].start() if k + 1 < len(labs) else len(B)
            p = B[m.end():end].rstrip()
            p = re.sub(r'"[.;]?$', '', p)
            pieces.append(p)
    for p in pieces:
        n_pieces += 1
        if p not in F:
            bad += 1
            print('MISS', e['n'], repr(p[:160]))
print('pieces', n_pieces, 'missing', bad)
