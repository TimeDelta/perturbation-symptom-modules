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

## 11. Continuation of 29 December: the five pending figures

Filing note. A second Fable pass (Fable 5.2, checked at the start; no fallback), started by the session on 29 December 2026 after
the owner read sections 0 to 10 and asked to see the five before ruling: "i'd also like to see what the unread papers with those 5
figures say first". Its whole job was the five proteins section 8 left as owed retries: RNMT, PRDX6, GALC, BDH2, FMO3, in that
order. It appended this section, appended to the progress log, and updated those proteins' rows of
`configs/curated_enzyme_ph_profile_fits_draft.csv` in place; it edited nothing else, committed nothing and pushed nothing.
**Nothing here is a ruling**, and sections 0 to 10 are as they were. Graph: none, as before. This section was written protein by
protein as the work went; 11.7 to 11.9 were written last.

Kinds of claim, as in the head of this record: "fitted here" is a least-squares fit of the same three-parameter form by
`fitlib.fit_bell`, made on 29 December 2026; "reported" is the authors' own constant. The limb rule (0.8 of the maximum), the tier
and default constants and the multipliers are computed by the first pass's `fitlib.py` and `rows.py`, unchanged.

### 11.1 What opened, and how the requests were paced

Europe PMC's figure archive (`supplementaryFiles?includeInlineImage=true`), which answered 500, 502, 429 or a timeout to every
request for these articles in the morning, served them in the afternoon, most after one to four further 500s. The archives carry
more than the figures: for two of the five papers they hold **the authors' own source-data workbook**, so those profiles are the
authors' numbers and not a reading of a picture. `media.springernature.com` was not needed and was not asked again.

Pacing. Every request to `www.ebi.ac.uk` went through `cont_fetch.py` in the work folder, which keeps the time of the last
request in a lock file and waits until 1.1 s after it, or 10 s after a 429, 500, 502, 503 or timeout. The log of every request
with its gap is `cont_fetch.log`; the gaps are stated in 11.8.

### 11.2 RNMT (S1, position 5; tier 2): the authors' table of Figure 1A

Perveen et al., Sci Rep 2024;14:4509, PMID 38402266, PMC10894281. Human recombinant RNMT, 10 mM Tris–HCl, five pH values. Caption:
"RNMT activity was tested at a pH range of 7.0 to 9.0 using 10 mM Tris–HCl"; text: "The highest RNMT activity was observed in
Tris–HCl buffer at pH 7.5 (Fig. 1A)." **Not digitised**: the archive holds the workbook `41598_2024_55184_MOESM1_ESM.xlsx`, whose
block "Figure 1A" under the header "Figure 1 RNMT_Activity (%)" gives three experiments at each pH. Means, as a fraction of the
largest: 7.0: 0.74, 7.5: 1.00, 8.0: 0.85, 8.5: 0.46, 9.0: 0.50. The panel as drawn (bars, y "Activity (%)", x "pH") shows the same.

Fitted here (run `run_gd2kbb229t6gn2a50ddrdm7sbj`): **pKa1 6.58, pKa2 8.63**, separation 2.05, width at half maximum 2.32, rms
0.114 (a Gaussian 0.103). A bell by the rule. It is the weakest of the three tier-2 fits: five points for three parameters, the
acid limb resting on the one point at 7.0 (leaving out one pH at a time moves pKa1 from 6.06 to 7.01, and it is not identified
without 7.0; pKa2 moves from 8.13 to 8.97), and an alkaline side that is not smooth (0.46 at 8.5, 0.50 at 9.0).

| | pKa1 | pKa2 | error, acid | error, alkaline |
|---|---|---|---|---|
| Tier 2 (solved from 0.7 at 7.0 and 0.5 at 9.0) | 6.84 | 8.86 | 0.26 | 0.23 |
| Default (2.28 on the midpoint 8.0) | 6.86 | 9.14 | 0.28 | 0.51 |

Tier closer on both limbs. On the acid limb the two assignments are 0.02 apart, so that limb is a win in the count and no
evidence: it cannot tell them apart. On the alkaline limb the tier is closer by 0.28.

### 11.3 PRDX6 (S1, position 14; tier 2): Figure 5A, bar heights by image processing

Chowhan et al., Sci Rep 2021;11:9657, PMID 33958651, PMC8102515. Human recombinant peroxiredoxin 6; glutathione peroxidase activity,
which is the activity of BRENDA's EC 1.11.1.27 row; nine pH values in four buffers. Caption: "Effect of pH (2.0–10.0) on hPrdx6’s
glutathione peroxidase and aiPLA2 activity. (A) Plot of specific glutathione peroxidase activity (%) versus pH. The percent
specific activity of the enzyme at pH 7.0 is considered as 100%". Bar chart, y "Specific Activity (%)" 0 to 120, x "pH" 2 to 10.
The nine bars were located by colour and their heights scaled between the bars' common foot (0) and the top of the pH 7 bar (100,
the caption's normalisation); run `run_pqsk0tvwsbzrm05j1bfrqy48t4`. As a fraction of the maximum: 2: 0.06, 3: 0.07, 4: 0.08, 5:
0.10, 6: 0.37, 7: 1.00, 8: 0.91, 9: 0.66, 10: 0.60.

