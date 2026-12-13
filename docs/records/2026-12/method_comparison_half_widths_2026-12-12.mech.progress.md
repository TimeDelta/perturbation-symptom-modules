# Progress log: mechanical check, round 1, of `method_comparison_half_widths_2026-12-12.md` (12 December 2026)

Opus 5.5 (`claude-opus-5-5`), CLAUDE.md "Models", item (3): existence of each cited work, word-for-word quotation
check against saved sources, and line/section/table/file references. Support is not judged. Report:
`method_comparison_half_widths_2026-12-12.mech.md`. Scratch scripts in the session scratchpad
(`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech_P25/`).

1. Read the record (470 lines) and the pass's progress log (95 lines) in full. Next: list the pass folder and its
   MANIFEST, then extract the quotations.
2. Pass folder `fable_queue_1212/P25_pages/`: 14 MANIFEST rows, each SHA-256 recomputed and equal; four reader pages,
   each `.json` sidecar's SHA-256 equal to its file. Reader pages: `408a33ddf9b9b867.html` (doi.org to Elsevier linking
   page), `85e649577f1fa824.txt` (Europe PMC fullTextXML PMC3602653), `d014c1cb27c946c4.txt` (Europe PMC search, 19
   PMIDs), `d217411f3eeeb962.txt` (Europe PMC search, 5 PMIDs). Identifiers in the record by script: 29 PMIDs, 32 DOIs
   (one, Neher 1992's, cut by the regex at its parenthesis and handled by hand), 8 PMCIDs.
3. PubMed connector `get_article_metadata`, PMIDs batch 1 of 2 (15): all 15 resolve; first author, year, journal and
   every DOI/PMCID the record pairs with them agree: 17591680 Friden 2007 DMD 10.1124/dmd.107.015222; 18300299 Waters
   2008 J Pharm Sci 10.1002/jps.21317; 19116265 Liu 2009 DMD 10.1124/dmd.108.024125; 19756019 Friden 2010 JCBFM; 20549836
   Uchimura 2010 BDD 10.1002/bdd.711; 21149540 Friden 2011 DMD 10.1124/dmd.110.035998; 22643060 Kramer 2012 J Med Chem;
   23336814 Loryan 2013 Fluids Barriers CNS PMC3602653 10.1186/2045-8118-10-6; 23613770 Kalliokoski 2013 PLoS One
   PMC3628986; 24989891 Abduljalil 2014 DMD 10.1124/dmd.114.058099; 25116691 Wang 2014 J Pharm Sci; 25150838 SEQC 2014
   Nat Biotechnol PMC4321899 10.1038/nbt.2957; 25829468 Danielsson 2015 Brief Bioinform PMC4652619 10.1093/bib/bbv017;
   26117540 Yu 2015 NAR PMC4538815 10.1093/nar/gkv608; 30362129 Ryu 2018 BDD 10.1002/bdd.2160. Next: batch 2.
4. PubMed connector `convert_article_ids` on the other 14 PMIDs: all 14 known to PubMed; PMCIDs and DOIs returned for
   31152241 (PMC7191673), 32703975 (PMC7378073, 10.1038/s41598-020-69102-y), 35411506 (PMC9246790,
   10.1007/s11095-022-03246-6), 38394344 (PMC10934815, 10.1021/acs.jcim.4c00049), each equal to the record's.
5. Europe PMC REST through `experiments/read_public_page.py` (one request a second at most; saved in
   `mech_P25/pages/`): `55233f22c60cbb11.txt` (11 PMIDs, lite) - Kazmi 2026 DMD 10.1016/j.dmd.2026.100358; Enlo-Scott
   2026 J Pharm Sci 10.1016/j.xphs.2026.104367; Van Herteryck 2026 TDM 10.1097/ftd.0000000000001449; Li 2026 (epub
   2025-09-12) Sci China Life Sci 10.1007/s11427-025-2971-5; Temme 2025 EJCP 10.1007/s00228-025-03918-3; Gijsen 2025
   (epub 2024-12-10) TDM 10.1097/ftd.0000000000001294; Dimitrijevic 2023 BBRC 10.1016/j.bbrc.2023.02.021; Fagerholm 2021
   Xenobiotica; Novak 2021 BDD 10.1002/bdd.2265; Ryu 2019 J Pharm Sci 10.1016/j.xphs.2019.08.004; Bowman and Benet 2019
   Pharm Res. All equal to the record's pairs. Europe PMC spells the first author "Van Herteryck" (record: "Van
   herteryck").
6. Europe PMC, DOI-only works (`689b5389e893a1fe.txt`): all nine DOIs resolve - Barre 1985 Clin Chem (PMID 3917383);
   Wang and Williams J Pharm Biomed Anal (PMID 23312388, PMC3545278; issue 2013, epub 2012-11-21); Longhi 2011 DMD
   (21071520); Noh DMD (33262223; issue 2021, epub 2020-12-01); Lombardo 2018 DMD (30115648); Zhang 2023 DMBL
   (37592774); Wang 2024 Nat Commun (39039053, PMC11263697); Neher 1992 Methods Enzymol (1528115); Freeman, Grinstein
   and Orlowski Physiol Rev (35981302; issue 2023, epub 2022-08-18). Dates from `4d100dedf8456c3f.txt` (core).
7. Europe PMC, works cited with no identifier (`f1d00d041c78e287.txt`): Kurz, Trunk and Weitz 1977
   Arzneimittelforschung, PMID 578456, no DOI (as the record says); Barry and Lynch 1991 J Membr Biol, PMID 1715403,
   10.1007/bf01870526; Dusterwald et al. 2018 eLife, PMID 30260315. All exist. Next: extract quotations and check them.
8. Quotation check (`mech_P25/quotes.py`, whitespace-normalised, then a lenient pass that drops markdown emphasis,
   case and real inline tags; no source text printed). 95 double-quoted strings in the record (190 marks, none
   skipped). Results in `mech_P25/quote_results.json`. Every quotation attributed to a source matches word for word,
   or differs only by sentence-initial case (Q041 l.125, Q068 l.231), dropped bold markers (Q003 l.25, row 9.154) or a
   markdown subscript (Q075 l.251, "K_i_"). The first lenient pass had a tag-stripping bug that swallowed text between
   a literal "<" and a later ">"; fixed and rerun. Q051 (l.161, item 36) and Q024 (l.87, item 36) first missed only
   because item 36 is a blockquote ("> " at line starts); `targeted.py` strips it and both match in item 36 (lines
   2691-2832). Row 9.154 (line 264): all 13 row quotations match on that row. Bib-note quotations match in the named
   entries (kazmi2026iqconsortium, hammarlundudenaes2008rateextent). Unmatched strings are the record's own labels
   ("Copy read", and the matched-by-accident single words "Compound", "candidate", "Sourced", "Held", "no").
9. Attribution of each Consensus-sourced quotation to the record holding it (`where2.py`): Barre, Kurz, Wang and
   Williams, Lombardo 2018, Longhi, Noh, Wang 2024, Novak, Enlo-Scott, Ryu 2019, Dimitrijevic each sit in the record
   with the cited DOI. Second rendering (Europe PMC abstracts, the pass's two searches plus `24c4d83a405810a4.txt`, core,
   10 PMIDs, fetched here): every abstract quotation is also in the Europe PMC rendering EXCEPT Q028 (l.97, Dimitrijevic
   2023, "Compared to RED or UF, UC resulted in ..."), which is in the Consensus rendering (consensus_01/07/10, abstract
   paragraph) and in no sentence of the Europe PMC abstract of PMID 36812744 (best sentence similarity 0.47; the
   Consensus abstract has 14 sentences, Europe PMC's 13). Q031 and Q036 hold "<" and ">" and match the Europe PMC text
   in the strict pass.
   Next: line, section, table and file references.
10. References. Row 9.154 (line 264): `[P 25]` lists two owed things, the method-comparison pass second (OK);
   conditions are "(1)", "2.", "3." and Q003 sits in (1), Q004 in 3. (OK); `[R 9]` is the grouping rule, "waiting on the
   owner" (OK). `[P 16]` is preregistration.md line 3446 (item 37l), the per-gene terms and per-tissue constants (OK).
   Item 36 (lines 2691-2832) holds Kazmi, Fagerholm, Wang, Ryu and a 27 October 2026 addition (OK). Row 9.100 excludes
   the Fagerholm 2022 preprint (`fagerholm2022human` in the bib, DOI 10.1101/2022.11.14.516429) (OK). Row 9.123 holds
   the not-a-brain-to-plasma-ratio finding (OK). Bib notes: kazmi2026iqconsortium (full text, 27 October 2026, "minor"),
   ryu2019orthogonalppb (ScienceDirect, 403, 27 October 2026), friden2010residualblood (PMID 19756019),
   hammarlundudenaes2008rateextent (2.96-fold, 26 October 2026 assay-comparability pass) (all OK). No record of that
   pass in docs/records/2026-10; row 9.100 (line 221) also names the pass.
11. Section 2 table column "Quantity (inventory section)": rows 1-3 match the inventory's 3.1-3.3; from row 4 on the
   numbers are this record's own section 3 numbers, not the inventory's (inventory: 3.4 therapeutic concentration and
   half-life, 3.5 clearance/fe/B:P, 3.6 affinities, 3.7 membrane constants, 3.8 pH, 3.9 evidence-model rates, 3.10
   expression; no 3.11 or 3.12). "(inventory 3.9)" at lines 69 and 299 is right. BLOCKING (wrong reference).
12. Section 7 "Held" column against docs/references.bib by PMID/DOI: four "no" rows are held - temme2025influence
   (40924145, commit 1651efea, 2 Dec), ryu2018impact (30362129, 1651efea), longhi2011transil (21071520, 8ad304c9, 27
   Oct), uchimura2010prediction (20549836, 9e52c5a8, 11 Oct). All other rows agree; Friden 2007 not held (OK).
   BLOCKING (section 9 sends the "no" rows to the bib step).
13. Loryan 2013 Table 6 (Europe PMC XML): caption phrase in Table 6 only; nine compounds, rat then mouse; pairs 46.6
   (1.8) and 777 (217) present; SD/mean recomputed 3.1-27.9% (rat), 5.9-22.2% (mouse): matches "3 to 28" and "6 to 22".
   Protocol sentence (l.158) present. SHA-256 at l.411 equals the saved file.
14. configs/kalvass2007_table2.csv: 136 rows (34 compounds x fu,plasma, fu,brain, two Kp,brain); plus-minus on 33 of 34
   plasma and 34 of 34 brain unbound fractions = 67 of 68; no code file references the table (git grep). Code cites
   BioNumbers 115761 (compartment_resting_ph.py), Dusterwald 2018 and "typical rest" (membrane_potential.py) under
   mechanistic_pathway_learning/graph/. Inventory: 71 stated spreads, 4 in tables the code reads, fact (b) "only one
   names its kind", 125 Lombardo, 123 label rows (all OK).
15. Section 8: saved Europe PMC search d014c1 covers 7 of the 13 closed DMD/JPS/BBRC papers; this check's reads show no
   PMCID and isOpenAccess N for the other 5 fetched (Wang 2014: no PMCID via the PubMed connector). Loryan 2013 and 2022
   are isOpenAccess Y (l.21 OK). The 8 December queue lists this pass as B7; "queue item 15" not found in a file.
   Next: write the report.
16. Report written (`method_comparison_half_widths_2026-12-12.mech.md`): 2 blocking (B1 section 2 inventory-section
   numbers; B2 four "Held: no" rows already in the bib), 11 non-blocking. Nothing else in the repository edited.
   DONE (12 December 2026).
