"""Recheck of F6 for the fix pass: what the placebo comparison's entry key holds, on the pinned SIDER 4.1 file of the
main checkout (read only), with the worktree's own functions."""
import csv
import gzip
from collections import defaultdict
from pathlib import Path

from mechanistic_pathway_learning.evidence.load_drug_label_events import load_sider_frequency_rows, read_preferred_term_to_target_symptom
from mechanistic_pathway_learning.evidence.placebo_arm_comparison import compare_drug_arm_with_placebo_arm, pairs_never_above_placebo

sider_directory = Path("/home/user/perturbation-symptom-modules/data/raw/sider_4.1")
preferred_term_to_symptom = read_preferred_term_to_target_symptom(Path("docs/symptom_crosswalk.csv"))

drugs_by_label_concept: dict[str, set[str]] = defaultdict(set)
stereo_ids_by_flat_label_concept_and_term: dict[tuple[str, str, str], set[str]] = defaultdict(set)
preferred_term_rows = equal_to_own_concept = 0
with gzip.open(sider_directory / "meddra_freq.tsv.gz", "rt", encoding="utf-8") as handle:
    for row in csv.reader(handle, delimiter="\t"):
        drugs_by_label_concept[row[2]].add(row[0])
        if row[7] == "PT":
            preferred_term_rows += 1
            equal_to_own_concept += row[2] == row[8]
            stereo_ids_by_flat_label_concept_and_term[(row[0], row[2], row[9].lower())].add(row[1])
print("label concepts:", len(drugs_by_label_concept), "carried by more than one drug:",
      sum(1 for drugs in drugs_by_label_concept.values() if len(drugs) > 1))
print("PT rows:", preferred_term_rows, "whose label concept equals the PT's own concept:", equal_to_own_concept)
print("(flat id, label concept, PT) entries holding rows of more than one stereo id:",
      sum(1 for stereo_ids in stereo_ids_by_flat_label_concept_and_term.values() if len(stereo_ids) > 1))
print("citalopram anxiety stereo ids:", sorted(stereo_ids_by_flat_label_concept_and_term.get(("CID100002771", "C0003467", "anxiety"), set())))
frequency_rows_by_pair = load_sider_frequency_rows(sider_directory)
comparisons = compare_drug_arm_with_placebo_arm(frequency_rows_by_pair, preferred_term_to_symptom)
print("citalopram anxiety comparison:", comparisons.get(("CID100002771", "anxiety")))
print("never-above-placebo pairs:", len(pairs_never_above_placebo(comparisons)))
