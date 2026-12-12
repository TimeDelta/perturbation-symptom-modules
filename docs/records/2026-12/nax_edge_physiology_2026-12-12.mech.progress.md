# Progress log: mechanical check, round 1, of sources.md (pass NAX), 12 December 2026

Model: Opus 5.5 (claude-opus-5-5). CLAUDE.md "Models", item (3): existence of cited works, quotations in their saved
sources, line/section/page/file references. Substance not judged. Report: sources.mech.md beside this file.
Nothing else is edited. Source text is not printed to the transcript; quotations are reported by place and pass/fail.

- Step 1 (done). Read sources.md (561 lines) and sources.progress.md (204 lines) in full. Listed sources_pages/
  (8 Dec, 22 saved files plus plain copies) and ../fable_queue_1212/NAX_pages/ (3 excerpt files with sidecars).
  Next: inventory of quotations and identifiers; sidecar check of saved copies.
- Step 2 (done). Sidecar SHA-256 of every saved copy recomputed: all 19 files in sources_pages/ with sidecars and the
  3 excerpt files in ../fable_queue_1212/NAX_pages/ match their sidecars. Each full-text copy's sidecar address names
  the PMCID the record's section 6 gives it (10 of 10). Extracted 99 double-quoted strings from sources.md
  (nax_mech_tools/quotes.json in the scratchpad; extract_quotes.py) and assigned each a source by its line.
  Next: identifier resolution through Europe PMC (lite records, no abstracts printed); the quotation script.
- Step 3 (done, 16:02-16:03Z). Europe PMC REST, through experiments/read_public_page.py (fable-queue-1212 checkout), two
  requests 54 s apart, saved in the scratchpad's nax_mech_pages/ with sidecars: d951fc1533d98529.txt (core records for the
  29 PMIDs the record cites; hitCount 29) and 2358952c9ecd31fe.txt (PMC8931054, PMC4427406; hitCount 2). Every PMID
  resolves. Every PMCID and DOI in section 6's two tables matches Europe PMC (case-insensitive DOI); years match; author
  lists match where the record names authors (Shimizu 2007 nine authors as listed; Nehme, Henry, Mouginot, Drolet; Noda,
  Hiyama; Noda, Matsuda; Davis, Paterson, Herring; Sullivan, Potthoff, Flippo). Volumes/pages given in the record match
  (Shimizu 54(1):59-72; Pflugers Arch 467:465-474; PJA-B 98(7):283-324; Front Neuroanat 6:26; FCN 8:413; Cells 11:1565;
  Front Neurosci 13:240; Front Physiol 13:931094; Hypertension 69(1):163-170; J Neurosci 20(20):7743-7751, 24(16):3974-3984,
  33(7):3067-3078, 40:2069; Neuron 101:60). Affiliations named (Oxford, Pittsburgh/Penn State, Laval, McGill, Kyoto) are
  in the author affiliations. PMC8931054 = PMID 35301303 (Noland 2022); PMC4427406 = PMID 25961826 (Matsumoto 2015).
  Noted: PMID 37783507 (Salgado-Mozo 2023) has PMCID PMC10711705 in Europe PMC (isOpenAccess N); the record names no PMC
  route for it. The four "not checked" rows: 30503172 Neuron 2019; 27252474 AJP-Regu 2016; 31150667 Neurosci Res 2020
  154:45-51; 32372285 Pflugers Arch 2020 472:609-624; 24730033 Eur J Neurosci 2014; none has a PMCID.
  Next: locate the non-paper sources (filed record, preregistration, held-branch code, Matsumoto copy, trace files).
