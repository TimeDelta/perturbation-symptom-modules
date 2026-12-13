"""Recount the F6 docstring's numbers on the pinned meddra_freq.tsv.gz (read only)."""
import gzip, sys
from collections import defaultdict
drugs_of_label_concept = defaultdict(set)
pt_rows = pt_rows_equal = 0
citalopram = []
with gzip.open(sys.argv[1], "rt") as handle:
    for line in handle:
        row = line.rstrip("\n").split("\t")
        drugs_of_label_concept[row[2]].add(row[0])
        if row[7] == "PT":
            pt_rows += 1
            pt_rows_equal += row[2] == row[8]
        if row[0] == "CID100002771" and row[9].lower() == "anxiety":
            citalopram.append((row[1], row[2], row[3], row[4]))
print("label concepts", len(drugs_of_label_concept), "carried by >1 drug", sum(len(v) > 1 for v in drugs_of_label_concept.values()))
print("PT rows", pt_rows, "label concept == PT concept", pt_rows_equal)
print("citalopram anxiety rows", citalopram)
