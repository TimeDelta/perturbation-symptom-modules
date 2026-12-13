"""GTEx brain expression on gene nodes, reaction inheritance of the value and the flag and the transcription gate (design 3.3 and
4.1; decision 9.76)."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.graph.build_physiology_graph import (
    annotate_brain_expression,
    annotate_cell_class_expression,
    load_brain_expression,
    propagate_brain_expression_to_reactions,
    restrict_transcription_edges_to_expressed_factors,
)


def write_gct(path: Path) -> None:
    header = ["Name", "Description", "Liver", "Brain_Cortex", "Brain_Hypothalamus"]
    rows = [
        ["ENSG00000000419.12", "DPM1", "50", "0.2", "3.5"],   # expressed in one brain tissue
        ["ENSG00000001084.13", "GCLC", "80", "0.1", "0.4"],   # known, below threshold
        ["ENSG00000999999.1", "TFHIGH", "1", "12", "20"],    # matched by symbol only
        ["ENSG00000888888.1", "TFLOW", "9", "0.0", "0.3"],   # below the brain threshold, expressed in the liver
        ["ENSG00000777777.1", "TFNOWHERE", "0.2", "0.0", "0.1"],  # below the threshold in every tissue
        ["ENSG00000666666.1", "TFCLASS", "0.1", "0.0", "0.0"],    # below the threshold everywhere in GTEx, seen by one cell class
    ]
    path.write_text("#1.2\n6\t3\n" + "\n".join("\t".join(row) for row in [header, *rows]) + "\n")


def cell_class_table() -> pd.DataFrame:
    """The per-gene largest class value the build reads: TFLOW at 0 in every class, TFNOWHERE at 0, TFCLASS at 0.4 (under
    the detection threshold), DPM1 and GCLC detected."""
    return pd.DataFrame({"ensembl_gene_id": ["ENSG00000000419", "ENSG00000001084", "ENSG00000888888", "ENSG00000777777", "ENSG00000666666"],
                         "gene_symbol": ["DPM1", "GCLC", "TFLOW", "TFNOWHERE", "TFCLASS"],
                         "cell_class_ncpm_max": [30.0, 2.0, 0.0, 0.0, 0.4]})


def test_annotation_matches_ensembl_then_symbol_and_the_gate_reads_body_and_class_expression(tmp_path: Path) -> None:
    gct = tmp_path / "median_tpm.gct"
    write_gct(gct)
    expression = load_brain_expression(gct)
    assert expression.brain_tissue_count.iloc[0] == 2
    assert expression.set_index("gene_symbol").loc["TFLOW", "body_median_tpm_max"] == 9.0  # the liver counts toward the body maximum
    nodes = pd.DataFrame([
        {"node_id": "GENE:DPM1", "node_type": "gene", "gene_symbol": "DPM1", "ensembl_gene_id": "ENSG00000000419"},
        {"node_id": "GENE:GCLC", "node_type": "gene", "gene_symbol": "GCLC", "ensembl_gene_id": "ENSG00000001084"},
        {"node_id": "GENE:TFHIGH", "node_type": "gene", "gene_symbol": "TFHIGH", "ensembl_gene_id": None},
        {"node_id": "GENE:TFLOW", "node_type": "gene", "gene_symbol": "TFLOW", "ensembl_gene_id": None},
        {"node_id": "GENE:TFNOWHERE", "node_type": "gene", "gene_symbol": "TFNOWHERE", "ensembl_gene_id": None},
        {"node_id": "GENE:TFCLASS", "node_type": "gene", "gene_symbol": "TFCLASS", "ensembl_gene_id": None},
        {"node_id": "GENE:UNKNOWN", "node_type": "gene", "gene_symbol": "UNKNOWN", "ensembl_gene_id": None},
        {"node_id": "MAR00001", "node_type": "reaction", "gene_symbol": None, "ensembl_gene_id": None},
    ])
    annotated = annotate_brain_expression(nodes, expression, minimum_tpm=1.0)
    annotated = annotate_cell_class_expression(annotated, cell_class_table(), minimum_tpm=1.0, detection_threshold_ncpm=1.0)
    by_id = annotated.set_index("node_id")
    assert by_id.loc["GENE:DPM1", "brain_expressed"] and by_id.loc["GENE:DPM1", "brain_median_tpm_max"] == 3.5 and by_id.loc["GENE:DPM1", "body_median_tpm_max"] == 50.0
    assert by_id.loc["GENE:GCLC", "brain_expression_known"] and not by_id.loc["GENE:GCLC", "brain_expressed"]
    assert by_id.loc["GENE:TFHIGH", "brain_expressed"]  # symbol match for a gene without an Ensembl id
    assert not by_id.loc["GENE:UNKNOWN", "brain_expression_known"] and not by_id.loc["GENE:UNKNOWN", "brain_expressed"]
    assert by_id.loc["GENE:TFLOW", "cell_class_expression_known"] and by_id.loc["GENE:TFLOW", "cell_class_ncpm_max"] == 0.0
    assert not by_id.loc["GENE:UNKNOWN", "cell_class_expression_known"] and pd.isna(by_id.loc["GENE:UNKNOWN", "cell_class_ncpm_max"])
    # the flag the edge prior reads: below the brain threshold and under detection in every class (or unknown to the classes)
    assert by_id.expression_below_detection.to_dict() == {"GENE:DPM1": False, "GENE:GCLC": False, "GENE:TFHIGH": False, "GENE:TFLOW": True,
                                                          "GENE:TFNOWHERE": True, "GENE:TFCLASS": True, "GENE:UNKNOWN": False, "MAR00001": False}
    edges = pd.DataFrame([
        {"source_id": "GENE:GCLC", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0},  # gene -> reaction, as the build writes it
        {"source_id": "GENE:DPM1", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0},
        {"source_id": "GENE:TFHIGH", "target_id": "GENE:DPM1", "relation_type": "regulates_transcription_of", "sign": 1.0},
        {"source_id": "GENE:TFLOW", "target_id": "GENE:DPM1", "relation_type": "regulates_transcription_of", "sign": 1.0},
        {"source_id": "GENE:TFNOWHERE", "target_id": "GENE:DPM1", "relation_type": "regulates_transcription_of", "sign": 1.0},
        {"source_id": "GENE:TFNOWHERE", "target_id": "GENE:GCLC", "relation_type": "regulates_transcription_of", "sign": -1.0},
        {"source_id": "GENE:TFCLASS", "target_id": "GENE:DPM1", "relation_type": "regulates_transcription_of", "sign": 1.0},
        {"source_id": "GENE:GCLC", "target_id": "GENE:DPM1", "relation_type": "regulates_transcription_of", "sign": 1.0},
        {"source_id": "GENE:UNKNOWN", "target_id": "GENE:DPM1", "relation_type": "regulates_transcription_of", "sign": -1.0},
        {"source_id": "GENE:TFNOWHERE", "target_id": "GENE:DPM1", "relation_type": "activates", "sign": 1.0},
    ])
    kept, counts = restrict_transcription_edges_to_expressed_factors(annotated, edges, minimum_tpm=1.0)
    # only TFNOWHERE is dropped: at 0 in every class and below the threshold in every tissue of the body
    assert counts["transcription_edges_before"] == 7 and counts["transcription_edges_dropped_factor_unexpressed"] == 2 and counts["transcription_factors_dropped"] == 1
    assert not ((kept.source_id == "GENE:TFNOWHERE") & (kept.relation_type == "regulates_transcription_of")).any()
    assert ((kept.source_id == "GENE:TFNOWHERE") & (kept.relation_type == "activates")).any()  # only regulon edges are gated
    # TFLOW (liver) is kept by its body expression, TFCLASS by its class value, GCLC by both; the brain-TPM gate would have dropped all four factors
    assert ((kept.source_id == "GENE:TFLOW") & (kept.relation_type == "regulates_transcription_of")).any()
    assert ((kept.source_id == "GENE:TFCLASS") & (kept.relation_type == "regulates_transcription_of")).any()
    assert counts["transcription_edges_the_brain_tpm_gate_would_have_dropped"] == 5 and counts["transcription_factors_the_brain_tpm_gate_would_have_dropped"] == 4
    assert counts["transcription_edges_kept_by_cell_class_expression"] == 2 and counts["transcription_factors_kept_by_cell_class_expression"] == 2  # TFCLASS, GCLC
    assert counts["transcription_edges_kept_by_body_expression"] == 1 and counts["transcription_factors_kept_by_body_expression"] == 1  # TFLOW
    assert counts["transcription_edges_factor_below_detection"] == 2 and counts["transcription_factors_below_detection"] == 2  # TFLOW and TFCLASS, kept, lowered prior
    assert counts["transcription_edges_kept_factor_expression_unknown"] == 1 and counts["transcription_factors_expression_unknown"] == 1
    assert len(kept) == 8
    with_reactions = propagate_brain_expression_to_reactions(annotated, kept, detection_threshold_ncpm=1.0).set_index("node_id")
    assert with_reactions.loc["MAR00001", "brain_median_tpm_max"] == 3.5  # largest over its genes
    assert with_reactions.loc["MAR00001", "brain_expression_known"]
    assert with_reactions.loc["MAR00001", "brain_expressed"]  # DPM1 is flagged, GCLC is not: any catalysing gene
    assert not with_reactions.loc["MAR00001", "expression_below_detection"]  # computed again from the reaction's final flags


def catalysis_nodes() -> pd.DataFrame:
    """Gene and reaction nodes as annotate_brain_expression leaves them (threshold 1 TPM): two genes with a value, one
    known below the threshold, one unknown to GTEx, and reactions whose values are NaN."""
    genes = [("GENE:HIGH", 12.0), ("GENE:LOW", 0.4), ("GENE:MID", 3.5), ("GENE:UNKNOWN", None)]
    reactions = ["MAR_TWO_GENES", "MAR_UNKNOWN_GENE", "MAR_NO_CATALYST", "MAR_ACTIVATED_ONLY"]
    rows = [{"node_id": node_id, "node_type": "gene", "brain_median_tpm_max": value} for node_id, value in genes]
    rows += [{"node_id": node_id, "node_type": "reaction", "brain_median_tpm_max": None} for node_id in reactions]
    rows.append({"node_id": "MAM00001c", "node_type": "metabolite", "brain_median_tpm_max": None})
    nodes = pd.DataFrame(rows)
    nodes["brain_median_tpm_max"] = nodes.brain_median_tpm_max.astype(float)
    nodes["brain_expression_known"] = nodes.brain_median_tpm_max.notna()
    nodes["brain_expressed"] = nodes.brain_median_tpm_max.fillna(-1.0) >= 1.0
    return nodes


def catalysis_edges(gene_to_reaction: bool) -> pd.DataFrame:
    """catalyzed_by in the given direction, beside edges of other relations that must not carry a value to a reaction."""
    catalysis = [("GENE:LOW", "MAR_TWO_GENES"), ("GENE:MID", "MAR_TWO_GENES"), ("GENE:UNKNOWN", "MAR_UNKNOWN_GENE")]
    rows = [{"source_id": gene if gene_to_reaction else reaction, "target_id": reaction if gene_to_reaction else gene,
             "relation_type": "catalyzed_by", "sign": 1.0} for gene, reaction in catalysis]
    rows += [{"source_id": "GENE:HIGH", "target_id": "MAR_ACTIVATED_ONLY", "relation_type": "activates", "sign": 1.0},
             {"source_id": "MAM00001c", "target_id": "MAR_NO_CATALYST", "relation_type": "substrate_of", "sign": 1.0}]
    return pd.DataFrame(rows)


def test_a_reaction_takes_the_largest_value_over_the_genes_that_catalyze_it_with_the_edge_as_the_build_writes_it() -> None:
    """Every writer stores catalyzed_by as catalyst -> reaction, and build_metabolic_layer's catalysts are gene nodes.
    Until 12 December 2026 the function read that direction backwards and no reaction of a built graph took a value;
    this test fails on that version."""
    nodes = catalysis_nodes()
    result = propagate_brain_expression_to_reactions(nodes, catalysis_edges(gene_to_reaction=True)).set_index("node_id")
    assert result.loc["MAR_TWO_GENES", "brain_median_tpm_max"] == 3.5  # the larger of GENE:LOW (0.4) and GENE:MID (3.5)
    assert result.loc["MAR_TWO_GENES", "brain_expression_known"]
    assert result.loc["MAR_TWO_GENES", "brain_expressed"]  # GENE:MID is flagged (the owner's ruling of 8 December 2026)
    for reaction in ("MAR_UNKNOWN_GENE", "MAR_NO_CATALYST", "MAR_ACTIVATED_ONLY"):  # no catalysing gene with a value
        assert pd.isna(result.loc[reaction, "brain_median_tpm_max"]) and not result.loc[reaction, "brain_expression_known"]
        assert not result.loc[reaction, "brain_expressed"]
    genes_before = nodes.set_index("node_id").loc[["GENE:HIGH", "GENE:LOW", "GENE:MID", "GENE:UNKNOWN", "MAM00001c"]]
    pd.testing.assert_frame_equal(result.loc[genes_before.index], genes_before)  # every other node as it was


def test_the_reaction_end_is_found_by_node_type_whichever_way_the_edge_runs() -> None:
    nodes = catalysis_nodes()
    forward = propagate_brain_expression_to_reactions(nodes, catalysis_edges(gene_to_reaction=True))
    reverse = propagate_brain_expression_to_reactions(nodes, catalysis_edges(gene_to_reaction=False))
    pd.testing.assert_frame_equal(forward, reverse)
    assert reverse.set_index("node_id").loc["MAR_TWO_GENES", "brain_median_tpm_max"] == 3.5


def test_only_the_reaction_rows_change_so_a_genes_flag_set_by_another_source_stays() -> None:
    """A gene whose brain_expression_known another source set, without a GTEx value, keeps it: the function writes the
    flag on reaction rows only, where until 12 December 2026 it recomputed it on every node from the GTEx value."""
    nodes = catalysis_nodes()
    nodes.loc[nodes.node_id == "GENE:UNKNOWN", "brain_expression_known"] = True
    result = propagate_brain_expression_to_reactions(nodes, catalysis_edges(gene_to_reaction=True)).set_index("node_id")
    assert result.loc["GENE:UNKNOWN", "brain_expression_known"]
    assert not result.loc["MAR_UNKNOWN_GENE", "brain_expression_known"]  # its one catalyst has no value
    assert result.brain_expression_known.dtype == bool


def flag_nodes(reactions_start_flagged: bool) -> pd.DataFrame:
    """Catalysing genes whose flag is not always the GTEx threshold on their value, as amendment item 37b's region rule can
    leave them (GENE:FLAGGED_BELOW is under 1 TPM in every GTEx brain tissue and flagged by another source), a gene whose
    flag is unknown, a protein node and reactions. Every reaction starts with the flag opposite to the one a test expects,
    so the value read is written by the function rather than kept."""
    rows = [
        {"node_id": "GENE:FLAGGED", "node_type": "gene", "brain_median_tpm_max": 3.5, "brain_expressed": True},
        {"node_id": "GENE:UNFLAGGED", "node_type": "gene", "brain_median_tpm_max": 0.4, "brain_expressed": False},
        {"node_id": "GENE:FLAGGED_BELOW", "node_type": "gene", "brain_median_tpm_max": 0.3, "brain_expressed": True},
        {"node_id": "GENE:FLAG_UNKNOWN", "node_type": "gene", "brain_median_tpm_max": None, "brain_expressed": None},
        {"node_id": "GENE:HIGH_UNLINKED", "node_type": "gene", "brain_median_tpm_max": 12.0, "brain_expressed": False},
        {"node_id": "PROTEIN:FLAGGED", "node_type": "protein", "brain_median_tpm_max": None, "brain_expressed": True},
    ]
    rows += [{"node_id": node_id, "node_type": "reaction", "brain_median_tpm_max": None, "brain_expressed": reactions_start_flagged}
             for node_id in ("MAR_ONE_OF_TWO", "MAR_NEITHER", "MAR_NO_CATALYST", "MAR_ACTIVATED_ONLY", "MAR_BELOW_THRESHOLD")]
    nodes = pd.DataFrame(rows)
    nodes["brain_median_tpm_max"] = nodes.brain_median_tpm_max.astype(float)
    nodes["brain_expression_known"] = nodes.brain_median_tpm_max.notna()
    return nodes


def flag_edges() -> pd.DataFrame:
    """catalyzed_by as the build writes it (gene -> reaction), beside edges that are not catalysis."""
    catalysis = [("GENE:FLAGGED", "MAR_ONE_OF_TWO"), ("GENE:UNFLAGGED", "MAR_ONE_OF_TWO"),
                 ("GENE:UNFLAGGED", "MAR_NEITHER"), ("GENE:FLAG_UNKNOWN", "MAR_NEITHER"),
                 ("GENE:FLAGGED_BELOW", "MAR_BELOW_THRESHOLD"), ("GENE:UNFLAGGED", "MAR_BELOW_THRESHOLD")]
    rows = [{"source_id": gene, "target_id": reaction, "relation_type": "catalyzed_by", "sign": 1.0} for gene, reaction in catalysis]
    rows += [{"source_id": "GENE:FLAGGED", "target_id": "MAR_ACTIVATED_ONLY", "relation_type": "activates", "sign": 1.0},
             {"source_id": "PROTEIN:FLAGGED", "target_id": "MAR_ACTIVATED_ONLY", "relation_type": "activates", "sign": 1.0}]
    return pd.DataFrame(rows)


def propagated_flags(reactions_start_flagged: bool) -> pd.DataFrame:
    return propagate_brain_expression_to_reactions(flag_nodes(reactions_start_flagged), flag_edges()).set_index("node_id")


def test_a_reaction_is_flagged_when_one_catalysing_gene_is_flagged_and_another_is_not() -> None:
    """The owner's ruling of 8 December 2026: a reaction takes brain_expressed when any of its catalysing genes carries it."""
    result = propagated_flags(reactions_start_flagged=False)
    assert result.loc["MAR_ONE_OF_TWO", "brain_expressed"] == True  # noqa: E712 - GENE:FLAGGED, beside GENE:UNFLAGGED
    assert result.loc["MAR_ONE_OF_TWO", "brain_median_tpm_max"] == 3.5


