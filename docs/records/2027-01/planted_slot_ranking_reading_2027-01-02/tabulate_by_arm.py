import json, sys, numpy as np
record = json.load(open(sys.argv[1]))
runs = record["runs"]
residual = [n for n in runs[0]["conditions"][0]["arms"] if n not in ("random","largest","likelihood_gain","best_match","every_grown_module","planted_modules")]
def rows(group):
    return [r for r in runs if (r["kappa"] >= 2.0) == (group == "coupled")]
def conds(rs, pi=None, b=None, P=None, kappa=None):
    out = []
    for r in rs:
        if P is not None and r["num_training"] != P: continue
        if kappa is not None and r["kappa"] != kappa: continue
        for c in r["conditions"]:
            if pi is not None and c["labelling_propensity"] != pi: continue
            if b is not None and c["false_report_rate"] != b: continue
            out.append((r, c))
    return out
for group in ("coupled", "control"):
    rs = rows(group)
    print("=====", group, len(rs), "worlds; available", np.mean([r["planted_modules_matched_in_pool"] for r in rs]))
    # share of available given a slot, pooled over everything, per arm
    print("-- pooled over all (b, pi): given a slot / available; auroc")
    for name in runs[0]["conditions"][0]["arms"]:
        cs = conds(rs)
        if "planted_modules_given_a_slot" in cs[0][1]["arms"][name]:
            given = np.mean([c["arms"][name]["planted_modules_given_a_slot"] for r, c in cs])
            avail = np.mean([r["planted_modules_matched_in_pool"] for r, c in cs])
            print(f"{name:40s} {given:5.2f} / {avail:4.2f}  auroc {np.mean([c['arms'][name]['test_auroc'] for r,c in cs]):.3f}")
        else:
            print(f"{name:40s}              auroc {np.mean([c['arms'][name]['test_auroc'] for r,c in cs]):.3f}")
    for P in (300, 1000):
        print(f"-- P={P}: given a slot by arm x (pi,b)")
        keys = [(pi, b) for pi in (1.0, 0.5) for b in (0.0, 0.02, 0.05, 0.1)]
        print(" " * 40 + " ".join(f"{pi:g}/{b:g}".rjust(8) for pi, b in keys))
        for name in runs[0]["conditions"][0]["arms"]:
            if name in ("every_grown_module", "planted_modules"): continue
            print(f"{name:40s}" + " ".join(f"{np.mean([c['arms'][name]['planted_modules_given_a_slot'] for r,c in conds(rs,pi,b,P)]):8.2f}" for pi, b in keys))
        print(f"-- P={P}: test auroc")
        for name in runs[0]["conditions"][0]["arms"]:
            print(f"{name:40s}" + " ".join(f"{np.mean([c['arms'][name]['test_auroc'] for r,c in conds(rs,pi,b,P)]):8.3f}" for pi, b in keys))
    # paired: best cap vs uncapped, vs largest, vs likelihood_gain pooled over noisy conditions (b>0)
    print("-- paired differences in given-a-slot, all conditions: mean, sd of world-means, worlds(+/0/-) using world-level means over conditions")
    for ref in ("largest", "likelihood_gain", "uncapped"):
        for name in residual:
            if name == ref: continue
            per_world = [np.mean([c["arms"][name]["planted_modules_given_a_slot"] - c["arms"][ref]["planted_modules_given_a_slot"] for c in r["conditions"]]) for r in rs]
            per_world = np.array(per_world)
            print(f"{name:40s} vs {ref:16s} {per_world.mean():+.2f} sd {per_world.std(ddof=1):.2f}  worlds +{(per_world>0).sum()} 0:{(per_world==0).sum()} -{(per_world<0).sum()}")
    print("-- auroc paired vs largest / likelihood_gain (world-level means)")
    for ref in ("largest", "likelihood_gain"):
        for name in residual + ["every_grown_module"]:
            per_world = np.array([np.mean([c["arms"][name]["test_auroc"] - c["arms"][ref]["test_auroc"] for c in r["conditions"]]) for r in rs])
            print(f"{name:40s} vs {ref:16s} {per_world.mean():+.4f} sd {per_world.std(ddof=1):.4f}  worlds +{(per_world>0).sum()} -{(per_world<0).sum()}")
    print("-- false report weight share by b (pi pooled)")
    for name in residual:
        print(f"{name:40s}" + " ".join(f"{np.mean([c['arms'][name]['false_report_weight_share'] for r,c in conds(rs,None,b)]):7.3f}" for b in (0.0,0.02,0.05,0.1)))
    print("-- false share of labelled by (pi,b):", [(pi,b,round(float(np.mean([c['false_report_share_of_labelled'] for r,c in conds(rs,pi,b)])),3)) for pi in (1.0,0.5) for b in (0.0,0.02,0.05,0.1)])
    # how the drop with b compares across arms: given-a-slot at b=0 minus at b=0.1
    print("-- fall in given-a-slot from b=0 to b=0.1 (pi pooled)")
    for name in residual + ["likelihood_gain", "largest"]:
        d = [np.mean([c['arms'][name]['planted_modules_given_a_slot'] for r,c in conds(rs,None,b)]) for b in (0.0, 0.1)]
        print(f"{name:40s} {d[0]:.2f} -> {d[1]:.2f}")
    # size of matched vs unmatched modules is not in json
