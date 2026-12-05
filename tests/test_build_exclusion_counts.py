"""The counts the build stages write for what they skip, read by experiments/report_build_exclusions.py.

The report of 4 December 2026 found six places where a stage dropped rows with no count (docs/generated/build_exclusions.md,
"Gaps"); on 5 December 2026 each stage was made to count them. The counting must not change which rows are dropped, so
each test here checks two things: the rows a stage keeps are the same with and without the counting, and the count is
what the fixture holds. The writer and the reader are tied by the last test, which runs the assembler's counts through
the report's own reader.
"""
import csv
import itertools
import json
from pathlib import Path

import pandas as pd
import pytest

from experiments.report_build_exclusions import assembler_section
from mechanistic_pathway_learning.evidence.assemble_evidence_table import (
    EXCLUDED_BY_CURATION_REASON,
    REJECTED_INDICATION_REASON,
    SIDER_DRUG_LEVEL_REASONS,
    left_out_counts,
    sider_disqualification_reason,
)
from mechanistic_pathway_learning.evidence.curated_label_events import curated_label_reports, read_curated_label_events
from mechanistic_pathway_learning.evidence.load_drug_label_events import NERVOUS_SYSTEM_ATC_PREFIXES, has_admitted_atc_code
from mechanistic_pathway_learning.evidence.load_monogenic_phenotype_annotations import (
    load_hpo_is_a_parents_from_obo,
    monogenic_evidence_reports,
    parse_genes_to_phenotype,
    read_crosswalk_hpo_terms,
)
from mechanistic_pathway_learning.evidence.load_onsides_label_events import ACTION_CONFLICT_REASON
from mechanistic_pathway_learning.evidence.load_open_targets_statements import (
    EVIDENCED_NEGATIVE_REASON,
    NO_PERTURBATION_REASON,
    NO_POSITIVE_REPORT_REASON,
    SKIP_REASONS,
    CuratedStatement,
    reliability_reports,
)
from mechanistic_pathway_learning.graph.build_physiology_graph import build_signaling_layer, dropped_edge_counts, join_edge_layers
from mechanistic_pathway_learning.perturbation.map_drug_targets_to_graph_nodes import has_dominant_target
from tests.test_curated_label_events import row as curated_row
from tests.test_curated_label_events import write_rows as write_curated_rows
from tests.test_monogenic_loader_frequency_and_exclusions import write_inputs as write_monogenic_inputs

# ----------------------------------------------------------------------------------------------------------------------
# the SIDER route's qualification


ADMITTED_LISTS = (NERVOUS_SYSTEM_ATC_PREFIXES, ("N", "R05DA04", "C02CA01"))


@pytest.mark.parametrize("target_count, withheld, atc_codes, max_drug_targets, admitted", list(itertools.product(
    (0, 1, 2, 3), (0, 1, 2), ([], ["N05AX08"], ["C07AB02"], ["R05DA04"], ["C07AB02", "N02BE01"]), (None, 0, 1, 2), ADMITTED_LISTS)))
def test_the_reason_is_none_exactly_when_the_route_admitted_the_drug_before_the_reasons_were_counted(
        target_count, withheld, atc_codes, max_drug_targets, admitted):
    """The route tested has_dominant_target and has_admitted_atc_code in one expression until 5 December 2026; the
    reason function replaces that expression, so it must pass exactly the drugs the expression passed."""
    targets = [f"target {index}" for index in range(target_count)]
    passed_before = has_dominant_target(targets, max_drug_targets, withheld) and has_admitted_atc_code(atc_codes, admitted)
    reason = sider_disqualification_reason(targets, withheld, atc_codes, max_drug_targets, admitted)
    assert (reason is None) == passed_before
    assert reason is None or reason in SIDER_DRUG_LEVEL_REASONS


def test_the_reasons_carry_the_onsides_routes_names_in_its_order():
    assert sider_disqualification_reason([], 1, ["N05AX08"], None, NERVOUS_SYSTEM_ATC_PREFIXES) == ACTION_CONFLICT_REASON
    assert sider_disqualification_reason([], 0, ["N05AX08"], None, NERVOUS_SYSTEM_ATC_PREFIXES) == "no_single_mechanism_target"
    assert sider_disqualification_reason(["a", "b"], 0, ["N05AX08"], 1, NERVOUS_SYSTEM_ATC_PREFIXES) == "no_single_mechanism_target"
    # a target withheld beside a kept one counts against the single-target rule, as in the OnSIDES route
    assert sider_disqualification_reason(["a"], 1, ["N05AX08"], 1, NERVOUS_SYSTEM_ATC_PREFIXES) == "no_single_mechanism_target"
    assert sider_disqualification_reason(["a"], 0, [], None, NERVOUS_SYSTEM_ATC_PREFIXES) == "no_atc_code"
    assert sider_disqualification_reason(["a"], 0, ["C07AB02"], None, NERVOUS_SYSTEM_ATC_PREFIXES) == "atc_not_nervous_system"
    assert sider_disqualification_reason(["a"], 0, ["C07AB02"], None, ADMITTED_LISTS[1]) == "atc_not_admitted"
    assert sider_disqualification_reason(["a"], 0, ["C02CA01"], None, ADMITTED_LISTS[1]) is None
    assert EXCLUDED_BY_CURATION_REASON in SIDER_DRUG_LEVEL_REASONS and REJECTED_INDICATION_REASON not in SIDER_DRUG_LEVEL_REASONS


