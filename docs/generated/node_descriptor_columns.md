# Node descriptor columns

Version 5, generated 2026-12-14 by experiments/write_descriptor_column_doc.py from the code at commit a1bcab76. Rerun the script after any change to the table; it reads the column names and their placement from the table.

This document covers the final descriptor table only: `data/processed/node_descriptors/full_neuronal_split_descriptors_brain_expression.parquet` (graph `data/processed/graph_full_neuronal_split`, the full graph with the neuronal variant and with genes and proteins as separate nodes), used by the full graph with genes and proteins split (docs/gene_protein_split.md). It holds every block: protein components on the protein nodes, brain expression by GTEx tissue, Human Protein Atlas region and cell class on the gene and reaction nodes, metabolite properties and reaction EC classes. 146 columns; SHA-256 `a00eab5cc8e68a6a`.

Every node gets the same descriptor columns. Each node type fills its own block and is 0 in the others, so the encoder's input layer acts as one linear map per node type and nothing is learned per node (mechanistic_pathway_learning/graph/node_descriptors.py). A column is listed under a node type below when at least one node of that type has a non-zero value in it.

## Columns per node type

### gene (31 columns)

- `gene_brain_gtex_brain_max`: largest GTEx v10 median TPM over the 13 brain tissues, log1p, standardised
- `gene_brain_gtex_other_max`: largest GTEx v10 median TPM over every other tissue, log1p, standardised
- `gene_brain_region_amygdala`: Human Protein Atlas consensus nTPM in the amygdala, log1p, standardised
- `gene_brain_region_basal_ganglia`: Human Protein Atlas consensus nTPM in the basal ganglia, log1p, standardised
- `gene_brain_region_cerebellum`: Human Protein Atlas consensus nTPM in the cerebellum, log1p, standardised
- `gene_brain_region_cerebral_cortex`: Human Protein Atlas consensus nTPM in the cerebral cortex, log1p, standardised
- `gene_brain_region_hippocampal_formation`: Human Protein Atlas consensus nTPM in the hippocampal formation, log1p, standardised
- `gene_brain_region_hypothalamus`: Human Protein Atlas consensus nTPM in the hypothalamus, log1p, standardised
- `gene_brain_region_medulla_oblongata`: Human Protein Atlas consensus nTPM in the medulla oblongata, log1p, standardised
- `gene_brain_region_midbrain`: Human Protein Atlas consensus nTPM in the midbrain, log1p, standardised
- `gene_brain_region_pons`: Human Protein Atlas consensus nTPM in the pons, log1p, standardised
- `gene_brain_region_spinal_cord`: Human Protein Atlas consensus nTPM in the spinal cord, log1p, standardised
- `gene_brain_region_thalamus`: Human Protein Atlas consensus nTPM in the thalamus, log1p, standardised
- `gene_brain_class_astrocyte`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class astrocyte, log1p, standardised
- `gene_brain_class_cholinergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class cholinergic neuron, log1p, standardised
- `gene_brain_class_cortical_interneuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class cortical interneuron, log1p, standardised
- `gene_brain_class_dopaminergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class dopaminergic neuron, log1p, standardised
- `gene_brain_class_ependymal_choroid`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class ependymal choroid, log1p, standardised
- `gene_brain_class_excitatory_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class excitatory neuron, log1p, standardised
- `gene_brain_class_histaminergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class histaminergic neuron, log1p, standardised
- `gene_brain_class_immune`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class immune, log1p, standardised
- `gene_brain_class_medium_spiny_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class medium spiny neuron, log1p, standardised
- `gene_brain_class_neurosecretory_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class neurosecretory neuron, log1p, standardised
- `gene_brain_class_noradrenergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class noradrenergic neuron, log1p, standardised
- `gene_brain_class_oligodendrocyte_lineage`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class oligodendrocyte lineage, log1p, standardised
- `gene_brain_class_orexinergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class orexinergic neuron, log1p, standardised
- `gene_brain_class_other_inhibitory_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class other inhibitory neuron; it holds, diluted in HPA's "tfap2b+ inhibitory" type, the 31 Purkinje nuclei of cluster 314 that HPA's Purkinje type does not (decision 9.155 (13)), log1p, standardised
- `gene_brain_class_other_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class other neuron, log1p, standardised
- `gene_brain_class_purkinje_neuron`: the plain mean of HPA's 11 Purkinje nuclei and the other 31 nuclei of cluster 314 of Siletti et al. 2023 (the second put on the HPA nCPM scale by HPA's own normalisation, decision 9.155 (15)), log1p, standardised
- `gene_brain_class_vascular`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class vascular, log1p, standardised
- `gene_brain_has_expression`: 1 when the Human Protein Atlas region table holds the gene, under its own Ensembl id or its symbol's (for a reaction: a gene in its rule)

### membrane_potential (0 columns)

No descriptor column; all 0.

### metabolite (10 columns)

- `metabolite_log_molecular_weight`: log molecular weight (RDKit MolWt), standardised
- `metabolite_logp`: Crippen logP, standardised
- `metabolite_net_charge`: net charge in Human-GEM (SBML fbc:charge, near pH 7.3), standardised; known for every metabolite
- `metabolite_log_polar_surface_area`: log(1 + topological polar surface area), standardised
- `metabolite_log_hydrogen_bond_donors`: log(1 + hydrogen-bond donors), standardised
- `metabolite_log_hydrogen_bond_acceptors`: log(1 + hydrogen-bond acceptors), standardised
- `metabolite_log_rotatable_bonds`: log(1 + rotatable bonds), standardised
- `metabolite_log_rings`: log(1 + rings), standardised
- `metabolite_has_structure`: 1 when a complete SMILES gave the properties above; 0 leaves them at the mean
- `metabolite_partial_structure`: 1 when the SMILES has R-group atoms (*), e.g. the acyl chain of an acyl-CoA

### protein (65 columns)

- `protein_rrr_1`: component 1 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_2`: component 2 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_3`: component 3 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_4`: component 4 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_5`: component 5 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_6`: component 6 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_7`: component 7 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_8`: component 8 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_9`: component 9 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_10`: component 10 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_11`: component 11 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_12`: component 12 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_13`: component 13 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_14`: component 14 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_15`: component 15 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_16`: component 16 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_17`: component 17 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_18`: component 18 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_19`: component 19 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_20`: component 20 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_21`: component 21 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_22`: component 22 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_23`: component 23 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_24`: component 24 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_25`: component 25 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_26`: component 26 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_27`: component 27 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_28`: component 28 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_29`: component 29 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_30`: component 30 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_31`: component 31 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_32`: component 32 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_33`: component 33 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_34`: component 34 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_35`: component 35 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_36`: component 36 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_37`: component 37 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_38`: component 38 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_39`: component 39 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_40`: component 40 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_41`: component 41 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_42`: component 42 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_43`: component 43 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_44`: component 44 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_45`: component 45 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_46`: component 46 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_47`: component 47 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_48`: component 48 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_49`: component 49 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_50`: component 50 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_51`: component 51 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_52`: component 52 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_53`: component 53 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_54`: component 54 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_55`: component 55 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_56`: component 56 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_57`: component 57 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_58`: component 58 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_59`: component 59 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_60`: component 60 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_61`: component 61 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_62`: component 62 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_63`: component 63 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_64`: component 64 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_has_protein_descriptors`: 1 when the node's protein has an ESM-2 embedding; 0 leaves the components at 0

### protein_entity (65 columns)

- `protein_rrr_1`: component 1 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_2`: component 2 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_3`: component 3 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_4`: component 4 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_5`: component 5 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_6`: component 6 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_7`: component 7 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_8`: component 8 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_9`: component 9 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_10`: component 10 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_11`: component 11 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_12`: component 12 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_13`: component 13 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_14`: component 14 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_15`: component 15 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_16`: component 16 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_17`: component 17 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_18`: component 18 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_19`: component 19 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_20`: component 20 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_21`: component 21 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_22`: component 22 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_23`: component 23 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_24`: component 24 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_25`: component 25 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_26`: component 26 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_27`: component 27 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_28`: component 28 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_29`: component 29 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_30`: component 30 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_31`: component 31 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_32`: component 32 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_33`: component 33 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_34`: component 34 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_35`: component 35 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_36`: component 36 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_37`: component 37 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_38`: component 38 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_39`: component 39 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_40`: component 40 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_41`: component 41 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_42`: component 42 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_43`: component 43 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_44`: component 44 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_45`: component 45 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_46`: component 46 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_47`: component 47 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_48`: component 48 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_49`: component 49 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_50`: component 50 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_51`: component 51 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_52`: component 52 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_53`: component 53 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_54`: component 54 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_55`: component 55 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_56`: component 56 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_57`: component 57 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_58`: component 58 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_59`: component 59 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_60`: component 60 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_61`: component 61 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_62`: component 62 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_63`: component 63 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_rrr_64`: component 64 of the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations; standardised
- `protein_has_complex_descriptors`: 1 on a Reactome protein entity whose own annotation vector fills the components above, which is a different quantity from a sequence's prediction and is flagged apart from it (docs/generated/complex_descriptors.md); 0 elsewhere

