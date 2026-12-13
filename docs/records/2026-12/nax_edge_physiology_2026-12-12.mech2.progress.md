# Progress log: mechanical check, round 2, of `sources.md` (pass NAX)

Opus 5.5 (`claude-opus-5-5`), 12 December 2026. Report: `sources.mech2.md` beside this file. Tools:
`../nax_mech2_tools/`; pages fetched by this check: `../nax_mech2_pages/`. Source text is not printed to the
transcript; quotations are compared by script and reported by number and record line.

## Step 0. What is checked

- `sources.md`: 821 lines, 82,214 bytes, mtime 16:39 on 12 December 2026, SHA-256 in step 0 output below.
- `sources.progress.md` (its log), as it stands.
- Round 1 (`sources.mech.md`) checked the 561-line state of 15:44; the correction pass rewrote it to this state.
  Round 2 checks the whole current record, not only the changed parts.

    667d4dc5ff315b60cbea0cc562d94cb76b2688b565c3d4c872bdcbf942909fb2  nax_edge_challenge_1208/sources.md
    0981fe88c98d6765412a42c92d376c890e996560e609a36239add291dfb563c8  nax_edge_challenge_1208/sources.progress.md
Next: read the fix log and diff the record against its pre-fix state; extract quotations.

## Step 1 (done, 16:56-16:57Z). (a) Existence, through Europe PMC's REST service

