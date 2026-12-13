import re, sys
pat = re.compile(r"licen[cs]e|\btdm\b|text.and.data.mining|unverified|CC[ -]BY|creative ?commons|copyright|all rights reserved|open access|crossref.{0,40}(no|holds)", re.I)
path = sys.argv[1]
w = int(sys.argv[2]) if len(sys.argv) > 2 else 250
for i, line in enumerate(open(path, encoding="utf-8"), 1):
    ms = list(pat.finditer(line))
    if not ms: continue
    if len(line) <= 2*w+100:
        print(f"--- L{i}: {line.rstrip()}")
        continue
    # merge windows
    spans = []
    for m in ms:
        a, b = max(0, m.start()-w), min(len(line), m.end()+w)
        if spans and a <= spans[-1][1]: spans[-1][1] = max(spans[-1][1], b)
        else: spans.append([a, b])
    print(f"--- L{i} (len {len(line)}):")
    for a, b in spans:
        print(f"   ...{line[a:b].rstrip()}...")
