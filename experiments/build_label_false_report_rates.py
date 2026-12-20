"""The per-pair false-report rate b of the label-derived positives (amendment item 47, decision 9.90 (c)).

The owner, 20 December 2026, on correction 1 of the label-data plan: "Correction 1, the weighting", and on the
fallback: "Yes, per symptom". Until then the registered likelihood read every label row as a real link that someone
reported (b = 0), so a drug whose label row sits at placebo cost the same as one whose row does not, and the leak, one
number per symptom, was the only thing standing against a reported non-effect.

What this writes. One row per label-derived `induces` pair that a placebo-controlled comparison covers, with

    rate = 1 - P(excess), the median over that pair's comparisons,

where P(excess) is the comparison table's own posterior probability that the drug rate is above the placebo rate
(`statistic_probability_of_excess`). A pair the comparisons do not cover gets no row: the likelihood fills it with its
symptom's fallback, computed on the fit rows alone (models/positive_unlabelled_likelihood.false_report_rate_matrix), so
no held-out pair's trial data reaches the objective through the fallback.

Why the probability of excess and not the excess fraction. The plan measured the excess fraction
(drug rate - placebo rate) / drug rate, and one minus it gives almost the same mean, 0.425 against 0.420 on v0.5, but
its per-row values are degenerate: of the 855 pairs it covers, 155 sit at exactly 1, where the row costs nothing and
carries no gradient, and 295 at exactly 0. The probability of excess already carries the sample size, so a pair resting
on a small or weak trial sits near 0.5 rather than at an extreme. The two agree only moderately on v0.5 (correlation
0.485, mean absolute difference 0.306), so this is a choice and not a formality.

Run it against a release, not against a working tree, so the rates carry the manifest they were measured on:

    PYTHONPATH=. python experiments/build_label_false_report_rates.py --release data/releases/v0.5
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path
from statistics import fmean, median

LABEL_SOURCES = ("SIDER", "OnSIDES")  # the label-derived induces rows of the evidence table (decision 9.124's sources)
COLUMNS = ("perturbation_id", "symptom", "rate", "comparisons", "participants")


def label_derived_pairs(evidence_records: Path) -> set[tuple[str, str]]:
    """The (perturbation, symptom) pairs whose `induces` evidence comes from a drug label: the rows b applies to."""
    pairs: set[tuple[str, str]] = set()
    with evidence_records.open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["relation"] != "induces":
                continue
            if any(source in row["source"] for source in LABEL_SOURCES):
                pairs.add((row["perturbation_id"], row["symptom"]))
    return pairs


def rates_from_comparisons(comparisons: Path, pairs: set[tuple[str, str]]) -> list[dict]:
    """One row per covered pair: 1 - P(excess) as the median over its comparisons, with the comparison count and the
    largest comparison's participants, which the record reports so a rate resting on one small trial is visible."""
    probabilities: dict[tuple[str, str], list[float]] = {}
    participants: dict[tuple[str, str], int] = {}
    with comparisons.open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["relation"] != "induces":
                continue
            pair = (row["perturbation_id"], row["symptom"])
            if pair not in pairs:
                continue
            try:
                probabilities.setdefault(pair, []).append(float(row["statistic_probability_of_excess"]))
            except (TypeError, ValueError):
                continue
            try:
                size = int(float(row["drug_at_risk"])) + int(float(row["placebo_at_risk"]))
            except (TypeError, ValueError):
                size = 0
            participants[pair] = max(participants.get(pair, 0), size)
    rows = []
    for pair, values in sorted(probabilities.items()):
        rate = min(1.0, max(0.0, 1.0 - median(values)))
        rows.append({"perturbation_id": pair[0], "symptom": pair[1], "rate": round(rate, 6),
                     "comparisons": len(values), "participants": participants.get(pair, 0)})
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--release", type=Path, default=Path("data/releases/v0.5"),
                        help="the release to measure the rates on (its evidence table and comparison table)")
    parser.add_argument("--output", type=Path, default=Path("configs/label_false_report_rates.csv"))
    arguments = parser.parse_args()

    evidence_records = arguments.release / "evidence_full" / "evidence_records.csv"
    comparisons = arguments.release / "clinical_trials" / "clinical_trial_comparisons.csv"
    pairs = label_derived_pairs(evidence_records)
    rows = rates_from_comparisons(comparisons, pairs)
    if not rows:
        raise SystemExit(f"{comparisons} covers none of the {len(pairs)} label-derived pairs of {evidence_records}")

    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    with arguments.output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(COLUMNS))
        writer.writeheader()
        writer.writerows(rows)
    rates = [row["rate"] for row in rows]
    print(f"wrote {arguments.output}: {len(rows)} of {len(pairs)} label-derived pairs covered, "
          f"mean rate {fmean(rates):.4f}, median {median(rates):.4f}, "
          f"{sum(1 for row in rows if row['comparisons'] == 1)} resting on a single comparison")


if __name__ == "__main__":
    main()
