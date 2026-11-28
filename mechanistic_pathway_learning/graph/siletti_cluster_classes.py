"""Cell classes taken from single clusters, or from named subclusters, of the adult human brain atlas, beside the pooled
HPA classes (decision 9.76, the owner, 21 October 2026: "add the Siletti atlas"; amendment item 37b, registered
23 November 2026, for the seven classes added since).

Why (21 October 2026). The Human Protein Atlas single-nucleus download of the time was at supercluster level: its 34
cluster types were the atlas's superclusters, so the noradrenergic neurons of the locus coeruleus and the medulla were
absorbed into "splatter" (DBH at most 0.7 nCPM, PHOX2A 0.4), and PHOX2A, which drives DBH, TH and SLC6A2 in those
neurons (Morin et al. 1997, PMID 9115735), fell under the detection threshold in every class. The HPA release used since
27 November 2026 (decision 9.155) names 48 cluster types, among them "noradrenergic", "serotonergic", "cholinergic" and
"cerebellar purkinje cells"; how they bear on these classes is owed under that decision. The atlas itself (Siletti et al. 2023, "Transcriptomic
diversity of cell types across the adult human brain", Science 382:eadd7046, PMID 37824663, doi:10.1126/science.add7046)
resolves them: "Our analysis identified 461 clusters and 3313 subclusters organized largely according to developmental
origins and revealing high diversity in midbrain and hindbrain neurons."

The source. The authors publish a genes x clusters aggregate of the final dataset (adult_human_20221007_Pool_Clean.agg.loom,
linked from github.com/linnarsson-lab/adult-human-brain): a loom file whose matrix holds, per gene and cluster, the mean
UMI count per nucleus (its column sums are the clusters' mean total UMI, the "Total UMI" of the authors' cluster
annotation table), with the Ensembl accession of each gene and the cluster id and nucleus count of each column. A
cluster's column divided by its sum and times a million is the cluster's pseudobulk counts per million, the quantity
HPA's nCPM is a normalisation of, and it is placed on the HPA scale as the peripheral classes are: a trimmed mean of M
values of the cluster profile against the mean over the HPA brain classes (peripheral_cell_classes.scaled_to_ncpm).
For a brain cluster against a brain pseudobulk the assumption behind the trimmed mean, that most genes do not differ,
is the one it was made for. The dopaminergic class (experiments/build_dopaminergic_expression.py) scales atlas cluster
395 the same way against HPA's splatter cluster type; the brain-class mean is used here so that every added class is
scaled against the same reference.

The noradrenergic class. CLUSTER_IDS_OF_CLASS names the cluster or clusters a class pools (the mean per nucleus is
weighted by nucleus count when there are several). noradrenergic_neuron is cluster 398 (Splat_398, 2,093 nuclei,
medulla 86.6 percent and pons 12.8 percent by dissection): in the aggregate it ranks first among the 461 clusters in
SLC6A2 (1.71 mean UMI), PHOX2A (0.67) and PHOX2B (1.79), first equal in DBH (0.88, with cluster 399) and third in TH
(2.18, behind the two dopaminergic clusters 395 and 410), so it is the only cluster where the four markers are jointly
high; cluster 399 (DBH 0.88, TH 1.02, SLC6A2 0.50, PHOX2A 0.02) is a medullary group without PHOX2A and is left out.
The authors' subcluster table places the locus coeruleus inside 398: subcluster 872, 122 nuclei, neurotransmitter
"NT-NOR", pons 96.7 percent (the parabrachial dissection, which the dissection notes say overlaps the pontine
structures), top enriched genes PHOX2B-AS1, SLC6A2, DBH, TH, PHOX2A, LINC00682, PHOX2B, SLC18A2. The aggregate is at
cluster level, so the class is the brainstem noradrenergic and adrenergic neurons together (A1, A2, C1, C2 and the
locus coeruleus), not the locus coeruleus alone; a subcluster aggregate would separate them and the authors publish
none.

The four cluster classes of amendment item 37b. Item 37b (docs/preregistration.md) makes a gene brain-expressed when
it reaches the threshold in any brain region, and the owner asked that the rule come with the cell types it needs: "that's
fine but it needs to make sure to create those new cell types so their relative gene expression levels can be unique."
The classes ruled with it are single clusters of the atlas, which a Fable pass of 13 and 14 November 2026 proposed, ranked
by the study's drug targets each carries at three times every current class (docs/item37_rulings_draft_2026-11-13.md,
section 7): serotonergic_neuron is cluster 397, purkinje_neuron cluster 314 (registered "on one source and kept because
it matters for movement disorders"), medial_habenula_neuron cluster 334 and histaminergic_neuron cluster 432 (the owner, 14 November
2026: "Yes to purkinje even with one source because it's important for some movement disorders, habenula,
histaminergic", and "Yes" for the serotonergic class). On the pinned aggregate (sha256 98e60952...) they hold 1,316, 42,
1,998 and 2,555 nuclei (read 28 November 2026). They are built exactly as the noradrenergic class is, each one cluster.

The three cholinergic classes of item 37b, from subclusters. The forebrain cholinergic neurons are cluster 400, and item
37b makes them three classes, "striatal, NGFR-negative basal forebrain and NGFR-positive basal forebrain" (the owner:
"accepted"). The rulings draft (section 12) gives each class its subclusters: striatal 1634 to 1636, NGFR-negative basal
forebrain 1637 and 1638, and NGFR-positive basal forebrain 1641, 1642 and 1640, "which shares their OPRM1 and CD36"
(SUBCLUSTER_IDS_OF_CLASS). The aggregate above is at cluster level, so these three are summed from the atlas's own
per-nucleus counts: the CZ CELLxGENE file of the Splatter supercluster (dataset version c4a41c58-06df-47a6-96cf-24c930d7de47;
its licence for these files is recorded as unverified in docs/data_sources.md), which holds all 769 nuclei of cluster
400, with each nucleus's subcluster_id in its obs table and its raw UMI counts in X. On that file (sha256
37d97ae58bb007a8..., read 28 November 2026) cluster 400's nuclei are in subclusters 1634 (67), 1635 (130), 1636 (72),
1637 (143), 1638 (74), 1640 (21), 1641 (131) and 1642 (131), so the three classes, of 269, 217 and 283 nuclei, take
every nucleus of the cluster, and their summed counts reproduce the aggregate's cluster 400 (37,626,232 UMI against
37,626,254 over the 58,223 genes the two files share, read the same day). A class's profile is the sum of its nuclei's
UMI counts per gene as counts per million, the quantity the aggregate's nucleus-weighted mean gives a pooled cluster
class, and it is placed on the HPA scale in the same way, by a trimmed mean of M values against the HPA brain-class mean. The file is read only for the nuclei of the named subclusters, a row
slice at a time, so memory stays small; the eleven dissection files fetched beside it are for the cross-check of the
split against anatomy and are not read here.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph.peripheral_cell_classes import CLASS_COLUMN_PREFIX, hpa_brain_pseudobulk, scaled_to_ncpm

DEFAULT_SILETTI_AGGREGATE_PATH = Path("data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom")
DEFAULT_SILETTI_SPLATTER_PATH = Path("data/raw/siletti_cellxgene/supercluster_splatter.h5ad")
CLUSTER_IDS_OF_CLASS = {
    "noradrenergic_neuron": (398,),  # decision 9.76
    "serotonergic_neuron": (397,), "purkinje_neuron": (314,), "medial_habenula_neuron": (334,), "histaminergic_neuron": (432,),  # item 37b
}
CLUSTER_CLASSES = tuple(CLUSTER_IDS_OF_CLASS)
SUBCLUSTER_IDS_OF_CLASS = {  # item 37b; the rulings draft, section 12
    "striatal_cholinergic_neuron": (1634, 1635, 1636),
    "ngfr_negative_basal_forebrain_cholinergic_neuron": (1637, 1638),
    "ngfr_positive_basal_forebrain_cholinergic_neuron": (1640, 1641, 1642),
}
SUBCLUSTER_CLASSES = tuple(SUBCLUSTER_IDS_OF_CLASS)
ATLAS_CLASSES = CLUSTER_CLASSES + SUBCLUSTER_CLASSES


def read_cluster_aggregate(loom_path: Path) -> tuple[pd.DataFrame, pd.Series]:
    """(Ensembl-indexed mean UMI per nucleus, one column per cluster id; nucleus count per cluster) from the authors'
    aggregate loom. The accession's version suffix is dropped; a gene with several rows keeps its largest."""
    import h5py

    with h5py.File(loom_path, "r") as handle:
        matrix = handle["matrix"][:]
        accessions = handle["row_attrs"]["Accession"][:].astype(str)
        clusters = handle["col_attrs"]["Clusters"][:].astype(int)
        nuclei = handle["col_attrs"]["NCells"][:].astype(int)
    table = pd.DataFrame(matrix, columns=clusters, index=pd.Index([accession.split(".")[0] for accession in accessions], name="ensembl_gene_id"))
    return table.groupby(level=0).max(), pd.Series(nuclei, index=clusters)


