import sys, json
sys.path.insert(0, sys.argv[1])
from common import F, W
import entries1, entries2, entries3, entries4, entries5, entries6, entries7
from entries1 import E
root = sys.argv[2]
cache = {}
out = []; problems = []
for e in E:
    path = F[e['fk']]
    if path not in cache:
        cache[path] = open(root+'/'+path, encoding='utf-8').read().split('\n')
    lines = cache[path]
    hits = [i+1 for i,l in enumerate(lines) if e['anchor'] in l]
    if len(hits) < e['nth']:
        problems.append((e['fk'], e['anchor'][:80], len(hits))); continue
    line = hits[e['nth']-1]
    wk = e['wk']
    work, doi, pmid = W[wk] if isinstance(wk, str) else wk
    out.append(dict(path=path, line=line, work=work, doi=doi.lower(), pmid=pmid, kind=e['kind'], current_state=e['cur'], state_class=e['state'], second_source_recorded=e['second'], kind_of_file=e['kof'] or ('living_document' if path.endswith('research_summary.md') else 'dated_record')))
print('entries', len(E), 'resolved', len(out), 'problems', len(problems))
for p in problems: print('PROBLEM', p)
json.dump(out, open(sys.argv[3],'w'), indent=1, ensure_ascii=False)