def test_a_reaction_is_not_flagged_when_none_of_its_catalysing_genes_is() -> None:
    """GENE:UNFLAGGED is below the threshold and GENE:FLAG_UNKNOWN's flag is missing, which reads as not expressed; the
    reaction's own earlier True is replaced."""
    result = propagated_flags(reactions_start_flagged=True)
    assert result.loc["MAR_NEITHER", "brain_expressed"] == False  # noqa: E712
    assert result.loc["MAR_NEITHER", "brain_expression_known"] and result.loc["MAR_NEITHER", "brain_median_tpm_max"] == 0.4


def test_a_reaction_with_no_catalyst_is_not_flagged() -> None:
    """No catalyzed_by edge, or only edges of other relations from flagged nodes: no catalysing gene, so False."""
    result = propagated_flags(reactions_start_flagged=True)
    for reaction in ("MAR_NO_CATALYST", "MAR_ACTIVATED_ONLY"):
        assert result.loc[reaction, "brain_expressed"] == False  # noqa: E712
        assert pd.isna(result.loc[reaction, "brain_median_tpm_max"]) and not result.loc[reaction, "brain_expression_known"]


def test_the_flag_follows_the_catalysing_genes_flags_not_a_threshold_on_the_reactions_value() -> None:
    """Every catalyst of MAR_BELOW_THRESHOLD is under 1 TPM in GTEx (0.3 and 0.4), and one is flagged all the same, as a
    gene flagged by an HPA brain region under amendment item 37b's rule would be. A threshold on the reaction's largest
    value would leave it unflagged; the any-catalyst rule flags it, which is what keeps the reaction equal to its genes
    once the gene flag reads a second source."""
    result = propagated_flags(reactions_start_flagged=False)
    assert result.loc["MAR_BELOW_THRESHOLD", "brain_median_tpm_max"] == 0.4 and result.loc["MAR_BELOW_THRESHOLD", "brain_median_tpm_max"] < 1.0
    assert result.loc["MAR_BELOW_THRESHOLD", "brain_expressed"] == True  # noqa: E712