def cluster_class_profiles(loom_path: Path, cluster_ids_of_class: dict[str, tuple[int, ...]] = CLUSTER_IDS_OF_CLASS) -> tuple[pd.DataFrame, dict]:
    """(Ensembl-indexed pseudobulk counts per million, one column per class; the nuclei behind each class). A class of
    several clusters takes their mean UMI per nucleus weighted by nucleus count before the counts-per-million step."""
    mean_umi, nuclei = read_cluster_aggregate(Path(loom_path))
    profiles = {}
    nuclei_of_class = {}
    for class_name, cluster_ids in cluster_ids_of_class.items():
        missing = [cluster for cluster in cluster_ids if cluster not in mean_umi.columns]
        if missing:
            raise ValueError(f"{loom_path} has no cluster {missing[0]}")
        weights = nuclei.loc[list(cluster_ids)].astype(float)
        pooled = (mean_umi[list(cluster_ids)] * weights.to_numpy()).sum(axis=1) / float(weights.sum())
        profiles[class_name] = pooled / float(pooled.sum()) * 1e6
        nuclei_of_class[class_name] = int(weights.sum())
    return pd.DataFrame(profiles), nuclei_of_class


def add_atlas_cluster_classes(cell_class_table: pd.DataFrame, loom_path: Path | None = DEFAULT_SILETTI_AGGREGATE_PATH,
                              cluster_ids_of_class: dict[str, tuple[int, ...]] = CLUSTER_IDS_OF_CLASS) -> tuple[pd.DataFrame, dict]:
    """The cell-class table (class_ columns, Ensembl-indexed) with one class_<name> column per atlas cluster class on the
    nCPM scale, joined over the table's own genes; a missing loom adds nothing and the summary says so."""
    summary: dict = {"classes": [], "scale_factor_source_units_per_ncpm": {}, "nuclei": {}, "genes_with_a_value": {}, "siletti_aggregate": None}
    if loom_path is None or not Path(loom_path).exists():
        return cell_class_table, summary
    profiles, nuclei = cluster_class_profiles(Path(loom_path), cluster_ids_of_class)
    reference = hpa_brain_pseudobulk(cell_class_table, excluded_classes=tuple(cluster_ids_of_class) + ATLAS_CLASSES)
    columns = []
    for class_name in profiles.columns:
        scaled, factor = scaled_to_ncpm(profiles[[class_name]], profiles[class_name], reference)
        summary["classes"].append(class_name)
        summary["scale_factor_source_units_per_ncpm"][class_name] = factor
        summary["nuclei"][class_name] = nuclei[class_name]
        columns.append(scaled)
    joined_columns = pd.concat(columns, axis=1).add_prefix(CLASS_COLUMN_PREFIX)
    joined = cell_class_table.join(joined_columns, how="left")
    for class_name in profiles.columns:
        summary["genes_with_a_value"][class_name] = int(joined[CLASS_COLUMN_PREFIX + class_name].notna().sum())
    summary["siletti_aggregate"] = str(loom_path)
    return joined, summary


