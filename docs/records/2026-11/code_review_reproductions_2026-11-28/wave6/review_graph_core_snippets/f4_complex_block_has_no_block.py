"""assemble_node_descriptor_table's documented separate entity block (complex_ prefix, when the entity and protein
columns differ) is not a block of DESCRIPTOR_BLOCK_PREFIXES, so descriptor_blocks refuses the table it builds."""
import pandas as pd
from mechanistic_pathway_learning.graph.node_descriptors import assemble_node_descriptor_table, descriptor_blocks

nodes = pd.DataFrame([{"node_id": "GENE:A", "node_type": "gene", "gene_symbol": "A"},
                      {"node_id": "RCTE_1", "node_type": "protein_entity", "gene_symbol": None}])
protein_table = pd.DataFrame({"go_1": [0.5]}, index=["A"])
complex_table = pd.DataFrame({"go_2": [0.25]}, index=["RCTE_1"])  # different columns: the documented complex_ block
table = assemble_node_descriptor_table(nodes, protein_table=protein_table, complex_table=complex_table)
print("columns:", list(table.columns))
try:
    print(descriptor_blocks(table.columns))
except ValueError as error:
    print("descriptor_blocks raised:", error)