def test_a_gene_or_protein_row_keeps_the_flag_it_came_with() -> None:
    """Only reaction rows are written: a gene flagged below the threshold, a gene above it and not flagged, a gene whose
    flag is missing and a flagged protein all come out as they went in."""
    nodes = flag_nodes(reactions_start_flagged=False)
    result = propagated_flags(reactions_start_flagged=False)
    others = nodes.set_index("node_id").loc[["GENE:FLAGGED", "GENE:UNFLAGGED", "GENE:FLAGGED_BELOW", "GENE:FLAG_UNKNOWN",
                                             "GENE:HIGH_UNLINKED", "PROTEIN:FLAGGED"]]
    pd.testing.assert_frame_equal(result.loc[others.index], others)
    assert result.loc["GENE:FLAGGED_BELOW", "brain_expressed"] == True and result.loc["GENE:HIGH_UNLINKED", "brain_expressed"] == False  # noqa: E712
    bool_typed = propagate_brain_expression_to_reactions(catalysis_nodes(), catalysis_edges(gene_to_reaction=True))
    assert bool_typed.brain_expressed.dtype == bool  # a boolean column stays boolean


def test_a_reactions_expression_below_detection_reads_its_final_flags_whatever_the_order(tmp_path: Path) -> None:
    """expression_below_detection (decision 9.76) is built from brain_expression_known, brain_expressed and the cell-class
    value. The build annotates the cell classes before the reactions take their genes' expression, so the function
    computes the flag again on the reaction rows; with the cell classes annotated after it instead, every reaction
    comes out the same. The flag is a gene's (decision 9.76 reads it on a transcription factor) and a reaction carries
    no cell-class value of its own, so no reaction is flagged: not MAR_GCLC_ONLY, whose only catalyst GCLC is detected
    in a class though not brain-expressed, which the gene rule read on the reaction would call below detection."""
    gct = tmp_path / "median_tpm.gct"
    write_gct(gct)
    nodes = pd.DataFrame([
        {"node_id": "GENE:DPM1", "node_type": "gene", "gene_symbol": "DPM1", "ensembl_gene_id": "ENSG00000000419"},
        {"node_id": "GENE:GCLC", "node_type": "gene", "gene_symbol": "GCLC", "ensembl_gene_id": "ENSG00000001084"},
        {"node_id": "GENE:UNKNOWN", "node_type": "gene", "gene_symbol": "UNKNOWN", "ensembl_gene_id": None},
        {"node_id": "MAR_DPM1_AND_GCLC", "node_type": "reaction", "gene_symbol": None, "ensembl_gene_id": None},
        {"node_id": "MAR_GCLC_ONLY", "node_type": "reaction", "gene_symbol": None, "ensembl_gene_id": None},
        {"node_id": "MAR_UNKNOWN_ONLY", "node_type": "reaction", "gene_symbol": None, "ensembl_gene_id": None},
    ])
    edges = pd.DataFrame([{"source_id": gene, "target_id": reaction, "relation_type": "catalyzed_by", "sign": 1.0}
                          for gene, reaction in [("GENE:DPM1", "MAR_DPM1_AND_GCLC"), ("GENE:GCLC", "MAR_DPM1_AND_GCLC"),
                                                 ("GENE:GCLC", "MAR_GCLC_ONLY"), ("GENE:UNKNOWN", "MAR_UNKNOWN_ONLY")]])
    annotated = annotate_brain_expression(nodes, load_brain_expression(gct), minimum_tpm=1.0)
    classes_first = propagate_brain_expression_to_reactions(
        annotate_cell_class_expression(annotated, cell_class_table(), minimum_tpm=1.0, detection_threshold_ncpm=1.0), edges, detection_threshold_ncpm=1.0)
    reactions_first = annotate_cell_class_expression(
        propagate_brain_expression_to_reactions(annotated, edges, detection_threshold_ncpm=1.0), cell_class_table(), minimum_tpm=1.0, detection_threshold_ncpm=1.0)
    pd.testing.assert_frame_equal(classes_first, reactions_first[classes_first.columns])
    flags = classes_first.set_index("node_id").expression_below_detection.to_dict()
    assert flags == {"GENE:DPM1": False, "GENE:GCLC": False, "GENE:UNKNOWN": False,
                     "MAR_DPM1_AND_GCLC": False, "MAR_GCLC_ONLY": False, "MAR_UNKNOWN_ONLY": False}
    assert classes_first.set_index("node_id").loc["MAR_GCLC_ONLY", "brain_expression_known"] == True  # noqa: E712 - known, not brain-expressed, still not flagged


