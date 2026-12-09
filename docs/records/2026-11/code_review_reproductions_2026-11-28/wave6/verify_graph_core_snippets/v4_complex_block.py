"""Verify F4: a descriptor table whose entity vectors take their own block (prefix complex_), by both documented
routes (columns differ; no protein table), split by descriptor_blocks."""
import pandas as pd
from mechanistic_pathway_learning.graph.node_descriptors import assemble_node_descriptor_table, descriptor_blocks

graph_nodes = pd.DataFrame({"node_id": ["GENE:AAA", "RCTE_1"], "node_type": ["gene", "protein_entity"], "gene_symbol": ["AAA", None]})
complex_vectors = pd.DataFrame([[1.5, 2.5]], index=pd.Index(["RCTE_1"], name="node_id"), columns=["go_1", "go_2"])
routes = {
    "protein and complex columns differ": dict(protein_table=pd.DataFrame([[0.5]], index=pd.Index(["AAA"], name="gene"), columns=["go_1"]), complex_table=complex_vectors),
    "no protein table (build_node_descriptors --no-proteins --complex-descriptors)": dict(protein_table=None, complex_table=complex_vectors),
}
for route_name, tables in routes.items():
    table = assemble_node_descriptor_table(graph_nodes, **tables)
    try:
        descriptor_blocks(table.columns)
        print(route_name, "->", list(table.columns), "split fine")
    except ValueError as error:
        print(route_name, "->", list(table.columns), "raises:", error)
