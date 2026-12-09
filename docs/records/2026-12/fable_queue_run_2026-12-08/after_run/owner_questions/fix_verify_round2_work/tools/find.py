import re,sys
R='/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/'
W='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/fix_verify_round2_work/'
def load(name):
    if name=='item21': p=W+'at_fee608e3/item21.md'
    else: p=R+name
    return open(p).read().split('\n')
def norm(s): return re.sub(r'\s+',' ',s).strip()
def find(name,q,lo=None,hi=None,pad=0):
    L=load(name); nq=norm(q)
    if lo:
        seg=' '.join(x.strip() for x in L[lo-1-pad:hi+pad])
        ok = nq in norm(seg)
        if ok: 
            # tight check: within exactly lo..hi
            seg2=' '.join(x.strip() for x in L[lo-1:hi]); return ('EXACT-RANGE' if nq in norm(seg2) else 'IN-PADDED-RANGE')
    full=norm(' '.join(x.strip() for x in L))
    if nq in full:
        # locate lines
        for i in range(len(L)):
            for j in range(i,min(i+15,len(L))):
                if nq in norm(' '.join(x.strip() for x in L[i:j+1])): return 'ELSEWHERE %d-%d'%(i+1,j+1)
        return 'ELSEWHERE'
    return 'NOT FOUND'
if __name__=='__main__':
    print(find(sys.argv[1],sys.argv[2],*(int(x) for x in sys.argv[3:5])))
