"""Step 8. Two more ways of combining that are defined, and what they do.
 X   H and cluster 314 as two members of one class, pooled by the repository's own rule for a class (the largest
     value over its members, hpa_cell_class_table): max(H, B) gene by gene.
 SW  the gene-by-gene switch the earlier record rejected: H where H has more than 3 reads, B elsewhere.
Also: the Purkinje class under R alone, for the leave-one-set-out view (how far the class moves when either set is
dropped), and a summary of weight changes against E."""
from shared import *
rng = np.random.default_rng(20261204)
w, name, reads, ncpm, meta, tab, allsum, ncell = load_all()
ref = hpa_reference(reads)
H, R, A = purkinje_counts(reads, tab, ncell)
NH, NR, NA = int(H.sum()), int(R.sum()), int(A.sum())
nH, fH = hpa_method(H, ref); nR, fR = hpa_method(R, ref); nB, fB = hpa_method(A, ref)
s2g = {v: k for k, v in name.items()}
X = np.maximum(nH, nB)
SW = nB.where(H <= 3, nH)
E = 0.5 * nH + 0.5 * nR
well = nB >= 20
sim = []
for _ in range(50):
    h = pd.Series(rng.binomial(A.to_numpy(), NH / NA), index=A.index)
    a, _ = hpa_method(h, ref); sim.append(float(np.median(np.maximum(a, nB)[well] / nB[well])))
print(f"X = max(H, B): median X / B over genes at 20 nCPM or more in B: observed {float(np.median(X[well] / nB[well])):.3f}; from counting noise alone (H a random 44 per cent of B's reads) {np.mean(sim):.3f}")
print(f"   X takes H's value for {int((nH > nB).sum())} genes and B's for {int((nB > nH).sum())}; X is above B by more than 1.25-fold for {int(((X / nB.where(nB > 0)) > 1.25).sum())} genes, by 2-fold or more for {int(((X / nB.where(nB > 0)) >= 2).sum())}")
print(f"SW: switches at H's 3 reads; genes from H {int((H > 3).sum())}, from B {int((H <= 3).sum())}; median SW / B over well-measured genes {float(np.median(SW[well] / nB[well])):.3f}")
cls = class_table(w); rest = cls.drop(columns=["purkinje_neuron"]); w0 = weights(rest)
ests = {"H": nH, "B": nB, "E": E, "X": X, "SW": SW, "R": nR}
wt = {}
rowsout = []
for k, x in ests.items():
    c = rest.copy(); c["purkinje_neuron"] = x; ww = weights(c); wt[k] = ww
    fall = (w0 - ww[rest.columns]).max(axis=1); hit = fall > 0.2
    sup = H if k == "H" else (R if k == "R" else H + R)
    top = (x >= rest.max(axis=1)) & (x > 0)
    rowsout.append(dict(option=k, zeros=int((x == 0).sum()), at_1_or_more=int((x >= 1).sum()), others_fall_02=int(hit.sum()), of_them_3_reads_or_fewer=int((hit & (sup <= 3)).sum()),
                        purkinje_top=int(top.sum()), weight_half_or_more=int((ww["purkinje_neuron"] >= 0.5).sum())))
print(pd.DataFrame(rowsout).to_string(index=False))
mk = ["PCP2", "CALB1", "CA8", "GRM1", "RELN", "CADPS2", "RBFOX3", "FAT2", "TTR", "MBP", "MT-CO2", "GAPDH"]
print(pd.DataFrame({k: [f"{ests[k][s2g[g]]:.1f} ({wt[k]['purkinje_neuron'][s2g[g]]:.3f})" for g in mk] for k in ests}, index=mk).to_string())
print("\npairwise: genes whose purkinje weight differs by more than 0.2 / genes where another class's weight differs by more than 0.2")
keys = list(ests); m = pd.DataFrame(index=keys, columns=keys, dtype=object)
for a in keys:
    for b in keys:
        dd = wt[a] - wt[b]; m.loc[a, b] = f"{int((dd['purkinje_neuron'].abs() > 0.2).sum())} / {int((dd[rest.columns].abs().max(axis=1) > 0.2).sum())}"
print(m.to_string())
# the step SW puts in: at the switch, ratio of adjacent treatment
edge = (H >= 2) & (H <= 5) & (nB > 0)
print(f"\nSW's step: genes with 2 to 5 reads in H ({int(edge.sum())}); median H / B among those with 3 reads {float(np.median((nH / nB)[edge & (H == 3)])):.3f} and with 4 reads {float(np.median((nH / nB)[edge & (H == 4)])):.3f} (SW uses B for the first and H for the second)")
# leave-one-set-out: how far does B move when either set is dropped, in weights
for k in ["H", "R"]:
    dd = (wt[k] - wt["B"])["purkinje_neuron"]
    print(f"dropping {'R (the 31)' if k == 'H' else 'H (the 11)'} from B: purkinje weight moves by more than 0.2 for {int((dd.abs() > 0.2).sum())} genes; among genes with more than 10 reads in both sets {int(((dd.abs() > 0.2) & (H > 10) & (R > 10)).sum())}")
