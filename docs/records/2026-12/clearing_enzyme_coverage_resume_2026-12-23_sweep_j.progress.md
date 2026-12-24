# Sweep pass J: progress log (butorphanol, droperidol)

Started 24 December 2026 UTC. Model named by the system prompt: Fable 5.2 (claude-fable-5-2). Research may proceed.
Scope: butorphanol, then droperidol, of the wide digest
(data/raw/public_pages/fable_2026-12-23_p5resume/epmc_wide_digest.txt). Files: this log, _sweep_j.md, _rows_j.csv,
pages_index_j.tsv. No commit, no push.

## Log
- J-step 0. Digest SHA-256 checked: 8bede966...7207 matches. Sections: butorphanol lines 1490 (A, saved
  db1448273daed664.txt, 11 hits) and 1510 (B, saved 709e175099205a5f.txt, 2 hits); droperidol 1672 (A,
  4b8da5bf2b81a279.txt) and 1676 (B, c543ffcb8cc4c19d.txt). Read: sweep G record (form), rows_b.csv header, the tools.
  Requests go through a wrapper kept outside the repository (/tmp/jfetch.py) that imports the shared fetch.py and
  points its index at pages_index_j.tsv, so no shared file is written.
- J-step 1, butorphanol, digest. Part A (11 hits): nothing naming an enzyme that clears it. Rat Leydig-cell steroid
  enzymes it inhibits (PMID 38258745), lactate dehydrogenase as an assay readout (five papers), a mouse lethality
  interaction with tranylcypromine (PMID 1855717): none is about its clearance. Part B (2 hits): ONE PROMISING HIT,
  PMID 24832963, Kurogi et al. 2014, Eur J Pharm Sci, DOI 10.1016/j.ejps.2014.05.003, PMC4459640: the abstract
  sentence in the digest names SULT2A1 as the major responsible sulfotransferase for the sulfation of butorphanol
  (and levorphanol), from eleven recombinant human SULTs. Next: its abstract in full from the saved copy, then
  follow-up searches for a P450/UGT attribution and a second source.
- J-step 2, butorphanol, follow-up searches (Europe PMC REST, all 200): (i) title + P450/UGT/microsomes terms, saved
  6b1e3d2a9ca52d0f.txt, 0 hits; (ii) abstract + hydroxybutorphanol/norbutorphanol + enzyme terms, 324c3bc6de471082.txt,
  0 hits; (iii) abstract + CYP3A4/CYP2D6/CYP3A/UGT2B7/cytochrome P450/human liver microsomes, 96762c85fd2aa638.txt,
  0 hits; (iv) abstract + SULT2A1/sulfotransferase/sulfation/glucuronide, 0f04748e58825b5a.txt, 5 hits: Kurogi 2014
  again (the only paper naming an enzyme), PMID 8735680 (Shyu 1996, renal impairment; urinary metabolites are
  hydroxybutorphanol, norbutorphanol and their glucuronides, no enzyme named), and three veterinary/analytical papers.
  So NO paper in Europe PMC's abstracts names a P450 or a UGT for butorphanol; the only enzyme named is SULT2A1,
  in vitro. Next: Kurogi's full text (PMC4459640) for what was shown for butorphanol, and its retraction status.
- J-step 3. Europe PMC fullTextXML for PMC4459640 answered HTTP 500 four times (04:01 to 04:04 UTC, waits of 20, 40
  and 60 s between; pages_index_j.tsv). Not a refusal; retried on the same address only, no cache or mirror. The
  same service answered 500 for another pass's PMC11022891, so this looks like how it answers for an article outside
  its open-access subset (an author manuscript), not a passing fault. Owed: the full text by a permitted route (the
  PubMed connector's full-text tool, tried next).
- J-step 4, butorphanol, Kurogi et al. 2014 full text read through the PubMed connector's full-text tool (PMC4459640,
  a permitted route under CLAUDE.md; Europe PMC's own fullTextXML answered 500 four times). What it shows FOR
  BUTORPHANOL, in its own words: "SULT2A1 is primarily responsible for the sulfation of butorphanol"; the conclusion
  names "the major responsible SULTs being ... SULT2A1 for butorphanol and levorphanol". The evidence: of eleven
  purified recombinant human SULTs, only SULT2A1 (0.76 nmol/min/mg) and weakly SULT1E1 (0.03) sulfated butorphanol at
  50 uM; the other nine, SULT1A1/1A2/1A3/1C4 included, gave "ND" (Table 2). Km 38.95 uM, Vmax 1.04, Vmax/Km 0.027
  (Table 3) - the authors note butorphanol has the highest affinity of the eleven opioids tested for its relevant SULT.
  Butorphanol-sulfating activity was found in human liver cytosol (1.3 pmol/min/mg) and NOT detected in lung, kidney
  or small intestine (Table 1); HepG2 cells released the sulfated derivative from 1 uM up. Species: human enzymes,
  human organ fractions, human cell line. NO FRACTION of butorphanol's in vivo clearance is given: the paper says only
  that "sulfation may play a significant role in the metabolism of the tested opioid drugs in vivo" and compares SULT
  Km values with published UGT2B7 Km values; it names no UGT or CYP for butorphanol itself (its introduction's CYP and
  UGT statements are about opioids as a class, which would be analogy and is not used).
- J-step 5. Retraction/correction check for PMID 24832963: the Europe PMC core record for the paper (digest part B
  and search 0f04748e58825b5a.txt) carries pubTypes 'research-article', 'Journal Article', 'Research Support, N.I.H.,
  Extramural' and no retraction type; the PubMed connector served the full text as a current article. Peer reviewed
  (Eur J Pharm Sci, a journal article). Not retracted as far as both records show.
- J-step 6. **MODEL FALLBACK.** Immediately after J-step 5 was logged, a system notice changed the model from Fable 5.2
  to **Opus 5** (`claude-opus-5`). CLAUDE.md, "Models": a research step whose model falls back from Fable is stopped
  and reported, not finished on the fallback model. So the pass stops here. **Droperidol was not read at all.** The
  butorphanol/SULT2A1 row was **not written**: deciding its role, its sources count and whether a conjugation route of
  unstated in vivo share gives a candidate edge is research, which may not be done on the fallback model. Everything
  the pass read is in J-steps 1 to 5 above and in the record; the rows file carries the shared header and no rows.
  No shared or sibling file was edited; nothing was committed or pushed.
