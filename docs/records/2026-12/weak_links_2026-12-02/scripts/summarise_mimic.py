"""Summarise outputs/mimic_*.json: how many planted links no method could reliably tell from absent, labels alone."""
import sys, json, glob, numpy as np
d = sys.argv[1]
for kind in "ABC":
    for P in (300, 1200):
        rows = [r for f in sorted(glob.glob(f"{d}/mimic_{kind}_seed*_P{P}.json")) for r in json.load(open(f))]
        for strength in (0.9, 0.3):
            R = [r for r in rows if abs(r["strength"] - strength) < 1e-9]
            if not R: continue
            bm = np.array([r["BD_mimic"] for r in R]); bo = np.array([r["BD_oracle"] for r in R]); km = np.array([r["KL_mimic"] for r in R]); ko = np.array([r["KL_oracle"] for r in R]); G = np.array([r["G"] for r in R])
            eb = lambda b: 0.5 * np.exp(-2 * b)
            low = G < 1
            print(f"world {kind} P={P} links of {strength}: n={len(R)} | KL nats median oracle {np.median(ko):.1f}, mimic {np.median(km):.2f} | Bhattacharyya median oracle {np.median(bo):.2f}, mimic {np.median(bm):.2f}"
                  f" | error-sum bound > 0.05: oracle {int((eb(bo) > 0.05).sum())}, mimic {int((eb(bm) > 0.05).sum())}; > 0.25: oracle {int((eb(bo) > 0.25).sum())}, mimic {int((eb(bm) > 0.25).sum())}"
                  f" | realised G < 1: {int(low.sum())}, of which mimic bound > 0.05: {int((eb(bm[low]) > 0.05).sum())} | G < 0.1: {int((G < 0.1).sum())}, of which mimic bound > 0.05: {int((eb(bm[G < 0.1]) > 0.05).sum())}"
                  f" | mimic bound > 0.05 by number of other planted modules on the symptom: " + ", ".join(f"{m}: {int((eb(bm[np.array([r['others_on_symptom'] for r in R]) == m]) > 0.05).sum())}/{int((np.array([r['others_on_symptom'] for r in R]) == m).sum())}" for m in sorted(set(r['others_on_symptom'] for r in R))))
