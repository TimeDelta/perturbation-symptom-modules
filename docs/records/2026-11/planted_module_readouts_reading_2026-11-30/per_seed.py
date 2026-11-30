import json, sys, numpy as np
from collections import defaultdict
d = json.load(open('/home/user/perturbation-symptom-modules/docs/generated/planted_module_readouts.json'))
runs = d['runs']
kinds = []
for m in runs[0]['modules']:
    if m['kind'] not in kinds: kinds.append(m['kind'])
readouts = ["menu_without_reached_offset","menu","menu_and_member_weights","menu_member_weights_and_convolution"]
short = dict(zip(readouts, ["ctrl","menu","mw","conv"]))
def cell(measure, n, kind, ro, churn):
    out = {}
    for r in runs:
        if r['num_training']==n and r['readout']==ro and r['churn_rate']==churn:
            out[r['seed']] = [m[measure] for m in r['modules'] if m['kind']==kind]
    return out
for measure in sys.argv[1:2]:
    for n in (300, 1200):
        print(f"=== {measure} n={n}: per seed kind-mean [seed0 seed1 seed2] ; per-module values")
        for kind in kinds:
            for ro in readouts:
                for churn in (0.0, 0.2, 0.4):
                    c = cell(measure, n, kind, ro, churn)
                    means = [np.mean(c[s]) for s in sorted(c)]
                    mods = " | ".join(" ".join(f"{v:+.2f}" for v in c[s]) for s in sorted(c))
                    print(f"{kind:26s} {short[ro]:5s} c{churn:.1f}  " + " ".join(f"{v:.3f}" for v in means) + "   :: " + mods)
