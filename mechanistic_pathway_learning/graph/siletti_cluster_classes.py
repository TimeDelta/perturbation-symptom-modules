"""Cell classes taken from single clusters, or from named subclusters, of the adult human brain atlas, beside the classes
pooled from the Human Protein Atlas cluster types (decision 9.76, the owner, 21 October 2026: "add the Siletti atlas";
amendment item 37b, registered 23 November 2026; decision 9.155, ruled 3 and 4 December 2026).

The atlas (Siletti et al. 2023, "Transcriptomic diversity of cell types across the adult human brain", Science
382:eadd7046, PMID 37824663, doi:10.1126/science.add7046): "Our analysis identified 461 clusters and 3313 subclusters
organized largely according to developmental origins and revealing high diversity in midbrain and hindbrain neurons."
HPA's single-nucleus cluster types are made from the same nuclei, so a class is taken from the atlas only where HPA's
types do not hold the population apart (the uniform-method rule of CLAUDE.md puts an HPA type before a scaled atlas
cluster where both measure one population).

The classes that stay atlas-derived (9.155 (15), the owner: "yes on those classes staying atlas-derived"):

  serotonergic_neuron       cluster 397 (CLUSTER_IDS_OF_CLASS; item 37b). HPA's own "serotonergic" type is pooled into
                            no class, a third of it being an amygdala cluster that is not serotonergic (9.155 (10)).
  medial_habenula_neuron    cluster 334 (item 37b).
  the three forebrain cholinergic classes of item 37b, from subclusters of cluster 400 (SUBCLUSTER_IDS_OF_CLASS).
  purkinje_neuron           half of it: the class is the plain mean of HPA's 11 Purkinje nuclei and the other 31 nuclei
                            of cluster 314 (9.155 (13), option E; brain_cell_class_table).

How they are put on HPA's scale is open under 9.155 (15), and until it is ruled each atlas profile is scaled the way the
code has scaled atlas clusters since 21 October 2026: counts per million, divided by a trimmed mean of M values of the
profile against the mean over the HPA brain classes (peripheral_cell_classes.scaled_to_ncpm and hpa_brain_pseudobulk).
That reference is a mean of class maxima, and the Fable pass of 4 December 2026
(docs/records/2026-12/hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md, sections 6 to 8) measured that it puts an
atlas cluster 26 to 31 per cent above what HPA's own normalisation gives the same nuclei, and that it moves when the
class mapping changes; the pass recommends HPA's own method, which needs HPA's per-cluster file as a build input, or,
with no new input, the same function against the gene-wise median of the 48 types. Neither is chosen here. One reference
serves every atlas-derived profile: the brain classes with every class that has an atlas part left out
(ATLAS_SCALED_CLASSES, purkinje_neuron among them), so the factors do not depend on the order the classes are joined in.

The cluster source. The authors publish a genes x clusters aggregate of the final dataset
(adult_human_20221007_Pool_Clean.agg.loom, linked from github.com/linnarsson-lab/adult-human-brain): a loom file whose
matrix holds, per gene and cluster, the mean UMI count per nucleus (its column sums are the clusters' mean total UMI,
the "Total UMI" of the authors' cluster annotation table), with the Ensembl accession of each gene and the cluster id
and nucleus count of each column. A cluster's column divided by its sum and times a million is the cluster's pseudobulk
counts per million, the quantity HPA's nCPM is a normalisation of. On the pinned aggregate (sha256 98e60952...) clusters
397, 334 and 314 hold 1,316, 1,998 and 42 nuclei (read 28 November 2026).

The three cholinergic classes, from subclusters. The forebrain cholinergic neurons are cluster 400, and item 37b makes
them three classes, "striatal, NGFR-negative basal forebrain and NGFR-positive basal forebrain" (the owner:
"accepted"). The item 37 rulings draft (docs/item37_rulings_draft_2026-11-13.md, section 12) gives each class its
subclusters: striatal 1634 to 1636, NGFR-negative basal forebrain 1637 and 1638, and NGFR-positive basal forebrain
1641, 1642 and 1640, "which shares their OPRM1 and CD36". The aggregate is at cluster level, so these three are summed
from the atlas's own per-nucleus counts: the CZ CELLxGENE file of the Splatter supercluster (dataset version
c4a41c58-06df-47a6-96cf-24c930d7de47; its licence for these files is recorded in docs/data_sources.md), which holds all
769 nuclei of cluster 400, with each nucleus's subcluster_id in its obs table and its raw UMI counts in X. On that file
(sha256 37d97ae58bb007a8..., read 28 November 2026) cluster 400's nuclei are in subclusters 1634 (67), 1635 (130),
1636 (72), 1637 (143), 1638 (74), 1640 (21), 1641 (131) and 1642 (131), so the three classes, of 269, 217 and 283
nuclei, take every nucleus of the cluster, and their summed counts reproduce the aggregate's cluster 400 (37,626,232
UMI against 37,626,254 over the 58,223 genes the two files share, read the same day). A class's profile is the sum of
its nuclei's UMI counts per gene as counts per million, and it is scaled as a cluster class is. The file is read only
for the nuclei of the named subclusters, a row slice at a time, so memory stays small; the eleven dissection files
fetched beside it are for the cross-check of the split against anatomy and are not read here. HPA's pooled
"cholinergic" type is the separate class cholinergic_neuron of 9.155 (11), which overlaps these three and the medial
habenula class.

purkinje_neuron (9.155 (13), the owner, 4 December 2026: "option E. uniform method matters less with such a highly
contaminated source like option H and I just think option E is nicer to reason about than option B."). HPA's
"cerebellar purkinje cells" type (H) is one cerebellar cluster of 11 nuclei, all of them inside atlas cluster 314 (42
nuclei, 29 of them from pons and medulla dissections); the other 31 (R) are the cluster's reads less H's. H's reads per
gene are recovered from HPA's published values (hpa_type_reads): a type made of one cluster is its counts times one
factor, published to 0.1 nCPM, so every value is a whole number of one-read steps; on the pinned release the step is
2.386 nCPM and H totals 565,070 reads, and R, over HPA's 19,580 genes, totals 720,385 (both the 4 December record's
figures). H enters as HPA published it; R is put on the scale as the atlas classes are, which is what 9.155 (15) leaves
open (the ruling's "each put through HPA's own normalisation" holds for H and waits on (15) for R). The class is
(H + R) / 2 gene by gene. Stored beside it (purkinje_class, the builders' summaries and the table they write beside
their output): the per-gene reads of both sets, HPA's published profile, R on the nCPM scale, the donor counts of
cluster 314 (9, 29 and 4 nuclei, from the authors' cluster_annotation.xlsx as the 4 December record reads it) and the
factors used. The 31 nuclei also sit, diluted, in HPA's "tfap2b+ inhibitory" type and so in other_inhibitory_neuron,
which 9.155 (13) discloses beside that class; who drew the boundary (the atlas for 31 nuclei, HPA for 11) is recorded as
method-dependent.

History. From 21 October to 4 December 2026 noradrenergic_neuron was cluster 398 (Splat_398, 2,093 nuclei, medulla
86.6 percent and pons 12.8 percent by dissection), because the HPA release of the time absorbed the noradrenergic
neurons into its "splatter" type (DBH at most 0.7 nCPM, PHOX2A 0.4). Since 9.155 (9) the class is HPA's "noradrenergic"
type, the locus coeruleus, with cluster 398 recorded beside it and no longer a member
(brain_expression_descriptors.ATLAS_CLUSTER_RECORDED_BESIDE_CLASS). Item 37b's histaminergic class was cluster 432 and
its Purkinje class cluster 314 as ruled on 14 November 2026; since 9.155 (8) and (13) the first is HPA's "monoaminergic"
type and the second is built as above.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import hpa_cell_class_table
from mechanistic_pathway_learning.graph.peripheral_cell_classes import CLASS_COLUMN_PREFIX, hpa_brain_pseudobulk, scaled_to_ncpm

DEFAULT_SILETTI_AGGREGATE_PATH = Path("data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom")
DEFAULT_SILETTI_SPLATTER_PATH = Path("data/raw/siletti_cellxgene/supercluster_splatter.h5ad")
CLUSTER_IDS_OF_CLASS = {"serotonergic_neuron": (397,), "medial_habenula_neuron": (334,)}  # item 37b; 9.155 (10) and (15)
CLUSTER_CLASSES = tuple(CLUSTER_IDS_OF_CLASS)
SUBCLUSTER_IDS_OF_CLASS = {  # item 37b; the rulings draft, section 12
    "striatal_cholinergic_neuron": (1634, 1635, 1636),
    "ngfr_negative_basal_forebrain_cholinergic_neuron": (1637, 1638),
    "ngfr_positive_basal_forebrain_cholinergic_neuron": (1640, 1641, 1642),
}
SUBCLUSTER_CLASSES = tuple(SUBCLUSTER_IDS_OF_CLASS)
ATLAS_CLASSES = CLUSTER_CLASSES + SUBCLUSTER_CLASSES
PURKINJE_CLASS = "purkinje_neuron"
PURKINJE_CLUSTER_TYPE = "cerebellar purkinje cells"
PURKINJE_ATLAS_CLUSTER = 314
PURKINJE_HPA_NUCLEI = 11  # HPA's cerebellum cluster c-16 (the 3 December record, source C)
PURKINJE_ATLAS_DONOR_NUCLEI = (9, 29, 4)  # cluster 314's nuclei per donor, the authors' cluster_annotation.xlsx (the 4 December record)
# Every class with an atlas part, which the scale reference of the atlas-derived profiles leaves out (module docstring).
ATLAS_SCALED_CLASSES = ATLAS_CLASSES + (PURKINJE_CLASS,)
SCALING_STATUS = ("waits on decision 9.155 (15): scaled as the code scaled atlas clusters before it, a trimmed mean of M "
                  "values against the mean over the HPA brain classes")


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


def atlas_scale_reference(cell_class_table: pd.DataFrame) -> pd.Series:
    """The reference every atlas-derived profile is scaled against until 9.155 (15) is ruled: the mean over the brain
    classes of the table with the peripheral classes and every class with an atlas part left out (ATLAS_SCALED_CLASSES)."""
    return hpa_brain_pseudobulk(cell_class_table, excluded_classes=ATLAS_SCALED_CLASSES)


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
    nCPM scale, joined over the table's own genes; a missing loom adds nothing and the summary says so. The scale waits
    on 9.155 (15) (module docstring)."""
    summary: dict = {"classes": [], "scale_factor_source_units_per_ncpm": {}, "nuclei": {}, "genes_with_a_value": {}, "siletti_aggregate": None,
                     "scaling": SCALING_STATUS}
    if loom_path is None or not Path(loom_path).exists():
        return cell_class_table, summary
    profiles, nuclei = cluster_class_profiles(Path(loom_path), cluster_ids_of_class)
    reference = hpa_brain_pseudobulk(cell_class_table, excluded_classes=tuple(cluster_ids_of_class) + ATLAS_SCALED_CLASSES)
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

    X must be a CSR matrix of raw UMI counts, as the atlas's CELLxGENE files are; a non-integer value is refused. A named
    subcluster the file does not hold is refused too. The accession's version suffix is dropped and a gene with several
    columns keeps its largest, as read_cluster_aggregate does."""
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
    class, which waits on 9.155 (15). A missing file adds nothing and the summary says so. The reference leaves out
    every class with an atlas part, so it is the same whether or not the cluster classes were joined first."""
    summary: dict = {"classes": [], "scale_factor_source_units_per_ncpm": {}, "nuclei": {}, "subclusters": {}, "clusters": {},
                     "genes_with_a_value": {}, "siletti_cellxgene_file": None, "scaling": SCALING_STATUS}
    if h5ad_path is None or not Path(h5ad_path).exists():
        return cell_class_table, summary
    counts, read = subcluster_class_counts(Path(h5ad_path), subcluster_ids_of_class)
    reference = hpa_brain_pseudobulk(cell_class_table, excluded_classes=tuple(subcluster_ids_of_class) + ATLAS_SCALED_CLASSES)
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


