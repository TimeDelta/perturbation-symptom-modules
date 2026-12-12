# Mechanical check, round 2, of `sources.md` (pass NAX, Nax and the membrane potential node)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)): (a) each cited work exists; (b) each quotation is word for word in the saved source it is cited from, or
in a second rendering of it; (c) each line, section, page, table, figure or file reference points where it says.
**Whether a source supports what it is cited for was not judged**; that is the substance check, on Fable. Nothing
was edited but this file and its progress log (`sources.mech2.progress.md`); tools and fetched pages are in the
scratchpad's `nax_mech2_tools/` and `nax_mech2_pages/`. No worktree was edited and nothing was committed. Source text
was not printed to the transcript: quotations were compared by script, differences were reported as signatures
(length, character classes, code points), and each quotation is reported below by its number and record lines.

Checked: `sources.md` as corrected on 12 December 2026 (16:39; 821 lines, 82,214 bytes, SHA-256
`667d4dc5ff315b60cbea0cc562d94cb76b2688b565c3d4c872bdcbf942909fb2`), with its log `sources.progress.md` (203 lines)
and the correction's log `sources.fix.progress.md`. The whole record was checked, not only the corrected parts.
Round 1 (`sources.mech.md`) checked the 561-line state of 15:44; its numbering of quotations does not carry over.

Tools: `extract_quotes.py` (145 double-quoted strings, `quotes.json`); `check_quotes2.py` (the comparison, output
`check_quotes2.out` and `check_quotes2.json`, levels only); `diag2.py` (difference signatures only); `placement.py`
(which figure, table, abstract or paragraph a quotation sits in, labels only); `quote_table.md` (section 2).
Pages fetched: two Europe PMC REST requests through `experiments/read_public_page.py` of the `fable-queue-1212`
checkout, 42 s apart, each with its sidecar: `f94e0cbdf5e3d065.txt` (16:56:42Z, core records for the 34 PMIDs the
record cites, hitCount 34) and `844303c89f3467f8.txt` (16:57:24Z, PMC8931054).

## 1. Summary

**Round 1's three blocking findings are corrected.** B1 (the Nomura et al. 2019 abstract) is now Q67 and passes
exactly against both saved renderings; B2 (the option (b) amendment's convention) is now Q123 and is word for word
at `docs/preregistration.md:2966`, inside the amendment of 8 December 2026, later (:2961); B3 (the Shimizu et al.
2007 author list) now points to Europe PMC's saved core record `sources_pages/642565d9f6b23d93.txt`, whose author
string is the nine names the record lists.

**Blocking (1).**

- **B1. Two pointers to "the routes tried" do not reach the routes for two of the papers they name.** Section 5,
  item 7 (record line 671) says Shimizu 2007, Hiyama 2002 and Hiyama 2013 "were not readable by any route this pass
  or its correction tried (routes in sections 2.1, 3.1 and 7)". Section 8, question 5 (lines 807-809) says seven
  papers "could not be read in full by any route tried (section 7)". No route for **Hiyama et al. 2002** is in
  sections 2.1, 3.1 or 7, or anywhere in the record (section 6, line 722, says "not read at all"), and none for
  **Tremblay et al. 2011** is in section 7 or anywhere in the record. For Hiyama 2002 the pass's log holds only the
  identifier lookups (`sources.progress.md` lines 16 and 29: no abstract, no PMCID, `isOpenAccess` N), which the
  record does not give as routes; for Tremblay 2011 neither log (`sources.progress.md`, `sources.fix.progress.md`)
  records any request. The routes for Hiyama 2002 are in the filed record's
  section 12 (`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md:700`: PubMed's record, no abstract, no
  PMCID; Europe PMC's core record); the same section says of Tremblay 2011 that "no full-text route was tried by any
  pass" (:713). Both pointers were added by the correction (the earlier text said "could not be read by any
  permitted route" without a pointer). Fix: point to the filed record's section 12 for Hiyama 2002, and for Tremblay
  2011 say that no full-text route was tried (or try one) rather than that none succeeded.

**Non-blocking (9).**

- **N1. Q23 (line 125), Chen et al. 2020:** Latin "b2" for the source's Greek beta-2. Matches exactly once the
  letter is restored. Round 1's N1, left by the correction.
- **N2. Q57 (lines 275-276), Noda and Hiyama 2015:** Latin "a" for the source's Greek alpha (U+03B1), twice. Matches
  exactly once restored. Round 1's N2, left by the correction.
- **N3. Q33 (lines 150-152), Salgado-Mozo et al. 2025:** one superscript reference call-out of the source (two
  reference numbers) is left out without an ellipsis or bracket, at the quotation's 80th character; otherwise
  verbatim. Round 1's N3, left by the correction.
- **N4. Typographic differences only, counted as passes:** Q35 and Q118 (ASCII hyphen for the source's U+2010), Q86
  (ASCII hyphen for an en dash in a range), Q25 and Q68 (whitespace only); Q9, Q40, Q69, Q70, Q129 and Q130 match one
  rendering exactly and differ from the others only in sub- or superscript markup (Q69 and Q130, from the Berret 2013
  abstract, are exact in the PMC page `check_pages/cb7f3e5f` and differ from both abstract renderings only in the
  superscript plus).
- **N5. Section 7, line 755, "Third routes for those five: the journal's site answered HTTP 403 to the reader on 8
  December".** The log records one request to `jneurosci.org`, for Watanabe et al. 2000 (`sources.progress.md` step
  5, 19:21:58Z), and step 12 says "Third route for the five J Neurosci texts not tried: jneurosci.org refused on 8
  Dec". The sentence reads as five requests. The text predates the correction and round 1 did not flag it.
- **N6. Section 7, line 768, "four searches for a human source (queries and counts in `sources.fix.progress.md`,
  step 3 and 4)".** The pointer resolves; the log there holds five queries (a)-(d) and a looser repeat of (b), and
  section 1.3 (lines 227-229) counts that repeat as a query of its own ("Two PubMed queries ... 0 hits and 1 hit").
  The two counts agree only if the repeat is counted with (b).
- **N7. Section 6, line 705:** Matsumoto et al. 2015 is said to be "re-read here for sections 1.1, 3.2 and 4.3"; it is
  also quoted in section 1.2 (Q43, line 174-175, with its supplementary Figure 4) and section 2.3 (Q80, line 339).
- **N8. Section 2.3, line 320:** Kinsman et al. 2020's affiliations are given as "Pittsburgh and Penn State"; Europe
  PMC's record and the saved full text also name Delaware (the correction's log, step 8, noted it).
