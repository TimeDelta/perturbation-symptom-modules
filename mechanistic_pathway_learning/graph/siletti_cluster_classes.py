"""Cell classes taken from single clusters, or from named subclusters, of the adult human brain atlas, beside the classes
pooled from the Human Protein Atlas cluster types (decision 9.76, the owner, 21 October 2026: "add the Siletti atlas";
amendment item 37b, registered 23 November 2026; decision 9.155, ruled 3 and 4 December 2026, and its point (15) on the
scale, ruled 7 December 2026).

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

How they are put on HPA's scale is 9.155 (15), ruled 7 December 2026 (the owner: "9.155 switch to it as long as it
holds for the new version"): by HPA's own normalisation. A profile's counts are taken over HPA's genes as counts per
million and multiplied by HPA's factor, 1.0756 divided by the trimmed mean of M values of those counts per million
against the gene-wise median of HPA's 832 clusters' counts per million, with HPA's trims and no weighting (hpa_tmm,
hpa_method_ncpm). The median and the constant come from HPA's per-cluster file of version 26.0, a build input pinned by
SHA-256 (read_hpa_normalisation, which refuses other bytes and checks, as it reads, that every cluster's published
factor is the constant over its TMM). The Fable passes of 4 December 2026
(docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md, section 3, and
hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md, sections 7 and 8) reproduced HPA's factor this way for all
832 clusters, and measured that the route the code took from 21 October to 12 December 2026 (counts per million over
every gene of the source, divided by a trimmed mean against the mean over the HPA brain classes,
peripheral_cell_classes.scaled_to_ncpm and hpa_brain_pseudobulk) put an atlas cluster 26 to 31 per cent above what
HPA's own normalisation gives the same nuclei, and moved when the class mapping changed. That route is kept behind
scaling=SCALING_CLASS_MEAN_TRIMMED_MEAN for comparison, with its reference leaving out every class with an atlas part
(ATLAS_SCALED_CLASSES); HPA's method takes nothing from the class table, so its factors do not depend on the order the
classes are joined in either. Without the per-cluster file the atlas-derived classes are left out, as they are without
their own sources, and the builders' summaries say so.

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
figures). H enters as HPA published it; R is put through HPA's own normalisation as the atlas classes are (9.155 (13)
and (15)), so both halves are counts per million over HPA's genes times HPA's factor. The class is (H + R) / 2 gene
by gene. Stored beside it (purkinje_class, the builders' summaries and the table they write beside their output): the per-gene reads of both sets, HPA's published profile, R on the nCPM scale, the donor counts of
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

import hashlib
import io
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import hpa_cell_class_table
from mechanistic_pathway_learning.graph.peripheral_cell_classes import CLASS_COLUMN_PREFIX, hpa_brain_pseudobulk, scaled_to_ncpm

DEFAULT_SILETTI_AGGREGATE_PATH = Path("data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom")
DEFAULT_SILETTI_SPLATTER_PATH = Path("data/raw/siletti_cellxgene/supercluster_splatter.h5ad")
# HPA's per-cluster file of version 26.0, the build input of 9.155 (15) (ruled 7 December 2026), fetched and pinned by
# scripts/fetch_raw_sources.sh; read_hpa_normalisation refuses any other bytes, since the reproduction of HPA's method
# that the ruling rests on ("as long as it holds for the new version") was made on these.
DEFAULT_HPA_BRAIN_CLUSTER_PATH = Path("data/raw/hpa/rna_single_nuclei_brain_cluster/rna_single_nuclei_brain_cluster.tsv.zip")
HPA_BRAIN_CLUSTER_SHA256 = "6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6"
HPA_RELEASE = "26.0"
# HPA's TMM settings, from HPA's method page as the 4 December 2026 record quotes it (NOISeq, refColumn = "median",
# logratioTrim = 0.3, sumTrim = 0.3, doWeighting = FALSE).
HPA_TMM_LOGRATIO_TRIM = 0.3
HPA_TMM_SUM_TRIM = 0.3
# The constant of HPA's factor (factor = constant / TMM), as 9.155's ruling of 7 December 2026 states it: the geometric
# mean of the 832 clusters' TMM values on version 26.0, 1.07560 (hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md,
# section 7). The reader computes it from the file and refuses a file where it does not round to this.
HPA_TMM_CONSTANT = 1.0756
# An engineering guard, not a modelling value: the largest relative departure of a cluster's published factor times its
# TMM from the constant that read_hpa_normalisation accepts. On 26.0 the product lies between 1.07518 and 1.07597
# (the 4 December record, section 3), within 0.00040 of the constant; 0.001 leaves room for the rounding of nCPM.
HPA_METHOD_TOLERANCE = 1e-3
# How an atlas-derived profile is put on HPA's nCPM scale (9.155 (15)). "hpa_method" is the ruling of 7 December 2026:
# counts per million over HPA's genes times HPA's factor, the constant over the TMM against the gene-wise median of
# HPA's clusters' counts per million (hpa_method_ncpm). "class_mean_trimmed_mean" is what the code did from 21 October
# to 12 December 2026: counts per million over every gene of the source, divided by
# peripheral_cell_classes.scaled_to_ncpm's trimmed mean against the mean over the HPA brain classes
# (atlas_scale_reference); it is kept for comparison and is no longer the default.
SCALING_HPA_METHOD = "hpa_method"
SCALING_CLASS_MEAN_TRIMMED_MEAN = "class_mean_trimmed_mean"
ATLAS_SCALINGS = (SCALING_HPA_METHOD, SCALING_CLASS_MEAN_TRIMMED_MEAN)
DEFAULT_ATLAS_SCALING = SCALING_HPA_METHOD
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
HPA_TYPE_READS_FIRST_RANGE = 5.0  # hpa_type_reads fits the step alone over the genes of fewer than this many reads first
# HPA publishes nCPM to one decimal place, so a value of one cluster's counts lies within 0.05 nCPM of a whole number of
# reads after the shift; hpa_type_reads refuses one more than this, one publication unit, away (decision 9.175).
HPA_PUBLISHED_UNIT_NCPM = 0.1
# Every class with an atlas part, which the scale reference of the class-mean route leaves out (module docstring).
ATLAS_SCALED_CLASSES = ATLAS_CLASSES + (PURKINJE_CLASS,)
SCALING_STATUS = {
    SCALING_HPA_METHOD: ("decision 9.155 (15), ruled 7 December 2026: HPA's own method, counts per million over HPA's genes "
                         f"times {HPA_TMM_CONSTANT} over the TMM against the gene-wise median of HPA's clusters (version {HPA_RELEASE})"),
    SCALING_CLASS_MEAN_TRIMMED_MEAN: ("the route of 21 October to 12 December 2026, not the one decision 9.155 (15) rules: a trimmed "
                                      "mean of M values against the mean over the HPA brain classes"),
}
NO_HPA_NORMALISATION = ("left out: HPA's per-cluster file, which decision 9.155 (15) scales the atlas-derived classes by, "
                        "was not given or is absent")


@dataclass(frozen=True)
class HpaNormalisation:
    """What HPA's own normalisation needs from its per-cluster file (9.155 (15)): the gene-wise median of the clusters'
    counts per million over HPA's genes (the TMM reference, Ensembl-indexed) and the constant of the factor."""
    median_cpm: pd.Series
    constant: float
    clusters: int
    source: str
    sha256: str | None
    factor_times_tmm_range: tuple[float, float] = field(default=(float("nan"), float("nan")))

    def summary(self) -> dict:
        return {"source": self.source, "sha256": self.sha256, "release": HPA_RELEASE, "clusters": self.clusters,
                "genes": int(len(self.median_cpm)), "constant": self.constant,
                "published_factor_times_tmm": list(self.factor_times_tmm_range)}