### reaction (39 columns)

- `reaction_ec_class_1`: 1 when an annotated EC number of the reaction starts with 1 (oxidoreductases)
- `reaction_ec_class_2`: 1 when an annotated EC number of the reaction starts with 2 (transferases)
- `reaction_ec_class_3`: 1 when an annotated EC number of the reaction starts with 3 (hydrolases)
- `reaction_ec_class_4`: 1 when an annotated EC number of the reaction starts with 4 (lyases)
- `reaction_ec_class_5`: 1 when an annotated EC number of the reaction starts with 5 (isomerases)
- `reaction_ec_class_6`: 1 when an annotated EC number of the reaction starts with 6 (ligases)
- `reaction_ec_class_7`: 1 when an annotated EC number of the reaction starts with 7 (translocases)
- `reaction_has_ec`: 1 when the reaction has an annotated EC number
- `reaction_brain_gtex_brain_max`: largest GTEx v10 median TPM over the 13 brain tissues, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_gtex_other_max`: largest GTEx v10 median TPM over every other tissue, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_amygdala`: Human Protein Atlas consensus nTPM in the amygdala, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_basal_ganglia`: Human Protein Atlas consensus nTPM in the basal ganglia, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_cerebellum`: Human Protein Atlas consensus nTPM in the cerebellum, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_cerebral_cortex`: Human Protein Atlas consensus nTPM in the cerebral cortex, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_hippocampal_formation`: Human Protein Atlas consensus nTPM in the hippocampal formation, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_hypothalamus`: Human Protein Atlas consensus nTPM in the hypothalamus, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_medulla_oblongata`: Human Protein Atlas consensus nTPM in the medulla oblongata, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_midbrain`: Human Protein Atlas consensus nTPM in the midbrain, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_pons`: Human Protein Atlas consensus nTPM in the pons, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_spinal_cord`: Human Protein Atlas consensus nTPM in the spinal cord, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_region_thalamus`: Human Protein Atlas consensus nTPM in the thalamus, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_astrocyte`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class astrocyte, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_cholinergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class cholinergic neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_cortical_interneuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class cortical interneuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_dopaminergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class dopaminergic neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_ependymal_choroid`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class ependymal choroid, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_excitatory_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class excitatory neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_histaminergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class histaminergic neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_immune`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class immune, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_medium_spiny_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class medium spiny neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_neurosecretory_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class neurosecretory neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_noradrenergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class noradrenergic neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_oligodendrocyte_lineage`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class oligodendrocyte lineage, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_orexinergic_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class orexinergic neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_other_inhibitory_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class other inhibitory neuron; it holds, diluted in HPA's "tfap2b+ inhibitory" type, the 31 Purkinje nuclei of cluster 314 that HPA's Purkinje type does not (decision 9.155 (13)), log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_other_neuron`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class other neuron, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_purkinje_neuron`: the plain mean of HPA's 11 Purkinje nuclei and the other 31 nuclei of cluster 314 of Siletti et al. 2023 (the second put on the HPA nCPM scale by HPA's own normalisation, decision 9.155 (15)), log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_class_vascular`: Human Protein Atlas single-nucleus nCPM, largest over the cluster types of the class vascular, log1p, standardised; from the gene rule (minimum over and, maximum over or)
- `reaction_brain_has_expression`: 1 when the Human Protein Atlas region table holds the gene, under its own Ensembl id or its symbol's (for a reaction: a gene in its rule); from the gene rule (minimum over and, maximum over or)

## Protein components

`protein_rrr_1` to `protein_rrr_64` are the reduced-rank regression of ESM-2 (esm2_t12_35M_UR50D) embeddings onto EC, GO function, GO component, UniProt location and Pfam annotations (mechanistic_pathway_learning/graph/protein_descriptors.py, docs/generated/protein_descriptor_report.md), averaged over a gene's reviewed entries and standardised. They are not named in this version: `data/processed/node_descriptors/protein_rrr_component_names.json`, which experiments/name_protein_descriptor_components.py writes from the Pfam and ExPASy name files, was not on the machine that generated it, and the names of an earlier version belong to an earlier fit of the components.

## Structural features before the descriptors

The encoders read the descriptors after the structural features of ExperimentData.structural_node_features() (experiments/run_main_model.py, node_feature_matrix). The code builds these by position, without names; the names below are given here for reading, in order:

1. `type_gene`
2. `type_membrane_potential`
3. `type_metabolite`
4. `type_protein`
5. `type_protein_entity`
6. `type_reaction`
7. `compartment_c`
8. `compartment_e`
9. `compartment_g`
10. `compartment_i`
11. `compartment_l`
12. `compartment_m`
13. `compartment_n`
14. `compartment_r`
15. `compartment_v`
16. `compartment_x`
17. `log1p_degree`
18. `is_currency`
19. `is_transport`
20. `is_reversible`
21. `log1p_gtex_brain_median_tpm_max`
22. `brain_expressed`

## Blocks

experiments/run_main_model.py --drop-descriptor-blocks leaves out whole blocks, by column prefix (DESCRIPTOR_BLOCK_PREFIXES in node_descriptors.py):

- `metabolite`: 10 columns
- `reaction_ec`: 8 columns
- `reaction_brain`: 31 columns
- `protein`: 66 columns
- `gene_brain`: 31 columns
- `complex`: 0 columns

## Placement

Cells give how many of a block's columns are non-zero on at least one node of the type (blank: none).

| node type | nodes | metabolite | reaction_ec | reaction_brain | protein | gene_brain |
|---|---|---|---|---|---|---|
| gene | 12819 |  |  |  |  | all |
| membrane_potential | 1 |  |  |  |  |  |
| metabolite | 8490 | all |  |  |  |  |
| protein | 12718 |  |  |  | 65 of 66 |  |
| protein_entity | 1678 |  |  |  | 65 of 66 |  |
| reaction | 13686 |  | all | all |  |  |

## Changes

| version | date | change |
|---|---|---|
| 1 | 2026-10-08 | First version: the 137 descriptor columns of the brain-expression tables and the 83 of the graph directories' own tables. |
| 2 | 2026-10-08 | Only the final table (full neuronal graph with brain expression, used by the confirmatory configurations); a name for each of the 64 protein components from the annotations it correlates with most. |
| 3 | 2026-10-08 | The final table is the split one (the user's decision): the full neuronal graph with genes and proteins as separate nodes, so the protein components sit on the protein nodes. |
| 4 | 2026-10-09 | The Reactome protein entities carry their own annotation vectors in the same protein block, with a flag of their own (the user's decisions of 9 October 2026: "I like the separate annotation vector much better for the complexes" and "I'm ok with regenerating the pre-registered input"): 138 columns, 1,527 of the 1,681 protein entity nodes filled. |
| 5 | 2026-12-14 | The v5 table (amendment item 43): 146 columns. The brain blocks take the Human Protein Atlas release 26 (11 regions) and the 17 cell classes of decision 9.155, and a gene node reads each source table by its own Ensembl id when the table holds it, else by its symbol's (brain_expression_descriptors.gene_node_ensembl_ids), with alias rows for the Human-GEM rules. Versions 1 to 4 were not regenerated for the class and region changes of 23 November to 13 December 2026, so version 4 described 10 classes, the atlas dopaminergic class and 13 regions after the table had changed. |