- **N9. Small number points.** (i) Line 39 gives the Salgado-Mozo 2023 slope as 1.86 pA/mM; the source states it as
  negative (an inward current per mM). (ii) Section 1.3, line 191, says the HPA values were "re-read by the engineering
  trace and its check, T5": as round 1's N5 found, the dopaminergic value 151.6 is not written in either T5 text (it
  is in their output files). This check re-read all seven values from the pinned file itself
  (`data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip` in the main checkout,
  SHA-256 equal to the pin `b24e46d4...0edf`): each equal, under the cell type the record names.

**For the session, not a finding.** Section 6 (lines 740-741) says the four rows the correction added (Gorter 2010,
Nakamura-Utsunomiya 2022, Shirai 2022, Nakamura-Utsunomiya 2024) "are not yet confirmed against a second index".
This check confirmed all four against Europe PMC's core records: PMIDs, PMCIDs, DOIs, journals, volumes, issues and
pages agree, Gorter 2010 has no PMCID, and Nakamura-Utsunomiya 2022's last author is Hiyama TY (as line 730 says).

Everything else checked holds: all 34 PMIDs, 22 PMCIDs and 25 DOIs resolve to the works named; 131 of the 134 source
quotations pass on the copy they are cited from or a second rendering of it (126 exactly, Q25 and Q68 up to
whitespace, Q35, Q86 and Q118 up to typography), and the three that fail are N1-N3; every file, sidecar, commit, code name, section, table,
figure and reference-number pointer tested resolves where the record says, apart from B1, N5 and N7; the
Goldman-Hodgkin-Katz arithmetic of section 4.3 (flag 1) recomputes as written.

## 2. (b) Quotations

Levels, reached by every ellipsis segment of a quotation: L1 exact after collapsing whitespace; L2 exact after
removing all whitespace; L3 L2 after folding typography only (markdown subscript markers, dash and minus glyphs,
curly quotes, no-break spaces); L4 letters and digits only, case-folded (diagnostic); FAIL not found even at L4.
Segments of a quotation with an ellipsis were also checked to occur in order. XML copies were read with tags
removed, both closed up and replaced by a space; HTML copies the same, scripts and styles removed, with the saved
`*_plain.txt` beside each as a further variant.

Source keys. Europe PMC full-text XML in `sources_pages/`: NH2015 `1cf03d17434316e8.txt` (PMC4325189); NM2022
`6b403d59125169a4.txt` (PMC9363595); NEHME2012 `f7c0b3c0d7587ba1.txt` (PMC3400090); BERRET2014 `fd64b40ba9314d98.txt`
(PMC4255601); SM2025 `bd07e762c9000968.txt` (PMC12678020); MIYATA2022 `ea53c2160ad4f45d.txt`; CHEN2020
`0349f911c57a3b95.txt`; YOO2019 `31ea9d1c2caaa60e.txt`; DAVIS2022 `971483540fd14e1b.txt`. MATSUMOTO2015
`../fable_queue_1208/P3_round2_prefix/nax_scn7a_pore_class_2026-12-08_pages/51afbe5f26349de8.txt` (PMC4427406) and
MATSU_PLAIN `matsumoto2015_plain_fix.txt`. PMC website pages: SM2023 `fix_pages/6831f84c32cf2a87.html`
(PMC10711705); GROB2004 `check_pages/c44d69fd5fa68eae.html`; BERRET2013 `check_pages/cb7f3e5f38433cb9.html`;
KINSMAN2020 `check_pages/6f3cc6dbc1fbb953.html`. HPA_TISSUE `fix_pages/7c30eb67148e9c3b.html`; HPA_BRAIN
`fix_pages/ceddef3e56c23776.html`. Connector texts: GORTERx and NU2022x, the two abstracts in `fix_pages/`;
KINSMAN2017x, GUYENET2017x and JNEURO5x, the three excerpt files in `../fable_queue_1212/NAX_pages/`. Europe PMC core
records: CORE_0cc6 and CORE_6425, the saved `sources_pages/0cc63a78c223c36c.txt` and `642565d9f6b23d93.txt` (8
December); EPMC2:<PMID>, this check's `nax_mech2_pages/f94e0cbdf5e3d065.txt`. Repository (`fable-queue-1212` checkout
at `6458a4a5`; every file named is identical to `origin/main` `7b93828f`): FILED
`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`, PREREG `docs/preregistration.md`, SHEET
`docs/records/2026-12/owner_question_sheet_2026-12-08.md`, HPA_MAP `docs/drafts/hpa_cluster_type_mapping_2026-11-28.md`,
HPA_SIL `docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md`. Held branch (worktree `agent-abd4b2171043eaba3`,
`2605bdda`, clean): FLAG the value of `NAX_CONDUCTANCE_FLAG`, DOCSTRING the docstring of
`single_ion_pore_conductance_microsiemens_per_square_centimetre`, TEST37A `tests/test_item37a_structure.py`. Beside
the record: TRACE, TRACECHECK, BEFORE (`sources.md.before_fix_1212`), NAXPROGRESS (`sources.progress.md`).