Fitted here (run `run_m44npvt9aszfh77t7mwzewc1tx`): **pKa1 6.02, pKa2 10.19**, separation 4.17, width 4.20, rms 0.100 (Gaussian
0.107). A bell by the rule, and a poor one: activity steps from 0.37 at pH 6 to 1.00 at pH 7, steeper than one ionisation gives
near its pKa, and does not go to zero below (0.06 to 0.10 at pH 2 to 5). The authors read the step as a change of oligomer: "In
the pH range (pH 6.0–10.0) hPrdx6 exists as dimer and possess glutathione peroxidase activity, while the appearance of tetrameric
species in the acidic pH conditions (pH 3–5) coincided with the disappearance of peroxidase and appearance of aiPLA2 activity".
pKa1 is stable (5.68 to 6.19 leaving one bar out). pKa2 rests on the last bar: activity is still 0.60 at pH 10, the highest
tested, and without that bar the fit gives 9.19.

| | pKa1 | pKa2 | error, acid | error, alkaline |
|---|---|---|---|---|
| Tier 2 (solved from 0.4 at 6.0 and 0.6 at 10.0) | 6.19 | 10.15 | 0.17 | 0.04 |
| Default (2.28 on the midpoint 8.0) | 6.86 | 9.14 | 0.84 | 1.05 |

Tier closer on both limbs, by 0.67 and 1.01. The profile is 4.2 wide and the default's bell is 2.5 wide.

**One protein, two profiles.** Panel B of the same figure is the same protein's phospholipase A2 activity, which peaks at pH 4
(fitted 2.72 / 4.82, rms 0.037) where the peroxidase activity is at its floor. It is not the activity of the BRENDA row and is
recorded on the row, not scored. Human-GEM lists PRDX6 in the cytosol and the lysosome; the peroxidase bell says nearly nothing
true about the lysosomal activity.

### 11.4 GALC (S1, position 18; tier 2): Figure 2A, points by image processing

Ullal et al., Pract Lab Med 2020;18:e00141, PMID 31720353, PMC6838535 (section 7 and the earlier row called it J Biol Chem; the
fields here are from the saved XML). Caption: "Optimal pH for GALC enzyme activity. Extracts from 9 punches from presumed normal DBS
(3.2 mm each) were pooled and used as GALC enzyme source. The enzyme activity was measured at pH 3.4, 3.7, 4.0, 4.3, 4.6, 4.9, 5.2,
and 5.5. The figure shows mean activity of eight replicates with error bars indicating the standard deviation from the mean." Line
plot, y "GALC activity (μmol/l/h)" 0.0 to 2.5, x "pH" 3 to 6. The eight markers were located by image processing and the y axis
calibrated on its six tick marks (run `run_5fwr1fp7ynryje83dfv2vns1p6`); the markers fall on the caption's pH values to within
0.004. As a fraction of the maximum: 3.4: 0.40, 3.7: 0.67, 4.0: 0.99, 4.3: 1.00, 4.6: 0.86, 4.9: 0.61, 5.2: 0.45, 5.5: 0.44. The
text gives one check on the reading: "1.45 μmol/l/h at pH 4.7 vs 2.0 μmol/l/h at pH 4.3"; read here, 1.93 at 4.3, and 1.67 and
1.18 on either side of 4.7.

Fitted here (run `run_s17fcbh8ahgt75e88w8pr9aekz`): **pKa1 3.79, pKa2 4.82**, separation 1.03, width 1.71, rms 0.078 (Gaussian
0.083). A bell, and a narrow one; stable leaving one point out (pKa1 3.65 to 3.95, pKa2 4.60 to 4.91). The alkaline side flattens
at 0.44 to 0.45 instead of falling on, which the form misses.

| | pKa1 | pKa2 | error, acid | error, alkaline |
|---|---|---|---|---|
| Tier 2 (solved from 0.7 at 3.7 and 0.65 at 4.9) | 3.85 | 4.69 | 0.06 | 0.13 |
| Default (2.28 on the midpoint 4.3) | 3.16 | 5.44 | 0.63 | 0.62 |

Tier closer on both limbs, by 0.57 and 0.49.

**Method-dependent.** The enzyme source is a crude extract of dried blood spots, incubated 17 h with a synthetic substrate and
bile salt; it is human, but the profile includes the enzyme's stability over 17 h. The UniProt comment for the accession ("Optimum
pH is 4.0-4.4.", from another paper) agrees with the top of this profile.


### 11.5 BDH2 (S3, position 22; tier 4, equal to the default): Figure 6B, and a second profile from the 2025 paper's text

**First profile, digitised.** Kwiatkowski et al., J Biol Chem 2022;298(3):101708, PMID 35150746, PMC8914325, one of the two papers
UniProt's comment cites. Human recombinant enzyme, reduction of 4-oxo-L-proline with NADH. Caption: "Effect of the pH on the
activity of the recombinant rat and human BDH2. The activity of (A) rat and (B) human enzyme was followed spectrophotometrically
by measuring the conversion of NADH into NAD+ (λ = 340 nm)."; "Eighty millimolar sodium phosphate buffer was used for the lower pH
values, and 50 mM Tris–HCl was used for higher pH values." Line plot, y "BDH2 activity (μmol min-1 mg-1 protein)", x "pH" 5.0 to
9.5. Panel B (human) only; panel A is the rat enzyme and was not used. Nine markers located by image processing, y calibrated on
four tick marks (run `run_9mbeje6y187a1sma2dmrctjnny`). As a fraction of the maximum: 5.5: 0.29, 6.0: 0.72, 6.5: 1.00, 7.0: 0.99,
7.5: 0.88, 8.0: 0.85 (phosphate) and 0.76 (Tris), 8.5: 0.79, 9.0: 0.88. The archive's workbook holds proteomics tables, not
these data.