# ----------------------------------------------------------------------------------------------------------------------
# the HPO gene route


def test_hpo_annotations_of_genes_outside_the_graph_are_counted_once_per_annotation_on_a_target_symptom(tmp_path: Path):
    obo_path, annotations_path, crosswalk_path = write_monogenic_inputs(tmp_path)
    parents = load_hpo_is_a_parents_from_obo(obo_path)
    crosswalk = read_crosswalk_hpo_terms(crosswalk_path)
    roots = {symptom: terms[0] for symptom, terms in crosswalk.items()}
    excluded = {symptom: terms[1] for symptom, terms in crosswalk.items()}
    genes_in_graph = {"HMBS", "OTC"}
    without = monogenic_evidence_reports(parse_genes_to_phenotype(annotations_path), roots, parents, genes_in_graph, excluded)
    dropped: list[dict] = []
    duplicated_rows = list(parse_genes_to_phenotype(annotations_path)) * 2  # a triple read twice is counted once
    with_counting = monogenic_evidence_reports(duplicated_rows, roots, parents, genes_in_graph, excluded, dropped_gene_not_in_graph=dropped)
    assert [report.report_id for report in with_counting] == [report.report_id for report in without]
    # ADHDGENE's term and SHAREDGENE's short attention span are excluded from every target symptom, so they are not
    # rows the route would have read; SHAREDGENE's dementia and NOTINGRAPH's psychosis are
    assert sorted((row["gene_symbol"], row["disease_id"], row["hpo_id"]) for row in dropped) == [
        ("NOTINGRAPH", "OMIM:1", "HP:0000709"), ("SHAREDGENE", "ORPHA:2", "HP:0000726")]
    counts = left_out_counts(None, None, dropped, None, None)
    assert counts == {"hpo_gene_route": {"annotations_gene_not_in_graph": 2, "genes_not_in_graph": 2}}


# ----------------------------------------------------------------------------------------------------------------------
# the curated label rows


def test_curated_rows_whose_drug_has_no_node_are_listed_and_the_reports_are_unchanged(tmp_path: Path):
    rows = read_curated_label_events(write_curated_rows(tmp_path / "events.csv", [
        curated_row(), curated_row(perturbation_id="CID2"), curated_row(perturbation_id="CID2", term_as_printed="Dizziness"),
        curated_row(perturbation_id="CID3")]))
    nodes = {"CID1": '[["GENE:X", -1.0, 1.0]]'}
    dropped: list[dict] = []
    with_counting = curated_label_reports(rows, nodes, dropped_rows=dropped)
    assert [report.report_id for report in with_counting] == [report.report_id for report in curated_label_reports(rows, nodes)]
    assert [row["perturbation_id"] for row in dropped] == ["CID2", "CID2", "CID3"]
    assert left_out_counts(None, None, [], dropped, None)["curated_label_rows"] == {"rows_without_graph_nodes": 3, "drugs_without_graph_nodes": 2}


# ----------------------------------------------------------------------------------------------------------------------
# the Open Targets statements


def statement(target: str, direction: str, symptom: str) -> CuratedStatement:
    return CuratedStatement(target, direction, symptom, "some wording", "PMID:1")


def test_open_targets_statements_skipped_are_counted_by_reason_and_the_reports_are_unchanged():
    statements = [statement("GRIN1", "inhibition", "psychosis"),   # joins: the item carries a positive report
                  statement("DRD2", "inhibition", "psychosis"),    # a perturbation, but no positive report on the item
                  statement("CHRM1", "inhibition", "psychosis"),   # no perturbation for the target and direction
                  statement("HTR2A", "inhibition", "psychosis")]   # an evidenced-negative pair
    items = {("GRIN1", "psychosis", "induces"), ("HTR2A", "psychosis", "induces")}
    perturbation_of_target = {("GRIN1", "inhibition"): "GRIN1", ("DRD2", "inhibition"): "DRD2", ("HTR2A", "inhibition"): "HTR2A"}
    negatives = {("HTR2A", "psychosis")}
    skipped: dict[str, int] = {}
    with_counting = reliability_reports(statements, items, perturbation_of_target, evidenced_negative_pairs=negatives, skipped=skipped)
    assert with_counting == reliability_reports(statements, items, perturbation_of_target, evidenced_negative_pairs=negatives)
    assert [report["perturbation_id"] for report in with_counting] == ["GRIN1"]
    assert skipped == {NO_POSITIVE_REPORT_REASON: 1, NO_PERTURBATION_REASON: 1, EVIDENCED_NEGATIVE_REASON: 1}
    assert set(skipped) <= set(SKIP_REASONS)


