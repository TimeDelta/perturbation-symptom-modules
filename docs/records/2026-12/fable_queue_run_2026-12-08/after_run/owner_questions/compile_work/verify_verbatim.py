import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_entries import load
REC = '/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/'
def norm(s): return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()
cache = {}
def text(rec):
    if rec not in cache:
        t = ''
        for f in os.listdir(REC):
            if f.startswith(rec) and f.endswith('.md'): t += '\n' + open(REC + f, encoding='utf-8').read()
        cache[rec] = norm(t)
    return cache[rec]
entries, _ = load()
bad = 0
for e in entries:
    q = e['question_verbatim']
    # pieces outside [..] annotations and outside "Section N (lines ..): " wrappers
    parts = re.split(r'\[[^\]]*\]|\.\.\.|\[\.\.\.\]', q)
    pieces = []
    for p in parts:
        for s in re.split(r'Section [0-9.]+ \([^)]*\):|Section 12 \(line \d+\):|"', p):
            s = norm(s)
            if len(s) >= 30: pieces.append(s)
    t = text(e['record'])
    miss = [s for s in pieces if s not in t]
    if miss:
        bad += 1
        print(e['id'], '| MISSING:', [m[:90] for m in miss][:3])
print('entries with a missing piece:', bad)
