# Do the tiers' constants match the constants a published pH-activity profile has? (the check decision 9.200 runs beside the build)

Class: record. Recorded 29 December 2026. **Nothing here is a ruling.**

Filing note. This is a Fable pass (Fable 5.2, checked at the start; no fallback) started by the session after the owner's ruling of
29 December 2026 on row 9.200, "Rule it in, check profiles beside it". It is the check that section 9 of
`ph_plateau_question_2026-12-28.md` named as the one that would overturn its recommendation. It wrote this record, its progress log
`ph_profile_check_2026-12-29.progress.md` and the draft table `configs/curated_enzyme_ph_profile_fits_draft.csv`, and edited no other
file of the repository. Nothing was committed or pushed. Scratch is under `data/raw/ph_profile_check_2026-12-29_work/`, saved pages
under `data/raw/public_pages/ph_profile_check_2026-12-29_pages/`; neither is in git. No licence was verified; the licence sentences
met are recorded in section 8. Nothing was added to `docs/references.bib`.

**What kind of claim each sentence is.** "Fitted here" means a least-squares fit made on 29 December 2026 to points this pass took
from a published figure. "Reported" means constants the paper's own authors state, taken from its text or abstract with no points
seen. "Arithmetic" means computed from the formulas of section 6 of the plateau record. **No graph release was read**; the only
project data used are the draft range table as it stood on disk, Human-GEM's `genes.tsv` (for a compartment, hence a resting pH) and
`mechanistic_pathway_learning/graph/compartment_resting_ph.py`. Runs are named by their id in the Claude Science record.

Sections 1 to 3 were written as the work began; section 0 was written last.

## 0. Answer in short

Graph: none. Nothing here was measured on a graph or with an encoder; every number is a property of a published profile and of
the draft table `configs/curated_enzyme_ph_ranges_draft.csv` as it stood on 29 December 2026.

- **The sample fell short and is not the random draw.** 68 proteins were tried (seed 20261229); a profile or the authors' own
  constants were had for 11 (16%, 95% interval 9 to 27%): 5 digitised from a figure, 6 from constants the authors report. 48 are
  `text_closed`, 4 `no_profile_found`, 5 wait on figures whose hosts answered 500, 429 or 503 all session (owed retries).
- **Do the tiers beat the default?** Not shown. On the 14 limbs where the two differ (tiers 2 and 3), the tier is closer on 8 and
  the default on 6 (57%, interval 33 to 79%); by protein 5 to 3 with one equal. Median limb error 0.35 pH units for the tier and
  0.57 for the default on those limbs. Tier 3 alone, the one with enough rows to say anything: 6 limbs to 6.
- **Tier 2's two wins are circular.** NUDT10 and NUDT11 are scored against the very figure BRENDA's levels were read from.
- **Tier 4 could not be tested by the draw.** Both tier-4 proteins reached (GCK, NTAN1) have ranges under 2.50, where tier 4 *is*
  the default. The one wide UniProt range with points (DDO, 8.3 to 12.5, scored outside the tally) favours tier 4 over the default
  (errors 0.68 / 0.14 against 1.62 / 1.09), and shows the stated range to be the top of the profile, not its half-activity span.
- **Neither assignment is accurate.** Typical limb error is about half a pH unit for both, and 1 to 1.9 units in GCK, CA2, MAOA and
  DDO. For a 0.3 shift from rest the assigned multiplier is off from the fitted one by a median factor of about 1.2 (tiers) and 1.14
  (default), worst 1.66 and 1.62; the direction of the change agrees with the fit in 7 of 11 (tiers) and 8 of 11 (default).
- **How often is a profile not a bell?** 5 of 11 (interval 21 to 72%) show only one limb in the range tested; a sixth (DDO) has two
  limbs but an alkaline fall much steeper than an ionisation. Four of 11 (15 to 65%) are plain two-limbed bells.
- **What the sample suggests but cannot establish:** the larger error is the centre, not the width; and stated ranges about 2 wide
  understate the real width (fitted 2.0 to 2.9) while ranges 4 or wider track it (3.8 for a stated 4.0; 5.0 for 6.5).

## 1. The question, and the three assignments compared

The ruled form is activity proportional to 1/(1 + 10^(pKa1 - pH) + 10^(pH - pKa2)). For each sampled protein three pairs of constants
are compared:

- **Fitted (or reported)**: the pair the published profile has.
- **Tier**: what section 6 of the plateau record would assign from the stated range. Tier 2, levels stated at both edges in BRENDA:
  the solved pair in the draft table (`bell_pka1`, `bell_pka2`). Tier 3, a BRENDA range with no level at both edges: the symmetric
  bell whose half-activity points are the stated edges. Tier 4, a UniProt optimum range: centred on the midpoint, with the larger of
  the default separation and the separation whose half-activity width equals the stated width.
- **Default**: separation 2.28 centred on the midpoint of the same stated range.

**A fact about tier 4 that shapes the whole comparison, arithmetic (run `run_7qd633bp8g0kdkx811qxn6sw3j`)**: the full width of a bell
of separation 2.28 is 2.498, so tier 4 differs from the default only when the stated UniProt width exceeds 2.50. Among the 24
enzymes of the wide-UniProt stratum that is three proteins (GPLD1 3.5, AASDHPPT 4.0, NMNAT2 3.0). **For every other UniProt range
the tier and the default are the same pair by construction**, and a profile can only say how good that shared pair is.

Errors are reported two ways: in pH units, as the absolute difference between an assigned constant and the fitted one, **only on a
limb the profile shows** (activity falling to 0.8 of the maximum or lower on that side inside the tested range, or a constant the
authors report for that side); and as the multiplier each assignment puts on activity for a shift of 0.3 pH either way from the
compartment's resting pH, which is the quantity the encoder uses.

## 2. The sample: seed, strata, order

Seed **20261229**. Each stratum's accessions were sorted and shuffled with `random.Random(f"{seed}:{stratum}")` (run
`run_48vx3f2hpgc0qnttp28pdz5g7d`; the order is saved in `sample_order.json` in the work directory). A stratum is by accession, from
`configs/curated_enzyme_ph_ranges_draft.csv`; the 11 UniProt transporters with no EC number were left out.

| Stratum | Accessions | Quota | The first of the drawn order |
|---|---|---|---|
| S1: BRENDA row with levels at both edges and a solved bell | 19 | 5 | XYLT1, SMPD3, MGAT4A, NUDT11, RNMT, PADI4, NUDT10, PADI3, IDO1, PEPD, HPSE, NUDT5, XYLT2, PRDX6, CERK, PADI1, LOX, GALC, PON3 |
| S2: BRENDA range row, no levels at both edges | 62 | 5 | GLUD2, GSTO1, SOD2, UPP1, NAGA, NAT8L, GALK2, TPP1, DDO, DHPS, AICDA, SAT1, ALOX12, MAN1B1, GCDH, FMO3, ... |
| S3: UniProt optimum range wider than 1.14, no BRENDA row | 24 | 8 (over-sampled) | GPLD1, ABHD12, PCCA, ASAH1, PLA2G2E, POLB, ACP2, GCK, NMRK1, PCCB, CTPS1, LPCAT1, ALDH1A1, ABHD6, NTAN1, CBR4, ASAH2, NUDT14, AASDHPPT, NEU3, NMNAT2, BDH2, CBR3, PLA2G2D |
| S4: UniProt optimum range of 1.14 or narrower, no BRENDA row | 44 | 3 | AKR1B1, FASN, RDH5, ENPP3, DHDDS, FPGT, MARS2, PTDSS1, ACOX1, MANBA, ... |

The rule set before any paper was opened: go down each order; a protein with no obtainable profile is recorded and the next in order
replaces it. AASDHPPT and NMNAT2 were added with certainty as a declared purposive pair, because with GPLD1 they are the only
proteins on which tier 4 and the default differ.

**The draw did not survive contact with access, and the achieved sample is not the random one.** Section 3 says why; every row of
the table carries its position in the drawn order and how it came to be taken.

## 3. Where a profile could be had, and where it could not

A profile needs the figure, and a figure was reachable by this pass on only three routes:

1. **Europe PMC's REST `supplementaryFiles?includeInlineImage=true`**, which returns the figure files of an article in the
   open-access subset. It answered 500, 502 or a timeout on most requests on 29 December and 200 on a later try for some; for an
   article outside the subset it answers "Article with id PMC2850172 is not open access one".
2. **A publisher's own image host, read through `experiments/read_public_page.py`**: `www.mdpi.com` answered 200;
   `media.springernature.com` answered 503 on every one of six tries for each of four figures (transient by the standing rule, so
   owed and not a refusal).