def test_without_a_cell_class_table_nothing_is_dropped_and_the_flag_follows_the_brain_threshold(tmp_path: Path) -> None:
    gct = tmp_path / "median_tpm.gct"
    write_gct(gct)
    nodes = pd.DataFrame([{"node_id": "GENE:TFNOWHERE", "node_type": "gene", "gene_symbol": "TFNOWHERE", "ensembl_gene_id": None},
                          {"node_id": "GENE:DPM1", "node_type": "gene", "gene_symbol": "DPM1", "ensembl_gene_id": "ENSG00000000419"}])
    annotated = annotate_brain_expression(nodes, load_brain_expression(gct), minimum_tpm=1.0)
    annotated = annotate_cell_class_expression(annotated, pd.DataFrame(columns=["ensembl_gene_id", "gene_symbol", "cell_class_ncpm_max"]), minimum_tpm=1.0)
    assert not annotated.cell_class_expression_known.any() and annotated.set_index("node_id").expression_below_detection.to_dict() == {"GENE:TFNOWHERE": True, "GENE:DPM1": False}
    edges = pd.DataFrame([{"source_id": "GENE:TFNOWHERE", "target_id": "GENE:DPM1", "relation_type": "regulates_transcription_of", "sign": 1.0}])
    kept, counts = restrict_transcription_edges_to_expressed_factors(annotated, edges, minimum_tpm=1.0)
    assert len(kept) == 1 and counts["transcription_edges_dropped_factor_unexpressed"] == 0, "absence from the class table is a mapping gap, not evidence"
    assert counts["transcription_edges_factor_below_detection"] == 1


