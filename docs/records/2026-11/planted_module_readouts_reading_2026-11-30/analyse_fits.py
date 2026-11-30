import json, sys, numpy as np
from collections import defaultdict
res = json.load(open(sys.argv[1]))
orig = json.load(open('/home/user/perturbation-symptom-modules/docs/generated/planted_module_readouts.json'))['runs']
kinds = []
for s in res[0]['scores']:
    if s['kind'] not in kinds: kinds.append(s['kind'])
def agg(r, tag, key, kind):
    v = [s[key] for s in r['scores'] if s['tag'] == tag and s['kind'] == kind and key in s]
    return float(np.mean(v)) if v else float('nan')
# reproduction check
print("# reproduction of the run (as_run Spearman, kind mean) against the JSON: max abs difference over kinds")
for r in res:
    o = [x for x in orig if x['readout'] == r['readout'] and x['seed'] == r['seed'] and x['num_training'] == r['n'] and x['churn_rate'] == r['train_churn']]
    if o:
        d = max(abs(agg(r, 'as_run', 'sp', k) - np.mean([m['spearman_with_planted_value'] or 0 for m in o[0]['modules'] if m['kind'] == k])) for k in kinds)
        print(f"  {r['readout']:30s} s{r['seed']} n{r['n']} c{r['train_churn']}: {d:.4f}")
print("\n# train churn x test read, Spearman, kind mean, per seed [s0 s1 s2]; test: true members / churn 0.2 / churn 0.4 (5 draws each)")
for ro in sorted({r['readout'] for r in res}):
    for n in sorted({r['n'] for r in res if r['readout'] == ro}):
        print(f"## {ro} n={n}")
        for kind in kinds:
            for c in sorted({r['train_churn'] for r in res if r['readout'] == ro and r['n'] == n}):
                rs = sorted([r for r in res if r['readout'] == ro and r['n'] == n and r['train_churn'] == c], key=lambda r: r['seed'])
                cells = []
                for tag in ("test_true_members", "test_churn0.2", "test_churn0.4"):
                    cells.append("[" + " ".join(f"{agg(r, tag, 'sp', kind):+.2f}" for r in rs) + "]")
                extra = ""
                if kind == "type_conjunction":
                    extra = "  | true-members: sp(logit,mean|x|) [" + " ".join(f"{agg(r,'test_true_members','sp_logit_meanabs',kind):+.2f}" for r in rs) + "] sp given both types reached [" + " ".join(f"{agg(r,'test_true_members','sp_given_both',kind):+.2f}" for r in rs) + "] partial given mean|x| [" + " ".join(f"{agg(r,'test_true_members','partial_sp_given_meanabs',kind):+.2f}" for r in rs) + "]"
                print(f"  {kind:26s} train c{c}: true {cells[0]} c0.2 {cells[1]} c0.4 {cells[2]}{extra}")
print("\n# AUROC all rows / reached rows only (as_run), against planted all / reached; kind mean over seeds present")
for ro in sorted({r['readout'] for r in res}):
    for n in sorted({r['n'] for r in res if r['readout'] == ro}):
        for c in sorted({r['train_churn'] for r in res if r['readout'] == ro and r['n'] == n}):
            rs = [r for r in res if r['readout'] == ro and r['n'] == n and r['train_churn'] == c]
            print(f"## {ro} n={n} train c{c} seeds {[r['seed'] for r in rs]}")
            for kind in kinds:
                f = lambda key, tag='as_run': np.mean([agg(r, tag, key, kind) for r in rs])
                print(f"  {kind:26s} auc {f('auc'):.3f} (planted {f('planted_auc'):.3f}) | reached only {f('auc_reached'):.3f} (planted {f('planted_auc_reached'):.3f}) | per seed auc [" + " ".join(f"{agg(r,'as_run','auc',kind):.3f}" for r in sorted(rs, key=lambda r: r['seed'])) + "]")
print("\n# member-weight network: weight by type and x; signed type weights")
for r in res:
    if 'member_weight_grid' in r:
        g = r['member_weight_grid']
        print(f"  s{r['seed']} n{r['n']} c{r['train_churn']}: signed {r['signed_type_weight']}")
        for t in range(4):
            print("     type", t, " ".join(f"{k.split('_x')[1]}:{v:.2f}" for k, v in g.items() if k.startswith(f'type{t}_')))
print("\n# mixtures of conjunction modules (28-31)")
for r in res:
    if r['readout'] != 'menu' and r['readout'] != 'menu_without_reached_offset':
        print(f"  {r['readout']} s{r['seed']} n{r['n']} c{r['train_churn']}: " + " ; ".join(str(r['mixture'][str(k)] if str(k) in r['mixture'] else r['mixture'][k]) for k in (28, 29, 30, 31)))
