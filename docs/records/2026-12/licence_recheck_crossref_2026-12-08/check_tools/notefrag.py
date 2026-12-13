import sys,re
sys.path.insert(0,'/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_tools')
from bibparse import parse
W='/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/'
_cache={}
def frag(path,line,n=170):
    if path not in _cache: _cache[path]=parse(W+path)
    for e in _cache[path]:
        if e['field_lines'].get('note')==line or (e['field_lines'].get('note',0)<=line and e['start']<=line and e['field_lines'].get('note',0)>=e['start'] and line-e['field_lines'].get('note',0)<6):
            t=e['fields']['note'].strip('{}').strip()
            # first parenthetical group
            depth=0;end=None;started=False
            for i,c in enumerate(t):
                if c=='(':depth+=1;started=True
                elif c==')':
                    depth-=1
                    if started and depth==0: end=i+1;break
            f=t[:end] if end and end<400 else t[:n]
            f=re.sub(r'\s+',' ',f)
            if len(f)>n: f=f[:n].rsplit(' ',1)[0]+' ...'
            return f.replace('|','/')
    return None