- Read `sources.fix.progress.md` (steps 1-11) for what the correction changed; the whole record is checked regardless.
- Quotations extracted: `../nax_mech2_tools/quotes.json` (145 double-quoted strings, by record line).
- Identifiers in the record: 34 PMIDs, 22 PMCIDs, 25 DOIs (one DOI written with a sentence's full stop after it).
- `../nax_mech2_pages/f94e0cbdf5e3d065.txt` (16:56:42Z, HTTP 200): core records for the 34 PMIDs, hitCount 34. Every
  PMID exists. Every PMCID the record pairs with a PMID matches the record's pairing; every DOI matches (case aside);
  journals, years, volumes, issues and pages match where given. Shimizu 2007 author string is the nine names the
  record lists. Nakamura-Utsunomiya 2022: 32 authors, last is Hiyama TY (record: "its last author is of the Noda
  line (Hiyama)"). Affiliations: Gorter 2010 Amsterdam; Salgado-Mozo 2023 and 2025 McGill; Kinsman 2020 Pittsburgh,
  Penn State, Delaware; Davis 2022 Oxford; Nehme 2012, Berret 2013 and 2014, Grob 2004 Laval. `isOpenAccess` N for
  Shimizu 2007 and for the seven J Neurosci/Hypertension PMCIDs of section 7. No PMCID for Gorter 2010.
- `../nax_mech2_pages/844303c89f3467f8.txt` (16:57:24Z, HTTP 200): PMC8931054 is Noland et al. 2022, PMID 35301303,
  Nat Commun 13:1416.
- Next: map each quotation to its cited copy and run the comparison script.

## Step 2 (done). Sidecars and quotations

- Sidecar hashes recomputed: `check_pages/` 4 of 4, `fix_pages/` 3 of 3 (and the two connector abstracts against
  their `.sha256` files, 2 of 2), `sources_pages/` 19 of 19, `../fable_queue_1212/NAX_pages/` 3 of 3, and the
  Matsumoto 2015 copy `51afbe5f26349de8.txt`: all equal. Sidecar addresses: check_pages are PMC website pages of
  PMC6730094, PMC7055145, PMC6729411, PMC6619214 (16:03:04Z to 16:03:42Z); fix_pages 6831f84c is PMC10711705
  (16:37:10Z); 7c30eb67 the HPA tissue page (16:30:44Z); ceddef3e the HPA brain page (16:30:37Z).
- `../nax_mech2_tools/check_quotes2.py` run on the 145 strings (`check_quotes2.out`, levels only; `diag2.py` prints only
  difference signatures, never source text). 11 strings are the record's own terms or search strings (Q4-Q8, Q45,
  Q54, Q64-Q66, Q138) and are not checked. Of 134 checked: 131 pass on the cited copy (L1 exact, or L2/L3 whitespace
  and typography only: Q25, Q35, Q68, Q86, Q118; Q40, Q69, Q70, Q130 exact in one rendering, markup only in others);
  3 fail on the cited copy, all three the non-blocking N1-N3 of round 1, which the correction left as they were:
  Q23 (Chen 2020, Latin b for Greek beta; matches L1 once restored), Q57 (Noda and Hiyama 2015, Latin a for Greek
  alpha twice; matches L1 once restored), Q33 (Salgado-Mozo 2025, one superscript reference call-out of two numbers
  omitted without a mark at quote character 80; otherwise verbatim).
- Round 1's blocking B1 (Nomura abstract, now Q67) and B2 (option (b) amendment, now Q123) pass at L1.
- Next: placement checks (figures, tables, reference numbers), numbers quoted from sources, repository pointers.

## Step 3 (done). Placements, numbers and arithmetic in the sources (`../nax_mech2_tools/placement.py`)

- Matsumoto 2015 (51afbe5f XML): Q17 and Q18 in the caption labelled Fig1; Q43 and Q114 in a paragraph that cites
  S4 Fig, whose caption names the MnPO; reference 22 is Berret 2014, 23 Nehme 2012, 25 Tremblay 2011; Q113's
  paragraph cites reference 22. 160 mM, Mf1, dbcAMP, retinoic acid, serum all present.
- Salgado-Mozo 2025: Q34 in the caption labelled FIGURE8. Davis 2022: Q83, Q84, Q105 in the caption labelled FIGURE5;
  its p-values include 0.06 and 0.04; its two depolarisation differences are 2.87 and 3.09 mV ("about 3 mV").
- Nehme 2012: Table 3 rows OVLT, SFO, EM, AP, MnPO by Nax, +NeuN, +GFAP, +Vimentin, rat and mouse; the AP row is
  negative for all three markers in both species; Table 4 has three rows (SON and PVN cells), Nax+NeuN positive and
  GFAP and vimentin negative in both species. Nehme 2012 cites Gorter.
- Salgado-Mozo 2023 (6831f84c): 1.86 pA/mM, 17.5, 19.9, 25 CsCl, 8.9 CsCl, 60 NaCl, 2 KCl, citrate, 72, "2-3 weeks",
  +15, +3, +4, +9 mM, 0.78, 1.31, 1.73, 36%, 76.6%, "SfN exclusive license" all present; dispersion stated as mean +-
  SEM (13 times, SD never).
- Grob 2004 (c44d69fd): 142, 130, 100, 145, 3.2, 4.1, 6 mV, "7 of the 10" present; the page carries a copyright line
  (Society for Neuroscience) and PMC's licence heading only. Berret 2013 (cb7f3e5f): 11.85 and 13.6 present; no
  knockdown or siRNA string. Kinsman 2020 affiliations Pittsburgh, Penn State, Delaware (record names the first two).
- Kinsman 2017 excerpts: 126, 25, 1.2, 2.5, -50, +5, +10 present; 126 + 25 + 1.2 = 152.2.
- HPA tissue page: one antibody identifier.
- Arithmetic of 4.3, flag 1: RT/F implied by 19.9 mV for 132/60 is 25.239; the three GHK values recompute to 17.32,
  15.80 and 12.53 mV with the stated concentrations; 17.5 - 12.5 = 2 x 2.5 (SEM).
- Next: repository pointers (fable-queue-1212 docs, held branch code, trace files, logs).

## Step 4 (done). Pointers into the repository, the logs and the record itself

- fable-queue-1212 is at `6458a4a5` (one local commit over `origin/main` `7b93828f`); every document the record cites
  there is identical to `origin/main`. `docs/preregistration.md`: item 37a heading :2854; option (c) amendment
  :2910 (Q122 :2947, Q137 :2950, Q144 :2942); later amendment :2961 (Q3), owner's words :2963-2964, Q123 :2966 (inside
  it), Q124 :2972, Q134 :2975; (vii) "2 to 4 of 47" :2982-2983; `[P 1]` present.
