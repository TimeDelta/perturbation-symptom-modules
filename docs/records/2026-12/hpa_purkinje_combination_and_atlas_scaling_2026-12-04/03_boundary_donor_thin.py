"""Step 6. Smaller checks for the error sources that the combination question names.
(a) Cluster boundary: could the 31 nuclei outside HPA's cluster hold a nucleus of the type HPA's own clustering put
    them with (tfap2b+ inhibitory)? Expected reads of that type's markers from one such nucleus, against observed.
(b) Single-gene ambient estimates (TTR for choroid plexus).
(c) Donor and doublet columns of the authors' cluster table: where cluster 314 sits among the 461 clusters.
(d) The genes a 'both sets must support it' rule (G, MIN) sets to zero: how many reads B has for them.
(e) The depth dependence of HPA's factor (normalisation as an error source)."""
from shared import *
import math
rng = np.random.default_rng(20261204)
w, name, reads, ncpm, meta, tab, allsum, ncell = load_all()
ref = hpa_reference(reads)
H, R, A = purkinje_counts(reads, tab, ncell)
NH, NR, NA = int(H.sum()), int(R.sum()), int(A.sum())
s2g = {v: k for k, v in name.items()}
region, ctype = meta["Brain region"], meta["Cell type"]

print("(a) tfap2b+ inhibitory markers: rate in the cerebellar clusters of that type (reads pooled), expected reads from ONE such nucleus of R's mean depth (23,238 reads), observed in R and in H")
cb_tf = reads.loc[:, meta[(ctype == "tfap2b+ inhibitory") & region.str.startswith("cerebellum")].index].sum(axis=1)
rate = cb_tf / cb_tf.sum()
tot_exp, tot_obs = 0.0, 0
for g in ["TFAP2B", "SLC6A5", "PAX2", "TFAP2A", "GAD2", "SLC32A1"]:
    e = s2g[g]; ex = float(rate[e] * NR / 31)
    print(f"  {g}: rate {rate[e] * 1e6:.1f} per million; expected from one nucleus {ex:.2f} reads; observed R {int(R[e])}, H {int(H[e])}")
    if g in ("TFAP2B", "SLC6A5", "PAX2"):
        tot_exp += ex; tot_obs += int(R[e])
print(f"  the three markers HPA's own Purkinje cluster lacks (TFAP2B, SLC6A5, PAX2: 0, 0 and 1 read in H; TFAP2A is read in H as well and is left out): expected from one such nucleus {tot_exp:.2f} reads, observed in R {tot_obs}; Poisson probability of that few or fewer {float(sum(np.exp(-tot_exp) * tot_exp ** k / math.factorial(k) for k in range(tot_obs + 1))):.4f}")

print("\n(b) choroid plexus RNA from TTR alone")
cp = reads.loc[:, meta[(ctype == "choroid plexus epithelial cells") & (region.str.startswith("pons") | region.str.startswith("medulla"))].index].sum(axis=1)
e = s2g["TTR"]
print(f"  TTR is {cp[e] / cp.sum():.4f} of the pons and medulla choroid plexus clusters' reads; R reads {int(R[e])} of {NR} ({R[e] / NR * 1e6:.0f} per million), so choroid plexus RNA is about {R[e] / NR / (cp[e] / cp.sum()):.4f} of R's reads; H reads {int(H[e])}")

print("\n(c) the authors' cluster table")
ann = pd.read_excel(ROOT + "/data/raw/public_pages/fable_2026-11-28/siletti_reread/pages/linnarsson_adult_human_brain_2b5aa12/cluster_annotation.xlsx")
ann = ann[ann["Cluster ID"].notna()]
r = ann[ann["Cluster ID"] == 314].iloc[0]
for col in ["DoubletFinder score", "Fraction cells from top donor", "Fraction mitochondrial", "Fraction unspliced", "Total UMI", "Number of cells"]:
    v = ann[col].astype(float)
    print(f"  {col}: cluster 314 {float(r[col]):.4f}; share of the {len(v)} clusters below it {float((v < float(r[col])).mean()):.3f}; median {v.median():.4f}")
print("  donors of cluster 314 (nuclei):", {c: int(r[c]) for c in ["H19.30.002", "H19.30.001", "H18.30.002", "H18.30.001"]})
print("  H's 11 nuclei can hold between", max(0, 11 - (9 + 4)), "and", min(11, 29), "nuclei of donor H19.30.001; R's 31 between", 29 - min(11, 29), "and", min(31, 29))
neur = ann[ann["Class auto-annotation"] == "NEUR"]
print(f"  among the {len(neur)} neuronal clusters: median fraction from the top donor {neur['Fraction cells from top donor'].astype(float).median():.3f}; clusters with 3 donors or fewer {int((neur['Number of donors'] <= 3).sum())}")

print("\n(d) genes that are non-zero in B and zero under a rule that needs reads in both sets")
lost = (A > 0) & ((H == 0) | (R == 0))
print(f"  {int(lost.sum())} genes; by B's reads: 1 read {int((lost & (A == 1)).sum())}, 2 {int((lost & (A == 2)).sum())}, 3 {int((lost & (A == 3)).sum())}, 4 to 10 {int((lost & (A >= 4) & (A <= 10)).sum())}, more than 10 {int((lost & (A > 10)).sum())}")
big = lost & (A > 10)
print("  those with more than 10 reads:", ", ".join(f"{name[i]} ({int(H[i])}/{int(R[i])})" for i in A[big].sort_values(ascending=False).index[:40]))
# under one profile, how many genes would be one-sided by chance
sims = []
for _ in range(50):
    h = rng.binomial(A.to_numpy(), NH / NA); sims.append(int(((A.to_numpy() > 0) & ((h == 0) | (h == A.to_numpy()))).sum()))
print(f"  expected by chance if H and R were one profile (50 random splits): {np.mean(sims):.0f} genes one-sided; observed {int(lost.sum())}")

print("\n(e) HPA's factor against depth: cluster 314's reads thinned")
for depth in [NA, 1000000, NH, 250000, 100000, 76849]:
    fs = [hpa_method(pd.Series(rng.binomial(A.to_numpy(), min(1.0, depth / NA)), index=A.index), ref)[1] for _ in range(10)]
    print(f"  {depth:>9,} reads: factor {np.mean(fs):.4f} (10 draws, range {min(fs):.4f} to {max(fs):.4f}); relative to full depth {np.mean(fs) / hpa_method(A, ref)[1]:.4f}")
