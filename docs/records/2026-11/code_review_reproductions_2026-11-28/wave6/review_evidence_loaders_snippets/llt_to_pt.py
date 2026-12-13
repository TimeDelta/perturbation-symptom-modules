"""Compare read_lowest_level_to_preferred_term with the LLT->PT link SIDER states through the shared label CUI."""
import csv, gzip
from collections import defaultdict
from pathlib import Path
from mechanistic_pathway_learning.evidence.clinical_trial_adverse_events import read_lowest_level_to_preferred_term, symptom_of_term
from mechanistic_pathway_learning.evidence.load_drug_label_events import read_preferred_term_to_target_symptom

sider = Path("data/raw/sider_4.1")
code_map = read_lowest_level_to_preferred_term(sider)
pt_to_symptom = read_preferred_term_to_target_symptom(Path("docs/symptom_crosswalk.csv"))
# the link SIDER states: within one (drug, label cui), the LLT row and the PT row(s)
rows_by_label = defaultdict(lambda: {"LLT": set(), "PT": set()})
with gzip.open(sider / "meddra_all_se.tsv.gz", "rt", encoding="utf-8") as f:
    for row in csv.reader(f, delimiter="\t"):
        if row[3] in ("LLT", "PT"):
            rows_by_label[(row[0], row[2])][row[3]].add(row[5].strip().lower())
label_link = defaultdict(set)
for group in rows_by_label.values():
    for llt in group["LLT"]:
        label_link[llt] |= group["PT"]
non_identity_code = {llt: pt for llt, pt in code_map.items() if llt != pt}
print("LLT names in file:", len(label_link))
print("code map entries:", len(code_map), "of which LLT != PT name:", len(non_identity_code))
llts_with_other_pt = {llt for llt, pts in label_link.items() if pts - {llt}}
print("LLT names whose label-CUI group carries a PT of another name:", len(llts_with_other_pt))
# LLTs whose label-linked PT is in the crosswalk but whose own name is not, and the code does not map
missed = sorted(llt for llt, pts in label_link.items() if llt not in pt_to_symptom and any(pt in pt_to_symptom for pt in pts)
                and symptom_of_term(llt, pt_to_symptom, code_map) is None)
print("LLT names that reach a target symptom through their label's PT but not through the code:", len(missed))
for llt in missed[:25]:
    print("  ", llt, "->", sorted(pt for pt in label_link[llt] if pt in pt_to_symptom), "->", sorted({pt_to_symptom[pt] for pt in label_link[llt] if pt in pt_to_symptom}))
print("examples of code map non-identity:", list(non_identity_code.items())[:10])