def anndata_column(group, name: str) -> np.ndarray:
    """Values of an AnnData obs or var column as strings, whether stored as a categorical (codes and categories) or plain.
    A categorical's missing value, code -1, is returned as the empty string, so it matches no named id; indexing the
    categories with it would return the last category instead."""
    import h5py

    column = group[name]
    if isinstance(column, h5py.Group):
        categories = column["categories"][:].astype(str)
        codes = column["codes"][:].astype(np.int64)
        return np.where(codes >= 0, categories[np.maximum(codes, 0)], "")
    return column[:].astype(str)


def subcluster_class_counts(h5ad_path: Path, subcluster_ids_of_class: dict[str, tuple[int, ...]] = SUBCLUSTER_IDS_OF_CLASS) -> tuple[pd.DataFrame, dict]:
    """(Ensembl-indexed UMI counts summed over the nuclei of each class's subclusters, one column per class; per class the
    nuclei read and the atlas clusters they belong to) from a CZ CELLxGENE h5ad of the atlas.

    X must be a CSR matrix of raw UMI counts, as the atlas's CELLxGENE files are; a non-integer value is refused, as
    experiments/build_dopaminergic_expression.py refuses one. A named subcluster the file does not hold is refused too.
    The accession's version suffix is dropped and a gene with several columns keeps its largest, as read_cluster_aggregate
    does."""
    import h5py

    columns: dict[str, np.ndarray] = {}
    read: dict = {}
    with h5py.File(h5ad_path, "r") as handle:
        subclusters = anndata_column(handle["obs"], "subcluster_id")
        clusters = anndata_column(handle["obs"], "cluster_id")
        matrix = handle["X"]
        if matrix.attrs.get("encoding-type") != "csr_matrix":
            raise ValueError(f"{h5ad_path}: X is {matrix.attrs.get('encoding-type')}, expected csr_matrix")
        num_genes = int(matrix.attrs["shape"][1])
        indptr = matrix["indptr"][:]
        held = set(subclusters.tolist())
        for class_name, subcluster_ids in subcluster_ids_of_class.items():
            names = [str(subcluster) for subcluster in subcluster_ids]
            missing = [name for name in names if name not in held]
            if missing:
                raise ValueError(f"{h5ad_path} has no subcluster {missing[0]}")
            rows = np.flatnonzero(np.isin(subclusters, names))
            totals = np.zeros(num_genes)
            for row in rows:
                start, end = int(indptr[row]), int(indptr[row + 1])
                values = matrix["data"][start:end].astype(float)
                if (values != np.round(values)).any():
                    raise ValueError(f"{h5ad_path}: non-integer values in X; expected raw UMI counts")
                np.add.at(totals, matrix["indices"][start:end], values)
            columns[class_name] = totals
            read[class_name] = {"nuclei": int(len(rows)),
                                "nuclei_by_subcluster": {name: int((subclusters[rows] == name).sum()) for name in names},
                                "clusters": sorted(set(clusters[rows].tolist()))}
        gene_ids = anndata_column(handle["var"], handle["var"].attrs["_index"])
    table = pd.DataFrame(columns, index=pd.Index([gene.split(".")[0] for gene in gene_ids], name="ensembl_gene_id"))
    return table.groupby(level=0).max(), read


