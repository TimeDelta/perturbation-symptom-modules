"""A curated target with no ChEMBL id is named CURATED:<gene> (curated_drug_wiring.CURATED_TARGET_PREFIX), so the
assembler's group id, which keeps the part of each "<target id>:<action>" before the first colon, reads "CURATED" for
every such target: solriamfetol (SLC6A3, SLC6A2) and flupentixol (DRD1, DRD2) get one leakage group though they share
no target, and periciazine and pizotifen another."""
from pathlib import Path
from mechanistic_pathway_learning.evidence.assemble_evidence_table import drug_target_description
from mechanistic_pathway_learning.evidence.curated_drug_wiring import read_curated_mechanism_targets_from

targets = read_curated_mechanism_targets_from([Path("configs/curated_drug_targets.csv"), Path("configs/psychiatric_drug_additions_v4_draft.csv")])
for perturbation_id in ("RXCUI:2121751", "RXCUI:4495", "CID100012453", "RXCUI:19832", "CID100004747", "CID100027400", "CID100004184"):
    description = drug_target_description(targets[perturbation_id])
    group_id = "|".join(part.split(":")[0] for part in description.split(";") if part)  # assemble_evidence_table.py line 399
    print(perturbation_id, "| targets:", description[:90], "| group_id:", group_id)