3. **Constants the authors report in words**, from an abstract (Europe PMC core record) or from full text served by PMC's OAI-PMH.

Closed, and respected: `www.jbc.org` (the reader: "the site's robots file disallows this address for automated readers"), which
holds the figures of every J Biol Chem paper before about 2005, none of which is in PMC; `europepmc.org` pages and its PDF renderer
(robots); `pmc.ncbi.nlm.nih.gov/articles/...` ("a refusal or a check that the visitor is human"); PMC image paths under
`www.ncbi.nlm.nih.gov/pmc/` (robots). PMC's OAI-PMH gave full text for 3 of 14 articles outside the open-access subset and HTTP 400
for the other 11; the PubMed connector's full-text tool returned no text for the one article tried (PMC2518666). EBI's FTP host was
tried as a second route to article files and gave none.

So a protein's profile was obtainable only if a paper on the human enzyme sits in the open-access subset with its figure, or if its
authors wrote their fitted constants into an abstract. **That is a selection on the journal and the year, and on authors who fit a
model; it is not a selection on the shape of the profile that I can see, but I cannot show that it is not.**

## 4. The profiles obtained

Thirteen rows on 11 proteins; the full rows, with points, how they were taken, sources and saved copies, are in
`configs/curated_enzyme_ph_profile_fits_draft.csv`. Errors are |assigned − fitted| in pH units, acid limb / alkaline limb, on limbs
seen in the data only (a limb is seen when activity falls to 0.8 of the maximum or lower on that side within the range tested, or
the authors report a constant for it). "—" is a limb not seen.

| Protein | Stratum, position | Stated range, tier | Profile | Shape | Fitted pKa1 / pKa2 (separation, width at half maximum, rms) | Tier error | Default error |
|---|---|---|---|---|---|---|---|
| NUDT11 | S1, 4 | 6.0–9.0 with levels, tier 2 | PMID 12121577 Fig. 5b, 7 points, digitised | rising only (tested to 9.0) | 7.43 / not identified (rms 0.061) | 0.06 / — | 0.32 / — |
| NUDT10 | S1, 7 | same row, tier 2 | same figure, 7 points | rising only | 7.41 / 9.51 not seen as a limb (rms 0.024) | 0.08 / — | 0.30 / — |
| SAT1 | S2, 12 | 6.7–9.1, tier 3 | PMID 17516632, authors' constants (abstract) | bell ("bell-shaped") | 7.27 / 8.87 (1.60, 2.02) | 0.45 / 0.11 | 0.51 / 0.17 |
| NAGA | S2, 5 | 4–6, tier 3 | PMID 29748462 Fig. 2, 17 points, digitised | bell, asymmetric | 3.28 / 6.04 (2.76, 2.89, rms 0.054; Gaussian 0.044) | 0.93 / 0.25 | 0.58 / 0.10 |
| DDO | S2, 9 | 6.0–12.5, tier 3 | PMID 25747990 Fig. 1A, 20 points, digitised | plateau, alkaline cliff | 7.64 / 12.63 (4.99, 5.00, rms 0.149) | 1.64 / 0.13 | 0.47 / 2.24 |
| GBA | S2, 28* | 4–6, tier 3 | PMID 3234317, authors' constants (abstract) | two ionisations ("diprotic") | 4.7 / 6.7 (2.0, 2.29) | 0.49 / 0.91 | 0.84 / 0.56 |
| CA2 | S2, 36* | 5–9, tier 3 | PMID 3126084, authors' constant (abstract), esterase activity | one ionisation, rising | 6.8–7.0 / — | 1.88 / — | 1.04 / — |
| MAOA | S2, 48* | 6.5–9.5, tier 3 | PMID 17401535, authors' constant (abstract) | one ionisation reported | 7.5 / — | 0.94 / — | 0.64 / — |
| TYMP | S2, 61* | 5–9, tier 3 | PMID 24407036, authors' constants (abstract), thymidine | two ionisations | 5.2 / 9.0 (3.8, 3.84) | 0.18 / 0.02 | 0.66 / 0.86 |
| GCK | S3, 8 | 6.0–8.0 UniProt, tier 4 = default | PMID 31388064 Fig. 1F, 17 points, digitised | bell | 7.29 / 9.71 (2.42, 2.61, rms 0.032) | 1.43 / 1.57 | same |
| NTAN1 | S3, 15 | UniProt, tier 4 = default | PMID 21375249, authors' constant (full text) | plateau from the lowest pH tested, one falling limb | — / 8.2 | — / 0.31 | same |

