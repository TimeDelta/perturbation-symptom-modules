import math

import numpy as np
import pandas as pd
import pytest

from mechanistic_pathway_learning.graph.brain_expression_descriptors import (
    ATLAS_CLUSTER_RECORDED_BESIDE_CLASS, CELL_CLASS_OF_CLUSTER_TYPE, CLUSTER_TYPES_IN_NO_CLASS, brain_expression_blocks,
    cluster_types_not_held, counts_per_million, evaluate_gene_rule, hpa_cell_class_table, hpa_region_table,
    trimmed_mean_scale_factor)


def test_gene_rule_takes_minimum_over_and_and_maximum_over_or():
    values = {"A": 1.0, "B": 5.0, "C": 3.0}
    assert evaluate_gene_rule("A or B", values) == 5.0
    assert evaluate_gene_rule("A and B", values) == 1.0
    assert evaluate_gene_rule("A or B and C", values) == 3.0  # and binds tighter: A or (B and C)
    assert evaluate_gene_rule("(A or B) and C", values) == 3.0
    assert evaluate_gene_rule("(A and B) or (B and C)", values) == 3.0


def test_gene_rule_skips_unknown_genes_and_is_missing_when_none_known():
    values = {"A": 2.0}
    assert evaluate_gene_rule("A and UNKNOWN", values) == 2.0
    assert evaluate_gene_rule("UNKNOWN or A", values) == 2.0
    assert math.isnan(evaluate_gene_rule("X or Y", values))
    assert math.isnan(evaluate_gene_rule("", values))


def test_gene_rule_rejects_unbalanced_parentheses():
    with pytest.raises(ValueError):
        evaluate_gene_rule("(A or B", {"A": 1.0})


def test_cell_class_table_takes_the_largest_value_in_each_class_and_rejects_unknown_types():
    clusters = pd.DataFrame({"Gene": ["G1", "G1", "G1", "G1"], "Gene name": ["X"] * 4,
                             "Cluster type": ["cge derived interneurons", "mge derived interneuron", "astrocytes", "serotonergic"],
                             "nCPM": [2.0, 7.0, 1.0, 900.0]})
    table = hpa_cell_class_table(clusters)
    assert table.loc["G1", "class_cortical_interneuron"] == 7.0
    assert table.loc["G1", "class_astrocyte"] == 1.0
    assert list(table.columns) == ["class_astrocyte", "class_cortical_interneuron"], "a type in no class adds no column and no value"
    with pytest.raises(ValueError, match="no such type"):
        hpa_cell_class_table(clusters.assign(**{"Cluster type": ["no such type"] * 4}))


# --- Decision 9.155 (6) to (13), ruled 3 and 4 December 2026: the class of each of the pinned release's 48 types ---

PINNED_RELEASE_CLUSTER_TYPES = [  # the 48 types of rna_single_nuclei_cluster_type.tsv.zip (b24e46d4..., read 4 December 2026), the same in 26.0's rna_single_nuclei_cell_type.tsv.zip (e3b09b5d..., read 13 December 2026)
    "astrocytes", "bergmann glia", "brainstem vglut2+ excitatory", "ca1-3 excitatory", "ca4 excitatory", "cerebellar granular cells",
    "cerebellar purkinje cells", "cge derived interneurons", "cholinergic", "choroid plexus epithelial cells", "dentate gyrus excitatory",
    "dopaminergic", "ependymal cells", "fibroblasts", "forebrain excitatory", "forebrain projection neurons", "hypothalamic vglut2+ neurons",
    "lamp5+ glycinergic inhibitory", "lower rhombic lip-derived neurons", "lymphocytes", "macrophages & monocytes",
    "medium spiny neurons (msn)", "mge derived interneuron", "microglia", "midbrain derived inhibitory neurons",
    "midbrain–hindbrain inhibitory neurons", "monoaminergic", "msn-like neurons", "neurosecretory", "noradrenergic",
    "oligodendrocyte progenitor cells", "oligodendrocytes", "orexinergic", "other excitatory neurons", "other inhibitory", "other neuron",
    "pericytes", "pvalb+ excitatory neurons", "schwann cells", "serotonergic", "spinal peptidergic excitatory neurons",
    "subcortical vglut2+ excitatory", "tfap2b+ inhibitory", "thalamic projection neurons", "upper rhombic lip-derived neurons",
    "vascular endothelial cells", "vascular smooth muscle cells", "vglut3 neuron",
]


def test_every_type_of_the_pinned_release_has_a_class_or_is_ruled_into_none():
    assert len(PINNED_RELEASE_CLUSTER_TYPES) == 48
    assert set(CELL_CLASS_OF_CLUSTER_TYPE) | set(CLUSTER_TYPES_IN_NO_CLASS) == set(PINNED_RELEASE_CLUSTER_TYPES)
    assert not set(CELL_CLASS_OF_CLUSTER_TYPE) & set(CLUSTER_TYPES_IN_NO_CLASS)
    assert len(CELL_CLASS_OF_CLUSTER_TYPE) == 46 and set(CLUSTER_TYPES_IN_NO_CLASS) == {"serotonergic", "schwann cells"}  # (10), (12)
    assert len(set(CELL_CLASS_OF_CLUSTER_TYPE.values())) == 17, "9.155 (12): 46 of the 48 types take a class, in 17 classes"
    release = pd.DataFrame({"Gene": "G1", "Gene name": "X", "Cluster type": PINNED_RELEASE_CLUSTER_TYPES, "nCPM": 1.0})
    assert cluster_types_not_held(release) == []
    assert cluster_types_not_held(release[release["Cluster type"] != "orexinergic"]) == ["orexinergic"]
    assert hpa_cell_class_table(release).shape == (1, 17)