def hpa_tmm(observed_cpm: pd.Series | np.ndarray, reference_cpm: pd.Series | np.ndarray,
            logratio_trim: float = HPA_TMM_LOGRATIO_TRIM, sum_trim: float = HPA_TMM_SUM_TRIM) -> float:
    """The trimmed mean of M values of observed against reference as HPA applies NOISeq's TMM, the form the 4 December
    2026 record reproduced every published factor with: over the genes positive in both, the log2 ratios M and the mean
    log2 abundances A are ranked (ties in order of position), the logratio_trim share of M and the sum_trim share of A
    are cut at each end, and 2 to the mean of the M values left is returned, unweighted. The two inputs are aligned by
    position, so pass them over the same genes in the same order."""
    observed = np.asarray(observed_cpm, dtype=float)
    reference = np.asarray(reference_cpm, dtype=float)
    held = (observed > 0) & (reference > 0)
    log_ratio = np.log2(observed[held] / reference[held])
    abundance = 0.5 * np.log2(observed[held] * reference[held])
    count = len(log_ratio)
    if count == 0:
        raise ValueError("no gene is positive in both profiles, so the TMM is not defined")

    def ranks(values: np.ndarray) -> np.ndarray:
        order = np.argsort(values, kind="stable")
        ranked = np.empty(count, dtype=np.int64)
        ranked[order] = np.arange(1, count + 1)
        return ranked

    low_ratio = int(np.floor(count * logratio_trim)) + 1
    low_sum = int(np.floor(count * sum_trim)) + 1
    ratio_rank, sum_rank = ranks(log_ratio), ranks(abundance)
    kept = (ratio_rank >= low_ratio) & (ratio_rank <= count + 1 - low_ratio) & (sum_rank >= low_sum) & (sum_rank <= count + 1 - low_sum)
    if not kept.any():
        raise ValueError("the trims leave no gene, so the TMM is not defined")
    return float(2.0 ** log_ratio[kept].mean())


