import sys, json, re
j = json.load(open(sys.argv[1])); r = j['results'][0]
print('set_id', r.get('set_id'), 'effective', r.get('effective_time'), 'version', r.get('version'))
print('mfr', r['openfda'].get('manufacturer_name'), 'appl', r['openfda'].get('application_number'))
print('disclaimer:', j['meta'].get('disclaimer','')[:300]); print('license:', j['meta'].get('license'))
pat = re.compile(sys.argv[2], re.I)
for k, v in r.items():
    if isinstance(v, list) and v and isinstance(v[0], str) and 'table' not in k:
        for s in re.split(r'(?<=[.;])\s+', ' '.join(v)):
            if pat.search(s): print('[%s] %s' % (k, s[:420]))