def test_the_classes_are_the_ones_9155_rules():
    classes = {}
    for cluster_type, cell_class in CELL_CLASS_OF_CLUSTER_TYPE.items():
        classes.setdefault(cell_class, set()).add(cluster_type)
    assert classes["excitatory_neuron"] >= {  # (6), question A, by transmitter; (7), the vglut3 neuron
        "subcortical vglut2+ excitatory", "brainstem vglut2+ excitatory", "pvalb+ excitatory neurons",
        "spinal peptidergic excitatory neurons", "other excitatory neurons", "vglut3 neuron"}
    assert classes["other_inhibitory_neuron"] >= {  # (6)
        "midbrain–hindbrain inhibitory neurons", "lamp5+ glycinergic inhibitory", "other inhibitory"}
    assert classes["medium_spiny_neuron"] == {"medium spiny neurons (msn)", "msn-like neurons"}  # (7)
    assert classes["other_neuron"] == {"other neuron"}, "(7): the residual class holds that type alone"
    assert classes["dopaminergic_neuron"] == {"dopaminergic"} and classes["histaminergic_neuron"] == {"monoaminergic"}  # (8)
    assert classes["noradrenergic_neuron"] == {"noradrenergic"}, "(9): HPA's LC Noradrenergic type alone"
    assert ATLAS_CLUSTER_RECORDED_BESIDE_CLASS == {"dopaminergic_neuron": 395, "noradrenergic_neuron": 398, "histaminergic_neuron": 432}
    assert "serotonergic_neuron" not in classes, "(10): serotonergic_neuron stays atlas cluster 397, not an HPA class"
    assert classes["cholinergic_neuron"] == {"cholinergic"} and classes["orexinergic_neuron"] == {"orexinergic"} \
        and classes["neurosecretory_neuron"] == {"neurosecretory"}  # (11)
    assert "schwann_cell" not in classes  # (12)
    assert classes["purkinje_neuron"] == {"cerebellar purkinje cells"}  # (13), HPA's part of the class
    assert len(classes["excitatory_neuron"]) == 16 and len(classes["other_inhibitory_neuron"]) == 5


def test_blocks_fill_gene_and_reaction_rows_only():
    nodes = pd.DataFrame({
        "node_id": ["GENE:A", "GENE:B", "R1", "R2", "M1"],
        "node_type": ["gene", "gene", "reaction", "reaction", "metabolite"],
        "ensembl_gene_id": ["EA", "EB", None, None, None],
        "gene_reaction_rule": [None, None, "EA and EB", "", None],
    })
    regions = pd.DataFrame({"Gene": ["EA", "EB"], "Gene name": ["A", "B"], "Brain region": ["amygdala"] * 2,
                            "TPM": [1.0, 1.0], "pTPM": [1.0, 1.0], "nTPM": [10.0, 100.0]})
    expression = hpa_region_table(regions)
    blocks = brain_expression_blocks(nodes, expression)
    assert list(blocks.index) == list(nodes.node_id)
    assert (blocks.loc["M1"] == 0.0).all()
    assert blocks.loc["GENE:A", "gene_brain_has_expression"] == 1.0
    assert blocks.loc["R1", "reaction_brain_has_expression"] == 1.0
    assert blocks.loc["R2", "reaction_brain_has_expression"] == 0.0
    assert blocks.loc["GENE:A", "gene_brain_region_amygdala"] < blocks.loc["GENE:B", "gene_brain_region_amygdala"]
    assert (blocks.filter(like="reaction_brain_").loc[["GENE:A", "GENE:B"]] == 0.0).all().all()
    assert np.isfinite(blocks.to_numpy()).all()


def test_gene_nodes_without_an_ensembl_id_are_found_by_unambiguous_symbol():
    from mechanistic_pathway_learning.graph.brain_expression_descriptors import unambiguous_symbol_to_ensembl
    mapping = unambiguous_symbol_to_ensembl(pd.Series(["A", "B", "B"]), pd.Series(["EA", "EB1", "EB2"]))
    assert mapping == {"A": "EA"}
    nodes = pd.DataFrame({
        "node_id": ["GENE:A", "GENE:B"], "node_type": ["gene", "gene"], "gene_symbol": ["A", "B"],
        "ensembl_gene_id": [None, None], "gene_reaction_rule": [None, None],
    })
    regions = pd.DataFrame({"Gene": ["EA"], "Gene name": ["A"], "Brain region": ["amygdala"], "TPM": [1.0], "pTPM": [1.0], "nTPM": [10.0]})
    blocks = brain_expression_blocks(nodes, hpa_region_table(regions), mapping)
    assert blocks.loc["GENE:A", "gene_brain_has_expression"] == 1.0
    assert blocks.loc["GENE:B", "gene_brain_has_expression"] == 0.0


def test_trimmed_mean_scale_factor_recovers_a_uniform_factor_despite_marker_genes():
    generator = np.random.default_rng(0)
    reference = pd.Series(np.exp(generator.normal(3.0, 1.5, 2000)), index=[f"g{index}" for index in range(2000)])
    values = reference * 4.0
    values.iloc[:100] *= 50.0  # markers of the population, trimmed away
    values.iloc[100:200] = 0.0  # genes it does not express, below the minimum
    assert abs(trimmed_mean_scale_factor(values, reference) - 4.0) < 1e-9


def test_counts_per_million():
    # until 4 December 2026 this sat in a test of add_dopaminergic_class, removed with the atlas dopaminergic class (9.155 (8))
    assert counts_per_million(pd.Series([1.0, 3.0])).tolist() == [250000.0, 750000.0]