def hpa_normalisation_from_clusters(reads: pd.DataFrame, published_ncpm: pd.DataFrame | None = None, source: str = "",
                                    sha256: str | None = None, expected_constant: float | None = HPA_TMM_CONSTANT,
                                    tolerance: float = HPA_METHOD_TOLERANCE) -> HpaNormalisation:
    """HpaNormalisation from HPA's per-cluster read counts (Ensembl-indexed, one column per cluster). The reference is the
    gene-wise median of the clusters' counts per million and the constant the geometric mean of their TMM values against
    it (the 4 December 2026 record, section 7). With published_ncpm (the same shape) every cluster's published factor,
    its nCPM total over its counts-per-million total, is checked against constant / TMM, and a departure beyond
    tolerance is refused, naming the cluster: HPA's method would then not be what this reproduces. A constant that does
    not round to expected_constant at its four decimals is refused too."""
    counts = reads.astype(float)
    totals = counts.sum(axis=0)
    if (totals <= 0).any():
        raise ValueError(f"{source}: cluster {totals.idxmin()} has no reads")
    cpm = counts / totals * 1e6
    median = cpm.median(axis=1)
    reference = median.to_numpy()
    tmm = pd.Series({cluster: hpa_tmm(cpm[cluster].to_numpy(), reference) for cluster in cpm.columns})
    constant = float(np.exp(np.log(tmm).mean()))
    if expected_constant is not None and round(constant, 4) != round(expected_constant, 4):
        raise ValueError(f"{source}: the geometric mean of the clusters' TMM values is {constant:.5f}, not the {expected_constant} "
                         "decision 9.155 (15) was ruled on")
    product_range = (float("nan"), float("nan"))
    if published_ncpm is not None:
        published_factor = published_ncpm.reindex(index=cpm.index, columns=cpm.columns).astype(float).sum(axis=0) / cpm.sum(axis=0)
        product = published_factor * tmm
        departure = (product / constant - 1.0).abs()
        if (departure > tolerance).any():
            cluster = departure.idxmax()
            raise ValueError(f"{source}: cluster {cluster}'s published factor times its TMM is {float(product[cluster]):.5f}, "
                             f"{float(departure[cluster]):.4%} from {constant:.5f}, beyond {tolerance:.2%}: HPA's method is not "
                             "reproduced on this file")
        product_range = (float(product.min()), float(product.max()))
    return HpaNormalisation(median_cpm=median.rename("median_cpm"), constant=constant, clusters=int(cpm.shape[1]), source=source,
                            sha256=sha256, factor_times_tmm_range=product_range)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def read_hpa_brain_clusters(path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(read counts, nCPM), each Ensembl-indexed with one column per cluster named "<Brain region> | <Cluster>", from
    HPA's rna_single_nuclei_brain_cluster.tsv.zip (one member; columns Gene, Gene name, Brain region, Cluster, Cell type,
    Read count, nCPM). A gene and cluster given twice, or a cluster missing a gene, is refused."""
    with zipfile.ZipFile(path) as archive:
        members = [name for name in archive.namelist() if name.endswith(".tsv")]
        if len(members) != 1:
            raise ValueError(f"{path}: expected one .tsv member, found {members}")
        with archive.open(members[0]) as handle:
            table = pd.read_csv(io.TextIOWrapper(handle, encoding="utf-8"), sep="\t",
                                usecols=["Gene", "Brain region", "Cluster", "Read count", "nCPM"],
                                dtype={"Gene": "category", "Brain region": "category", "Cluster": "category",
                                       "Read count": np.float64, "nCPM": np.float64})
    regions, cluster_names = table["Brain region"].cat, table["Cluster"].cat
    pair_codes, pairs = pd.factorize(regions.codes.astype(np.int64) * len(cluster_names.categories) + cluster_names.codes)
    clusters = [f"{regions.categories[pair // len(cluster_names.categories)]} | {cluster_names.categories[pair % len(cluster_names.categories)]}"
                for pair in pairs]
    cluster_codes = pair_codes
    gene_codes, genes = pd.factorize(table["Gene"].cat.codes)
    genes = table["Gene"].cat.categories[genes]
    cells = gene_codes.astype(np.int64) * len(clusters) + cluster_codes
    if len(np.unique(cells)) != len(table):
        raise ValueError(f"{path}: a gene and cluster appear more than once")
    if len(table) != len(genes) * len(clusters):
        raise ValueError(f"{path}: {len(table)} rows for {len(genes)} genes by {len(clusters)} clusters; a cluster lacks a gene")
    shape = (len(genes), len(clusters))
    index = pd.Index(genes, name="ensembl_gene_id")
    matrices = []
    for column in ("Read count", "nCPM"):
        values = np.empty(shape)
        values[gene_codes, cluster_codes] = table[column].to_numpy()
        matrices.append(pd.DataFrame(values, index=index, columns=pd.Index(clusters, name="cluster")))
    return matrices[0], matrices[1]


def read_hpa_normalisation(path: Path | None = DEFAULT_HPA_BRAIN_CLUSTER_PATH,
                           expected_sha256: str | None = HPA_BRAIN_CLUSTER_SHA256) -> HpaNormalisation | None:
    """HpaNormalisation from HPA's per-cluster file (9.155 (15)), or None when path is None or absent, which the class
    builders report as the atlas-derived classes left out. A file whose SHA-256 is not expected_sha256 is refused: the
    ruling holds for version 26.0, and a later release needs the reproduction repeated before it is read (row 9.155,
    7 December 2026). The reproduction is checked on the file as it is read (hpa_normalisation_from_clusters)."""
    if path is None or not Path(path).exists():
        return None
    measured = file_sha256(Path(path))
    if expected_sha256 is not None and measured != expected_sha256:
        raise ValueError(f"{path}: SHA-256 {measured}, not HPA version {HPA_RELEASE}'s {expected_sha256}; decision 9.155 (15) "
                         "holds for that version, and another needs HPA's method reproduced on it first")
    reads, ncpm = read_hpa_brain_clusters(Path(path))
    return hpa_normalisation_from_clusters(reads, ncpm, source=str(path), sha256=measured)


def hpa_method_ncpm(counts: pd.Series, normalisation: HpaNormalisation) -> tuple[pd.Series, float]:
    """(the profile on HPA's nCPM scale over HPA's genes, HPA's factor) for a count profile (Ensembl-indexed counts, or
    any quantity proportional to them, such as mean UMI per nucleus): counts per million over the HPA genes the profile
    holds, times the constant over the TMM against the median profile (9.155 (15)). A gene of HPA's that the profile
    lacks is missing in the result, not 0, and is left out of the counts-per-million total."""
    genes = normalisation.median_cpm.index
    held = counts.reindex(genes).dropna().astype(float)
    if held.empty or held.sum() <= 0:
        raise ValueError("the profile holds none of HPA's genes")
    cpm = held / float(held.sum()) * 1e6
    factor = normalisation.constant / hpa_tmm(cpm.to_numpy(), normalisation.median_cpm.reindex(cpm.index).to_numpy())
    return (cpm * factor).reindex(genes), float(factor)


def check_atlas_scaling(scaling: str) -> None:
    if scaling not in ATLAS_SCALINGS:
        raise ValueError(f"unknown atlas scaling {scaling!r}; expected one of {ATLAS_SCALINGS}")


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
    """The reference of the class-mean route (SCALING_CLASS_MEAN_TRIMMED_MEAN), every atlas-derived profile's from 21
    October to 12 December 2026: the mean over the brain classes of the table with the peripheral classes and every class
    with an atlas part left out (ATLAS_SCALED_CLASSES). HPA's own method (9.155 (15)) does not use it."""
    return hpa_brain_pseudobulk(cell_class_table, excluded_classes=ATLAS_SCALED_CLASSES)


