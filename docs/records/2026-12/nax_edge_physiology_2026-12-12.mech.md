# Mechanical check, round 1, of `sources.md` (pass NAX, Nax and the membrane potential node)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)): (a) each cited work exists; (b) each quotation is word for word in the saved source it is cited from, or in
a second rendering of it; (c) each line, section, page, table or file reference points where it says. **Whether a
source supports what it is cited for was not judged**; that is the substance check, on Fable. Nothing but this file
and its progress log (`sources.mech.progress.md`) was written outside the scratchpad's tool folders; no worktree was
edited and nothing was committed. Source text was not printed to the transcript: quotations were compared by script
and are reported below by number and record line only.

Checked: `sources.md` as it stood at 15:44 on 12 December 2026 (561 lines, 52,067 bytes) and its log
`sources.progress.md` (204 lines). Tools and outputs, in the scratchpad: `nax_mech_tools/extract_quotes.py` (pulls the
99 double-quoted strings, `quotes.json`), `check_quotes.py` (the comparison, `check_quotes.out`), `diag_quotes.py`
(prints only the differing tokens of a failed match), `quote_table.md` (the table of section 2). Pages fetched by
this check: `nax_mech_pages/`, two Europe PMC REST requests through `experiments/read_public_page.py` of the
`fable-queue-1212` checkout, 54 s apart, each with its sidecar (address, time, SHA-256).

## 1. Summary

**Blocking (3).**

