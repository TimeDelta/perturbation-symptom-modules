"""Loaders and HPA's normalisation, shared by the scripts of the pass of 4 December 2026 on combining for
purkinje_neuron and on the scaling of the atlas-derived classes (record
docs/records/2026-12/hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md). Reuses common.py of the pass
hpa_siletti_monotone_2026-12-04 (the folder beside this one) for the files. Run from the worktree root with
PYTHONPATH=. . Inputs, all read on 4 December 2026, none a graph: HPA's pinned type table (SHA-256
b24e46d4...870edf), HPA's per-cluster file as saved on 3 December 2026 (SHA-256 6bf48035...bbc1d6, through its
parquet copy), and the authors' aggregate loom (SHA-256 98e60952...3ae129)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "hpa_siletti_monotone_2026-12-04"))
from common import *  # noqa: E402,F401  (np, pd, ROOT, EARLIER, PAIRS, load_hpa_clusters, load_atlas, load_hpa_types)
sys.path.insert(0, EARLIER + "/scripts")
from final_mapping import M  # noqa: E402  the class of each of the 48 types as the pass of 3 December decided

OUT2 = ROOT + "/data/raw/public_pages/fable_2026-12-04/hpa_purkinje_combination_and_atlas_scaling/outputs"
K = 1.0756  # the constant of HPA's factor as the pass of 4 December 2026 measured it (factor = K / TMM)
KH = "cerebellum, neurons | c-16"


def tmm(obs, ref, lt=0.3, st=0.3):
    """Trimmed mean of M values of obs against ref with HPA's stated trims and no weighting."""
    ok = (obs > 0) & (ref > 0)
    Mv = np.log2(obs[ok] / ref[ok]); Av = 0.5 * np.log2(obs[ok] * ref[ok])
    n = len(Mv); loL = int(np.floor(n * lt)) + 1; hiL = n + 1 - loL; loS = int(np.floor(n * st)) + 1; hiS = n + 1 - loS
    rM = Mv.rank(method="first"); rA = Av.rank(method="first")
    return float(2 ** Mv[(rM >= loL) & (rM <= hiL) & (rA >= loS) & (rA <= hiS)].mean())


def load_all():
    """Type table w (genes x 48, nCPM), symbols, per-cluster reads and nCPM, cluster meta, the atlas's mean UMI per
    nucleus over HPA's genes, its column sums over all 59,480 rows, and nuclei per cluster."""
    t, w, sym = load_hpa_types()
    reads, ncpm, meta, _ = load_hpa_clusters()
    reads = reads.loc[w.index]; ncpm = ncpm.loc[w.index]
    mean, rows, ncell = load_atlas()
    allsum = mean.sum(axis=0)
    tab = pd.DataFrame(mean.values, index=rows.ensembl.values, columns=mean.columns)
    tab = tab[~tab.index.duplicated(keep="first")].loc[w.index]
    return w, sym.reindex(w.index), reads, ncpm, meta, tab, allsum, ncell


def hpa_reference(reads):
    """HPA's TMM reference as the pass of 4 December reproduced it: the gene-wise median of the 832 clusters' counts
    per million."""
    cpm = reads / reads.sum() * 1e6
    return cpm.median(axis=1)


def hpa_method(counts, ref):
    """(nCPM by HPA's method, factor) for a count vector over HPA's genes."""
    c = counts / counts.sum() * 1e6
    f = K / tmm(c, ref)
    return c * f, f


def class_table(w):
    """The 18 class columns of the mapping of 3 December 2026: the largest nCPM over the types of a class."""
    return pd.DataFrame({c: w[[k for k, v in M.items() if v == c]].max(axis=1) for c in sorted({v for v in M.values() if v})})


def weights(c):
    return c.div(c.max(axis=1) + 1, axis=0)


def purkinje_counts(reads, tab, ncell):
    """(H, R, A): HPA's cerebellum c-16 reads, the remainder of atlas cluster 314, and the cluster's total."""
    A = (tab[314] * ncell[314]).round().astype(int); H = reads[KH].astype(int); R = A - H
    assert (R >= 0).all()
    return H, R, A