| Q | Record lines | Attributed to | Levels (cited copy first) | Verdict |
|---|---|---|---|---|
| 1 | 22-23 | owner's words | PREREG=L1; SHEET=L1 | PASS |
| 2 | 23-23 | owner's words | PREREG=L1; SHEET=L1 | PASS |
| 3 | 24-24 | item 37a amendment heading | PREREG=L1 | PASS |
| 4 | 28-28 | the record's own term or search string | - | not a quotation of a source |
| 5 | 28-29 | the record's own term or search string | - | not a quotation of a source |
| 6 | 30-30 | the record's own term or search string | - | not a quotation of a source |
| 7 | 31-31 | the record's own term or search string | - | not a quotation of a source |
| 8 | 44-44 | the record's own term or search string | - | not a quotation of a source |
| 9 | 93-94 | Watanabe 2000 abstract | JNEURO5x=L1; CORE_6425:11027237=L4; EPMC2:11027237=L4 | PASS (Europe PMC renderings differ only in sub/superscript markup) |
| 10 | 95-96 | Watanabe 2006 abstract | CORE_0cc6:16223844=L1; EPMC2:16223844=L1 | PASS |
| 11 | 97-98 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 12 | 98-99 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 13 | 100-103 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 14 | 103-104 | Noda Hiyama 2015 | NH2015=L1[L1,L1] | PASS |
| 15 | 104-105 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 16 | 109-111 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 17 | 111-112 | Matsumoto 2015 Fig 1 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 18 | 113-113 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 19 | 113-115 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 20 | 119-120 | Nehme 2012 | NEHME2012=L1 | PASS |
| 21 | 120-121 | Nehme 2012 | NEHME2012=L1 | PASS |
| 22 | 124-125 | Chen 2020 | CHEN2020=L1 | PASS |
| 23 | 125-125 | Chen 2020 | CHEN2020=FAIL | FAIL, non-blocking (round 1 N1, unchanged): Latin 'b2' for the source's Greek beta-2; L1 once restored |
| 24 | 126-127 | Yoo 2019 | YOO2019=L1 | PASS |
| 25 | 130-132 | Miyata 2022 | MIYATA2022=L2 | PASS (whitespace only) |
| 26 | 136-137 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 27 | 143-144 | Nehme 2012 | NEHME2012=L1 | PASS |
| 28 | 147-147 | Salgado-Mozo 2023 abstract | SM2023=L1; EPMC2:37783507=L1; FILED=L1 | PASS |
| 29 | 147-148 | Salgado-Mozo 2023 abstract | SM2023=L1; EPMC2:37783507=L1; FILED=L1 | PASS |
| 30 | 148-149 | Salgado-Mozo 2023 full text | SM2023=L1 | PASS |
| 31 | 149-150 | Salgado-Mozo 2023 full text | SM2023=L1 | PASS |
| 32 | 150-150 | Salgado-Mozo 2023 full text | SM2023=L1 | PASS |
| 33 | 150-152 | Salgado-Mozo 2025 | SM2025=FAIL | FAIL, non-blocking (round 1 N3, unchanged): one superscript reference call-out (two numbers) omitted without a mark; otherwise verbatim |
| 34 | 153-153 | Salgado-Mozo 2025 Fig 8 legend | SM2025=L1 | PASS |
| 35 | 153-155 | Salgado-Mozo 2025 | SM2025=L3 | PASS (source has U+2010 hyphen) |
| 36 | 159-160 | Grob 2004 full text | GROB2004=L1 | PASS |
| 37 | 160-161 | Nehme 2012 | NEHME2012=L1 | PASS |
| 38 | 164-164 | Nehme 2012 | NEHME2012=L1 | PASS |
| 39 | 165-166 | Nehme 2012 | NEHME2012=L1 | PASS |
| 40 | 169-170 | Grob 2004 abstract | JNEURO5x=L1; EPMC2:15102913=L4; GROB2004=L3 | PASS (other renderings differ only in markdown subscript and markup) |
| 41 | 172-172 | Tremblay 2011 abstract (filed record s.4) | FILED=L1[L1,L1]; EPMC2:21084682=L1[L1,L1] | PASS |
| 42 | 173-174 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 43 | 174-175 | Matsumoto 2015 (suppl Fig 4) | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 44 | 176-177 | Nehme 2012 | NEHME2012=L1 | PASS |
| 45 | 184-184 | the record's own term or search string | - | not a quotation of a source |
| 46 | 196-196 | HPA mapping draft | HPA_MAP=L1 | PASS |
| 47 | 197-198 | HPA-Siletti record | HPA_SIL=L1 | PASS |
| 48 | 209-209 | Gorter 2010 abstract | GORTERx=L1; EPMC2:20738386=L1 | PASS |
| 49 | 209-211 | Gorter 2010 abstract | GORTERx=L1; EPMC2:20738386=L1 | PASS |
| 50 | 217-218 | HPA tissue page | HPA_TISSUE=L1 | PASS |
| 51 | 219-219 | HPA brain page | HPA_BRAIN=L1 | PASS |
| 52 | 225-225 | Nakamura-Utsunomiya 2022 abstract | NU2022x=L1; EPMC2:35419873=L1 | PASS |
| 53 | 232-233 | Gautron 2001 abstract (filed record) | FILED=L1; EPMC2:11241741=L1 | PASS |
| 54 | 235-235 | the record's own term or search string | - | not a quotation of a source |
| 55 | 272-273 | Shimizu 2007 abstract | CORE_6425:17408578=L1; EPMC2:17408578=L1 | PASS |
| 56 | 273-274 | Shimizu 2007 abstract | CORE_6425:17408578=L1; EPMC2:17408578=L1 | PASS |
| 57 | 275-276 | Noda Hiyama 2015 | NH2015=FAIL | FAIL, non-blocking (round 1 N2, unchanged): Latin 'a1 and a2' for the source's Greek alpha-1, alpha-2; L1 once restored |
| 58 | 276-277 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 59 | 277-278 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 60 | 278-279 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 61 | 279-280 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 62 | 283-285 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 63 | 285-286 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 64 | 290-290 | the record's own term or search string | - | not a quotation of a source |
| 65 | 290-290 | the record's own term or search string | - | not a quotation of a source |
| 66 | 290-290 | the record's own term or search string | - | not a quotation of a source |
| 67 | 297-298 | Nomura 2019 abstract | CORE_0cc6:30503172=L1; EPMC2:30503172=L1 | PASS (round 1 B1 corrected) |
| 68 | 302-303 | Watanabe 2000 abstract | JNEURO5x=L2; CORE_6425:11027237=L4; EPMC2:11027237=L4 | PASS (whitespace only) |
| 69 | 307-308 | Berret 2013 abstract | JNEURO5x=L4; CORE_6425:23407962=L4; EPMC2:23407962=L4; BERRET2013=L1 | PASS (exact in the PMC page; the two abstract renderings differ only in superscript markup) |
| 70 | 309-309 | Berret 2013 abstract | JNEURO5x=L1; CORE_6425:23407962=L4; EPMC2:23407962=L4; BERRET2013=L3 | PASS (other renderings differ only in markup) |
| 71 | 311-313 | Berret 2014 | BERRET2014=L1 | PASS |
| 72 | 317-317 | Nehme 2012 | NEHME2012=L1 | PASS |
| 73 | 317-318 | Guyenet 2017 | GUYENET2017x=L1 | PASS |
| 74 | 320-322 | Kinsman 2020 full text | KINSMAN2020=L1 | PASS |
| 75 | 326-328 | Salgado-Mozo 2025 | SM2025=L1 | PASS |
| 76 | 330-331 | Salgado-Mozo 2023 full text | SM2023=L1 | PASS |
| 77 | 332-332 | Salgado-Mozo 2023 full text | SM2023=L1 | PASS |
| 78 | 334-335 | Grob 2004 abstract | JNEURO5x=L1; EPMC2:15102913=L1; GROB2004=L1 | PASS |
| 79 | 337-338 | Grob 2004 full text | GROB2004=L1 | PASS |
| 80 | 339-339 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 81 | 340-341 | Davis 2022 abstract | DAVIS2022=L1; EPMC2:35784866=FAIL | PASS in the cited full text (not attributed to the abstract) |
| 82 | 342-342 | Davis 2022 abstract | DAVIS2022=L1; EPMC2:35784866=L1 | PASS |
| 83 | 344-344 | Davis 2022 figure legend | DAVIS2022=L1 | PASS |
| 84 | 346-347 | Davis 2022 figure legend | DAVIS2022=L1 | PASS |
| 85 | 355-355 | earlier version of the record | BEFORE=L1 | PASS |
| 86 | 368-370 | Noda Matsuda 2022 | NM2022=L3 | PASS (source has an en dash in a range) |
| 87 | 370-370 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 88 | 370-371 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 89 | 371-372 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 90 | 374-374 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 91 | 374-374 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 92 | 375-375 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 93 | 375-376 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 94 | 376-377 | Noda Hiyama 2015 | NH2015=L1 | PASS |
| 95 | 378-378 | Noda Matsuda 2022 | NM2022=L1 | PASS |
| 96 | 385-386 | Guyenet 2017 | GUYENET2017x=L1 | PASS |
| 97 | 393-393 | Noda Matsuda 2022 (table) | NM2022=L1[L1,L1] | PASS |
| 98 | 394-394 | Salgado-Mozo 2025 (table) | SM2025=L1 | PASS |
| 99 | 394-394 | Salgado-Mozo 2025 or 2023 (table) | SM2025=L1; SM2023=FAIL | PASS (in the 2025 review; the table cites both) |
| 100 | 395-395 | table: Grob 2004 / Berret 2013 / Tremblay 2011 | JNEURO5x=L4; EPMC2:15102913=L1; GROB2004=L1; BERRET2013=FAIL; FILED=L1; EPMC2:21084682=FAIL | PASS (Grob 2004 abstract and full text; filed record) |
| 101 | 395-395 | Grob 2004 full text (table) | GROB2004=L1 | PASS |
| 102 | 395-395 | Grob 2004 full text (table) | GROB2004=L1 | PASS |
| 103 | 396-396 | Berret 2014 (table) | BERRET2014=L1 | PASS |
| 104 | 398-398 | Kinsman 2017 (table) | KINSMAN2017x=L1 | PASS |
| 105 | 399-399 | Davis 2022 legend (table) | DAVIS2022=L1 | PASS |
| 106 | 403-405 | Berret 2014 | BERRET2014=L1 | PASS |
| 107 | 405-406 | Berret 2014 | BERRET2014=L1 | PASS |
| 108 | 409-409 | Berret 2014 | BERRET2014=L1 | PASS |
| 109 | 411-412 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 110 | 412-412 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 111 | 414-415 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 112 | 416-416 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 113 | 417-418 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 114 | 419-419 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 115 | 419-420 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 116 | 428-428 | Grob 2004 full text | GROB2004=L1 | PASS |
| 117 | 428-429 | Grob 2004 full text | GROB2004=L1 | PASS |
| 118 | 434-435 | Salgado-Mozo 2025 | SM2025=L3 | PASS (source has U+2010 hyphen) |
| 119 | 441-442 | Guyenet 2017 | GUYENET2017x=L1 | PASS |
| 120 | 473-473 | code argument | TEST37A=L1 | PASS |
| 121 | 490-490 | trace.md item | TRACE=L1; TRACECHECK=L1 | PASS |
| 122 | 499-499 | option (c) amendment | PREREG=L1 | PASS |
| 123 | 507-508 | option (b) amendment | PREREG=L1 | PASS (later amendment, :2966) |
| 124 | 513-513 | flag 1 wording | FLAG=L1; PREREG=L1 | PASS |
| 125 | 518-518 | Matsumoto 2015 (filed record) | FILED=L1; MATSUMOTO2015=L1; MATSU_PLAIN=FAIL | PASS |
| 126 | 519-520 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 127 | 521-521 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 128 | 522-523 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |
| 129 | 526-528 | Tremblay 2011 abstract (filed record) | FILED=L1[L1,L1]; EPMC2:21084682=L4[L4,L1] | PASS (Europe PMC differs only in superscript markup) |
| 130 | 529-529 | Berret 2013 abstract | JNEURO5x=L4; CORE_6425:23407962=L4; EPMC2:23407962=L4; BERRET2013=L1 | PASS (exact in the PMC page; abstract renderings differ only in superscript markup) |
| 131 | 534-535 | Salgado-Mozo 2023 full text | SM2023=L1 | PASS |
| 132 | 544-544 | Salgado-Mozo 2025 | SM2025=L1 | PASS |
| 133 | 558-559 | docstring | DOCSTRING=L1[L1,L1] | PASS |
| 134 | 570-571 | flag 3 wording | FLAG=L1; PREREG=L1 | PASS |
| 135 | 615-615 | filed record 7.1 finding 3 | FILED=L1 | PASS |
| 136 | 624-624 | option (c) amendment | PREREG=L1 | PASS |
| 137 | 624-625 | option (c) amendment | PREREG=L1 | PASS |
| 138 | 678-678 | the record's own term or search string | - | not a quotation of a source |
| 139 | 689-689 | Noda Matsuda 2022 licence | NM2022=L1 | PASS |
| 140 | 704-704 | Salgado-Mozo 2023 PMC page | SM2023=L1 | PASS |
| 141 | 753-753 | PubMed connector message | JNEURO5x=L1; NAXPROGRESS=L1 | PASS |
| 142 | 754-755 | PubMed connector message | JNEURO5x=L1; NAXPROGRESS=FAIL | PASS |
| 143 | 763-763 | earlier version of the record | BEFORE=L1 | PASS |
| 144 | 815-815 | amendment's sentence | PREREG=L1; FILED=FAIL | PASS (option (c) amendment, :2942) |
| 145 | 817-818 | Matsumoto 2015 | MATSUMOTO2015=L1; MATSU_PLAIN=L1 | PASS |

