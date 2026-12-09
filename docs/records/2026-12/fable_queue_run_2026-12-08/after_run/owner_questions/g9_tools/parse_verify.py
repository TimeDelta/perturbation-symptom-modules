import re, json, sys
G='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/g9.md'
R='/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/'
s=open(G).read()
recs=re.split(r'\n## Record \d+: ', s)[1:]
out=[]
fields=['location','question_verbatim','context','record_recommendation','options','blocks','blocks_v5_rebuild','superseded_or_answered']
for rec in recs:
    name=rec.split('\n',1)[0].split(' ')[0]
    body=rec.split('\n## Cross-record map')[0]
    for ent in re.split(r'\n### ', body)[1:]:
        head=ent.split('\n',1)[0]
        d={'record':name,'head':head}
        for line in ent.split('\n')[1:]:
            m=re.match(r'- (\w+): (.*)$', line)
            if m and m.group(1) in fields:
                d[m.group(1)]=m.group(2)
        out.append(d)
def norm(t): return re.sub(r'\s+',' ',t).strip()
bad=0
for d in out:
    v=d['question_verbatim']
    if v.startswith('"') and v.endswith('"'): v=v[1:-1]
    d['question_verbatim']=v
    txt=norm(open(R+d['record']+'.md').read())
    if norm(v) not in txt:
        bad+=1; print('NOT FOUND', d['record'], d['head'], '|', v[:120])
print(len(out),'entries;',bad,'not found')
json.dump(out,open(G.replace('g9.md','g9_tools/parsed.json'),'w'),indent=1)
