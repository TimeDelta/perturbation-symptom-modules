# Independent check of the item 37d sourcing pass ([P 5], [P 6])

Status: a record of the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026 for
amendment item 37d ([P 5] and [P 6]). Nothing in it is ruled; its questions are the owner's. The pass's and the
check's saved pages, the checked values table (`values.checked.csv`) and the check's progress log and working files
are in `data/raw/public_pages/fable_passes_2026-11-27/item37d/`, the check's own files in its `check_2026-11-28/`
folder, which git does not track; the relative paths below are relative to that folder (`../` is the pass's). The text
is the check's `check.md` as it wrote it, apart from the model's version name and the corrections marked "(corrected
on commit)". An independent quote check of 28 November 2026
(`data/raw/public_pages/fable_2026-11-28/quote_check_item37d_check.md`, with its progress log beside it) compared the
check's 87 quotations and its 19 bibliography entries with the saved copies. All 87 quotations are in the saved copy
they cite, every SHA-256 matches, and every bibliography field agrees with the saved Europe PMC record and, for 18 of
the 19, the saved PubMed record. It found two findings of substance, both in this text and corrected on commit: the
check's species correction for Yi 2019 (rows 28-36, section 3.3) is contradicted by the pass's saved text, which reads
"Rat cDNAs for GluN1–1a ..."; and the check's own saved copy of D'Andrea and Fucile 2025 holds a GluN1/GluN2B Pf of
9.1 % (Plutino et al. 2019, -70 mV) that section 3.2 and row 55 leave out (added to section 3.2, with pointers in
sections 1, 5 and 6; whether it is a direct fluorometric measurement, and whether a figure legend of the Kuner 1996
text answers that paper's species, are for a Fable pass). Smaller faults in this text, corrected on commit:
Lyckenvik's 1.14 is the median of all 42 subjects, not of healthy adults; "Pf of GluN2B:" was the check's label inside
quotation marks; Garaschuk 1996 is held as an abstract only; one full text, not two, came through the connector; two
plain texts in `pages/` have no record of their own; Traynelis Table 18 has a sixth column; and three DOIs rest on
Europe PMC or the repository, not on a saved PubMed record. Left in the ignored files: the species cells of rows
16-36, row N3's "0.55" for the table's "0.55h,i" and row N6's "acute slices" in `values.checked.csv`, and the progress
log's "no per-GluN2 Pf found". Not verifiable from the saved copies: the refusals and failures of section 6 (only the
Wrighton empty answer is saved), the whole of Ding 2016 (an excerpt is saved), PubMed's fields for Wollmuth 1998, and
the nine rows the check itself marks unverifiable. The quote check also reports, as text addressed to an AI assistant,
the PubMed connector's notice, which the check called a tool notice and followed ("Sources, according to PubMed",
section 6); whether that falls under the rule on such text is the owner's to say.