# ----------------------------------------------------------------------------------------------------------------------
# the base graph


def write_interactions(path: Path, pairs: list[tuple[str, str]]) -> Path:
    with open(path, "w", newline="", encoding="utf-8") as interactions_file:
        writer = csv.DictWriter(interactions_file, delimiter="\t", fieldnames=["source_genesymbol", "target_genesymbol", "is_directed", "is_stimulation",
                                                                              "is_inhibition", "consensus_stimulation", "consensus_inhibition"])
        writer.writeheader()
        for source, target in pairs:
            writer.writerow({"source_genesymbol": source, "target_genesymbol": target, "is_directed": "True", "is_stimulation": "True",
                             "is_inhibition": "False", "consensus_stimulation": "True", "consensus_inhibition": "False"})
    return path


def test_signaling_self_loops_are_counted_and_give_no_edge(tmp_path: Path):
    nodes = pd.DataFrame([{"node_id": "GENE:MAPK1", "node_type": "gene", "gene_symbol": "MAPK1"}])
    _, edges, counts = build_signaling_layer(nodes, write_interactions(tmp_path / "interactions.tsv",
                                                                       [("MAPK1", "MAPK1"), ("MAPK1", "MAPK3"), ("MAPK3", "MAPK3")]))
    assert list(zip(edges.source_id, edges.target_id)) == [("GENE:MAPK1", "GENE:MAPK3")]
    assert counts["self_loops_skipped"] == 2


def test_the_join_keeps_the_edges_it_always_kept_and_counts_the_rest_by_source():
    nodes = pd.DataFrame({"node_id": ["a", "b", "c"]})
    layers = [pd.DataFrame({"source_id": ["a", "a", "x"], "target_id": ["b", "y", "c"], "evidence_source": ["Human-GEM", "Human-GEM", "OmniPath"]}),
              pd.DataFrame({"source_id": ["b", "a"], "target_id": ["c", "b"], "evidence_source": ["CollecTRI", "Human-GEM"]})]
    kept, dropped = join_edge_layers(nodes, layers)
    joined = pd.concat(layers, ignore_index=True).drop_duplicates()
    # the expression every build before 5 December 2026 used
    before = joined[joined.source_id.isin(set(nodes.node_id)) & joined.target_id.isin(set(nodes.node_id))]
    pd.testing.assert_frame_equal(kept, before)
    assert dropped_edge_counts(dropped) == {"edges": 2, "by_evidence_source": {"Human-GEM": 1, "OmniPath": 1}}
    assert dropped_edge_counts(dropped.iloc[0:0]) == {"edges": 0, "by_evidence_source": {}}


# ----------------------------------------------------------------------------------------------------------------------
# the writer and the reader


def test_the_assemblers_left_out_block_reads_back_through_the_report(tmp_path: Path):
    counts = left_out_counts({EXCLUDED_BY_CURATION_REASON: 7, "no_atc_code": 3, REJECTED_INDICATION_REASON: 1},
                             {EXCLUDED_BY_CURATION_REASON: {"CID1"}, "no_atc_code": {"CID5", "CID6"}},
                             [{"gene_symbol": "G1"}, {"gene_symbol": "G1"}, {"gene_symbol": "G2"}],
                             [{"perturbation_id": "CID9"}],
                             {"curated_statements": 4, "reports_appended": 1, "statement_constructs_skipped_by_reason": {NO_POSITIVE_REPORT_REASON: 3}})
    summary_path = tmp_path / "evidence_full_v5" / "evidence_summary.json"
    summary_path.parent.mkdir(parents=True)
    summary_path.write_text(json.dumps({"unmapped": 0, "reports": {"reports_dropped_unknown_provenance": 0}, "left_out": counts}), encoding="utf-8")
    section = assembler_section(tmp_path, "v5")
    rows = {(row.left_out, row.reason): row.count for row in section.counts}
    assert rows[("SIDER drug-symptom events", f"`{EXCLUDED_BY_CURATION_REASON}`")] == 7
    assert rows[("SIDER drug-symptom events", f"`{REJECTED_INDICATION_REASON}`")] == 1
    assert rows[("drugs (SIDER route), every event left out", "`no_atc_code`")] == 2
    assert ("drugs (SIDER route), every event left out", f"`{REJECTED_INDICATION_REASON}`") not in rows
    assert rows[("HPO gene-phenotype annotations on a target symptom (gene, disease, term)", "the gene is not a graph gene")] == 3
    assert rows[("genes with annotations on a target symptom", "not a graph gene")] == 2
    assert rows[("drugs of the curated label rows", "the drug's curated targets have no graph node")] == 1
    assert rows[("Open Targets statements, per construct (`--open-targets-scoped-rows`), not appended", f"`{NO_POSITIVE_REPORT_REASON}`")] == 3
    assert None not in rows.values() and section.gaps == []
