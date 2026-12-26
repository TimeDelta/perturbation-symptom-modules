"""Tests for the per-node cell-class weights of the cell-class propagation channels."""
import numpy as np
import pandas as pd

import pytest

from mechanistic_pathway_learning.graph.brain_expression_weights import (ALL_CELLS_CLASS, complex_limiting_member_expression,
                                                                         extracellular_pool_nodes, node_cell_class_weights,
                                                                         relative_expression_weights)


def test_relative_weight_is_expression_over_the_top_class_plus_the_detection_threshold():
    table = pd.DataFrame({"neuron": [388.0, 2.0, 112.0], "glia": [6.0, 2.0, 5606.0]}, index=["TH", "FLAT", "MBP"])
    weights = relative_expression_weights(table)
    assert np.isclose(weights.loc["TH", "neuron"], 388 / 389)
    assert np.isclose(weights.loc["FLAT", "glia"], 2 / 3)
    assert weights.loc["MBP", "neuron"] < 0.03


def test_nodes_without_expression_get_one_and_reactions_follow_their_rule():
    nodes = pd.DataFrame({
        "node_id": ["g1", "g2", "r1", "r2", "m1", "m2"],
        "node_type": ["gene", "gene", "reaction", "reaction", "metabolite", "metabolite"],
        "ensembl_gene_id": ["E1", "E9", None, None, None, None],
        "gene_symbol": ["A", "Z", None, None, None, None],
        "gene_reaction_rule": [None, None, "E1 and E2", "", None, None],
        "compartment": [None, None, None, None, "c", "e"],
    })
    expression = pd.DataFrame({"neuron": [10.0, 1.0], "glia": [0.0, 9.0]}, index=pd.Index(["E1", "E2"], name="ensembl_gene_id"))
    weights = node_cell_class_weights(nodes, expression)
    assert np.isclose(weights.loc["g1", "neuron"], 10 / 11) and weights.loc["g1", "glia"] == 0.0
    assert (weights.loc["g2"] == 1.0).all()  # not in the table
    assert np.isclose(weights.loc["r1", "neuron"], 1 / 2) and weights.loc["r1", "glia"] == 0.0  # min(10, 1) = 1 and min(0, 9) = 0
    assert (weights.loc[["r2", "m1", "m2"]] == 1.0).all().all()  # no rule, metabolites
    assert (weights[ALL_CELLS_CLASS] == 1.0).all()
    assert extracellular_pool_nodes(nodes).tolist() == [False, False, False, False, False, True]


# --- Decision 4.2: a protein complex takes its limiting member's expression, per class ---

def complex_fixture() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Two subunits with opposite class specificities, a complex of them, and a complex with no expressed member."""
    nodes = pd.DataFrame({
        "node_id": ["gene:ABUNDANT", "gene:SCARCE", "gene:UNKNOWN", "complex:BOTH", "complex:UNKNOWN_ONLY",
                    "reaction:DOWNSTREAM"],
        "node_type": ["gene", "gene", "gene", "protein_entity", "protein_entity", "reaction"],
        "ensembl_gene_id": ["ABUNDANT", "SCARCE", None, None, None, None],
        "gene_symbol": ["ABUNDANT", "SCARCE", "UNKNOWN", None, None, None],
        "gene_reaction_rule": [None, None, None, None, None, ""],
    })
    edges = pd.DataFrame({
        "source_id": ["gene:ABUNDANT", "gene:SCARCE", "gene:UNKNOWN", "complex:BOTH"],
        "target_id": ["complex:BOTH", "complex:BOTH", "complex:UNKNOWN_ONLY", "reaction:DOWNSTREAM"],
        "relation_type": ["member_of", "member_of", "member_of", "catalyzed_by"],
    })
    class_expression = pd.DataFrame({"neuron": [1000.0, 10.0], "astrocyte": [10.0, 1000.0]},
                                    index=pd.Index(["ABUNDANT", "SCARCE"], name="ensembl_gene_id"))
    return nodes, edges, class_expression


def test_a_complex_takes_the_minimum_raw_expression_of_its_members_per_class():
    nodes, edges, class_expression = complex_fixture()
    limiting = complex_limiting_member_expression(nodes, edges, class_expression)
    assert list(limiting.index) == ["complex:BOTH"], "a complex with no expressed member must be absent, not zero"
    assert limiting.loc["complex:BOTH", "neuron"] == pytest.approx(10.0)
    assert limiting.loc["complex:BOTH", "astrocyte"] == pytest.approx(10.0)


def test_the_limiting_member_is_chosen_within_each_class_and_can_differ_between_them():
    """"per type": the scarce subunit in the neuron column is not the scarce one in the astrocyte column."""
    nodes, edges, class_expression = complex_fixture()
    limiting = complex_limiting_member_expression(nodes, edges, class_expression)
    assert limiting.loc["complex:BOTH", "neuron"] == class_expression.loc["SCARCE", "neuron"]
    assert limiting.loc["complex:BOTH", "astrocyte"] == class_expression.loc["ABUNDANT", "astrocyte"]


def test_the_minimum_is_on_raw_expression_and_not_on_the_members_relative_weights():
    """The registered order. Taking it the other way round drives a complex of differently specific subunits
    towards zero in every class, which is what docs/generated/complex_limiting_member_weight.md measures."""
    nodes, edges, class_expression = complex_fixture()
    registered = relative_expression_weights(
        complex_limiting_member_expression(nodes, edges, class_expression))
    member_weights = relative_expression_weights(class_expression)
    the_other_order = member_weights.min(axis=0)
    assert registered.loc["complex:BOTH"].max() == pytest.approx(10.0 / 11.0)
    assert the_other_order.max() < 0.02
    assert registered.loc["complex:BOTH"].max() > 20 * the_other_order.max()


def test_a_complex_with_no_expressed_member_keeps_weight_one_in_every_class():
    nodes, edges, class_expression = complex_fixture()
    weights = node_cell_class_weights(nodes, class_expression, member_edges=edges)
    assert (weights.loc["complex:UNKNOWN_ONLY", ["neuron", "astrocyte"]] == 1.0).all()


def test_omitting_the_member_edges_leaves_every_complex_flat():
    """The behaviour before decision 4.2, kept available so the change can be measured against it."""
    nodes, edges, class_expression = complex_fixture()
    without = node_cell_class_weights(nodes, class_expression)
    with_members = node_cell_class_weights(nodes, class_expression, member_edges=edges)
    assert (without.loc["complex:BOTH", ["neuron", "astrocyte"]] == 1.0).all()
    assert (with_members.loc["complex:BOTH", ["neuron", "astrocyte"]] < 1.0).all()
    for gene in ("gene:ABUNDANT", "gene:SCARCE", "gene:UNKNOWN"):
        assert without.loc[gene].equals(with_members.loc[gene]), "gene weights must not move"


# --- Decision 4.2b: the rewiring control recomputes the complex gate from the rewired membership ---

def test_the_rewired_gate_follows_the_rewired_membership():
    """The point of 4.2b: a complex's gate must come from whichever genes the rewired graph says belong to it."""
    from mechanistic_pathway_learning.graph.rewired_expression_features import rewired_complex_cell_class_weights
    nodes, edges, class_expression = complex_fixture()
    node_index = {node_id: position for position, node_id in enumerate(nodes.node_id)}
    # the real membership: ABUNDANT and SCARCE both in complex:BOTH
    real = np.array([[node_index["gene:ABUNDANT"], node_index["gene:SCARCE"]],
                     [node_index["complex:BOTH"], node_index["complex:BOTH"]]])
    # a rewiring that moves SCARCE out, leaving the complex with the abundant subunit only
    rewired = np.array([[node_index["gene:ABUNDANT"], node_index["gene:SCARCE"]],
                        [node_index["complex:BOTH"], node_index["complex:UNKNOWN_ONLY"]]])
    membership = np.array([True, True])
    before, _ = rewired_complex_cell_class_weights(nodes, real, membership, class_expression,
                                                   include_all_cells_class=False)
    after, counts = rewired_complex_cell_class_weights(nodes, rewired, membership, class_expression,
                                                       include_all_cells_class=False)
    assert before.loc["complex:BOTH", "neuron"] == pytest.approx(10.0 / 11.0), "min of the two subunits"
    assert after.loc["complex:BOTH", "neuron"] == pytest.approx(1000.0 / 1001.0), "the abundant subunit alone"
    assert counts["member_of_edges_rewired"] == 2