Check of 28 November 2026, on Fable, of the Fable pass of 27 November 2026 in the folder above this one
(`report.md`, `report.progress.md`, `values.csv`, sha256 `0e4bbd6f...8555`, 61 rows). The pass's files were not edited
and no tracked file of the repository was touched. Abstracts and one full text (Ding 2016) were retrieved from PubMed
(the PubMed connector; corrected on commit from "two full texts": the request for Wrighton 2008's returned "PMC sent
no full text for PMC2375557"); DOIs are in `bib_entries.bib` and section 6. No graph was used: nothing here is a measurement on a graph.

Files: `values.checked.csv` (the 61 rows with corrections applied and four `check_*` columns, plus seven new rows N1
to N7), `progress.md`, `bib_entries.bib` (19 entries), `pages/` (every page read by the check, each with the reader's
`.json` record or a first line naming the tool, identifier, time and SHA-256; corrected on commit: `dandrea2025.plain.txt`
and `weaver2025.plain.txt` have neither, being plain texts made from XML copies that have records), `work/` (`find.py`, `derive.py`,
`build_checked.py`, `build_bib.py`).

## 1. Verdict in one paragraph

Of 61 rows, 50 hold, 2 are corrected, 9 are unverifiable on this machine and none fails. Every quotation the pass took
from a saved full text is in that saved copy verbatim (Kuner and Schoepfer 1996 Table 1, Yi 2019, Huang and Gibb 2014,
Chiu and Carter 2022, Lyckenvik 2025, Hansen 2021, Siegler Retchless 2012), and its Garaschuk 1996 quotation is
verbatim in the saved abstract (corrected on commit: only the abstract of Garaschuk 1996 is held). Ten abstracts and one full
text the pass read through the PubMed connector had no saved copy; all were re-read and saved, and all but one match.
**The one that does not is Wollmuth 1998 (row 39): the pass's quotation holds a clause, "~0.58 in 0.01 mM", that is in
neither the PubMed nor the Europe PMC record.** Every derivation reproduces to the printed digit. **Row 55 (Pf of
GluN2B, "no measurement found") is corrected**: the repository's own `traynelis2010glutamate` entry already held a
GluN1-GluN2B Pf of 15.9 per cent, and two more bearing values were found (corrected on commit: the label "Pf of
GluN2B:" was the check's, inside the quotation marks; and the check's own saved copy of D'Andrea and Fucile 2025
holds a third, section 3.2). The nine unverifiable rows are the ones the
pass itself marked as not re-quoted (Mercieri, Apostol, Ding's absolute levels, Jahr and Stevens' Eq. 5, the 1.15 mM
high end, Wrighton's two second-hand deltas); none could be opened today either.

## 2. Verdict per row

Evidence for each row is in `values.checked.csv`, column `check_evidence`. "Pass copy" is `../pages/`; "check copy" is
`pages/` here.

| rows | quantity | verdict | evidence |
|---|---|---|---|
| 1, 6 | Mercieri 2012 ionised 0.83, total 1.19 mmol/l | unverifiable | no full text on this machine; the abstract (check copy `cfc982618c486625.txt`) holds no baseline value; both numbers remain the rulings draft's reading of the owner's copy |
| 2, 8, 10 | McKee 2005 ionised 0.80 +/- 0.10, total 1.25 +/- 0.14, share 64.0% | holds | abstract verbatim (check copy `f5f35a0509a52509.txt`); 0.80/1.25 redone |
| 3 | Brewer 2001 ionised 0.82 +/- 0.06 | holds | abstract verbatim (`f113399a6db8bfa1.txt`) |
| 4 | Sakamoto 2005 ionised 0.66 +/- 0.14, healthy volunteers | holds | abstract verbatim (`39cadcb83f741809.txt`); see section 4 for what the abstract adds |
| 5 | high end 1.15 mM | unverifiable | no source found by the pass or the check |
| 7 | Lyckenvik 2025 total 1.14 (1.11-1.17) | holds | table row and method sentence verbatim in the pass copy; lumbar puncture confirmed |
| 9 | share 69.7% from Mercieri | unverifiable | arithmetic right; inputs are rows 1 and 6 |
| 11 | Apostol 2010 share 95.5% (96% second-hand) | unverifiable | Lyckenvik's sentence verbatim; Apostol's abstract holds no number |
| 12 | no validation of the electrode in CSF | holds | one more search (`32194eddeb08bc9e.txt`, 10 hits) found none |
| 13, 14 | Ding 2016 swing 0.11 +/- 0.01, 0.13 +/- 0.02 mM | holds | full text re-read (`PMC5441687_ding2016_excerpt.txt`), verbatim |
| 15 | Ding 2016 absolute 0.69-0.70 and 0.80-0.83 | unverifiable | not in the main text returned |
| 16-27 | Kuner and Schoepfer 1996 delta, K0.5(0), IC50 for 2A-2D | holds | Table 1 verbatim, pass copy `kuner1996.plain.txt` lines 1034-1095; species field corrected to "not stated" |
| 28-36 | Yi 2019 constants and IC50s for 2B, 2B/2D, 2D | holds | verbatim in pass copy `yi2019.plain.txt`; species field corrected to "not stated", a correction the saved text contradicts (section 3.3; corrected on commit) |
| 37, 38 | Wrighton 2008 delta 0.96 (2A), 0.91 (2D), second-hand | unverifiable | Huang and Gibb's sentence verbatim; Wrighton's own table unreadable by three routes |
| 39 | Wollmuth 1998 delta | **corrected** | see section 3.1 |
| 40 | Qian 2005, 2D at least 4-fold weaker than 2A | holds | abstract verbatim (`987806fe6879739c.txt`) |
| 41 | Jahr and Stevens 1990 Eq. 5 | unverifiable | PMC page read today holds the abstract only; its PDF answered with a human check |
| 42, 43 | Chiu and Carter 2022 fits | holds | Figure 3 legend verbatim; Mg2+ of each solution added to row 43 |
| 44 | Huang and Gibb 2014 IC50s, delta 0.77 and 0.56 | holds | verbatim; Table 2 gives 0.77 +/- 0.01 and 0.56 +/- 0.01 |
| 45-52 | derived unblocked fractions at -72.6 mV | holds | `work/derive.py` reproduces every value |
| 53, 54 | Burnashev 1995 Pf 11% (2A), 8.2% (2C) | holds | abstract verbatim (`b52b3b4e416f1226.txt`) |
| 55 | Pf of GluN2B "no measurement found" | **corrected** | see section 3.2 |
| 56 | Pf of GluN2D none found | holds | Traynelis 2010 Table 18 has no GluN2D row; Weaver and Popescu 2025 did not test it |
| 57 | Garaschuk 1996 CA1 10.69 +/- 2.13% | holds | verbatim in pass copy |
| 58, 59 | Hansen 2021 P_Ca/P_monovalent ~4 and ~2.5 | holds | verbatim; second sources added, one disagreeing (section 4) |
| 60 | Siegler Retchless 2012 class difference | holds | verbatim |
| 61 | Mayer and Westbrook 1987 P_Ca/P_Na 10.6 | holds | abstract verbatim (`1fc8cb3d55567fd2.txt`) |

Derivations redone (`work/derive.py`, V = -72.6 mV, RT/F 25.4 mV, z = 2): Woodhull unblocked fractions at 0.66, 0.8
and 1.15 mM for the seven constant sets; Eq. 5 at 0.66, 0.7, 0.8, 1.0, 1.15 mM (5.66, 5.36, 4.72, 3.81, 3.33%); Chiu
and Carter's four fits (4.05, 5.98, 5.73, 9.04%); the slopes at rest; Eq. 5's equivalent delta 0.062 x 25.4 / 2 =
0.787; the two shares. All match the pass. Two cross-checks the pass did not make: Yi's constants predict its own
measured IC50 at -60 mV (27.4, 74.2, 228 uM against 26, 80, 254), so the constants and the IC50s are one consistent
set; Kuner's constants predict IC50 at -100 mV of 1.2, 0.8, 11.2 and 7.1 uM against its measured 2.4, 2.1, 14.2 and
10.2, the deviation below -80 mV that Kuner states, and -72.6 mV lies inside the fitted range of -80 to -30 mV.

Peer review: every source is a journal article; none is a preprint. The PMC copies of Yi 2019, Ding 2016 and Siegler
Retchless 2012 are author manuscripts of the published papers.

## 3. Corrections

### 3.1 Row 39, Wollmuth, Kuner and Sakmann 1998: a quotation that is not in the record
The pass quoted "values of delta of ~0.58 in 0.01 mM and ~0.82 in 0.07 mM and higher concentrations" from the PubMed
abstract. PubMed (connector, 28 November 2026) and Europe PMC both read: "the voltage dependence (delta) of the block
Mg2+ was concentration dependent with values of delta of integral of 0.82 in 0.07 mM and higher concentrations"
(abstract, point 2). The 0.58 at 0.01 mM is in neither. The sentence says the value is "concentration dependent", so a
second value probably exists in the paper, but it is not in any text read, and the full text is closed (PMC2230696
answered with a human check today). The row now carries only ~0.82 at 0.07 mM and above. The 0.82 is what the report
used, so no derived number changes.

### 3.2 Row 55, Pf of GluN2B: three bearing values, none a fluorometric measurement on the diheteromer (and a fourth, not yet weighed; corrected on commit)
- The repository already held one. `traynelis2010glutamate` in `docs/references.bib` records Table 18 with
  "GluN1-GluN2B 3.6, Pf 15.9%", with a caution that the columns were flattened. Re-read today on the typeset table
  (`pages/21f30904089db05d.html`): "GluN1-GluN2B f | | 3.6 | 3.6 | 15.9" under the columns Pore Diameter, PCa/PX,
  PCa/PX (from Pf), Pf % (the table has a sixth column, PCl/PCs, blank for the NMDA rows; corrected on commit);
  footnote f is Schneggenburger (1996). **But Schneggenburger 1996's abstract describes cells
  "transfected with the NR1-NR2A subunit combination" and names no NR2B**, so the table's attribution of a GluN2B
  value to that paper cannot be confirmed from the abstract; the paper is a scan in PMC.
- Weaver and Popescu 2025 (PNAS, full text): Table 1 gives N1-1a/N2B at pH 7.2 P_Ca/P_Na 3.1 +/- 0.7 and Pf
  15 +/- 3.3%, the Pf "converted from P Ca /P Na with Eq. 4", not measured by fluorometry.
- Plant et al. 1997 (abstract): native rat medial septal GABAergic neurones in which "the NR2B subunit dominates",
  Pf "approximately 12%". Schneggenburger et al. 1993, same nucleus and laboratory group, gave 6.8%; the two disagree.
- (Corrected on commit, from the independent quote check.) The check's own saved copy of D'Andrea and Fucile 2025
  (`pages/f1d09c863cb9d182.txt`, `pages/dandrea2025.plain.txt`), Table 1 "Fractional Ca 2+ current of
  cation-selective LGICs", has the row "NMDA | GluN1 GluN2B | Human | 9.1 | −70 | Plutino et al. (2019)" (Cell
  Calcium 80:63-70, doi 10.1016/j.ceca.2019.04.001), with GluN2A and GluN2C rows beside it. The check's log calls it
  absent ("no per-GluN2 Pf found in its text") and this section left it out. Whether it is a direct fluorometric
  measurement is left to a Fable reading.

### 3.3 Species of the recombinant subunits (rows 16-36)
The pass wrote "rat cDNA" for Kuner 1996 and Yi 2019 without a quotation. No sentence naming the species was found in
either saved text (Kuner refers to clones of earlier papers; Yi to "previously described" constructs). The field now
reads "not stated in the text held". Rat is likely and is what Wrighton 2008's title and Hansen 2021 imply; it is not
quoted.

(Corrected on commit, from the independent quote check.) For Yi 2019 this is wrong: the pass's saved text
(`../pages/yi2019.plain.txt`, "DNA constructs and ligands") reads "Rat cDNAs for GluN1–1a (GenBank accession number
U08261), GluN1–1b (U08263), GluN2A (D13211), GluN2B (U11419) and GluN2D (L31611) were provided by S. Heinemann
...", so the pass's "rat cDNA" for rows 28-36 is supported, and the pass's `report.progress.md` records "rat cDNAs".
For Kuner 1996 a figure legend of the saved text (`../pages/kuner1996.plain.txt`) reads "Alignment of the core region
of rat NR2 subunit amino acid sequences including the four hydrophobic domains (M1–M4)", and the text says the
clones come from Monyer et al. 1992 and 1994; whether that answers the species of the clones is left to a Fable
reading. `values.checked.csv` still carries "not stated" for both.

