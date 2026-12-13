# Progress log: fix after verification round 1 (recheck), golgi calcium pair record, 8 December 2026

Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Research may proceed.

- Step 0. Copied the record, its bibliography drafts and its pages folder as they stand to scratch
  `fable_queue_1208/P6_round2_prefix/` before any edit. Next: read the record, the recheck report and the brief.
- Step 1. Read the record (661 lines), the recheck report (R1 blocking, m1 to m8 minor), the brief's box and
  `questions1207/owner_answers_1208.md` D3 (scratch). R1 re-checked: `git fetch origin`; origin/main is
  `5a6cd9966d91f3fb202720da7bab503c4a5a81ef` (committed 2026-12-08T04:07:33Z); `docs/open_decisions.md` there holds
  neither "I meant have one node" nor "idk what to do about the golgi" (0 matches each) and row 9.151 reads "The
  record's other step (3) items are not ruled: the five calcium-store reactions MAR20212 to MAR20216 ...". The owner's
  8 December words are in scratch D3 only; "one merged reaction node per shared step" is that file's "Recorded as".
  The 7 December words ("D29 why not keep both and mix them into a single reaction in the graph? idk what to do about
  the golgi pair") are in the brief only, as the brief quotes them. R1 holds. m6 re-checked against the first pass's
  log: step 2 "HTTP 500 both, 02:37 UTC"; step 4 "HTTP 500 twice", no time; "02:39" first appears in the fix log.
  m6 holds. Next: re-read sources for m1 (PubMed 19288187), m3/m4/m5 (Brunello XML in scratch; Consensus), m7 (Wong
  2013 through Consensus), m2 (one more request for PMC1170857), m8 (full journal titles).
- Step 2. m3/m5: the recheck's first-hand copy of Brunello 2009, scratch `P6_recheck_pages/eaa5ed463fe02fbf.txt`
  (address https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4516491/fullTextXML, requested 2026-12-08T06:55:19Z,
  HTTP 200, 109,710 bytes). SHA-256 recomputed: eaa5ed46...e775, matches. In it: "For those experiments, we used
  primarily HeLa cells"; "reduce the ER Ca2+ content in different model cells, including fibroblasts from FAD patients
  and rat primary neurons"; "PS1-A246E was effective in HeLa cells and wt MEFs but not in SH-SY5Y cells and primary
  rat neurons (this work and [18])" (said of store depletion, m5); "Golgi" occurs twice; reference 18 = PMID 16620965;
  permissions hold only "© 2009 The Authors Journal compilation © 2009 Foundation for Cellular and Molecular
  Medicine/Blackwell Publishing Ltd", no licence element. m3 and m5 hold.
- Step 3. PubMed connector, article metadata for PMIDs 19288187, 20439740, 9736609, 15590060, 19793975, 23918284,
  11369517, 30822648, 25511127, 23796968, 16620965, 19382908 (not saved; connector result). m1: Pavlikova 2009's
  abstract reads "The Golgi apparatus, which is a part of secretory pathways (SP), represents the Ca(2+) store and
  regulates secretion of proteins for growth/reorganization of neuronal circuit by secretory Ca(2+)ATPases (SPCA1)"
  and "IRI-induced depression of SPCA activity and lipo- and protein oxidation in rat hippocampal membranes". So it
  does place SPCA1 at the Golgi (as background), names no SERCA. m1 holds. m8: PubMed's full journal titles read for
  all eleven drafted entries (Proceedings of the National Academy of Sciences of the United States of America; The
  EMBO journal; Biochimica et biophysica acta; The Journal of neuroscience : the official journal of the Society for
  Neuroscience; Journal of molecular cell biology; Cellular signalling; Cell calcium (x2); The Biochemical journal;
  Neuro-Signals; Journal of cellular and molecular medicine). Next: compare with Europe PMC's saved records; one more
  reader request for PMC1170857 fullTextXML; Consensus for Brunello's reference list and Wong's HL1 wording.
- Step 4. Europe PMC's saved records (pages folder) compared with PubMed for the journal titles: the two agree on
  the full title of all eleven (journalInfo.journal.title). isOpenAccess in the saved records: "Y" for PMC4516491
  (Brunello) only; "N" for PMC1170857, PMC2889052, PMC6666140 and the rest. m8 holds; full titles to be written in
  the drafts in title case, as the entries of commit 8ad304c have them.
- Step 5. m2, reader requests for https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1170857/fullTextXML:
  2026-12-08T07:13:33Z timed out (transient); 07:15:38Z HTTP 500 (287 bytes, text/html; transient; the seventh 500
  for this address). Control, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4516491/fullTextXML at 07:14:39Z:
  HTTP 200, 109,710 bytes, SHA-256 eaa5ed463fe02fbf9da39c103dc21c1c7619d88f4c610a6248c1d3750ecee775, the same bytes
  as the recheck's copy; saved scratch `fable_queue_1208/P6_fix2_pages/eaa5ed463fe02fbf.txt`. So the service
  answered for the open-access article between two failures for PMC1170857. m2 holds as an observation; the
  service's documentation not yet read.
- Step 6. m4/m5: Brunello 2009 re-read through Consensus's full-text tool by DOI (two parts, 0-39,480 and
  39,480-55,856 of 55,856 characters; not saved). The reference list as rendered begins with a fragment ("- cium
  homeostasis and sensitizes PC12 cells ... Neuroreport. 1996; 8: 379-83.", the tail of reference 6) and then 7 to
  46; references 1 to 5 are absent; reference 12 is split by a stray "- ". Reference 18 is Zatti et al. 2006. The
  m5 sentence is in the Discussion, said of "ER Ca2+ depletion" by PS1 mutants. m4 and m5 hold.
  Next: Wong 2013 through Consensus for m7; Europe PMC's documentation of fullTextXML if a permitted route answers.
- Step 7. m2: Europe PMC's documentation page https://europepmc.org/RestfulWebService requested with the reader at
  2026-12-08T07:16:52Z: "the site's robots file disallows this address for automated readers". A refusal, respected;
  so whether fullTextXML serves only the open-access subset stays an inference from the pattern, not the service's
  statement.
- Step 8. m7: Wong 2013 re-read through Consensus's full-text tool by DOI (two parts, 0-39,483 and 39,483-48,119 of
  48,119 characters; not saved). Main text on HL1: "a stable cardiac cell line, HL1 (Figure 8A), which shows high
  levels of RyRs, type 2 expression (George et al., 2003)"; "in a cardiomyocyte cell line"; "HL1 cells were grown in
  Claycomb medium (...) containing 10% FBS, norepinephrine"; "A. Carpi (University of Padua, Italy) for HL1 cells".
  No species, no chamber. "Supplementary material is available at Journal of Molecular Cell Biology online"; not
  read. m7 holds: the claim is true of the main text only. Next: apply the edits to the record and the drafts.