def scaled_atlas_profile(profile: pd.Series, scaling: str, normalisation: HpaNormalisation | None,
                         reference: pd.Series | None) -> tuple[pd.Series, float]:
    """(an atlas profile on HPA's nCPM scale, its factor) by the route scaling names. profile is counts per million over
    every gene of the source, or anything proportional to the counts. Under SCALING_HPA_METHOD the factor multiplies
    counts per million over HPA's genes (hpa_method_ncpm, which needs normalisation); under
    SCALING_CLASS_MEAN_TRIMMED_MEAN it divides counts per million over every gene of the source (scaled_to_ncpm against
    reference)."""
    check_atlas_scaling(scaling)
    if scaling == SCALING_HPA_METHOD:
        if normalisation is None:
            raise ValueError("HPA's method needs HPA's per-cluster file (read_hpa_normalisation)")
        return hpa_method_ncpm(profile, normalisation)
    cpm = profile / float(profile.sum()) * 1e6
    scaled, factor = scaled_to_ncpm(cpm.to_frame("profile"), cpm, reference)
    return scaled["profile"], float(factor)


def atlas_scaling_summary(scaling: str, normalisation: HpaNormalisation | None) -> dict:
    """The part of a class builder's summary that says how its atlas profiles were scaled, and on what."""
    check_atlas_scaling(scaling)
    return {"scaling_route": scaling, "scaling": SCALING_STATUS[scaling],
            "factor_kind": ("hpa_factor_ncpm_per_cpm_over_hpa_genes" if scaling == SCALING_HPA_METHOD
                            else "scale_factor_source_cpm_per_ncpm"),
            "hpa_normalisation": None if normalisation is None or scaling != SCALING_HPA_METHOD else normalisation.summary()}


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
                              cluster_ids_of_class: dict[str, tuple[int, ...]] = CLUSTER_IDS_OF_CLASS,
                              hpa_normalisation: HpaNormalisation | None = None,
                              scaling: str = DEFAULT_ATLAS_SCALING) -> tuple[pd.DataFrame, dict]:
    """The cell-class table (class_ columns, Ensembl-indexed) with one class_<name> column per atlas cluster class on the
    nCPM scale, joined over the table's own genes. The scale is HPA's own method by default (9.155 (15), ruled 7
    December 2026), from hpa_normalisation (read_hpa_normalisation); scaling=SCALING_CLASS_MEAN_TRIMMED_MEAN gives the
    route of before. A missing loom, or under HPA's method a missing per-cluster file, adds nothing and the summary
    says so."""
    summary: dict = {"classes": [], "factor": {}, "nuclei": {}, "genes_with_a_value": {}, "siletti_aggregate": None,
                     **atlas_scaling_summary(scaling, hpa_normalisation)}
    if loom_path is None or not Path(loom_path).exists():
        return cell_class_table, summary
    if scaling == SCALING_HPA_METHOD and hpa_normalisation is None:
        summary["left_out"] = NO_HPA_NORMALISATION
        return cell_class_table, summary
    profiles, nuclei = cluster_class_profiles(Path(loom_path), cluster_ids_of_class)
    reference = (hpa_brain_pseudobulk(cell_class_table, excluded_classes=tuple(cluster_ids_of_class) + ATLAS_SCALED_CLASSES)
                 if scaling == SCALING_CLASS_MEAN_TRIMMED_MEAN else None)
    columns = []
    for class_name in profiles.columns:
        scaled, factor = scaled_atlas_profile(profiles[class_name], scaling, hpa_normalisation, reference)
        summary["classes"].append(class_name)
        summary["factor"][class_name] = factor
        summary["nuclei"][class_name] = nuclei[class_name]
        columns.append(scaled.rename(class_name))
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
                                 subcluster_ids_of_class: dict[str, tuple[int, ...]] = SUBCLUSTER_IDS_OF_CLASS,
                                 hpa_normalisation: HpaNormalisation | None = None,
                                 scaling: str = DEFAULT_ATLAS_SCALING) -> tuple[pd.DataFrame, dict]:
    """The cell-class table (class_ columns, Ensembl-indexed) with one class_<name> column per subcluster class on the
    nCPM scale, joined over the table's own genes: the classes are summed from a CELLxGENE file of the atlas
    (subcluster_class_counts) and scaled as add_atlas_cluster_classes scales a cluster class, by HPA's own method by
    default (9.155 (15)). A missing file, or under HPA's method a missing per-cluster file, adds nothing and the summary
    says so. Under the class-mean route the reference leaves out every class with an atlas part, so it is the same
    whether or not the cluster classes were joined first; HPA's method takes no reference from the table at all."""
    summary: dict = {"classes": [], "factor": {}, "nuclei": {}, "subclusters": {}, "clusters": {},
                     "genes_with_a_value": {}, "siletti_cellxgene_file": None, **atlas_scaling_summary(scaling, hpa_normalisation)}
    if h5ad_path is None or not Path(h5ad_path).exists():
        return cell_class_table, summary
    if scaling == SCALING_HPA_METHOD and hpa_normalisation is None:
        summary["left_out"] = NO_HPA_NORMALISATION
        return cell_class_table, summary
    counts, read = subcluster_class_counts(Path(h5ad_path), subcluster_ids_of_class)
    reference = (hpa_brain_pseudobulk(cell_class_table, excluded_classes=tuple(subcluster_ids_of_class) + ATLAS_SCALED_CLASSES)
                 if scaling == SCALING_CLASS_MEAN_TRIMMED_MEAN else None)
    columns = []
    for class_name in counts.columns:
        scaled, factor = scaled_atlas_profile(counts[class_name], scaling, hpa_normalisation, reference)
        summary["classes"].append(class_name)
        summary["factor"][class_name] = factor
        summary["nuclei"][class_name] = read[class_name]["nuclei"]
        summary["subclusters"][class_name] = read[class_name]["nuclei_by_subcluster"]
        summary["clusters"][class_name] = read[class_name]["clusters"]
        columns.append(scaled.rename(class_name))
    joined = cell_class_table.join(pd.concat(columns, axis=1).add_prefix(CLASS_COLUMN_PREFIX), how="left")
    for class_name in counts.columns:
        summary["genes_with_a_value"][class_name] = int(joined[CLASS_COLUMN_PREFIX + class_name].notna().sum())
    summary["siletti_cellxgene_file"] = str(h5ad_path)
    return joined, summary


