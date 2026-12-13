# Mechanical check, round 1, of `settle_loops_reversal_and_sign_2026-12-12.md` (pass SETTLE-LOOPS)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)). It checks three things: (a) each cited work exists; (b) each quotation is word for word in the saved source
it is cited from, or in a second rendering of it; (c) each line, section, page, table or file reference points where
it says. **Whether a source supports what it is cited for was not judged**; that is the substance check, on Fable.
Outside the scratchpad, this check wrote only this file and its progress log
(`settle_loops_reversal_and_sign_2026-12-12.mech.progress.md`). The record, its log and the folder beside it were not
edited, and nothing was committed. Source text was not printed to the transcript. Quotations were compared by script,
which printed only the record's line number, the first characters of the record's own fragment, a match level and a
file name.

Checked: the record as committed in `cef1675e` (878 lines, SHA-256 `a35e5e5034de536f...`; the working tree matches it),
its progress log (steps 1 to 24), and the folder beside it. That folder holds ten tracked files and an untracked
`check_quotations.py`. The pass folder
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-LOOPS_pages/`
holds 44 saves: 42 Europe PMC answers and 2 PubMed connector full texts. Each has a sidecar whose SHA-256 matches its
file (44 of 44).

This check's tools and outputs are in the scratchpad beside the pass folder, under `MECH-SETTLE-LOOPS/`:

- `tools/inventory.py`: sidecar hashes, and the records each save holds.
- `tools/extract_ids.py` and `tools/resolve_ids.py`: identifiers.
- `tools/list_quotes.py`, `tools/check_quotes.py` and `tools/check_quotes_by_file.py`: quotations. Their outputs are
  `quote_check_output.txt` and `quote_check_by_file.txt`.
- `tools/check_repo_quotes.py`: repository quotations, output `repo_quote_check_output.txt`.
- `tools/check_source_refs.py`: tables, equations and numbers in the saved sources, output `source_refs_output.txt`.
- `tools/recount.py`: cobra on the pinned SBML files, read only; output `recount_output.txt`.
- `pages/`: three Europe PMC REST searches through `experiments/read_public_page.py` of this checkout, each with its
  sidecar: `209bf7a2a3f0fc84` (18:58:43 UTC), `39f4a886c37f28d4` (18:59:03) and `1e3712f9292b1957` (18:59:07).

## 1. Summary

**Blocking (1).**

- **B1. The BRENDA table holds the row that lines 611-613 say it lacks.** The record says that
  `configs/brenda_metabolite_enzyme_regulation.csv` "holds `inhibits` rows on tyrosine hydroxylase (P07101) for
  dopamine, adrenaline, dihydrobiopterin and others, and none for tyrosine, so the inhibiting half is absent". In
  fact, line 3972 of that file is `MAM03101,P07101,inhibits,-1.0,3,1.14.16.2,3,...,L-tyrosine` (three BRENDA
  records). The row is present at `551e61aa` (the commit the record says it read), at HEAD and at `origin/main`
  (`7b93828f`). It was added in `39af2986` on 14 October 2026. The same file also holds L-phenylalanine `inhibits`
  P07101 (line 3754). By the docstring of `mechanistic_pathway_learning/graph/brenda_enzyme_regulation.py` (line 1),
  these rows become metabolite-to-enzyme edges.
  - **Statements that rest on the absence.** "the inhibiting half is absent" (line 613); 5.6's "the departure is a
    missing edge and a missing constant" (lines 651-652); the section-0 row for Q5, "an inhibiting edge where a source
    names it" (line 63); option S4 (lines 748-751) and owner question 9 (lines 772-773), both of which propose to
    curate that edge.
  - **Fix.** Correct by a dated addition. Say that the table holds the row, and say what the record then finds
    missing (for example the constant, or where the edge lands). Whether that changes 5.4's verdict is a matter for
    the substance check.

**Non-blocking (10).**

- **N1. Item 27's 5,713 is not the 2.0.1 count (lines 481 and 796).** The Human-GEM 2.0.1 copy at
  `data/raw/Human-GEM/model/Human-GEM.xml` of the main checkout (its yml says version 2.0.1) has 5,714 reactions with
  cobra's reversibility flag. Release v0.4's `graph_full/graph_summary.json`, built on 2.0.1, also gives
  `"reversible_reactions": 5714`. No saved output of the pass holds a 2.0.1 count. The record's point stands: 5,713 is
  not the v2.1.1 count of 5,668. Fix: write "one fewer than the 2.0.1 count of 5,714", or drop the attribution.
- **N2. Some numbers are cited to files that do not hold them.** Section 2.1's heading cites `loops.py` and
  `loops_output.txt`, but no saved output holds:
  - 2,870 genes (line 112);
  - the 0.995 quantile's value of 143 (line 115);
  - "49 names" (line 115);
  - section 7.1's degrees (MAM03089c 143, tyrosine 133, phenylalanine 134), and that arginine and L-carnitine are
    tagged (lines 781-787).

  `load_gem.py` prints the gene count, but its output was not saved. `tools/recount.py` reproduces every one of these
  numbers on the pinned v2.1.1 SBML: 2,870; 143; 257 nodes under 49 names; 143, 133 and 134; `MAM01365c` and
  `MAM02348c` tagged. So the numbers are right and only their file reference is missing. Fix: save `load_gem.py`'s
  output and a currency summary beside the record, and cite them.
- **N3. "9.168's first row" and the other "rows" of 9.168 point to a table that is in another file.** Row 9.168 of
  `docs/open_decisions.md` has no table of its own. It says "Each row of the operator table", and that table is
  section 1.1 of `docs/records/2026-12/non_sum_aggregators_2026-12-09.md`.
  - **"First row" (lines 241, 674).** Row 1 of that table is the catalyst group alone. The substrate FACTORs are
    row 2, and row 4 multiplies rows 1 to 3. So "the first row … gives (1 + y_E)(1 + f(y_S)) - 1" points at only
    one of the factors in the product.
  - **"9.168's row for `VM_c`" (lines 587, 745).** This is row 11 there.
  - **"9.168's shared-denominator row" (line 742).** 9.168 lists "a shared denominator" among its candidate
    operators. In the table it is the SITE form, which appears in several rows.

  Fix: cite the table's file and its row numbers (rows 1 and 2 for the product law, row 11 for `VM_c`).
- **N4. One Walker et al. 2010 quotation is word for word only in a copy that section 8 does not name (line 323).**
  The quotation "the combination of delay with feed-forward and feedback loops in the pituitary-adrenal system is
  sufficient" is word for word in the abstract save `3675dc3f2a11352e.txt`. That save is named in the pass's log
  (step 13) but not in section 8, row 10, which names only the full text `ae32b4ca08627b2d.txt`. In the full text the
  same sentence matches only after folding an en dash: it reads "pituitary–adrenal". Fix: add the abstract save to
  row 10.
- **N5. A cell in the 3.2 table gives a detail that the copy read does not hold (line 295).** The Schwanhausser et al.
  2011 row gives "mouse fibroblasts" as where the measurement was made. The only copy read is the abstract,
  `4a1372a314e7efd5.txt`, which says "mammalian cells" and names neither mouse nor fibroblasts. Fix: mark the cell
  type as not taken from the copy read, or read the full text.
- **N6. The quotation from the pass's brief cannot be checked (line 797).** "the pinned v2.1.1 files the code names"
  is in no file found: not in the worktree and not in the queue folder `fable_queue_1212/` outside its saved pages.
  The record says so itself (section 9). Fix: save the brief beside the record, or drop the quotation marks.
- **N7. "`data/processed` is empty" (line 19).** The directory does not exist, either in this worktree or in the
  main checkout. The conclusion stands (no v5 graph on this machine). Fix: write "does not exist".
- **N8. The account of routes on lines 101-104 leaves one of four failures unexplained.** It names four PMCIDs whose
  Europe PMC full text failed: PMC2796343, PMC4912430 and PMC6762542 (500) and PMC1214416 (502). It then says the
  connector "returned the first two", and that PubMed Central sends no full text for PMC6762542. It does not say
  whether the second source was tried for PMC1214416 (Kacser and Burns 1981, which section 8 says was read from the
  abstract). Fix: say whether the connector was tried for it, and with what result.
- **N9. `check_quotations.py` is untracked.** Section 9 names the script as the pass's own check, beside the record.
  It is on disk in the folder but untracked (it is not in `cef1675e`), and it is not in the file list at lines 47-49.
  Fix: list it and commit it with the folder.
- **N10. Section 9's last sentence is out of date.** It says registration is "Owed before the record is committed".
  The registry now holds the record (`configs/documentation_registry.json` line 5408), and the record has been
  committed in `436cf068`, `3139d1aa` and `cef1675e`. Fix: a dated addition.

**Notes, not findings.**

- **"not evidence" (line 97).** This is the status heading of
  `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md` (line 15), which attributes it to the
  owner. The owner's own words there are "they should not be counted as evidence of anything moving forward".
- **"level that does not settle" (line 284).** The registered text has "A level that does not settle" (preregistration
  line 4037); the two differ only in case.
- **Rounded or abbreviated figures.** The table in section 4.2 writes 16,307.6 as "16,000-fold". The record writes
  "to 1e-15" where the largest K7 difference is 1.6e-15. Both are within rounding.

## 2. (a) Cited works

All 36 PMIDs resolve in Europe PMC (the record's 35, plus Griffith 1968's 5727239, which is split over lines 859-860).
So do all 15 PMCIDs and all 30 DOIs. Every PMCID and DOI maps back to the PMID the record pairs it with.

For each of the 30 rows of section 8, these fields agree with Europe PMC's core record: PMCID ("none" included), DOI,
first author, year, volume, page range, journal abbreviation, and the review flag. The other works named also agree:

- 23407496 is the published erratum, Nature 495:126-127 (2013).
- 22677921 is Fernstrom 2013, Amino Acids 45:419-430.
- 22421436 is Lovatt 2012, PNAS 109:6265-6270.
- 5727239 (Griffith 1968) and 1731757 (Wallimann 1992) hold no abstract.
- 30260315 is Düsterwald et al. 2018, eLife 7:e39575, as `membrane_potential.py` line 44 also cites it.

The Thron 1991 search (`b62b08ae43b70489.txt`) returned 0 hits.

As a second route, the PubMed connector's `convert_article_ids` was run on the 15 PMCIDs: each maps to the same PMID
and DOI. On the 15 PMIDs the record gives with "none", PubMed lists no PMCID either. Europe PMC flags both connector
full texts as author manuscripts (NIHMS767915 for PMC4912430 and NIHMS161063 for PMC2796343), as section 8 says. The
saved JSON does not itself carry that mark.

## 3. (b) Quotations

The record holds 107 double-quoted fragments; it uses no typographic quotation marks. They fall into three groups:

- 70 quote the literature;
- 31 quote repository files, or the pass's brief (one);
- 6 are the record's own terms: "substrate", "product", "Backwards", "EPMC record", "EPMC XML", "PubMed connector".

**Literature (70).** Each quotation was compared with the saved copy of the work it is attributed to. In saves that
hold several records, the comparison used the right record (for example, `937b7fd2cebf6b3b.txt` holds Quinsey 1998
and Badawy 1982, and `00bbd3af4ec55512.txt` holds both Small and Kacser papers).

- 68 are word for word after whitespace normalisation.
- 2 contain an ellipsis, and their parts are word for word and in order: Sharova 2009 at line 293, and Wallimann 2011
  at line 498.
- None needed folding of case or characters, and none was missing.
- Every quotation is in a file that section 8 names, except line 323 (N4).
- Details: Park 2016's "K_m_" (line 192) is word for word in the connector copy, as the record explains. Wu, Wang
  and Richerson 2001's "0.05-100 microm" (line 451) is Europe PMC's rendering, as the record says. Line 322's Walker
  quotation carries the en dash of the full text, as the full text does.

**Repository (29 checked at the place named).** All are word for word, once comment markers and whitespace are
normalised:

- CLAUDE.md: "Models" (line 271), "A measurement carries the graph it was taken on" (45), and "Compound",
  "medication" and "treatment" (527).
- The analysis, `settle_point_as_decided_2026-12-08.md`: "Needs a Fable pass" (708), A2's "cannot be represented"
  (201), C1's "misclassifies in both directions" (451), "not open" (554, inside "not open choices"), and "drive a
  reversible reaction backwards" (774, item 5 of section 5; also preregistration line 2144).
- Preregistration item 27: the owner's sentence (2145), "makes the rate deviation negative … baseline" (2150), and
  "15,851 such pairs" and "5,713 reversible Human-GEM reactions" (2177).
- Item 37f (2): "for every node" (3138) and "activity not being able to fall below zero" (3139).
- Item 40 (4): 4037 (case only) and "reads the continuous-time condition" (4048).
- Row 4.10's resting-direction clause (`docs/open_decisions.md` line 61) and row 9.168's "reversible law" (278).
- The encoder header: "partial redundancy …" (59) and "15,867 such pairs" (140).
- `build_physiology_graph.py`: "15,867 / such pairs" (216-217).
- `membrane_potential.py`: "I=g(Vm-E)" (27) and "is positive feedback and its fixed point is unstable" (32-33).
- `ACTION_TYPE_SIGN`: "PARTIAL AGONIST": 0.5 (line 123 of its module).

The quotation from the brief cannot be checked (N6).

## 4. (c) References

**Into the saved sources.** Each of these points where the record says:

- Novak and Tyson's Table 1 is at the end of the connector copy. It holds 2 min (the phosphofructokinase row), > 1 s
  (Ca and IP), 2 h (NF-κB) and 5 h (p53, Mdm2).
- Park's equation 2, "ΔG=-RT ln (J^+^/J^-^)", is in the connector copy, as are "−3.8" beside pyruvate kinase and
  "5 kJ/mol" beside "substantially forward driven".
- Walker's 9.4 and 15 min, and 47.2 and 54.6, are in the full text.
- Fornasiero's figure of about 3,500, with cortex beside "3 and 13 days", is in the full text.
- Sharova's 19 977 genes and embryonic stem cells, Petroff's 18 patients and occipital lobe, and Bezprozvanny's
  canine cerebellum and bilayers are in their abstracts.
- Savtchenko's reference list cites the vigabatrin paper by its title.

The exception is Schwanhausser's cell type (N5).

**Into the repository.** These hold:

- **The pin and the copy read.** `551e61aa` is an ancestor of HEAD. `scripts/fetch_raw_sources.sh` line 127 is
  `human_gem_tag="v2.0.1"` on `551e61aa`, on HEAD and on `7b93828f`. Branch `humangem-v211-ready` pins v2.1.1 with
  five SHA-256 (lines 138-145). The held copy's five files match those hashes; `Human-GEM.xml` is
  `dc0efd8009a8b680...`, as line 27 says. cobra is 0.32.1.
- **Code.** All six files the record names exist under `mechanistic_pathway_learning/`. So do the symbols:
  - `expanded_adjacency_entries` (encoder line 1243), which builds `depletes_substrate` for main substrates (carriers
    none) and `product_opposes` for reversible reactions;
  - `build_metabolic_layer` (line 167);
  - `ACTION_TYPE_SIGN` (line 108);
  - `NEVER_CURRENCY_NAMES` (line 68, with no tryptophan);
  - the carrier rule's default "all" (`cofactor_edges.py` line 101);
  - the currency rule, receive but do not send (encoder header line 38).
- **The pass's own outputs.** Every count in 2.1, 4.3 (d) and the label-set paragraphs is in `loops_output.txt` or
  `label_genes_output.txt`, apart from those in N2. The named reactions, their gene rules, bounds and consumer counts
  agree with `loops_output.txt`, `genes_transport.txt` and `genes_enzymes.txt`. "A quarter" (2,246 of 9,092) and "a
  fifth" (1,931 of 9,092) agree. `loops.py`, `load_gem.py` and `loops_output.txt` are byte-identical to the copies in
  `SETTLE-LOOPS_work/`. Every K1 to K8 figure is in `derivation_checks_output.txt`.
- **History, release v0.4.** Checked on `data/releases/v0.4`:
  - `graph_full` has 33,964 nodes and was created on 2026-10-06. MAM03089c has degree 162 there and is not currency.
  - BMAL1 activates PER1, PER2, CRY1, CRY2 and NR1D1 (OmniPath, with CollecTRI's transcription edges beside it), and
    each of them inhibits BMAL1.
  - NR3C1 acts on CRH and POMC at -1 (`regulates_transcription_of`), and CRH activates POMC, which activates MC2R.
  - TP53 with MDM2, and NFKBIA with RELA and NFKB1, form two-node loops.
  - `evidence_full` holds 1,513 genes, including every label gene the record names, and 142 compounds, including
    vigabatrin, tiagabine, buspirone and varenicline but not aripiprazole.
- **Decision rows.** Each row holds what the record cites from it:
  - 9.81 note (2): e = K / (K + S0), and f(x) = e x / (1 + (1 - e) x).
  - 9.112: sign(E_i - V_rest), g_total, and 11.3, 22.5 and 135.1 mV.
  - 9.113: 70 nM.
  - 9.127: the three efflux reactions, `catalyzes_reverse_transport`, `MAR07630`, Fable on 8 and 9 November, and no
    GABA transporter.
  - 9.153: equal rates, confirmed.
  - 9.167 (2): pools "whose every sink is in the graph".
  - 9.168: the operators, the `VM_c` law, and "reversible law" among the Fable questions.
  - 9.170: its "First case" is 9.168's parallel-conductance law at `VM_c`.
  - 9.53: 15,853 mirror edges.
  - 4.10: closed on 13 October.
- **Preregistration.** Item 27 (2144-2191), 37f (3130; (1) saturation, (2) the floor), item 40 (4) (4030-4048), item
  42 (1) with its additive "+ u" (4165), and the plain undamped fallback (4180).
- **The analysis.** The section-4 questions 2, 5, 6, 8 and 21 are as the record describes them, and these exist where
  cited: A1 to A6, C1 to C7, refute R1 (165) and R7 (459), N5 (160, 186), O3 (578), O9 (584), 24.2 (456), e = d = 0.9
  and -0.5525 (183), and section 5's item 5 (774). Departures D2, D7, D8, D12, D13 and D14 exist, and so do open
  choices C4 and C13.
- **Other documents.** `docs/nonlinearity_inventory.md` case 2 (357 rows at +0.5, on a v4 build) and case 8 (the
  clock genes' CollecTRI edges); the timescale record's stated limits; the October record's section 1.2 and its
  status.
- **Internal cross-references.** Sections 2.1 to 7.1, results 1 to 3, K1 to K8 and options L, R, V and S all point
  to the section that holds what is cited.

Not as the record says: B1 (BRENDA), N1 (5,713), N2 (counts with no saved output), N3 (the 9.168 table), N7
(`data/processed`) and N10 (registration).

## 5. Status

Round 1 finished on 12 December 2026, with 1 blocking and 10 non-blocking findings. Every work exists. Every literature
quotation is word for word in its cited source. One file reference (B1) states the opposite of what the file holds.
Nothing was edited but this report and its progress log.
