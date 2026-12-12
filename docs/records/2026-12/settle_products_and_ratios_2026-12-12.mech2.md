# Mechanical check, round 2, of `settle_products_and_ratios_2026-12-12.md` (pass SETTLE-PRODUCTS)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)). Three things were checked: (a) each cited work exists; (b) each quotation is word for word in the saved
source it is cited from, or in a second rendering; (c) each line, section, row, table, file and decision reference
points where it says. **This check does not judge whether a source supports what it is cited for.** Only this file and
its progress log (`settle_products_and_ratios_2026-12-12.mech2.progress.md`) were written. The record, its scripts and
the other checks were not edited, and nothing was committed. No source text was printed to the transcript: a script
compared the quotations and printed only verdicts, and they are reported here by number and record line.

**The version checked.** The record as corrected by the fix pass: 865 lines, SHA-256 `cdc658de66b67b7e...`, modified at
19:34 UTC, the version the Fable recheck (`.recheck.md`, 19:43 UTC) also read. It was checked against round 1
(`.mech.md`, which checked the 718-line first version), the fix log (`.fix.progress.md`) and the first version as the
fix pass saved it (`fix_products/record_before_fix.md` in the scratchpad). The recheck's remaining blocking finding R1
(the condition on the narrowing for complexes) is about substance and is not applied in this version. This check does
not assess it.

