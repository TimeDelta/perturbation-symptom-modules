# For every question block: cover it with maximal runs (>= 12 chars) found in its record family; report
# uncovered text and emphasis marks adjacent to a run in the record but not in the block.
import re,sys,glob,os
sys.path.insert(0,sys.path[0])
from parse import parse
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/'
R='/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/'
W=D+'fix_verify_round2_work/'
E=parse(D+'owner_questions_1208.md')
head=open(D+'owner_questions_1208.md').read()
stems=dict(re.findall(r'^- (.+?): `(.+?)`, \d+$',head,re.M))
def norm(s): return re.sub(r'\s+',' ',s)
fam={}
for short,stem in stems.items():
    fs=sorted(glob.glob(R+stem+'*.md'))+sorted(glob.glob(R+stem+'/**/*.md',recursive=True))
    fs=[f for f in fs if not f.endswith('.progress.md')]
    txt=[]
    for f in fs:
        if f==R+stem+'.md' and stem.startswith('item21_9151'):
            f=W+'at_fee608e3/item21.md'
        txt.append(norm(' '.join(l.strip() for l in open(f).read().split('\n'))))
    fam[short]=txt
def longest(s,i,texts):
    best=0;bt=None;bpos=None
    for t in texts:
        lo,hi=0,len(s)-i
        while lo<hi:
            m=(lo+hi+1)//2
            if s[i:i+m] in t: lo=m
            else: hi=m-1
        if lo>best: best=lo;bt=t;bpos=t.find(s[i:i+lo])
    return best,bt,bpos
out=[]
for n in sorted(E):
    e=E[n]; short=e['head'].split(':')[0]
    texts=fam.get(short)
    if not texts: out.append(f'{n} NOFAM {short}'); continue
    b=norm(' '.join(e['q'])).strip()
    i=0; unc=''; flags=[]
    while i<len(b):
        L,t,p=longest(b,i,texts)
        if L>=12:
            if unc.strip(): flags.append('UNCOV['+unc.strip()+']'); 
            unc=''
            # emphasis adjacency
            before=t[max(0,p-2):p]; after=t[p+L:p+L+2]
            bb=b[max(0,i-2):i]; ba=b[i+L:i+L+2]
            for mk in ['**','*','`']:
                if before.endswith(mk) and not bb.endswith(mk) and not b[i:].startswith(mk): flags.append(f'MARK-BEFORE {mk!r} at "{b[i:i+30]}"')
                if after.startswith(mk) and not ba.startswith(mk) and not b[:i+L].endswith(mk): flags.append(f'MARK-AFTER {mk!r} at "...{b[i+L-30:i+L]}"')
            i+=L
        else:
            unc+=b[i]; i+=1
    if unc.strip(): flags.append('UNCOV['+unc.strip()+']')
    out.append(f'{n} {short}: '+' || '.join(flags))
open(W+'sweep_out.txt','w').write('\n'.join(out)+'\n')
print(stems.keys())