- **B1. Quotation Q45 (lines 190-191), Nomura et al. 2019 abstract, is not word for word.** It gives an anatomical
  abbreviation alone where both saved renderings of the abstract (the 8 December core record `0cc63a78` and this
  check's `d951fc15`) spell the structure out and give the abbreviation in parentheses. With the source's words
  restored the quotation matches both renderings exactly. Fix: restore the source's words, or mark the abbreviation
  as an editorial change.
- **B2. Quotation Q83 (line 347) is attributed to the wrong text.** The record says the convention it quotes is the
  one "the amendment cites". The quoted words are not in `docs/preregistration.md`, at `main` (`7b93828f`, the
  `fable-queue-1212` checkout) or on the held branch (`2605bdda`). They are, word for word, in the filed record's
  section "Added 8 December 2026, later: the owner reverses the answer to section 7.3"
  (`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md:781`), in the question sheet's addition on No. 69
  (`docs/records/2026-12/owner_question_sheet_2026-12-08.md:3711`), and in the flag text the held branch carried at
  `e2c66679` and `03cc9190` (not at `2605bdda`). The amendment itself (`docs/preregistration.md:2961` ff., the
  sentence ending at :2967) states the convention in other words. Fix: cite the filed record's addition or the
  sheet, or quote the amendment's own sentence.
- **B3. A pointer in section 2.1 (lines 152-153) points to nothing.** The Shimizu et al. 2007 author list is said to
  be "as the filed record's bibliography rows hold it". The filed record holds no row for that work: neither PMID
  17408578 nor any of its authors' names occurs in it, and `docs/references.bib` has no entry for it. The nine-author
  list the record gives is correct by Europe PMC's record for PMID 17408578 (section 3), so the fix is to name that
  record (or PubMed's) as the list's source.

**Non-blocking (8).**

- **N1. Q18 (line 87), Chen et al. 2020:** Latin "b" for the source's Greek beta (U+03B2) before "2". Matches once
  the letter is restored. Suggest the Greek letter, which the record uses elsewhere.
- **N2. Q35 (lines 168-169), Noda and Hiyama 2015:** Latin "a" for the source's Greek alpha (U+03B1), twice. Matches
  once restored. The record renders alpha correctly in Q49 (line 203).
- **N3. Q24 (lines 105-107), Salgado-Mozo et al. 2025:** two in-text reference call-outs of the source are left out
  without an ellipsis or bracket; with them removed from the source the quotation matches (whitespace aside).
- **N4. Typographic differences only, counted as passes:** Q26 and Q78 (ASCII hyphen for the source's U+2010), Q56
  (ASCII hyphen for an en dash in a range), Q47 and Q87 ("Na+" for a superscript plus, which the saved connector file
  writes with caret markup and Europe PMC with parentheses), and Q9, Q27, Q46, Q48, Q70, Q86, which match their cited
  copy and differ from Europe PMC's rendering only in sub- or superscript markup.
- **N5. Section 1.3 (lines 125-128) says the HPA values were "re-read by the engineering trace and its check, T5".**
  The dopaminergic value 151.6 is not written in either T5 text (both elide it with "..."); it is in their output
  files (`hpa_scn7a_rows.out:12`, `chk_T5_hpa.out`). This check re-read all seven values from the pinned file itself
  (section 4): every one equal.
- **N6. Salgado-Mozo et al. 2023 (PMID 37783507) has a PMCID, PMC10711705** (Europe PMC, `isOpenAccess` N). The
  record (lines 21-26, sections 6 and 7) names no PMC route for it and lists none as tried. Reported for the session;
  whether that route is worth a request (the connector answered "PMC sent no full text" for the other J Neurosci
  papers) is not this check's to decide.
- **N7. The three J Neurosci abstracts the record quotes through the PubMed connector** (Watanabe et al. 2000, Grob et
  al. 2004, Berret et al. 2013) are held only as the pass's excerpt file
  `../fable_queue_1212/NAX_pages/pubmed_connector_abstracts_five_jneurosci.txt`, which the progress log (step 20)
  says was extended after first saving (sidecar renewed, 15:45:02Z; the hash matches the file now). Every quotation
  from it (Q9, Q27, Q46, Q47, Q48, Q53, Q70, Q87) also matches Europe PMC's core record of the same abstract, as a
  second rendering, up to sub- and superscript markup.
- **N8. Ten quoted strings are the record's own terms or search strings** (Q4-Q8, Q32, Q42-Q44, Q95: the evidence
  grades, "mainly in glia", the three search strings of line 183, "licence sentence seen") and were not checked
  against a source.

Everything else checked holds: all 31 cited works exist with the identifiers given; 84 of the 89 source quotations
pass (79 exactly up to whitespace, 5 with typographic differences only: Q26, Q47, Q56, Q78, Q87); every file, section, line, commit and
table pointer tested resolves where the record says, apart from B3.

## 2. (b) Quotations

Levels, as reached by every ellipsis segment of a quotation: L1 exact after collapsing whitespace; L2 exact after
removing all whitespace (spacing at tag boundaries, "Na + " against "Na+"); L3 L2 after folding typography only
(markdown subscript markers, dash and minus glyphs, curly quotes, no-break spaces); L4 letters and digits only,
case-folded (diagnostic only); FAIL not found even at L4. Segments of a quotation with an ellipsis were also checked
to occur in order. XML copies were read with tags removed, both closed up and replaced by a space.

Source keys: NH2015 `sources_pages/1cf03d17434316e8.txt` (PMC4325189); NM2022 `6b403d59125169a4.txt` (PMC9363595);
NEHME2012 `f7c0b3c0d7587ba1.txt` (PMC3400090); BERRET2014 `fd64b40ba9314d98.txt` (PMC4255601); SM2025
`bd07e762c9000968.txt` (PMC12678020); MIYATA2022 `ea53c2160ad4f45d.txt`; SULLIVAN2022 `ef926e88a61b09e4.txt`;
CHEN2020 `0349f911c57a3b95.txt`; YOO2019 `31ea9d1c2caaa60e.txt`; DAVIS2022 `971483540fd14e1b.txt`; MATSUMOTO2015
`../fable_queue_1208/P3_round2_prefix/nax_scn7a_pore_class_2026-12-08_pages/51afbe5f26349de8.txt` (PMC4427406);
KINSMAN2017x, GUYENET2017x, JNEURO5x the three excerpt files in `../fable_queue_1212/NAX_pages/`; CORE_0cc6:<PMID>
and CORE_6425:<PMID> the saved Europe PMC core records `0cc63a78c223c36c.txt` and `642565d9f6b23d93.txt` (8
December); EPMC_today:<PMID> this check's `nax_mech_pages/d951fc1533d98529.txt`; FILED the filed record
`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`, PREREG `docs/preregistration.md` and SHEET
`docs/records/2026-12/owner_question_sheet_2026-12-08.md`, all in the `fable-queue-1212` checkout (`7b93828f`, = `main`);
TRACE, TRACECHECK `trace.md`, `trace.check.md` beside the record; FLAG the value of `NAX_CONDUCTANCE_FLAG`
(`experiments/build_neuronal_graph_variant.py:227`), DOCSTRING the docstring of
`single_ion_pore_conductance_microsiemens_per_square_centimetre` (`mechanistic_pathway_learning/graph/membrane_potential.py:521`)
and TEST37A `tests/test_item37a_structure.py`, all on the held branch (worktree `agent-abd4b2171043eaba3`, `2605bdda`,
clean); NAXPROGRESS `sources.progress.md`.

| Q | Record lines | Attributed to | Checked against (cited copy first) | Verdict |
|---|---|---|---|---|
| 1 | 10-11 | owner's words | PREREG=L1; SHEET=L1 | PASS |
| 2 | 11 | owner's words | PREREG=L1; SHEET=L1 | PASS |
| 3 | 12 | item 37a amendment heading | PREREG=L1 | PASS |
| 4 | 16 | record's own term or search string | - | not a quotation of a source; not checked |
| 5 | 16-17 | record's own term or search string | - | not a quotation of a source; not checked |
| 6 | 18 | record's own term or search string | - | not a quotation of a source; not checked |
| 7 | 19 | record's own term or search string | - | not a quotation of a source; not checked |
| 8 | 30 | record's own term or search string | - | not a quotation of a source; not checked |
| 9 | 66-67 | Watanabe 2000 abstract | JNEURO5x=L1; CORE_6425:11027237=L4; EPMC_today:11027237=L4 | PASS (Europe PMC differs only in subscript markup) |
| 10 | 68-69 | Watanabe 2006 abstract | CORE_0cc6:16223844=L1; EPMC_today:16223844=L1 | PASS |
| 11 | 70-71 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 12 | 71-72 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 13 | 73-76 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 14 | 76-77 | Noda Hiyama 2015 | NH2015=L1[L1,L1] | PASS |
| 15 | 81-82 | Nehme 2012 | NEHME2012=L1 | PASS |
| 16 | 82-83 | Nehme 2012 | NEHME2012=L1 | PASS |
| 17 | 86-87 | Chen 2020 | CHEN2020=L1 | PASS |
| 18 | 87 | Chen 2020 | CHEN2020=FAIL | NEAR (non-blocking): 'b2' where the source has the Greek beta-2; matches once restored |
| 19 | 88-89 | Yoo 2019 | YOO2019=L1 | PASS |
| 20 | 92-94 | Miyata 2022 | MIYATA2022=L2 | PASS (whitespace only) |
| 21 | 97-98 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 22 | 104 | Salgado-Mozo 2023 abstract | FILED=L1; EPMC_today:37783507=L1 | PASS |
| 23 | 105 | Salgado-Mozo 2023 abstract | FILED=L1; EPMC_today:37783507=L1 | PASS |
| 24 | 105-107 | Salgado-Mozo 2025 | SM2025=FAIL | NEAR (non-blocking): two reference call-outs of the source omitted without a mark; otherwise verbatim |
| 25 | 108 | Salgado-Mozo 2025 Fig 8 legend | SM2025=L1 | PASS |
| 26 | 108-110 | Salgado-Mozo 2025 | SM2025=L3 | PASS (U+2010 hyphen in source) |
| 27 | 111-112 | Grob 2004 abstract | JNEURO5x=L1; EPMC_today:15102913=L4 | PASS (Europe PMC differs only in superscript markup) |
| 28 | 114 | Tremblay 2011 abstract (filed record s.4) | FILED=L1[L1,L1]; EPMC_today:21084682=L1[L1,L1] | PASS |
| 29 | 115-116 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 30 | 117-118 | Nehme 2012 | NEHME2012=L1 | PASS |
| 31 | 132 | Gautron 2001 abstract (filed record) | FILED=L1; EPMC_today:11241741=L1 | PASS |
| 32 | 134 | record's own term or search string | - | not a quotation of a source; not checked |
| 33 | 165-166 | Shimizu 2007 abstract | CORE_6425:17408578=L1; EPMC_today:17408578=L1 | PASS |
| 34 | 166-167 | Shimizu 2007 abstract | CORE_6425:17408578=L1; EPMC_today:17408578=L1 | PASS |
| 35 | 168-169 | Noda Hiyama 2015 | NH2015=FAIL | NEAR (non-blocking): 'a1 and a2' where the source has Greek alpha-1 and alpha-2; matches once restored |
| 36 | 169-170 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 37 | 170-171 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 38 | 171-172 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 39 | 172-173 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 40 | 176-178 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 41 | 178-179 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 42 | 183 | record's own term or search string | - | not a quotation of a source; not checked |
| 43 | 183 | record's own term or search string | - | not a quotation of a source; not checked |
| 44 | 183 | record's own term or search string | - | not a quotation of a source; not checked |
| 45 | 190-191 | Nomura 2019 abstract | CORE_0cc6:30503172=FAIL; EPMC_today:30503172=FAIL | FAIL (blocking): the quote gives an abbreviation alone where both saved abstracts spell the structure out with the abbreviation in parentheses; matches once restored |
| 46 | 195-196 | Watanabe 2000 abstract | JNEURO5x=L2; CORE_6425:11027237=L4; EPMC_today:11027237=L4 | PASS (whitespace only in cited copy; Europe PMC differs only in subscript markup) |
| 47 | 200-201 | Berret 2013 abstract | JNEURO5x=L4; CORE_6425:23407962=L4; EPMC_today:23407962=L4 | PASS (superscript + rendered as Na+ (file: ^+^; Europe PMC: (+))) |
| 48 | 201-202 | Berret 2013 abstract | JNEURO5x=L1; CORE_6425:23407962=L4; EPMC_today:23407962=L4 | PASS (Europe PMC differs only in subscript markup) |
| 49 | 202-204 | Berret 2014 | BERRET2014=L1 | PASS |
| 50 | 208 | Nehme 2012 | NEHME2012=L1 | PASS |
| 51 | 208-209 | Guyenet 2017 | GUYENET2017x=L1 | PASS |
| 52 | 211-212 | Salgado-Mozo 2025 | SM2025=L1 | PASS |
| 53 | 213-214 | Grob 2004 abstract | JNEURO5x=L1; EPMC_today:15102913=L1 | PASS |
| 54 | 215-216 | Davis 2022 | DAVIS2022=L1 | PASS |
| 55 | 217 | Davis 2022 | DAVIS2022=L1 | PASS |
| 56 | 234-236 | Noda Matsuda 2022 | NM2022=L3 | PASS (en dash in source range) |
| 57 | 236 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 58 | 236-237 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 59 | 237-238 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 60 | 240 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 61 | 240 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 62 | 241 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 63 | 241-242 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 64 | 242-243 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 65 | 244 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 66 | 251-252 | Guyenet 2017 | GUYENET2017x=L1 | PASS |
| 67 | 259 | Noda Matsuda 2022 | NM2022=L1[L1,L1] | PASS |
| 68 | 260 | Salgado-Mozo 2025 | SM2025=L1 | PASS |
| 69 | 260 | Salgado-Mozo 2025 | SM2025=L1 | PASS |
| 70 | 261 | table: abstracts Grob 2004 / Tremblay 2011 / Berret 2013 | JNEURO5x=L4; EPMC_today:15102913=L1; EPMC_today:21084682=FAIL; EPMC_today:23407962=FAIL; FILED=L1 | PASS (matches the Grob 2004 abstract (Europe PMC) and the filed record; the connector file differs only in superscript markup) |
| 71 | 262 | Berret 2014 | BERRET2014=L1 | PASS |
| 72 | 264 | Kinsman 2017 | KINSMAN2017x=L1 | PASS |
| 73 | 269-271 | Berret 2014 | BERRET2014=L1 | PASS |
| 74 | 271-272 | Berret 2014 | BERRET2014=L1 | PASS |
| 75 | 275 | Berret 2014 | BERRET2014=L1 | PASS |
| 76 | 276-277 | Matsumoto 2015 | MATSUMOTO2015=L1 | PASS |
| 77 | 277-278 | Matsumoto 2015 | MATSUMOTO2015=L1 | PASS |
| 78 | 282-283 | Salgado-Mozo 2025 | SM2025=L3 | PASS (U+2010 hyphen in source) |
| 79 | 289-290 | Guyenet 2017 | GUYENET2017x=L1 | PASS |
| 80 | 313 | code argument | TEST37A=L1 | PASS |
| 81 | 330 | trace.md item | TRACE=L1; TRACECHECK=L1 | PASS |
| 82 | 339 | option (c) amendment | PREREG=L1 | PASS |
| 83 | 347 | option (b) amendment | PREREG=FAIL | FAIL (blocking): not in docs/preregistration.md (main or held branch); the words are in the filed record :781 and the sheet :3711 |
| 84 | 351 | flag 1 wording | FLAG=L1; PREREG=L1 | PASS |
| 85 | 354-355 | Matsumoto 2015 (filed record) | FILED=L1; MATSUMOTO2015=L1 | PASS |
| 86 | 356-357 | Tremblay 2011 abstract (filed record) | FILED=L1[L1,L1]; EPMC_today:21084682=L4[L4,L1] | PASS (Europe PMC differs only in superscript markup) |
| 87 | 358 | Berret 2013 abstract | JNEURO5x=L4; CORE_6425:23407962=L4; EPMC_today:23407962=L4 | PASS (superscript + rendered as Na+ (file: ^+^; Europe PMC: (+))) |
| 88 | 359 | Salgado-Mozo 2023 abstract | FILED=L1; EPMC_today:37783507=L1 | PASS |
| 89 | 359-360 | Salgado-Mozo 2025 | SM2025=L1 | PASS |
| 90 | 367-368 | docstring | DOCSTRING=L1[L1,L1] | PASS |
| 91 | 379-380 | flag 3 wording | FLAG=L1; PREREG=L1 | PASS |
| 92 | 419 | filed record 7.1 finding 3 | FILED=L1 | PASS |
| 93 | 427 | option (c) amendment | PREREG=L1 | PASS |
| 94 | 427-428 | option (c) amendment | PREREG=L1 | PASS |
| 95 | 460 | record's own term or search string | - | not a quotation of a source; not checked |
| 96 | 471 | Noda Matsuda 2022 licence sentence | NM2022=L1 | PASS |
| 97 | 518 | PubMed connector message | JNEURO5x=L1; NAXPROGRESS=L1 | PASS |
| 98 | 519-520 | PubMed connector message | JNEURO5x=L1; NAXPROGRESS=FAIL | PASS |
| 99 | 556 | option (c) amendment | PREREG=L1 | PASS |

Placement checks made beside the table: Q25 is in the legend of the figure labelled "FIGURE 8" of the 2025 review, as
line 108 says. Q28 and Q86 are in the filed record's section 4 (:318-322), as lines 113-114 say; Q85 is in its section
2.2 (:164); Q22, Q23 and Q88 in its section 3 (:244, :275); Q31 in its section 5 (:359) and section 11 (:674). Q92 is
the filed record's section 7.1, finding 3 (:413), as line 419 says. Q1 and Q2 are at `docs/preregistration.md:2963-2964`
and the sheet :3710-3711. Q3 is at `docs/preregistration.md:2961`. Q82, Q93, Q94 and Q99 are in the option (c)
amendment (:2910-2960). Q84 and Q91 are in `NAX_CONDUCTANCE_FLAG` at `2605bdda`. Q97 and Q98 (the connector's
messages) are in the five-abstracts file. Q81 is in `trace.md` (T1 list) and is the item the check corrects (its T1
row and summary).

## 3. (a) Existence of the cited works

Resolved through Europe PMC's REST service (`d951fc1533d98529.txt`, query of the 29 PMIDs the record cites, hitCount
29; `2358952c9ecd31fe.txt`, the two PMCIDs given without a PMID, hitCount 2). Author lists, years, journals,
volumes and pages were compared where the record gives them; affiliations where it names a laboratory's city.

| Record lines | Work | PMID | PMCID | DOI | Result |
|---|---|---|---|---|---|
| 470 | Noda, Hiyama 2015, Pflugers Arch 467:465-474 | 25491503 | PMC4325189 | 10.1007/s00424-014-1662-4 | all agree; 467(3):465-474 |
| 471 | Noda, Matsuda 2022, Proc Jpn Acad Ser B 98(7):283-324 | 35908954 | PMC9363595 | 10.2183/pjab.98.016 | all agree |
| 472 | Nehmé, Henry, Mouginot, Drolet 2012, Front Neuroanat 6:26 | 22833716 | PMC3400090 | 10.3389/fnana.2012.00026 | all agree; four authors as named; Laval |
| 473 | Berret et al. 2014, Front Cell Neurosci 8:413 | 25538563 | PMC4255601 | 10.3389/fncel.2014.00413 | all agree; Laval |
| 474 | Salgado-Mozo et al. 2025, J Neuroendocrinol | 40925856 | PMC12678020 | 10.1111/jne.70091 | all agree (37(12):e70091); McGill |
| 475 | Miyata 2022, Front Neurosci | 36278020 | PMC9583022 | 10.3389/fnins.2022.991779 | all agree (16:991779) |
| 476 | Sullivan, Potthoff, Flippo 2022, Cells 11:1565 | 35563871 | PMC9104898 | 10.3390/cells11091565 | all agree |
| 477 | Chen et al. 2020, eNeuro | 31915267 | PMC6984808 | 10.1523/ENEURO.0345-19.2019 | all agree (7(1)) |
| 478 | Yoo et al. 2019, Front Neurosci 13:240 | 30941008 | PMC6433882 | 10.3389/fnins.2019.00240 | all agree |
| 479 | Davis, Paterson, Herring 2022, Front Physiol 13:931094 | 35784866 | PMC9247455 | 10.3389/fphys.2022.931094 | all agree; Oxford |
| 480 | Kinsman et al. 2017, Hypertension 69(1):163-170 | 27895193 | PMC5794027 | 10.1161/HYPERTENSIONAHA.116.08372 | all agree; Pittsburgh / Penn State |
| 481 | Guyenet 2017, Hypertension 69(1) | 27895191 | PMC5145757 | 10.1161/HYPERTENSIONAHA.116.08470 | all agree (69(1):20-22; publication type "Comment"; no abstract) |
| 150-153, 492 | Shimizu et al. 2007, Neuron 54(1):59-72 | 17408578 | none | 10.1016/j.neuron.2007.03.014 | all agree; nine authors as listed; `isOpenAccess` N (line 157) |
| 231, 493 | Hiyama et al. 2013, Cell Metab | 23541371 | none | not given | exists: 17(4):507-519; no PMCID, as stated |
| 494 | Hiyama et al. 2002, Nat Neurosci | 11992118 | none | in the filed record | exists; no PMCID and no abstract, as stated (line 245) |
| 495 | Hiyama et al. 2004, J Neurosci | 15496663 | PMC6730094 | 10.1523/JNEUROSCI.2795-04.2004 | all agree |
| 496 | Watanabe et al. 2000, J Neurosci 20(20):7743-7751 | 11027237 | PMC6772860 | 10.1523/JNEUROSCI.20-20-07743.2000 | all agree |
| 497 | Watanabe et al. 2006, Am J Physiol Regul Integr Comp Physiol | 16223844 | none | not given | exists: 290(3):R568-76; no PMCID |
| 498 | Grob et al. 2004, J Neurosci 24(16):3974-3984 | 15102913 | PMC6729411 | 10.1523/JNEUROSCI.3720-03.2004 | all agree |
| 499 | Berret et al. 2013, J Neurosci 33(7):3067-3078 | 23407962 | PMC6619214 | 10.1523/JNEUROSCI.4801-12.2013 | all agree; Laval |
| 500 | Kinsman et al. 2020, J Neurosci 40:2069 | 32005766 | PMC7055145 | 10.1523/JNEUROSCI.2208-19.2020 | all agree (40(10):2069-2079) |
| 501 | Nomura et al. 2019, Neuron 101:60 | 30503172 | (not checked) | - | exists: Neuron 101(1):60-75.e6; no PMCID |
| 502 | Sakuta et al. 2016 | 27252474 | (not checked) | - | exists: Am J Physiol Regul Integr Comp Physiol 311(2):R299-306; no PMCID |
| 503 | Sakuta et al. 2020 (two records) | 31150667, 32372285 | (not checked) | - | both exist, both 2020: 31150667 Neurosci Res 154:45-51; 32372285 Pflugers Arch 472(5):609-624; no PMCID |
| 504 | Unezaki et al. 2014 | 24730033 | (not checked) | - | exists: Eur J Neurosci 39(5):720-729; no PMCID |
| 21, 461, 474 | Salgado-Mozo et al. 2023 | 37783507 | - | - | exists: J Neurosci 43(49):8306-8316; PMCID PMC10711705 (N6) |
| 461 | Noland et al. 2022 | 35301303 | PMC8931054 | - | exists: Nat Commun 13:1416 |
| 461 | Matsumoto et al. 2015 | 25961826 | PMC4427406 | - | exists: PLoS One 10(5):e0126109 |
| 462 | Tremblay et al. 2011 | 21084682 | - | - | exists: J Neurophysiol 105(2):650-660 |
| 462 | Gautron et al. 2001 | 11241741 | - | - | exists: Glia 33(3):230-240 |

The PMIDs of lines 501-504, which the record asks to be confirmed (lines 506-507), are confirmed as existing records
of those first authors and years. Which 2020 record carries which content was not judged.

## 4. (c) References and pointers

| Record lines | Pointer | Result |
|---|---|---|
| 5-6, 61, 465-466, 532-533 | `sources.progress.md`; `sources_pages/`; `../fable_queue_1212/NAX_pages/`; sidecars with address, time and SHA-256 | all present; every sidecar hash recomputed and equal (19 + 3 files) |
| 69, 72, 79, 85-94, 98, 108, 189, 202, 218, 470-479 | eight-character copy names (`0cc63a78`, `1cf03d17`, `f7c0b3c0`, `ef926e88`, `0349f911`, `31ea9d1c`, `ea53c216`, `6b403d59`, `bd07e762`, `fd64b40b`, `97148354`) | each file's sidecar address is the Europe PMC record or full text of the work it is cited for |
| 278 | Matsumoto et al. 2015, "the copy saved by the earlier pass" | `51afbe5f26349de8.txt` (path in the progress log, step 13); sidecar address PMC4427406 full text; hash equal |
| 480-481 | the two PubMed-connector excerpt files | present, hashes equal |
| 487-488 | Europe PMC core records `0cc63a78c223c36c.txt`, `453355d1372678dc.txt` | present; they hold the PMIDs the record reads from them (Watanabe 2006, Nomura 2019, Sakuta, Unezaki; Kinsman 2017, 2020, Guyenet) |
| 11-12 | item 37a of `docs/preregistration.md`, "Amended 8 December 2026, later" | at :2961 (`main`) |
| 13, 309 | held branch: worktree `agent-abd4b2171043eaba3`, head `2605bdda`, not on `origin/main` | holds: the worktree is at `2605bdda` and clean; `2605bdda` is not an ancestor of `origin/main` (`7b93828f`) |
| 311-318 | `MAR_NAX_SODIUM`, `GENE:SCN7A`, `driving_force`, +1, 24.56 mV, `conductance_edge_for_a_pore("Na+", None)`, `tests/test_item37a_structure.py`, `test_nax_takes_the_sodium_only_unit_flagged`, `NAX_CONDUCTANCE_FLAG` in `experiments/build_neuronal_graph_variant.py`, three flags, no `voltage_gates` edge | all exist at `2605bdda` as described: the test at :182, the call at :135, the 24.56 mV pin at :196, the flag at :227 with its three flags; the test asserts no `voltage_gates` edge and only substrate and catalysis edges into the node; `MEMBRANE_POTENTIAL_NODE` is `VM_c` |
| 366-368 | `single_ion_pore_conductance_microsiemens_per_square_centimetre` | `membrane_potential.py:521` on the held branch |
| 319-333 | `trace.md`, `trace.check.md`; F and H; `4c764622`; `03cc9190`; +1.690e-4, +4.198e-3, +1.341e-2 at gains 0.1, 0.5, 0.9 on H; -1 x 1.3062 mV; sixteen pores, three AMPA and one kainate; `VM_c` weight 1; no gene rule for `MAR_NAX_SODIUM` on H | all in `trace.check.md` (T1, T2, T4, "As the branch stands now", summary) as stated; both commits exist |
| 383-384, 389, 406, 412 | trace T1, T4, T5 for the substrate route, the endothelin nodes, the absence of lactate, the unreadable atlas at the trace's head | each in the section named |
| 125-130 | HPA single-nucleus file pinned by SHA-256 `b24e46d4...0edf`; seven nCPM values; Siletti's 113 dissections | the pin is in `docs/data_sources.md` and `scripts/fetch_raw_sources.sh`; the file on disk hashes to it; the seven values re-read here from the file, all equal (N5 on where the trace writes them); 113 in both T5s |
| 22, 535-560 | sheet Nos. 69, 70, 176 | `owner_question_sheet_2026-12-08.md` :1174 (No. 69, the conductance options), :1191 (No. 70, the author-site copy), :2941 (No. 176, the display name) |
| 113-116, 226, 419, 458-463 | the filed record's sections 1-4, 4, 7.1 finding 3, 11 | its sections are 1 Noland, 2 Matsumoto, 3 Salgado-Mozo 2023, 4 the Mouginot laboratory (Tremblay at :318-322, Matsumoto at :326), 7.1 finding 3 at :413, 11 the bibliography drafts (Noland :581, Matsumoto :595, Salgado-Mozo 2023 :608, Tremblay :628-636, Grob :641, Gautron :668-676) |
| 152-153 | Shimizu et al. 2007's author list "as the filed record's bibliography rows hold it" | **does not hold (B3)** |
| 376 | 37a (vii): a resting conductance well sourced for 2 to 4 of 47 populations; `[P 1]` | `docs/preregistration.md:2983`; `[P 1]` present |
| 424 | CLAUDE.md's first Modelling rule | present ("The version closest to physiology is used") |
| 236-238 | Noda and Matsuda 2022: "the next sentence of the review and its figure legend give 140 mM" | the next sentence gives 140 mM; the Figure 2 legend gives 140 (with 170) mM and no 145 |
| 240-243, 262, 288-289, 371-372 | numbers: 161 and 133 mM, 50 pM, 13 to 32 pM (2015 review); 157 mM, 0.52 nM (2022 review); 140, 170 and 100 mM, ~50%, Figure 3C (Berret 2014); 700 MOhm, 144 mM (2025 review); 126, 25, 1.2 mM and -50 mV (Kinsman excerpts) | all present in the copies named; 126 + 25 + 1.2 = 152.2 |
| 290-291 | Kinsman et al. 2020 abstract does not name Nax | holds in both saved core records (no Nax or SCN7A string) |
| 157, 516-517 | Europe PMC core records give `isOpenAccess` N for Shimizu 2007 and for the seven PMCIDs of section 7 | all N in this check's fetch |
| 511-515 | seven addresses, three requests each, 15:27:08Z to 15:40:20Z, 500 or a timeout every time | the job output `tasks/bulqb865e.output` holds 21 requests in that window, each 500 or a timeout (PMC6730094 at 15:32:51Z, PMC5794027 at 15:35:15Z) |
| 470-479 | "licence sentence seen" notes | each full-text copy carries a `<license>` element of the kind noted (CC BY x8, BY-NC, BY-NC-ND); this is a pointer check, not a licence verification |
