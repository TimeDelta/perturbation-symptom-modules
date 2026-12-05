"""Count the SIDER 4.1 side-effect preferred terms whose name states a time course (withdrawal, rebound, tolerance,
dependence, tardive), for the chronic-exposure design pass of 5 December 2026 (decision 9.118, exploration item 11).

A reading of the raw label source, not of any graph or evidence table: no built graph and no `data/processed`
directory existed on the container when it was run. Compounds are counted by SIDER's flat STITCH id. "Admitted" is
the set of rows of `configs/centrally_acting_drugs.csv` whose `verdict` is `admitted`, which stands in for the study
compounds because the evidence table that defines them was not available; it is not the kept-pair count of any label
selection. The name pattern is the pass's own and is printed with the output.

Usage, from the repository root:
  python docs/records/2026-12/chronic_exposure_design_2026-12-05_sider_time_typed_terms.py \
      --sider-side-effects /path/to/data/raw/sider_4.1/meddra_all_se.tsv.gz \
      --centrally-acting-drugs configs/centrally_acting_drugs.csv
"""
from __future__ import annotations

import argparse
import collections
import csv
import gzip
import re

TIME_TYPED_NAME = re.compile(r"withdraw|rebound|discontinuation|tolerance|dependence|tachyphyla|tardive", re.IGNORECASE)
NOT_A_TIME_COURSE = re.compile(r"glucose tolerance|intolerance|lactose|exercise tolerance|food|contact lens|orthostatic|heat|cold", re.IGNORECASE)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sider-side-effects", required=True)
    parser.add_argument("--centrally-acting-drugs", required=True)
    arguments = parser.parse_args()

    with open(arguments.centrally_acting_drugs, newline="") as handle:
        rows = list(csv.DictReader(handle))
    admitted = {row["perturbation_id"] for row in rows if row["verdict"] == "admitted"}
    print(f"rows of {arguments.centrally_acting_drugs}: {len(rows)}; verdict admitted: {len(admitted)}")
    print(f"name pattern: {TIME_TYPED_NAME.pattern}")
    print(f"excluded by: {NOT_A_TIME_COURSE.pattern}")

    compounds_by_term: dict[str, set[str]] = collections.defaultdict(set)
    admitted_by_term: dict[str, set[str]] = collections.defaultdict(set)
    all_compounds: set[str] = set()
    with gzip.open(arguments.sider_side_effects, "rt") as handle:
        for line in handle:
            flat_id, _stereo_id, _label_concept, term_type, _concept, name = line.rstrip("\n").split("\t")
            all_compounds.add(flat_id)
            if term_type != "PT" or not TIME_TYPED_NAME.search(name) or NOT_A_TIME_COURSE.search(name):
                continue
            compounds_by_term[name].add(flat_id)
            if flat_id in admitted:
                admitted_by_term[name].add(flat_id)
    print(f"SIDER compounds with any side effect: {len(all_compounds)}; of the admitted set: {len(all_compounds & admitted)}")
    print("preferred term\tSIDER compounds\tadmitted compounds")
    for name in sorted(compounds_by_term, key=lambda term: (-len(admitted_by_term[term]), -len(compounds_by_term[term]), term)):
        print(f"{name}\t{len(compounds_by_term[name])}\t{len(admitted_by_term[name])}")
    any_admitted = set().union(*admitted_by_term.values()) if admitted_by_term else set()
    print(f"admitted compounds with at least one such term: {len(any_admitted)}")


if __name__ == "__main__":
    main()
