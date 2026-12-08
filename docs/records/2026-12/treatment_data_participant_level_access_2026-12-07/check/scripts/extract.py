import sys, os, json, subprocess, zipfile, re, html
from bs4 import BeautifulSoup
root, out = sys.argv[1], sys.argv[2]
idx = {}
for d, _, fs in os.walk(root):
    for f in fs:
        if f.endswith('.json'): continue
        p = os.path.join(d, f)
        meta = json.load(open(p + '.json')) if os.path.exists(p + '.json') else {}
        raw = open(p, 'rb').read()
        if raw[:4] == b'%PDF':
            t = subprocess.run(['pdftotext', p, '-'], capture_output=True).stdout.decode('utf8', 'replace')
        elif raw[:2] == b'PK':
            z = zipfile.ZipFile(p)
            x = z.read('word/document.xml').decode('utf8')
            x = re.sub(r'</w:p>', '\n', x)
            t = html.unescape(re.sub(r'<[^>]+>', '', x))
        elif f.endswith('.html'):
            t = BeautifulSoup(raw, 'html.parser').get_text(' ')
        else:
            t = raw.decode('utf8', 'replace')
        name = os.path.relpath(p, root).replace('/', '__') + '.txt'
        open(os.path.join(out, name), 'w').write(t)
        idx[name] = meta.get('address'), meta.get('requested_at'), meta.get('status_code'), meta.get('robots_file'), len(t)
for k, v in sorted(idx.items()): print(k, v)
