"""Amendment item 37b's two code parts: the region rule (a gene is brain-expressed when it reaches the threshold in any
brain region of GTEx or of HPA's regional bulk) and the annotation order (the expression values are attached after the
last build stage that adds gene nodes, with a test that fails while a gene node whose symbol is in the expression table
carries no value). graph/build_physiology_graph.py and experiments/build_neuronal_graph_variant.py hold the code."""
from __future__ import annotations

import ast
import zipfile
from pathlib import Path

import pandas as pd
import pytest

from experiments.build_neuronal_graph_variant import attach_expression_after_the_last_gene_node
from experiments.set_aside_predating_graphs import EXPRESSION_COLUMN, graph_predates_region_rule, node_columns
from mechanistic_pathway_learning.graph.build_physiology_graph import (
    DEFAULT_GTEX_MEDIAN_TPM_PATH,
    DEFAULT_HPA_BRAIN_REGION_PATH,
    HPA_BRAIN_REGION_NODE_COLUMN,
    HPA_BRAIN_REGION_THRESHOLD_COLUMN,
    ExpressionTables,
    annotate_brain_expression,
    attach_expression_values,
    brain_expressed_symbols,
    gene_nodes_missing_expression,
    load_brain_expression,
    load_expression_tables,
    load_hpa_brain_region_expression,
)
from mechanistic_pathway_learning.graph.manganese_extension import add_manganese

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
EXPRESSION_COLUMNS = ("brain_median_tpm_max", HPA_BRAIN_REGION_NODE_COLUMN, "cell_class_ncpm_max")


def write_gct(path: Path) -> None:
    header = ["Name", "Description", "Liver", "Brain_Cortex", "Brain_Hypothalamus"]
    rows = [
        ["ENSG00000000419.12", "DPM1", "50", "0.2", "3.5"],     # brain-expressed in GTEx
        ["ENSG00000001084.13", "GCLC", "80", "0.1", "0.4"],     # below the threshold in GTEx and in HPA
        ["ENSG00000139287.12", "TPH2", "0.0", "0.1", "0.3"],    # below in GTEx, above in an HPA region (a small brainstem nucleus)
        ["ENSG00000108576.10", "SLC6A4", "2", "0.1", "0.2"],    # below in GTEx; in HPA above by nTPM, below by TPM
        ["ENSG00000196660.10", "SLC30A10", "30", "4", "6"],     # the gene the manganese variant adds when absent
        ["ENSG00000135750.6", "KCNK1", "20", "146", "90"],      # a gene a later stage adds (146 TPM on v5, rulings section 8 (c))
    ]
    path.write_text("#1.2\n6\t3\n" + "\n".join("\t".join(row) for row in [header, *rows]) + "\n")


def write_hpa_regions(path: Path) -> None:
    """HPA's regional bulk as HPA serves it: a zip holding one tab-separated table with TPM, pTPM and nTPM per region."""
    rows = [
        ("ENSG00000000419", "DPM1", "cerebral cortex", 2.0, 2.5, 2.2), ("ENSG00000000419", "DPM1", "pons", 3.0, 3.1, 3.3),
        ("ENSG00000001084", "GCLC", "cerebral cortex", 0.3, 0.3, 0.4), ("ENSG00000001084", "GCLC", "pons", 0.2, 0.2, 0.3),
        ("ENSG00000139287", "TPH2", "cerebral cortex", 0.1, 0.1, 0.1), ("ENSG00000139287", "TPH2", "pons", 12.0, 14.0, 15.0),
        ("ENSG00000108576", "SLC6A4", "cerebral cortex", 0.1, 0.1, 0.2), ("ENSG00000108576", "SLC6A4", "pons", 0.5, 0.6, 1.8),
        ("ENSG00000196660", "SLC30A10", "cerebral cortex", 5.0, 5.0, 5.0), ("ENSG00000196660", "SLC30A10", "pons", 4.0, 4.0, 4.0),
        ("ENSG00000135750", "KCNK1", "cerebral cortex", 80.0, 85.0, 90.0), ("ENSG00000135750", "KCNK1", "pons", 20.0, 20.0, 20.0),
        ("ENSG00000999999", "HPAONLY", "cerebral cortex", 0.0, 0.0, 0.0), ("ENSG00000999999", "HPAONLY", "pons", 7.0, 7.0, 7.0),
    ]
    text = "Gene\tGene name\tBrain region\tTPM\tpTPM\tnTPM\n" + "".join("\t".join(map(str, row)) + "\n" for row in rows)
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("rna_brain_region_hpa.tsv", text)