def hpa_type_reads(cluster_table: pd.DataFrame, cluster_type: str,
                   refusal_ncpm: float = HPA_PUBLISHED_UNIT_NCPM) -> tuple[pd.Series, float, float]:
    """(Ensembl-indexed read count per gene, the nCPM of one read, the shift in nCPM the published values carry) of a
    cluster type of HPA's table that is one cluster.

    Such a type is the cluster's counts times one factor, published to 0.1 nCPM, so every value is a whole number of
    one-read steps plus at most a constant shift and the rounding. The shift is there because HPA's version 26.0 file
    (rna_single_nuclei_cell_type.tsv.zip, SHA-256 e3b09b5d...) publishes the values of the per-type file pinned before
    it (rna_single_nuclei_cluster_type.tsv.zip, b24e46d4...) or 0.1 nCPM below them: measured 13 December 2026 on the
    Purkinje type, 12,624 of its 19,580 values are the same and the other 6,956 are 0.1 lower, so one read of 2.386 nCPM
    is published as 2.3 where the earlier file had 2.4. So the fit has two parameters. The step alone is first fitted by
    least squares over the genes of fewer than five reads, starting from the smallest published value, where a start up
    to 0.1 nCPM off still gives the right counts; then the step and the shift together over growing ranges up to every
    gene. A value farther than refusal_ncpm from a whole number of reads, once the shift is taken off, is refused, naming
    the gene, since the type is then not one cluster's counts as published. The default is one publication unit, 0.1
    nCPM: rounding to one decimal place puts a value at most 0.05 nCPM off, and the rest is margin for the fit (decision
    9.175, the owner's ruling of 13 December 2026; until then the bound was a quarter of a step, chosen on 4 December
    2026 in commit aa79d83f with no recorded reason). That test can refuse only when half a step exceeds refusal_ncpm,
    so a step of twice refusal_ncpm or less is itself refused: no value could then fall outside the bound. Measured 13
    December 2026: on the earlier file the fit gives a step of 2.385997 nCPM and a shift of 0.0017, on 26.0's a step of
    2.385999 and a shift of -0.0533, and on both the same reads gene for gene (565,070 in all), the largest distance
    0.022 of a step, 0.052 nCPM.
    Until 13 December 2026 the fit took the step alone, from 20 reads up, which recovers the earlier file's reads but
    on 26.0's file locked onto a step of 2.3089 from the start of 2.3 and refused the type (ENSG00000153250 at 0.50 of
    a step). The 4 December 2026 record (hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md, section 5, point 3)
    found the Purkinje type's reads recoverable from the earlier file."""
    rows = cluster_table[cluster_table["Cluster type"] == cluster_type]
    if rows.empty:
        raise ValueError(f"the cluster-type table has no row of {cluster_type!r}")
    values = rows.groupby("Gene")["nCPM"].max().astype(float)
    nonzero = values[values > 0].to_numpy()
    if len(nonzero) == 0:
        raise ValueError(f"{cluster_type!r} has no non-zero value")
    step = float(nonzero.min())
    first_range = nonzero[nonzero < HPA_TYPE_READS_FIRST_RANGE * step]
    first_reads = np.round(first_range / step)
    step = float((first_range * first_reads).sum() / (first_reads * first_reads).sum())
    shift = 0.0
    for bound in (20.0, 100.0, 1000.0, float("inf")):
        fitted = nonzero[nonzero < bound * step]
        reads = np.round((fitted - shift) / step)
        if len(np.unique(reads)) < 2:
            step, shift = float((fitted * reads).sum() / (reads * reads).sum()), 0.0
            continue
        design = np.column_stack([reads, np.ones_like(reads)])
        (step, shift), *_ = np.linalg.lstsq(design, fitted, rcond=None)
        step, shift = float(step), float(shift)
    if step <= 2 * refusal_ncpm:
        raise ValueError(f"{cluster_type!r}: a step of {step:.4f} nCPM is no more than twice the bound of {refusal_ncpm} nCPM, so "
                         "no published value could fall outside it and the check cannot tell one cluster's counts")
    reads = np.round((values - shift) / step).where(values > 0, 0.0)
    distance_ncpm = (values - shift - reads * step).abs().where(values > 0, 0.0)
    if (distance_ncpm > refusal_ncpm).any():
        gene = distance_ncpm.idxmax()
        raise ValueError(f"{cluster_type!r}: {gene} at {values[gene]} nCPM is {float(distance_ncpm[gene]):.3f} nCPM from a whole "
                         f"number of reads of {step:.4f} nCPM after a shift of {shift:.4f}, more than {refusal_ncpm} nCPM, so the "
                         "type is not one cluster's counts as published")
    return reads.astype(int).rename("reads"), step, shift