**Where the tools and outputs are.** They are in the scratchpad, under
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech2_products/`:

- `record_as_checked.md`: a copy of the record as checked;
- `quotes.json`: 99 quoted fragments;
- `check_quotes2.py` and `quotes_results.json`: the quotation comparison;
- `extra_checks.py`: adjacency, and the numbers beside the quotations;
- `checks_rerun.txt`: a rerun of `_checks.py`;
- `humangem_rerun.txt`: a rerun of the pass's `tools/humangem_counts.py`.

The PubMed connector was called five times: `convert_article_ids` by PMID, by DOI and by PMCID, and
`get_article_metadata` twice (20 PMIDs in all). For a second route, round 1's saved Europe PMC lite records
(`mech_products/epmc/`, 19:06 to 19:15 UTC) were re-read with round 1's `resolve.py`. This check fetched no web page.

## 1. Summary

**Round 1's blocking findings are fixed.** B1: row 10 (lines 431-434) now names only what section 4.2 holds: Jones et
al. 1998, Fritze et al. 2017, and Sacher et al. 2011's occupancy with no threshold. It sends the threshold to section
9, whose Green et al. 1977 bullet says it is not asserted. B2: rows 1 and 5 (lines 186-190, 482-484) now say that
Thiele and Palsson 2010, Robinson et al. 2020 and Schwanhäusser et al. 2011 were read as abstracts and are not relied
on. They point to section 8, whose "Read and not relied on" list (lines 816-818) names all three.

**Blocking: none.**

**Non-blocking, new in this round (5).**

- **N1. Row 9's pointer sends the reader to the wrong option (line 421).** The text reads "a rule by type cannot do
  better than one default for all genes (section 6, option 4)". Option 4 of section 6 (line 748) is "A modulator row".
  Row 9's alternatives, "(a) the sum as now ... or (b) a product of one factor per regulator", are a bullet of option 1
  (lines 737-738). The first version had the same pointer (its line 332), and round 1 did not catch it. Fix: "(section
  6, option 1, row 9)".
- **N2. The record says no check has read the corrected version (lines 104-105 and 863-865).** "No check has read this
  corrected one" and "no check has read the corrected text" were true when the fix pass wrote them. Since then, the
  Fable recheck (19:43 UTC) and this check have read this exact version. Fix: when the record is filed, name the
  recheck and its remaining finding R1, and this check.
- **N3. A quotation that is the first version's own wording reads as if it came from a source (line 236).** The
  sentence is: 'So "at least half saturated at rest" (e below 0.5, ...) is measured for about two thirds of sites'.
  The quoted words are in the first version and in `.check.md`. They are in no saved source: not in Park et al.'s
  full text or abstract, Hackett et al.'s full text, or any page in the pass folder. Fix: "the first version's 'at
  least half saturated at rest'", or drop the quotation marks.
- **N4. A sentence-initial capital that the source does not have (line 491).** "Binding and/or signaling" matches
  Christopoulos and Kenakin's abstract only when case is ignored: the source has "binding and/or signaling" in
  mid-sentence. This is the same kind as round-1 N1 at line 254, which is still open. Fix: "[B]inding and/or
  signaling".
- **N5. Row 11's pointer to the list of questions is approximate (line 460).** The text reads "Each pore's share of its
  ion's conductance (not held anywhere; question 11 of the list)". Question 11 of the as-decided analysis (lines
  731-733) is the membrane-potential question. It names electrogenic-carrier currents, the cross-ion response matrix,
  per-class constants and single-site binding, and not per-pore conductance shares. Section 7 repeats the pointer
  through "(row 11)". Fix: say that the per-pore share is not yet one of the listed questions, or "under question 11's
  per-class constants" if that is what is meant.

**Round 1's non-blocking findings (N1 to N8) are all still present.** The head note (lines 27-28) and section 9 (lines
863-865) say they were not applied. They are:

- N1, line 254: a lowercased "The";
- N2, line 35: "K1 to K8", although K9 exists and is cited on lines 74, 649 and 692;
- N3, line 786: "a `.json` beside each", where the sidecars are `.txt.json`;
- N4: no path is given for the pass folder;
- N5, line 192: the Human-GEM copy is under the main checkout, not the worktree;
- N6, line 45: `data/processed` does not exist, rather than being empty;
- N7, lines 834-835: Noor et al. 2013 is missing from the reviews list;
- N8, section 9: the service answers have no saved trace.

**N4 now weighs more.** Every quotation's saved source is in the session scratchpad, which can be cleared, and nowhere
in the repository: the pass folder `fable_queue_1212/SETTLE-PRODUCTS_pages/`, and now also the substance check's
folder `check_settle_products/`, which holds the three full texts that rows 1, 2 and 7 quote. Section 8 names that
folder only by its relative name. Before the record is filed, both folders need to be kept durably. CLAUDE.md, "Free
disk by deleting only what a script can fetch again", says a page saved as the provenance of a quotation stays.

**Two small points (not findings).**

- Section 8 (line 813) says the SHA-256 of each of the three check full texts is in `.check.progress.md`. That log
  gives them abbreviated (first 8 and last 6 hex digits), and each abbreviation matches its file: `9ea5e92e...255a3d`,
  `7f2f178e...5cfd7b` and `7d55bbf2...5a5600`.
- Section 9 (line 845) names "PMC1667291" without naming the work. It is Green et al. 1977 (PMID 890205), the
  subject of the next bullet.

## 2. (a) Each cited work exists

**The 20 works of section 8 all resolve, with every identifier as section 8 gives it.**

- **PubMed connector, by PMID.** Each of the 12 PMCIDs section 8 gives belongs to its PMID and DOI. The 8 works for
  which section 8 gives "none" have no PMCID. `get_article_metadata` was run on all 20 PMIDs. The DOI of each of the
  8 works without a PMCID is the one section 8 gives. Titles, journals, volumes and first pages agree: Theor Biol Med
  Model 3:41; Bioinformatics 26:1528; FEBS Lett 587:2772; Genetics 97:639; and so on.
- **PubMed connector, by DOI and by PMCID.** Every DOI and every PMCID maps back to the PMID section 8 pairs it with.
- **Europe PMC, second route.** Round 1's saved lite records, re-read by `resolve.py`, give the same PMID, PMCID and
  DOI for all 20 works. They do the same for the 13 works that section 8's prose names as read and not relied on, or
  found and not read (and Schwanhäusser et al.'s corrigendum), by the identifiers in the pass's progress log.
- **Publication types.** The connector again labels Noor et al. 2013 a Review (round-1 N7), and Christopoulos and
  Kenakin 2002, Wyllie and Chen 2007 and Bintu et al. 2005 as Reviews too.
- **Shared authors.** Bintu et al. 2005 lists Buchler, Gerland and Hwa. Liebermeister is an author of the 2006 paper,
  the 2010 paper and Noor et al. 2013. Both are as section 8 says.
- **The saved copies.** All 20 files named in section 8 exist in the pass folder's `pages/`. Each file's SHA-256 begins
  with its name and equals the hash in its sidecar. Each was fetched with status 200 on 12 December 2026. The 19 files
  marked "abstract" are Europe PMC core records of the PMID given, each with an `abstractText`. The file marked "full
  text" is the `fullTextXML` of PMC1781438.
- **The substance check's three full texts.** The connector JSON files carry PMC5414049/27789812 and
  PMC4912430/27159581. The Ishikawa sidecar gives `PMC5266272/fullTextXML` from `www.ebi.ac.uk`, at 19:09:33 UTC,
  status 200. The file names agree with section 8's table (lines 794, 795 and 801).

## 3. (b) Each quotation is word for word in its source

99 double-quoted fragments were extracted. Ten are not quotations of a source: the record's own terms and
headings ("Models", "What was not done", "Compound", "abstract", "full text", "substance check") and the connector's
message (round-1 N8). The other 89 were compared after normalising whitespace. Where an ellipsis splits a quotation,
the parts must occur in order.

| Source | Fragments | Word for word | Notes |
| --- | --- | --- | --- |
| Saved Europe PMC abstracts (19 works) | 42 | 41 | Q61, line 491: matches only with case ignored (N4) |
| Saved full text, Liebermeister and Klipp 2006 | 8 | 7 | Q31, line 254: matches only with case ignored (round-1 N1) |
| Substance check's full text, Hackett et al. 2016 | 7 | 7 | |
| Substance check's full text, Park et al. 2016 | 7 | 7 | |
| Substance check's full text, Ishikawa et al. 2017 | 2 | 2 | in the XML with tags removed; the Rbg1–Tma46 en dash as in the source |
| Repository files | 21 | 20 | Q01, lines 4-6: matches once typography is normalised (bold markers in the source), as in round 1 |
| The first version of the record | 2 | 2 | Q05, line 27, marked as withdrawn; Q27, line 236, not marked (N3) |

**Also checked by script, with counts and positions only.**

- **The split Hackett quotation (line 250).** One word stands between its two parts in the source, and the record puts
  a paraphrase of that word outside the quotation marks.
- **The numbers beside the Hackett quotations.** 0.35 (with R just before it), "56 reactions", "17 reactions", "29
  reactions" and "isoenzyme" all occur in the full text.
- **Park et al.'s five sentences (lines 230-234).** They occur in the order the record gives them. "baby mouse kidney"
  and "immortal" occur too.
- **Ishikawa et al.** The full text holds "33%" and the tagged Rbg1.

**Repository quotations, each where the record says.**

- `settle_point_as_decided_2026-12-08.md`: question 1 (section 4, line 708), "Shared enzyme capacity is not
  represented" (A7) and "modulator and ligand" (question 1).
- `docs/open_decisions.md`: 9.168's sentence (row at line 278) and 9.81's second count (row at line 201; it is the
  second of the four counts listed).
- `non_sum_aggregators_2026-12-09.md`: "min or product" (row 7, line 228), "one SITE over the substrates" (row 2, line
  223) and "which regulators are required" (row 4, line 225).
- `docs/membrane_potential_constants.md`: "I=g(Vm-E)" and the Düsterwald quotation (line 161).
- `docs/study_sheet.md`: "−1 for a loss" (line 56) and "does nothing without its orthosteric ligand" (line 368).
- `docs/nonlinearity_inventory.md`, section 1: the three counts (lines 23-24).
- `configs/physiology_validation_set.csv`: the 65-80 per cent phrase in row 4, which cites PMC7722687, and the
  above-80 phrase in rows 2 and 3, which cite Farde et al. 1992.
- `docs/preregistration.md`: the currency-node sentence (line 1749).

## 4. (c) Each reference points where it says

These were checked in order. Section 1 covers the exceptions: N1, N2 and N5, and round-1 N2 to N6.

- **The repository.** Commit `551e61aa` exists and is an ancestor of the worktree's HEAD. Every file the record names
  exists in the worktree, with two exceptions noted in round 1: `data/processed` is absent (N6), and the Human-GEM held
  copy is under the main checkout (N5). That copy's `model/Human-GEM.yml` has SHA-256 `daee00ca...c5a904` and version
  2.1.1. `scripts/fetch_raw_sources.sh` pins v2.0.1 (lines 124-127), as row 1 says.
- **The sections the record says it read (lines 38-43).**
  - As-decided analysis: sections 0, 1 (A1 to A13), 2 and 4.
  - Departures file: D1 to D4 (lines 223-300).
  - Open-choices file: C2, C15 and C17 (lines 111, 124 and 126; C2's section at line 203).
  - Decision rows: 9.81, 9.118, 9.157, 9.167, 9.168, 9.170 and 9.171, plus 9.97 and 9.112, which are cited later. 9.168
    carries "not ruled", so "draft" holds.
  - `docs/preregistration.md`: amendment item 37f (line 3130).
  - `non_sum_aggregators_2026-12-09.md`: sections 0, 1 (1.1 at line 216), 2 and 7.
  - Its `_math` file: sections 0, 6 and 7.
  - `grouped_learned_parameters_2026-12-09.md`: sections 0, 1 and 5.
  - `docs/nonlinearity_inventory.md`: section 1, with counts on the v4 build of 21 October 2026 (its line 7-8).
- **The as-decided analysis's list of questions.** The cited numbers point to these questions:
  - question 3, endogenous tone and compartment pH (rows 5 and 15, section 4.3);
  - question 6, reversal (row 3);
  - question 9, held nodes (4.3);
  - question 10, binding and clearance (row 12);
  - question 16, conserved pools (row 10);
  - question 18, adaptation, which names 9.118 (4.2).

  Question 11 is the N5 exception. The analysis also holds S0 (line 101), O6 (line 581) and the example of -0.900
  against -0.818 (lines 187-188).
- **The draft operator table.** Rows 1 to 15 and 7b are at lines 221-236. The record's statements about the draft
  rows check out:
  - row 4 is a SUM within a group, with a pole note;
  - row 5 holds the BRENDA note;
  - row 9 is "SUM (fallback)";
  - row 10 holds the weights 1/lambda and (1 - lambda)/lambda.

  "A minimum has no first-order response to a non-limiting member, which the draft record already notes" (line 388):
  the draft notes this at its line 381 (no Jacobian at a tie) and in its `_design` file (line 599). The table notes
  it only for 7b's maximum (line 229). The grouped-parameters record holds "A FACTOR of negative sign | No law chosen"
  at line 183, and isozyme flux share as section 5, item 4, at line 546.
- **The derivation checks.** A rerun of `_checks.py` prints a file byte-identical to `_checks.txt`, and it holds K1 to
  K9. Every number the record attributes to K1 to K9 is in it.
  - Row 7's excess-member case (lines 339-341), recomputed with K3's law at K = 0.001: rest 0.9990, A halved 0.9689,
    change -0.0302. The record gives 0.9990, 0.9689 and -0.030.
  - The record says the substance check derived these values in its log, step 7. Step 7 (ii) of
    `.check.progress.md` holds them.
  - The inline arithmetic holds: -0.30, +1.7, e = 0.32, 75, 0.083 and 1.07.
- **The Human-GEM counts.** `tools/humangem_counts.py` was rerun on the held v2.1.1 file and the main checkout's v2.0.1
  file. Its output is identical to `tools/humangem_counts.txt`, and every count in the record matches it:
  - v2.1.1: 12,748 reactions; 5,002, 3,360, 3,673, 584 and 129 by gene rule; 713; 3,802; 5,668; 932; 7,746; 7,054;
  - v2.0.1: 12,877; 5,101; 3,366; 3,713; 577; 120.
- **Statements new in the fix.**
  - `configs/curated_drug_targets.csv` has 95 rows, 70 of them marked POSITIVE ALLOSTERIC MODULATOR, all on 14 GABR
    genes, as row 5 says.
  - `docs/study_sheet.md` cites Christopoulos and Kenakin 2002 (line 368), as row 5 says it does.
  - `.check.md` holds the tagged-complex remark that row 7 marks as the check's inference.
  - The head note's "six blocking findings" are round 1's B1 and B2 and the substance check's B1 to B4. The first
    version holds the withdrawn wording: "two independent", "three independent" and "is not a factor on the output".
- **Files in the repository.**
  - `membrane_potential.py`: its docstring (lines 24-28) gives the reason row 11 states, that the source measured
    conductances. The file holds the constants K6 uses.
  - Bibliography keys: `dusterwald2018chloride`, `benet2002changes` (its note says the text was not retrieved) and
    `smith2010effect` exist.
  - `docs/study_sheet.md` cites Cheng and Prusoff 1973 (line 367).
  - The sibling record `saturation_resting_concentrations_2026-12-12.md` exists.
- **Internal pointers.** Every "(section N)", "(row N)", "(4.N)", "option N" and check id resolves to a heading or
  item of the record that says what is attributed to it, except line 421 (N1).
