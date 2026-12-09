import re, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse_sheet import parse, OQ
R = '/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/critic_work/at_fee608e3/docs/records/2026-12'
def norm(s, emph=True):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    if not emph: s = s.replace('**', '').replace('`', '')
    s = re.sub(r'\s+', ' ', s)
    return s.strip()
def corpus(rec):
    texts = {}
    for suf in ['.md', '.check.md', '.recheck.md']:
        p = os.path.join(R, rec + suf)
        if os.path.exists(p): texts[suf] = open(p, encoding='utf-8').read()
    # G1 record's check lives in a subfolder
    if rec == 'treatment_data_posted_item_results_2026-12-07':
        p = os.path.join(R, rec, 'check', 'G1_posted_item_results.verify.md')
        if os.path.exists(p): texts['verify'] = open(p, encoding='utf-8').read()
    return texts
es = parse()
out = []
for e in es:
    c = corpus(e['record'])
    full = {k: norm(v) for k, v in c.items()}; fullne = {k: norm(v, False) for k, v in c.items()}
    q = norm(e['quote'])
    def find(s):
        s1 = s.strip(); s1 = s1.strip('"').strip()
        if len(s1) < 12: return 'short'
        for k, v in full.items():
            if s1 in v: return 'exact:' + k
        s2 = norm(s1, False)
        for k, v in fullne.items():
            if s2 in v: return 'noemph:' + k
        return None
    r = find(q)
    if r and r != 'short':
        out.append((e['no'], 'whole', r, '')); continue
    # split on quote characters
    parts = [p for p in re.split(r'"', q)]
    for p in parts:
        p2 = p.strip()
        if len(p2) < 25: continue
        if re.match(r'^[\w .,()\-:;]*\((?:line|lines|l\.)[^)]*\):?$', p2): continue
        r = find(p2)
        out.append((e['no'], 'part', r, p2[:300]))
for o in out:
    if o[1] == 'whole' and o[2].startswith('exact'): continue
    print(o)
