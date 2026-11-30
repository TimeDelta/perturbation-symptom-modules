import json, numpy as np
d = json.load(open('docs/generated/planted_module_readouts.json'))
runs = d['runs']; kinds=[]
for m in runs[0]['modules']:
    if m['kind'] not in kinds: kinds.append(m['kind'])
def km(measure, n, kind, ro, churn):
    return np.array([np.mean([m[measure] for m in r['modules'] if m['kind']==kind]) for s in (0,1,2) for r in runs if r['seed']==s and r['num_training']==n and r['readout']==ro and r['churn_rate']==churn])
pairs = [("menu","menu_without_reached_offset","menu-ctrl"),("menu_and_member_weights","menu","mw-menu"),("menu_member_weights_and_convolution","menu_and_member_weights","conv-mw"),("menu_member_weights_and_convolution","menu","conv-menu")]
for measure in ("spearman_with_planted_value","auroc"):
    for a,b,name in pairs:
        print(f"## {measure} {name}: per-seed paired differences [s0 s1 s2]; * = same sign in all three seeds and |mean|>=0.02")
        for n in (300,1200):
            for kind in kinds:
                cells=[]
                for c in (0.0,0.2,0.4):
                    diff = km(measure,n,kind,a,c)-km(measure,n,kind,b,c)
                    flag = "*" if (np.all(diff>0) or np.all(diff<0)) and abs(diff.mean())>=0.02 else " "
                    cells.append("[" + " ".join(f"{x:+.3f}" for x in diff) + "]" + flag)
                print(f"  n={n:4d} {kind:26s} c0 {cells[0]}  c0.2 {cells[1]}  c0.4 {cells[2]}")
