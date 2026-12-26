"""Tests: load_experiment_data labels a pair positive only when it has a positive report, and keeps the older table layout as it was."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data


def write_toy_graph(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"node_id": ["GENE:A", "GENE:B", "R1"], "node_type": ["gene", "gene", "reaction"], "gene_symbol": ["A", "B", None],
                  "is_currency": [False, False, False], "degree": [1.0, 1.0, 2.0]}).to_parquet(directory / "nodes.parquet", index=False)
    pd.DataFrame({"source_id": ["GENE:A", "GENE:B"], "target_id": ["R1", "R1"], "relation_type": ["catalyzed_by", "catalyzed_by"]}).to_parquet(directory / "edges.parquet", index=False)
    (directory / "relation_types.json").write_text(json.dumps(["catalyzed_by"]))


def evidence_row(gene: str, symptom: str, weight: float, **extra) -> dict:
    return {"perturbation_id": gene, "perturbation_type": "gene", "perturbation_label": gene, "group_id": gene, "disease_cluster_id": "cluster:" + gene,
            "symptom": symptom, "relation": "induces", "evidence_class": "monogenic", "grade": extra.pop("grade", "A"), "weight": weight,
            "label_frequency": None, "in_metabolic_layer": True, "evidence_date": None, "perturbation_nodes": json.dumps([[f"GENE:{gene}", -1.0, 1.0]]), **extra}


def test_experiment_data_never_labels_an_all_negative_pair_positive(tmp_path: Path) -> None:
    write_toy_graph(tmp_path / "graph")
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([
        evidence_row("A", "psychosis", 1.0, positive_report_count=2, negative_report_count=0, report_count=2),
        evidence_row("A", "anxiety", 0.0, positive_report_count=0, negative_report_count=1, report_count=1),
        evidence_row("B", "anxiety", 0.0, positive_report_count=1, negative_report_count=1, report_count=2),
    ]).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    data = load_experiment_data(tmp_path / "graph", evidence_directory)
    assert data.symptoms == ["anxiety", "psychosis"] and data.perturbation_ids == ["A", "B"]
    assert data.outcomes.tolist() == [[0.0, 1.0], [1.0, 0.0]]  # A anxiety has no positive report: outcome 0, not a positive label
    assert data.weights.tolist() == [[0.0, 1.0], [0.0, 0.0]]  # B anxiety: a conflicting pair with weight 0 is still a positive claim


def test_experiment_data_keeps_zero_weight_positives_without_report_counts(tmp_path: Path) -> None:
    write_toy_graph(tmp_path / "graph")
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0), evidence_row("B", "psychosis", 0.0, grade="C")]).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    data = load_experiment_data(tmp_path / "graph", evidence_directory, label_grades=None)
    assert data.outcomes.tolist() == [[1.0], [1.0]] and data.weights.tolist() == [[1.0], [0.0]]  # the version 0.3 layout: a grade C row is a test positive only when every label grade is requested (None)
    default = load_experiment_data(tmp_path / "graph", evidence_directory)
    assert default.perturbation_ids == ["A"] and default.outcomes.tolist() == [[1.0]]  # by default grade C (human association) rows are not labels


def test_label_grades_filter_keeps_grade_b_drug_rows(tmp_path: Path) -> None:
    write_toy_graph(tmp_path / "graph")
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0, grade="A"), evidence_row("B", "psychosis", 0.6, grade="B"), evidence_row("B", "anxiety", 0.0, grade="C")]).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    data = load_experiment_data(tmp_path / "graph", evidence_directory)
    assert data.symptoms == ["psychosis"] and data.outcomes.tolist() == [[1.0], [1.0]] and data.weights.tolist() == [[1.0], [0.6]]


def test_the_loader_reads_a_currency_tag_on_a_gene_as_untagged_and_says_so(tmp_path: Path) -> None:
    """The fourth currency defect (graph/tag_currency_metabolites.py, 17 October 2026): the v4 and v5 graphs tag
    GENE:CA2 because its symbol spells the name list's calcium. Only a metabolite can be currency, so the loader reads
    the gene as untagged, which lets it propagate in the linear-response encoder, and warns with the node's id."""
    import warnings

    write_toy_graph(tmp_path / "graph")
    nodes = pd.read_parquet(tmp_path / "graph" / "nodes.parquet")
    nodes = pd.concat([nodes, pd.DataFrame({"node_id": ["MAM01413c"], "node_type": ["metabolite"], "gene_symbol": [None],
                                            "is_currency": [True], "degree": [1.0]})], ignore_index=True)
    nodes.loc[nodes.node_id == "GENE:A", "is_currency"] = True
    nodes.to_parquet(tmp_path / "graph" / "nodes.parquet", index=False)
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0), evidence_row("B", "psychosis", 0.0)]).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        data = load_experiment_data(tmp_path / "graph", evidence_directory)
    flags = dict(zip(data.node_ids, data.is_currency.tolist()))
    assert flags == {"GENE:A": False, "GENE:B": False, "R1": False, "MAM01413c": True}
    assert any("GENE:A" in str(warning.message) and "only a metabolite can be currency" in str(warning.message) for warning in caught)


