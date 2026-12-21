"""Is a drug-label event more frequent on the drug than on placebo? (label source review of 10 October 2026)

SIDER's meddra_freq.tsv.gz gives, for some labels, the frequency of an event in the drug arm and in the placebo arm of
the same trials. The evidence table reads the drug arm alone, so an event listed at 4 percent on the drug and 6
percent on placebo is a positive like any other; docs/evidence_reports_spec.md records the gap ("A treatment frequency
at or below the placebo frequency is not counted as evidence against"). This module makes the comparison, and
experiments/build_label_selection.py --mask-never-above-placebo sets aside the pairs it finds.

The comparison is made inside one entry at a time: one STITCH flat id, one value of the file's label concept column
(column 3, UMLS_label_cui in load_drug_label_events; SiderFrequencyRow.label_cui) and one preferred term. An entry is
not one label. meddra_freq.tsv.gz has no column that names a label, and the label concept column holds a UMLS concept
that many drugs carry: on the pinned SIDER 4.1 file 2,364 of its 3,775 values are carried by more than one drug, and
on 126,000 of its 154,507 preferred-term rows it is the preferred term's own concept (measured 28 November 2026). So an entry
pools every row of the compound that states the preferred term under that concept, across its STITCH stereo ids
(citalopram's anxiety entry, flat id CID100002771, holds the arms of stereo ids CID000002771 and CID000146570), and
its two arms are not known to come from the same trials; and rows that state one preferred term under two concepts
form two entries. Until 28 November 2026 this paragraph said the comparison was made "inside one label and one
preferred term at a time, because only those two arms come from the same trials", which this file cannot give.
Keying an entry otherwise (by stereo id, for one) would change the pairs judged never above placebo, which is the
owner's to decide, so the key is unchanged. A (drug, symptom) pair is "never above placebo" when at least one of its
(label concept, preferred term) entries gives both arms and in none of them the drug arm's mean frequency is above
the placebo arm's. A pair with no placebo arm anywhere is not judged.

Only rows that state one measured frequency enter an arm (decision 9.124, the owner, 8 November 2026:
"Non-numeric bands exclusion accepted", and 21 December 2026 on the intervals, choosing correction 4 of the label-data
plan). SIDER gives a qualitative band a range ("common" 0.01 to 1.0, "rare" 0 to 0.001), and its midpoint is not a
frequency: "common" entered an arm as 0.505, so entacapone's parkinsonism arm, 13.9 percent beside a "common" row,
averaged 32 percent against placebo's 14.8 and was read as above placebo. A numeric interval ("<1%", stored as 0 to
0.01; "1-10%") is a range the label never measured either, and since amendment item 48 it is left out of both arms as
a band is; before that it entered at its midpoint.
"""
from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass

from mechanistic_pathway_learning.evidence.load_drug_label_events import SiderFrequencyRow


def states_a_number(frequency_row: SiderFrequencyRow) -> bool:
    """True when the row's frequency text holds a digit ("13.9%", "<1%", "1-10%"); False for a qualitative band
    ("common", "rare", "postmarketing"), whose range is a category and not a measured frequency."""
    return re.search(r"\d", frequency_row.frequency_text) is not None


def states_a_point_estimate(frequency_row: SiderFrequencyRow) -> bool:
    """True when the row states one measured frequency, which is what an arm's mean is made of (amendment item 48).

    A point estimate is a row that holds a digit and whose two bounds, SIDER's own columns, are the same number
    ("13.9%" is 0.139 to 0.139). It is False for a qualitative band, which states no number at all, and for a numeric
    interval ("<1%", stored as 0 to 0.01; "1-10%"), whose midpoint is the middle of a range the label never measured.
    Before 21 December 2026 the comparison used states_a_number, which let an interval in at its midpoint; the owner
    ruled that out on that day, choosing correction 4 of the label-data plan.
    """
    return states_a_number(frequency_row) and frequency_row.frequency_lower == frequency_row.frequency_upper


@dataclass(frozen=True)
class PlaceboArmComparison:
    """Over the (label concept, preferred term) entries of one (drug, symptom) pair that give a drug arm and a placebo
    arm (an entry is not one label: see the module docstring)."""

    entries_with_both_arms: int
    entries_with_drug_arm_above: int

    @property
    def never_above_placebo(self) -> bool:
        return self.entries_with_both_arms > 0 and self.entries_with_drug_arm_above == 0


def compare_drug_arm_with_placebo_arm(
    frequency_rows_by_pair: Mapping[tuple[str, str], list[SiderFrequencyRow]],
    preferred_term_to_symptom: Mapping[str, str],
) -> dict[tuple[str, str], PlaceboArmComparison]:
    """(STITCH flat id, target symptom) -> the comparison, for every pair with an entry that gives both arms.

    frequency_rows_by_pair is load_sider_frequency_rows' result, keyed by (STITCH flat id, preferred term lowercase);
    preferred_term_to_symptom is read_preferred_term_to_target_symptom's. An entry is (STITCH flat id, label concept,
    preferred term), as the module docstring says, and pools the compound's stereo ids. An arm's frequency in an entry
    is the mean of its rows that state one measured frequency (states_a_point_estimate, amendment item 48); an entry
    whose rows in one arm are all qualitative bands or numeric intervals has no frequency in that arm and is not
    compared.
    """
    arm_midpoints: dict[tuple[str, str, str, str], tuple[list[float], list[float]]] = defaultdict(lambda: ([], []))
    for (stitch_flat_id, preferred_term), frequency_rows in frequency_rows_by_pair.items():
        target_symptom = preferred_term_to_symptom.get(preferred_term)
        if target_symptom is None:
            continue
        for frequency_row in frequency_rows:
            if not states_a_point_estimate(frequency_row):
                continue
            drug_arm, placebo_arm = arm_midpoints[(stitch_flat_id, target_symptom, frequency_row.label_cui, preferred_term)]
            (placebo_arm if frequency_row.is_placebo else drug_arm).append(frequency_row.midpoint)
    entries_with_both_arms: dict[tuple[str, str], int] = defaultdict(int)
    entries_with_drug_arm_above: dict[tuple[str, str], int] = defaultdict(int)
    for (stitch_flat_id, target_symptom, _, _), (drug_arm, placebo_arm) in arm_midpoints.items():
        if not drug_arm or not placebo_arm:
            continue
        entries_with_both_arms[(stitch_flat_id, target_symptom)] += 1
        if sum(drug_arm) / len(drug_arm) > sum(placebo_arm) / len(placebo_arm):
            entries_with_drug_arm_above[(stitch_flat_id, target_symptom)] += 1
    return {pair: PlaceboArmComparison(entry_count, entries_with_drug_arm_above.get(pair, 0)) for pair, entry_count in entries_with_both_arms.items()}


def pairs_never_above_placebo(comparisons: Mapping[tuple[str, str], PlaceboArmComparison]) -> set[tuple[str, str]]:
    return {pair for pair, comparison in comparisons.items() if comparison.never_above_placebo}
