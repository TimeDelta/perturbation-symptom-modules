"""Independent check of F6: what the placebo comparison's entry key holds, using the module's own functions."""
import csv
import gzip
from collections import defaultdict
from pathlib import Path
from mechanistic_pathway_learning.evidence.load_drug_label_events import load_sider_frequency_rows, read_preferred_term_to_target_symptom
from mechanistic_pathway_learning.evidence.placebo_arm_comparison import compare_drug_arm_with_placebo_arm, pairs_never_above_placebo, states_a_number

sider_directory = Path("data/raw/sider_4.1")
preferred_term_to_symptom = read_preferred_term_to_target_symptom(Path("docs/symptom_crosswalk.csv"))
frequency_rows_by_pair = load_sider_frequency_rows(sider_directory)
# citalopram's anxiety rows (flat id CID100002771)
citalopram_anxiety = frequency_rows_by_pair.get(("CID100002771", "anxiety"), [])
print("citalopram anxiety rows:", [(row.label_cui, row.placebo_flag or "drug", row.frequency_text) for row in citalopram_anxiety])
stereo_ids = set()
with gzip.open(sider_directory / "meddra_freq.tsv.gz", "rt", encoding="utf-8") as handle:
    for row in csv.reader(handle, delimiter="\t"):
        if row[0] == "CID100002771" and row[7] == "PT" and row[9].lower() == "anxiety":
            stereo_ids.add((row[1], row[3] or "drug", row[4]))
print("citalopram anxiety rows by stereo id:", sorted(stereo_ids))
comparisons = compare_drug_arm_with_placebo_arm(frequency_rows_by_pair, preferred_term_to_symptom)
print("citalopram anxiety comparison:", comparisons.get(("CID100002771", "anxiety")))
# one PT under two label concepts for one drug: entries split
split_examples = []
for (flat_id, preferred_term), rows in frequency_rows_by_pair.items():
    if preferred_term not in preferred_term_to_symptom:
        continue
    concepts = {row.label_cui for row in rows if states_a_number(row)}
    if len(concepts) > 1:
        split_examples.append((flat_id, preferred_term, sorted(concepts)))
print("(drug, crosswalked PT) with numeric rows under more than one label concept:", len(split_examples), split_examples[:3])
print("never-above-placebo pairs as keyed now:", len(pairs_never_above_placebo(comparisons)))