- Sheet: No. 69 :1174 (options, conductance), No. 70 :1191 (author's site, refusal), No. 176 :2941 (display name, leak).
- Filed record: sections 1 Noland, 2 Matsumoto, 3 Salgado-Mozo 2023, 4 Mouginot laboratory (Tremblay abstract :324),
  7.1 finding 3 :413, 11 holds entries for Noland, Matsumoto, Salgado-Mozo 2023, Tremblay, Grob, Gautron; no Shimizu
  row; `docs/references.bib` holds no entry for PMID 17408578 or its DOI. Filed record section 12 :700 holds the
  routes for Hiyama 2002, and :713 says no full-text route was tried by any pass for Tremblay 2011.
- HPA: `docs/drafts/hpa_cluster_type_mapping_2026-11-28.md:30` (Q46) and
  `docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md:26` (Q47); pin b24e46d4...0edf in `docs/data_sources.md`
  and `scripts/fetch_raw_sources.sh`; the file in the main checkout hashes to it; the seven SCN7A nCPM values re-read
  from it, each with the cell type the record names.
- Held branch `agent-abd4b2171043eaba3` at `2605bdda`, clean, not an ancestor of `origin/main`; `4c764622`,
  `03cc9190` exist; test :182, call :135, 24.56 pin :196, no voltage_gates assertion :199, flag :227, docstring
  function :521. trace.md and trace.check.md unchanged since round 1 (8 December); the numbers the record takes from
  them are in trace.check.md.
- Logs: 19:21:42Z and 19:21:49Z refusals in sources.progress.md step 5; 15:27:08Z-15:40:20Z, 21 requests, 3 per PMCID
  for the seven, in `tasks/bulqb865e.output`; 16:03:30Z check page for PMC6772860 in sources.check.progress.md step 7;
  16:30:32Z (Wiley 403) and the five PubMed queries in sources.fix.progress.md steps 3-4; round 1's N6 is in
  sources.mech.md; ten blocking findings (substance B1, B2a, B2b, B3-B6; mechanical B1-B3).
- Internal pointers (sections, flags, questions, points): all 60 resolve to sections that hold the named content,
  except the two below.
- FOUND: section 5 item 7 (line 671, "routes in sections 2.1, 3.1 and 7") and question 5 (line 809, "(section 7)")
  hold no route for Hiyama 2002 (both) or Tremblay 2011 (question 5); nor does any other part of the record or any
  log of this pass. Added by the correction (the earlier text had no pointer).
- FOUND (minor): section 7 line 755 says the journal's site answered 403 as the third route "for those five"; the
  log records one request to jneurosci.org (Watanabe 2000, 19:21:58Z) and says the third route was not tried for
  the five (step 12). Text predates the correction.
- Next: write the report.
- Correction to the line above: the scan finds 58 pointer-shaped matches (one, "(1.86 pA/mM)", is a number); every pointer among them resolves except the two named.

## Step 5 (done). Report written

- `sources.mech2.md` written: 1 blocking finding (B1, the route pointers of section 5 item 7 and question 5 for Hiyama
  2002 and Tremblay 2011), 9 non-blocking (N1-N3 the unchanged Greek-letter and call-out quotations; N4 typographic
  passes; N5 the third-route sentence of section 7; N6 the count of searches; N7 the Matsumoto sections list; N8 the
  Kinsman 2020 affiliations; N9 the slope's sign and the HPA values' pointer). Round 1's B1-B3 verified corrected.
- CHECK COMPLETE.
- Correction to step 4's B1 line: for Hiyama 2002 the pass's log does hold the identifier lookups (sources.progress.md lines 16 and 29: no abstract, no PMCID, isOpenAccess N); the record does not give them as routes. For Tremblay 2011 no log records a request. The report says so.
