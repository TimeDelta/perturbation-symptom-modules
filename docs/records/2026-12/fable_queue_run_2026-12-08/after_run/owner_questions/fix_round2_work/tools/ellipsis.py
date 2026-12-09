"""Classify each '...' in the sheet (not inside '[...]') as the record's own or this sheet's cut.
A '...' is the record's own when the text around it, joined by '...', occurs in some record file (whitespace
normalised); a cut when the text before and after occur but not joined. Usage: python -I ellipsis.py SHEET RECDIR I21 REPO"""
import re, sys, glob, os
SHEET, RECDIR, I21, REPO = sys.argv[1:5]
def norm(t): return ' '.join(t.split())
texts = []
for p in sorted(glob.glob(os.path.join(RECDIR, '**', '*.md'), recursive=True)):
    if os.path.basename(p).startswith('item21_9151_transmitter_calcium_changes_2026-12-08.md'): continue
    texts.append((p, norm(open(p, encoding='utf-8').read())))
texts.append((I21, norm(open(I21, encoding='utf-8').read())))
for extra in ['docs/open_decisions.md', 'CLAUDE.md']:
    texts.append((extra, norm(open(os.path.join(REPO, extra), encoding='utf-8').read())))
ALL = '\n'.join(t for _, t in texts)
lines = open(SHEET, encoding='utf-8').read().split('\n')
cur = None
for ln_no, ln in enumerate(lines, 1):
    m = re.match(r'^#### (\d+)\. ', ln)
    if m: cur = int(m.group(1))
    elif re.match(r'^#{1,3} ', ln): cur = None
    for m in re.finditer(r'\.\.\.', ln):
        a, b = m.start(), m.end()
        if ln[max(0, a-1):a] == '[' and ln[b:b+1] == ']': continue
        before = ln[max(0, a-40):a]; after = ln[b:b+40]
        # trim at a quotation mark
        if '"' in before: before = before[before.rfind('"')+1:]
        if '"' in after: after = after[:after.find('"')]
        bn, an = norm(before), norm(after)
        found_join = False
        for k in range(min(len(bn), 25), 3, -1):
            pass
        cands = [bn[-25:] + '...' + (' ' if after.startswith(' ') else '') + an[:25],
                 bn[-25:] + ' ...' + (' ' if after.startswith(' ') else '') + an[:25],
                 bn[-25:] + '... ' + an[:25], bn[-25:].rstrip() + ' ... ' + an[:25]]
        j = any(c.strip() and c in ALL for c in cands)
        bok = len(bn) >= 6 and bn[-20:].strip() in ALL
        aok = len(an) >= 6 and an[:20].strip() in ALL
        cls = 'RECORD' if j else ('CUT' if (bok or aok) else 'UNKNOWN')
        print(f'{cls}\tl.{ln_no}\tNo.{cur}\t{bn[-30:]!r} ... {an[:30]!r}')