def test_every_complex_gets_a_row_so_a_real_gate_cannot_survive_the_rewiring():
    """A complex whose rewired members carry no expression must fall back to 1, not keep its real gate."""
    from mechanistic_pathway_learning.graph.rewired_expression_features import rewired_complex_cell_class_weights
    nodes, edges, class_expression = complex_fixture()
    node_index = {node_id: position for position, node_id in enumerate(nodes.node_id)}
    # the rewiring gives complex:BOTH only the gene with no expression
    rewired = np.array([[node_index["gene:UNKNOWN"]], [node_index["complex:BOTH"]]])
    weights, counts = rewired_complex_cell_class_weights(nodes, rewired, np.array([True]), class_expression,
                                                         include_all_cells_class=False)
    assert set(weights.index) == {"complex:BOTH", "complex:UNKNOWN_ONLY"}, "every complex needs a row"
    assert (weights.loc["complex:BOTH"] == 1.0).all()
    assert counts["complexes_with_a_rewired_gate"] == 0
    assert counts["complexes_left_flat_by_the_rewiring"] == 2


def test_the_rewired_gate_carries_the_all_cells_column_when_the_stored_table_does():
    from mechanistic_pathway_learning.graph.rewired_expression_features import rewired_complex_cell_class_weights
    nodes, edges, class_expression = complex_fixture()
    node_index = {node_id: position for position, node_id in enumerate(nodes.node_id)}
    rewired = np.array([[node_index["gene:ABUNDANT"]], [node_index["complex:BOTH"]]])
    weights, _ = rewired_complex_cell_class_weights(nodes, rewired, np.array([True]), class_expression,
                                                     include_all_cells_class=True)
    assert ALL_CELLS_CLASS in weights.columns
    assert (weights[ALL_CELLS_CLASS] == 1.0).all()


# --- Decision 9.76: peripheral endocrine classes beside the brain classes ---

import gzip  # noqa: E402
from pathlib import Path  # noqa: E402

from mechanistic_pathway_learning.graph.peripheral_cell_classes import (  # noqa: E402
    GEO_PINEAL_ANNOTATION_FILE, GEO_PINEAL_COUNTS_FILE, GEO_PINEAL_SAMPLES, add_peripheral_classes, geo_pineal_profile, gtex_profiles,
    hpa_brain_pseudobulk, peripheral_class_table, scaled_to_ncpm)


def write_peripheral_sources(directory: Path) -> tuple[Path, Path]:
    """A GTEx GCT with two brain tissues and the three peripheral tissues, and a GEO directory with raw counts and an
    annotation table. The GTEx brain columns sit at twice the HPA pseudobulk, so its scale factor is 2; the pineal counts
    are laid out so that each gene's mean CPM is twice the HPA pseudobulk too, except G4 (pineal-specific) and G1 (silent)."""
    genes = [f"G{index}" for index in range(1, 13)]
    gtex_header = ["Name", "Description", "Brain_Cortex", "Brain_Hypothalamus", "Thyroid", "Pancreas_Islets", "Pituitary", "Liver"]
    gtex_rows = [[f"ENSG{index:011d}.1", gene, str(20.0 * index), str(20.0 * index), "0" if gene != "G1" else "600", "0" if gene != "G2" else "40",
                  "0" if gene != "G3" else "8", "5"] for index, gene in enumerate(genes, start=1)]
    gct = directory / "gtex.gct"
    gct.write_text("#1.2\n12\t6\n" + "\n".join("\t".join(row) for row in [gtex_header, *gtex_rows]) + "\n")
    geo = directory / "GSE100472"
    geo.mkdir()
    # GeneIDs 1..11 map to G1..G11 (G12 has no Ensembl id and is dropped); GeneID 99 shares G4's Ensembl id with smaller counts
    count_rows = [["GeneID", *GEO_PINEAL_SAMPLES]]
    for index in range(1, 13):
        value = 0 if index == 1 else (3000 if index == 4 else 20 * index)
        count_rows.append([str(index), *[str(value)] * 6])
    count_rows.append(["99", *["1"] * 6])
    with gzip.open(geo / GEO_PINEAL_COUNTS_FILE, "wt") as handle:
        handle.write("\n".join("\t".join(row) for row in count_rows) + "\n")
    annotation_rows = [["GeneID", "Symbol", "GeneType", "EnsemblGeneID"]]
    for index in range(1, 13):
        annotation_rows.append([str(index), genes[index - 1], "protein-coding", f"ENSG{index:011d}" if index != 12 else ""])
    annotation_rows.append(["99", "G4-copy", "protein-coding", "ENSG00000000004"])
    with gzip.open(geo / GEO_PINEAL_ANNOTATION_FILE, "wt") as handle:
        handle.write("\n".join("\t".join(row) for row in annotation_rows) + "\n")
    return gct, geo


def hpa_table() -> pd.DataFrame:
    index = pd.Index([f"ENSG{index:011d}" for index in range(1, 13)], name="ensembl_gene_id")
    values = [10.0 * index for index in range(1, 13)]
    return pd.DataFrame({"class_neuron": values, "class_glia": values}, index=index)


def test_the_gtex_tissues_are_read_per_class(tmp_path: Path):
    gct, _ = write_peripheral_sources(tmp_path)
    gtex, gtex_brain = gtex_profiles(gct)
    assert list(gtex.columns) == ["thyroid", "pancreatic_islet", "pituitary"] and gtex.loc["ENSG00000000001", "thyroid"] == 600.0
    assert gtex_brain.loc["ENSG00000000002"] == 40.0, "the mean over the Brain_ tissues, the liver left out"


def test_the_geo_pineal_profile_is_mean_cpm_keyed_by_ensembl_id(tmp_path: Path):
    _, geo = write_peripheral_sources(tmp_path)
    profile = geo_pineal_profile(geo)
    column_sum = sum(20 * index for index in range(2, 13)) - 80 + 3000 + 1  # G1 at 0, G4 at 3000 instead of 80, G12 counted though dropped, GeneID 99 at 1
    assert list(profile.columns) == ["pineal"] and profile.loc["ENSG00000000004", "pineal"] == pytest.approx(3000 / column_sum * 1e6)
    assert profile.loc["ENSG00000000001", "pineal"] == 0.0, "a silent gene is 0, not missing"
    assert "ENSG00000000012" not in profile.index, "a GeneID without an Ensembl id is dropped"
    assert len(profile) == 11, "two GeneIDs sharing an Ensembl id give one row, the larger"
    with pytest.raises(ValueError, match="GSM2684714"):
        with gzip.open(geo / GEO_PINEAL_COUNTS_FILE, "wt") as handle:
            handle.write("GeneID\tOTHER\n1\t5\n")
        geo_pineal_profile(geo)


def test_a_source_is_placed_on_the_ncpm_scale_by_its_own_brain_samples(tmp_path: Path):
    gct, _ = write_peripheral_sources(tmp_path)
    gtex, gtex_brain = gtex_profiles(gct)
    scaled, factor = scaled_to_ncpm(gtex, gtex_brain, hpa_brain_pseudobulk(hpa_table()))
    assert np.isclose(factor, 2.0), "the source's brain profile is twice the HPA pseudobulk on every gene"
    assert np.isclose(scaled.loc["ENSG00000000001", "thyroid"], 300.0)


def test_the_peripheral_classes_join_the_brain_table_over_its_own_genes(tmp_path: Path):
    gct, geo = write_peripheral_sources(tmp_path)
    table, summary = add_peripheral_classes(hpa_table(), gct, geo)
    assert list(table.columns) == ["class_neuron", "class_glia", "class_thyroid", "class_pancreatic_islet", "class_pituitary", "class_pineal"]
    assert len(table) == 12, "a gene the brain table lacks is not added"
    assert np.isnan(table.loc["ENSG00000000012", "class_pineal"]), "G12 is unknown to the pineal source"
    assert table.loc["ENSG00000000004", "class_pineal"] > table.loc["ENSG00000000004", "class_neuron"]
    assert summary["classes"] == ["thyroid", "pancreatic_islet", "pituitary", "pineal"] and np.isclose(summary["scale_factor_source_units_per_ncpm"]["gtex"], 2.0)
    assert summary["scale_factor_source_units_per_ncpm"]["geo_pineal"] > 0, "estimated from the pineal profile itself: the series has no brain sample"
    without_pineal, summary_without = add_peripheral_classes(hpa_table(), gct, tmp_path / "absent")
    assert "class_pineal" not in without_pineal.columns and summary_without["geo_pineal"] is None
    assert peripheral_class_table(hpa_table(), None, None)[0].empty