def hpa_type_reads(cluster_table: pd.DataFrame, cluster_type: str, refusal_distance: float = 0.25) -> tuple[pd.Series, float]:
    """(Ensembl-indexed read count per gene, the nCPM of one read) of a cluster type of HPA's table that is one cluster.

    Such a type is the cluster's counts times one factor, published to 0.1 nCPM, so every value is a whole number of
    one-read steps and the smallest published value is that step rounded. The step is fitted by least squares over the
    non-zero values, first over the genes of a few reads, where the rounded step still gives the right count, then over
    growing ranges up to every gene. A value farther than refusal_distance of a step from a whole number of reads is
    refused, naming the gene, since the type is then not one cluster's counts as published. The 4 December 2026 record
    (hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md, section 5, point 3) found the Purkinje type's reads
    recoverable this way."""
    rows = cluster_table[cluster_table["Cluster type"] == cluster_type]
    if rows.empty:
        raise ValueError(f"the cluster-type table has no row of {cluster_type!r}")
    values = rows.groupby("Gene")["nCPM"].max().astype(float)
    nonzero = values[values > 0].to_numpy()
    if len(nonzero) == 0:
        raise ValueError(f"{cluster_type!r} has no non-zero value")
    step = float(nonzero.min())
    for bound in (20.0, 100.0, 1000.0, float("inf")):
        fitted = nonzero[nonzero < bound * step]
        reads = np.round(fitted / step)
        step = float((fitted * reads).sum() / (reads * reads).sum())
    reads = np.round(values / step)
    distance = (values - reads * step).abs() / step
    if (distance > refusal_distance).any():
        gene = distance.idxmax()
        raise ValueError(f"{cluster_type!r}: {gene} at {values[gene]} nCPM is {float(distance[gene]):.2f} of a step of {step:.4f} "
                         "from a whole number of reads, so the type is not one cluster's counts as published")
    return reads.astype(int).rename("reads"), step


