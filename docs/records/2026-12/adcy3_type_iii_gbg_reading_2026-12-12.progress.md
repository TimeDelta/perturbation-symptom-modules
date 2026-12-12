# Progress log: pass N59 (sheet No. 59, ADCY3, row 9.97), 12 December 2026

Model check: the system prompt names Fable 5.2 (claude-fable-5-2). Pass proceeds.

- 12 Dec 2026, step 0. Pass folder created/checked: scratchpad `fable_queue_1212/N59_pages/`. Two paths in the brief do
  not exist: (a) `data/raw/supplied_papers/pmid8725398_sunahara1996.pdf` in the main checkout (no `supplied_papers`
  directory there); the same file name exists in worktrees `fable-queue-1208` and `record-answers-1208` under
  `data/raw/supplied_papers/` and in scratchpad `supplied_papers_1208/` (hashes compared in step 1). (b)
  `fable_queue_1212/N62_licence.md` does not exist yet; only `N62_licence.progress.md` (the Opus licence pass is still
  running or has not written its record). Next: read row 9.97.
- Step 1. Read row 9.97 in full (awk on the row, 18,678 characters), the cyclase record's AC3 passages (its 2.1 to 2.3)
  and the filed answer to No. 59 (lines 297 to 426). Showed: No. 59 is ruled option (b): the two ADCY3 rows (GNB1,
  GNG2 `inhibits`, on Diel et al. 2006) are held until Sunahara 1996 Table 2 and then Tang and Gilman 1991 are read; if
  neither gives the conditions, option (c). Unknown as of 8 Dec: stimulus, preparation, beta gamma used in the 1991 test
  of type III. The three copies of the Sunahara PDF are byte-identical (SHA-256 a11ceaf5...3368b4c); I read the one at
  `.claude/worktrees/fable-queue-1208/data/raw/supplied_papers/pmid8725398_sunahara1996.pdf`. Next: render p. 468.