\* reached out of draw order, through a search of abstracts for reported constants; in each of the four the paper that reports the
constants is not the paper behind the BRENDA range, so these are independent of the stated range, unlike the two tier-2 rows.

Two further rows are kept outside the tally: TYMP with phosphate as the varied substrate (same paper; 6.1 / 7.8, where the default
is closer: 0.24 / 0.34 against 1.08 / 1.18), which shows that one enzyme has more than one profile; and DDO scored on its UniProt
range (section 0). Fits by `fitlib.fit_bell` (least squares on activity relative to the maximum, three parameters, several starts);
DDO's run is `run_fkamp8mn7pded8ha6h8405ft0z`, the tallies `run_j84a46frnbtjhma0xm0j1ax9xj` and `run_w8y2tgagrknvcr229c3gbte4dz`.

No profile of another isoform or another species was used. PMC4705992 (mouse ABHD6) was met and left unused.

## 5. The three assignments compared

Limbs seen: 17 (2 in tier 2, 12 in tier 3, 3 in tier 4).

| Set | Limbs | Tier closer | Default closer | Identical | Median error, tier | Median error, default |
|---|---|---|---|---|---|---|
| All | 17 | 8 | 6 | 3 | 0.45 | 0.58 |
| Tiers 2 and 3 | 14 | 8 (57%, interval 33–79%) | 6 | 0 | 0.35 | 0.57 |
| Tier 2 | 2 | 2 | 0 | 0 | 0.07 | 0.31 |
| Tier 3 | 12 | 6 (50%, interval 25–75%) | 6 | 0 | 0.47 | 0.61 |
| Tier 3 without DDO | 10 | 5 | 5 | 0 | 0.47 | 0.61 |
| Tier 4 | 3 | 0 | 0 | 3 | 1.43 | 1.43 |
| Digitised rows | 8 | 3 | 3 | 2 | 0.59 | 0.52 |
| Authors' constants | 9 | 5 | 3 | 1 | 0.45 | 0.64 |

By protein (mean of its seen limbs): tier closer in 5 (NUDT11, NUDT10, SAT1, TYMP, DDO), default closer in 3 (NAGA, MAOA, CA2), equal
in 1 (GBA, 0.70 each), identical by construction in 2 (GCK, NTAN1). Of the 8 that differ, 5 favour the tier (interval 31 to 86%).

**As a multiplier on activity for a shift of 0.3 from rest** (rest pH from the Human-GEM compartments of each protein, mapped by me
to the values in `mechanistic_pathway_learning/graph/compartment_resting_ph.py`; every listed compartment counted, 34 shifts): the
assigned multiplier differs from the fitted one by a median factor of 1.20 (tiers) and 1.14 (default); worst 1.66 (tier, DDO at
rest 7.0: fitted 0.55 for −0.3, tier 0.92) and 1.62 (default and tier alike, GCK at rest 6.4: fitted 1.79 for +0.3, assigned
1.11). On the 24 shifts of tiers 2 and 3 the tier is closer on 15 and the default on 9 (interval 43 to 79%), but these are not 24
independent trials: they are 9 proteins. At each protein's first-listed rest value the direction of the +0.3 change agrees with
the fit in 7 of 11 for the tiers (interval 35 to 85%) and 8 of 11 for the default (43 to 90%).

What the rows show beyond the counts:

- **The centre is the larger error.** GCK: the width is right (fitted 2.61, assigned 2.50) and both limbs are 1.5 units off, since
  the profile read peaks near pH 8.5 to 8.7 and UniProt's comment says 6.0 to 8.0. CA2 and MAOA: a single ionisation near 7
  to 7.5, where BRENDA's range edge is 5 and 6.5.
- **Tier 3 reads a narrow range too narrowly.** NAGA and GBA are both stated 4 to 6; the fitted widths at half maximum are 2.89 and
  2.29, so the default's 2.50 is nearer than tier 3's 2.0. SAT1 goes the other way (stated 2.4, fitted 2.02).
