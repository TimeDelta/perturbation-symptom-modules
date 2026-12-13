# Mechanical check, round 2, of `saturation_km_class_and_binding_steps_2026-12-12.md` (pass SAT-C)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)). What was checked: (a) each cited work exists; (b) each quotation is word for word in the saved source it is
cited from, or in a second rendering; (c) each line, section, table, file, symbol and decision reference points where
it says. **Whether a source supports what it is cited for was not judged.** Only this file and its progress log
(`saturation_km_class_and_binding_steps_2026-12-12.mech2.progress.md`) were written; the record, its scripts and the
other checks were not edited, and nothing was committed. Source text was not printed to the transcript: quotations
were compared by script, which prints verdicts only, and are reported here by number and record line.

Checked: the record as corrected by the fix pass (571 lines, 65,174 bytes, mtime 19:29 UTC), against round 1
(`...mech.md`, which checked the 489-line version) and the fix log (`...fix.progress.md`). Tools and outputs are in the
scratchpad, `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/satc_mech2_tools/`:
`quotes.json` (51 fragments), `check_quotes2.py` (round 1's comparer, new map), `diag3.py`, the reruns
`rerun_e_error.txt`, `rerun_derivation_checks.txt` and `rerun_collectri_mutual_repression.txt`, and `rebuild/`. Pages
fetched by this check, through `experiments/read_public_page.py`, are in `satc_mech2_pages/` beside it with sidecars:

| File | Address | Time (UTC) |
|---|---|---|
| `156609ffc414015f.txt` | Europe PMC search, lite records for 32 PMIDs | 19:40:15 |
| `c057b6a3f45b4003.txt` | Europe PMC search, lite records for 5 DOIs | 19:40:24 |

The PubMed connector was called four times (identifier converter three times, metadata once for 12 PMIDs).

## 1. Summary

**Round 1's blocking findings are fixed.** B1: the `cosubstrate_of` row (line 268) now lists the carriers of
`cofactor_edges.py` (carrier list lines 48-62; recurring-pair clause, docstring lines 14-17) and sends ATP and NAD+ to
`tag_currency_metabolites.py` (name list lines 48-51), whose skipping by the pair clause is at `cofactor_edges.py`
lines 124-128. The 5.1 ATP row and 3.4 cite the currency module and the encoder docstring (line 38) correctly. B2: short
answer 4 (lines 45-60) now places each of the 26 rows of the 4.2 table in the group its class and form cells give, and
the 4.2 readings' "seven additions" count is right against note (3) of 9.81, which names `substrate_of`, `cofactor_of`,
metabolite `activates` and `inhibits`, transport reactions, and compound `targets` and `binds` (as occupancy).

**Blocking (1).**

- **B1. Section 8 (line 534) says each claim cited to Borger et al. 2006 "is also carried by Kroll et al. 2021". The
  record's own row (line 102) says Kroll's figure "repeats Borger and is not a second measurement".** Kroll's saved
  text names Borger beside its "MSE = 1.02" with a bracketed reference (line 78 of the plain rendering; checked by
  script), so Kroll is a work citing Borger. CLAUDE.md ("A source whose peer review cannot be determined is kept and
  never cited alone") says a source citing the work is not the second source. Since the correction, the per-substrate
  figure of 1.01 (10-fold) rests on Borger alone. That figure is the upper end of the range in short answer 1 (line 28,
  "one source"), in 3.2 (lines 102-103, 118), in 3.3 (the 1.01 row, line 145), in option (A) (line 197), and in owner
  questions 1 and 4 (lines 466, 476). The two places also disagree on Borger's status. Line 102 says "review status not
  determined". Line 534 says "its review status was not checked". The rule asks for a check of the volume's front
  matter and the publisher's description before a status is called undetermined. Fix: correct line 534. Then check
  Genome Informatics 17(1) for refereeing and record the result. If the status stays undetermined, either pair the 1.01
  with an independent source of known review or a derivation, or present it as resting on a work of undetermined
  review and not as one end of a measured range. The fix log (step 7) already notes that "the 10-fold end of the range
  rests on it alone".

**Non-blocking, new in this round (4).**

- **N1. Line 150: the saved `_e_error.txt` holds five sigmas (0.53, 0.81, 0.89, 1.00, 1.17), not "0.53, 0.81, 0.89
  and 1.17".** The 1.00 rows are there too, unused by table 3.3.
- **N2. Lines 94 and 117 give 0.81 as "6.4-fold".** 10^0.81 = 6.46, and the saved `.txt` prints 6.5 for it. 6.4 is
  10^0.806, the square root of Kroll's 0.65 before rounding. Write 0.806 there, or 6.5.
- **N3. Line 451: "HTTP 403 from two addresses on github.com".** The fix log (step 4, lines 43-46) names one
  address on `api.github.com` and one on `github.com`.
- **N4. Line 513: "sha256 7b8ff9b6... at step 18".** Step 18 of the pass's progress log (lines 84-86) records no
  SHA-256, and 7b8ff9b6 appears nowhere in that log. The excerpts file now hashes f5ecb3c720bd5b0f..., as in round 1.
  This extends round 1's N9.

**Non-blocking, carried from round 1 and not applied** (the fix log, step 7, says they were outside its brief).

- **C1 (round 1 N1). Line 289: `driving_force` "pool or potential -> pore reaction".** In the code it runs from an ion
  pool to the membrane potential node (`reactome_import.py` lines 535, 542). It also runs from a pore reaction to that
  node (line 830). The edge into a pore reaction is `voltage_gates` (line 871).
- **C2 (N2). Line 3: "part (c) of the plan in decision 9.167".** Row 9.167 still has no lettered parts; its only "(a)"
  is 9.81's option (a).
- **C3 (N3). Line 459: "Two are named in rows above as unread in full text: Schneider ... and Lagrange".** Lagrange
  appears only at lines 459 and 503, in no row.
- **C4 (N4). Line 500, Q48: "near the floor" in quotation marks.** The settle-point record holds "near their floor"
  (line 743) and nowhere "near the floor".
- **C5 (N5). Line 14: `data/processed` "is empty".** It is absent, in this worktree and in the main checkout. Line 400:
  `data/raw/omnipath/collectri_interactions.tsv` is not in this worktree. It is in the main checkout, sha256
  17047c17abffd373..., as the record says.
- **C6 (N6). Identifiers not given, and fields still marked "from memory".**
  - PMIDs and PMCIDs the record does not give: Arriza 7521911 and PMC6577102; Verdoorn 8145733; Kapoor 2723662; Purich
    5578903; Domingo 41532405 and PMC12803512; Veitia 42631548 and PMC13499265; Blazey 40590838 and PMC12213540.
  - The fields marked "from memory" are confirmed by Europe PMC this round: Schneider 289(3):1815-1824; Verdoorn
    45(3):475-480; Kapoor 53(1):37-44; Purich 246(11):3456-3463.
  - The eLife DOI with ".3" is indexed by neither PubMed's converter nor Europe PMC; the base DOI is.
  - Line 553's "PubMed's abstract exists for all but the two 2026 papers" is as round 1 found: Europe PMC's MEDLINE
    records hold abstracts for both, and Purich 1971 has none.
- **C7 (N7). Year conventions.** The text has Keramidas 2009 and Schneider 2013; section 8 has 2010 and 2014. For
  Mortensen, PubMed and Europe PMC give 2011 (e-published 2012-01-20), and the record gives 2012.
- **C8 (N8). Typography only.**
  - Q6 (line 83, Kroll) and Q36 (line 334, Mortensen) have a hyphen where the source has a dash.
  - Q12 (line 86, Park) writes a subscript as "K_m".
  - Q8 (line 84, ENKIE) matches with the source's subscript tags read as spaces.
- **C9 (N9). Line 511, "each with address, time and SHA-256".** Three saved files have no sidecar: the Sulzer
  connector output (93a9a42f4e4fcc64...), the Bennett excerpt (7543e80d5bf4f684...) and the excerpts file.

## 2. (a) Cited works

All 27 works of section 8 exist, and so do the six cited by identifier in section 6: Simpson et al. 2007, the three
Ferrell and Ha reviews and Lagrange et al. 2018. The record's identifiers are unchanged from the version round 1
checked: 20 PMIDs, 20 PMCIDs and 26 DOIs, none added or removed (compared with `SAT-C_fix_tools/record_before_fix.md`).
Each was resolved again:

- **PubMed's converter (19:39 UTC).** All 20 PMIDs and all 20 PMCIDs resolve, and PMID, PMCID and DOI agree with
  section 8. Five DOIs resolve too: Arriza, Domingo (base DOI), Veitia and Blazey. The other four return no PMID:
  Verdoorn, Kapoor, Purich, and the ".3" eLife DOI.
- **PubMed metadata.** The first 12 PMIDs give titles, first authors, journals, volumes and pages that agree with
  section 8. Mortensen's year differs (C7).
- **Europe PMC (19:40 UTC).** It holds a MEDLINE record for all 32 PMIDs queried, and for Verdoorn, Kapoor and Purich by
  DOI. Titles, authors, journals, volumes and pages agree with section 8, apart from C6 and C7.

BioNumbers BNID 111413 resolves as round 1 found: the saved page `967d89ae...html` still hashes to its sidecar.

## 3. (b) Quotations

The record holds 51 double-quoted fragments. Of these:

- 46 quote a source.
- 2 quote the repository: Q47 (line 474) and Q48 (line 500).
- 3 are labels or the record's own phrase: Q32 "MM" (line 258), Q49 "Excerpts file" (line 512) and Q51 "from memory"
  (line 554, the record's phrase at lines 543, 545, 549 and 550).

The saved sources are unchanged since round 1:

- The nine pages with sidecars hash to the sidecar and to their names.
- The three without sidecars hash as in round 1.
- Round 1's text renderings were rebuilt, and the 148 files rebuilt are byte-identical.

The comparison normalises whitespace and splits at "..." into segments that must appear in order. **All 46 source
quotations are in their saved source**: 42 exactly, and 4 after typography only (C8).

| Q | Line | Saved source | Result | Second rendering |
|---|---|---|---|---|
| 1 | 81 | BioNumbers page | exact | none (version of record not open) |
| 2-4 | 81 | excerpts file, Bar-Even abstract | exact | Europe PMC abstract: exact (Q4 is in the abstract, not on the BioNumbers page) |
| 5 | 82 | excerpts file, Borger abstract | exact (2 segments) | Europe PMC abstract: exact |
| 6 | 83 | Kroll | typographic (dash) | not needed |
| 7 | 83 | Kroll | exact | not needed |
| 8 | 84 | ENKIE | typographic (subscript tags; 2 segments) | not needed |
| 9-11 | 85 | Bennett excerpt file | exact | NCBI BioC: exact (Q9 after subscript notation) |
| 12 | 86 | Park connector output | typographic (underscore subscript) | not needed |
| 13-16 | 86 | Park | exact | not needed |
| 17-19 | 87 | Dourado | exact (Q17 in 2 segments) | not needed |
| **20, 21** | **102** | **Kroll (new since round 1)** | **exact** | not needed |
| 22, 24 | 175, 179 | Park (Q24 new) | exact | not needed |
| 23, 25 | 176, 191 | Dourado | exact | not needed |
| 26, 27 | 243-244 | Buchwald | exact | not needed |
| 28 | 249 | excerpts file, Goldbeter | exact | Europe PMC abstract: exact |
| 29, 30 | 250 | excerpts file, Huang | exact | Europe PMC abstract: exact |
| 31 | 254 | excerpts file, Estrada | exact | Europe PMC abstract: exact |
| 33 | 311-312 | excerpts file, Domingo (Consensus) | exact | Europe PMC abstract: exact |
| 34 | 312-313 | excerpts file, Veitia (Consensus) | exact (2 segments) | Europe PMC full text: exact |
| 35 | 331 | excerpts file, Wu | exact | Europe PMC abstract: exact |
| 36 | 334 | Mortensen | typographic (dash) | not needed |
| 37 | 335 | Keramidas | exact | excerpts file and Europe PMC abstract: exact |
| 38 | 337 | Sulzer connector output | exact | excerpts file: exact |
| 39, 40 | 382 | excerpts file, Herman | exact | Europe PMC abstract: exact |
| 41 | 384 | excerpts file, Blazey (Consensus) | exact | Europe PMC abstract: exact |
| 42, 43 | 384 | excerpts file, Purich (Consensus) | exact | OpenAlex abstract: exact |
| 44 | 386 | Bennett excerpt file | exact | BioC: exact |
| 45, 46 | 410-411 | excerpts file, Hoppe | exact | Europe PMC abstract: exact |
| 47 | 474 | row 9.167, `docs/open_decisions.md` line 277 | exact | - |
| 48 | 500 | settle-point record line 743 | **not word for word** (C4) | - |
| 50 | 533 | excerpts file, Bar-Even abstract | exact | Europe PMC abstract: exact |

The second renderings are round 1's saved copies:

- Europe PMC abstracts and full text, from `satc_mech_pages/`.
- The BioC rendering of Bennett, `872c781ff3f9f1e6.txt`.
- The OpenAlex copy of Purich, `485de2e856e0d4f9.txt`.

The five Consensus quotations (Q33, Q34, Q41, Q42, Q43) each match a second rendering, as CLAUDE.md's Consensus line
asks. The two quotations the fix pass added (Q20, Q21) are word for word in Kroll's saved text, as its log says.

## 4. (c) References

Resolved as stated (read-only, this worktree, 12 December 2026):

- **Header.**
  - Settle-point question 17 is at lines 741-743 of `settle_point_as_decided_2026-12-08.md`.
  - `...check.md` holds B1-B4 (lines 22, 51, 72, 106), `...mech.md` holds B1 and B2, and `...fix.progress.md`
    exists.
  - For "part (c)", see C2.
- **Decision rows.**
  - 9.167 is at line 277, 9.81 at line 201, 9.76 at line 196 and 9.168 at line 278.
  - 9.81's addition of 6 November 2026 has notes (1) to (4). Note (2) holds the map and "1/e^2"; note (3) holds the list
    the record gives; note (4) names calcium as the likeliest case.
  - Amendment item 29 is at `docs/preregistration.md` line 2474.
- **Code.**
  - `cofactor_edges.py` and `tag_currency_metabolites.py`: as in section 1.
  - `linear_response_encoder.py` line 38.
  - `build_physiology_graph.py`: line 220 (`product_opposes`, "linearised mass action"), lines 313-314
    (`g_alpha_regulates_effector`, +1 Gs, -1 Gi/o), and lines 239 and 244 (`expand_complex`, `interaction_sign`).
  - `neurotransmission_regulation.py` (`RCPT_` nodes, lines 8 and 60).
  - `drug_entry_nodes.py` (`sequesters`, `clears`, lines 80-82).
  - `reactome_import.py` parameter `catalysis_relation` (line 250), with `catalyzes_reverse_transport` in
    `tests/test_reactome_import.py` lines 417-435.
  - For `driving_force`, see C1.
- **Data.** `data/releases/v0.4/graph/edges.parquet` holds 94,786 edges of 3 types (product_of, substrate_of,
  catalyzed_by), all of sign +1. For `data/processed` and the CollecTRI path, see C5.
- **Scripts beside the record.** All three were rerun with output to the scratchpad:
  - `_e_error` and `_derivation_checks` reproduce their saved `.txt` byte for byte.
  - `_collectri_mutual_repression`, given the main checkout's pinned file, reproduces its `.txt` byte for byte
    (47,640; 8,003; 914; 65). All 18 pairs named in 5.2 are in its list.
- **Arithmetic the record states.** Each item reproduces to the rounding shown:
  - Table 3.3: all 25 cells, from e = r / (1 + r) with r = e0 / (1 - e0) 10^(+-sigma). This includes the 0.70 and 1.01
    rows that are only in the fix log (step 5).
  - Wrong side of 0.5: 0.075 and 0.103 for e 0.05, and 0.249 and 0.276 for e 0.2 (the record's "7 to 10%" and "25 to
    28%").
  - The floor, 0.81 log10 3.4 / log10 4.1 = 0.70 (5.0-fold).
  - ENKIE's sqrt(1.38 x 0.54) = 0.86 (7.3-fold).
  - The ratios 1.27 and 1.44 ("1.3 to 1.4").
  - The square roots of Kroll's squared errors in 3.2.
  - D3's 3^(1/4) = 1.32.
  - The GABA-A spread 13.4 / 0.17 = 79 ("80-fold").
  - The loads of 5.1 (0.05 to 0.09, 0.33 to 0.67, below 0.003, 0.04 to 0.3).

  D4 (the falling form, its ceiling and the competitive case) and D5 were checked symbolically (sympy; residual 0
  each). For 6.4 against 6.5, see N2.
- **Internal pointers.** Every "section n", "n.m", "4.1 D4", "question 7" and option letter in sections 2 to 7 leads to
  what it names.
  - The 9 + 18 count of line 19 matches section 8's two tables.
  - All nine tables are regular: 4.2 has 26 rows of 5 cells.
  - Section 9's files all exist beside the record. The fix pass's tools folder exists and its pages folder is empty, as
    its log says.
- **Saved pages.** As in section 3; for the three without sidecars, see C9.

## 5. Not checked

- Support: whether any source bears out the sentence citing it, including every number attributed without quotation
  marks (Kroll's and ENKIE's statistics, the EC50s and Km values of 4.3, Bennett's counts). That is the substance check,
  on Fable.
- The fetch outcomes the fix log reports (publisher 403, github 403, Europe PMC timeout at about 19:23 UTC). No pages
  were saved for them, so there is nothing to compare beyond the log.
- Licences and bibliography entries, owed separately on Opus.