def test_a_tissue_specific_factor_weighs_near_one_in_its_organ_and_zero_in_the_brain(tmp_path: Path):
    gct, geo = write_peripheral_sources(tmp_path)
    brain = hpa_table()
    brain.loc["ENSG00000000001", ["class_neuron", "class_glia"]] = 0.0  # G1: silent in the brain and the pineal, 600 TPM in the thyroid
    table, _ = add_peripheral_classes(brain, gct, geo)
    table.columns = [column.removeprefix("class_") for column in table.columns]
    weights = relative_expression_weights(table)
    assert weights.loc["ENSG00000000001", "thyroid"] > 0.99 and weights.loc["ENSG00000000001", "neuron"] == 0.0 and weights.loc["ENSG00000000001", "pineal"] == 0.0
    assert weights.loc["ENSG00000000004", "pineal"] > 0.9 and weights.loc["ENSG00000000004", "thyroid"] == 0.0
    nodes = pd.DataFrame({"node_id": ["GENE:G1", "GENE:G12"], "node_type": ["gene", "gene"], "ensembl_gene_id": ["ENSG00000000001", "ENSG00000000012"],
                          "gene_symbol": ["G1", "G12"], "gene_reaction_rule": [None, None], "compartment": [None, None]})
    node_weights = node_cell_class_weights(nodes, table)
    assert node_weights.loc["GENE:G12", "pineal"] == 1.0, "unknown to the pineal source: nothing is known, so nothing is blocked"
    assert node_weights.loc["GENE:G1", "thyroid"] > 0.99 and node_weights.loc["GENE:G1", "pineal"] == 0.0


# --- Decision 9.76 (21 October 2026): a class from one cluster of the adult human brain atlas ---

def write_cluster_aggregate(path: Path) -> None:
    """A loom-shaped HDF5 file: mean UMI per nucleus for six genes in three clusters (ids 10, 398 and 399), with the
    attributes the reader uses; G5 appears twice (two accessions of one gene) and G6 is absent from the HPA table.
    Cluster 398 was the noradrenergic class until 4 December 2026; here it is only a cluster with a marker (G4)."""
    import h5py

    genes = ["G1", "G2", "G3", "G4", "G5", "G5", "G6"]
    accessions = ["ENSG00000000001.5", "ENSG00000000002.1", "ENSG00000000003.2", "ENSG00000000004.9", "ENSG00000000005.1", "ENSG00000000005.2", "ENSG00000000099.1"]
    matrix = np.array([[10.0, 1.0, 1.0], [20.0, 2.0, 2.0], [30.0, 3.0, 3.0], [0.0, 40.0, 4.0], [1.0, 2.0, 5.0], [0.5, 1.0, 6.0], [1.0, 1.0, 7.0]])
    with h5py.File(path, "w") as handle:
        handle.create_dataset("matrix", data=matrix)
        handle.create_dataset("row_attrs/Gene", data=np.array(genes, dtype="S"))
        handle.create_dataset("row_attrs/Accession", data=np.array(accessions, dtype="S"))
        handle.create_dataset("col_attrs/Clusters", data=np.array([10, 398, 399]))
        handle.create_dataset("col_attrs/NCells", data=np.array([1000, 100, 300]))


FIXTURE_CLUSTER_CLASS = {"cluster_398_class": (398,)}


def test_the_cluster_aggregate_is_read_as_pseudobulk_cpm_per_class(tmp_path: Path):
    from mechanistic_pathway_learning.graph.siletti_cluster_classes import add_atlas_cluster_classes, cluster_class_profiles, read_cluster_aggregate

    loom = tmp_path / "agg.loom"
    write_cluster_aggregate(loom)
    mean_umi, nuclei = read_cluster_aggregate(loom)
    assert list(mean_umi.columns) == [10, 398, 399] and nuclei.to_dict() == {10: 1000, 398: 100, 399: 300}
    assert mean_umi.loc["ENSG00000000005", 398] == 2.0, "a gene with two accessions keeps its largest row"
    profiles, nuclei_of_class = cluster_class_profiles(loom, {"cluster_398_class": (398,), "pooled": (398, 399)})
    column_sum_398 = 1.0 + 2.0 + 3.0 + 40.0 + 2.0 + 1.0
    assert profiles.loc["ENSG00000000004", "cluster_398_class"] == pytest.approx(40.0 / column_sum_398 * 1e6)
    pooled_g4 = (40.0 * 100 + 4.0 * 300) / 400  # the mean per nucleus weighted by nucleus count
    pooled_sum = sum((mean_umi.loc[gene, 398] * 100 + mean_umi.loc[gene, 399] * 300) / 400 for gene in mean_umi.index)
    assert profiles.loc["ENSG00000000004", "pooled"] == pytest.approx(pooled_g4 / pooled_sum * 1e6) and nuclei_of_class == {"cluster_398_class": 100, "pooled": 400}
    with pytest.raises(ValueError, match="cluster 7"):
        cluster_class_profiles(loom, {"missing": (7,)})
    brain = pd.DataFrame({"class_neuron": [100.0, 200.0, 300.0, 1.0, 20.0], "class_glia": [100.0, 200.0, 300.0, 1.0, 20.0]},
                         index=pd.Index([f"ENSG{index:011d}" for index in range(1, 6)], name="ensembl_gene_id"))
    normalisation = fixture_normalisation(brain.index)
    with pytest.raises(ValueError, match="no cluster 397"):
        add_atlas_cluster_classes(brain, loom, hpa_normalisation=normalisation)  # the default classes are serotonergic (397) and medial habenula (334), which this aggregate lacks
    table, summary = add_atlas_cluster_classes(brain, loom, FIXTURE_CLUSTER_CLASS, normalisation)
    assert list(table.columns) == ["class_neuron", "class_glia", "class_cluster_398_class"] and len(table) == 5, "joined over the brain table's genes; G6 is not added"
    assert summary["classes"] == ["cluster_398_class"] and summary["nuclei"] == {"cluster_398_class": 100} and summary["factor"]["cluster_398_class"] > 0
    assert summary["scaling_route"] == "hpa_method" and "9.155 (15)" in summary["scaling"], "the summary names the ruled route"
    assert summary["hpa_normalisation"]["constant"] == normalisation.constant
    assert table["class_cluster_398_class"].idxmax() == "ENSG00000000004", "the cluster's marker is the class's top gene"
    weights = relative_expression_weights(table.rename(columns=lambda column: column.removeprefix("class_")))
    assert weights.loc["ENSG00000000004", "cluster_398_class"] > 0.95 and weights.loc["ENSG00000000004", "neuron"] < 0.01
    same, summary_without = add_atlas_cluster_classes(brain, tmp_path / "absent.loom", hpa_normalisation=normalisation)
    assert list(same.columns) == ["class_neuron", "class_glia"] and summary_without["siletti_aggregate"] is None and summary_without["classes"] == []
    same, summary_without = add_atlas_cluster_classes(brain, loom, FIXTURE_CLUSTER_CLASS)
    assert same is brain and summary_without["classes"] == [] and "per-cluster file" in summary_without["left_out"], \
        "without HPA's per-cluster file the class is left out, not scaled by another route"


def test_the_scale_reference_is_the_brain_classes_whatever_the_table_already_carries(tmp_path: Path):
    """The reference must not drift as classes are joined on: a table with the peripheral and atlas classes gives the same
    pseudobulk as the HPA table alone."""
    gct, geo = write_peripheral_sources(tmp_path)
    brain = hpa_table()
    with_peripheral, _ = add_peripheral_classes(brain, gct, geo)
    with_peripheral["class_serotonergic_neuron"] = 1e6
    assert hpa_brain_pseudobulk(with_peripheral, excluded_classes=("serotonergic_neuron",)).equals(hpa_brain_pseudobulk(brain))
    assert not hpa_brain_pseudobulk(with_peripheral).equals(hpa_brain_pseudobulk(brain)), "an unnamed extra class would move it"


# --- Amendment item 37b (registered 23 November 2026) and decision 9.155 (ruled 3 and 4 December 2026): the classes that
# stay atlas-derived. Built from the parked branch wave4/cell-classes-37b (f87ab5a, c739bcb) on 4 December 2026, less
# what 9.155 changed: cluster 398 (noradrenergic) and 432 (histaminergic) are HPA types now, cluster 314 is half of
# purkinje_neuron, and the pituitary lineages are not built (their table is fetched by no script). ---

