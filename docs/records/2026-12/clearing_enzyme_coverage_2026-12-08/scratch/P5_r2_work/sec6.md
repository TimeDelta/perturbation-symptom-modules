The rows are in `clearing_enzyme_coverage_2026-12-08/proposed_clears_rows.csv`, built by `build_rows.py` from the
curation files `curation_batch1.txt` to `curation_batch9.txt` (the pass's reading, one line per pair, each with a
pattern that locates its label sentence so that quotations are attached by script and not retyped) and
`second_sources_round2.txt` (the second sources of rounds 2 and 4). A reader's table is `summary_table.md`. The
counts below were taken from the CSV on 8 December 2026 (scratch `P5_r2_work/stats.py`, `stats2.py`, `cpic.py`);
**they are proposals over the 222-medication list of section 2 and no graph was built or measured**.

| | Committed table | Proposed rows |
|---|---|---|
| Rows | 44 | 390 |
| Medications with a row | 31 | 222 (every medication has at least one row, if only "unknown") |
| Candidate `clears` edges | 23 | **288** |
| Medications with an edge | 22 | **131** |
| Enzymes | 4 | **37** |

**The 288 candidate edges by role:** main 129, contributing 98, minor 61.

**By enzyme (edges; of which main):** CYP3A4 73 (44), CYP2D6 49 (22), CYP2C19 28 (5), CYP1A2 26 (15), CYP2B6 15 (7),
CYP2C9 13 (4), UGT2B7 10 (4), UGT1A9 6, CYP2A6 6 (1), UGT1A4 5 (3), UGT2B15 5 (2), CYP2E1 4, UGT1A6 4 (2), MAOA 4 (3),
UGT1A1 3, BCHE 3 (3), CES1 3 (3), CYP3A5 3 (2), UGT1A3 3, CYP2C8 3, COMT 3 (1), UGT2B4 2, CYP1A1 2 (1), AOX1 2 (2),
and one each for SULT1A1, NAT2, UGT1A7, EPHX1, CES2, CYP2C18, DDC, AKR1B10, AKR1C1, AKR1C4, UGT1A8, CYP2J2 and CBR1.
The ten UGTs together carry 40 edges. So the gap exploration item 24 named is closed in the proposal: CYP3A4 is the
most frequent enzyme, CYP1A2 and the UGTs are present, lamotrigine has UGT1A4 as its main row (with UGT2B7) and
valproate has its UGT rows (UGT1A6, UGT1A9, UGT2B7 among them).

**The 23 committed edges are all kept.** Each is a candidate edge in the proposal (roles by the label's wording: main
17, contributing 4, minor 2; the two minor are clobazam with CYP2C19 and pimozide with CYP2D6, section 10). The 24th
FDA edge, vortioxetine with CYP2D6, is section 4's finding. The 13 committed rows marked False for which the label
names the enzyme are section 10's reverse case.

**The other 91 medications.** 17 have the role `none`: a source read says the medication is not metabolised to an
appreciable extent, is excreted unchanged, or is cleared by a route that is not a named enzyme (acamprosate,
amantadine, amisulpride, apomorphine, cabergoline, eptinezumab, gabapentin, levetiracetam, lisdexamfetamine,
memantine, milnacipran, paliperidone, pramipexole, pregabalin, varenicline, vigabatrin, ziconotide). For these the
absence of an edge is the finding. Each `none` row quotes its sentence; the reading is the pass's and two of them are
worth the owner's eye before they are taken as settled, since a "none" removes a medication from every combined
perturbation: lisdexamfetamine (a prodrug whose product, amphetamine, has its own rows) and paliperidone (the label
says its CYP2D6 and CYP3A4 routes play a limited part). The other 74 have no candidate edge because no source read
names a member enzyme; they are section 9.

**How many sources an edge rests on.** `n_sources` counts kinds of source on the row (FDA label; EMA product
information; ChEMBL with a literature reference; primary literature; FDA's examples table or pharmacogenetic table,
which are the same agency as the label and are marked so; CPIC at level A or B), and `n_literature_papers` counts the
distinct papers. Of the 288 edges, 142 rest on one kind, 112 on two, 27 on three, 6 on four and 1 on five. Of the
129 main edges, 25 rest on one kind of source; 18 of those have no paper either: bromocriptine CYP3A4, cenobamate
UGT2B7, cevimeline CYP3A4, cocaine BCHE, CES1 and CES2, deprenyl CYP2C9 and CYP3A5, istradefylline CYP1A1, levodopa
COMT and DDC, methadone CYP2C9 and CYP2D6, nalmefene UGT2B7, pimavanserin CYP3A4 and CYP3A5, tetracaine BCHE and
zonisamide CYP3A4. For the other edges on one kind of source and no paper (contributing 57, minor 40) no second
source was sought beyond what the fetch of round 1 returned (label, EMA where a document was read, ChEMBL, FDA's
tables, CPIC); the literature searches of rounds 2 and 4 covered the single-source **main** rows only. Whether a
single-source edge enters a build is question O3.

**Fractions.** 137 of the 288 edges carry a figure or a size statement in `fraction_or_size`, in the source's own
terms and with its kind (section 5); the other 151 carry none. Question O6.

**CPIC, weighed as one source.** CPIC's `pair_view` on 8 December 2026 holds 58 pairs of CYP2D6 (39), CYP2C19 (15),
CYP2C9 (3) and NAT2 (1) with one of the 222 medications (`docs/label_source_review.md` 15.5 counted 56 on 12 October
2026; the two the difference is made of were not itemised by this pass). 48 of the 58 coincide with a candidate edge
(CPIC levels: A 12, A/B 2, B 12, B/C 16, C 6). **Five edges rest on CPIC alone**, the label read being silent on the
enzyme: amitriptyline, clomipramine and imipramine with CYP2C19 (levels A, B, B) and sertraline with CYP2C19 and
CYP2B6 (levels A, B). Each is entered `contributing`, since a CPIC pair says a genotype changes exposure or response
and not how large the enzyme's share is. Ten pairs, all level C, have no row because no other source read gives the
enzyme a part: CYP2C19 with duloxetine, fluoxetine, fluvoxamine, paroxetine and venlafaxine; CYP2D6 with citalopram,
methylphenidate, modafinil and sertraline; CYP2C9 with aspirin. The build script counts CPIC as a source only at
levels A, A/B and B; at B/C, C and D the level is recorded on the row and not counted. Every CPIC-derived statement
rests on the data-usage policy this pass did not open (section 3). Question O2.

**Disagreements recorded beside rows and not settled.** No FDA pharmacogenetic row is contradicted (section 10). Four
differences of rank or membership between the label and the literature are on their rows and go to the owner as
question O5: citalopram (label: "CYP3A4 and CYP2C19 are the primary isozymes"; Kobayashi et al. 1997, in vitro, puts
CYP3A4 far above CYP2C19 for N-demethylation in microsomes), venlafaxine (label names CYP2D6 and CYP3A4 together;
Fogelman et al. 1999, in vitro, finds CYP2D6 dominant and CYP3A on the smaller route), deprenyl, the project's name
for selegiline (the label read names CYP2B6, CYP2C9 and CYP3A4/5; Hidestrand et al. 2001, in vitro, ranks CYP2B6 and
CYP2C19 above CYP3A4, and CYP2C19 is not in the label read), and ketamine (the label and the literature differ on
whether CYP2B6 or CYP3A4 is the major enzyme). One further membership point: agomelatine's EMA document names
"CYP2C9/19" for 10%; Saiz-Rodriguez et al. 2019 found an association for the CYP2C9 phenotype and none for CYP2C19.