def add_atlas_subcluster_classes(cell_class_table: pd.DataFrame, h5ad_path: Path | None = DEFAULT_SILETTI_SPLATTER_PATH,
                                 subcluster_ids_of_class: dict[str, tuple[int, ...]] = SUBCLUSTER_IDS_OF_CLASS) -> tuple[pd.DataFrame, dict]:
    """The cell-class table (class_ columns, Ensembl-indexed) with one class_<name> column per subcluster class on the
    nCPM scale, joined over the table's own genes: the classes are summed from a CELLxGENE file of the atlas
    (subcluster_class_counts), turned into counts per million and scaled as add_atlas_cluster_classes scales a cluster
    class. A missing file adds nothing and the summary says so. The reference leaves out every atlas class, so it is the
    same whether or not the cluster classes were joined first."""
    summary: dict = {"classes": [], "scale_factor_source_units_per_ncpm": {}, "nuclei": {}, "subclusters": {}, "clusters": {},
                     "genes_with_a_value": {}, "siletti_cellxgene_file": None}
    if h5ad_path is None or not Path(h5ad_path).exists():
        return cell_class_table, summary
    counts, read = subcluster_class_counts(Path(h5ad_path), subcluster_ids_of_class)
    reference = hpa_brain_pseudobulk(cell_class_table, excluded_classes=tuple(subcluster_ids_of_class) + ATLAS_CLASSES)
    columns = []
    for class_name in counts.columns:
        profile = counts[class_name] / float(counts[class_name].sum()) * 1e6
        scaled, factor = scaled_to_ncpm(profile.to_frame(class_name), profile, reference)
        summary["classes"].append(class_name)
        summary["scale_factor_source_units_per_ncpm"][class_name] = factor
        summary["nuclei"][class_name] = read[class_name]["nuclei"]
        summary["subclusters"][class_name] = read[class_name]["nuclei_by_subcluster"]
        summary["clusters"][class_name] = read[class_name]["clusters"]
        columns.append(scaled)
    joined = cell_class_table.join(pd.concat(columns, axis=1).add_prefix(CLASS_COLUMN_PREFIX), how="left")
    for class_name in counts.columns:
        summary["genes_with_a_value"][class_name] = int(joined[CLASS_COLUMN_PREFIX + class_name].notna().sum())
    summary["siletti_cellxgene_file"] = str(h5ad_path)
    return joined, summary