from mechanistic_pathway_learning.graph import siletti_cluster_classes  # noqa: E402
from mechanistic_pathway_learning.graph.brain_expression_descriptors import trimmed_mean_scale_factor  # noqa: E402


def test_the_atlas_classes_are_the_ones_item_37b_and_9155_leave_atlas_derived():
    """9.155 (15): serotonergic (397), medial habenula (334), item 37b's three cholinergic classes and the atlas half of
    purkinje_neuron; the subcluster ids are the rulings draft's (docs/item37_rulings_draft_2026-11-13.md, section 12)."""
    assert siletti_cluster_classes.CLUSTER_IDS_OF_CLASS == {"serotonergic_neuron": (397,), "medial_habenula_neuron": (334,)}
    assert siletti_cluster_classes.SUBCLUSTER_IDS_OF_CLASS == {
        "striatal_cholinergic_neuron": (1634, 1635, 1636),
        "ngfr_negative_basal_forebrain_cholinergic_neuron": (1637, 1638),
        "ngfr_positive_basal_forebrain_cholinergic_neuron": (1640, 1641, 1642)}
    all_subclusters = [subcluster for ids in siletti_cluster_classes.SUBCLUSTER_IDS_OF_CLASS.values() for subcluster in ids]
    assert len(all_subclusters) == len(set(all_subclusters)), "no subcluster is in two classes"
    assert set(siletti_cluster_classes.ATLAS_SCALED_CLASSES) == (set(siletti_cluster_classes.CLUSTER_IDS_OF_CLASS)
                                                                 | set(siletti_cluster_classes.SUBCLUSTER_IDS_OF_CLASS) | {"purkinje_neuron"})
    from mechanistic_pathway_learning.graph.brain_expression_descriptors import CELL_CLASS_OF_CLUSTER_TYPE
    assert CELL_CLASS_OF_CLUSTER_TYPE[siletti_cluster_classes.PURKINJE_CLUSTER_TYPE] == siletti_cluster_classes.PURKINJE_CLASS
    assert not set(siletti_cluster_classes.ATLAS_CLASSES) & set(CELL_CLASS_OF_CLUSTER_TYPE.values()), \
        "an atlas-only class is not also a class of HPA's types"


def write_atlas_h5ad(path: Path, data: np.ndarray | None = None, encoding: str = "csr_matrix") -> None:
    """An AnnData-shaped HDF5 file of the CELLxGENE layout: six nuclei by four genes, X a CSR matrix of raw counts, obs
    holding cluster_id and subcluster_id as categoricals, var indexed by Ensembl id. Nuclei 0-1 are subcluster 1634,
    2 is 1635, 3 is 1637, 4 is 1641 (all cluster 400), 5 is 9999 (cluster 7); G2's accession carries a version suffix
    and G4 is a second accession of G2, so the reader keeps the larger of the two. Summed, nuclei 0-2 give G1 to G3
    2, 4 and 6 and nuclei 3-4 give 1, 2 and 3, both in proportion to the brain table of the join test."""
    import h5py

    dense = np.array([[1, 2, 3, 0], [1, 1, 1, 0], [0, 1, 2, 1], [1, 1, 3, 2], [0, 1, 0, 0], [9, 9, 9, 9]], dtype=float) if data is None else data
    indptr, indices, values = [0], [], []
    for row in dense:
        nonzero = np.flatnonzero(row)
        indices.extend(nonzero.tolist())
        values.extend(row[nonzero].tolist())
        indptr.append(len(indices))
    with h5py.File(path, "w") as handle:
        matrix = handle.create_group("X")
        matrix.attrs["encoding-type"] = encoding
        matrix.attrs["shape"] = np.array(dense.shape)
        matrix.create_dataset("data", data=np.array(values, dtype=np.float32))
        matrix.create_dataset("indices", data=np.array(indices, dtype=np.int32))
        matrix.create_dataset("indptr", data=np.array(indptr, dtype=np.int64))
        obs = handle.create_group("obs")
        for name, labels in (("subcluster_id", ["1634", "1634", "1635", "1637", "1641", "9999"]), ("cluster_id", ["400"] * 5 + ["7"])):
            categories = sorted(set(labels))
            column = obs.create_group(name)
            column.create_dataset("categories", data=np.array(categories, dtype="S"))
            column.create_dataset("codes", data=np.array([categories.index(label) for label in labels], dtype=np.int8))
        var = handle.create_group("var")
        var.attrs["_index"] = "_index"
        var.create_dataset("_index", data=np.array(["ENSG00000000001", "ENSG00000000002.3", "ENSG00000000003", "ENSG00000000002.4"], dtype="S"))


FIXTURE_SUBCLUSTER_CLASSES = {"striatal": (1634, 1635), "basal_forebrain": (1637, 1641)}


def test_the_subcluster_classes_sum_their_nuclei_counts(tmp_path: Path):
    pytest.importorskip("h5py")
    h5ad = tmp_path / "splatter.h5ad"
    write_atlas_h5ad(h5ad)
    counts, read = siletti_cluster_classes.subcluster_class_counts(h5ad, FIXTURE_SUBCLUSTER_CLASSES)
    assert list(counts.columns) == ["striatal", "basal_forebrain"] and list(counts.index) == ["ENSG00000000001", "ENSG00000000002", "ENSG00000000003"]
    assert counts.loc["ENSG00000000001", "striatal"] == 2.0 and counts.loc["ENSG00000000003", "basal_forebrain"] == 3.0
    assert counts.loc["ENSG00000000002", "striatal"] == 4.0, "the version suffix dropped; of two accessions the larger sum (4 against 1)"
    assert counts.loc["ENSG00000000002", "basal_forebrain"] == 2.0
    assert read["striatal"] == {"nuclei": 3, "nuclei_by_subcluster": {"1634": 2, "1635": 1}, "clusters": ["400"]}
    assert read["basal_forebrain"]["nuclei"] == 2 and read["basal_forebrain"]["clusters"] == ["400"], "subcluster 9999's nucleus is not read"
    with pytest.raises(ValueError, match="no subcluster 1642"):
        siletti_cluster_classes.subcluster_class_counts(h5ad, {"missing": (1641, 1642)})
    fractional = tmp_path / "normalised.h5ad"
    write_atlas_h5ad(fractional, data=np.array([[0.5, 0, 0, 0]] * 6))
    with pytest.raises(ValueError, match="non-integer"):
        siletti_cluster_classes.subcluster_class_counts(fractional, {"striatal": (1634,)})
    dense = tmp_path / "dense.h5ad"
    write_atlas_h5ad(dense, encoding="array")
    with pytest.raises(ValueError, match="expected csr_matrix"):
        siletti_cluster_classes.subcluster_class_counts(dense, {"striatal": (1634,)})


def test_the_subcluster_classes_join_on_the_ncpm_scale_against_the_brain_reference(tmp_path: Path):
    h5ad = tmp_path / "splatter.h5ad"
    write_atlas_h5ad(h5ad)
    brain = pd.DataFrame({"class_neuron": [100.0, 200.0, 300.0, 5.0], "class_glia": [100.0, 200.0, 300.0, 5.0]},
                         index=pd.Index([f"ENSG{index:011d}" for index in range(1, 5)], name="ensembl_gene_id"))
    old_route = siletti_cluster_classes.SCALING_CLASS_MEAN_TRIMMED_MEAN
    table, summary = siletti_cluster_classes.add_atlas_subcluster_classes(brain, h5ad, FIXTURE_SUBCLUSTER_CLASSES, scaling=old_route)
    assert list(table.columns) == ["class_neuron", "class_glia", "class_striatal", "class_basal_forebrain"] and len(table) == 4
    assert np.isnan(table.loc["ENSG00000000004", "class_striatal"]), "a gene the file lacks is missing, not 0"
    factor = summary["factor"]["striatal"]
    assert np.isclose(factor, 2.0 / 12.0 * 1e6 / 100.0), "counts per million of the summed counts, against the brain reference"
    assert np.allclose(table.loc[[f"ENSG{index:011d}" for index in range(1, 4)], "class_striatal"], [100.0, 200.0, 300.0])
    assert summary["nuclei"] == {"striatal": 3, "basal_forebrain": 2} and summary["siletti_cellxgene_file"] == str(h5ad)
    with_atlas_classes = brain.assign(class_serotonergic_neuron=1e6, class_purkinje_neuron=1e6)
    _, summary_after = siletti_cluster_classes.add_atlas_subcluster_classes(with_atlas_classes, h5ad, FIXTURE_SUBCLUSTER_CLASSES, scaling=old_route)
    assert summary_after["factor"] == summary["factor"], "the reference leaves out every class with an atlas part, purkinje_neuron included"
    # HPA's own method, the default since 9.155 (15): counts per million over HPA's genes times the constant over the TMM
    normalisation = fixture_normalisation(brain.index)
    by_hpa, summary_hpa = siletti_cluster_classes.add_atlas_subcluster_classes(brain, h5ad, FIXTURE_SUBCLUSTER_CLASSES, normalisation)
    counts, _ = siletti_cluster_classes.subcluster_class_counts(h5ad, FIXTURE_SUBCLUSTER_CLASSES)
    expected, expected_factor = siletti_cluster_classes.hpa_method_ncpm(counts["striatal"], normalisation)
    assert np.isclose(summary_hpa["factor"]["striatal"], expected_factor) and summary_hpa["scaling_route"] == "hpa_method"
    assert np.allclose(by_hpa["class_striatal"].dropna(), expected.dropna().reindex(by_hpa["class_striatal"].dropna().index))
    same, summary_without = siletti_cluster_classes.add_atlas_subcluster_classes(brain, tmp_path / "absent.h5ad", hpa_normalisation=normalisation)
    assert same is brain and summary_without["siletti_cellxgene_file"] is None and summary_without["classes"] == []
    same, summary_without = siletti_cluster_classes.add_atlas_subcluster_classes(brain, h5ad, FIXTURE_SUBCLUSTER_CLASSES)
    assert same is brain and "per-cluster file" in summary_without["left_out"]