def cell_class_table() -> pd.DataFrame:
    return pd.DataFrame({"ensembl_gene_id": ["ENSG00000000419", "ENSG00000001084", "ENSG00000196660", "ENSG00000135750"],
                         "gene_symbol": ["DPM1", "GCLC", "SLC30A10", "KCNK1"], "cell_class_ncpm_max": [30.0, 0.2, 12.0, 400.0]})


def gene(symbol: str, ensembl: str | None = None) -> dict:
    return {"node_id": f"GENE:{symbol}", "node_type": "gene", "display_name": symbol, "gene_symbol": symbol, "ensembl_gene_id": ensembl,
            "in_metabolic_layer": False, "degree": 1}


@pytest.fixture
def tables(tmp_path: Path) -> ExpressionTables:
    write_gct(tmp_path / "median_tpm.gct")
    write_hpa_regions(tmp_path / "rna_brain_region_hpa.tsv.zip")
    return ExpressionTables(load_brain_expression(tmp_path / "median_tpm.gct"),
                            load_hpa_brain_region_expression(tmp_path / "rna_brain_region_hpa.tsv.zip"), cell_class_table(),
                            {"hpa_brain_region": {"value_column": "TPM"}, "cell_class_expression": None})


def test_a_gene_is_brain_expressed_when_it_reaches_the_threshold_in_a_brain_region_of_gtex_or_of_hpa(tmp_path: Path, tables: ExpressionTables) -> None:
    hpa = tables.hpa_brain_region
    assert HPA_BRAIN_REGION_THRESHOLD_COLUMN == "TPM", "the open question of 9.155 (3) is answered by the owner, not by a default changed here"
    assert set(hpa.hpa_brain_region_count) == {2} and hpa.set_index("gene_symbol").loc["TPH2", HPA_BRAIN_REGION_NODE_COLUMN] == 12.0
    nodes = pd.DataFrame([gene("DPM1", "ENSG00000000419"), gene("GCLC"), gene("TPH2"), gene("SLC6A4"), gene("HPAONLY"), gene("NOWHERE"),
                          {"node_id": "MAR00001", "node_type": "reaction"}])
    by_id = annotate_brain_expression(nodes, tables.gtex, 1.0, hpa).set_index("node_id")
    assert by_id.loc["GENE:DPM1", "brain_expressed"]                                      # GTEx (and HPA)
    assert by_id.loc["GENE:TPH2", "brain_expressed"] and by_id.loc["GENE:TPH2", "brain_median_tpm_max"] == 0.3  # HPA alone; the GTEx value stays GTEx's
    assert by_id.loc["GENE:HPAONLY", "brain_expression_known"] and by_id.loc["GENE:HPAONLY", "brain_expressed"]  # in HPA and not in GTEx
    assert by_id.loc["GENE:GCLC", "brain_expression_known"] and not by_id.loc["GENE:GCLC", "brain_expressed"]   # below in both
    assert not by_id.loc["GENE:SLC6A4", "brain_expressed"]                                # 0.5 TPM in its best region
    assert not by_id.loc["GENE:NOWHERE", "brain_expression_known"] and not by_id.loc["GENE:NOWHERE", "brain_expressed"]
    assert not by_id.loc["MAR00001", "brain_expression_known"] and not by_id.loc["MAR00001", "brain_expressed"]
    # the column is the open question: by nTPM SLC6A4 reaches the threshold in the pons
    by_ntpm = load_hpa_brain_region_expression(tmp_path / "rna_brain_region_hpa.tsv.zip", "nTPM")
    assert annotate_brain_expression(nodes, tables.gtex, 1.0, by_ntpm).set_index("node_id").loc["GENE:SLC6A4", "brain_expressed"]
    with pytest.raises(ValueError, match="must be one of"):
        load_hpa_brain_region_expression(tmp_path / "rna_brain_region_hpa.tsv.zip", "FPKM")
    # without the HPA table the rule is the one before item 37b, GTEx alone
    gtex_alone = annotate_brain_expression(nodes, tables.gtex, 1.0).set_index("node_id")
    assert not gtex_alone.loc["GENE:TPH2", "brain_expressed"] and not gtex_alone.loc["GENE:HPAONLY", "brain_expression_known"]
    assert gtex_alone[HPA_BRAIN_REGION_NODE_COLUMN].isna().all()
    # the neuronal variant's brain-expressed catalysts follow the same rule
    assert brain_expressed_symbols(tables, 1.0) == {"DPM1", "TPH2", "SLC30A10", "KCNK1", "HPAONLY"}