Placement checks made beside the table (`placement.py`, labels only): Q17 and Q18 are in the Matsumoto 2015 caption
labelled Fig1 (line 111 says "Figure 1"); Q43 and Q114 are in a paragraph that cites S4 Fig, whose caption names the
MnPO (line 175, "its supplementary Figure 4"); Matsumoto 2015's references 22, 23 and 25 are Berret 2014, Nehmé 2012
and Tremblay 2011, and Q113's paragraph cites reference 22 (lines 417-418); Q34 is in the Salgado-Mozo 2025 caption
labelled FIGURE8 (line 153); Q83, Q84 and Q105 are in the Davis 2022 caption labelled FIGURE5 ("figure legend",
lines 343-347 and the table at line 399), whose p-values include 0.06 and 0.04 and whose two depolarisation
differences are 2.87 and 3.09 mV (line 345, "about 3 mV"); Q36 sits beside the source's "data not shown" (line 160).
Nehmé 2012's Table 3 (line 164) has the rows OVLT, SFO, EM, AP and MnPO by Nax, +NeuN, +GFAP and +Vimentin in rat and
mouse, the AP row negative for all three markers in both species; its Table 4 (line 144) has three rows of
supraoptic and paraventricular cells, Nax+NeuN positive and GFAP and vimentin negative in both species; Nehmé 2012
cites Gorter (line 214) and holds the RT-PCR on micropunched tissue (line 162). Q46 is at `HPA_MAP:30` and Q47 at
`HPA_SIL:26`. Q1 and Q2 are at `PREREG:2963-2964`; Q3 at :2961; Q122, Q136 and Q137 at :2947 and :2950 and Q144 at
:2942, all in the option (c) amendment (:2910); Q123 at :2966, Q124 at :2972 and Q134 at :2975, in the amendment of
8 December 2026, later (:2961). Q135 is the filed record's section 7.1, finding 3 (:413). Q125 and the Tremblay
abstract (Q41, Q129) are in the filed record's sections 2.2 (:164) and 4 (:324). Q121 is the trace's item that
`trace.check.md` corrects. Q85 and Q143 are the earlier wording in `sources.md.before_fix_1212`.

