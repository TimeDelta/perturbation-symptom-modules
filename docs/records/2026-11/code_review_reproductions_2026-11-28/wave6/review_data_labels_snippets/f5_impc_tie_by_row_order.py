"""fine_impc_rows settles a tie of MP-name stem overlaps by row order: parkinsonism's proxy (tremors; abnormal gait)
overlaps resting_tremor and pill_rolling_tremor by one stem each and goes to resting_tremor, the first. assign_term,
the MedDRA rule of the same module, sends a tie to the namesake (parkinsonism). Swapping the two roots' order swaps
the answer."""
from mechanistic_pathway_learning.evidence.symptom_constructs import (COARSE_CROSSWALK_PATH, EXTRA_ROOTS_PATH, IMPC_COARSE_PATH, TERM_OVERRIDES_PATH,
                                                                      fine_impc_rows, read_extra_roots, read_rows, read_term_overrides, split_cell, with_extra_roots)
coarse = with_extra_roots(read_rows(COARSE_CROSSWALK_PATH), read_extra_roots(EXTRA_ROOTS_PATH))
impc = [row for row in read_rows(IMPC_COARSE_PATH) if row["target_symptom"] == "parkinsonism"]
overrides = read_term_overrides(TERM_OVERRIDES_PATH)
chosen = [row["target_symptom"] for row in fine_impc_rows(impc, coarse, [], overrides) if row["mp_term_ids"]]
print("as committed:", chosen)
swapped = []
for row in coarse:
    row = dict(row)
    if row["target_symptom"] == "parkinsonism":
        ids, names = split_cell(row["hpo_ids"]), split_cell(row["hpo_names"])
        order = sorted(range(len(ids)), key=lambda index: 0 if "pill" in names[index].lower() else 1)
        row["hpo_ids"], row["hpo_names"] = ";".join(ids[i] for i in order), ";".join(names[i] for i in order)
    swapped.append(row)
print("pill-rolling root listed first:", [row["target_symptom"] for row in fine_impc_rows(impc, swapped, [], overrides) if row["mp_term_ids"]])
