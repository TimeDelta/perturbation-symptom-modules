exec(open("v2_edit.py").read())
P=[]
P.append(("""- That T1 and C1 depend on each other, and that C1 should not be read before H2 and the planted checks.
""","""- That T1 and C1 depend on each other, that gap B gates C, D and E, and that C1 should not be read before the
  planted checks and a module-level control. That the ranking table is to be read as a list and not an order.
- That the scores of section 3 stay as they were after the critic's corrections, with A's fit stated as conditional
  and E's conflict stated beside its score.
- That no medication gap replaces or joins T1, C1 or C2. This follows from the lens returning nothing; it is not a
  judgement that the medication side holds no better gap.
- That the history limit of McCutcheon et al. 2025 applies to test 2, and that test 3 holds the conflict of risk g.
  Both are the critic's inferences, which I share; no source states either about this project.
- That on H2 the evidence is mixed and on H1 the prior is negative. This is a reading of sources that test other
  models on other data.
"""))
P.append(("""- That gap L's low rank is safe. The medication lens did not finish, so the medication side could hold a better gap
  than any listed here.
""","""- That gap L's low rank is safe. The medication lens stopped a second time, so the medication side could still hold
  a better gap than any listed here.
"""))
P.append(("""- **The medication lens and its verification**, on Fable. Their progress logs hold the searches done and the
  candidate sources (`lens_medication.progress.md`, `verify_medication.progress.md` in the folder of section 8).
  Sources read on the fallback model are flagged there and are not relied on here.
""","""- **The medication lens is still owed, with its verification**, on Fable. It has stopped twice on a fallback from
  Fable to another model, the second time before any source was appraised, so a third start may meet the same stop;
  the owner may want to know that before it is started again. What it starts from:
  - Its log `lens_medication.progress.md` (searches run, candidate sources, four candidate angles; section 2 of
    this report lists the angles) and `verify_medication.progress.md`, `verify_medication2.md`. Sources read on the
    fallback model (Elmore 2025; Andronis 2020) are flagged there and must be read again.
  - Marques et al. 2024, PMID 39111563, doi 10.1016/j.pnpbp.2024.111114 (a review; abstract only, not in PMC):
    psychiatric adverse events go undetected "mostly because the mechanisms underlying the onset of PPAEs remain
    poorly understood". Entry in `report_v2.bib`.
  - Sutherland et al. 2023, Nat Commun, PMID 37468498, doi 10.1038/s41467-023-40064-9 (full text saved by the
    verifier, `pages_medication/epmc_PMC10356841_fulltext.xml`): "64% of putative ADRs linked to target activity in
    key literature reviews are not statistically significant in SPD". A candidate source of outside known answers
    for the medication arm. Its licence is unverified and must be verified before any value is relied on. It has no
    bibliography entry yet: the critic's statement that it is in `report.bib` is wrong (the name appears there only
    as a co-author of Ietswaart et al. 2020).
  - Smit et al. 2020, Chem Res Toxicol, doi 10.1021/acs.chemrestox.0c00294 (Consensus excerpt only, not confirmed
    in PubMed): "there is still a lack of quantitative information on the links between these off-target proteins
    and the reporting of ADRs in humans". Whether work of 2023 to 2026 has filled it is unchecked (Sutherland 2023;
    Elmore 2025; Roberts-Nuttall et al. 2026, PLoS One, doi 10.1371/journal.pone.0340900, title only).
  - Huang et al. 2026, PMID 41876492 (full text saved, `pages_medication/epmc_PMC13040068_fulltext.xml`): its
    sentence on indications is a limitation of one model and reads "nor does it differentiate between drug SEs and
    indications, which can vary across different patient cohorts or prescription conditions".
  - Identifiers confirmed, full text unread: Elmore et al. 2025, PMID 40720497; Ietswaart et al. 2020, PMID
    32565027. Named and unread: Andronis 2020, Jeon 2024, Chen 2024 (EBioMedicine) and four surveys (Nguyen 2019;
    Zhao 2024; Das and Mazumder 2023; Schuh 2026).
  - A count the lens needs for fit: how many admitted compounds have a non-psychiatric indication and central
    action (item 31's rule), on the rebuilt data.
- **Counts on the rebuild before T1 names medications**: held-out medications under the target partition, their
  positive pairs and the symptoms with at least five positives in the test set.
- **The interaction framing** (`docs/exploration_queue.md` item 25) was searched by no lens. A search is owed if the
  owner wants it weighed; Ru et al. 2026, already cited here, is a source on how such predictions are evaluated.
- **Machine-learning venues.** No pass searched dblp or proceedings pages for degree-bias and leakage audits of
  link prediction; T1's novelty statement carries that caveat until one does.
- **For C1, design work this report only names**: the assignment rule for test 2, a control for tests 2 and 3, the
  list of guideline distinctions expressible in symptoms alone, the number of rewired graphs per seed for H2 and a
  module-level rewired comparison. Each is the owner's to decide; none is drafted here.
"""))
P.append(("""- Fit claims quote the repository at commit e7dfc488.""","""- Passages added or corrected in this version were read at commit 108060bd (`docs/preregistration.md:115, 121, 386,
  541-548, 931, 1133, 1878, 1989-1991`; `docs/exploration_queue.md:1453-1463`, one line later than the critic's
  1452-1462; `docs/open_decisions.md:272`). "No time split is registered" is now at `docs/preregistration.md:3724`,
  where section 4 still gives 3720.
- No source was fetched for this version and no connector was called, so there is no new reading event to report.
- The first version's fit claims quote the repository at commit e7dfc488."""))
P.append(("""- `report.md` (this report), `report.progress.md` (its log), `report.bib` (merged bibliography: 148 proposed
  entries, 17 more commented out because they are already in `docs/references.bib`, 17 duplicates removed),
  `merge_bib.py` (the merge).
""","""- `report_v2.md` (this report), `report_v2.progress.md` (its log), `report_v2.bib` (a copy of `report.bib` plus the
  one entry of `critic.bib`, Marques et al. 2024: 149 proposed entries, 17 more commented out because they are
  already in `docs/references.bib`; `lens_medication.bib` is empty and added nothing; no duplicate was found by PMID
  or DOI, so nothing was dropped in this merge), `v2_edit.py` and `v2_s1.py`, `v2_s2.py`, `v2_s4.py`, `v2_s6.py`
  (the anchored replacements that made this version from the first).
- `report.md` (the first version with the critic's section 9, unchanged), `report.progress.md`, `report.bib`
  (148 proposed entries, 17 commented out, 17 duplicates removed in the first merge), `merge_bib.py`.
- `critic.progress.md`, `critic.bib`, `pages_critic/` (the critic's log, entry and saved pages, among them the
  McCutcheon 2025 passages quoted in sections 3 and 4).
"""))
P.append(("""  a `.bib`; `lens_medication.md` is a stub (stopped: model fallback).
- `verify_<lens>.progress.md` for each verification.
""","""  a `.bib`; `lens_medication.md` is a stub (stopped twice: model fallback) and `lens_medication.bib` is empty.
- `verify_<lens>.progress.md` for each verification; `verify_medication2.md` and its log for the second
  verification of the medication lens.
"""))
P.append(("""`pages_verify_eval/`, `pages_verify_mech/`.
""","""`pages_verify_eval/`, `pages_verify_mech/`, `pages_medication/` (two full texts saved by the second verification).
"""))
apply(P)
t=open(path,encoding="utf-8").read()
t=t.rstrip("\n")+"""

## 10. Changes from the first version

Section 9 is the critic's text as written and was not edited. Each change below names the section it touched and
the critic's point it answers. No score in section 3 was changed.

| # | Section | Change | Answers |
|---|---|---|---|
| 1 | Header | Second version stated; repository rechecked at commit 108060bd; summary of what changed. | task |
| 2 | 0 | The lens bullet now says the medication lens stopped twice, that its second verification upheld no gap because none was asserted and that the critic's short check does not replace it. | medication lens |
| 3 | 1, T1 | "Nobody has measured" replaced by "No published measurement was found"; "best-supported gap in the whole search" replaced by the split between sourced general statements and the inferred absence. | 9.7.1, 9.3.4 |
| 4 | 1, T1 | Added: H2 is read only if H1 is confirmed (`docs/preregistration.md:386`); otherwise the rewired comparison is descriptive. | 9.7.1, 9.2.1 |
| 5 | 1, T1 | Added: the medication side must be counted on the rebuild before T1 names medications; "held-out genes and medications" became "held-out perturbations". | 9.7.1, 9.2.3 |
| 6 | 1, T1 | Added: no technical target survives removal of the held-out test except gap B on planted worlds, which validates the method and not the model. | 9.7.4, 9.3.2 |
| 7 | 1, C1 | Added: the review's "representational space" is a space of patients from cohort phenotyping; the project offers a knowledge-based analogue at the symptom level. "one tested space" became "a space". | 9.7.2, 9.2.4 |
| 8 | 1, C1 | Added: the history limit, and that test 2 waits on assignment at presentation. | 9.7.2, 9.2.5, 9.2.6 |
| 9 | 1 | The dependency paragraph no longer says the rewired comparison shows that modules carry more than degree; it says the comparison scores predictions, that no registered reading compares modules across real and rewired graphs and that gap B gates C, D and E. | 9.2.1, 9.3.3 |
| 10 | 1 | Added: the medication lens changed no target; the Marques 2024 angle is named as unappraised. | task item 2 |
| 11 | 1 | Added: the interaction framing of `docs/exploration_queue.md` item 25 was not searched. | 9.7.4, 9.4.2 |
| 12 | 2 | Intro and row L updated for the medication lens; a note and a table of the lens's four unappraised candidate angles, each with why it is not a gap here. | task item 2 |
| 13 | 2 | Assignment at presentation taken out of the low group (nosology 9 keeps only thresholds for action there). | 9.7.2, 9.5 |
| 14 | 3 | Reading note: the table is a list and not an order of work, gap B gates C, D and E; two notes on scores (A's fit is conditional on H1; E's fit does not reflect the test 3 conflict). | 9.3.3, 9.2.1, 9.2.7 |
| 15 | 3, A | Point 2: fit conditional, H2 order cited. Point 3: caveat on machine-learning venues. Point 4: "The prior leans negative" replaced by the negative prior on H1 and the mixed evidence on H2 (Caranzano 2026 against Rahimi 2026 and Briere 2026; Zietz 2024). | 9.2.1, 9.3.1, 9.4.3 |
| 16 | 3, D | The Brucar 0 percent qualified with the paper's 8 percent sentence; a second source for D from McCutcheon 2025 (response to treatment as a probe of biology). | 9.2.8, 9.5 |
| 17 | 3, C | Fit rewritten: analogue, not the patient space; the review's sentence on mediating levels quoted. | 9.2.4 |
| 18 | 3, B and L | B: first in the order of work whatever its sum. L: the lens is still missing; the Marques angle noted. | 9.3.3, 9.4.1 |
| 19 | 4, T1 gap statement | Search scope stated; "held-out genes and medications" became "held-out perturbations" with the count as the condition. | 9.2.3, 9.4.3 |
| 20 | 4, T1 claim and "has" | H2 order stated with its consequence; the registered rewiring described (`docs/preregistration.md:541-548`, 931). | 9.2.1, 9.2.2 |
| 21 | 4, T1 "lacks" | "whether the rewiring preserves signed degree" removed as already registered; what remains is the number of rewired graphs per seed. Added: the medication-side count; a module-level wiring control. | 9.2.2, 9.2.3, 9.2.1 |
| 22 | 4, T1 risks | (a) H2 untested if H1 fails. (b) the October counts as history (418 pairs over 61 medications, five positives needed) and the later count of 222. (c) nothing technical replaces the held-out test. | 9.2.1, 9.2.3, 9.3.2 |
| 23 | 4, C1 gap statement | A paragraph on what the McCutcheon quotation does and does not support, with the sentence that carries the stated half. | 9.2.4 |
| 24 | 4, C1 claim and "has" | The clause "beyond what label co-occurrence gives" marked as a control to be designed; the nosology readout's "no claim" sentence quoted (`docs/preregistration.md:1989-1991`). | 9.2.6 |
| 25 | 4, C1 "lacks" | First bullet rewritten around gap B; assignment at presentation added as a precondition of test 2 and the old one-line bullet on the inverse step removed; a control for tests 2 and 3; a list of expressible guideline distinctions. | 9.7.2, 9.2.6, 9.2.5 |
| 26 | 4, C1 risks | (f) the history limit, quoted. (g) the conflict inside test 3. | 9.7.2, 9.2.5, 9.2.7 |
| 27 | 5, item 1 | "A null on H2 is the likelier outcome on this evidence" replaced by the mixed evidence on H2 and the stronger negative prior on H1. | 9.7.3, 9.3.1 |
| 28 | 6 | Five judgement points added; the gap L point updated. | task item 3 |
| 29 | 7 | The medication lens entry rewritten: still owed, what it starts from (Marques, Sutherland, Smit and the rest), the correction that Sutherland 2023 has no bibliography entry. Added: counts before T1 names medications, the interaction framing, machine-learning venues, C1 design work, the lines read at 108060bd. | 9.7.5, 9.4 |
| 30 | 8 | Files of this version, the critic and the second verification. | task item 3 |
| 31 | `report_v2.bib` | `report.bib` plus Marques et al. 2024 from `critic.bib`; nothing dropped. | task item 3 |

Not changed: section 4's C2; section 5 items 2 to 8; the scores and order of the ranking table; the low group apart
from change 13. Two points of the critic are recorded and not acted on because they are the owner's: whether the
held-out test stays (9.3.2) and whether gap K becomes a second technical reading (9.5).
"""
open(path,"w",encoding="utf-8").write(t)
