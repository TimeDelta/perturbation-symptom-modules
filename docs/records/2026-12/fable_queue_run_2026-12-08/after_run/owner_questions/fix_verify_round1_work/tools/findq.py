"""Find a quoted string in a record file, whitespace-normalised; print the line range(s) where it occurs.
Usage: python -I findq.py <record path> <quote-file>   (quote-file holds one quotation per block separated by lines '----')
'...' in a quotation is treated as a gap (each piece must occur in order, within 2000 characters)."""
import re, sys
path, qfile = sys.argv[1], sys.argv[2]
lines = open(path, encoding='utf-8').read().split('\n')
text = ''
starts = []  # char offset -> line number
for i, ln in enumerate(lines, 1):
    s = ln.strip()
    if not s:
        text += '\n'  # paragraph break kept as newline
        continue
    if text and not text.endswith('\n'):
        text += ' '
    starts.append((len(text), i))
    text += s
def line_of(off):
    ln = 1
    for o, i in starts:
        if o <= off:
            ln = i
        else:
            break
    return ln
for q in open(qfile, encoding='utf-8').read().split('\n----\n'):
    q = ' '.join(q.split())
    if not q:
        continue
    pieces = [p.strip() for p in q.split('...') if p.strip()]
    pos = 0; ok = True; first = None; last = None
    for p in pieces:
        k = text.find(p, pos)
        if k < 0 or (first is not None and k - pos > 2000):
            ok = False
            # try to locate longest prefix
            lo, hi = 0, len(p)
            while lo < hi:
                mid = (lo + hi + 1)//2
                if text.find(p[:mid], pos) >= 0: lo = mid
                else: hi = mid - 1
            print('NOT FOUND piece:', repr(p[:120]), '| longest found prefix len', lo, 'of', len(p), '| next chars:', repr(p[lo:lo+60]))
            break
        if first is None: first = k
        last = k + len(p) - 1
        pos = k + len(p)
    if ok:
        print('FOUND lines %d-%d:' % (line_of(first), line_of(last)), q[:100])