- **Tier 3 reads a wide range about rightly.** TYMP: stated 4.0, fitted 3.84. DDO: stated 6.5, fitted 5.0, where the default's 2.50
  cuts the plateau in half and misses the alkaline limb by 2.24. But DDO's acid edge in BRENDA (6.0) is where activity is 2% of
  the maximum, not 50%, and there the tier is 1.64 off.
- **An edge is not one thing.** In DDO alone, BRENDA's low edge is the foot of the profile and UniProt's low edge (8.3) its
  shoulder; the half-activity point (7.64) lies between them.

## 6. How often a profile is not a bell

Of 11 proteins: both limbs seen in 6 (55%, interval 28 to 79%); one limb only in 5 (45%, interval 21 to 72%): NUDT11 and NUDT10
(rising; not tested above 9.0), NTAN1 (flat from 6.0, the lowest pH tested, then falling), MAOA (one ionisation reported; the
abstract does not describe a fall) and CA2 (one activity-controlling group). For those five the second constant is not measured,
so "not a bell" means "not shown to be one within the pH tested", which for a shift of 0.3 from rest is the part that matters:
there the enzyme behaves as a single titration.

Of the six with two limbs, DDO is a plateau four units wide ending in a fall from 85% to 3% within a quarter unit, which no
ionisation gives; the two-constant form fits its acid limb and top and misdraws that edge (rms 0.149, the worst fit here). So 4 of
11 (36%, interval 15 to 65%) are plain two-limbed bells: SAT1, NAGA, GCK, GBA, with TYMP a fifth on its authors' constants. None
showed two peaks or a shoulder. Where both forms were fitted to points, the two-constant bell and a Gaussian fit about equally
(rms 0.054 against 0.044 for NAGA, 0.032 against 0.042 for GCK, 0.149 against 0.189 for DDO).

## 7. Works read, and what was held of each

Nothing was added to `docs/references.bib`. Saved copies are under
`data/raw/public_pages/ph_profile_check_2026-12-29_pages/` and named on each row's `sources` cell.

| Work | Held |
|---|---|
| PMID 12121577, PMC117780, BMC Biochem 3:20 (NUDT10, NUDT11) | open full text (Europe PMC XML) and Figure 5 from Europe PMC's figure archive |
| PMID 17516632, PMC2518666, Biochemistry 2007;46(24):7187-95 (SAT1) | abstract only (Europe PMC record; the PubMed connector returned no full text; per PubMed, doi 10.1021/bi700256z) |
| PMID 21375249, Biochemistry 2011;50(14):3025-33 (NTAN1) | full text through PMC OAI-PMH; no figure |
| PMID 29748462, MDPI (NAGA) | open full text (XML) and Figure 2 from the publisher's image host |
| PMID 31388064, Sci Rep 2019 (GCK) | open full text (XML) and Figure 1 from Europe PMC's figure archive |
| PMID 25747990, Biol Pharm Bull 2015;38(2):298-305 (DDO) | full text and Figure 1 from J-STAGE |
| PMID 3234317 (GBA), PMID 24407036 (TYMP), PMID 17401535 (MAOA), PMID 3126084 (CA2) | abstract only (Europe PMC record) |
| PMID 17194707, PMC2850172 (XYLT1, XYLT2) | full text through PMC OAI-PMH; Figure 3B not served |
| PMC5693660 (DHPS), PMC2193777 (AICDA), PMC2635056 (TPP1) | full text; no usable profile (section 3 and the rows) |
| PMC10894281 (RNMT), PMID 33958651 / PMC8102515 (PRDX6), PMC6691536 (FMO3), PMC8914325 and PMC11840923 (BDH2), PMID 31720353 / PMC6838535 (GALC) | open full text (XML) where served; figures not yet had |
| BRENDA literature pages for 41 literature ids | the citation and PubMed id of each (`brenda_lit.jsonl`) |

