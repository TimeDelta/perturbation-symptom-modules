# Progress log: pass N62, Jiang, Wang and Sternweis 2013 read in full (sheet No. 62, decision 9.97)

Pass on Fable 5.2 (system prompt names `claude-fable-5-2`), 12 December 2026. Record beside this log:
`adcy7_jiang2013_reading_2026-12-12.md`. Pass folder (outside git):
`scratchpad/fable_queue_1212/N62_pages/`.

- Step 1. Model checked: Fable 5.2. Proceeding.
- Step 2. Read row 9.97 of `docs/open_decisions.md` in full (awk on the row, this worktree). Standard held for ADCY7:
  an edge only where sourced, transfected cells alone not counting (7 December); No. 62 ruled option (c), no edge
  until Jiang et al. 2013 is read in full; No. 63: a cell-free test with purified named protein counts; no gene by
  analogy (No. 61, general).
- Step 3. Read the filed answer to No. 62 (`answers_cyclase_sheet_2_58_to_65_2026-12-08.md`, lines 619 to 686) and the
  ADCY7 passages of `cyclase_gnb5_and_ac3478_2026-12-08.md` (table rows near line 264, bullets near 318 to 350, the
  options near 415 to 436). What the pass must settle: how the abstract's "regulation of cAMP by Gβγ" was established
  in the macrophages (scavenger, added subunit, or a Gi-coupled ligand as proxy) and whether a subunit is named.
- Step 4. Read the licence note `scratchpad/fable_queue_1212/N62_licence.md` (Opus, today): no open licence, ASPET
  copyright; short attributed quotations only, no table or figure reproduced.
- Step 5. The brief's path `/home/user/perturbation-symptom-modules/data/raw/supplied_papers/pmid23229509_jiang2013.pdf`
  does not exist on this disk (as the licence note also found). The same file is at
  `scratchpad/supplied_papers_1208/pmid23229509_jiang2013.pdf` and in the `fable-queue-1208` and `record-answers-1208`
  worktrees, all SHA-256 57e01b78271057331f90c1a9b2b73bafba740fbe563cf28b2575fa04fad8e7e2, the manifest's hash.
  Next: extract the text layer into the pass folder and read all seven pages.
- Step 6. Extracted the text layer of the supplied copy with pdftotext into the pass folder:
  `N62_pages/jiang2013_raw.txt` (SHA-256 2cf386ef...b45013) and `N62_pages/jiang2013_layout.txt` (SHA-256
  842c37a2...ed291). Read all seven pages (587 to 593), reference list included. The text layer renders Greek as
  Latin letters ("Gbg" for Gβγ, "Ga13" for Gα13); quotations in the record restore the Greek and say so.
  What it showed: (i) cells are primary mouse BMDMs, wild type or with AC7 deleted in the myeloid lineage, AC7 (human
  cDNA) or AC2 (rat cDNA) put back by retroviral infection; cAMP read in live cells by the CAMYEL BRET sensor.
  (ii) Gβγ is NOT manipulated: no scavenger, no added or expressed G beta or G gamma subunit. The Gi-coupled ligand
  C5a after isoproterenol is the proxy: p. 589, "This response is sensitive to pertussis toxin treatment and is
  presumably mediated by Gβγ on activation of the Gi pathway." (iii) No G beta or G gamma gene or isoform is named
  anywhere in the paper; the only subunits named by type are Gα13, Gα12 (mouse strain), Gs, Gi. (iv) The Grk2 PH
  domain scavenger appears only in the introduction, as the 2008 paper's transfected-cell result that G13's effect on
  AC7 is not Gβγ. (v) The discussion itself flags the comparison: "the study of AC7 in living cells versus the
  analysis of AC2 in vitro" (p. 592). (vi) Supplemental Figs. 1 to 5 are cited and are not in the supplied copy.
  Next: write record sections 1 to 3; then a short search for any newer source naming a dimer on AC7.
- Step 7. PubMed connector, two searches (AC7 with Gβγ in title or abstract, 13 records; AC7 with purified, cryo-EM
  or structure, 4 records), about 15:31 UTC; the eight abstracts not already in the filed records read through the
  connector. Saved: `N62_pages/pubmed_searches_2026-12-12.md`. What it showed: nothing names a G beta or G gamma gene
  acting on AC7; no purified or membrane Gβγ test of AC7; two native-cell abstracts say a cAMP effect involving AC7
  did not need Gβγ (Fan et al. 2009; Ostrom et al. 2003, the latter not specific to AC7).
- Step 8. Europe PMC `fullTextXML` for PMC3583495 requested once with `experiments/read_public_page.py` at
  15:32:35 UTC: HTTP 500, transient, nothing saved. To be repeated once after a wait; the owner's copy already gives
  the full text, so this is only for a second rendering of the quotations (an Opus check).
  Next: write the record.
- Step 9. Record written, sections Summary and 1 to 9 (`adcy7_jiang2013_reading_2026-12-12.md`).
- Step 10. Quotation check by script (`N62_pages/check_quotes2.py`): each of the 23 quotations from the paper compared
  with the PDF's text page by page (Greek folded to the text layer's Latin letters, line-end hyphens joined). All 23
  found. Four corrections made to the record from it: "When C5a was used ..." is on p. 589 alone (was "pp. 588-589");
  the PFAHL quotation is on p. 591 alone (was "pp. 591-592"); "reported to be regulated by Gβγ in vitro" is cut at
  the page break, the citation "(Diel et al., 2006)" falling on p. 588, so the quotation now stops before it; the
  reference list has 26 entries (the first draft said 38, wrong). Also reworded the description of Chen et al. 1997
  to what its title says, the first wording having said more than was read.
- Step 11. Europe PMC `fullTextXML` for PMC3583495 requested again at 15:35:45 UTC, three minutes after the first:
  HTTP 500 again. Transient, not a refusal; still owed if a second rendering is wanted for the Opus quotation check.
  No other route was tried for it (no mirror, no cache).
- Step 12. Finished, 12 December 2026, about 15:37 UTC. Status: done. Finding: Gβγ is inferred from the Gi-coupled
  ligand C5a ("presumably mediated by Gβγ", p. 589), not manipulated; no G beta or G gamma gene named; primary mouse
  macrophages with AC7 knocked out and put back by retrovirus. Proposal: no G beta gamma edge into ADCY7. Owed by
  others: Opus, the quotation check against a second rendering and licences of the six abstracts if any is kept; the
  session, the bib entry or note update for Jiang et al. 2013 and the two met items in row 9.97's status cell; the
  owner, the three questions of the record's section 7. Nothing edited outside this record, this log and the pass
  folder; no commit.
