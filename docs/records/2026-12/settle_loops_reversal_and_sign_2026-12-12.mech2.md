# Mechanical check, round 2, of `settle_loops_reversal_and_sign_2026-12-12.md` (pass SETTLE-LOOPS, after the fix pass)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)). It checks three things: (a) each cited work exists; (b) each quotation is word for word in its saved
source, or in a second rendering of it; (c) each line, section, page, table or file reference points where it says.
**Whether a source supports what it is cited for was not judged.** Outside the scratchpad, this check wrote only this
file and its progress log (`settle_loops_reversal_and_sign_2026-12-12.mech2.progress.md`). Nothing else was edited and
nothing was committed. No source text was printed to the transcript: quotations were compared by script, which printed
only the record's line number, the opening characters of the record's own fragment, a match level and a file name.

**What was checked.** The record in the working tree has 1,232 lines (SHA-256 `7a49800e059c0db7...`, uncommitted).
Round 1 (`.mech.md`) checked the version in `cef1675e`, which has 878 lines (`a35e5e5034de536f...`). Against
`cef1675e` the diff adds 354 lines in 17 hunks and removes or changes none. So round 1's results on the original text
still hold, and this round checks the additions in full: lines 8-15, 74-94, 320-360, 384-406, 477-484, 539-590,
637-680, 719-722, 740-751, 837-862, 900-903, 963-991, 1018-1031, 1048-1052, 1078-1101, 1128-1130, 1172-1174,
1204-1217 and 1227-1232. It also checks what became of round 1's findings.

This check's tools and outputs are in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/MECH2-SETTLE-LOOPS/`:

- `tools/extract_ids.py` (round 1's), `tools/build_urls.py`, `tools/fetch_paced.py` and `tools/resolve.py`
  (identifiers), with output `out/resolve_output.txt`;
- `tools/list_added_quotes.py` and `tools/check_added_quotes.py` (quotations), with output
  `out/added_quote_check.txt`;
- `tools/gene_rules.py` (cobra 0.32.1 on the pinned v2.1.1 copy, read only), with output `out/gene_rules_output.txt`;
- `tools/source_details.py` and `tools/source_details2.py` (counts and booleans only), with output
  `out/source_details_output.txt`;
- `pages/`: three Europe PMC REST searches made through `experiments/read_public_page.py` of this checkout, two
  seconds apart, each with its sidecar: `4b72f750195f2819.txt` (by PMID, 19:31:05Z), `e243d0611e7372b3.txt` (by
  PMCID, 19:31:29Z) and `ed3bdd8e931d1366.txt` (by DOI, 19:31:59Z).

## 1. Summary

**Blocking: none.**

**Round 1's blocking finding (B1, the BRENDA tyrosine row) has been met.** The additions at lines 91-94, 837-862,
900-903, 1048-1052 and 1099-1101 say three things, and each holds:

- **The row exists.** Line 3972 of `configs/brenda_metabolite_enzyme_regulation.csv` is the L-tyrosine `inhibits`
  P07101 row, with 3 records and 3 references. The row is present at HEAD, at `551e61aa` and at `7b93828f`, and was
  first added in `39af2986` on 14 October 2026. The table holds 15 rows on P07101, 11 of them `inhibits`. Line 3754 is
  L-phenylalanine, with one record.
- **Where the edge lands.** The edge runs from the metabolite's cytosolic copy to the enzyme's node
  (`brenda_enzyme_regulation.py` lines 28-31, 59-66 and 70-83). Each pair enters "at sign alone" (line 22).
- **The constant is missing.** Row 9.167 holds "(Km, Ka or Ki)" and says the extraction has been written and waits
  on the release.

One cell that round 1 named is not amended: the Q5 "Options" cell at line 72, "an inhibiting edge where a source
names it". The S4 addition (lines 1048-1052) covers the same ground, and the cell's general wording does not
contradict it.

**Non-blocking, new in the additions (8).**

- **M1. "Splits them" (lines 343-345): T1 is a fresh draw, not a split of K4's 701.** The record says that K4 reports
  701 changed verdicts in 20,000 and that "The check's test T1, with the same settings, splits them": 527 one way and
  166 the other.
  - 527 + 166 = 693, not 701.
  - T1 uses seed 1, as `CHECK-SETTLE-LOOPS/scope_checks.py` line 3 shows; its comment says "seed differs". K4 uses
    seed 0 (`derivation_checks.py` line 5). The generator settings are otherwise the same.
  - The three-to-one ratio holds on T1's own numbers.

  Fix: write that a fresh draw of 20,000 with the same settings and another seed changed 693 verdicts, 527 of them
  one way and 166 the other. `.check.md` B2 (3) carries the same slip.
- **M2. "Three of the works behind those sentences were read" (lines 641-642) is true of two.**
  - In Savtchenko et al.'s full text (`1f8c1b8867f70933.txt`), the GAT-3 sentence is followed by references 18, 19
    and 20. Reference 18 is Heja 2009 (PLoS One, e7153) and reference 19 is Heja 2012 (BMC Biol). Reference 20 is
    Kirischuk et al., which was not read.
  - Kersante et al. 2013 is Savtchenko's reference 17. It is cited at six other places and not at either sentence.
    The other sentence, "GABA transporters in neurons and astrocytes ...", cites reference 11.

  Fix: say that two of the three references behind the GAT-3 sentence were read, and that Kersante et al. is
  Savtchenko's reference 17, read for its own finding.
- **M3. Line 987 misquotes the record's own R6.** The quotation "A cycle of the plain iteration on a two-node loop is
  never the system's" drops two words: the original (line 958) reads "is never read as the system's". Fix: quote it
  as written.
- **M4. "9.168's first row" appears twice more (lines 849 and 1051).** These are new instances of round 1's N3. In
  the operator table, section 1.1 of `docs/records/2026-12/non_sum_aggregators_2026-12-09.md` (lines 222-225), row 1
  is the catalyst group alone and row 2 holds the substrate FACTORs. Row 4 is "multiplying rows 1 to 3". So the
  product that combines catalyst and substrates is rows 1, 2 and 4, not the first row. Fix: cite the table's file and
  its rows.
- **M5. The list of works the additions quote leaves one out (lines 1211-1212).** The list names works 4, 5, 6, 15,
  18 and 31 to 33. Line 386 also quotes Fornasiero et al. 2018 (work 8): "the proteome", word for word in
  `9706a1ae55a0e3c1.txt`. Fix: add work 8.
- **M6. The gene counts at lines 750-751 are given in reverse order.** The text says "`MAR04691` and `MAR09613`,
  whose rules hold three and four carrier genes". On the pinned v2.1.1 copy, `MAR04691` has four genes (SLC6A13 or
  SLC6A12 or SLC6A11 or SLC6A1) and `MAR09613` has three (SLC6A13 or SLC6A11 or SLC6A1). Lines 678-680 give them
  correctly. Fix: write "four and three".