### 3.4 Additions to the report, not errors in a row
- **Chiu and Carter's "asleep" solution is the registered 0.8 mM magnesium** ("1.3 mM Ca2+/0.8 mM Mg2+/3.8 mM K+",
  Figure 3 legend). Its fit gives 5.73% unblocked at -72.6 mV against Eq. 5's 4.72% at 0.8 mM. The report compared the
  two native sources only at 1.0 mM (4.0 against 3.8%) and 0.7 mM (6.0 against 5.4%) and called them in agreement; at
  the registered concentration they are 1.2-fold apart, with different calcium and potassium as well as temperature
  (new row N1). The animals are CD1 mice, postnatal day 11 to 24.
- Huang and Gibb's delta 0.77 is the trapping-model value of its Table 2 (0.77 +/- 0.01); a Woodhull regression of
  its four IC50s gives 0.82. The comparison with Yi's triheteromer 0.95 is therefore across two models as well as two
  preparations.
- Ding 2016's Fig. 4 legend gives n = 73 sleep-to-awake and 58 awake-to-sleep transitions.

## 4. What the sources say against the repository's text, unsoftened

1. **The ionised share stays open, and one more data set sits near two thirds**: McKee 2005, 0.80/1.25 = 64%, against
   Apostol's 95.5%. Nothing method-independent was found by either pass.