Numbers taken from sources, checked for presence in the copy named (not for what they support): Salgado-Mozo 2023:
1.86 pA/mM (negative in the source, N9), 17.5 +- 2.5 and 19.9 mV, internal 60 NaCl, 25 CsCl, 2 KCl, external 8.9
CsCl, 2 KCl and a +72 mM citrate step, "2-3 weeks", +3, +4, +9 and +15 mM steps, 36%, 76.6%; its dispersion is
stated as mean +- SEM (never SD), so "two standard errors" (line 542) reads its +- 2.5 correctly. Grob 2004: 142,
130 and 100 against 145 mM, 3.2, 4.1 and 6 mV, "7 of the 10". Berret 2013: 11.85 and 13.6 mV; no knockdown or siRNA
anywhere in the full text (line 309). Kinsman 2017 excerpts: 126, 25 and 1.2 mM, +2.5, +5, +10 mM, -50 mV; 126 + 25
+ 1.2 = 152.2. Matsumoto 2015: 160 mM, the N2a-Mf1 line, serum-depleted medium, dbcAMP, retinoic acid. Berret 2014:
140, 170 and 100 mM, 50%, Figure 3C. SM2025: about 700 MOhm, 140 and 144 mM, -50 mV. Gorter 2010 abstract: PCR,
immunocytochemistry, western blot. HPA tissue page: one antibody identifier.