- **M7. Line 325 cites 2.1's per-loop figures as per-pool ones.** Line 325 says "2.1: a pool has a median of 3
  consumers and up to 79". Section 2.1 (lines 152-153) gives the distribution "Per loop, the number of reactions that
  consume the same substrate node": quartiles 2, 3 and 13, maximum 79. The maximum is the same either way, but the
  median of 3 is a per-loop median. Fix: write "per loop, a median of 3 consumers of the substrate, up to 79".
- **M8. The additions' evidence is held only in the scratchpad.** Three sets of files are cited as evidence, and
  each exists and matches what the additions say:
  - the check's tests T1 to T4, `CHECK-SETTLE-LOOPS/scope_checks.py` with its output (line 359);
  - the size derivation, `FIX-SETTLE-LOOPS/back_flux_bound.py` with its output (line 583);
  - `FIX-SETTLE-LOOPS/pubmed_abstracts_fix_pass.md` (lines 1172-1174), whose SHA-256 is `3ae85beaf23931c6...`, as
    the fix log says. It is the only saved copy of the quotations from works 31 to 33.

  The original record put its own scripts beside it (`derivation_checks.py`). The fix log says these files were left
  out only because that pass was told to edit only the record, and a scratchpad can be cleared. Fix: copy the scripts,
  their outputs and the excerpt into `settle_loops_reversal_and_sign_2026-12-12/`, and cite them there.

**Non-blocking, carried from round 1 and not applied.** The record says so itself (line 15), and every one still
stands as round 1 describes it:

- N1: "the 2.0.1 count" of 5,713, at lines 683 and 1122 (that count is 5,714).
- N2: counts with no saved output.
- N3: "9.168's first row" (see also M4).
- N4: Walker's abstract save is not named in row 10.
- N5: Schwanhausser's "mouse fibroblasts" (line 368).
- N6: the quotation from the brief (line 1123).
- N7: "`data/processed` is empty" (line 28); the directory does not exist.
- N8: the second source for PMC1214416.
- N9: `check_quotations.py` is still untracked and still not in the file list at lines 56-58.
- N10: section 9's "Owed before the record is committed" (lines 1224-1225) is still unamended. The addition at line
  1227 does not touch it, and the registry and three commits already hold the record.