- Step 4 (done). Non-paper sources located. Filed record: fable-queue-1212 docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md
  (tracked, identical to the record-answers-1208 copy; sections 1 Noland, 2 Matsumoto, 3 Salgado-Mozo 2023, 4 Mouginot
  laboratory, 5 localisation, 7.1 finding, 11 bibliography). Preregistration item 37a amendments at docs/preregistration.md
  :2910 (option (c)) and :2961 (option (b)); owner's words :2963-2964. Held branch worktree agent-abd4b2171043eaba3 at
  2605bdda, clean; 2605bdda is not an ancestor of origin/main (7b93828f) or of local main; 4c764622 and 03cc9190 exist.
  NAX_CONDUCTANCE_FLAG at experiments/build_neuronal_graph_variant.py:227; single_ion_pore_conductance_... and
  conductance_edge_for_a_pore at mechanistic_pathway_learning/graph/membrane_potential.py:521, :536;
  test_nax_takes_the_sodium_only_unit_flagged at tests/test_item37a_structure.py:182 (uses conductance_edge_for_a_pore("Na+",
  None) at :135, pins 24.56 mV at :196). Matsumoto 2015 copy: scratchpad fable_queue_1208/P3_round2_prefix/
  nax_scn7a_pore_class_2026-12-08_pages/51afbe5f26349de8.txt, sidecar address PMC4427406 fullTextXML, hash matches.
  trace.md / trace.check.md: option (b) numbers +1.690e-4/+4.198e-3/+1.341e-2 and 03cc9190 in the check (section "As the
  branch stands now"); "three AMPA and one kainate" correction in the check's T1 row and summary; HPA values 930.4, 215.7,
  209.7, 66.9, 4.9, 3.6 in both T5s; 151.6 (dopaminergic) is not written in either T5 text (elided by "...") but is in
  the trace's hpa_scn7a_rows.out:12 and the check's chk_T5_hpa.out. 113 Tissue_ attributes in both.
  Next: quotation script over all 99 quoted strings.
- Step 5 (done). Quotation script (nax_mech_tools/check_quotes.py; levels L1 whitespace-collapsed, L2 whitespace-removed,
  L3 typographic fold, L4 letters only) run over the 99 quoted strings: 10 are the record's own terms or search strings
  (Q4-8, Q32, Q42-44, Q95), 89 are checked. Results in nax_mech_tools/check_quotes.out. Diagnosed by differing tokens only
  (diag_quotes.py): Q18 (l87) "b2" where Chen 2020 has beta-2; Q35 (l168) "a1 and a2" where Noda-Hiyama 2015 has alpha-1,
  alpha-2: match once the Greek letters are restored. Q24 (l105-107) Salgado-Mozo 2025: matches once the source's two
  reference call-outs are removed; omitted without a mark. Q45 (l190-191) Nomura 2019: the abstract (both saved core
  records) has "the paraventricular nucleus (PVN)" where the quote has "the PVN"; matches with that restored. Q83 (l347)
  attributed to the option (b) amendment: not in docs/preregistration.md (main or held branch); the words are in the filed
  record's later addition (:781) and the sheet's addition on No. 69 (:3711), and in the flag text at e2c66679/03cc9190;
  the amendment (:2961 ff.) has different wording. Typographic only (pass): Q26, Q78 (U+2010 hyphen), Q56 (en dash),
  Q47, Q87 (superscript +), Q9, Q27, Q46, Q48, Q70, Q86 (sub/superscript markup between renderings). Q20, Q46 L2 pass.
  Q25 is in the FIGURE 8 legend of the 2025 review. Q92 is filed record 7.1 finding 3 (:413). Q28, Q86 in filed record
  section 4 (:318-322). Q97/Q98 in the five-J-Neurosci abstracts file.
- Step 6 (done). Numbers and pointers: N&M 2022 next sentence after Q56 has 140 mM; its Figure 2 legend has "140 and ..."
  (no 145); N&H 2015 has 161 mM, 133 mM, 50 pM and a 13-32 pM range; N&M 2022 157 mM, 0.52 nM; Berret 2014 140 (recipe),
  170 mM, 100 mM, ~50%, Figure 3C; SM2025 700 MOhm, 144; Kinsman excerpts 126, 25, 1.2 NaH2PO4, -50 mV, 2.5, +5/+10.
  Retry job output tasks/bulqb865e.output: 21 requests 15:27:08Z-15:40:20Z, all 500 or timeout (two timeouts:
  PMC6730094 15:32:51Z, PMC5794027 15:35:15Z), matching section 7. Europe PMC core: all seven isOpenAccess N.
  Next: remaining pointers (sheet Nos. 69, 70, 176; 37a (vii) 2 to 4 of 47; licence-sentence notes), then the report.
- Step 7 (done). Sheet No. 69 (:1174, option (c)/conductance), No. 70 (:1191, author's site), No. 176 (:2941, display
  name/leak) are where the record says. Item 37a (vii) "2 to 4 of 47" at preregistration :2983; [P 1] present. HPA pin
  b24e46d4...0edf is in docs/data_sources.md and scripts/fetch_raw_sources.sh; the file on disk hashes to it; the seven
  SCN7A nCPM values the record gives (930.4, 215.7, 209.7, 151.6, 66.9, 4.9, 3.6) re-read from it: all equal; 48 rows.
  Licence-sentence notes of section 6: every full-text copy holds a <license> element of the kind noted (CC BY x8,
  by-nc for Noda-Matsuda 2022, by-nc-nd for Salgado-Mozo 2025); not a licence verification. Kinsman 2020 abstract
  (both core records) names no Nax/SCN7A, as the record says. Pointer problem: section 2.1 says Shimizu 2007's author
  list is "as the filed record's bibliography rows hold it", but the filed record holds no Shimizu 2007 row (no PMID
  17408578, no author names) and docs/references.bib has no entry; the list itself matches Europe PMC.
  Next: write sources.mech.md.
- Step 8 (done). sources.mech.md written (summary, quotation table of 99 strings by number and line, existence table of
  31 works, pointer table). Checked that the report reproduces no source quotation (only the connector's own message,
  Q97) and does not use the word the owner asked to avoid. Result: blocking B1 (Q45, abbreviation substituted), B2 (Q83
  attributed to the amendment, found only in the filed record :781 and sheet :3711), B3 (section 2.1 pointer to a
  Shimizu 2007 row the filed record does not hold); non-blocking N1-N8. CHECK COMPLETE, 12 December 2026.
