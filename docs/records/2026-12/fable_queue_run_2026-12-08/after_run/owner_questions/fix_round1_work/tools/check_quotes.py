"""Check each entry's quoted question against its record, check and recheck WITH emphasis marks.
Prints every piece (split on double quotes) of 25+ characters that is not found exactly, saying whether it is found
once ** and ` are ignored (an emphasis difference) or not at all (collator text or a label)."""
import re, os, sys, json
CW = sys.argv[1]
sys.path.insert(0, CW)
from load_entries import load
REC = '/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/'
def norm(s, emph=True):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    if not emph: s = s.replace('**', '').replace('`', '').replace('*', '')
    return re.sub(r'\s+', ' ', s).strip()
def corpus(rec):
    t = ''
    for root, _, files in os.walk(REC):
        for f in files:
            if f.startswith(rec) and f.endswith('.md'):
                t += '\n' + open(os.path.join(root, f), encoding='utf-8').read()
    if rec == 'treatment_data_posted_item_results_2026-12-07':
        p = os.path.join(REC, rec, 'check', 'G1_posted_item_results.verify.md')
        if os.path.exists(p): t += '\n' + open(p, encoding='utf-8').read()
    return t
entries, E = load()
nums = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
cache = {}
bad = 0
for e in entries:
    r = e['record']
    if r not in cache: cache[r] = (norm(corpus(r)), norm(corpus(r), False))
    full, ne = cache[r]
    q = norm(e['question_verbatim'])
    if q in full: continue
    for p in re.split(r'"|\.\.\.', q):
        p = p.strip()
        if len(p) < 25: continue
        if p in full: continue
        st = 'EMPHASIS' if norm(p, False) in ne else 'NOTFOUND'
        bad += 1
        print(nums.get(e['id'], '?'), e['id'], st, '|', p[:200])
print('pieces not exact:', bad)