Arithmetic of section 4.3, flag 1 (lines 538-542), recomputed: 19.9 mV for 132 over 60 mM implies RT/F = 25.239 mV;
with one permeability r for caesium and potassium (external 8.9 + 2, internal 25 + 2), r = 0.3 gives 135.27 / 68.10
and 17.32 mV, r = 0.5 gives 137.45 / 73.50 and 15.80 mV, r = 1 gives 142.9 / 87.0 and 12.53 mV, as written;
17.5 - 12.5 = 2 x 2.5.

## 3. (a) Existence of the cited works

Resolved through Europe PMC's REST service, `nax_mech2_pages/f94e0cbdf5e3d065.txt` (the 34 PMIDs, hitCount 34) and
`844303c89f3467f8.txt` (PMC8931054). Every PMID exists; every PMCID and DOI the record pairs with a PMID is the one
Europe PMC holds for it (DOIs compared case-insensitively); author lists, years, journals, volumes, issues and pages
agree where the record gives them; affiliations agree where the record names a laboratory's city (N8 aside).

| Record lines | Work | PMID | PMCID | DOI | Result |
|---|---|---|---|---|---|
| 688 | Noda, Hiyama 2015, Pflugers Arch 467:465-474 | 25491503 | PMC4325189 | 10.1007/s00424-014-1662-4 | all agree; 467(3) |
| 689 | Noda, Matsuda 2022, Proc Jpn Acad Ser B 98(7):283-324 | 35908954 | PMC9363595 | 10.2183/pjab.98.016 | all agree |
| 690 | Nehmé, Henry, Mouginot, Drolet 2012, Front Neuroanat 6:26 | 22833716 | PMC3400090 | 10.3389/fnana.2012.00026 | all agree; four authors; Laval |
| 691 | Berret et al. 2014, Front Cell Neurosci 8:413 | 25538563 | PMC4255601 | 10.3389/fncel.2014.00413 | all agree; Laval |
| 692 | Salgado-Mozo et al. 2025, J Neuroendocrinol | 40925856 | PMC12678020 | 10.1111/jne.70091 | all agree (37(12):e70091); McGill |
| 693 | Miyata 2022, Front Neurosci | 36278020 | PMC9583022 | 10.3389/fnins.2022.991779 | all agree |
| 694 | Sullivan, Potthoff, Flippo 2022, Cells 11:1565 | 35563871 | PMC9104898 | 10.3390/cells11091565 | all agree |
| 695 | Chen et al. 2020, eNeuro | 31915267 | PMC6984808 | 10.1523/ENEURO.0345-19.2019 | all agree |
| 696 | Yoo et al. 2019, Front Neurosci 13:240 | 30941008 | PMC6433882 | 10.3389/fnins.2019.00240 | all agree |
| 697 | Davis, Paterson, Herring 2022, Front Physiol 13:931094 | 35784866 | PMC9247455 | 10.3389/fphys.2022.931094 | all agree; Oxford |
| 698 | Kinsman et al. 2017, Hypertension 69(1):163-170 | 27895193 | PMC5794027 | 10.1161/HYPERTENSIONAHA.116.08372 | all agree |
| 699 | Guyenet 2017, Hypertension 69(1) | 27895191 | PMC5145757 | 10.1161/HYPERTENSIONAHA.116.08470 | all agree (20-22; "Comment"; no abstract) |
| 700 | Grob et al. 2004, J Neurosci 24(16):3974-3984 | 15102913 | PMC6729411 | 10.1523/JNEUROSCI.3720-03.2004 | all agree; Laval |
| 701 | Berret et al. 2013, J Neurosci 33(7):3067-3078 | 23407962 | PMC6619214 | 10.1523/JNEUROSCI.4801-12.2013 | all agree; Laval |
| 702 | Hiyama et al. 2004, J Neurosci | 15496663 | PMC6730094 | 10.1523/JNEUROSCI.2795-04.2004 | all agree (24(42):9276-9281) |
| 703 | Kinsman et al. 2020, J Neurosci 40(10):2069-2079 | 32005766 | PMC7055145 | 10.1523/JNEUROSCI.2208-19.2020 | all agree (N8) |
| 704, 21-39, 145-150 | Salgado-Mozo et al. 2023, J Neurosci 43(49):8306-8316 | 37783507 | PMC10711705 | 10.1523/JNEUROSCI.1203-23.2023 | all agree; McGill |
| 705 | Matsumoto et al. 2015, PLoS One 10(5):e0126109 | 25961826 | PMC4427406 | 10.1371/journal.pone.0126109 | all agree |
| 258-262, 720 | Shimizu et al. 2007, Neuron 54(1):59-72 | 17408578 | none | 10.1016/j.neuron.2007.03.014 | all agree; nine authors as listed; `isOpenAccess` N |
| 366, 721 | Hiyama et al. 2013, Cell Metab | 23541371 | none | not given | exists: 17(4):507-519; no PMCID |
| 722 | Hiyama et al. 2002, Nat Neurosci | 11992118 | none | not given | exists: 5(6):511-512; no PMCID; no abstract |
| 723 | Watanabe et al. 2000, J Neurosci 20(20):7743-7751 | 11027237 | PMC6772860 | 10.1523/JNEUROSCI.20-20-07743.2000 | all agree |
| 724 | Watanabe et al. 2006, Am J Physiol Regul Integr Comp Physiol | 16223844 | none | not given | exists: 290(3):R568-76; no PMCID |
| 725 | Nomura et al. 2019, Neuron 101:60 | 30503172 | not checked | - | exists: 101(1):60-75.e6; no PMCID |
| 726 | Sakuta et al. 2016 | 27252474 | not checked | - | exists: Am J Physiol Regul Integr Comp Physiol 311(2):R299-306 |
| 727 | Sakuta et al. 2020 (two records) | 31150667, 32372285 | not checked | - | both exist, both 2020: Neurosci Res 154:45-51; Pflugers Arch 472(5):609-624 |
| 728 | Unezaki et al. 2014 | 24730033 | not checked | - | exists: Eur J Neurosci 39(5):720-729 |
| 207-215, 729 | Gorter et al. 2010, Epilepsia 51(9):1791-800 | 20738386 | none | 10.1111/j.1528-1167.2010.02678.x | all agree; Amsterdam; no PMCID |
| 221-222, 730 | Nakamura-Utsunomiya et al. 2022, Clin Endocrinol (Oxf) 97(1):72-80 | 35419873 | none | 10.1111/cen.14737 | all agree; 32 authors, the last Hiyama TY |
| 222, 731 | Shirai et al. 2022, CEN Case Rep 11(1):110-115 | 34420198 | PMC8811089 | 10.1007/s13730-021-00638-2 | all agree; case report |
| 223, 732 | Nakamura-Utsunomiya 2024, Endocr J 71(11):1023-1029 | 38972727 | PMC11778392 | 10.1507/endocrj.EJ24-0058 | all agree; review |
| 678-680 | Noland et al. 2022 | (35301303) | PMC8931054 | - | exists: Nat Commun 13:1416 |
| 680 | Tremblay et al. 2011 | 21084682 | - | - | exists: J Neurophysiol 105(2):650-660 |
| 680 | Gautron et al. 2001 | 11241741 | - | - | exists: Glia 33(3):230-240 |

