"""For every question block of the sheet, split it into quoted pieces and look for each in the record family's files.
Report pieces found only when emphasis (** * `) is stripped, and pieces not found at all."""
import re, sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from parse import parse
SHEET, RECDIR, I21 = sys.argv[1], sys.argv[2], sys.argv[3]
def norm(t):
    return ' '.join(t.split())
def load(paths):
    out = []
    for p in paths:
        lines = open(p, encoding='utf-8').read().split('\n')
        out.append(norm(' '.join(l.strip() for l in lines)))
    return ' \n '.join(out)
def strip_emph(t):
    return t.replace('**', '').replace('`', '').replace('*', '')
LABEL = re.compile(r'(?:^|(?<=" )|(?<=\. )|(?<=; ))((?:Section|Head|Recheck|Check|Lines?|Record|Short answer|The record|Item|Question|Round|Sections|Table|Step|Point|Part|Brief|Summary|Section)[^"\n]{0,120}?\((?:lines?|l\.|line)[^)]*\)[^":]{0,60}): "')
fam_cache = {}
def family(name):
    if name in fam_cache: return fam_cache[name]
    if name.startswith('item21_9151'):
        paths = [I21] + sorted(glob.glob(os.path.join(RECDIR, name + '.*.md')))
    else:
        paths = sorted(glob.glob(os.path.join(RECDIR, name + '*.md'))) + sorted(glob.glob(os.path.join(RECDIR, name, '**', '*.md'), recursive=True))
    t = load(paths); fam_cache[name] = (t, strip_emph(t), paths)
    return fam_cache[name]
for e in parse(SHEET):
    m = re.search(r'Record: `([^`]+)`', '\n'.join(e['body']))
    name = m.group(1)
    text, stext, paths = family(name)
    block = norm(' '.join(l[1:].strip() for l in e['q']))
    labs = list(LABEL.finditer(block))
    if labs:
        pieces = []
        for i, mm in enumerate(labs):
            start = mm.end(); end = labs[i+1].start() if i+1 < len(labs) else len(block)
            p = block[start:end].rstrip()
            if p.endswith('"'): p = p[:-1]
            pieces.append(p)
    else:
        pieces = [block]
    for p in pieces:
        for sub in re.split(r'\s*\.\.\.\s*|\s*\[\.\.\.\]\s*|"; "', p):
            sub = sub.strip().strip('"').strip()
            if len(sub) < 8: continue
            if sub in text: continue
            if strip_emph(sub) in stext:
                print('EMPH', e['n'], repr(sub[:150]))
            else:
                print('MISS', e['n'], repr(sub[:200]))