def test_every_grade_still_leaves_out_the_soft_prior_grades(tmp_path: Path) -> None:
    """label_grades None (a bare --label-grades) keeps every label grade, grade C among them for the version 0.3
    ablation, and never a grade D or E row: those are soft priors, never labels and never evaluation positives
    (SOFT_PRIOR_ONLY_GRADES), which a tuple naming them is refused for. None used to keep them as positives."""
    import pytest

    write_toy_graph(tmp_path / "graph")
    evidence_directory = tmp_path / "evidence"
    evidence_directory.mkdir()
    pd.DataFrame([evidence_row("A", "psychosis", 1.0, grade="A", positive_report_count=1), evidence_row("A", "anxiety", 0.0, grade="D", positive_report_count=1),
                  evidence_row("B", "psychosis", 0.0, grade="C", positive_report_count=1), evidence_row("B", "anxiety", 0.0, grade="E", positive_report_count=1),
                  ]).to_parquet(evidence_directory / "evidence_records.parquet", index=False)
    data = load_experiment_data(tmp_path / "graph", evidence_directory, label_grades=None)
    assert data.symptoms == ["psychosis"] and data.perturbation_ids == ["A", "B"] and data.outcomes.tolist() == [[1.0], [1.0]]
    with pytest.raises(ValueError, match="soft priors and never labels"):
        load_experiment_data(tmp_path / "graph", evidence_directory, label_grades=("A", "D"))


def test_every_grade_leaves_out_a_soft_prior_grade_combination(tmp_path: Path) -> None:
    from mechanistic_pathway_learning.evaluation.experiment_data import evidence_with_combinations
    from mechanistic_pathway_learning.evidence.combined_perturbations import COMBINATION_PERTURBATION_TYPE, PARTS_COLUMN

    combination = {"perturbation_type": COMBINATION_PERTURBATION_TYPE, "perturbation_label": "a and b", "group_id": "drug_one", "symptom": "psychosis",
                   "relation": "induces", "weight": 1.0, "perturbation_nodes": "[]", PARTS_COLUMN: "[]", "in_metabolic_layer": False}
    pd.DataFrame([{**combination, "perturbation_id": "a+b", "grade": "B"}, {**combination, "perturbation_id": "a+c", "grade": "D"}]).to_parquet(tmp_path / "combinations.parquet", index=False)
    evidence = pd.DataFrame([evidence_row("A", "psychosis", 1.0, positive_report_count=1)])
    combined = evidence_with_combinations(evidence, tmp_path / "combinations.parquet", relation="induces", label_grades=None)
    assert combined.perturbation_id.tolist() == ["A", "a+b"]