- Step 2. Sunahara, Dessauer and Gilman 1996 (PMID 8725398), owner's PDF, rendered at 200 dpi with pdftoppm to
  `N59_pages/sunahara1996_pdfp{7,8,9,10,11,13,14,15}-NN.png` (PDF page = printed page minus 460; SHA-256 of each PNG in
  `N59_pages/sunahara_png_sha256.txt`; OCR text of pp. 7 to 10 beside them, used only to find passages). Read from the
  images: p. 468 (Table 2 and text), p. 469 to 470 ("Regulation by beta gamma"), p. 471, p. 473, p. 474 (Figure 3),
  p. 475. OCR text of all 20 pages searched for type III / ACIII / "111" / Tang.
  Showed: **Table 2 has no entry for type III under G beta gamma, in either direction.** G beta gamma rows: "Inhibition |
  ACI; not ACV, VI" and "Stimulation | ACII, IV; not ACV, VI | Dependent on Gs alpha". Type III appears in Table 2 only
  under Gs alpha ("Synergism with Ca2+-CaM (ACI, III, VIII)") and Ca2+-CaM ("ACI, III, VIII"; "ACIII requires Gs alpha
  or forskolin"). The beta gamma section (pp. 469-470) names types I, II and IV only; ref. 53 (Tang and Gilman 1991) is
  cited once, for the conditional stimulation of II and IV. No cells, no beta gamma preparation, no stimulus of any
  type III test is given anywhere in the paper. p. 475: "The type I (and perhaps VIII) enzyme is best inhibited by
  G beta gamma". Figure 3 (p. 474) draws one panel for "ACI, ACIII, ACVIII" with a minus arrow from the beta gamma of an
  alpha-i/o-coupled receptor into the box: a group drawing, no per-type statement in the text.
  Side finding: row 9.97 cites "(Sunahara 1996, p. 469)" after "its inhibition of AC1, AC3 and AC8 ... driven by
  Gi/o-derived G beta gamma"; p. 469 supports that for type I only.
  Next: write record sections 0 and 1; then step (2), the full-text search.
- Step 3. Record sections 0 and 1 written (Sunahara 1996 findings 1 to 5, every quotation from the page images).
  Next: step (2), full-text search: Europe PMC full-text search; PMC1993906 (Birnbaumer 2007); PMC2790773 (Sadana and
  Dessauer 2009); PubMed connector; Consensus.
- Step 4. Europe PMC REST search (www.ebi.ac.uk, documented API, paced over 1 s; read with read_public_page.py), three
  queries, 15:22 UTC: (i) the 8 December query plus "no effect": 2 hits (`0ee1a7eef6192717.txt`; first copy
  `6f29c57a2c2dca80.txt`); (ii) CITES:1962211_MED with type III / ACIII / AC3 and unaffected-type words, IN_EPMC:y:
  36 hits (`ef42b6adcbde7c7c.txt`); (iii) "Tang and Gilman" with type III / ACIII / AC3 and beta gamma: 13 hits
  (`438dea88b9e0f6a7.txt`). Candidates include Birnbaumer 2007 (PMC1993906), Sadana and Dessauer 2009 (PMC2790773),
  Halls and Cooper 2011 (PMC3003456), Smrcka 2008 (PMC2688713), Wittpoth 1999 (PMC22246), Baker 1999 (PMC6782385),
  Boran 2011 (PMC3115457), Ostrom 2022 (PMC8759965), Dessauer 2017 (PMC5394921), Sossin and Abrams 2009 (PMC2855279).
  Next: fetch each candidate's full text (Europe PMC fullTextXML; PubMed connector where not served) and read the
  sentences that cite Tang and Gilman 1991 or speak of type III and beta gamma.
- Step 5 (task 3, routes to Tang and Gilman 1991, checked once, 15:25 UTC). PubMed connector: abstract read and saved
  (`N59_pages/tang_gilman_1991_pubmed_abstract.txt`); no PMC id (pubmed_pmc link empty). Consensus get_full_text for the
  DOI: "blocked: not open access, retracted, or no open-access copy held". OpenAlex: `oa_status` closed, no repository
  copy (`93842b8cc3301476.txt`). doi.org redirects to www.science.org, disallowed by its robots file (refusal,
  respected). Unpaywall answered 422 (it requires an e-mail parameter, which is not sent). All still closed.
- Step 6. PubMed connector full text for PMC1993906 (Birnbaumer 2007): "PMC sent no full text". Europe PMC fullTextXML
  for it: HTTP 500 (transient by the rule; retried in the background loop). pmc.ncbi.nlm.nih.gov page: human check
  (refusal). NCBI BioC service: 429 (to retry). Consensus search (type III, beta gamma, Sf9, Gs alpha, calmodulin): 19
  papers, none a new test of type III with beta gamma; leads for descriptions of the 1991 methods: Taussig et al. 1994
  (ref. 19 "described previously"), Halls and Cooper 2011, Dessauer 2017, Zimmermann and Taussig 1996.
  PubMed search ((type III AC terms) AND beta gamma): 7 records (11549699, 9751186, 21596131, 21209212, 11604549,
  16275644, 12711600); the four not already in the records opened by abstract: none tests purified beta gamma on AC3.
  Next: read the background full-text fetch results.
- Step 7. The background fetch loop was stopped (it had only reached PMC1993906: fullTextXML 500). PubMed connector
  full text asked for PMC2790773 (Sadana and Dessauer 2009), PMC3003456 (Halls and Cooper 2011), PMC2688713 (Smrcka
  2008), PMC22246 (Wittpoth 1999), PMC6782385 (Baker 1999), PMC2855279 (Sossin and Abrams 2009), PMC8759965 (Ostrom
  2022): "PMC sent no full text" for all seven. PMC3115457 (Boran, Chen and Iyengar 2011) was served in full: it says
  only "Gβγ activates AC2, AC4, and AC7 [6-12] in the presence of Gαs or forskolin but inhibits AC1, AC3 and AC8
  [12-15]"; no description of the 1991 test. Europe PMC fullTextXML works for open-access articles (PMC10933263 read,
  `bca6bbbe0179503e.txt`, about 20 s a request). Two more Consensus searches (saved
  `consensus_search_2_no_effect_type_III.txt`, `consensus_search_3_type_III_sf9.txt`): 30 and 29 papers; the only
  excerpt joining AC3, beta gamma and Tang and Gilman is Khanppnavar 2024's list (already in the cyclase record).
  Next: local copies of Taussig 1994 / Dessauer 2017 if on disk; open-access full texts via Europe PMC; retry BioC.