def purkinje_class(cluster_table: pd.DataFrame, mean_umi: pd.DataFrame, nuclei: pd.Series, reference: pd.Series | None = None,
                   hpa_normalisation: HpaNormalisation | None = None,
                   scaling: str = DEFAULT_ATLAS_SCALING) -> tuple[pd.Series, pd.DataFrame, dict]:
    """(the purkinje_neuron class of 9.155 (13), Ensembl-indexed nCPM over HPA's genes; the table stored beside it; a
    summary) from HPA's cluster-type table and the atlas aggregate (read_cluster_aggregate). R is put through HPA's own
    normalisation by default (9.155 (13) and (15), hpa_normalisation from read_hpa_normalisation); under
    scaling=SCALING_CLASS_MEAN_TRIMMED_MEAN it is scaled against reference (atlas_scale_reference) as before 12 December
    2026.

    The class is (H + R) / 2: H is HPA's published "cerebellar purkinje cells" profile, R the reads of atlas cluster 314
    less H's (hpa_type_reads), as counts per million over HPA's genes put on the nCPM scale. A gene of HPA's table that
    the aggregate lacks, or a gene where H has more reads than the cluster, is refused: either means HPA's nuclei are not
    a subset of the cluster's in these files."""
    hpa_reads, step, shift = hpa_type_reads(cluster_table, PURKINJE_CLUSTER_TYPE)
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
    remainder_ncpm, remainder_factor = scaled_atlas_profile(remainder_reads.astype(float), scaling, hpa_normalisation, reference)
    remainder_ncpm = remainder_ncpm.reindex(hpa_reads.index)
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
        "hpa_one_read_step_ncpm": step, "hpa_published_shift_ncpm": shift,
        "hpa_factor_ncpm_per_cpm": step * float(hpa_reads.sum()) / 1e6,
        "atlas_remainder_factor": remainder_factor, "atlas_remainder_scaling": atlas_scaling_summary(scaling, hpa_normalisation),
        "genes": int(len(combined)),
    }
    return combined.rename(PURKINJE_CLASS), stored, summary


