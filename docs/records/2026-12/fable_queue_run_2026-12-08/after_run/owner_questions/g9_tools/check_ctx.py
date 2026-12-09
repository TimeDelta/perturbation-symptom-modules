import json,re,glob
B='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/'
R='/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/'
d=json.load(open(B+'g9_tools/parsed.json'))
def norm(t): return re.sub(r'\s+',' ',t).strip()
corpus=norm(' '.join(open(f).read() for f in glob.glob(R+'treatment_data_*.md')))
fails=0;n=0
for e in d:
    for f in ['context','record_recommendation','options','blocks','superseded_or_answered']:
        for q in re.findall(r'"([^"]{25,})"', e[f]):
            parts=[p for p in re.split(r'\s*\[\.\.\.\]\s*', q) if len(p)>15]
            for p in parts:
                n+=1
                if norm(p) not in corpus:
                    fails+=1; print(e['head'][:12], f, '|', p[:140])
print(n,'quotes checked;',fails,'not found')
