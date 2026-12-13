"""Split a saved Consensus get_full_text result into one file per paper. argv: source, outdir, name1 name2 ..."""
import sys, re, hashlib
src, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]
t = open(src, encoding='utf-8').read()
parts = re.split(r'(?m)^(?=w:[0-9a-f-]{36} \(DOI)', t)
parts = [p for p in parts if p.strip()]
for p, n in zip(parts, names):
    head = p.split('\n', 1)[0]
    open(f'{out}/{n}.txt', 'w', encoding='utf-8').write(p)
    print(n, len(p), hashlib.sha256(p.encode()).hexdigest()[:16], '|', head[:150])