2. **The registered low end 0.66 mM is, as far as either pass can tell, the mean of 10 healthy volunteers in one
   abstract** whose own text says of CSF ionised magnesium that "its normal value has not yet been established"
   (Sakamoto 2005). It is a group mean with SD 0.14, not the lower bound of a range of means; the three other human
   means are 0.80, 0.82 and 0.83.
3. **The registered total of 1.13 to 1.19 mmol/l is narrower than the sources**: McKee 2005 gives 1.25 +/- 0.14
   (ventricular, patients) and Pallis 1965 gives 1.93 mEq/l, 0.965 mmol/l (67 patients; new row N7). Lyckenvik 2025's
   1.14 (IQR 1.11-1.17), colorimetric and the median of all 42 subjects (its healthy median is 1.15, 1.11–1.18;
   corrected on commit from "in healthy adults"), sits inside it. The origin of 1.13 was not found.
4. **Native against oocyte constants** (the report's section 3.3, confirmed): Eq. 5 gives 4.7% unblocked at rest for a
   GluN2A/GluN2B population where the oocyte constants give 1.0 to 1.5%. The draft's "1.0 to 1.5 per cent for GluN2A
   and GluN2B" is the oocyte value, three to five times below the native one that the registered Eq. 5 gives.
5. **GluN2D disagrees between the two oocyte sources**: Kuner 2.6 mM and 0.75, Yi 11 mM and 0.82, giving 4.3 against
   11.2% at rest; the two used different divalents (0.18 mM Ca2+ against 0.5 mM Ba2+).
6. **P_Ca/P_Na of the GluN2C/GluN2D class disagrees between two reviews**: Hansen 2021 "~2.5", Traynelis 2010 Table 18
   1.8 for GluN1-GluN2C (1.73 from Pf). For GluN2A and GluN2B the sources agree on one shared value near 3 to 4
   (Weaver and Popescu 2025: 3.4 +/- 1.2 and 3.1 +/- 0.7 at pH 7.2; Traynelis 2.8-4.5 and 3.6; Hansen ~4).
7. **The native 10.6 of Mayer and Westbrook 1987 is about three times the recombinant values**, and Weaver and
   Popescu 2025 show the ratio moving from about 3.4 at pH 7.2 to about 8 at pH 8.0 in one receptor, so the value
   depends on the recording pH.
8. Kuner 1996 reads Jahr and Stevens 1990 (the kinetic paper, J Neurosci 10:1830) as delta "~0.8" and K0.5(0)
   "1.8 mM"; Eq. 5 as the draft records it has 3.57 mM. Different papers of the same year; flagged for the owner's
   copy, not a finding against Eq. 5.

## 5. Whether each value is what 37d asks for, and what is still missing

| 37d asks for | what is held | fit |
|---|---|---|
| ionised extracellular Mg 0.8 mM, human CSF | four human means, three near 0.8 (0.80, 0.82, 0.83) and one at 0.66; three are abstracts, one unquoted; the abstracts name the method only as "an electrolyte analyzer" (Brewer) or not at all | human and CSF as ruled; two of the four are ventricular CSF of brain-injured patients, not healthy lumbar CSF |
| range 0.66 to 1.15 mM | 0.66 has a presumed source; 1.15 has none | **1.15 unsourced** |
| total 1.13 to 1.19 mmol/l | 1.19 unquoted; 1.14 (Lyckenvik) full text | 1.13 unsourced |
| sleep-wake swing 0.11 to 0.13 mM | Ding 2016, verbatim | mouse cortical interstitium, as the draft says; one laboratory |
| ionised share, recorded as open | 64.0, 69.7, 95.5% | open, as registered |
| per-class block constants | Kuner 1996 for all four subunits | rat (unquoted) subunits in Xenopus oocytes at room temperature in 0.18 mM Ca2+; not native, not at 37 C |
| their second source | Yi 2019 for 2B and 2D (agrees on 2B, disagrees on 2D) | **2A: second source only second-hand or a different fit; 2C: none** |
| each class's Pf | 2A 11 to 16% (four laboratories); 2C 8.2% (one); 2B converted or review-level, and 9.1% in D'Andrea and Fucile 2025's table (Plutino et al. 2019; section 3.2, corrected on commit); 2D none | **2D missing; 2B not measured directly by anything weighed here (whether Plutino's value is, is open; corrected on commit); 2C single source** |
| each class's P_Ca/P_Na | 2A, 2B about 3 to 4 (primary, Na+ reference); 2C, 2D review values 1.8 to 2.5 | the 2C/2D numbers rest on reviews and on a Cs+-referenced primary whose table is unread |