def test_a_categorical_missing_value_is_no_subcluster(tmp_path: Path):
    """AnnData stores a categorical's missing value as code -1; indexed into the categories it would name the last one,
    so a nucleus with no subcluster could be read into a class. It reads as the empty string instead."""
    import h5py

    h5ad = tmp_path / "splatter.h5ad"
    write_atlas_h5ad(h5ad)
    with h5py.File(h5ad, "r+") as handle:
        codes = handle["obs"]["subcluster_id"]["codes"]
        codes[5] = -1  # nucleus 5, whose category "9999" is the last one
        assert handle["obs"]["subcluster_id"]["categories"][-1] == b"9999"
    with h5py.File(h5ad, "r") as handle:
        assert list(siletti_cluster_classes.anndata_column(handle["obs"], "subcluster_id")) == ["1634", "1634", "1635", "1637", "1641", ""]
    with pytest.raises(ValueError, match="no subcluster 9999"):
        siletti_cluster_classes.subcluster_class_counts(h5ad, {"last_category": (9999,)})


def test_the_cluster_classes_reference_leaves_out_every_class_with_an_atlas_part(tmp_path: Path):
    """add_atlas_cluster_classes leaves every class with an atlas part out of its reference, so its factors do not depend
    on whether the subcluster classes or purkinje_neuron were joined before it."""
    loom = tmp_path / "agg.loom"
    write_cluster_aggregate(loom)
    brain = pd.DataFrame({"class_neuron": [100.0, 200.0, 300.0, 1.0, 20.0], "class_glia": [100.0, 200.0, 300.0, 1.0, 20.0]},
                         index=pd.Index([f"ENSG{index:011d}" for index in range(1, 6)], name="ensembl_gene_id"))
    with_atlas_classes = brain.assign(**{"class_" + siletti_cluster_classes.SUBCLUSTER_CLASSES[0]: 1e6, "class_purkinje_neuron": 1e6})
    old_route = siletti_cluster_classes.SCALING_CLASS_MEAN_TRIMMED_MEAN
    _, alone = siletti_cluster_classes.add_atlas_cluster_classes(brain, loom, FIXTURE_CLUSTER_CLASS, scaling=old_route)
    _, after = siletti_cluster_classes.add_atlas_cluster_classes(with_atlas_classes, loom, FIXTURE_CLUSTER_CLASS, scaling=old_route)
    assert alone["classes"] == ["cluster_398_class"] and alone["scaling_route"] == "class_mean_trimmed_mean", \
        "the route of before needs no per-cluster file, so the class is joined and the comparison below is not of two empty summaries"
    assert after["factor"] == alone["factor"]
    normalisation = fixture_normalisation(brain.index)
    _, alone = siletti_cluster_classes.add_atlas_cluster_classes(brain, loom, FIXTURE_CLUSTER_CLASS, normalisation)
    _, after = siletti_cluster_classes.add_atlas_cluster_classes(with_atlas_classes, loom, FIXTURE_CLUSTER_CLASS, normalisation)
    assert after["factor"] == alone["factor"], "HPA's method takes nothing from the class table"


# --- Decision 9.155 (13), ruled 4 December 2026: purkinje_neuron as option E ---

def purkinje_cluster_table(step: float = 2.4) -> pd.DataFrame:
    """HPA's cluster-type table for five genes: the Purkinje type as one cluster's reads (1, 0, 3, 5, 1) times step,
    published to 0.1, and an astrocyte type."""
    reads = [1, 0, 3, 5, 1]
    genes = [f"ENSG{index:011d}" for index in range(1, 6)]
    rows = [{"Gene": gene, "Gene name": f"G{index}", "Cluster type": "cerebellar purkinje cells", "nCPM": round(count * step, 1)}
            for index, (gene, count) in enumerate(zip(genes, reads), start=1)]
    rows += [{"Gene": gene, "Gene name": f"G{index}", "Cluster type": "astrocytes", "nCPM": 10.0 * index} for index, gene in enumerate(genes, start=1)]
    return pd.DataFrame(rows)


def write_purkinje_aggregate(path: Path, cluster_reads: list[float], nuclei: int = 42) -> None:
    """A loom-shaped file with cluster 314 holding cluster_reads in total over five genes (mean UMI times nuclei) and a
    second cluster, 10."""
    import h5py

    accessions = [f"ENSG{index:011d}.1" for index in range(1, 6)]
    matrix = np.array([[count / nuclei, 1.0] for count in cluster_reads])
    with h5py.File(path, "w") as handle:
        handle.create_dataset("matrix", data=matrix)
        handle.create_dataset("row_attrs/Gene", data=np.array([f"G{index}" for index in range(1, 6)], dtype="S"))
        handle.create_dataset("row_attrs/Accession", data=np.array(accessions, dtype="S"))
        handle.create_dataset("col_attrs/Clusters", data=np.array([314, 10]))
        handle.create_dataset("col_attrs/NCells", data=np.array([nuclei, 100]))


def test_hpa_type_reads_recovers_one_clusters_reads_from_rounded_values():
    reads, step, shift = siletti_cluster_classes.hpa_type_reads(purkinje_cluster_table(step=2.386), "cerebellar purkinje cells")
    # With four non-zero values the fitted shift takes up part of the rounding, so the step is held to 0.01 here; the
    # tests below hold it to 0.001 over a profile of many genes, as HPA's are.
    assert reads.tolist() == [1, 0, 3, 5, 1] and abs(step - 2.386) < 0.01, "the step is fitted, not the rounded smallest value 2.4"
    with pytest.raises(ValueError, match="no row of 'no such type'"):
        siletti_cluster_classes.hpa_type_reads(purkinje_cluster_table(), "no such type")


def one_type_table(values: list[float], cluster_type: str = "cerebellar purkinje cells") -> pd.DataFrame:
    return pd.DataFrame({"Gene": [f"ENSG{index:011d}" for index in range(len(values))], "Gene name": "G",
                         "Cluster type": cluster_type, "nCPM": values})


ONE_CLUSTER_READS = [0, 1, 1, 2, 3, 4, 5, 6, 7, 9, 11, 14, 18, 23, 30, 41, 55, 76, 103, 140, 192, 260, 355, 480, 655, 890,
                     1210, 1650, 2240, 3050, 4150, 5650]


def test_hpa_type_reads_recovers_the_reads_of_values_published_below_whole_reads():
    """HPA version 26.0's per-type file publishes the earlier file's values or 0.1 nCPM below them, so one read of 2.386
    nCPM reads 2.3 (measured 13 December 2026); a fit of the step alone from that smallest value locks onto a wrong
    step, and the fit of a step and a shift recovers the counts."""
    one_read_step, published_shift = 2.386, -0.045
    values = [round(count * one_read_step + published_shift, 1) if count else 0.0 for count in ONE_CLUSTER_READS]
    assert values[1] == 2.3
    reads, step, shift = siletti_cluster_classes.hpa_type_reads(one_type_table(values), "cerebellar purkinje cells")
    assert reads.tolist() == ONE_CLUSTER_READS
    assert abs(step - one_read_step) < 0.001 and abs(shift - published_shift) < 0.05


