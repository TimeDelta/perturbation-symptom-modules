"""Count, per entry receptor class, the admitted compounds whose SIDER 4.1 label carries a term that names a time
course (withdrawal, rebound, tolerance, dependence, tardive), for the receptor-plasticity design pass of 5 December
2026 (decision 9.118, exploration item 12).

A reading of the raw label source and of one configuration file, not of any graph or evidence table: no built graph
and no `data/processed` directory existed on the container when it was run. "Admitted" is the set of rows of
`configs/centrally_acting_drugs.csv` whose `verdict` is `admitted`, and a compound's entry receptors are that file's
`mechanism_targets`; both stand in for the study compounds and the entry table of the built graph, which were not
available, so these are not kept-pair counts and carry no sign of action. The term groups are the pass's own and are
printed with the output. It extends the count of the item 11 pass
(`chronic_exposure_design_2026-12-05_sider_time_typed_terms.py`), which is not split by receptor.

Usage, from the repository root:
  python docs/records/2026-12/receptor_plasticity_design_2026-12-05_sider_terms_by_entry_receptor.py \
      --sider-side-effects /path/to/data/raw/sider_4.1/meddra_all_se.tsv.gz \
      --centrally-acting-drugs configs/centrally_acting_drugs.csv
"""
from __future__ import annotations

import argparse
import collections
import csv
import gzip
import re

TERM_GROUPS = {
    "withdrawal or rebound": re.compile(r"withdrawal syndrome|withdrawal convulsions|withdrawal hypertension|rebound", re.IGNORECASE),
    "tardive dyskinesia": re.compile(r"^tardive dyskinesia$", re.IGNORECASE),
    "tolerance": re.compile(r"^drug tolerance|tachyphyla", re.IGNORECASE),
    "dependence": re.compile(r"dependence", re.IGNORECASE),
}
NEONATAL = re.compile(r"neonatal", re.IGNORECASE)
RECEPTOR_CLASSES = {
    "DRD2": re.compile(r"^DRD2$"),
    "HTR2A": re.compile(r"^HTR2A$"),
    "GABA_A subunit (GABR*)": re.compile(r"^GABR"),
    "ADRB1 or ADRB2": re.compile(r"^ADRB[12]$"),
    "OPRM1": re.compile(r"^OPRM1$"),
    "SLC6A4": re.compile(r"^SLC6A4$"),
    "ADRA2A-C": re.compile(r"^ADRA2"),
    "HTR1A": re.compile(r"^HTR1A$"),
    "ADORA1 or ADORA2A": re.compile(r"^ADORA(1|2A)$"),
    "CHRNA4 or CHRNB2": re.compile(r"^CHRN(A4|B2)$"),
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sider-side-effects", required=True)
    parser.add_argument("--centrally-acting-drugs", required=True)
    arguments = parser.parse_args()

    compounds_by_class: dict[str, set[str]] = collections.defaultdict(set)
    name_of: dict[str, str] = {}
    with open(arguments.centrally_acting_drugs, newline="") as handle:
        for row in csv.DictReader(handle):
            if row["verdict"] != "admitted":
                continue
            name_of[row["perturbation_id"]] = row["drug"]
            for target in row["mechanism_targets"].split(";"):
                gene = target.replace("GENE:", "")
                for receptor_class, pattern in RECEPTOR_CLASSES.items():
                    if pattern.search(gene):
                        compounds_by_class[receptor_class].add(row["perturbation_id"])
    print(f"admitted compounds: {len(name_of)}")
    for group, pattern in TERM_GROUPS.items():
        print(f"term group '{group}': {pattern.pattern}")
    print(f"terms matching '{NEONATAL.pattern}' are left out (the exposed person is not the one with the symptom)")

    in_sider: set[str] = set()
    groups_of: dict[str, set[str]] = collections.defaultdict(set)
    terms_seen: dict[str, set[str]] = collections.defaultdict(set)
    with gzip.open(arguments.sider_side_effects, "rt") as handle:
        for line in handle:
            flat_id, _stereo_id, _label_concept, term_type, _concept, name = line.rstrip("\n").split("\t")
            if flat_id not in name_of:
                continue
            in_sider.add(flat_id)
            if term_type != "PT" or NEONATAL.search(name):
                continue
            for group, pattern in TERM_GROUPS.items():
                if pattern.search(name):
                    groups_of[flat_id].add(group)
                    terms_seen[group].add(name)
    print(f"admitted compounds with any SIDER side effect: {len(in_sider)}")
    for group in TERM_GROUPS:
        print(f"terms counted under '{group}': {sorted(terms_seen[group])}")
    header = ["entry receptor class", "admitted", "in SIDER"] + list(TERM_GROUPS)
    print("\t".join(header))
    for receptor_class in RECEPTOR_CLASSES:
        members = compounds_by_class[receptor_class]
        labelled = members & in_sider
        cells = [receptor_class, str(len(members)), str(len(labelled))]
        for group in TERM_GROUPS:
            cells.append(str(sum(1 for compound in labelled if group in groups_of[compound])))
        print("\t".join(cells))
    for receptor_class in ("ADRB1 or ADRB2", "GABA_A subunit (GABR*)", "OPRM1", "ADRA2A-C"):
        carriers = sorted(name_of[c] for c in compounds_by_class[receptor_class] & in_sider if "withdrawal or rebound" in groups_of[c])
        print(f"{receptor_class}, compounds with a withdrawal or rebound term: {carriers}")


if __name__ == "__main__":
    main()