def brain_cell_class_table(cluster_table: pd.DataFrame, loom_path: Path | None = DEFAULT_SILETTI_AGGREGATE_PATH,
                           hpa_normalisation: HpaNormalisation | None = None,
                           scaling: str = DEFAULT_ATLAS_SCALING) -> tuple[pd.DataFrame, pd.DataFrame | None, dict]:
    """(the brain classes of decision 9.155, Ensembl-indexed nCPM, columns class_<class>; the table stored beside
    purkinje_neuron, or None; a summary) from HPA's cluster-type table, the atlas aggregate and, for the scale of the
    atlas half of purkinje_neuron, HPA's per-cluster file (hpa_normalisation; 9.155 (15)).

    The 17 classes of HPA's types (brain_expression_descriptors.hpa_cell_class_table), with class_purkinje_neuron
    replaced by the class 9.155 (13) rules (purkinje_class). With no aggregate, or under HPA's method no per-cluster
    file, the Purkinje column is left out, as every atlas-derived class is when its source is absent, rather than left
    at HPA's 11 nuclei alone, which is not the class the owner ruled; the summary says so. The other classes with an atlas part (ATLAS_CLASSES) are joined after the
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
    check_atlas_scaling(scaling)
    if scaling == SCALING_HPA_METHOD and hpa_normalisation is None:
        summary["classes"].remove(PURKINJE_CLASS)
        summary[PURKINJE_CLASS] = NO_HPA_NORMALISATION
        return table.drop(columns=[column]), None, summary
    mean_umi, nuclei = read_cluster_aggregate(Path(loom_path))
    reference = atlas_scale_reference(table) if scaling == SCALING_CLASS_MEAN_TRIMMED_MEAN else None
    combined, stored, purkinje_summary = purkinje_class(cluster_table, mean_umi, nuclei, reference, hpa_normalisation, scaling)
    table[column] = combined.reindex(table.index)
    summary["siletti_aggregate"] = str(loom_path)
    summary[PURKINJE_CLASS] = purkinje_summary
    return table, stored, summary