def test_hpa_type_reads_refuses_a_type_that_is_not_one_clusters_counts():
    """The mean of two clusters whose one-read steps differ is not a whole number of either step."""
    second_cluster_reads = [0, 2, 0, 1, 5, 3, 3, 9, 2, 8, 12, 9, 25, 17, 33, 38, 61, 70, 111, 135, 201, 249, 371, 466, 671, 877,
                            1233, 1632, 2271, 3033, 4180, 5622]
    values = [round((first * 2.386 + second * 3.117) / 2, 1) for first, second in zip(ONE_CLUSTER_READS, second_cluster_reads)]
    with pytest.raises(ValueError, match="not one cluster's counts as published"):
        siletti_cluster_classes.hpa_type_reads(one_type_table(values), "cerebellar purkinje cells")


def test_hpa_type_reads_refuses_a_value_more_than_one_published_unit_from_whole_reads():
    """Decision 9.175: rounding to 0.1 nCPM puts a value at most 0.05 nCPM off, so a value of one cluster's counts moved
    0.2 nCPM is refused, and one moved 0.04 nCPM, within the rounding, is kept."""
    one_read_step = 2.386
    exact_values = [count * one_read_step for count in ONE_CLUSTER_READS]
    kept_values = [round(value, 1) for value in exact_values]
    kept_values[5] = round(exact_values[5] + 0.04, 2)
    reads, _, _ = siletti_cluster_classes.hpa_type_reads(one_type_table(kept_values), "cerebellar purkinje cells")
    assert reads.tolist() == ONE_CLUSTER_READS
    moved_values = [round(value, 1) for value in exact_values]
    moved_values[5] = round(exact_values[5] + 0.2, 1)
    with pytest.raises(ValueError, match="more than 0.1 nCPM"):
        siletti_cluster_classes.hpa_type_reads(one_type_table(moved_values), "cerebellar purkinje cells")


def test_hpa_type_reads_refuses_a_step_the_check_cannot_test():
    """With a step of 0.2 nCPM or less no value can lie more than 0.1 nCPM from a whole number of reads, so the check
    would pass anything; such a type is refused."""
    values = [round(count * 0.15, 1) if count else 0.0 for count in ONE_CLUSTER_READS]
    with pytest.raises(ValueError, match="cannot tell one cluster's counts"):
        siletti_cluster_classes.hpa_type_reads(one_type_table(values), "cerebellar purkinje cells")


def test_the_per_type_reader_takes_the_type_column_of_either_release(tmp_path: Path):
    """Version 26.0's file names the type column "Cell type", the earlier file "Cluster type"; the build reads it as
    "Cluster type", and a table with both or neither is refused."""
    import zipfile

    from mechanistic_pathway_learning.graph.brain_expression_descriptors import read_hpa_cell_type_table

    def zipped(name: str, table: pd.DataFrame) -> Path:
        path = tmp_path / f"{name}.tsv.zip"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr(f"{name}.tsv", table.to_csv(sep="\t", index=False))
        return path

    rows = {"Gene": ["ENSG00000000001"], "Gene name": ["G"], "nCPM": [2.3]}
    version_26 = read_hpa_cell_type_table(zipped("cell_type", pd.DataFrame({**rows, "Cell type": ["astrocytes"]})))
    earlier = read_hpa_cell_type_table(zipped("cluster_type", pd.DataFrame({**rows, "Cluster type": ["astrocytes"]})))
    assert version_26.equals(earlier) and "Cluster type" in version_26.columns
    for name, extra in (("both", {"Cell type": ["astrocytes"], "Cluster type": ["astrocytes"]}), ("neither", {})):
        with pytest.raises(ValueError, match="expected exactly one of the columns"):
            read_hpa_cell_type_table(zipped(name, pd.DataFrame({**rows, **extra})))


def test_purkinje_neuron_is_the_plain_mean_of_hpas_nuclei_and_the_clusters_other_nuclei(tmp_path: Path):
    """(H + R) / 2: H as HPA published it, R the cluster's reads less H's, as counts per million over HPA's genes put
    through HPA's own normalisation (9.155 (13) and (15)); the per-gene reads of both, HPA's profile and the factors are
    stored. The route of before 12 December 2026 stays reachable behind the scaling switch."""
    cluster_table = purkinje_cluster_table()
    loom = tmp_path / "agg.loom"
    write_purkinje_aggregate(loom, [3.0, 4.0, 3.0, 9.0, 1.0])  # R = 2, 4, 0, 4, 0
    normalisation = fixture_normalisation(pd.Index([f"ENSG{index:011d}" for index in range(1, 6)]))
    table, stored, summary = siletti_cluster_classes.brain_cell_class_table(cluster_table, loom, normalisation)
    hpa = cluster_table[cluster_table["Cluster type"] == "cerebellar purkinje cells"].set_index("Gene")["nCPM"]
    assert stored["hpa_reads"].tolist() == [1, 0, 3, 5, 1] and stored["atlas_remainder_reads"].tolist() == [2, 4, 0, 4, 0]
    assert stored["hpa_ncpm"].tolist() == hpa.tolist(), "HPA's published profile, unchanged"
    remainder_cpm = pd.Series([2, 4, 0, 4, 0], index=hpa.index) / 10 * 1e6
    factor = summary["purkinje_neuron"]["atlas_remainder_factor"]
    tmm = siletti_cluster_classes.hpa_tmm(remainder_cpm.to_numpy(), normalisation.median_cpm.reindex(hpa.index).to_numpy())
    assert np.isclose(factor, normalisation.constant / tmm), "HPA's factor: the constant over the TMM against the median profile"
    assert np.allclose(stored["atlas_remainder_ncpm"], remainder_cpm * factor)
    assert np.allclose(table["class_purkinje_neuron"].reindex(hpa.index), 0.5 * (hpa + remainder_cpm * factor)), "the plain mean, gene by gene"
    assert summary["purkinje_neuron"]["reads"] == {"hpa": 10, "atlas_remainder": 10}
    assert summary["purkinje_neuron"]["nuclei"] == {"hpa": 11, "atlas_cluster": 42, "atlas_remainder": 31}
    assert summary["purkinje_neuron"]["atlas_cluster_donor_nuclei"] == [9, 29, 4]
    assert np.isclose(summary["purkinje_neuron"]["hpa_factor_ncpm_per_cpm"], 2.4 * 10 / 1e6)
    assert summary["purkinje_neuron"]["atlas_remainder_scaling"]["scaling_route"] == "hpa_method"
    assert table["class_astrocyte"].tolist() == [10.0, 20.0, 30.0, 40.0, 50.0], "the other classes are HPA's, untouched"
    old, old_stored, old_summary = siletti_cluster_classes.brain_cell_class_table(
        cluster_table, loom, scaling=siletti_cluster_classes.SCALING_CLASS_MEAN_TRIMMED_MEAN)
    old_factor = old_summary["purkinje_neuron"]["atlas_remainder_factor"]
    reference = old[["class_astrocyte"]].mean(axis=1)  # the reference leaves purkinje_neuron out: astrocytes alone here
    assert np.isclose(old_factor, trimmed_mean_scale_factor(remainder_cpm, reference))
    assert np.allclose(old_stored["atlas_remainder_ncpm"], remainder_cpm / old_factor)


def test_purkinje_neuron_is_left_out_without_the_aggregate_and_refused_when_hpa_is_not_inside_the_cluster(tmp_path: Path):
    cluster_table = purkinje_cluster_table()
    normalisation = fixture_normalisation(pd.Index([f"ENSG{index:011d}" for index in range(1, 6)]))
    table, stored, summary = siletti_cluster_classes.brain_cell_class_table(cluster_table, tmp_path / "absent.loom", normalisation)
    assert "class_purkinje_neuron" not in table.columns and stored is None, "not left at HPA's 11 nuclei, which the owner did not rule"
    assert summary["classes"] == ["astrocyte"] and "left out" in summary["purkinje_neuron"]
    loom = tmp_path / "agg.loom"
    write_purkinje_aggregate(loom, [3.0, 4.0, 3.0, 9.0, 1.0])
    table, stored, summary = siletti_cluster_classes.brain_cell_class_table(cluster_table, loom)
    assert "class_purkinje_neuron" not in table.columns and stored is None and "per-cluster file" in summary["purkinje_neuron"], \
        "without HPA's per-cluster file the atlas half has no ruled scale, so the class is left out"
    write_purkinje_aggregate(loom, [3.0, 4.0, 2.0, 9.0, 1.0])  # gene 3: HPA has 3 reads, the cluster 2
    with pytest.raises(ValueError, match="more than atlas cluster 314"):
        siletti_cluster_classes.brain_cell_class_table(cluster_table, loom, normalisation)


