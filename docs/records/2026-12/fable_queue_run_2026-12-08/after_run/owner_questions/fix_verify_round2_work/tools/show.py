import sys,re
sys.path.insert(0,sys.path[0])
from parse import parse
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/'
e=parse(D+'owner_questions_1208.md')
t=open(D+'owner_questions_1208.md').read().split('\n')
for a in sys.argv[1:]:
    n=int(a); s=e[n]['line']
    j=s
    while j<len(t) and not (j>s and re.match(r'^#{2,4} ',t[j])): j+=1
    print('\n'.join(t[s-1:j]))
