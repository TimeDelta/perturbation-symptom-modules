import re, sys, json
def parse(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    entries = []; cur = None; sec = None; sub = None
    for i, ln in enumerate(lines, 1):
        m = re.match(r'^## (\d+)\. ', ln)
        if m: sec = int(m.group(1)); sub = None
        m = re.match(r'^### (\d+\.\d+) ', ln)
        if m: sub = m.group(1)
        m = re.match(r'^#### (\d+)\. (.*)$', ln)
        if m:
            cur = {'n': int(m.group(1)), 'head': m.group(2), 'line': i, 'sec': sec, 'sub': sub, 'body': []}
            entries.append(cur); continue
        if re.match(r'^#{1,3} ', ln):
            cur = None; continue
        if cur is not None:
            cur['body'].append(ln)
    for e in entries:
        q = []; inq = False
        for ln in e['body']:
            if ln.startswith('Question:'): inq = True; continue
            if inq and ln.startswith('- **'): break
            if inq and ln.startswith('>'): q.append(ln)
        e['q'] = q
    return entries
if __name__ == '__main__':
    es = parse(sys.argv[1])
    print(len(es))
    for e in es:
        print(e['n'], e['sec'], e['sub'], e['line'], e['head'][:70])
