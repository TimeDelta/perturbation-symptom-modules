import re, os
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
    return t
