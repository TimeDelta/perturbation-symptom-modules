"""find.py FILE START END TEXT : report whether TEXT (whitespace-normalised) lies within lines START-END of FILE.
Pieces separated by ' ... ' are checked separately. Prints the line span of each piece found anywhere in the file."""
import re, sys
def norm(s):
    return re.sub(r'\s+', ' ', s).strip()
def spans(lines):
    # build normalised text with a map from char offset to line number
    buf = []; owner = []
    for i, l in enumerate(lines, 1):
        t = norm(l)
        if not t: continue
        if buf:
            buf.append(' '); owner.append(i)
        for ch in t:
            buf.append(ch); owner.append(i)
    return ''.join(buf), owner
def locate(text, piece):
    out = []; start = 0
    while True:
        k = text.find(piece, start)
        if k < 0: break
        out.append(k); start = k + 1
    return out
def main():
    f, a, b, q = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    lines = open(f, encoding='utf-8').read().split('\n')
    text, owner = spans(lines)
    pieces = [norm(p) for p in re.split(r'\s*(?:\.\.\.|\[\.\.\.\])\s*', q) if norm(p)]
    ok = True
    for p in pieces:
        hits = locate(text, p)
        where = [(owner[k], owner[k+len(p)-1]) for k in hits]
        inside = [w for w in where if w[0] >= a and w[1] <= b]
        status = 'IN' if inside else ('ELSEWHERE' if where else 'MISSING')
        if status != 'IN': ok = False
        print(f'{status:9} {where[:6]} :: {p[:110]}')
    print('ALL-IN' if ok else 'NOT-ALL-IN')
main()