def test_structural_features_carry_brain_expression_when_present() -> None:
    import numpy as np

    from mechanistic_pathway_learning.evaluation.experiment_data import ExperimentData

    def make(brain_expression, brain_expressed):
        return ExperimentData(
            node_ids=["a", "b"], node_index={"a": 0, "b": 1}, node_types=np.array(["gene", "reaction"]), is_currency=np.array([False, False]),
            node_degree=np.array([1.0, 3.0]), edge_source=np.array([0]), edge_target=np.array([1]), edge_relation=np.array([0]), relation_types=["catalyzed_by"],
            symptoms=["anxiety"], perturbation_ids=["g"], perturbation_labels=["g"], perturbation_types=["gene"], group_ids=["g"],
            perturbation_seeds=[np.array([0])], perturbation_signs=[np.array([-1.0])], perturbation_magnitudes=[np.array([1.0])],
            outcomes=np.ones((1, 1)), weights=np.ones((1, 1)), in_metabolic_layer=np.array([True]),
            node_brain_expression=brain_expression, node_brain_expressed=brain_expressed,
        )

    without = make(None, None).structural_node_features()
    with_expression = make(np.log1p(np.array([3.5, 0.0])), np.array([True, False])).structural_node_features()
    assert without.shape == with_expression.shape  # the feature width is fixed so models built on either graph have the same input size
    assert np.all(without[:, -2:] == 0.0)
    assert np.isclose(with_expression[0, -2], np.log1p(3.5)) and with_expression[0, -1] == 1.0 and with_expression[1, -1] == 0.0