**Licence sentences met, recorded and not verified** (verification is an Opus step): BRENDA's pages, "Use of this online version of
BRENDA is free under the CC BY 4.0 license"; PMC OAI-PMH records, "This file is available for text mining. It may also be used
consistent with the principles of fair use under the copyright law." and, on PMC2850172, "This file is available to download for
the purposes of text mining, consistent with the principles of UK copyright law."; the Sci Rep and MDPI article XML carry
Creative Commons Attribution statements (MDPI: "open access article distributed under the terms and conditions of the Creative
Commons Attribution (CC BY) license"); Europe PMC's records carry a licence field ("cc by" on several). The Consensus tool was
not called. No page carried text addressed to an AI assistant.

## 8. Refusals, owed retries, and what could not be settled

- **Refusals, respected:** `www.jbc.org` (robots), `europepmc.org` article pages and PDF renderer (robots),
  `pmc.ncbi.nlm.nih.gov/articles/` (refusal or human check), PMC image paths under `www.ncbi.nlm.nih.gov/pmc/` (robots).
- **Owed retries, not refusals:** Europe PMC's figure archive (`supplementaryFiles?includeInlineImage=true`) answered 500, 502,
  timeouts and a 200 carrying "Failed: HTTP error code: 429" for PMC8914325, PMC10894281, PMC8102515, PMC11840923, PMC6691536 and
  PMC6838535; `media.springernature.com` answered 503 on every try from 05:11 to 05:47 UTC. These hold five proteins (RNMT, PRDX6,
  GALC in S1; FMO3 in S2; BDH2 in S3), three of them tier-2 rows.
- **Not a refusal, but closed:** PMC OAI-PMH answered 400 for 11 of 14 articles outside the open-access subset.
- **Could not be settled:** whether tier 2 is right where the profile is independent of BRENDA's levels (no such row); whether
  tier 4 beats the default on wide UniProt ranges (one protein, scored outside the tally); anything about S4, the narrow UniProt
  ranges (0 of 10 tried were open); whether access selected on shape.
- **Papers whose PDFs from the owner would settle most:** PMID 17194707 Fig. 3B (XYLT1, XYLT2; tier 2), PMID 16060666 (PADI4; tier
  2), PMID 12815048 (AASDHPPT, range 6 to 10), PMID 2760042 (GPLD1, the widest UniProt range drawn), the NMNAT2 paper behind its
  UniProt comment, and the J Biol Chem papers of HPSE, NUDT5 and CERK (tier 2).

## 9. The weakest point, and the check that would overturn it

**The weakest point is the sample itself.** Eleven proteins, chosen by what was open to read and by which authors printed their
constants, four of them found by searching abstracts for constants rather than by the draw. Six of the eleven rest on the
authors' own fitted constants, which I could not check against their points, and which come from a model the authors chose
(sometimes on log kcat or kcat/Km, not on relative activity at one substrate concentration, so the two are not the same
quantity; TYMP's two substrates differ by a unit). The five digitised rows carry a reading error of about 0.05 pH and 2% of
activity, small beside the errors found, but two of the five are the circular tier-2 pair. The limb rule (0.8 of the maximum)
and the mapping of compartments to rest pH are mine.

**The check that would overturn the reading "tiers do not beat the default":** the five pending figures and the tier-2 PDFs
listed above. Tier 2 has 19 rows and the tally holds none that is independent; if RNMT, PRDX6, GALC, XYLT1 and PADI4 each put the
tier within 0.2 of the fit where the default is 0.5 off, tier 2 is supported on evidence of its own and the overall count moves
to the tiers. Conversely, digitising the figures behind GBA, TYMP, MAOA and CA2, in place of their authors' constants, could move
tier 3 either way from its 6 to 6. A check of my digitising: a second reader, or the authors' tables where they exist, on NAGA and
GCK.

## 10. The session's check of this pass, on Opus (29 December 2026)

Every number below was recomputed from `configs/curated_enzyme_ph_profile_fits_draft.csv` and the saved pages, not taken from
the pass's text.

**The fits reproduce.** Refitting `activity = a / (1 + 10^(pKa1 - pH) + 10^(pH - pKa2))` to the five digitised point sets by
least squares, from three starting guesses, returns the pass's constants to two decimals in every case: NUDT11 7.44/10.64
against 7.43/10.73, NUDT10 7.41/9.52 against 7.41/9.51, NAGA 3.28/6.04, GCK 7.28/9.71 against 7.29/9.71, DDO 7.64/12.63, with
residuals 0.062, 0.024, 0.054, 0.034 and 0.148 against the pass's 0.061, 0.024, 0.054, 0.032 and 0.149.

**The tally reproduces, scored only on limbs the table marks as seen.** 11 proteins, 17 limbs seen, of which 14 belong to tiers
2 and 3: the tier is closer on 8 and the default on 6 (57%, Wilson 95% 0.33 to 0.79), median error 0.35 against 0.57. Tier 3
alone is 6 to 6, median 0.47 against 0.61. Tier 4's three limbs are identical to the default by construction. A profile shows
one limb only in 5 of 11 (Wilson 0.21 to 0.72). Scoring every limb with both errors present, extrapolated ones included, gives
10 to 6 with 3 ties, which does not change the reading.

**Every quotation is in a saved copy.** Of the 40 distinct quotations in the table, 36 are word for word in a page this pass
saved, allowing for markup; two differ only in the markup of a subscript or a Greek letter (the NUDT figure caption's "Ap5A
(100 µM)", NTAN1's "pKa of 8.2 +/- 0.06"); one ("PMC sent no full text") is the pass's own wording, not a quotation; and
AASDHPPT's "very broad pH optimum between 6 and 10, falling off markedly below" is from the 28 December reads ledger, where it
was checked against that pass's saved Consensus passage and is marked `verbatim_in_saved_copy`. The AASDHPPT row's note reads
as though the sentence were the paper's own text read here; it was read on 28 December through the Consensus tool, from a text
that is not the version of record, and its second rendering is recorded there as "none: abstract has no pH sentence".

**Pacing, from the 397 logged requests.** All but 33 answered 200; the others are 24 × 500, one × 502 and eight timeouts, which
the rules retry. By host: BRENDA 41 requests, minimum gap 8 s against its crawl delay of 2 s; PMC's OAI service 4, minimum 10 s
against a crawl delay of 1 s; `ftp.ebi.ac.uk` 5, minimum 3 s; J-STAGE 2, 19 s apart. **Europe PMC's REST service at
`www.ebi.ac.uk` took 343 requests with a median gap of 1.0 s but 17 gaps under one second, the registered pace of amendment
item 38.** The overrun is recorded here rather than smoothed over; it is the same kind of slip as the six sub-delay pairs of the
28 December pass, and no request on that host was refused.

**Licences, verified on Opus (the pass recorded and did not verify, as its brief said).**

| Work, and what was taken from it | Licence | Verified by |
|---|---|---|
| NAGA, 10.3390/md16050155, Figure 2 digitised | CC BY 4.0 | Crossref licence entry, version of record, start 2018-05-10, `https://creativecommons.org/licenses/by/4.0/` (`https://api.crossref.org/works/10.3390/md16050155`, read 29 December 2026) |
| GCK, 10.1038/s41598-019-47883-1, Figure 1F digitised | CC BY 4.0 | Crossref licence entry, version of record, start 2019-08-06 (same service, same day); the article XML also carries a Creative Commons Attribution statement |
| NUDT10 and NUDT11, 10.1186/1471-2091-3-20, Figure 5b digitised | Open access, verbatim copying and redistribution permitted | Crossref holds no licence entry; the article's own statement in the saved copy `epmc/938d5dc7f3b75bbe.txt`: "This is an Open Access article: verbatim copying and redistribution of this article are permitted in all media for any purpose, provided this notice is preserved along with the article's original URL." |
| DDO, 10.1248/bpb.b14-00690, Figure 1A digitised | **Unverified** | Crossref holds no licence entry (`https://api.crossref.org/works/10.1248/bpb.b14-00690`, read 29 December 2026 after a 429 and a wait); the saved J-STAGE page `jstage/57b9897a09daf001.html` carries no licence sentence, its text being served by script. Routes left for the owner: the journal's own terms at `https://www.jstage.jst.go.jp/article/bpb/38/2/38_b14-00690/_html/-char/en` |
| SAT1, 10.1021/bi700256z, authors' constants from the abstract | **Unverified** | Crossref holds no licence entry; only the abstract was read |
| NTAN1, Biochemistry 2011, full text through PMC's OAI service | **Unverified**; the file carries the text-mining and fair-use notice, which the 28 December check read as a mining notice and not an open licence | — |
| BRENDA literature pages | CC BY 4.0 | the page footer, verified on 28 December 2026 and recorded in `docs/data_sources.md` |

**What the session reads differently from the pass.** Nothing in the counts. One emphasis: the pass reports that a Gaussian and
the two-constant bell fit the five digitised point sets about equally, which the headline does not carry. On this evidence the
case for the bell is the mechanism, not the fit; what the sample does bear on is where the constants come from, and there it
does not support taking them from the edges of a stated range.