def test_a_combination_row_does_not_get_a_measured_frequency_of_zero(tmp_path: Path) -> None:
    """The frequency bounds are a measurement, not a count. Until 26 December 2026 a column the combination table
    did not carry was filled with 0 if it was numeric, so an absent band became (0.0, 0.0), which
    states_one_measured_frequency reads as a measured frequency of zero - and amendment item 49 lets a measured
    frequency set a positive's target."""
    from mechanistic_pathway_learning.evaluation.experiment_data import (
        evidence_with_combinations,
        states_one_measured_frequency,
    )
    from mechanistic_pathway_learning.evidence.combined_perturbations import COMBINATION_PERTURBATION_TYPE, PARTS_COLUMN

    combination = {"perturbation_type": COMBINATION_PERTURBATION_TYPE, "perturbation_label": "a and b", "group_id": "drug_one",
                   "symptom": "psychosis", "relation": "induces", "weight": 1.0, "perturbation_nodes": "[]",
                   PARTS_COLUMN: "[]", "in_metabolic_layer": False, "grade": "B"}
    pd.DataFrame([{**combination, "perturbation_id": "a+b"}]).to_parquet(tmp_path / "combinations.parquet", index=False)
    evidence = pd.DataFrame([{**evidence_row("A", "psychosis", 1.0, positive_report_count=1),
                              "label_frequency_lower": 0.4, "label_frequency_upper": 0.4}])
    combined = evidence_with_combinations(evidence, tmp_path / "combinations.parquet", relation="induces", label_grades=None)
    row = combined[combined.perturbation_id == "a+b"].iloc[0]
    assert np.isnan(row.label_frequency_lower) and np.isnan(row.label_frequency_upper)
    assert not states_one_measured_frequency(row.label_frequency_lower, row.label_frequency_upper)
    # the real row keeps its own measured band, and a count column is still filled with 0
    real = combined[combined.perturbation_id == "A"].iloc[0]
    assert states_one_measured_frequency(real.label_frequency_lower, real.label_frequency_upper)
    assert int(row.positive_report_count) == 1


def test_a_label_permutation_moves_the_label_arrays_and_not_the_perturbation_s_own() -> None:
    """--permute-labels breaks the pairing between a perturbation and its labels, so everything that belongs to the
    label moves and everything that belongs to the perturbation stays. The invariant is readable from the shapes: a
    label array is indexed [num_perturbations, num_symptoms], one value per pair; in_metabolic_layer is indexed
    [num_perturbations] alone, because it says whether that perturbation acts in the metabolic layer.

    Until 26 December 2026 experiments/run_main_model.py listed the arrays to move by hand and left out three that
    belong to the label: frequency_is_measured, evidence_dates and evidence_date_is_publication."""
    from mechanistic_pathway_learning.evaluation.experiment_data import (
        PER_PERTURBATION_ARRAYS,
        PERMUTED_WITH_THE_LABEL_ROW,
    )

    assert set(PERMUTED_WITH_THE_LABEL_ROW) <= set(PER_PERTURBATION_ARRAYS), "a permuted array is indexed by row"
    assert set(PER_PERTURBATION_ARRAYS) - set(PERMUTED_WITH_THE_LABEL_ROW) == {"in_metabolic_layer"}, (
        "only in_metabolic_layer describes the perturbation rather than its label; a new per-perturbation array "
        "has to be classified here before it can be permuted or held back")
    for name in ("outcomes", "weights", "frequencies", "frequency_is_measured", "evidence_dates",
                 "evidence_date_is_publication", "label_mask"):
        assert name in PERMUTED_WITH_THE_LABEL_ROW, f"{name} is a label array and moves with its label"


def test_run_main_model_permutes_from_the_list_rather_than_a_hand_written_one() -> None:
    """The bug was a second copy of the list, not the list itself, so the guard is that there is no second copy."""
    source = Path("experiments/run_main_model.py").read_text()
    permutation_block = source[source.index("if arguments.permute_labels:"):source.index("label_mask = data.label_mask")]
    assert "for name in PERMUTED_WITH_THE_LABEL_ROW:" in permutation_block
    for name in ("data.frequencies = data.frequencies[source_row]", "data.label_mask = data.label_mask[source_row]"):
        assert name not in permutation_block, f"{name} is named by hand again; read the list instead"
