# Progress log: check of batch 7 (decision 9.99 pass)

Fable check, 27 November 2026, model claude-fable-5-2. Nothing in the repository or the batch files is edited.

- Step 0. Read batch7_report.md whole and batch7.csv header and counts (502 lines; verdicts 20 supports / 233 family /
  221 does not support / 14 not about / 14 unread). No earlier batch7_check log existed. Next: coverage against the
  table and the selection of lines.
- Step 1. Coverage. configs/admitted_receptor_g_alpha_coupling.csv holds 138 rows for the 13 receptors, expanding to
  502 (receptor, G alpha gene, family, role, PMID) items; batch7.csv holds exactly those 502 (none missing, extra or
  twice; no row with an empty PMID list). Script batch7_check_work/units.py. Selection: 235 lines with "does not
  support" (221) or "not about this receptor" (14), and every fifth of the other 267 in file order (53) = 288 lines,
  96 units over all 44 PMIDs (batch7_check_work/units.json). Next: abstracts for the 44 PMIDs through the PubMed
  connector.
- Step 2. PubMed connector, get_article_metadata, first 15 PMIDs (2553931, 2840317, 1847497, 1657928, 8381004,
  7946358, 8227332, 2560387, 2159473, 10364236, 10422787, 9556057, 9144337, 2462488, 3755106). Not saved to disk by
  the connector. Each is the paper its line describes (title, first author, journal, year, pages read from the
  record); 10422787 is Jones et al. 1999, "Molecular characterisation of cloned bradykinin B1 receptors from rat and
  human", Eur J Pharmacol 374(3):423-33, as the batch says. Every abstract-held quotation of units 1-43 on these
  PMIDs is in the PubMed abstract word for word ("both via G1" is PubMed's own text). Points to write up: (a) 2462488
  Chen 1989, CASR Gq/11 "does not support": the abstract also reports a toxin-insensitive "extracellular Ca2+-induced
  rise in cytosolic Ca2+" ("about 60% higher in pertussis toxin-treated than in control cells"), which the note's
  "nothing on Gq/11" leaves out; source of the calcium not stated; (b) 10364236 Gohla: the batch's abstract sentence
  is spaced "G alpha 13", "ET A" where PubMed has "Galpha13", "ETA" - to compare against gohla1999.txt; (c) the three
  full-text Liao 1993 quotations (units 18, 21, 28) were not saved by the pass - a route to the full text is needed.
  Next: the remaining 29 PMIDs.
- Step 3. PubMed connector, get_article_metadata, second 15 PMIDs (8458876, 12954603, 10391245, 10462554, 10557084,
  15923619, 16672224, 17595165, 2940597, 11976386, 8809227, 9720796, 9865521, 12860470, 7700253). Not saved to disk.
  Each is the paper its line describes. Every abstract-held quotation on these PMIDs (units 13, 17, 20, 33, 41,
  44-48, 53, 58-62, 64, 66-69, 80) is in the PubMed abstract word for word, as are the abstract sentences quoted on
  the full-text lines of Wang 2005 (units 49, 54) and Hurley 1998 (units 63, 65). Verdicts on these hold; limits to
  write up: Huang 2004 (the quoted sentence is background, the paper's own result is "independently of Galphai and
  Galphaq" - as the batch says); Day 2002 (5-HT2A or 5-HT2C not separated - as the batch says). Next: last 14 PMIDs,
  then the saved full texts.
- Step 4. PubMed connector, get_article_metadata, last 14 PMIDs (7700508, 8103800, 2828959, 2906610, 7902584, 7931552,
  11156592, 15772293, 18826963, 16885213, 14723707, 11459929, 11723224, 15718104). Not saved to disk. Each is the
  paper its line describes. Every abstract-held quotation on these PMIDs (units 70-75, 77-83, 85-87, 90-92, 94, 95)
  and the Moises abstract sentence (units 76, 84) is in the PubMed abstract word for word. Schoffelmeer 1988: the
  cyclase sentence is about mu and delta ("inhibited by activation of mu as well as of delta receptors"); for kappa
  the abstract has only "presynaptic inhibition of ... [3H]DA (striatum) release" - verdict holds. Kasai 2004 and
  Chen 2005: the quoted sentences are background ("has been thought", "have been reported") - verdicts hold. All 44
  PMIDs now confirmed as the papers cited. Next: full-text units against the saved pages.
- Step 5. Full-text units against the saved pages (batch7_check_work/pages.py, then grep by fragment). The saved
  Consensus texts render Greek letters as glyphs ("G 𝛂 q", "G␣ 13", "G a i") and split subscripts ("B 2", "IP 5",
  "Q209LG 𝛂 11"), so an exact string match fails and the batch's "G alpha q" strings are transliterations; each
  fragment was found by its words. Found: gohla1999.txt (units 16, 26; "partially PTX-sensitive calcium responses",
  "completely PTX-sensitive (Fig. 1B)"; cAMP occurs 4 times, all the carbachol/M2 control of Table I; G alpha s only
  in the Introduction's list of families and the remark on the G-to-A mutant); gao2006.txt (units 50, 55, 57 and the
  note fragments "but not Q209LG 𝛂 11", "F9 clones expressing 𝛃 2 AR/Rfz1 chimera were treated with antisense ODN");
  gao2007.txt (units 51, 52, 56 and the note fragments); wang2005.txt (units 49, 54; no "G protein", "heterotrimeric",
  "pertussis", "Gq"); hurley1998.txt (units 63, 65; no Gq, calcium, inositol, phospholipase, pertussis; "may be weak"
  and "2.1 + 0.5 pmol receptor mg" found); d9e0be5e4610f852.txt = PMC3298864 Monnier (units 88, 89; no pertussis,
  Gi, Gs, cAMP, adenylyl; Gq twice); 8e9162b91f69e7f6.txt = PMC55357 Borowsky (units 93, 96 and the three note
  fragments; no Gq, calcium, inositol, phospholipase). Next: Liao 1993 full text, which the pass did not save.
- Step 6. Liao & Homcy 1993 (PMID 8227332) full text read again through the Consensus connector get_full_text, DOI
  10.1172/JCI116818, chars 0-25,501 of 25,501 (OCR of the scan); the sentences used are saved in
  batch7_check_pages/liao1993_consensus_excerpts.txt. Units 18, 21, 28 and the note fragments of units 21 and 30
  found (OCR renders "Gai2", "GaB3", "Gall"). The Discussion states the receptor is "of only one pharmacologic
  subtype, B2", so the sentences are about B2. No Gs coupling experiment in the text. Next: line-to-gene check for
  the gene-level verdicts, then GtoPdb JSON for the report's broken-reference claims.
- Step 7. Line-to-gene check of the gene-level and family-level verdicts in the sample (script inline; batch7.csv
  read only). Line 74 (GNAI3, Liao, EC antiserum) and line 93 (GNAO1, Ewald, purified alpha o) hold as "supports".
  Line 35 (GNA11, Wilk-Blaszczak 1994, "supports") does not hold under the batch's own rule: the antibodies are to
  "the homologous Gq and G11 proteins" jointly, the note itself says "the two are not separated from each other", the
  sentence restates an earlier result ("this suggested"), and the batch gives the same kind of antiserum in Liao 1993
  "supports the family but not the gene" on lines 34 and 98. Correction C1: "supports the family but not the gene"
  (Gq/G11 jointly). No row changes between supported and failing. Unsampled lines with the same joint q/11 evidence
  marked "supports": 32, 96 (Gutowski), 99 (Wilk-Blaszczak), 39, 103 (Gohla, double-deficient cells) - not checked,
  named for the session. The batch's species column already says "B2 subtype not named in the abstract" for the five
  abstract-only bradykinin papers. Channel-only OPRK1 support (lines 384, 390, 407, 424, 430) is outside the
  effectors the verdict rule lists for Gi/o; the batch flags it. Next: GtoPdb JSON.
- Step 8. GtoPdb JSON in batch7_pages (13 files, sha256sum -c gtopdb_sha256.txt: all OK) re-read for the report's
  claims. Confirmed: target 42 holds one mechanism "Gs family, Gi/Go family, Gq/G11 family" with eight refs, of which
  referenceId 1572 = PMID 10422787; target 318 secondary "Gi/Go family, G12/G13 family" refs 8863832, 7494457,
  9572309, 7875310, 10646507, 15070904; target 229 primary transducers empty with the four table PMIDs, secondary
  Gi/Go+Gq/G11 with the two Gao papers, comment reference 25108; target 11 both mechanisms cite 12860470 only;
  target 10 Gq/G11 cites 12558985 only; target 269 Gi/Go cites 14518564, 1964390, 2174431; target 336 secondary
  "Gs family, Gi/Go family" cites 15772293 and 11751915; target 239 primary "Gi/Go family, G12/G13 family" cites
  both table PMIDs; target 25 Gs cites 1322406 and 36101495; target 8 Gi/Go cites 8809227 only; target 327 Gs cites
  11156592 and 10578132. One qualification (R1): target 364's secondary Gq/G11 mechanism has an empty refs list, but
  its comment cites "<Reference id=19583/><Reference id=19584/>", and the primary comment "<Reference id=6993/>"
  for "coupling to a promiscuous G&alpha;q"; the report's and the note's "NO reference" (unit 93, lines 486, 489, 492,
  498) leaves those three ids out, and the report's Owed list does not carry them. Row recount from batch7.csv: 138
  rows, 105 with a supporting line, 29 all failing (BDKRB2 Gs 2, CYSLTR1 Gi/o 8, FZD1 GNA11 1, HTR5A Gq/11 4, HTR6
  Gq/11 4, OPRK1 G12/13 2, PROKR2 Gi/o 8), 4 TAAR1 Gq/11 with two failing and one unread - as the report says.
  Next: write the table of lines and batch7_check.md.
- Step 9. Wrote batch7_check_work/table.md (96 units, 288 lines: 283 confirmed, 5 corrected - line 35 verdict (C1)
  and lines 486, 489, 492, 498 note (R1) - 0 not found) and batch7_check.md (sections 1-7). The PubMed connector's
  answers end with a notice addressed to the tool's user about attribution; reported in batch7_check.md and not
  treated as an instruction. Finished. `git status --short` in the repository checked next.
- Step 10. Fixed the limit labels in the table (L7 belongs to units 31, 43, 44, 47, 86); table and section 6 regenerated. Done.