def purkinje_class(cluster_table: pd.DataFrame, mean_umi: pd.DataFrame, nuclei: pd.Series, reference: pd.Series) -> tuple[pd.Series, pd.DataFrame, dict]:
    """(the purkinje_neuron class of 9.155 (13), Ensembl-indexed nCPM over HPA's genes; the table stored beside it; a
    summary) from HPA's cluster-type table and the atlas aggregate (read_cluster_aggregate), with R scaled against
    reference (atlas_scale_reference; waits on 9.155 (15)).

    The class is (H + R) / 2: H is HPA's published "cerebellar purkinje cells" profile, R the reads of atlas cluster 314
    less H's (hpa_type_reads), as counts per million over HPA's genes put on the nCPM scale. A gene of HPA's table that
    the aggregate lacks, or a gene where H has more reads than the cluster, is refused: either means HPA's nuclei are not
    a subset of the cluster's in these files."""
    hpa_reads, step = hpa_type_reads(cluster_table, PURKINJE_CLUSTER_TYPE)
    hpa_ncpm = cluster_table[cluster_table["Cluster type"] == PURKINJE_CLUSTER_TYPE].groupby("Gene")["nCPM"].max().astype(float)
    if PURKINJE_ATLAS_CLUSTER not in mean_umi.columns:
        raise ValueError(f"the atlas aggregate has no cluster {PURKINJE_ATLAS_CLUSTER}")
    cluster_reads = (mean_umi[PURKINJE_ATLAS_CLUSTER] * float(nuclei[PURKINJE_ATLAS_CLUSTER])).round()
    absent = hpa_reads.index.difference(cluster_reads.index)
    if len(absent):
        raise ValueError(f"{len(absent)} genes of HPA's {PURKINJE_CLUSTER_TYPE!r} are not in the atlas aggregate, e.g. {absent[0]}")
    remainder_reads = cluster_reads.reindex(hpa_reads.index) - hpa_reads
    if (remainder_reads < 0).any():
        gene = remainder_reads.idxmin()
        raise ValueError(f"{gene}: HPA's {PURKINJE_CLUSTER_TYPE!r} has {int(hpa_reads[gene])} reads, more than atlas cluster "
                         f"{PURKINJE_ATLAS_CLUSTER}'s {int(cluster_reads[gene])}")
    remainder_cpm = remainder_reads / float(remainder_reads.sum()) * 1e6
    scaled, remainder_factor = scaled_to_ncpm(remainder_cpm.to_frame("remainder"), remainder_cpm, reference)
    remainder_ncpm = scaled["remainder"]
    combined = 0.5 * (hpa_ncpm + remainder_ncpm)
    stored = pd.DataFrame({"hpa_reads": hpa_reads, "atlas_remainder_reads": remainder_reads.astype(int),
                           "hpa_ncpm": hpa_ncpm, "atlas_remainder_ncpm": remainder_ncpm, PURKINJE_CLASS + "_ncpm": combined})
    stored.index.name = "ensembl_gene_id"
    atlas_nuclei = int(nuclei[PURKINJE_ATLAS_CLUSTER])
    summary = {
        "class": PURKINJE_CLASS, "rule": "decision 9.155 (13), option E: the plain mean of HPA's nuclei (H) and the other nuclei of the atlas cluster (R)",
        "hpa_cluster_type": PURKINJE_CLUSTER_TYPE, "atlas_cluster": PURKINJE_ATLAS_CLUSTER,
        "nuclei": {"hpa": PURKINJE_HPA_NUCLEI, "atlas_cluster": atlas_nuclei, "atlas_remainder": atlas_nuclei - PURKINJE_HPA_NUCLEI},
        "atlas_cluster_donor_nuclei": list(PURKINJE_ATLAS_DONOR_NUCLEI),
        "reads": {"hpa": int(hpa_reads.sum()), "atlas_remainder": int(remainder_reads.sum())},
        "hpa_one_read_step_ncpm": step, "hpa_factor_ncpm_per_cpm": step * float(hpa_reads.sum()) / 1e6,
        "atlas_remainder_scale_factor_cpm_per_ncpm": remainder_factor, "atlas_remainder_scaling": SCALING_STATUS,
        "genes": int(len(combined)),
    }
    return combined.rename(PURKINJE_CLASS), stored, summary