Fitted here (run `run_6adwjqn1n6z5w8g39tnrxjqbaf`): **pKa1 5.59**; pKa2 9.93, which is outside the range tested and not
identified (rms 0.105). On the phosphate points alone, 5.80 and monotone rising. **One limb only**: activity rises to its maximum
by pH 6.5 and stays at 0.76 to 0.88 of it to pH 9.0, as the text says ("the human enzyme exhibited the highest activity in the pH
range from 6.5 to 7.0, with only a slight decrease in higher pH values").

A judgement of this pass, recorded as one: the limb rule applied to the pooled points calls the alkaline limb seen, since the Tris
point at pH 8.0 is 0.76 of the maximum. The row marks it **not seen**, for the reason the caption gives ("The activity of both
recombinant enzymes was slightly lower in the Tris–HCl buffer compared with sodium phosphate buffer at pH = 8.0"): the drop is
between two buffers at one pH, and within Tris activity rises from 8.0 to 9.0. Tier 4 equals the default here, so the judgement
moves no limb between the tier's column and the default's; it moves one limb out of the "identical" column.

**The stated range is for another substrate.** The row's range, 7.5 to 9.0, is UniProt's "with (R)-3-hydroxybutanoate", and the 28
December ledger found 7.5 and 9.0 to be the two buffers of a kinetic table, not a measured optimum. This profile is with
4-oxo-L-proline, which the paper's title names as the enzyme's activity and for which the same comment says 6.5 to 7.0.

| Scored against | Assigned pKa1 / pKa2 (tier 4 = default) | Error on the acid limb |
|---|---|---|
| 7.5 to 9.0, the row as the table holds it | 7.11 / 9.39 | 1.52 |
| 6.5 to 7.0, the same substrate (outside the tally) | 5.61 / 7.89 | 0.02 |

Against the row as held, the assignment puts the enzyme at half activity at pH 7.1, where it is measured at its maximum; at rest
pH 7.2 it gives a multiplier of 0.69 for a shift of −0.3 where the fit gives 0.98. Against the same-substrate range the acid
constant is right and the assignment adds a fall at 7.9 that the figure does not show.

**Second profile, reported.** Pečaver et al., Biochemistry 2025;64(4):860, PMID 39883584, PMC11840923, full text saved; not a paper
UniProt cites. Same enzyme and substrate, composite buffer, pH 6.0 to 9.0, but the profile is of kcat/KM: "The kcat/KM4OLP profile
was bell-shaped; the best fit of the data to eq 2 indicated one group with an apparent pKa of 7.3 ± 0.2 (value ± fitting error)
must be deprotonated [...] while another group with an apparent pKa of 8.7 ± 0.2 (value ± fitting error) must be protonated. The
latter value must be considered with caution because there are not enough data points to define precisely the slope on the basic
limb". And of kcat: "neither acidic nor basic limb is well-defined in the pH range employed". Reported: **7.3 / 8.7** on kcat/KM
(separation 1.4, width 1.9). Its Figure 2B arrived after the row was written and was looked at, not digitised: log kcat/KM and
log kcat against pH, nine points from 6.0 to 9.0, in keeping with the constants. Added as a second row, not counted, as TYMP's
second row is.

So BDH2 repeats what TYMP showed in section 4: one enzyme, with one substrate here, has a bell at low substrate (7.3 / 8.7) and a
one-limbed profile at high substrate (5.6, then flat). Which of the two a change of pH acts through depends on the substrate
concentration in the cell, which this pass did not look for.

### 11.6 FMO3 (S2, position 16; tier 3): Figure 1b, points by image processing; independent of the stated range

Gao and Zheng, Microb Cell Fact 2019;18:133, PMID 31405378, PMC6691536. Human FMO3 expressed in E. coli and purified; benzydamine
N-oxygenation at a constant ionic strength of 535 mM. **Figure 1 is the free enzyme**; the first pass's row said the enzyme there
is immobilised in whole cells, which is Figure 3 and not this figure. Caption of Fig. 1: "Effects of pH on FMO3 b activity and c
stability."; "The maximum activity was taken as 100%". Text: "Figure 1a, b shows that the highest activity of FMO3 is achieved at
pH 8.1 with an optimized ionic strength of 0.535 M". Line plot, y "Relative activity (%)" 0 to 120, x "pH" 5.5 to 10. Ten markers
located by image processing, both axes calibrated on their tick marks (run `run_568q7cgzr5p39nbjybvs93yrkj`). As a fraction of the
maximum: 5.9: 0.01, 6.4: 0.07, 6.8: 0.19, 7.3: 0.38, 7.7: 0.77, 8.1: 1.00, 8.4: 0.44, 8.8: 0.20, 9.2: 0.10, 9.6: 0.03.

**This is the one independent row of the five.** BRENDA's range for FMO3 (7.4 to 8.4, "the activity is approximately twice as high
at pH 8.4 as at pH 7.4") is from another paper, literature id 718455 = PMID 21859392 (Xenobiotica 2011; resolved on BRENDA's
literature page, not read), with another substrate. In this figure activity at 8.4 is 0.93 of that at 7.4, so the two papers
disagree about the levels at the edges, while the range's midpoint (7.9) lies near this profile's peak (8.1).

**The two-constant form cannot hold this profile** (run `run_rvffvwsg7vem9jwa8nar5cshbt`). Its width at half maximum, by linear
interpolation between the points, is 0.95 (half-activity points 7.42 and 8.37). No single-step bell is narrower than 1.14 (section
2 of the plateau record). The fit runs to that limit with its constants crossed (9.35 and 6.51, width 1.15, rms 0.065; a Gaussian
0.080), so the fitted pair is not two ionisations. The stated range is in the same case: its width of 1.0 is under the floor, and
`fitlib.tier_constants` returns "not attainable" with both constants at the midpoint 7.90.

| | Assigned pKa1 / pKa2 | Half-activity points | Error on half-activity points (data 7.42 / 8.37) | Error columns of the table, by the uniform rule |
|---|---|---|---|---|
| Tier 3 (edges 7.4 and 8.4; not attainable, so both at the midpoint) | 7.90 / 7.90 | 7.22 / 8.58 | 0.20 / 0.21 | 1.45 / 1.39 |
| Default (2.28 on the midpoint 7.9) | 6.76 / 9.04 | 6.65 / 9.15 | 0.77 / 0.78 | 2.59 / 2.53 |

Tier closer on both limbs by either measure. The last column is the distance from each assigned constant to the crossed fitted
values; it is filled so that the table is scored one way throughout, **and it is not a position error**: it should not enter a
median, and the medians of 11.7 are given both ways. The profile is also asymmetric: a rise over 1.5 units and a fall from 1.00 to
0.44 in 0.3, steeper than one ionisation gives.

### 11.7 The tally with the five folded in

Recomputed from the table by run `run_m4ydvrg68172eqbfxbegeqv7a1`, scoring only limbs the table marks as seen on rows that count,
as section 10 did. Without the five proteins the run reproduces sections 5 and 10 exactly (17 limbs; 8 to 6; 6 to 6).

| Set | Without the five: limbs, tier closer / default closer / identical | With the five: limbs, tier closer / default closer / identical | Median error with the five, tier / default |
|---|---|---|---|
| All | 17: 8 / 6 / 3 | 26: 16 / 6 / 4 | 0.29 / 0.64 (0.24 / 0.64 with FMO3 on half-activity points) |
| Tiers 2 and 3 | 14: **8 / 6** (57%, interval 33–79%) | 22: **16 / 6** (73%, interval 52–87%) | 0.24 / 0.62 (0.21 / 0.62) |
| Tier 2 | 2: 2 / 0 | 8: **8 / 0** | 0.11 / 0.56 |
| Tier 3 | 12: **6 / 6** | 14: **8 / 6** (57%, interval 33–79%) | 0.70 / 0.65 (0.35 / 0.65) |
| Tier 3 without FMO3 | 12: 6 / 6 | 12: 6 / 6 | 0.47 / 0.61 |
| Tier 4 | 3: 0 / 0 / 3 | 4: 0 / 0 / 4 | 1.48 / 1.48 |
| Rows with points (digitised or the authors' table) | 8: 3 / 3 / 2 | 17: 11 / 3 / 3 | 0.25 / 0.63 |
| Authors' constants | 9: 5 / 3 / 1 | 9: 5 / 3 / 1 | 0.45 / 0.64 |

Limb by limb, the five:

| Protein | Tier | Limb | Tier error | Default error | Closer |
|---|---|---|---|---|---|
| RNMT | 2 | acid | 0.26 | 0.28 | tier (by 0.02: the two assignments are 6.84 and 6.86) |
| RNMT | 2 | alkaline | 0.23 | 0.51 | tier |
| PRDX6 | 2 | acid | 0.17 | 0.84 | tier |
| PRDX6 | 2 | alkaline | 0.04 | 1.05 | tier |
| GALC | 2 | acid | 0.06 | 0.63 | tier |
| GALC | 2 | alkaline | 0.13 | 0.62 | tier |
| FMO3 | 3 | acid | 0.20 on half-activity points (1.45 by the rule) | 0.77 (2.59) | tier |
| FMO3 | 3 | alkaline | 0.21 (1.39) | 0.78 (2.53) | tier |
| BDH2 | 4 | acid | 1.52 | 1.52 | identical by construction |

So the count on tiers 2 and 3 moves from **8 of 14 to 16 of 22**, and on tier 3 alone from **6 of 12 to 8 of 14**. By protein (mean
of its seen limbs), tiers 2 and 3: tier closer in 9 (the earlier 5 and RNMT, PRDX6, GALC, FMO3), default closer in 3 (NAGA, MAOA,
CA2), equal in 1 (GBA); 9 of 12 that differ (interval 47 to 91%), against 5 of 8 before. Sixteen proteins now have a profile; one
limb only in 6 of them (interval 18 to 61%), BDH2 being the sixth; with BDH2's alkaline limb counted as the rule alone would
count it, 5 of 16, and one more limb in the identical column.

**How much of the move is evidence.** All eight limbs the five add to the tier's side are real in the count, and they are not
equal as evidence:

- **Six of the eight are tier-2 limbs scored against the figure BRENDA's levels were read from** (11.8). The tier's constants
  there are a bell put through two of the very points the fit is made to, so a small tier error is partly built in. The
  default's error on the same limbs is not built in: it is how far a width of 2.5 on the midpoint of the range lies from
  that paper's profile, and it is 0.5 to 1.05 on five of the six.
- **One of those six carries no information** (RNMT's acid limb, 0.26 against 0.28). Left out as a tie, tiers 2 and 3 are 15 to 6.
- **Two are FMO3's**, the one independent row, where the direction is clear by either measure and the size of the error depends
  on a profile the form cannot hold.
- **On tier 3 the picture of section 5 is unchanged**: without FMO3 it is 6 to 6, and with it 8 to 6, on an interval (33 to 79%)
  that still includes one half.

What the five show beyond the count, as fitted widths at half maximum: RNMT 2.32, PRDX6 4.20, GALC 1.71, FMO3 0.95 (by
interpolation), BDH2 one limb and no width. The default's bell is 2.50 wide. It is about right for RNMT, too narrow by 1.7 for
PRDX6, too wide by 0.8 for GALC and by 1.55 for FMO3. In section 5 the larger error was the centre; here the midpoint of the
stated range is within 0.2 of the fitted centre for PRDX6, GALC and FMO3 (8.11, 4.30 and 7.9 against midpoints 8.0, 4.3 and 7.9)
and 0.39 from it for RNMT (7.61 against 8.0), so for the first three the error of the default is its width.

As a multiplier on activity for a shift of 0.3 from rest (from the rows; PRDX6 is given at its cytosolic rest value, since
at the lysosomal 4.7 all three assignments sit far below pKa1 and agree, 0.51 / 1.91, 0.51 / 1.94 and 0.50 / 1.98):

| Protein, rest pH | Fit, −0.3 / +0.3 | Tier | Default |
|---|---|---|---|
| RNMT, 7.2 | 0.85 / 1.07 | 0.78 / 1.16 | 0.77 / 1.17 |
| PRDX6, 7.2 (cytosol; peroxidase profile) | 0.94 / 1.03 | 0.92 / 1.05 | 0.77 / 1.17 |
| GALC, 4.7 | 1.16 / 0.73 | 1.21 / 0.70 | 1.05 / 0.88 |
| FMO3, 7.2 | 0.52 / 1.80 | 0.56 / 1.59 | 0.80 / 1.14 |
| BDH2, 7.2 | 0.98 / 1.01 | 0.69 / 1.28 | 0.69 / 1.28 |

### 11.8 The tier-2 test: met in its numbers for two of three, and still unanswered as it was posed

The first pass's test (section 9): "if RNMT, PRDX6, GALC, XYLT1 and PADI4 each put the tier within 0.2 of the fit where the default
is 0.5 off, tier 2 is supported on evidence of its own and the overall count moves to the tiers."

- **In its numbers.** PRDX6 meets it on both limbs (0.17 and 0.04 against 0.84 and 1.05). GALC meets it on both (0.06 and 0.13
  against 0.63 and 0.62). **RNMT does not**: 0.26 against 0.28 on the acid limb, 0.23 against 0.51 on the alkaline one, on a fit of
  five points whose own constants move by more than that when one point is left out. XYLT1 and PADI4 were not in this pass's
  job and are still closed.
- **As it was posed, it is unanswered.** The test asked for evidence "of its own", that is, independent of BRENDA's stated levels,
  and section 0 had already set aside NUDT10 and NUDT11 because they "are scored against the very figure BRENDA's levels were read
  from". **RNMT, PRDX6 and GALC are in the same case**: each paper read here is the paper BRENDA's row cites (literature ids 779352,
  765792, 775429, resolved by the first pass), and BRENDA's levels are readings of the same figure (RNMT's 0.7 and 0.5 are the
  authors' tabulated means; PRDX6's five levels are five of the nine bars; GALC's 0.7 and 0.65 are the points at 3.7 and 4.9).
  So the tally still holds **no tier-2 row that is independent of the stated levels**: it holds five that are not.
- **What the three do establish.** That BRENDA read those figures faithfully, and that a bell solved from two of a figure's
  points recovers the constants of a fit to all of them to within 0.04 to 0.26. That is a check of tier 2's arithmetic and of
  BRENDA's reading, on three more proteins, and it is passed. It is not a check that a second measurement of the same enzyme
  would give the same constants, and section 4's TYMP and this section's BDH2 and PRDX6 each show one enzyme giving two different
  profiles when the substrate, the kinetic quantity or the activity changes.
- **What is not circular.** The default's error on these three is a fair measurement against one published profile each: 0.28
  and 0.51 (RNMT), 0.84 and 1.05 (PRDX6), 0.63 and 0.62 (GALC). Whatever is decided about tier 2, on PRDX6 and GALC a common
  separation of 2.28 is half a unit to a unit off the only profile there is.

Plainly: **the tier-2 test is not met as posed; it is still unanswered.** Its numbers are met for PRDX6 and GALC and not for
RNMT, on evidence that is circular for all three. The count moves to the tiers (16 of 22), and most of the move is that
circular evidence.

What would answer it: a profile of a tier-2 protein from a paper other than the one BRENDA cites. None was found on disk for
these three (PMC6357108 on PRDX6 concerns the phospholipase activity, and PMC12256330 on GALC assays at one pH; both were saved
by the first pass and have no profile of the activity in question), and no new search was made, the job being the five.

### 11.9 Sources, licences, refusals, pacing, corrections, and what was not done

**Works read in this continuation, and what is held of each.** Nothing was added to `docs/references.bib`.

| Work | Held |
|---|---|
| PMID 38402266, PMC10894281, Sci Rep 2024;14:4509 (RNMT) | open full text (XML, saved by the first pass); Figure 1 and the source-data workbook from Europe PMC's figure archive |
| PMID 33958651, PMC8102515, Sci Rep 2021;11:9657 (PRDX6) | open full text (XML, first pass); Figure 5 from the archive |
| PMID 31720353, PMC6838535, Pract Lab Med 2020;18:e00141 (GALC) | open full text (XML, fetched here); Figure 2 from the archive |
| PMID 35150746, PMC8914325, J Biol Chem 2022;298(3):101708 (BDH2) | open full text (XML, first pass); Figure 6 and the supplementary workbook from the archive |
| PMID 39883584, PMC11840923, Biochemistry 2025;64(4):860 (BDH2) | open full text (XML, first pass); Figure 2 from the archive, looked at and not digitised |
| PMID 31405378, PMC6691536, Microb Cell Fact 2019;18:133 (FMO3) | open full text (XML, first pass); Figure 1 from the archive |
| BRENDA literature page for id 718455 | the citation and PubMed id (PMID 21859392); that paper was not read |

**Licence sentences met, recorded and not verified** (verification is the session's step, on Opus). In the article XML: RNMT and
PRDX6, "Open Access This article is licensed under a Creative Commons Attribution 4.0 International License"; BDH2 (2022), "This
is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)."; BDH2 (2025), "Permits the
broadest form of re-use including for commercial purposes, provided that author attribution and integrity are maintained
(https://creativecommons.org/licenses/by/4.0/)."; FMO3, "Open Access This article is distributed under the terms of the Creative
Commons Attribution 4.0 International License"; **GALC, "This is an open access article under the CC BY-NC-ND license
(http://creativecommons.org/licenses/by-nc-nd/4.0/)."**, the one that is not CC BY, whose figure was digitised into the table. No
page carried text addressed to an AI assistant. The Consensus tool and the PubMed connector were not called.

**Refusals and failures.** No site refused this continuation. `media.springernature.com` answered 503 to three requests for
FMO3's figure (15:19 to 15:21 UTC), as it did all morning; by the standing rule that is busy and not a refusal, and it stopped
mattering when Europe PMC's archive served the same figure. Europe PMC answered 500 to 8 of 16 requests and 200 to the other 8;
every article asked for was had. No second source had to be tried for any of the five; had the archive stayed shut, the next
routes were the publishers' image hosts through the reader and, for RNMT, the tabulated data, which the archive itself turned
out to hold.

**Pacing.** `www.ebi.ac.uk`: 16 requests between 14:48 and 15:28 UTC, one at a time, the smallest gap between the starts of two
requests 6.45 s and every other gap 41 s or more (`cont_fetch.log` in the work folder holds each request with its gap); none
under the 1.1 s set for this pass. One request was a duplicate of mine (PMC6838535's full text, asked twice).
`www.brenda-enzymes.org`: one request. `media.springernature.com`: three, 43 s or more apart.

**Corrections to what the first pass wrote**, made here and in the rows, sections 0 to 10 being left as they are:

- GALC's paper (PMID 31720353) is in Practical Laboratory Medicine, not J Biol Chem as section 7 and the old row said.
- FMO3's Figure 1 is the free purified enzyme, not an enzyme immobilised in whole cells as the old row's note said.
- Section 0's "5 wait on figures" is now none: the table holds 71 rows on 68 proteins, 16 proteins with a profile (11 rows
  `profile_fitted`, 8 `authors_fit_reported`, of which three rows are second profiles or second scorings outside the tally),
  48 `text_closed`, 4 `no_profile_found`, and no `figure_pending`.

**Judgements of this pass that a reader may want to undo**, each recorded on its row: BDH2's alkaline limb marked not seen
against the rule's reading of the pooled points (11.5); BDH2 scored against the range the table holds, which is for another
substrate (11.5); FMO3 counted as two tier-closer limbs although its constants are crossed (11.6); PRDX6 scored on its peroxidase
profile only (11.3).

**The weakest point of this section.** The same as section 9's, and one more. Four of the five are single figures read once by
one reader, by image processing with a reading error near one pixel (0.5 to 1% of activity), which is small beside the errors
found; RNMT rests on five points. And the three rows that move the count most are the three that cannot bear on the question
the count was meant to answer. **The check that would overturn "tier 2 reads its source faithfully but is untested against a
second measurement"** is one independent profile of a tier-2 protein lying more than about 0.3 from the tier's constants, or
within 0.2 of them.

**Not done.** No commit, no push, no file edited beyond this record, its progress log and the table. No licence verified. No
entry built for `docs/references.bib`. `quotation_check` left empty on the six rows written (RNMT, PRDX6, GALC, FMO3 and the two of
BDH2). Nothing ruled.


## 12. The session's check of the continuation, on Opus (29 December 2026)

Recomputed from `configs/curated_enzyme_ph_profile_fits_draft.csv` and the saved copies, as section 10 was.

**The fits reproduce, and two were checked against the authors' own numbers.** RNMT's five points are the means of the three
experiments in the authors' source-data workbook (`figures/PMC10894281/41598_2024_55184_MOESM1_ESM.xlsx`, sheet
"Fig1A_1B_1C_1D_1E_1F_1G_1H_1I", column "Figure 1 RNMT_Activity (%)"): 0.745, 1.000, 0.850, 0.462, 0.500 at pH 7.0 to 9.0,
against the row's 0.74, 1.00, 0.85, 0.46, 0.50, and refitting them returns 6.58 / 8.63 with a residual of 0.114, the row's own
numbers. The point at pH 9.0 sits above the one at 8.5, so the alkaline limb is not monotone and five points carry three
parameters; the pass calls this its weakest fit and that is right.

**The tally reproduces, and it moves only through rows that are circular.**

| Set of limbs | Tier closer | Default closer | Equal | Median error, tier against default |
|---|---|---|---|---|
| Tiers 2 and 3, as section 11 reports it (22) | 16 (73%, Wilson 0.52 to 0.87) | 6 | 0 | 0.24 against 0.62 |
| The same, less the five rows read from the figure BRENDA read (14) | 8 (57%, 0.33 to 0.79) | 6 | 0 | 0.70 against 0.65 |
| Tier 3 alone (14) | 8 | 6 | 0 | 0.70 against 0.65 |
| Tier 3 less FMO3, whose fitted constants are crossed (12) | 6 (50%, 0.25 to 0.75) | 6 | 0 | 0.47 against 0.61 |
| Every limb that is neither circular nor FMO3 (16) | 6 | 6 | 4 | 0.70 against 0.65 |

So the continuation added eight limbs on the tier's side, six of them read from the very figure BRENDA took its levels from
(RNMT, PRDX6, GALC, as NUDT10 and NUDT11 were before), and the other two FMO3's, whose errors are not position errors. Strip
both and the count is 6 to 6, where section 5 left it. **The tier-2 test section 9 set is not met**: it asked for a row
independent of BRENDA's levels and there is still none.

**What the three circular rows do show, which is not nothing.** Solving the two constants from two points of a figure recovers
the constants fitted to its whole profile to within 0.04 to 0.26 pH units. That is a check of BRENDA's reading and of the
tiers' arithmetic, and it is worth having; it is not evidence that a stated range's edges are the right constants.

**FMO3 is the finding that bears on the form itself, not on the assignment.** Its profile (PMID 31405378, Figure 1b, ten
points) is 0.98 pH units wide at half maximum. The two-constant form cannot be that narrow: with the constants equal, which is
as narrow as it goes while the acid constant stays below the alkaline one, the curve is 1.36 units wide at half maximum (grid
search over pH -5 to 15, run `run_z887xkht0sr0mqdaxj71n349s3`). Section 11 calls 0.95 "under the 1.14 floor"; 1.14 is the
stratum boundary, half of the default separation, and the form's own floor is 1.36, so the point stands and is stronger than
stated. Fitting FMO3 with the mechanism kept gives pKa1 = pKa2 = 7.92 and a residual of 0.089; a least-squares Gaussian gives a
centre of 7.92, a width of 0.67 and a residual of 0.080, so on this one protein the form the owner ruled out fits better than
the one ruled in. The encoder built on the branch refuses crossed constants, which is the mechanism and not a numerical choice,
so a protein like FMO3 takes the floor or keeps the Gaussian.

**Quotations.** Of the 38 quotations in the six rows written here, 24 are word for word in a saved copy, 7 differ only in
markup, and 7 are axis labels and sheet names read off a figure image or a workbook: five of those were checked directly in the
RNMT workbook (two verbatim) and two are axis labels in µ-units read from the images (`GALC activity (μmol/l/h)`,
`BDH2 activity (μmol min-1 mg-1 protein)`), which no saved text holds, as the rows say. GALC's "Optimum pH is 4.0-4.4." is
UniProt's sentence and is in `configs/curated_enzyme_ph_ranges_draft.csv` twice. The `quotation_check` column is now filled on
those rows.

**Licences, verified here on Opus, all by the Crossref licence entry for the version of record.**

| Work | Licence | Start |
|---|---|---|
| RNMT, 10.1038/s41598-024-55184-5 | CC BY 4.0 | 2024-02-24 |
| PRDX6, 10.1038/s41598-021-89093-8 | CC BY 4.0 | 2021-05-06 |
| BDH2, 10.1016/j.jbc.2022.101708 | CC BY 4.0 | 2022-02-08 |
| BDH2 (the second row), 10.1021/acs.biochem.4c00721 | CC BY 4.0 | 2025-01-30 |
| FMO3, 10.1186/s12934-019-1189-7 | CC BY 4.0 | 2019-08-12 |
| **GALC, 10.1016/j.plabm.2019.e00141** | **CC BY-NC-ND 4.0** | 2019-10-15 |

GALC is the one that is not CC BY, and its figure was digitised into the table, so the points in that row are read from a
no-derivatives work. It is kept with the licence named on its row and here, which is what the owner's standing position asks
(licences are recorded and do not decide which sources are used); it is flagged rather than left in the table unremarked.

**Four judgements of the pass, left as it made them, each recorded.** BDH2's alkaline limb is marked not seen because the
caption attributes the dip at pH 8.0 to a buffer change, which is a reading of the paper and not of the rule. BDH2 is scored
against a range measured on another substrate ((R)-3-hydroxybutanoate, while the profile is 4-oxo-L-proline), which would
invalidate the comparison except that BDH2 is a tier-4 row, where the tier and the default are the same pair, so it enters as
an equal limb either way; the mismatch is recorded and the row does not bear on the question. PRDX6 is scored on its
peroxidase profile alone, its phospholipase profile recorded beside it. FMO3's two limbs are counted in section 11's headline
and are separated out in the table above, for the reason given there.

**Pacing.** Europe PMC's figure archive answered 500 to 8 of 16 requests before serving them, which the rules retry; the
smallest gap between request starts on `www.ebi.ac.uk` was 6.45 s, well inside the registered one a second, so the 17
sub-second gaps of the first pass are not repeated.

## 13. Dated addition, 29 December 2026: the weight at rest as first built, and the owner's ruling on its scale

Written by the session on Fable 5.2 (no fallback) after a review of the build of decision 9.200 found that it had
taken one side of a question row 9.135 still listed as open, "whether the weight is rescaled to 1 at rest".

**What the first build did.** `two_ionisation_ph_weight` is scaled to 1 at the enzyme's optimum, and the encoder
applied it to the compartment's absolute pH. At rest the shift is zero, so a sourced reaction's weight was the curve's
value at its compartment's resting pH: a constant below 1 wherever the optimum is not the resting pH, multiplying the
node's settled value whether or not a perturbation moved pH. Section 11.7 of this record reported the same curves the
other way, as a multiplier relative to rest (FMO3 "0.52 / 1.80"), so the record and the build were not the same
quantity.

**How large the constant was**, measured on release v0.5 (`data/releases/v0.5/graph_full/nodes.parquet`) with the
curated table and the code as they stood on `main` at commit `a41421b2`, 29 December 2026 (run
`run_8zmfh5e21h1m03zafpxvf3njt6`): for each reaction that carries a pair and sits in a single governed compartment, the
curve at that compartment's resting pH from `graph/compartment_resting_ph.py`.

| Over the 1,311 reactions weighed | Weight at rest |
|---|---|
| minimum | 0.0010 |
| tenth percentile | 0.053 |
| lower quartile | 0.467 |
| median | 0.780 |
| upper quartile | 0.970 |
| ninetieth percentile | 0.999 |
| below 0.9 | 904 reactions |
| below 0.5 | 409 |
| below 0.1 | 191 |
| below 0.01 | 4 |

The distance between centre and resting pH has a median of 0.80 pH units, a ninetieth percentile of 2.45 and a largest
value of 4.20. By compartment, as count and median weight: cytosol 528 and 0.780, mitochondrion 214 and 0.914,
endoplasmic reticulum 192 and 0.656, peroxisome 137 and 0.661, lysosome 118 and 0.999, Golgi 57 and 0.876,
extracellular 47 and 0.876, nucleus 18 and 0.905. The smallest weights are a centre of 3.0 on two cytosolic reactions
(0.0010) and a centre of 9.5 on Golgi reactions (0.012). Of the 2,053 reactions that carry a pair, **742 are not
weighed at all**, because they span compartments and the encoder reads a pair only on a node in one governed
compartment: 691 between cytosol and extracellular space, 35 cytosol and lysosome, 10 cytosol and mitochondrion and 6
others. After the four rows of section 15 of `curated_enzyme_ph_optima_2026-12-28.md` were corrected the same day
(run `run_rck7wq292v7j74tnpsm4y6zq7t`), the counts are 1,311 weighed, 410 below 0.5 and 190 below 0.1, with the
quantiles unchanged to three places.

**The ruling.** Put to the owner on 29 December 2026 as "Rescale the sourced pH bell to 1 at rest, as 9.135 left
open?", with three options: scale to 1 at rest; keep 1 at the optimum, as built; turn the bell off by default until
ruled. The owner chose "Scale to 1 at rest". The recommendation put with the card was that one, on this ground: the
encoder's state is a deviation from rest on a graph whose fluxes are already those of the resting cell, so how far an
enzyme sits below its own peak at rest belongs to the baseline, and only the change in activity with the shift is a
response. The Fable pass of 27 December 2026 behind decision 9.191 had reasoned in the same terms, as a change in log
activity for a shift s at a distance d from the optimum.

**What is built on it.** `two_ionisation_ph_weight_from_rest` in `models/linear_response_encoder.py`:

`w = (1 + 10 ** (pKa1 - rest) + 10 ** (rest - pKa2)) / (1 + 10 ** (pKa1 - pH) + 10 ** (pH - pKa2))`,

1 while pH is unmoved, above 1 when the shift moves the compartment towards the optimum, below 1 when it moves it
away, and at most the reciprocal of the first build's constant, which would be reached only if the compartment arrived
at the optimum. **What follows from it and is not a measurement:** no trainer calls `calibrate_ph_sensitivity`, so the
settled shift is negligible in a run today and this weight, like the Gaussian of the unsourced nodes, is then 1
everywhere; the bell changes a prediction only once the deviation term is live, which is the other question row
9.135 lists as open.