**Notes, not findings.**

- **Heja et al. 2012, "rat hippocampus" (line 646).** "Hippocampus" is in the abstract. "Rat" is only in the
  PubMed and Europe PMC record's MeSH terms (Rats), not in the abstract text. This is consistent with "according to
  PubMed".
- **Line 968, "D (J - I) ..., which is the quantity item 40 (4) names".** Item 40 (4) (preregistration lines
  4030-4048) registers stability "under equal response rates" and compares the Jacobian's eigenvalues with one; it
  does not write D. D (J - I) is the record's own notation, from result 2 at line 291. At equal rates the two agree.
- **Line 852, row 9.167.** At an enzyme the row names "a Km of BRENDA's release", and "(Km, Ka or Ki)" is word for
  word in it. The extractor the row names, `experiments/extract_brenda_kinetics.py`, reads `ki_value` as well. So "by
  an extraction that is written" holds for a Ki.
- **Lines 844-846, "the enzyme's protein node".** That is the case after the gene/protein split. Before the split,
  the module lands the edge on the gene node (lines 73-78).
- **Self-quotations.** Some differ from the original in case only: lines 334, 398, 478, 481, 558, 743, 977 and
  1216. Line 547's nested quotation uses single quotes where the original (line 232, section 2.2) has double quotes.
  "below the bound" and "stable" (line 340) are scare quotes, not quotations.

## 2. (a) Cited works

