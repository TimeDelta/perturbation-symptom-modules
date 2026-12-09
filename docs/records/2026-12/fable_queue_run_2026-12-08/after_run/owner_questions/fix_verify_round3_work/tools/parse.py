"""parse.py SHEET : split the sheet into entries; print JSON of {num: {heading, section, question, fields}}."""
import re, sys, json
def parse(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    entries = {}; cur = None; sec = None; sub = None
    for i, l in enumerate(lines, 1):
        m2 = re.match(r'^## (\d+)\.', l)
        m3 = re.match(r'^### (\d+\.\d+)', l)
        m4 = re.match(r'^#### (\d+)\. (.*)$', l)
        if m2: sec = m2.group(1); sub = None; cur = None; continue
        if m3: sub = m3.group(1); cur = None; continue
        if m4:
            n = int(m4.group(1)); cur = {'num': n, 'heading': m4.group(2), 'section': sec, 'sub': sub, 'line': i, 'body': []}
            entries.setdefault(n, []).append(cur); continue
        if cur is not None: cur['body'].append(l)
    for n, lst in entries.items():
        for e in lst:
            body = e['body']
            q = [b[2:] if b.startswith('> ') else b[1:] for b in body if b.startswith('>')]
            e['question'] = '\n'.join(q)
            e['text'] = '\n'.join(body)
    return entries
if __name__ == '__main__':
    e = parse(sys.argv[1])
    print(json.dumps({k: v for k, v in e.items()}, indent=0)[:200])