- Step 8. No local copies of Taussig 1994 or Dessauer 2017 on this disk (find). The 8 December saved excerpts of Diel
  2006 hold no description of the 1991 test. NCBI BioC service (www.ncbi.nlm.nih.gov/research/bionlp, robots allowed,
  429 retried): PMC1993906 (Birnbaumer 2007) "No result can be found" (not in the subset it serves,
  `478f38e0765ee9c4.html`); **PMC2790773 (Sadana and Dessauer 2009) read in full** (`cb576e8058d6d587.txt`, 92
  passages): its Table 1 lists AC3 with Gβγ under inhibitory G protein regulators; no sentence describes a test of
  AC3 with beta gamma or cites Tang and Gilman for AC3. **PMC2688713 (Smrcka 2008) read** (`498f761ebe82ee59.txt`, 112
  passages): no sentence joining type III / AC3 and beta gamma. PMC3003456 (Halls and Cooper 2011), PMC22246 (Wittpoth
  1999), PMC6782385 (Baker 1999): not served by BioC. Publisher pages via doi.org: cshperspectives redirects to http
  (not read by the reader), jneurosci.org 403, pnas.org 403 (refusals, respected).
- Step 9. BioC for PMC8759965, PMC5820540, PMC6399577, PMC2855279, PMC49574, PMC2516994, PMC1783842: not served.
  PMC11021717 (Maghsoudi 2024, open access) read (`a30f0689f053e10f.txt`): no sentence joining type III / AC3 and beta
  gamma. Europe PMC search used as an index on the two unread candidates (15:35 to 15:36 UTC): Birnbaumer 2007's full
  text matches "Tang and Gilman" AND "type III" (`0b64a319f0d52dc5.txt`, `d11863f4d6f41ed9.txt`); Halls and Cooper
  2011's matches "Tang and Gilman", "AC3", "Gβγ" and "Diel" (`56f8371fc212e94e.txt`). Neither text could be read
  (PubMed connector: no full text; BioC: no result; Europe PMC fullTextXML 500 for PMC1993906; publisher 403).
  The Opus licence record now exists (`fable_queue_1212/N62_licence.md`, 15:29): Sunahara 1996 "All rights reserved";
  quotation only. Search closed here as not finished: no later description of the 1991 test was found in anything
  readable. Next: write record sections 2 to 8.
- Step 10. Record sections 2 to 9 written; three corrections made by anchored replacement (the Europe PMC 500 count
  for PMC1993906 is three requests, not one; the three bibliography entries already exist: `sunahara1996complexity`,
  `sadana2009physiological`, `tang1991type`). Checked from the OCR text that ref. 53 is cited on p. 469 only, in
  "(31, 51–54)" and "(53, 56)". Pass finished, status done (the search of task 2 is bounded, with two unread
  candidates named). Nothing committed; nothing edited outside this record, this log and the pass folder.
  Owed by others: licence verification of the works marked not verified in section 6 (Opus); a second reader's check
  of the Sunahara quotations against the page images (Opus); a later retry of Europe PMC fullTextXML for PMC1993906.