def recording_reader(calls: dict, name: str):
    """A stand-in for a class reader that records the sources it is handed: its paths, and for the atlas readers the
    HPA normalisation as the string "normalisation" (the class-id mapping between them is left out)."""
    def record(table, *arguments):
        calls[name] = tuple("normalisation" if isinstance(argument, siletti_cluster_classes.HpaNormalisation) else argument
                            for argument in arguments if not isinstance(argument, dict))
        return table, {}
    return record


def test_the_graph_build_hands_each_class_source_to_its_reader(monkeypatch, tmp_path: Path):
    """load_cell_class_expression passes the atlas aggregate to the brain classes (purkinje_neuron) and to the cluster
    classes, and the Splatter file to the subcluster classes, each with HPA's normalisation read once from the
    per-cluster file (9.155 (15)), so the transcription gate reads the classes the weight builder reads."""
    from mechanistic_pathway_learning.graph import brain_expression_descriptors, build_physiology_graph, peripheral_cell_classes

    cluster_table = pd.DataFrame({"Gene": ["ENSG00000000001", "ENSG00000000002"], "Gene name": ["G1", "G2"]})
    brain = pd.DataFrame({"class_neuron": [5.0, 0.0]}, index=pd.Index(["ENSG00000000001", "ENSG00000000002"], name="ensembl_gene_id"))
    calls: dict = {}
    normalisation = fixture_normalisation(brain.index)

    def brain_classes(table, aggregate, hpa_normalisation):
        calls["brain"] = (aggregate, "normalisation" if hpa_normalisation is normalisation else hpa_normalisation)
        return brain, None, {"classes": ["neuron"]}

    def read_normalisation(path):
        calls["hpa_brain_cluster"] = path
        return normalisation

    monkeypatch.setattr(siletti_cluster_classes, "read_hpa_normalisation", read_normalisation)
    monkeypatch.setattr(brain_expression_descriptors, "read_hpa_cell_type_table", lambda path: cluster_table)
    monkeypatch.setattr(siletti_cluster_classes, "brain_cell_class_table", brain_classes)
    monkeypatch.setattr(peripheral_cell_classes, "add_peripheral_classes", recording_reader(calls, "peripheral"))
    monkeypatch.setattr(siletti_cluster_classes, "add_atlas_cluster_classes", recording_reader(calls, "cluster"))
    monkeypatch.setattr(siletti_cluster_classes, "add_atlas_subcluster_classes", recording_reader(calls, "subcluster"))
    aggregate, splatter = tmp_path / "aggregate.loom", tmp_path / "splatter.h5ad"
    aggregate.write_bytes(b""), splatter.write_bytes(b"")
    expression, summary = build_physiology_graph.load_cell_class_expression(
        Path("hpa.zip"), Path("gtex.gct"), Path("geo"), aggregate, splatter, Path("cluster.tsv.zip"))
    assert calls == {"hpa_brain_cluster": Path("cluster.tsv.zip"), "brain": (aggregate, "normalisation"), "peripheral": (Path("gtex.gct"), Path("geo")),
                     "cluster": (aggregate, "normalisation"), "subcluster": (splatter, "normalisation")}
    assert summary["brain_classes"] == {"classes": ["neuron"]} and len(expression) == 2


def test_the_weight_builder_hands_each_class_source_to_its_reader(monkeypatch, tmp_path: Path):
    """assemble_class_expression reads the aggregate for purkinje_neuron even with the atlas-derived classes left out
    (--no-peripheral-classes), and for the cluster classes only when they are asked for; HPA's normalisation is read
    once and handed to every atlas reader (9.155 (15))."""
    from experiments import build_cell_class_weights

    brain = pd.DataFrame({"class_neuron": [5.0]}, index=pd.Index(["ENSG00000000001"], name="ensembl_gene_id"))
    normalisation = fixture_normalisation(brain.index)
    aggregate, splatter = tmp_path / "aggregate.loom", tmp_path / "splatter.h5ad"
    aggregate.write_bytes(b""), splatter.write_bytes(b"")
    for atlas_derived_classes in (True, False):
        calls: dict = {}

        def brain_classes(table, aggregate, hpa_normalisation):
            calls["brain"] = (aggregate, "normalisation" if hpa_normalisation is normalisation else hpa_normalisation)
            return brain, None, {"classes": ["neuron"]}

        def read_normalisation(path):
            calls["hpa_brain_cluster"] = path
            return normalisation

        monkeypatch.setattr(build_cell_class_weights, "read_hpa_normalisation", read_normalisation)
        monkeypatch.setattr(build_cell_class_weights, "read_hpa_cell_type_table", lambda path: None)
        monkeypatch.setattr(build_cell_class_weights, "brain_cell_class_table", brain_classes)
        monkeypatch.setattr(build_cell_class_weights, "add_peripheral_classes", recording_reader(calls, "peripheral"))
        monkeypatch.setattr(build_cell_class_weights, "add_atlas_cluster_classes", recording_reader(calls, "cluster"))
        monkeypatch.setattr(build_cell_class_weights, "add_atlas_subcluster_classes", recording_reader(calls, "subcluster"))
        class_expression, summary, stored = build_cell_class_weights.assemble_class_expression(
            Path("hpa.zip"), Path("gtex.gct"), Path("geo"), aggregate, splatter, atlas_derived_classes=atlas_derived_classes,
            hpa_brain_cluster=Path("cluster.tsv.zip"))
        expected_atlas = (aggregate if atlas_derived_classes else None, "normalisation")
        expected_splatter = (splatter if atlas_derived_classes else None, "normalisation")
        assert calls == {"hpa_brain_cluster": Path("cluster.tsv.zip"), "brain": (aggregate, "normalisation"), "peripheral": (Path("gtex.gct"), Path("geo")),
                         "cluster": expected_atlas, "subcluster": expected_splatter}
        assert list(class_expression.columns) == ["neuron"] and stored is None
        assert set(summary) == {"brain_classes", "peripheral_classes", "atlas_cluster_classes", "atlas_subcluster_classes"}


# --- Decision 9.155 (15), ruled 7 December 2026: the atlas-derived classes are put on HPA's scale by HPA's own method ---

def fixture_normalisation(genes: pd.Index, constant: float = 1.05) -> "siletti_cluster_classes.HpaNormalisation":
    """An HpaNormalisation over genes whose median profile rises with the gene's position, built directly so a test can
    follow the arithmetic; read_hpa_normalisation is tested on its own below."""
    median = pd.Series(np.arange(1, len(genes) + 1, dtype=float) * 1e5, index=pd.Index(genes, name="ensembl_gene_id"))
    return siletti_cluster_classes.HpaNormalisation(median_cpm=median, constant=constant, clusters=3, source="fixture", sha256=None)


def record_tmm(observed: pd.Series, reference: pd.Series, logratio_trim: float = 0.3, sum_trim: float = 0.3) -> float:
    """The TMM as the Fable pass of 4 December 2026 wrote it (docs/records/2026-12/
    hpa_purkinje_combination_and_atlas_scaling_2026-12-04/shared.py, tmm), the form that reproduced HPA's 832 factors."""
    held = (observed > 0) & (reference > 0)
    log_ratio = np.log2(observed[held] / reference[held])
    abundance = 0.5 * np.log2(observed[held] * reference[held])
    count = len(log_ratio)
    low_ratio = int(np.floor(count * logratio_trim)) + 1
    low_sum = int(np.floor(count * sum_trim)) + 1
    ratio_rank, sum_rank = log_ratio.rank(method="first"), abundance.rank(method="first")
    kept = (ratio_rank >= low_ratio) & (ratio_rank <= count + 1 - low_ratio) & (sum_rank >= low_sum) & (sum_rank <= count + 1 - low_sum)
    return float(2 ** log_ratio[kept].mean())