## 4. (c) References and pointers

| Record lines | Pointer | Result |
|---|---|---|
| 5-7, 773-786 | `sources.progress.md`; `sources_pages/`; `../fable_queue_1212/NAX_pages/`; `check_pages/`; `fix_pages/`; sidecars | all present; every sidecar hash recomputed and equal (sources_pages 19, NAX_pages 3, check_pages 4, fix_pages 3, the two connector abstracts against their `.sha256`, and `51afbe5f26349de8.txt`) |
| 9-11 | `sources.check.md`, `sources.mech.md`, `sources.fix.progress.md`, `sources.md.before_fix_1212`; "ten blocking findings" | present; substance B1, B2 (two parts), B3-B6 and mechanical B1-B3 make ten |
| 22-26 | item 37a of `docs/preregistration.md`, "Amended 8 December 2026, later" | :2961, inside item 37a (:2854) |
| 25-27, 469 | held branch: worktree `agent-abd4b2171043eaba3`, head `2605bdda`, not on `origin/main` | holds: at `2605bdda`, clean, not an ancestor of `origin/main` |
| 33-39, 145-150, 704, 772, 777 | Salgado-Mozo 2023 from PMC10711705, `fix_pages/6831f84c32cf2a87.html`, 16:37:10Z, plain text beside it | sidecar address `pmc.ncbi.nlm.nih.gov/articles/PMC10711705/`, 16:37:10Z, HTTP 200, hash equal; `_plain.txt` present; page shows "SfN exclusive license" (Q140) |
| 39, 776-778 | round 1's note N6 | `sources.mech.md`, N6 |
| 93-137, 296, 688-697 | eight-character copy names (`0cc63a78`, `1cf03d17`, `f7c0b3c0`, `ef926e88`, `0349f911`, `31ea9d1c`, `ea53c216`, `6b403d59`, `bd07e762`, `fd64b40b`, `97148354`) | each sidecar's address is the Europe PMC record or full text of the work it is cited for; `0cc63a78` holds PMIDs 16223844, 24730033, 25538563, 27252474, 30503172, 31150667, 32372285 |
| 147, 307, 320, 334-338, 700-703, 758-763 | `check_pages/` copies `cb7f3e5f` (PMC6619214), `c44d69fd` (PMC6729411), `375107df` (PMC6730094), `6f3cc6db` (PMC7055145); "16:03Z"; Watanabe 2000 check page at 16:03:30Z | sidecar addresses as named, 16:03:04Z-16:03:42Z, HTTP 200; the 16:03:30Z refusal is in `sources.check.progress.md` step 7 |
| 172, 360, 616, 678-681, 705 | the filed record's sections 1-4, 4, 7.1 finding 3, 11 | sections 1 Noland, 2 Matsumoto, 3 Salgado-Mozo 2023, 4 the Mouginot laboratory (Tremblay :324); finding 3 at :413 in 7.1; section 11 holds entries for Noland, Matsumoto, Salgado-Mozo 2023, Tremblay, Grob and Gautron |
| 188-200 | HPA pin `b24e46d4...0edf`; seven nCPM values; the two repository records; Siletti's 113 dissections; trace T5 | pin in `docs/data_sources.md` and `scripts/fetch_raw_sources.sh`; the file hashes to it; values re-read, each equal (N9); Q46 at `docs/drafts/hpa_cluster_type_mapping_2026-11-28.md:30`, Q47 at `docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md:26`; 113 in both T5 texts |
| 207-229, 768-771 | Gorter abstract and Wiley 403 at 16:30:32Z; HPA pages at 16:30:37Z and 16:30:44Z; queries in `sources.fix.progress.md`, step 3 and 4 | the abstract in `fix_pages/` with its hash; 16:30:32Z in the log, step 4; sidecars: `/brain` 16:30:37Z (`ceddef3e`), `/tissue` 16:30:44Z (`7c30eb67`); queries and counts in steps 3-4 (N6) |
| 258-266, 720 | Shimizu 2007: author list as Europe PMC's saved core record holds it; no row in the filed record; no `docs/references.bib` entry; `isOpenAccess` N; cell.com refusal 19:21:42Z; DOI stub | `642565d9f6b23d93.txt` author string equal; no Shimizu row in the filed record; no entry for 17408578 or its DOI in `docs/references.bib`; N in both core records; 19:21:42Z in `sources.progress.md` step 5; `97dca905` is the doi.org landing page |
| 366 | Hiyama 2013, publisher refusal 19:21:49Z | `sources.progress.md` step 5 |
| 469-491 | `MAR_NAX_SODIUM`, `GENE:SCN7A`, `driving_force`, 24.56 mV, `conductance_edge_for_a_pore("Na+", None)`, `tests/test_item37a_structure.py`, `test_nax_takes_the_sodium_only_unit_flagged`, `NAX_CONDUCTANCE_FLAG`, no `voltage_gates` edge; `trace.md`, `trace.check.md`; F and H; `4c764622`, `03cc9190`; +1.690e-4, +4.198e-3, +1.341e-2; -1 x 1.3062 mV; three AMPA and one kainate | at `2605bdda`: call :135, test :182, 24.56 pin :196, no-`voltage_gates` assertion :199, flag :227; both commits exist; the numbers and the correction are in `trace.check.md` (T1, T2, T4, "As the branch stands now"); trace files unchanged since 8 December |
| 558-559 | `single_ion_pore_conductance_microsiemens_per_square_centimetre` | `membrane_potential.py:521` at `2605bdda` |
| 566-567 | 37a (vii): 2 to 4 of 47 populations; `[P 1]` | `docs/preregistration.md:2982-2983`; `[P 1]` at :2974 and :2986 |
| 574, 580, 598, 607 | trace T1, T4, T5 (substrate route, endothelin nodes, no lactate node, atlas unreadable at the trace's head) | each in the section named, as round 1 found; files unchanged |
| 621 | CLAUDE.md's first Modelling rule | present ("The version closest to physiology is used") |
| 669-671 | "routes in sections 2.1, 3.1 and 7" for Shimizu 2007, Hiyama 2002, Hiyama 2013 | **holds for Shimizu (2.1) and Hiyama 2013 (3.1); not for Hiyama 2002 (B1)** |
| 705 | Matsumoto 2015 "re-read here for sections 1.1, 3.2 and 4.3" | holds, but incomplete (N7) |
| 740-741 | the four rows added by the correction not confirmed against a second index | now confirmed against Europe PMC (section 1) |
| 744-757 | seven addresses, three requests each, waits of 10 and 30 s, 15:27:08Z-15:40:20Z; connector answers; `isOpenAccess` N | `tasks/bulqb865e.output`: 21 requests, 3 per PMCID, first 15:27:08Z, last 15:40:20Z; log step 12 holds the connector answers; N for all seven in this check's fetch |
| 755-756 | "Third routes for those five: the journal's site answered HTTP 403 ... on 8 December" | one request logged (Watanabe 2000); N5 |
| 761-763 | `europepmc.org/articles/<PMCID>?pdf=render` disallowed by robots | recorded in `sources.check.progress.md` step 7 and `sources.check.md:41` |
| 34, 39, 776 | sheet No. 70 | `owner_question_sheet_2026-12-08.md:1191` (the author's site, the refusal rule) |
| 807-809 | question 5: seven papers "could not be read in full by any route tried (section 7)" | **section 7 holds routes for Shimizu, Hiyama 2013, Watanabe 2006, Watanabe 2000 and Gorter; none for Hiyama 2002 or Tremblay 2011 (B1)** |
| 21, 815, 819 | sheet Nos. 69 and 176; the amendment's "mention no knockdown" | :1174 (No. 69, the conductance options), :2941 (No. 176, the display name); Q144 at `docs/preregistration.md:2942` in the option (c) amendment |
| 13-19, 77-84, 168-183, 339, 360, 444, 495-507, 553, 583-611, 629-671, 796-820 | internal pointers to sections, flags, questions and points (58 matches of a scan; one is a number) | each resolves to a section that holds the named content, apart from B1 and N7 |

## 5. Files

Written by this check: this report; `sources.mech2.progress.md`; in the scratchpad, `nax_mech2_tools/`
(`extract_quotes.py`, `quotes.json`, `check_quotes2.py`, `check_quotes2.out`, `check_quotes2.json`, `diag2.py`,
`placement.py`, `quote_table.md`, `urls.txt`) and `nax_mech2_pages/` (two Europe PMC responses with sidecars). Nothing
else was changed.
