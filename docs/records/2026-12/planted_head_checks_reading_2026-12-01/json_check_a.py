"""Check A per-fit numbers from docs/generated/planted_head_checks.json (read-only)."""
import json, numpy as np, math, collections
J=json.load(open('/home/user/perturbation-symptom-modules/docs/generated/planted_head_checks.json'))
print(J['stamp']); print('init log alpha', J['hard_concrete_initial_log_alpha'])
R=J['link_runs']
la=J['hard_concrete_initial_log_alpha']; shift=(2/3)*math.log(0.1/1.1)
print('P(gate>0) at start', 1/(1+math.exp(-(la-shift))), ' at 0:', 1/(1+math.exp(shift)))
print('louizos gate at start', max(0,1.2/(1+math.exp(-la))-0.1))
def cell(arm,ch,P): return [r for r in R if r['link_arm']==arm and r['churn_rate']==ch and r['num_training']==P]
def au(r,key): 
    v=[s[key] for s in r['symptoms'] if s['planted_links'] and s[key] is not None]; return np.mean(v)
for P in (300,1200):
  for arm in ('sigmoid_links','hard_concrete_links','hard_concrete_links_from_half_open'):
    for ch in (0.0,0.2,0.4):
      c=cell(arm,ch,P)
      fo=[r['final_objective'] for r in c]
      ll=[r['test_time_likelihood_curve'][-1] for r in c]
      ll0=[r['test_time_likelihood_curve'][0] for r in c]
      a=np.mean([au(r,'auroc') for r in c]); ae=np.mean([au(r,'auroc_at_expected_gate') for r in c]) if arm!='sigmoid_links' else float('nan')
      price=0.5*math.log(P); ent=P*12
      print(f"{P} {arm:36s} {ch} open {[r['open_link_count'] for r in c]} recall {np.mean([r['recall'] for r in c]):.2f} lik/entry first {np.mean(ll0):.4f} last {np.mean(ll):.4f} finalobj {np.mean(fo):.4f} auroc {a:.3f} at_expected {ae:.3f} cost/entry@planted32 {32.3*price/ent:.4f}")
# unlinked symptoms count
print('symptoms with no planted link per world:', {w:[s['planted_links'] for s in next(r for r in R if r['world_seed']==w)['symptoms']] for w in (0,1,2)})
# curves: likelihood at test-time links for sigmoid vs hc at churn 0, P=1200, world 0 restart 0
for arm in ('sigmoid_links','hard_concrete_links','hard_concrete_links_from_half_open'):
    r=[x for x in cell(arm,0.0,1200) if x['world_seed']==0 and x['restart']==0][0]
    c=r['test_time_likelihood_curve']; o=r['objective_curve']
    print(arm,'lik curve every 200 epochs', [round(c[i],4) for i in range(0,100,10)], round(c[-1],4)); print('   obj', [round(o[i],4) for i in range(0,100,10)], round(o[-1],4))