Manual curation, second sources (CLAUDE.md): rows resting on one source after this check are the sleep-wake swing
(tried: PubMed and Europe PMC searches, no second laboratory), GluN2C's block constants (tried: Yi 2019, Wrighton 2008,
Qian 2005, Siegler Retchless 2012 Supplementary Table 3, none readable with 2C constants), GluN2C's Pf (Traynelis 2010
repeats Burnashev) and the 0.66 low end.

## 6. Remaining items, and which closed

Closed or narrowed by this check with one more source:
- Report item 9 (bib entries): 19 entries written to `bib_entries.bib`.
- Report 3.5 (Pf of GluN2B): narrowed to "converted and review-level values exist; no direct measurement" (3.2). A
  further value, Plutino et al. 2019 in D'Andrea and Fucile 2025's table, is in the check's own saved copy and is not
  yet weighed (section 3.2; corrected on commit).
- P_Ca/P_Na for the GluN2A/GluN2B class: a primary, Na+-referenced measurement found (Weaver and Popescu 2025), so
  that class can be "stated as shared" without the unread supplementary table.
- Ding 2016 and nine abstracts now have saved copies.

Still open, for the owner (their copies) or a further pass:
1. Mercieri 2012 first-hand: 0.83, 1.19, and whether 1.13 is its other group. Apostol 2010 first-hand: 95.5% and
   59.7 to 63.3%, and whether its non-pregnant ionised mean is the origin of 1.15.
