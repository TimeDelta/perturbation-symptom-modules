import json,sys,collections,itertools
import numpy as np
J=json.load(open('/home/user/perturbation-symptom-modules/.claude/worktrees/agent-ac765bea8edf08318/docs/generated/planted_head_checks_rerun.json'))
R=J['runs']
ST=[r for r in R if r.get('layer')=='static']
TR=[r for r in R if r.get('layer')=='trained']
AT=[r for r in R if r.get('check')=='attention']
PL={(r['seed']):np.array(r['planted_strength']) for r in ST}
REF='b: log_candidates, uniform, P_cancels'
def ms(x):
    x=[v for v in x if v is not None]
    if not x: return 'n/a'
    return f"{np.mean(x):.2f} ({np.std(x,ddof=1) if len(x)>1 else 0:.2f}; {min(x):.2f}-{max(x):.2f}; n={len(x)})"
