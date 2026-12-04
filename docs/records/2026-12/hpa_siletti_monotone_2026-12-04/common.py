"""Loaders shared by the scripts of the pass of 4 December 2026 (record
docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md). The pinned type table is read with the earlier pass's
loader (fable_2026-12-03/hpa_cluster_type_classes/scripts/load.py); the per-cluster file through the parquet that
pass wrote from HPA's rna_single_nuclei_brain_cluster.tsv.zip (SHA-256 6bf48035...bbc1d6); the atlas aggregate
through h5py as mechanistic_pathway_learning/graph/siletti_cluster_classes.read_cluster_aggregate does."""
import sys
import numpy as np, pandas as pd, h5py
ROOT = "/home/user/perturbation-symptom-modules"
EARLIER = ROOT + "/data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes"
OUT = ROOT + "/data/raw/public_pages/fable_2026-12-04/hpa_siletti_monotone/outputs"
LOOM = ROOT + "/data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom"
sys.path.insert(0, EARLIER + "/scripts")
from load import load as load_hpa_types  # noqa: E402

# atlas cluster -> (HPA type, [(HPA region dataset, HPA cluster)]) as the pass of 3 December 2026 matched them
PAIRS = {
    314: ("cerebellar purkinje cells", [("cerebellum, neurons", "c-16")]),
    395: ("dopaminergic", [("midbrain, neurons", "c-31")]),
    396: ("vglut3 neuron", [("pons, neurons", "c-28")]),
    397: ("serotonergic", [("pons, neurons", "c-25"), ("medulla oblongata, neurons", "c-37"), ("amygdala, neurons", "c-47")]),
    398: ("noradrenergic", [("pons, neurons", "c-36")]),
    432: ("monoaminergic", [("hypothalamus, neurons", "c-34"), ("midbrain, neurons", "c-44")]),
    410: ("neurosecretory", None),
    334: ("cholinergic", [("thalamus, neurons", "c-36")]),
    400: ("cholinergic", [("basal ganglia, neurons", "c-45")]),
    399: ("brainstem vglut2+ excitatory", [("medulla oblongata, neurons", "c-29")]),
}


def load_hpa_clusters():
    t = pd.read_parquet(EARLIER + "/scripts/brain_cluster.parquet")
    t["key"] = t["Brain region"] + " | " + t["Cluster"]
    reads = t.pivot(index="Gene", columns="key", values="Read count")
    ncpm = t.pivot(index="Gene", columns="key", values="nCPM")
    meta = t.drop_duplicates("key").set_index("key")[["Brain region", "Cluster", "Cell type"]]
    sym = t.drop_duplicates("Gene").set_index("Gene")["Gene name"]
    return reads, ncpm, meta, sym


def load_atlas():
    """(mean UMI per nucleus, rows as in the loom with Ensembl id without version and symbol; nuclei per cluster)."""
    with h5py.File(LOOM, "r") as h:
        m = h["matrix"][:]
        acc = h["row_attrs"]["Accession"][:].astype(str)
        gene = h["row_attrs"]["Gene"][:].astype(str)
        valid = h["row_attrs"]["Valid"][:]
        cl = h["col_attrs"]["Clusters"][:].astype(int)
        n = h["col_attrs"]["NCells"][:].astype(int)
    rows = pd.DataFrame({"ensembl": [a.split(".")[0] for a in acc], "symbol": gene, "valid": valid})
    return pd.DataFrame(m, columns=cl), rows, pd.Series(n, index=cl)