def synthetic_hpa_clusters(seed: int = 3, genes: int = 400, clusters: int = 6) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(read counts, nCPM published to 0.1 as HPA's method makes them) for a few clusters of negative-binomial-like
    counts with ties and zeros, the nCPM made by the TMM of the record against the gene-wise median."""
    generator = np.random.default_rng(seed)
    base = generator.gamma(0.6, 200.0, size=genes)
    reads = pd.DataFrame({f"region | c-{index}": generator.poisson(base * generator.gamma(2.0, 0.5, size=genes) * (1 + index))
                          for index in range(clusters)},
                         index=pd.Index([f"ENSG{index:011d}" for index in range(1, genes + 1)], name="ensembl_gene_id")).astype(float)
    cpm = reads / reads.sum() * 1e6
    median = cpm.median(axis=1)
    tmm = pd.Series({cluster: record_tmm(cpm[cluster], median) for cluster in cpm.columns})
    constant = float(np.exp(np.log(tmm).mean()))
    return reads, (cpm * (constant / tmm)).round(1)


def test_hpa_tmm_is_the_records_tmm():
    """hpa_tmm (numpy, ties broken by position) gives the record's pandas TMM, and a profile proportional to the
    reference gives the proportion."""
    reads, _ = synthetic_hpa_clusters()
    cpm = reads / reads.sum() * 1e6
    median = cpm.median(axis=1)
    for cluster in cpm.columns:
        assert np.isclose(siletti_cluster_classes.hpa_tmm(cpm[cluster].to_numpy(), median.to_numpy()), record_tmm(cpm[cluster], median), rtol=1e-12)
    assert np.isclose(siletti_cluster_classes.hpa_tmm(2.5 * median.to_numpy(), median.to_numpy()), 2.5)
    with pytest.raises(ValueError, match="no gene is positive"):
        siletti_cluster_classes.hpa_tmm(np.zeros(3), np.ones(3))


def test_the_normalisation_is_the_median_and_the_geometric_mean_and_checks_the_published_factors():
    reads, ncpm = synthetic_hpa_clusters()
    normalisation = siletti_cluster_classes.hpa_normalisation_from_clusters(reads, ncpm, source="synthetic", expected_constant=None)
    cpm = reads / reads.sum() * 1e6
    assert normalisation.median_cpm.equals(cpm.median(axis=1).rename("median_cpm")) and normalisation.clusters == 6
    tmm = [record_tmm(cpm[cluster], cpm.median(axis=1)) for cluster in cpm.columns]
    assert np.isclose(normalisation.constant, np.exp(np.mean(np.log(tmm))))
    low, high = normalisation.factor_times_tmm_range
    assert abs(low / normalisation.constant - 1) < 1e-3 and abs(high / normalisation.constant - 1) < 1e-3
    for cluster in reads.columns:  # a cluster's own counts by HPA's method are its published nCPM, the property the ruling rests on
        scaled, _ = siletti_cluster_classes.hpa_method_ncpm(reads[cluster], normalisation)
        assert np.allclose(scaled, ncpm[cluster], atol=0.051)
    drifted = ncpm.copy()
    drifted["region | c-2"] *= 1.01
    with pytest.raises(ValueError, match="region \\| c-2.*not reproduced"):
        siletti_cluster_classes.hpa_normalisation_from_clusters(reads, drifted, source="synthetic", expected_constant=None)
    assert round(normalisation.constant, 4) != 1.0756
    with pytest.raises(ValueError, match="not the 1.0756"):
        siletti_cluster_classes.hpa_normalisation_from_clusters(reads, ncpm, source="synthetic")


def test_hpa_method_leaves_a_gene_the_profile_lacks_missing():
    """The gene the profile lacks is a middle one and the median profile is not in gene order, so the reference must be
    aligned to the profile's genes by name: a positional slice of the median profile gives another factor."""
    genes = pd.Index([f"ENSG{index:011d}" for index in range(1, 11)], name="ensembl_gene_id")
    median = pd.Series(np.array([7, 1, 9, 3, 10, 2, 8, 4, 6, 5], dtype=float) * 1e5, index=genes)
    normalisation = siletti_cluster_classes.HpaNormalisation(median_cpm=median, constant=1.05, clusters=3, source="fixture", sha256=None)
    held = genes.drop("ENSG00000000003")
    profile = median.reindex(held) * np.array([1, 1.2, 0.9, 1.1, 1, 1, 0.95, 1.05, 1])
    scaled, factor = siletti_cluster_classes.hpa_method_ncpm(profile.reindex(list(held) + ["ENSG_NOT_HPA"], fill_value=1e6), normalisation)
    assert np.isnan(scaled["ENSG00000000003"]) and list(scaled.index) == list(genes), "over HPA's genes only"
    cpm = profile / profile.sum() * 1e6
    assert np.isclose(factor, 1.05 / siletti_cluster_classes.hpa_tmm(cpm.to_numpy(), median.reindex(held).to_numpy()))
    positional = 1.05 / siletti_cluster_classes.hpa_tmm(cpm.to_numpy(), median.to_numpy()[:len(cpm)])
    assert not np.isclose(factor, positional), "the fixture tells alignment by name from alignment by position"
    assert np.allclose(scaled.drop("ENSG00000000003"), cpm * factor), "a gene outside HPA's genes is not in the counts-per-million total"


def write_hpa_brain_cluster_zip(path: Path, reads: pd.DataFrame, ncpm: pd.DataFrame, duplicate: bool = False) -> Path:
    import zipfile

    rows = []
    for cluster in reads.columns:
        region, name = cluster.split(" | ")
        for gene in reads.index:
            rows.append({"Gene": gene, "Gene name": "G" + gene[-4:], "Brain region": region, "Cluster": name, "Cell type": "astrocytes",
                         "Read count": int(reads.loc[gene, cluster]), "nCPM": float(ncpm.loc[gene, cluster])})
    if duplicate:
        rows.append(dict(rows[0]))
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("rna_single_nuclei_brain_cluster.tsv", pd.DataFrame(rows).to_csv(sep="\t", index=False))
    return path


def test_read_hpa_normalisation_reads_hpas_file_and_refuses_another_release(tmp_path: Path):
    reads, ncpm = synthetic_hpa_clusters(genes=60, clusters=4)
    path = write_hpa_brain_cluster_zip(tmp_path / "cluster.tsv.zip", reads, ncpm)
    assert siletti_cluster_classes.read_hpa_normalisation(tmp_path / "absent.zip") is None
    assert siletti_cluster_classes.read_hpa_normalisation(None) is None
    with pytest.raises(ValueError, match="not HPA version 26.0's"):
        siletti_cluster_classes.read_hpa_normalisation(path)
    read_reads, read_ncpm = siletti_cluster_classes.read_hpa_brain_clusters(path)
    assert read_reads.equals(reads.rename_axis(columns="cluster")) and np.allclose(read_ncpm, ncpm)
    with pytest.raises(ValueError, match="not the 1.0756"):
        siletti_cluster_classes.read_hpa_normalisation(path, expected_sha256=None)  # the synthetic constant is not 26.0's
    duplicated = write_hpa_brain_cluster_zip(tmp_path / "duplicated.tsv.zip", reads, ncpm, duplicate=True)
    with pytest.raises(ValueError, match="more than once"):
        siletti_cluster_classes.read_hpa_brain_clusters(duplicated)


def test_the_pinned_release_is_the_one_the_fetch_script_pins():
    fetch_script = (Path(__file__).resolve().parent.parent / "scripts" / "fetch_raw_sources.sh").read_text()
    assert f'"https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip" {siletti_cluster_classes.HPA_BRAIN_CLUSTER_SHA256}' in fetch_script
    assert str(siletti_cluster_classes.DEFAULT_HPA_BRAIN_CLUSTER_PATH).removeprefix("data/raw/") in fetch_script
    assert siletti_cluster_classes.DEFAULT_ATLAS_SCALING == siletti_cluster_classes.SCALING_HPA_METHOD, "the route 9.155 (15) rules"
    with pytest.raises(ValueError, match="unknown atlas scaling"):
        siletti_cluster_classes.check_atlas_scaling("by eye")


def test_a_complex_falls_back_to_one_in_a_class_its_members_say_nothing_about() -> None:
    """The frame's default for "nothing to say about this node in this class" is 1.0, and the gene and reaction
    branches both fall back to it. Until 26 December 2026 the complex branch alone assigned without fillna(1.0), so
    such a class was left NaN while every other node type fell back, and the NaN then multiplied that class's
    response."""
    import inspect

    from mechanistic_pathway_learning.graph import brain_expression_weights

    source = inspect.getsource(brain_expression_weights.node_cell_class_weights)
    complex_branch = source[source.index("if member_edges is not None:"):source.index("is_reaction =")]
    assert "fillna(1.0)" in complex_branch, "the complex branch must fall back to 1.0 as the others do"
