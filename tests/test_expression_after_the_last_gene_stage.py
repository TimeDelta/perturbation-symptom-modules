"""Amendment item 37b's two code parts: the region rule (a gene is brain-expressed when it reaches the threshold in any
brain region of GTEx or of HPA's regional bulk) and the annotation order (the expression values are attached after the
last build stage that adds gene nodes, with a test that fails while a gene node whose symbol is in the expression table
carries no value). graph/build_physiology_graph.py and experiments/build_neuronal_graph_variant.py hold the code. Also
decision 9.169's reaction value and flag on the finished tables of the two variant stages, which the attachment gives
every reaction: experiments/build_manganese_graph_variant.py calls the neuronal builder's attachment on its own finished
table since 14 December 2026, so SLC30A10, the gene node it adds, carries its values there."""
from __future__ import annotations

import ast
import json
import zipfile
from pathlib import Path

import pandas as pd
import pytest

from experiments.build_neuronal_graph_variant import CURATED_REACTIONS, HUMAN_GEM_CATALYSIS_REMOVED, attach_expression_after_the_last_gene_node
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
from mechanistic_pathway_learning.graph.curated_mechanisms import DEFAULT_CURATED_MECHANISMS_PATH, add_curated_mechanisms, read_curated_mechanisms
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
    assert HPA_BRAIN_REGION_THRESHOLD_COLUMN == "TPM", "the owner ruled the TPM column on 7 December 2026 (item 37b; decision 9.155 (3))"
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
    # the column is the ruled one, TPM: by nTPM SLC6A4 would reach the threshold in the pons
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
    values are attached to the finished table. Here the two additions are attached once; in the build each variant stage
    attaches them to its own table (the manganese variant since 14 December 2026)."""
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


def test_no_catalysis_edge_changes_after_the_reactions_take_their_values() -> None:
    """Decision 9.169's rule on the finished tables, in the two variant builders' code: in the neuronal builder no
    assignment of the edge table follows the attachment (which ends by giving every reaction its value and flag), and the
    manganese builder calls the same attachment after it adds its edges and before it writes the table."""
    neuronal = function_named(REPOSITORY_ROOT / "experiments" / "build_neuronal_graph_variant.py", "main")
    attachment = [line for line, called in assignment_lines(neuronal, "new_nodes").items() if called == "attach_expression_after_the_last_gene_node"]
    edges_assigned = assignment_lines(neuronal, "new_edges")
    assert len(attachment) == 1 and edges_assigned and max(edges_assigned) < attachment[0], edges_assigned

    manganese = function_named(REPOSITORY_ROOT / "experiments" / "build_manganese_graph_variant.py", "main")
    assigned = assignment_lines(manganese, "new_nodes")
    manganese_attachment = [line for line, called in assigned.items() if called == "attach_expression_after_the_last_gene_node"]
    extension = [line for line, called in assigned.items() if called == "add_manganese"]
    assert len(manganese_attachment) == 1 and len(extension) == 1 and extension[0] < manganese_attachment[0], assigned
    assert max(assignment_lines(manganese, "new_edges")) < manganese_attachment[0]
    writes = [node.lineno for node in ast.walk(manganese) if isinstance(node, ast.Call) and ast.unparse(node.func) == "new_nodes.to_parquet"]
    assert writes and min(writes) > manganese_attachment[0]


def write_catalyst_gct(path: Path) -> None:
    """GTEx medians for the catalysts of the reactions the variant stages add or rewire."""
    header = ["Name", "Description", "Liver", "Brain_Cortex", "Brain_Hypothalamus"]
    rows = [
        ["ENSG00000132763.15", "MMACHC", "6", "3.9", "2.0"],      # MAR08613's one catalyst, from the curated table
        ["ENSG00000144285.15", "SCN1A", "0.1", "12", "9"],        # catalysts of the curated MAR_NAV_SODIUM
        ["ENSG00000136531.16", "SCN2A", "0.1", "20", "11"],
        ["ENSG00000007314.12", "SCN4A", "1", "0.2", "0.1"],       # below the threshold in every brain tissue
        ["ENSG00000089060.12", "SLC8B1", "9", "11.97", "8"],      # MAR09580's one catalyst in Human-GEM, which the neuronal stage removes
        ["ENSG00000104635.14", "SLC39A14", "40", "5", "3"],       # catalysts of the manganese uptake
        ["ENSG00000138821.13", "SLC39A8", "10", "0.5", "0.4"],
        ["ENSG00000196660.10", "SLC30A10", "30", "4", "6"],       # the manganese exporter, added by the manganese variant
        ["ENSG00000142319.18", "SLC6A3", "0.1", "0.3", "2.5"],    # the transporter of the curated MAR_DOPAMINE_EFFLUX
    ]
    path.write_text(f"#1.2\n{len(rows)}\t3\n" + "\n".join("\t".join(row) for row in [header, *rows]) + "\n")


def test_every_reaction_of_the_variants_finished_tables_takes_its_catalysts_value_and_flag(tmp_path: Path, monkeypatch) -> None:
    """Decision 9.169's rule on the tables the variant stages write: the manganese builder's finished table gives its
    transport reactions their transporters' value and flag; in the neuronal stage's finished table MAR08613 takes
    MMACHC's through the curated edge (docs/curated_dead_end_mechanisms.csv), a curated reaction (MAR_NAV_SODIUM) and a
    curated reverse-transport reaction (MAR_DOPAMINE_EFFLUX, catalyzes_reverse_transport) take their catalysts', and
    MAR09580, whose one catalysis edge HUMAN_GEM_CATALYSIS_REMOVED removes, takes none."""
    from experiments import build_manganese_graph_variant

    write_catalyst_gct(tmp_path / "median_tpm.gct")
    tables = ExpressionTables(load_brain_expression(tmp_path / "median_tpm.gct"), None, pd.DataFrame(columns=["ensembl_gene_id", "gene_symbol", "cell_class_ncpm_max"]),
                              {"hpa_brain_region": "not read", "cell_class_expression": None})
    symbols = ("MMACHC", "SCN1A", "SCN2A", "SCN4A", "SLC8B1", "SLC39A14", "SLC39A8", "SLC6A3")
    reaction = {"node_type": "reaction", "display_name": "r", "degree": 1}
    nodes = pd.DataFrame([gene(symbol) for symbol in symbols] + [{**reaction, "node_id": "MAR08613"}, {**reaction, "node_id": "MAR09580"}])
    edge = {"relation_type": "catalyzed_by", "sign": 1.0, "evidence_source": "Human-GEM GPR"}
    edges = pd.DataFrame([{**edge, "source_id": "GENE:SLC8B1", "target_id": "MAR09580"}])
    base = attach_expression_values(nodes, edges, tables, 1.0).set_index("node_id")
    assert base.loc["MAR09580", "brain_median_tpm_max"] == 11.97 and base.loc["MAR09580", "brain_expressed"]
    assert pd.isna(base.loc["MAR08613", "brain_median_tpm_max"]) and not base.loc["MAR08613", "brain_expressed"], "no catalyst in the base graph"

    # the manganese builder, run on the base graph as scripts/rebuild_data_layer.sh runs it
    graph = tmp_path / "graph_full"
    graph.mkdir()
    base.reset_index().to_parquet(graph / "nodes.parquet")
    edges.to_parquet(graph / "edges.parquet")
    (graph / "relation_types.json").write_text('["catalyzed_by"]')
    (tmp_path / "cofactors.tsv").write_text("Gene Names (primary)\tCofactor\tSubcellular location [CC]\n")
    # the builder reads the expression tables from their default paths; here it takes the test's
    monkeypatch.setattr(build_manganese_graph_variant, "load_expression_tables", lambda *arguments, **options: tables)
    monkeypatch.setattr("sys.argv", ["build_manganese_graph_variant.py", "--graph-dirs", str(graph), "--cofactor-table", str(tmp_path / "cofactors.tsv"),
                                     "--minimum-brain-tpm", "1.0", "--cell-class-detection-threshold-ncpm", "1.0"])
    build_manganese_graph_variant.main()
    manganese_nodes = pd.read_parquet(tmp_path / "graph_full_manganese" / "nodes.parquet")
    manganese_edges = pd.read_parquet(tmp_path / "graph_full_manganese" / "edges.parquet")
    by_id = manganese_nodes.set_index("node_id")
    assert by_id.loc["MAR_MN2_UPTAKE", "brain_median_tpm_max"] == 5.0 and by_id.loc["MAR_MN2_UPTAKE", "brain_expressed"]  # SLC39A14's, the larger
    assert by_id.loc["MAR_MN2_UPTAKE", "brain_expression_known"] and not by_id.loc["MAR_MN2_UPTAKE", "expression_below_detection"]
    # SLC30A10 is added here from a blank row and takes its values when the builder attaches them to its finished table
    assert by_id.loc["GENE:SLC30A10", "brain_median_tpm_max"] == 6.0 and by_id.loc["GENE:SLC30A10", "brain_expressed"]
    assert by_id.loc["MAR_MN2_EXPORT", "brain_median_tpm_max"] == 6.0 and by_id.loc["MAR_MN2_EXPORT", "brain_expressed"], "SLC30A10's"
    manganese_summary = json.loads((tmp_path / "graph_full_manganese" / "manganese_extension_summary.json").read_text())
    assert manganese_summary["expression_annotation"]["gene_nodes_added_after_the_base_annotation"] == 1
    assert by_id.loc["MAR09580", "brain_median_tpm_max"] == 11.97, "the manganese variant keeps the base graph's catalysis"

    # the neuronal stage: a curated reaction from a blank row with its catalysts' edges (reactome_import), the curated
    # MMACHC edge, and the removal of the misplaced Human-GEM catalysis
    blank = {column: None for column in manganese_nodes.columns}
    curated = {curated.reaction_id: curated for curated in CURATED_REACTIONS}
    gene_ids = set(manganese_nodes.loc[manganese_nodes.node_type == "gene", "node_id"])
    added_nodes, added_edges = [], []
    for reaction_id in ("MAR_NAV_SODIUM", "MAR_DOPAMINE_EFFLUX"):
        added_nodes.append({**blank, "node_id": reaction_id, "node_type": "reaction", "display_name": curated[reaction_id].display_name, "degree": 0})
        added_edges += [{**edge, "source_id": f"GENE:{catalyst}", "target_id": reaction_id, "relation_type": curated[reaction_id].catalysis_relation}
                        for catalyst in curated[reaction_id].catalysts if f"GENE:{catalyst}" in gene_ids]
    assert {row["relation_type"] for row in added_edges if row["target_id"] == "MAR_DOPAMINE_EFFLUX"} == {"catalyzes_reverse_transport"}
    finished_nodes = pd.concat([manganese_nodes, pd.DataFrame(added_nodes)], ignore_index=True)
    finished_edges = pd.concat([manganese_edges, pd.DataFrame(added_edges)], ignore_index=True)
    removed = {(f"GENE:{gene_symbol}", reaction_id) for gene_symbol, reaction_id in HUMAN_GEM_CATALYSIS_REMOVED}
    assert ("GENE:SLC8B1", "MAR09580") in removed
    finished_edges = finished_edges[~pd.Series(list(zip(finished_edges.source_id, finished_edges.target_id))).isin(removed).to_numpy()]
    curated_rows = read_curated_mechanisms(REPOSITORY_ROOT / DEFAULT_CURATED_MECHANISMS_PATH)
    curated_rows = curated_rows[curated_rows.target_id == "MAR08613"].reset_index(drop=True)
    assert list(zip(curated_rows.source_id, curated_rows.relation_type)) == [("GENE:MMACHC", "catalyzed_by")]
    finished_nodes, finished_edges, _, _ = add_curated_mechanisms(finished_nodes, finished_edges, ["catalyzed_by", "catalyzes_reverse_transport"], curated_rows)

    attached, _ = attach_expression_after_the_last_gene_node(finished_nodes, finished_edges, tables, True, 1.0, 1.0)
    by_id = attached.set_index("node_id")
    assert by_id.loc["MAR08613", "brain_median_tpm_max"] == by_id.loc["GENE:MMACHC", "brain_median_tpm_max"] == 3.9
    assert by_id.loc["MAR08613", "brain_expressed"] and by_id.loc["MAR08613", "brain_expression_known"]
    assert by_id.loc["MAR_NAV_SODIUM", "brain_median_tpm_max"] == 20.0 and by_id.loc["MAR_NAV_SODIUM", "brain_expressed"]  # SCN2A's, the largest
    assert by_id.loc["MAR_DOPAMINE_EFFLUX", "brain_median_tpm_max"] == 2.5 and by_id.loc["MAR_DOPAMINE_EFFLUX", "brain_expressed"]
    assert by_id.loc["MAR_MN2_EXPORT", "brain_median_tpm_max"] == 6.0 and by_id.loc["MAR_MN2_EXPORT", "brain_expressed"], "SLC30A10's, attached in the manganese stage and again here"
    assert pd.isna(by_id.loc["MAR09580", "brain_median_tpm_max"]) and not by_id.loc["MAR09580", "brain_expressed"]
    assert not by_id.loc["MAR09580", "brain_expression_known"], "the removed edge no longer counts"
    reactions = attached[attached.node_type == "reaction"]
    assert not reactions.expression_below_detection.astype(bool).any()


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