The current record holds 38 PMIDs (39 with Griffith 1968's 5727239, which is split over two lines), 18 PMCIDs and 33
DOIs. The new ones since round 1 belong to works 31 to 33:

- PMIDs 19777062, 22420899 and 23381899;
- PMCIDs PMC2744931, PMC3342137 and PMC3678035;
- DOIs 10.1371/journal.pone.0007153, 10.1186/1741-7007-10-26 and 10.1113/jphysiol.2012.246298.

**Europe PMC.** All 39 PMIDs, all 18 PMCIDs and all 33 DOIs resolve, and each PMCID and DOI maps back to its row's
PMID. Rows 1 to 33 of section 8 agree with Europe PMC's core record on PMCID ("none" included), DOI, first author,
year, volume, page range, journal abbreviation and the review flag:

- 31 is Héja et al. 2009, PLoS One 4:e7153;
- 32 is Héja et al. 2012, BMC Biol 10:26;
- 33 is Kersanté et al. 2013, J Physiol 591:2429-2441.

**PubMed connector (second route).** `convert_article_ids` on the three new PMCIDs returns the same PMID and DOI for
each.

## 3. (b) Quotations

The added lines hold 83 double-quoted fragments and no typographic quotation marks.

**Literature (36 fragments).**

- **All are word for word in the copy named, after whitespace normalisation.** These are works 4 (Park, connector
  full text), 5 (Fernstrom and Fernstrom, abstract), 6 (Novak and Tyson, connector full text), 8 (Fornasiero, EPMC
  XML), 15 (Wu, Wang and Richerson, abstract) and 18 (Savtchenko, EPMC XML).
- **Works 31 to 33.** Each fragment is word for word in the fix pass's connector excerpt. As a second rendering, each
  is also word for word in Europe PMC's abstract from this round's search, and the parts the check also quoted are in
  its own excerpt (`CHECK-SETTLE-LOOPS/pubmed_second_sources.md`).
- **One stated absence.** Line 667 says "GAT-1" does not occur in Wu 2001's abstract. It occurs 0 times in the pass's
  save and in Europe PMC's rendering.

**Repository (4 fragments).** All are word for word:

- "at sign alone": `brenda_enzyme_regulation.py` line 22;
- "(Km, Ka or Ki)": `docs/open_decisions.md` row 9.167, line 277;
- "No gene is chosen by analogy": CLAUDE.md;
- "misclassifies in both directions": `settle_point_as_decided_2026-12-08.md`.

**The record's own text (36 fragments, compared with the record at `cef1675e`).** All are found, with three
exceptions:

- M3, line 987, is not word for word;
- line 547's inner quotation marks differ from the original's;
- line 340's two fragments are scare quotes.

There are also case-only differences, listed under the notes in section 1.

**Terms and headings (7 fragments).** For example "Addition, 12 December 2026", "The departure it cites" and "is
sourced at". These are not quotations.

**The pass folder.** It holds 42 saves, 40 Europe PMC answers and 2 PubMed connector full texts. All 42 sidecar
SHA-256 values match their files.

## 4. (c) References

**Into the repository and the pinned model.**

- **The BRENDA table and module.** As in section 1.
- **The gene rules (lines 678-680).** These hold on the held v2.1.1 copy. That copy's `Human-GEM.xml` SHA-256 is
  `dc0efd8009a8b680...`, matching line 36. Both reactions have bounds [0, 1000]. The model has 12,748 reactions,
  5,668 of them reversible, as line 744 says.
- **Label genes (line 554).** PAH, ABAT and ALDH5A1 are gene perturbations in release v0.4's `evidence_full`.
- **Item 40 (4).** As in the notes.

**Into the scratchpad.**

- **The check's tests.** `CHECK-SETTLE-LOOPS/scope_checks_output.txt` holds every figure the additions take from it:
  - T1: 527 and 166 (but see M1);
  - T2: unstable past a largest edge weight of 2, with the largest eigenvalue of W - I at +0.2 at weight 2.4;
  - T3: two rings at loop gain 5, four at 3 and ten at 1, all unstable and all below 8;
  - T4: 189 unstable of 20,000, all oscillatory, 177 changed by the rates.

  The fix pass's rerun, `FIX-SETTLE-LOOPS/scope_checks_rerun.txt`, is byte-identical, as line 360 says.
- **The size derivation.** `FIX-SETTLE-LOOPS/back_flux_bound_output.txt` holds every value of the table at lines
  568-573 (rho 0.212, 0.0206, 0.0064 and 0.00006; y -1.54, -6.4, -1.04, -1.42, -1.01, -1.13, -1.000 and -1.001) and
  the 0.13 at line 577. It ran 2,000 cases for each form; the largest differences were 5.5e-11 and 1.4e-14, within
  line 582's "5e-11".

**Into the saved sources.**

- **Savtchenko et al.** References 18 to 20 follow the GAT-3 sentence (but see M2). The near-equilibrium statement is
  in the introduction and in the Discussion, and both places cite reference 11, Richerson and Wu 2003 (J
  Neurophysiol 90:1363), as line 661 says. "The GAT-1 inhibitor" and "GAT-3-mediated GABA uptake" with "in the
  absence of GAT-1 activity" are in the full text.
- **Wu et al. 2007.** The abstract names GAT-1 and nonvesicular release (lines 668-669).
- **Heja et al. 2009.** The abstract names no GAT subtype (line 645).
- **Kersante et al. 2013.** Microdialysis, freely moving rats (line 651).
- **Fernstrom and Fernstrom 2007.** The abstract names phenylketonuria and holds no number (lines 555-556).
- **Novak and Tyson 2008.**
  - The quoted sentence on degradation follows the model's setting: p = 2, Kd/Km = 10, "modest" (lines 392-393).
  - Fig. 2f comes before "properly balanced".
  - The pass's progress log holds the passage at step 14 (line 388).
- **Park et al. 2016.** The pyruvate kinase band of -4 to -10 kJ/mol is the first two rows of the table at lines
  568-571, as line 575 says.

**Inside the record.**

- **The header.** It lists sections 0, 3.1, 3.2, 3.5, 4.2, 4.3 (c) and (e), 4.4, 5.4, 5.6, 6.2, 6.3, 6.4, 6.5, 7,
  8 and 9 (line 14). These are exactly the sections that hold additions.
- **The two checks' counts.** "Five blocking faults" and "ten each" (lines 10 and 15), and "one blocking" and "four"
  (lines 1228-1229), match `.mech.md` (B1 and N1-N10) and `.check.md` (B1-B4 and N1-N10).
- **Cross-references.** Section 2.2's "9.1 at the 'roughly 10 to 9' ratio" is at line 232, and "the table above
  writes 0.0001" is at line 525. Section 3.3 lists PER, CRY, IkB and Mdm2. Section 1 says "30 works ..., 24 from
  their abstracts", so 33 and 27 at line 1207 hold. The counts 15,592 and 4,961 are at lines 150 and 290, and result
  2's 701 is at line 296.
- **Every other pointer** to a section, an addition, an option or a question names one that exists.

Not as the record says: M1 to M7. M8 is a durability point, not a wrong pointer.

## 5. Status

Round 2 finished on 12 December 2026, with no blocking findings and 8 new non-blocking ones (M1-M8). Round 1's B1 is
met, and its N1-N10 remain open as the record says. Every work exists. Every literature quotation in the additions is
word for word in its cited copy, and for works 31 to 33 also in a second rendering. Nothing was edited but this report
and its progress log.