def brain_cell_class_table(cluster_table: pd.DataFrame, loom_path: Path | None = DEFAULT_SILETTI_AGGREGATE_PATH) -> tuple[pd.DataFrame, pd.DataFrame | None, dict]:
    """(the brain classes of decision 9.155, Ensembl-indexed nCPM, columns class_<class>; the table stored beside
    purkinje_neuron, or None; a summary) from HPA's cluster-type table and the atlas aggregate.

    The 17 classes of HPA's types (brain_expression_descriptors.hpa_cell_class_table), with class_purkinje_neuron
    replaced by the class 9.155 (13) rules (purkinje_class). With no aggregate the Purkinje column is left out, as every
    atlas-derived class is when its source is absent, rather than left at HPA's 11 nuclei alone, which is not the class
    the owner ruled; the summary says so. The other classes with an atlas part (ATLAS_CLASSES) are joined after the
    peripheral classes by add_atlas_cluster_classes and add_atlas_subcluster_classes, so the peripheral reference is the
    mean over these classes as before."""
    table = hpa_cell_class_table(cluster_table)
    column = CLASS_COLUMN_PREFIX + PURKINJE_CLASS
    summary: dict = {"classes": [name.removeprefix(CLASS_COLUMN_PREFIX) for name in table.columns], "siletti_aggregate": None, PURKINJE_CLASS: None}
    if column not in table.columns:
        return table, None, summary
    if loom_path is None or not Path(loom_path).exists():
        summary["classes"].remove(PURKINJE_CLASS)
        summary[PURKINJE_CLASS] = "left out: the atlas aggregate it needs (9.155 (13)) was not given or is absent"
        return table.drop(columns=[column]), None, summary
    mean_umi, nuclei = read_cluster_aggregate(Path(loom_path))
    combined, stored, purkinje_summary = purkinje_class(cluster_table, mean_umi, nuclei, atlas_scale_reference(table))
    table[column] = combined.reindex(table.index)
    summary["siletti_aggregate"] = str(loom_path)
    summary[PURKINJE_CLASS] = purkinje_summary
    return table, stored, summary
