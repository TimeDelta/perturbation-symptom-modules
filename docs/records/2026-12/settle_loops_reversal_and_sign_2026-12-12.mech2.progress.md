# Progress log: mechanical check, round 2, of settle_loops_reversal_and_sign_2026-12-12.md

Opus 5.5, 12 December 2026, under CLAUDE.md "Models", item (3). Checks only (a) existence of cited works, (b) verbatim
quotations, (c) line/section/page/table/file references. Support is not judged. No source text printed to the transcript.

## Step log

- Step 0: started; listed the record directory and the saved-source folder.
- Step 1: read round 1 (`.mech.md`) and the fix pass's log (`.fix.progress.md`). The record is now 1,232 lines
  (SHA-256 `7a49800e059c0db7...`, working tree, uncommitted); against `cef1675e` (878 lines, `a35e5e5034de536f...`)
  the diff is 354 lines added in 17 hunks and none removed or changed, so round 1's results on the original text
  carry over and this round checks the additions in full, plus whether round 1's findings were met. Tools and
  outputs go to `.../scratchpad/fable_queue_1212/MECH2-SETTLE-LOOPS/` (`tools/`, `out/`, `pages/`).
- Step 2: read every added line (8-15, 74-94, 320-360, 384-406, 477-484, 539-590, 637-680, 719-722, 740-751,
  837-862, 900-903, 963-991, 1018-1031, 1048-1052, 1078-1101, 1128-1130, 1172-1174, 1204-1217, 1227-1232). Next:
  identifiers.
