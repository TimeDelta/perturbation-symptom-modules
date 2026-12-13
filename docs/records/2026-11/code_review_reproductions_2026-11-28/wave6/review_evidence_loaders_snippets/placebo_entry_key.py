"""What the placebo comparison's "label" key is: label_cui in meddra_freq is the UMLS concept of the term as found on
the label, shared by many drugs; an entry therefore pools every label of the flat id (here measured by stereo id)."""
import csv, gzip
from collections import defaultdict
from pathlib import Path
from mechanistic_pathway_learning.evidence.load_drug_label_events import load_sider_frequency_rows, read_preferred_term_to_target_symptom
from mechanistic_pathway_learning.evidence.placebo_arm_comparison import compare_drug_arm_with_placebo_arm, pairs_never_above_placebo, states_a_number

sider = Path("data/raw/sider_4.1")
drugs_by_label_cui = defaultdict(set)
stereo_ids_by_entry = defaultdict(set)
pt_to_symptom = read_preferred_term_to_target_symptom(Path("docs/symptom_crosswalk.csv"))
with gzip.open(sider / "meddra_freq.tsv.gz", "rt", encoding="utf-8") as handle:
    for row in csv.reader(handle, delimiter="\t"):
        drugs_by_label_cui[row[2]].add(row[0])
        if row[7] == "PT" and row[9].lower() in pt_to_symptom and any(c.isdigit() for c in row[4]):
            stereo_ids_by_entry[(row[0], pt_to_symptom[row[9].lower()], row[2], row[9].lower())].add((row[1], row[3]))
shared = sum(1 for drugs in drugs_by_label_cui.values() if len(drugs) > 1)
print(f"label_cui values: {len(drugs_by_label_cui)}; carried by more than one drug: {shared}")
both_arms = {key: ids for key, ids in stereo_ids_by_entry.items() if {arm for _, arm in ids} >= {"", "placebo"}}
pooled = {key for key, ids in both_arms.items() if len({stereo for stereo, _ in ids}) > 1}
print(f"entries with both numeric arms: {len(both_arms)}; of them pooling rows of more than one STITCH stereo id: {len(pooled)}")
rows = load_sider_frequency_rows(sider)
by_flat = compare_drug_arm_with_placebo_arm(rows, pt_to_symptom)
# the same comparison with the stereo id added to the entry key
frequency_rows_by_stereo = defaultdict(list)
with gzip.open(sider / "meddra_freq.tsv.gz", "rt", encoding="utf-8") as handle:
    stereo_of_row = [row[1] for row in csv.reader(handle, delimiter="\t") if row[7] == "PT" and _ok(row) ] if False else None
print("never-above-placebo pairs as keyed now:", len(pairs_never_above_placebo(by_flat)))