def test_the_build_refuses_a_missing_regional_table_rather_than_apply_the_rule_before_item_37b(tmp_path: Path) -> None:
    write_gct(tmp_path / "median_tpm.gct")
    with pytest.raises(FileNotFoundError, match="item 37b"):
        load_expression_tables(tmp_path / "median_tpm.gct", tmp_path / "absent.tsv.zip")
    write_hpa_regions(tmp_path / "rna_brain_region_hpa.tsv.zip")
    read = load_expression_tables(tmp_path / "median_tpm.gct", tmp_path / "rna_brain_region_hpa.tsv.zip", cell_class_expression_path=tmp_path / "absent")
    assert read.summary["hpa_brain_region"]["value_column"] == "TPM" and read.summary["hpa_brain_region"]["regions"] == 2
    assert read.cell_class.empty and read.summary["cell_class_expression"] is None


def test_a_gene_node_a_later_stage_adds_carries_no_value_until_the_values_are_attached_after_it(tables: ExpressionTables) -> None:
    """The test item 37b asks for, on the stages of the build: the base build attaches the values, the manganese variant
    then adds GENE:SLC30A10 and the neuronal stage GENE:KCNK1 from blank rows, and the check fails on both until the
    neuronal stage attaches the values to its finished table."""
    nodes = pd.DataFrame([gene("DPM1", "ENSG00000000419"), gene("GCLC"), gene("HPAONLY"),
                          {"node_id": "MAR00001", "node_type": "reaction", "display_name": "r", "degree": 2}])
    edges = pd.DataFrame([{"source_id": "GENE:DPM1", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM GPR"},
                          {"source_id": "GENE:GCLC", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM GPR"}])
    base = attach_expression_values(nodes, edges, tables, 1.0)
    assert not any(gene_nodes_missing_expression(base, tables).values())
    assert base.set_index("node_id").loc["GENE:HPAONLY", "brain_expression_known"], "the reaction step leaves a gene known to HPA alone known"
    # the manganese variant adds SLC30A10, which the base graph lacks, from a blank row
    with_manganese, manganese_edges, _, summary = add_manganese(base, edges, ["catalyzed_by"], {})
    assert summary["gene_nodes_added"] == ["SLC30A10"]
    # the neuronal stage adds its genes the same way (reactome_import.add_node, neurotransmission_regulation)
    finished = pd.concat([with_manganese, pd.DataFrame([{column: None for column in with_manganese.columns} | gene("KCNK1")])], ignore_index=True)
    missing = gene_nodes_missing_expression(finished, tables)
    for column in EXPRESSION_COLUMNS:
        assert missing[column] == ["GENE:KCNK1", "GENE:SLC30A10"], column  # the defect: this is what the build of 12 November 2026 held

    attached, record = attach_expression_after_the_last_gene_node(finished, manganese_edges, tables, True, 1.0, 1.0)
    assert gene_nodes_missing_expression(attached, tables) == {column: [] for column in EXPRESSION_COLUMNS}
    by_id = attached.set_index("node_id")
    assert by_id.loc["GENE:KCNK1", "brain_median_tpm_max"] == 146.0 and by_id.loc["GENE:KCNK1", "brain_expressed"]
    assert by_id.loc["GENE:SLC30A10", "cell_class_ncpm_max"] == 12.0 and by_id.loc["GENE:SLC30A10", HPA_BRAIN_REGION_NODE_COLUMN] == 5.0
    assert by_id.loc["GENE:DPM1", "brain_median_tpm_max"] == 3.5, "a node the base build annotated keeps its values"
    assert record["gene_nodes_added_after_the_base_annotation"] == 2 and record["of_which_brain_expressed"] == 2
    assert record["of_which_cell_class_expression_known"] == 2 and record["base_gene_nodes_whose_brain_expressed_changed"] == 0


def test_a_base_graph_without_expression_columns_is_written_without_them(tables: ExpressionTables) -> None:
    """The slice lineage: the release graph carries no expression column, and its neuronal variant gains none."""
    nodes = pd.DataFrame([gene("DPM1"), gene("KCNK1")])
    returned, record = attach_expression_after_the_last_gene_node(nodes, pd.DataFrame(columns=["source_id", "target_id", "relation_type"]),
                                                                  tables, False, 1.0, 1.0)
    assert returned is nodes and record.startswith("not attached")


def test_the_base_build_applies_the_region_rule_and_records_what_each_table_contributed(tmp_path: Path, monkeypatch) -> None:
    """build_physiology_graph end to end on a two-gene metabolic layer (Human-GEM stubbed out): the nodes it writes carry
    the HPA column and the region rule's flag, and its summary says which table each brain-expressed gene came from."""
    from mechanistic_pathway_learning.graph import build_physiology_graph as builder

    write_gct(tmp_path / "median_tpm.gct")
    write_hpa_regions(tmp_path / "rna_brain_region_hpa.tsv.zip")
    nodes = pd.DataFrame([
        {"node_id": "MAM00001c", "node_type": "metabolite", "display_name": "x", "compartment": "c", "base_metabolite_id": "MAM00001", "degree": 1},
        {"node_id": "MAR00001", "node_type": "reaction", "display_name": "r", "compartment": "c", "is_transport": False, "reversible": False,
         "gene_reaction_rule": "DPM1 or TPH2", "subsystem": "s", "degree": 3},
        {**gene("DPM1", "ENSG00000000419"), "in_metabolic_layer": True}, {**gene("TPH2", "ENSG00000139287"), "in_metabolic_layer": True}])
    edges = pd.DataFrame([{"source_id": "MAM00001c", "target_id": "MAR00001", "relation_type": "substrate_of", "sign": 1.0, "evidence_source": "Human-GEM"},
                          {"source_id": "GENE:DPM1", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM GPR"},
                          {"source_id": "GENE:TPH2", "target_id": "MAR00001", "relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM GPR"}])
    monkeypatch.setattr(builder, "load_human_gem", lambda path: None)
    monkeypatch.setattr(builder, "build_metabolic_layer", lambda model, symbols, yaml_path: (nodes, edges))
    summary = builder.build_physiology_graph(tmp_path / "model.xml", tmp_path / "graph", brain_expression_path=tmp_path / "median_tpm.gct",
                                             curated_edge_sign_overrides_path=None, admitted_receptor_g_alpha_coupling_path=None,
                                             hpa_brain_region_path=tmp_path / "rna_brain_region_hpa.tsv.zip")
    counts = summary["brain_expression"]
    assert counts["gene_nodes_brain_expressed"] == 2 and counts["gene_nodes_brain_expressed_by_gtex"] == 1
    assert counts["gene_nodes_brain_expressed_by_hpa_brain_region_alone"] == 1 and counts["hpa_brain_region"]["value_column"] == "TPM"
    written = pd.read_parquet(tmp_path / "graph" / "nodes.parquet").set_index("node_id")
    assert written.loc["GENE:TPH2", "brain_expressed"] and written.loc["GENE:TPH2", HPA_BRAIN_REGION_NODE_COLUMN] == 12.0


def assignment_lines(function: ast.FunctionDef, name: str) -> dict[int, str]:
    """{line: the called function's name} of every statement in function that assigns a call's result to name, alone
    or in a tuple."""
    lines = {}
    for node in ast.walk(function):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            targets = [element for target in node.targets for element in (target.elts if isinstance(target, ast.Tuple) else [target])]
            if any(isinstance(target, ast.Name) and target.id == name for target in targets):
                called = node.value.func
                lines[node.lineno] = called.id if isinstance(called, ast.Name) else ast.unparse(called)
    return lines


def function_named(path: Path, name: str) -> ast.FunctionDef:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return next(node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name == name)


def test_no_stage_adds_a_node_after_the_values_are_attached() -> None:
    """The order itself, in the two builders' code: in the neuronal builder (the last stage that adds gene nodes) every
    assignment of the node table comes before the attachment and the table is written after it; in the base build
    every layer is added before it."""
    neuronal = function_named(REPOSITORY_ROOT / "experiments" / "build_neuronal_graph_variant.py", "main")
    assigned = assignment_lines(neuronal, "new_nodes")
    attachment = [line for line, called in assigned.items() if called == "attach_expression_after_the_last_gene_node"]
    assert len(attachment) == 1, assigned
    assert max(line for line in assigned if line != attachment[0]) < attachment[0], assigned
    writes = [node.lineno for node in ast.walk(neuronal) if isinstance(node, ast.Call) and ast.unparse(node.func) == "new_nodes.to_parquet"]
    assert writes and min(writes) > attachment[0]

    base = function_named(REPOSITORY_ROOT / "mechanistic_pathway_learning" / "graph" / "build_physiology_graph.py", "build_physiology_graph")
    assigned = assignment_lines(base, "nodes")
    attachment = [line for line, called in assigned.items() if called == "attach_expression_values"]
    layers = [line for line, called in assigned.items() if called.startswith("build_")]
    assert len(attachment) == 1 and layers and max(layers) < attachment[0], assigned


PROCESSED = REPOSITORY_ROOT / "data" / "processed"
BUILT_GRAPHS = sorted(path.parent for path in PROCESSED.glob("graph*/nodes.parquet"))


@pytest.fixture(scope="module")
def expression_tables_on_disk() -> ExpressionTables:
    """The pinned expression tables, read once for every built graph checked; skipped when the GTEx file is absent (a
    file that is there but will not read fails, not skips)."""
    if not (REPOSITORY_ROOT / DEFAULT_GTEX_MEDIAN_TPM_PATH).exists():
        pytest.skip(f"the GTEx file is not on disk ({DEFAULT_GTEX_MEDIAN_TPM_PATH})")
    hpa_path = REPOSITORY_ROOT / DEFAULT_HPA_BRAIN_REGION_PATH
    return load_expression_tables(REPOSITORY_ROOT / DEFAULT_GTEX_MEDIAN_TPM_PATH, hpa_path if hpa_path.exists() else None)


@pytest.mark.parametrize("graph", BUILT_GRAPHS or [None], ids=lambda graph: graph.name if graph is not None else "no-graph-on-disk")
def test_no_gene_node_of_a_built_graph_on_disk_lacks_a_value_its_expression_table_holds(graph: Path | None, request) -> None:
    """A guard on the graphs the rebuild writes, one case per graph directory on disk. A graph built before item 37b's
    rebuild has no hpa_brain_region_max column (the build of 12 November 2026 also held 182 gene nodes without a GTEx
    value): it is skipped, not failed, because scripts/rebuild_data_layer.sh no longer keeps it but sets it aside in
    data/processed/predates_region_rule and builds it again (experiments/set_aside_predating_graphs.py), so it says
    nothing about the current build. The slice lineage carries no expression columns and is skipped too. The cell-class
    column is checked by the fixture test above; reading its table needs the brain atlas files."""
    if graph is None:
        pytest.skip(f"no built graph on disk ({PROCESSED})")
    if EXPRESSION_COLUMN not in node_columns(graph / "nodes.parquet"):
        pytest.skip(f"{graph.name}: the slice lineage carries no expression columns")
    if graph_predates_region_rule(graph / "nodes.parquet"):
        pytest.skip(f"{graph.name} predates amendment item 37b (its nodes have no {HPA_BRAIN_REGION_NODE_COLUMN}): it was built "
                    "under the rule before the region rule, and the next run of scripts/rebuild_data_layer.sh sets it aside in "
                    "data/processed/predates_region_rule and builds it again")
    read = request.getfixturevalue("expression_tables_on_disk")
    nodes = pd.read_parquet(graph / "nodes.parquet")
    missing = {column: f"{len(genes)}, among them {genes[:5]}" for column, genes in gene_nodes_missing_expression(nodes, read).items() if genes}
    assert not missing, f"{graph.name}: gene nodes carry no value although their expression table holds one: {missing}"