- Step 3 (a): identifiers extracted from the current record (`tools/extract_ids.py`, round 1's): 38 PMIDs, 18
  PMCIDs, 33 DOIs (36 strings before the markdown-link duplicates are dropped). New since round 1: PMIDs 19777062,
  22420899, 23381899; PMCIDs PMC2744931, PMC3342137, PMC3678035; their three DOIs. Three Europe PMC REST searches
  (core, JSON) through `experiments/read_public_page.py`, two seconds apart, saved in `MECH2-SETTLE-LOOPS/pages/`:
  `4b72f750195f2819.txt` (PMIDs, 19:31:05Z, 39 hits), `e243d0611e7372b3.txt` (PMCIDs, 19:31:29Z, 18 hits),
  `ed3bdd8e931d1366.txt` (DOIs, 19:31:59Z, 33 hits); sidecar SHA-256 match. `tools/resolve.py`: 39 of 39 PMIDs
  (with Griffith 5727239), 18 of 18 PMCIDs, 33 of 33 DOIs resolve; every PMCID and DOI maps back to its row's PMID;
  rows 1 to 33 all OK on PMCID, DOI, first author, year, volume, page range, journal abbreviation and review flag
  (`out/resolve_output.txt`). Second route: PubMed connector `convert_article_ids` on the three new PMCIDs gives
  the same PMID and DOI for each. Next: quotations.
- Step 4 (b): `tools/list_added_quotes.py` lists 83 double-quoted fragments in the added lines (no typographic
  quotation marks). `tools/check_added_quotes.py` compared each with the copy it is attributed to (pass folder
  saves; this round's Europe PMC searches as a second rendering; the fix pass's and the check's PubMed connector
  excerpts for works 31 to 33; the record at `cef1675e` for quotations of the record's own text; repository files).
  Output `out/added_quote_check.txt`; no source text printed. Literature: 36 fragments, every one L1 (word for word
  after whitespace normalisation) in the copy named. Works 31 to 33: each fragment L1 in the fix pass's excerpt and
  in Europe PMC's abstract (second rendering). "GAT-1" occurs 0 times in Wu 2001's abstract in both renderings, as
  line 667 says. Repository: "at sign alone" (brenda module), "(Km, Ka or Ki)" (open_decisions.md), "No gene is chosen
  by analogy" (CLAUDE.md), "misclassifies in both directions" (analysis): L1. Self-quotations of the record's
  original text: all found except (i) line 987's "A cycle of the plain iteration on a two-node loop is never the
  system's", whose original (line 958, R6) reads "never read as the system's"; (ii) line 547's nested quotation,
  which matches line 232 (section 2.2) once its inner single quotes are read as the original's double quotes; (iii)
  "below the bound" / "stable" (line 340), scare quotes with no original wording. Case-only differences at lines 334,
  398, 478, 481, 558, 743, 977, 1216. Fornasiero's "the proteome" (line 386, work 8) is a quotation from a work
  that line 1212's list of quoted works leaves out. Next: references.
- Step 5 (c), repository and scratch files:
  - BRENDA table at HEAD, `551e61aa` and `7b93828f`: line 3972 is the L-tyrosine `inhibits` P07101 row (3 records,
    3 references), line 3754 the L-phenylalanine row (1 record, 2 references); 15 rows on P07101, 11 `inhibits`; the
    tyrosine row first appears in `39af2986` (2026-10-14). As lines 838-841 say.
  - `brenda_enzyme_regulation.py`: one edge per (metabolite, enzyme) pair, from the cytosolic copy where the base has
    one (line 31, 59-66), to the protein node after the gene/protein split or the gene node before it (lines 70-83);
    "at sign alone" at line 22. Row 9.167 (line 277 of `open_decisions.md`): "(Km, Ka or Ki)" present; the extraction
    "written since 21 November 2026" and waiting on the release; `experiments/extract_brenda_kinetics.py` reads
    `ki_value` as well as `km_value`.
  - Pinned v2.1.1 copy (cobra, read only, `tools/gene_rules.py`, `out/gene_rules_output.txt`): MAR04691 SLC6A13 or
    SLC6A12 or SLC6A11 or SLC6A1 (4 genes), MAR09613 SLC6A13 or SLC6A11 or SLC6A1 (3), both [0, 1000]; 12,748
    reactions, 5,668 reversible. Lines 678-680 and 744 hold; lines 750-751 give "three and four" in the reverse order.
  - Check's tests (`CHECK-SETTLE-LOOPS/scope_checks_output.txt`): T1 527/166, T2 +0.2 at weight 2.4, T3 2 rings at 5,
    4 at 3, 10 at 1, T4 189 of 20,000, all oscillatory, 177 changed; the fix pass's rerun is byte-identical. But T1
    uses seed 1 and K4 seed 0 (`derivation_checks.py` line 5; `scope_checks.py` line 3, whose comment says "seed
    differs"): 527 + 166 = 693, not the 701 of K4, so line 344's "splits them" is a fresh draw, not a split.
  - `FIX-SETTLE-LOOPS/back_flux_bound_output.txt`: every value of the table at lines 568-573 and the "0.13" of line
    577 agree; 2,000 cases each; largest differences 5.5e-11 and 1.4e-14.
- Step 6 (c), saved sources and internal references (`tools/source_details.py`, `tools/source_details2.py`, output
  `out/source_details_output.txt`; counts and booleans only):
  - Savtchenko full text: the astroglial GAT-3 sentence is followed by references 18, 19, 20 (b18 = Heja 2009 PLoS
    One, b19 = Heja 2012 BMC Biol, b20 = Kirischuk et al., not read). Kersante 2013 is reference 17, cited at six
    other places, not behind either sentence. So line 641-642 "Three of the works behind those sentences" holds for
    two. The baseline near-equilibrium sentence is in the untitled introduction and the "neurons and astrocytes"
    sentence in the Discussion, both citing ref 11 = Richerson and Wu 2003, J Neurophysiol 90:1363: line 661 holds.
  - Wu 2007 abstract names GAT-1 (5 in EPMC, 6 in the pass save) and nonvesicular release: line 668-669 holds. Heja
    2009 abstract: no GAT subtype (0): line 644-645 holds. Heja 2012: "hippocampus" in the abstract; "rat" only in
    PubMed/EPMC MeSH (Rats), not in the abstract. Kersante: microdialysis, freely moving, rats: present. Fernstrom
    2007: phenylketonuria present, no digit in the abstract: line 555-556 holds. Novak and Tyson: p = 2 and
    Kd/Km = 10 and "modest" within 1,500 characters before the quoted sentence; Fig. 2f before "properly balanced".
  - Pass log step 14 holds the Novak-Tyson passage (line 388). 2.1's "quartiles 2, 3 and 13 ... maximum 79" is per
    loop, which line 325 cites as per pool. 3.3 lists PER, CRY, IkB, Mdm2. Section 1 says 30 works, 24 from
    abstracts (so 33 and 27 at line 1207 hold). `.check.md`: 4 blocking, N1-N10; `.mech.md`: 1 blocking, N1-N10.
    Every section the header (line 14) lists has an addition and no other section does.
  - 9.168's table (`non_sum_aggregators_2026-12-09.md` section 1.1): row 1 is the catalyst group, row 4 multiplies
    rows 1 to 3; the additions at lines 849 and 1051 call the product "9.168's first row" again (round 1 N3).
  - Item 40 (4) (preregistration lines 4030-4048): equal-rate stability and the Jacobian's eigenvalues against one;
    no D. Line 968's "D (J - I) ..., which is the quantity item 40 (4) names" is the record's own generalisation.
  - v0.4 evidence_full holds PAH, ABAT and ALDH5A1 as gene perturbations (line 554). Pass folder: 42 saves, 42 sidecar
    hashes match. `check_quotations.py` still untracked; section 9's "Owed before the record is committed" still
    unamended.
- Step 7: report written (`.mech2.md`). Finished.
