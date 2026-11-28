"""Peripheral endocrine cell classes beside the brain classes, and the per-gene expression check the transcription gate
reads (decision 9.76, the owner, 20 October 2026: "add the thyroid, pineal, pancreatic, etc. cell types"; the pituitary
split into its lineages by amendment item 37b, registered 23 November 2026).

Why they exist. Four of the sixteen transcription factors whose regulons the build dropped as not brain expressed act
through a peripheral organ whose product reaches the brain: FOXE1 drives thyroid hormone synthesis (TG, TPO, SLC5A5,
TSHR; the graph carries the route in through SLC16A2 and DIO2), CRX drives AANAT and ASMT in the pineal (melatonin),
ALX3 drives INS and SST in the islet, and ALX1 drives PRL in the pituitary, which since item 37b acts where the
lactotroph class expresses it. A factor at 0 in every brain class has
nowhere to act in a brain-only channel; a class for the organ gives its regulon a channel where it is expressed, and the
extracellular pool (brain_expression_weights.extracellular_pool_nodes) carries a product that is an extracellular
metabolite - thyroxine, triiodothyronine, melatonin - into every other class. A peptide hormone (insulin, somatostatin,
prolactin) is a protein node, which the pool does not carry, so the islet and pituitary classes propagate their own
regulons and the hormone's receptors downstream at the organ's weights only; that limit is stated here and in the
decision row rather than hidden.

The classes and their sources:

  thyroid           GTEx v10 median TPM, tissue Thyroid
  pancreatic_islet  GTEx v10 median TPM, tissue Pancreas_Islets (v10 reports the islets apart from the acini)
  pituitary_somatotroph, pituitary_lactotroph, pituitary_corticotroph, pituitary_gonadotroph, pituitary_thyrotroph,
  pituitary_stem_cell
                    the Human Protein Atlas single-cell-type table (rna_single_cell_type.tsv.zip), one class per
                    pituitary lineage it names (HPA_PITUITARY_CELL_TYPE_OF_CLASS), read as its nCPM. Item 37b: "the
                    pituitary becomes six classes, one per HPA lineage (the owner, 19 November 2026: "use HPA directly",
                    and, asked whether each lineage is a class, "separate classes")". The rulings draft
                    (docs/item37_rulings_draft_2026-11-13.md) records the table as refetched on 19 November 2026 with
                    155 cell types (sha256 beginning 2fdc5094) and splitting the pituitary into somatotrophs,
                    lactotrophs, corticotrophs, gonadotrophs, thyrotrophs and pituitary stem cells "on the nCPM scale of
                    the brain classes, so no TPM conversion applies to it". The cell-type names are taken from that
                    record, the only one in the repository (scripts/fetch_raw_sources.sh does not fetch the table, and
                    the code reads it from DEFAULT_HPA_SINGLE_CELL_TYPE_PATH when it is there); the reader refuses a
                    table that lacks one of them, so a release that names them otherwise is refused rather than read
                    as having no pituitary. Until 28 November 2026 the code read one pituitary class from GTEx v10's
                    Pituitary tissue median.
  pineal            GEO series GSE100472, "Next Generation Sequencing Study of Circadian Changes in Transcriptome of
                    Human Pineal Gland" (Bozinoski, Klein, Mason and Coon; NICHD; glands from the NDRI): RNA-seq of six
                    human pineal glands, two from deaths at mid-day (GSM2684714, GSM2684715) and four at midnight
                    (GSM2684716 to GSM2684719). GEO's NCBI-generated raw counts (GRCh38.p13, annotation release
                    109.20190905) are turned into counts per million per sample and averaged over the six glands, so
                    the column is a 24-hour-ish mean weighted two day to four night: a night-high gene such as AANAT
                    sits between its day and night levels, nearer the night. The gene is keyed by the Ensembl id of
                    NCBI's annotation table; a GeneID without one is dropped and, where several GeneIDs share an
                    Ensembl id, the largest mean is kept. GTEx and the Human Protein Atlas sample no pineal. The
                    files cannot be fetched by a script (GEO refuses automated readers); the owner supplied them.

How a tissue-level class is made commensurate with the single-nucleus classes. The brain classes are Human Protein
Atlas single-nucleus pseudobulk nCPM, and a gene's weight in a class is its expression relative to its largest class
with a half-saturation at HPA's detection threshold of 1 nCPM (brain_expression_weights.relative_expression_weights), so
the peripheral columns have to sit on the nCPM scale before the maximum over classes is taken. The HPA single-cell-type
table is on it already and is read as it stands, with no factor. Each other source is placed
there by the trimmed mean of M values (brain_expression_descriptors.trimmed_mean_scale_factor, the step the dopaminergic
class already uses), with the source's own adult brain samples as the values and the mean over the HPA brain classes as
the reference: for GTEx the mean of the thirteen brain tissue medians. The factor so found divides the source's
peripheral columns. The GEO series has no brain sample, so the pineal's factor is estimated from the pineal profile
itself against the HPA brain-class mean; that rests on most genes not differing between the pineal and the brain
pseudobulk, which is the assumption the trimmed mean already makes for every bulk tissue here, and the pineal is brain
tissue (the epithalamus), so the assumption is at least as defensible for it as for the thyroid. What the factor fixes
is the scale: how many of a source's units make one nCPM. What it cannot fix is per gene. A bulk tissue is a mixture,
so a product of one cell type is diluted by stroma, blood and, in the islet, the other endocrine lineages, and a
stromal gene is counted that the specific cell does not express (the pituitary lineage classes are read from a
single-cell-type table, not from a tissue); RNA-seq TPM is normalised by transcript length and
single-nucleus counts are not (the pineal column is CPM, which is not length-normalised either); and the nuclear
transcriptome of a nucleus differs from the whole-cell transcriptome of a tissue. The limit, stated plainly: a
peripheral class's weight is right to within the scale and wrong by the composition of the tissue, so it says whether
the organ expresses a gene and roughly how strongly against the brain classes, and it does not resolve which of the
organ's cells does. For the two uses the classes were added for this is enough: a gene at 0 in a tissue is at 0 in
every cell of it, which is what the transcription gate asks, and a tissue-specific factor such as FOXE1 (164 TPM in
thyroid, 0 in every brain class) takes a weight near 1 in its organ whatever the factor, since the weight is relative
to the gene's own largest class.

A gene absent from a source gets a missing value in that source's classes, as a gene absent from the HPA table does,
which the weight builder reads as weight 1 (nothing is known, so nothing is blocked). Before 21 October 2026 the pineal
column came from FANTOM5 CAGE through Expression Atlas E-MTAB-3358, whose gene-level table put genes with processed
pseudogenes (GAPDH, ACTB, EEF1A1) near 0 in every tissue and DDC at 0 in the pineal and lacked 1,222 of the graph's
genes; the owner fetched GSE100472 and it was replaced.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph.brain_expression_descriptors import GTEX_BRAIN_TISSUE_PREFIX, read_zipped_table, trimmed_mean_scale_factor

GTEX_TISSUE_OF_CLASS = {"thyroid": "Thyroid", "pancreatic_islet": "Pancreas_Islets"}
PINEAL_CLASS = "pineal"
GEO_PINEAL_SAMPLES = ("GSM2684714", "GSM2684715", "GSM2684716", "GSM2684717", "GSM2684718", "GSM2684719")  # two day, four night
# Amendment item 37b: one class per pituitary lineage of HPA's single-cell-type table, by the names the item 37 rulings
# draft records for the table of 19 November 2026 (module docstring).
HPA_PITUITARY_CELL_TYPE_OF_CLASS = {
    "pituitary_somatotroph": "somatotrophs", "pituitary_lactotroph": "lactotrophs", "pituitary_corticotroph": "corticotrophs",
    "pituitary_gonadotroph": "gonadotrophs", "pituitary_thyrotroph": "thyrotrophs", "pituitary_stem_cell": "pituitary stem cells",
}
PITUITARY_CLASSES = tuple(HPA_PITUITARY_CELL_TYPE_OF_CLASS)
PERIPHERAL_CLASSES = tuple(GTEX_TISSUE_OF_CLASS) + (PINEAL_CLASS,) + PITUITARY_CLASSES
CLASS_COLUMN_PREFIX = "class_"
DEFAULT_GTEX_PATH = Path("data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz")
DEFAULT_GEO_PINEAL_DIRECTORY = Path("data/raw/geo/GSE100472")
GEO_PINEAL_COUNTS_FILE = "GSE100472_raw_counts_GRCh38.p13_NCBI.tsv.gz"
GEO_PINEAL_ANNOTATION_FILE = "Human.GRCh38.p13.annot.tsv.gz"
DEFAULT_HPA_SINGLE_CELL_TYPE_PATH = Path("data/raw/hpa/rna_single_cell_type/rna_single_cell_type.tsv.zip")
HPA_CELL_TYPE_COLUMN = "Cell type"
HPA_VALUE_COLUMN = "nCPM"


def gtex_profiles(gct_path: Path) -> tuple[pd.DataFrame, pd.Series]:
    """(Ensembl-indexed median TPM of the GTEx tissues of GTEX_TISSUE_OF_CLASS, columns named by class; the mean over
    the brain tissues per gene). A gene with several Ensembl versions keeps the largest value."""
    table = pd.read_csv(gct_path, sep="\t", skiprows=2)
    missing = [tissue for tissue in GTEX_TISSUE_OF_CLASS.values() if tissue not in table.columns]
    if missing:
        raise ValueError(f"{gct_path} has no column {missing[0]}")
    brain_columns = [column for column in table.columns if column.startswith(GTEX_BRAIN_TISSUE_PREFIX)]
    if not brain_columns:
        raise ValueError(f"{gct_path} has no columns starting with {GTEX_BRAIN_TISSUE_PREFIX}")
    ensembl = table["Name"].astype(str).str.split(".").str[0]
    peripheral = pd.DataFrame({class_name: table[tissue].astype(float).to_numpy() for class_name, tissue in GTEX_TISSUE_OF_CLASS.items()})
    peripheral["brain_mean"] = table[brain_columns].astype(float).mean(axis=1).to_numpy()
    peripheral.index = pd.Index(ensembl, name="ensembl_gene_id")
    peripheral = peripheral.groupby(level=0).max()
    return peripheral[list(GTEX_TISSUE_OF_CLASS)], peripheral["brain_mean"]


def geo_pineal_profile(directory: Path) -> pd.DataFrame:
    """Ensembl-indexed mean counts per million over the six pineal glands of GSE100472, one column named PINEAL_CLASS.

    Reads GEO's raw count table (GeneID by sample) and NCBI's annotation table (GeneID to EnsemblGeneID); each sample's
    counts are divided by its column sum and multiplied by a million, the six are averaged, a GeneID without an Ensembl
    id is dropped and the largest mean is kept where several GeneIDs share one."""
    directory = Path(directory)
    counts = pd.read_csv(directory / GEO_PINEAL_COUNTS_FILE, sep="\t")
    missing = [sample for sample in GEO_PINEAL_SAMPLES if sample not in counts.columns]
    if missing:
        raise ValueError(f"{directory / GEO_PINEAL_COUNTS_FILE} has no column {missing[0]}")
    annotation = pd.read_csv(directory / GEO_PINEAL_ANNOTATION_FILE, sep="\t", usecols=["GeneID", "EnsemblGeneID"], dtype=str)
    per_sample = counts[list(GEO_PINEAL_SAMPLES)].astype(float)
    cpm = per_sample.div(per_sample.sum(axis=0), axis=1) * 1e6
    table = pd.DataFrame({"GeneID": counts["GeneID"].astype(str), PINEAL_CLASS: cpm.mean(axis=1).to_numpy()})
    table = table.merge(annotation.dropna(subset=["EnsemblGeneID"]), on="GeneID", how="inner")
    profile = table.groupby("EnsemblGeneID")[[PINEAL_CLASS]].max()
    return profile.rename_axis("ensembl_gene_id")


def hpa_pituitary_profiles(single_cell_type_path: Path) -> pd.DataFrame:
    """Ensembl-indexed nCPM of the pituitary lineages of HPA's single-cell-type table, one column per class of
    HPA_PITUITARY_CELL_TYPE_OF_CLASS, as the table gives it (no scale factor; module docstring).

    The table is HPA's long format, one row per gene and cell type, with the Ensembl id in Gene; a table without the
    cell-type or value column, or without one of the six lineages, is refused, naming what is missing and the cell types
    it does hold that name the pituitary or a -troph, so a release that renames them is caught here."""
    table = read_zipped_table(Path(single_cell_type_path))
    missing_columns = [column for column in ("Gene", HPA_CELL_TYPE_COLUMN, HPA_VALUE_COLUMN) if column not in table.columns]
    if missing_columns:
        raise ValueError(f"{single_cell_type_path} has no column {missing_columns[0]!r} (columns: {list(table.columns)})")
    held = set(table[HPA_CELL_TYPE_COLUMN].astype(str))
    missing_types = [cell_type for cell_type in HPA_PITUITARY_CELL_TYPE_OF_CLASS.values() if cell_type not in held]
    if missing_types:
        near = sorted(cell_type for cell_type in held if "pituitar" in cell_type.lower() or "troph" in cell_type.lower())
        raise ValueError(f"{single_cell_type_path} has no cell type {missing_types[0]!r}; its pituitary-like cell types: {near}")
    class_of_cell_type = {cell_type: class_name for class_name, cell_type in HPA_PITUITARY_CELL_TYPE_OF_CLASS.items()}
    lineages = table[table[HPA_CELL_TYPE_COLUMN].isin(class_of_cell_type)]
    wide = lineages.pivot_table(index="Gene", columns=HPA_CELL_TYPE_COLUMN, values=HPA_VALUE_COLUMN, aggfunc="max")
    wide = wide.rename(columns=class_of_cell_type)[list(PITUITARY_CLASSES)]
    wide.columns.name = None
    return wide.astype(float).rename_axis("ensembl_gene_id")


def hpa_brain_pseudobulk(cell_class_table: pd.DataFrame, excluded_classes: tuple[str, ...] = ()) -> pd.Series:
    """The mean nCPM over the brain cell classes per gene, the reference the scale factors are estimated against. The
    peripheral classes of this module and any class named in excluded_classes are left out, so a table that already
    carries scaled classes gives the same reference as the HPA table alone."""
    left_out = set(PERIPHERAL_CLASSES) | set(excluded_classes)
    columns = [column for column in cell_class_table.columns
               if column.startswith(CLASS_COLUMN_PREFIX) and column[len(CLASS_COLUMN_PREFIX):] not in left_out]
    if not columns:
        raise ValueError("the cell-class table has no class_ columns")
    return cell_class_table[columns].astype(float).mean(axis=1)


def scaled_to_ncpm(profiles: pd.DataFrame, source_brain: pd.Series, reference_brain: pd.Series) -> tuple[pd.DataFrame, float]:
    """(profiles divided by the source's scale factor, the factor): the trimmed mean of M values of the source's brain
    profile against the reference brain profile, so that the result is on the reference's nCPM scale."""
    factor = trimmed_mean_scale_factor(source_brain.dropna(), reference_brain.dropna())
    return profiles / factor, factor


def peripheral_class_table(cell_class_table: pd.DataFrame, gct_path: Path | None = DEFAULT_GTEX_PATH,
                           geo_pineal_directory: Path | None = DEFAULT_GEO_PINEAL_DIRECTORY,
                           hpa_single_cell_type_path: Path | None = None) -> tuple[pd.DataFrame, dict]:
    """(Ensembl-indexed table with one class_<name> column per peripheral class on the nCPM scale, a summary of the scale
    factors and gene counts). A source whose path is None or absent contributes no column, and the summary says so.
    hpa_single_cell_type_path, the source of the six pituitary lineage classes, defaults to None here and not to
    DEFAULT_HPA_SINGLE_CELL_TYPE_PATH, so a caller that does not name the table gets no pituitary class at all (the
    command-line defaults of the three build scripts name that path); its columns take no scale factor."""
    reference = hpa_brain_pseudobulk(cell_class_table)
    columns: list[pd.DataFrame] = []
    summary: dict = {"classes": [], "scale_factor_source_units_per_ncpm": {}, "genes_with_a_value": {}}
    if gct_path is not None and Path(gct_path).exists():
        profiles, source_brain = gtex_profiles(Path(gct_path))
        scaled, factor = scaled_to_ncpm(profiles, source_brain, reference)
        summary["gtex"] = str(gct_path)
        summary["scale_factor_source_units_per_ncpm"]["gtex"] = factor
        columns.append(scaled)
    else:
        summary["gtex"] = None
    pineal_counts = None if geo_pineal_directory is None else Path(geo_pineal_directory) / GEO_PINEAL_COUNTS_FILE
    if pineal_counts is not None and pineal_counts.exists() and (Path(geo_pineal_directory) / GEO_PINEAL_ANNOTATION_FILE).exists():
        profile = geo_pineal_profile(Path(geo_pineal_directory))
        # no brain sample in the series: the pineal profile itself is the value the factor is estimated from (module docstring)
        scaled, factor = scaled_to_ncpm(profile, profile[PINEAL_CLASS], reference)
        summary["geo_pineal"] = str(geo_pineal_directory)
        summary["scale_factor_source_units_per_ncpm"]["geo_pineal"] = factor
        columns.append(scaled)
    else:
        summary["geo_pineal"] = None
    if hpa_single_cell_type_path is not None and Path(hpa_single_cell_type_path).exists():
        columns.append(hpa_pituitary_profiles(Path(hpa_single_cell_type_path)))  # already nCPM: no factor (module docstring)
        summary["hpa_single_cell_type"] = str(hpa_single_cell_type_path)
    else:
        summary["hpa_single_cell_type"] = None
    for scaled in columns:
        for class_name in scaled.columns:
            summary["classes"].append(class_name)
            summary["genes_with_a_value"][class_name] = int(scaled[class_name].notna().sum())
    if not columns:
        return pd.DataFrame(index=pd.Index([], name="ensembl_gene_id")), summary
    return pd.concat([column.add_prefix(CLASS_COLUMN_PREFIX) for column in columns], axis=1).rename_axis("ensembl_gene_id"), summary


def add_peripheral_classes(cell_class_table: pd.DataFrame, gct_path: Path | None = DEFAULT_GTEX_PATH,
                           geo_pineal_directory: Path | None = DEFAULT_GEO_PINEAL_DIRECTORY,
                           hpa_single_cell_type_path: Path | None = None) -> tuple[pd.DataFrame, dict]:
    """The cell-class table (class_ columns, Ensembl-indexed) with the peripheral classes joined on over its own genes:
    a gene the brain table lacks stays unknown in every class, so the gene set the weights cover does not change, and a
    gene a peripheral source lacks is missing in that class, as the dopaminergic join leaves a gene its profile lacks.
    hpa_single_cell_type_path: see peripheral_class_table."""
    peripheral, summary = peripheral_class_table(cell_class_table, gct_path, geo_pineal_directory, hpa_single_cell_type_path)
    if peripheral.empty:
        return cell_class_table, summary
    return cell_class_table.join(peripheral, how="left"), summary