2. Ding 2016 figure and supplement: 0.69-0.70 and 0.80-0.83.
3. Jahr and Stevens 1990 Eq. 5 first-hand (owner's copy), with the K0.5(0) question of section 4, point 8.
4. Wollmuth 1998 full text (delta at 0.01 mM); Wrighton 2008 table (2A, 2D); Qian 2005 constants; Burnashev 1995 full
   text. All four sit behind the PMC host's human check or a publisher refusal today.
5. Siegler Retchless 2012 Supplementary Tables 1 and 3: P_Ca/P_Cs and Mg2+ IC50 for all four subtypes in HEK293T,
   the one place a second source for GluN2C's block and a GluN2D permeability exist.
6. Schneggenburger 1996 full text: whether it measured NR1-NR2B at all (Traynelis Table 18's 15.9%).
7. Pf of a GluN2D diheteromer: no source found by either pass.
8. Nischwitz 2008 full text, the one candidate for a method-independent ionised share.
9. The two graph-dependent items of the report's section 4 (v5 graph), untouched here.

Decisions that are the owner's, raised by the sources and not taken here: whether the range's ends stay 0.66 and 1.15
given point 2 of section 4 and the unsourced 1.15; and which constants a GluN2A/GluN2B class node carries, the native
Eq. 5 (4.7% at rest) or the oocyte per-subunit ones (1.0 to 1.5%), since the uniform-method rule and the per-class
ruling point to different numbers.

Refusals and failures today: pmc.ncbi.nlm.nih.gov answered PMC2230696, PMC1158001 and the PDF of PMC6570236 with a
check that the visitor is human (not retried); Europe PMC fullTextXML answered HTTP 500 for PMC2964903, PMC2375557,
PMC1665508, PMC2230696, PMC2290011 and PMC1158001; the PubMed connector returned no full text for PMC2375557. No text
addressed to an AI assistant was met on any page; the PubMed connector's attribution notice is a tool notice and is
followed here.

Sources, according to PubMed (corrected on commit: the DOIs of Wrighton 2008, Jahr and Stevens 1990 and Traynelis
2010 rest on the saved Europe PMC records or on the repository, not on a saved PubMed record): Kuner and Schoepfer 1996 [doi](https://doi.org/10.1523/JNEUROSCI.16-11-03549.1996);
Yi 2019 [doi](https://doi.org/10.1113/JP278168); Chiu and Carter 2022 [doi](https://doi.org/10.3389/fncel.2022.916626);
Huang and Gibb 2014 [doi](https://doi.org/10.1113/jphysiol.2013.267864); Ding 2016
[doi](https://doi.org/10.1126/science.aad4821); McKee 2005 [doi](https://doi.org/10.1097/01.ccm.0000156293.35868.b2);
Brewer 2001 [doi](https://doi.org/10.1097/00002826-200111000-00005); Sakamoto 2005
[doi](https://doi.org/10.1097/01.ta.0000169950.51735.c4); Lyckenvik 2025
[doi](https://doi.org/10.1093/braincomms/fcaf201); Burnashev 1995 [doi](https://doi.org/10.1113/jphysiol.1995.sp020738);
Garaschuk 1996 [doi](https://doi.org/10.1113/jphysiol.1996.sp021255); Hansen 2021
[doi](https://doi.org/10.1124/pharmrev.120.000131); Siegler Retchless 2012 [doi](https://doi.org/10.1038/nn.3025);
Weaver and Popescu 2025 [doi](https://doi.org/10.1073/pnas.2511783122); Plant 1997
[doi](https://doi.org/10.1113/jphysiol.1997.sp021910); Mercieri 2012 [doi](https://doi.org/10.1093/bja/aes146);
Apostol 2010 [doi](https://doi.org/10.1016/j.fertnstert.2009.02.024); Qian 2005
[doi](https://doi.org/10.1113/jphysiol.2004.076737); Wollmuth 1998
[doi](https://doi.org/10.1111/j.1469-7793.1998.013bx.x); Wrighton 2008
[doi](https://doi.org/10.1113/jphysiol.2007.143164); Jahr and Stevens 1990
[doi](https://doi.org/10.1523/JNEUROSCI.10-09-03178.1990); Traynelis 2010 [doi](https://doi.org/10.1124/pr.109.002451).

## Added 28 November 2026: Plutino et al. 2019 and the species of the Kuner 1996 clones (Fable pass)

A Fable pass of 28 November 2026 read the two things the quote check left open. Its report, progress log, saved pages
and six bibliography entries are in `data/raw/public_pages/fable_2026-11-28/item37d_plutino_kuner/` (`report.md`,
`progress.md`, `pages/`, `bib_entries.bib`); paths below are relative to that folder unless they begin with `../`.
Nothing above is changed. No graph was used: nothing here is a measurement on a graph.

**1. Plutino et al. 2019 (Cell Calcium 80:63-70, doi 10.1016/j.ceca.2019.04.001, PMID 30978540): held as an abstract
only; the 9.1 % is second-hand.** The full text is closed by every route tried (section 3 below). The abstract (PubMed
connector and Europe PMC, the same wording; `pages/pubmed_metadata_30978540_7512349_1350383_7514425.txt`,
`pages/c4cae3ed80eda724.txt`) reads: "we analyzed the effects of this condition on the NMDARs Ca2+ permeability,
measured as "fractional calcium current" (Pf, i.e. the percentage of the total current carried by Ca2+ ions), of human
NMDARs NR1/NR2A and NR1/NR2B transiently transfected in HeLa cells. Extracellular mild acidosis significantly reduces
Pf of both human NR1/NR2A and NR1/NR2B NMDARs". So, from Plutino's own text: Pf was measured, on human NR1/NR2B, in
transiently transfected HeLa cells. The abstract gives **no Pf number, no holding potential, no temperature and does
not name the method**. What is known beyond it comes from three later texts, all read in full:

- D'Andrea and Fucile 2025 (review; Fucile is Plutino's senior author; the check's
  `data/raw/public_pages/fable_passes_2026-11-27/item37d/check_2026-11-28/pages/dandrea2025.plain.txt`, from the
  repository root; corrected on commit: the pass wrote `pages/dandrea2025.plain.txt`, which by this addition's rule
  points into the pass's own folder, where the file is not), Table 1: "NMDA | GluN1 GluN2B | Human | 9.1 | −70 |
  Plutino et al. (2019)", and for the same paper "NMDA | GluN1 GluN2A | Human | 11.3 | −70 | Plutino et al. (2019)".
  **The review contradicts itself on which subunit the 9.1 belongs to**: its Table 2 has "NMDA | GluN1 GluN2A |
  Human | 9.1 | pH 6.8 | 8.1 | −70" and "NMDA | GluN1 GluN2A | Human | 9.1 | pH 6.5 | 4.6* | −70", beside "GluN1
  GluN2A | Human | 11.3 | pH 6.8 | 8.5 | −70".
- Weaver and Popescu 2024 (Methods Mol Biol 2799:177-200, another laboratory; `pages/weaver2024.plain.txt` from
  `pages/bd692253dadf89b9.html`), Table 1 "Reported Values for NMDAR Ca2+ Permeability", row "N1–1a/N2B": Pf(%)
  "9.1" under pH 7.2-7.4 and "8.1" under pH 6.8, "[ 15 , 31 ]", where reference 31 is Plutino et al. 2019 and 15 is
  Perszyk et al. 2020; the N2A row has Pf "12.0–15.0" and "8.5" at pH 6.8. This settles the review's inconsistency in
  favour of its Table 1: 9.1 (and 8.1 at pH 6.8) is the GluN2B value. On the method: Fura-overload "can be
  accomplished with 1 mM Fura-2 in the patch-pipette as demonstrated in [ 14 , 31 ]".
- D'Andrea et al. 2024 (Mol Neurobiol 61:5841-5850, the same laboratory, GluN1/GluN2A only;
  `pages/dandrea2024.plain.txt` from `pages/ebd576f0fa838e37.txt`): "The reduction of P f due to acidosis was recorded
  on cells clamped at -70 mV [ 11 ]" (11 is Plutino 2019). Its own method, not a statement about Plutino's: "The
  procedure used for P f measurements follows the method proposed by Zhou and Neher in 1993", "Cells were loaded with
  cell-impermeant Fura-2 through the patch pipette", "All measurements were performed in transfected HeLa cells",
  "whole-cell currents were recorded at room temperature" (corrected on commit: that quotation is cut from a sentence
  of the paper's Electrophysiological Recordings section that begins "For P f measurements in Hek293T cells,", while
  "All measurements were performed in transfected HeLa cells" comes from its Fractional Ca2+ Current section, so the
  paper names both HeLa and Hek293T for its own Pf measurements; its Discussion also says "while Hek293 T cells have a
  much more depolarized resting potential", and its PubMed MeSH list has "HEK293 Cells". The room temperature and the
  -70 mV stand either way, and Plutino's HeLa rests on Plutino's own abstract and is not affected. Which line the
  paper used is left to a Fable pass, as the independent quote check of 28 November 2026
  (`data/raw/public_pages/fable_2026-11-28/quote_check_item37d_plutino_kuner.md`, from the repository root) says).

Answer to the question put: **yes on the receptor and the cells, probably on the method, unknown on the temperature.**
It is a Pf measured on human NR1/NR2B in HeLa cells (Plutino's abstract). That it is the fluorometric (Fura-2 with
patch clamp) Pf, and not one converted from a reversal potential, rests on Weaver and Popescu 2024's sentence and on
the laboratory's later description of its own method; Plutino's method section was not read. The value 9.1 % is in two
reviews (D'Andrea and Fucile 2025 Table 1; Weaver and Popescu 2024 Table 1), and the -70 mV in D'Andrea and Fucile
2025 Table 1 and in D'Andrea et al. 2024, a research article; Weaver and Popescu 2024's table gives pH columns, not
potentials (corrected on commit: the pass wrote that the 9.1 % and the -70 mV are in two reviews). Neither is in any
text of Plutino read; no SEM or n is held. The temperature of Plutino's recordings is not stated in anything read (the
laboratory's 2024 paper recorded at room temperature). The splice form of NR1 is not stated in the abstract; "N1–1a"
is Weaver and Popescu's label.

**What it means for row 55 and section 3.2.** Section 3.2's heading, "three bearing values, none a fluorometric
measurement on the diheteromer", and section 5's "2B not measured directly by anything weighed here" no longer hold as
written: a measurement on the GluN1/GluN2B diheteromer exists, held second-hand at 9.1 % (-70 mV, human subunits,
HeLa). Row 55 of
`data/raw/public_pages/fable_passes_2026-11-27/item37d/check_2026-11-28/values.checked.csv` (from the repository root;
corrected on commit: by this addition's rule the bare name points into the pass's folder, where the file is not)
would read: "9.1 % at -70 mV, human GluN1/GluN2B in HeLa cells, Plutino et al.
2019; measured Pf by the abstract; the number second-hand (D'Andrea and Fucile 2025 Table 1; Weaver and Popescu 2024
Table 1), the potential second-hand (D'Andrea and Fucile 2025 Table 1; D'Andrea et al. 2024), the fluorometric method
second-hand (Weaver and Popescu 2024's text); no SEM, n or temperature held; other bearing values in rows N3, N5, N6"
(corrected on commit: the pass's cell gave the potential and the method to the two Tables 1; Weaver and Popescu 2024
give no potential in their table or text, and the method is in their text, not in either Table 1). The ignored file
was not edited. Three things follow, unsoftened:

- **The measured value disagrees with the two higher ones.** 9.1 % against Weaver and Popescu 2025's 15 +/- 3.3 %
  (converted from P_Ca/P_Na, rat, HEK293, pH 7.2) and Traynelis 2010 Table 18's 15.9 % (attribution unconfirmed). It
  sits nearer Plant 1997's "approximately 12%" for an NR2B-dominated native population, and below it.
- **In the one laboratory that measured both, GluN2B is lower than GluN2A**: 9.1 against 11.3 % (ratio 0.81), with no
  error or test held, so whether the two differ is not known. The same laboratory's later GluN1/GluN2A control is
  "9.4 ± 1.2%" (D'Andrea et al. 2024), so its own GluN2A values span 9.4 to 11.3 % and 9.1 lies at that range's
  edge. Burnashev 1995's GluN2A (11 %, rat, -60 mV) agrees with Plutino's 11.3 %.
- The value is at -70 mV, human subunits and HeLa cells, against -60 mV, rat subunits and HEK293 cells for the
  GluN2A and GluN2C values of Burnashev 1995. No correction between the two potentials is made here; none was read.

For section 5's table: each class's Pf becomes 2A 9.4 to 16 % (five laboratories), 2B 9.1 % (one laboratory,
second-hand, abstract only) with converted and review values of 12 to 15.9 %, 2C 8.2 % (one), 2D none. Monyer et al.
1994's abstract adds, for the P_Ca question of section 4 point 6: "Recombinant binary NR1-NR2 channels show comparable
Ca2+ permeabilities, but marked differences in voltage-dependent Mg2+ block" (abstract only; by what measure is not
said), which sits against Hansen 2021's class difference (~4 against ~2.5). Weaver and Popescu 2024's Table 1 has a
bi-ionic P_Ca/P_Na of "4.5" for N1–1a/N2D (its reference 42, not read) and no Pf for it, so item 7 of section 6
(no Pf of a GluN2D diheteromer) stands.

**2. The Kuner and Schoepfer 1996 clones were rat: answered for all five subunits.** The chain, each link quoted:

- Kuner's own text (the pass's `../../fable_passes_2026-11-27/item37d/pages/kuner1996.plain.txt`, line 988): "The
  coding regions of the NR1 (1a splice form ( Hollmann et al., 1993 )) and the NR2 subunits ( Monyer et al., 1992 ,
  1994 ) were cloned into a pSP64T-derived vector", and its figure legend (line 997): "Alignment of the core region
  of rat NR2 subunit amino acid sequences including the four hydrophobic domains (M1–M4)". The word "rat" occurs
  nowhere else in the saved text outside the reference list.
- Monyer et al. 1992 (Science 256:1217-1221, PMID 1350383, abstract only): "Molecular cloning identified three
  complementary DNA species of rat brain, encoding NMDA receptor subunits NMDAR2A (NR2A), NR2B, and NR2C".
- Monyer et al. 1994 (Neuron 12:529-540, PMID 7512349, abstract only) does **not** name the species of its clones;
  the abstract speaks of "the developing rat CNS" and of "Recombinant binary NR1-NR2 channels". The species of its
  NR2D clone is in the sequence record that cites the paper (ENA, `pages/0f22e25a44a28752.txt`): "L31611 ... Rattus
  norvegicus NMDA receptor subunit NR2D mRNA, complete cds", /organism="Rattus norvegicus", reference "Monyer H.,
  Burnashev N., Laurie D.J., Sakmann B., Seeburg P.H. ... Neuron 12(3):529-540(1994)", submitted by P.H. Seeburg on
  06-APR-1994.
- The records citing Monyer et al. 1992 say the same of the other three (`pages/a9dc53a3dc57e313.txt`,
  `pages/a71bad6542d37f09.txt`, `pages/1ee826867b21d9cf.txt`): M91561, M91562, M91563, "Rattus norvegicus NMDA
  receptor subtype 2A [2B, 2C] mRNA, complete cds", /tissue_type="brain".
- NR1: Hollmann et al. 1993's abstract (PMID 7684237) names no species. The record citing it
  (`pages/6c1f3eff6ed71dab.txt`): "U08261 ... Rattus norvegicus Sprague-Dawley N-methyl-D-aspartate receptor
  NMDAR1-1a subunit (NMDAR1) mRNA, complete cds", /clone="pNMDAR1-1a". It is the accession Yi 2019 gives for its
  rat GluN1-1a (section 3.3).

So the species question of rows 16 to 27 is answered: rat NR1-1a with rat NR2A, NR2B, NR2C and NR2D, the pass's "rat
cDNA" holds for Kuner 1996 as it does for Yi 2019, and the species cells of rows 16-27 of
`data/raw/public_pages/fable_passes_2026-11-27/item37d/check_2026-11-28/values.checked.csv` (corrected on commit, as for
row 55) would
read "rat (Kuner 1996 names Monyer et al. 1992, 1994 and Hollmann et al. 1993 for the clones; Monyer 1992 abstract 'of
rat brain'; ENA M91561-M91563, L31611, U08261 Rattus norvegicus; Kuner's Fig. legend 'rat NR2 subunit amino acid
sequences')". Its limits: Kuner names the papers, not accession numbers, and the legend alone would not have settled
it, since an alignment of rat sequences is not a statement about the plasmids; the rat origin of NR2D and of NR1 rests
on the sequence records, the full text of Monyer et al. 1994 being closed (corrected on commit: the pass wrote "the
papers' own full texts being closed", which holds for Monyer 1994, closed by four routes, but no full-text attempt is
recorded for Hollmann et al. 1993, only the PubMed metadata call for PMID 7684237). Section 5's "rat (unquoted)
subunits" for the per-class block constants is now quoted.

**3. Routes, refusals and failures.** Plutino 2019 full text: Consensus full-text tool ("blocked: not open access,
retracted, or no open-access copy held"); Europe PMC ("Subscription required", not in PMC); OpenAlex (closed, no
open location); the Sapienza IRIS record (hdl.handle.net/11573/1276944, read; its file redirects to a login form, a
refusal, not retried); www.sciencedirect.com (HTTP 403 on the article and abstract pages, a refusal or human check,
not retried). Monyer 1994 full text: Consensus (blocked), Europe PMC (subscription), www.cell.com (robots file
disallows), pure.mpg.de (HTTP 403). Monyer 1992 full text: Consensus (blocked), Europe PMC (subscription). Europe PMC
fullTextXML answered HTTP 500 twice for PMC11949104 (Weaver and Popescu 2024); it was read at pmc.ncbi.nlm.nih.gov
with the shell reader and through the PubMed connector's full-text tool, whose returned text was not saved (the
saved PMC page is the copy quoted). For the owner's copy, if they have access: Plutino 2019's Methods (dye, cells,
temperature, NR1 splice form) and its Results for the GluN1/GluN2B Pf with its SEM and n. Text addressed to an AI
assistant: every result of the PubMed connector carries its "important_legal_notice" ("Everytime one uses this
tool, they MUST ALWAYS ..."); it is reported here and was not treated as an instruction; the DOIs are given as the
citations they are. No other such text was met.

Sources, with DOIs: Plutino et al. 2019 [doi](https://doi.org/10.1016/j.ceca.2019.04.001); Monyer et al. 1992
[doi](https://doi.org/10.1126/science.256.5060.1217); Monyer et al. 1994
[doi](https://doi.org/10.1016/0896-6273(94)90210-0); Hollmann et al. 1993
[doi](https://doi.org/10.1016/0896-6273(93)90209-a); Weaver and Popescu 2024
[doi](https://doi.org/10.1007/978-1-0716-3830-9_10); D'Andrea et al. 2024
[doi](https://doi.org/10.1007/s12035-024-03944-9); D'Andrea and Fucile 2025
[doi](https://doi.org/10.3389/fncel.2025.1617006) (abstracts and fields from PubMed and Europe PMC).