- Step 9. Record edited in place by uniquely-anchored replacement (scratch `fable_queue_1208/P6_fix2_work/apply1.py`,
  every anchor matched exactly once): head note for the second round; R1 at the head (owner's words quoted, where
  they stand, 9.151 on main at 5a6cd996, "merged" marked as the session's reading), in section 6 (i), section 7 and
  section 12; m6 and m2 in section 2 (Pinton row and the paragraph under the table), section 9 (transient answers;
  the robots refusal of the documentation page added to the refusals) and Q4; m3 and m4 in section 2 (Brunello row),
  4.8 (a), section 8 (licence row) and section 11 (table row and the M12 paragraph); m5 in 4.8 (a); m7 in 4.2; m1 in
  4.7; a subsection "Corrections after the check (8 December 2026): second round, after the recheck" at the end of
  section 13, with the still-open list rewritten.
- Step 10. Drafts edited (`apply2.py`): m8, the eight abbreviated journal fields written in full in the form
  docs/references.bib on origin/main uses (Proceedings of the National Academy of Sciences of the United States of
  America; The EMBO Journal; Biochimica et Biophysica Acta; The Journal of Neuroscience; Journal of Molecular Cell
  Biology; Cellular Signalling; The Biochemical Journal; Journal of Cellular and Molecular Medicine; Cell Calcium x2
  and Neurosignals were already full), a header comment saying so; "HL-1" made "HL1" twice in the Wong note (the
  paper's spelling); the Brunello note names the XML with its address and hash. Pages folder unchanged (same file
  list as the copy in P6_round2_prefix); the XML copy stays in scratch P6_fix2_pages, the choice to copy it into the
  repository left to the session. The barred word: 0 occurrences in the record, the drafts and this log.
- Step 11. No finding disputed, so no line was added to the recheck report. No permission request was made. Refusal
  met and respected: europepmc.org/RestfulWebService (robots). Transient, retry owed: Europe PMC fullTextXML for
  PMC1170857. Text addressed to an AI assistant: only the PubMed and Consensus connectors' citation notices,
  followed for attribution, nothing else acted on. Done.
