# Verification, round 1, of Fable's answers to sheet Nos. 2 and 58 to 65 (`D_cyclase.md`)

Model: Fable 5.2 (`claude-fable-5-2`), as this session's system prompt states; no fallback notice was seen.
8 December 2026, about 17:36 to 17:50 UTC. Progress log: `D_cyclase.verify_round1.progress.md`. Pages and working
copies saved by this check: `D_verify1_pages/`; the quotation script: `D_verify1_tools/quotes.py`.

**Verdict: fix.** One blocking finding (No. 65). Everything else is sound in substance; the minor points are listed
so that one fix round can take them together.

A disclosure about this check itself: a file named `D_cyclase.verify_round1.progress.md` (1,727 bytes, 17:23 UTC) from
an earlier, stopped attempt at this verification was on disk, and my first command overwrote it before I had read it.
Its content is lost. That attempt left no report and an empty page directory, so I started again from the beginning
and re-did every check below; nothing here rests on the lost log.

## What was checked, and how

- **The questions.** All nine blockquotes (Nos. 2, 58 to 65) are exact substrings of the sheet
  (`owner_questions_1208.md`) and, whitespace apart, of the record's section 6. Every listed question has an answer
  with the six parts.
- **Quotations.** 117 quoted fragments were found mechanically in the sources named (the record, `origin/main`'s
  `docs/open_decisions.md` and `docs/label_source_review.md`, the 8 November record, the record's saved pages, whose
  manifest of 43 files I verified by SHA-256, the pass's own saved pages, CLAUDE.md, the sheet). The rest I checked by
  hand. Re-opened at source today:
  - the saved SIGNOR record (`9ca6a0909966a5aa.txt`): SIGNOR-264998 and SIGNOR-264996 carry the same sentence;
  - the saved full text of Khanppnavar et al. 2024 (`bca6bbbe0179503e.txt`): the three quotations, the EC50 of 25.5 nM
    and the licence sentence;
  - through the PubMed connector, the abstracts of 17 papers (PMIDs 22456324, 9603229, 23637188, 21596131, 11691864,
    1429682, 8308009, 8416978, 9555042, 28687610, 24421401, 23229509, 10521509, 9442071, 10840031, 15925485, 1962211):
    every abstract sentence the answers quote is there word for word;
  - row 9.97 on `origin/main` (now `cb96c447`): every fragment quoted, each in the context the answers give it.
  No misquotation was found. The full-text excerpts of Xie et al. 2012 and Diel et al. 2006 were checked against the
  record's saved excerpt files only (the connector returns no saved page; Diel is the paper No. 65 is about).
- **Licences.** The Crossref licence fields the answers cite were re-read in the saved pages and are as stated.
- **The owner's words.** "2 have Fable answer the cyclase questions", "Back to me first (Recommended)", "i lean toward
  transfected-only not counting as sourced here", "transfected and reconstituted cases are too weak of evidence to
  stand alone", "D24 as recommended", "Contradicted" and "Item 15: yes to all" are quoted exactly. No answer records
  anything or claims a ruling; each says the owner rules.
- **Nos. 1 to 4.** Nothing in these answers is made moot by the owner's answers to Nos. 1, 3 and 4. `origin/main`
  now records the answer to No. 2 in row 9.97's status ("the cyclase record's questions, which a Fable pass answers
  first, its answers coming back to the owner, among them whether the v5 rebuild waits for them"), which agrees with
  how the answer to No. 2 treats the timing.
- **Engineering facts of No. 2.** The branch `worktree-agent-ad1bb3625b6b60fc4` is `d15faa79` of 4 December 2026, not
  on `origin/main`; `tests/test_cyclase_edges_9_97.py` line 121 keeps GNB5 into ADCY5 `inhibits`. As stated.
- **PubMed Central records in No. 65's table.** The id converter gives none for Diel 2006, Gao 2007, Zimmermann and
  Taussig 1996 and Posner 1999, and PMC2516994, PMC52891 and PMC2526465 for Jiang 2008, Gao and Gilman 1991 and Jiang
  2007. As stated.
- **Sunahara et al. 1996.** The pinned path (`data/raw/supplied_papers/pmid8725398_sunahara1996.pdf`) is not on this
  disk. As stated.

## Blocking

### B1. No. 65: the answer leaves out the open licence of the three papers it would withdraw, and narrows option (b) without saying so

The table "What (b) does to the cyclase record" gives Diel et al. 2006, Gao et al. 2007 and Zimmermann and Taussig
1996 as "None known: no PubMed Central record" and concludes "withdrawn to the abstracts and Crossref records until
another route opens". The reasoning for rejecting (a) says "Where no other host holds the article, the text Consensus
serves can only be the publisher's content reaching the reader by another door, which is what the refusal rule is
written against".

The record's own licence table (its line 480) says otherwise about what kind of content this is: for Diel et al.
2006, Gao et al. 2007, Zimmermann and Taussig 1996 and Jiang et al. 2008, "Crossref's licence field for each:
`http://creativecommons.org/licenses/by/4.0/`, content version "vor"", verified on Crossref's record only. I re-read
the field for Diel et al. 2006 in the saved page `18437f41c4a54d5d.txt`: CC BY 4.0, "vor", from 2 October 2020. The
answer cites that same field under No. 59 and does not carry it into No. 65.

Why it matters to the owner's choice:

- Option (b) as the question words it is "permitted only where the copy served is an open-access copy from another
  host than the one that refused (the tool says it blocks anything else; which host each copy came from is stated for
  Jiang et al. 2007 only)". The answer reads "another host" as a PubMed Central or repository copy that is known to
  exist. That is one reading. Under a CC BY 4.0 licence any host may lawfully hold and serve the article, and the
  tool's own description, as the record quotes it, is that a paper "whose copy in Consensus is not its open-access
  copy comes back blocked". So for these three papers the outcome under (b) is not "withdrawn" but "undetermined: it
  depends on whether the owner counts Consensus's own open-access copy of a CC BY article as a copy from another
  host". The table should say that, and the reading the answer chose should be named as its reading.
- The sentence "(b) is what the rules already allow, so it needs no new exception" holds only for the narrow reading.
- The case for (a) is put without its strongest fact (the content is openly licensed by its publisher, on Crossref's
  record), so the owner is asked to weigh (a) against (b) on an incomplete statement, and section 6 asks the owner to
  supply three PDFs that may not be needed.

The recommendation may well stay (b). What has to change: add the licence field (with "verified on Crossref's record
only") to the table and to the paragraph on (a); state the two readings of "another host" and what each does to the
three papers; correct "None known".

A smaller point in the same table: for Jiang et al. 2008 the answer says it "stands once the origin is confirmed, or
once PubMed Central's copy is read by a permitted route". Today the PubMed connector's full-text tool answered for
PMC2516994 as it does for PMC3583495: full text empty, "Some publishers do not let PMC give out their full text as
XML". So that permitted route is closed for this paper for a standing reason, not a transient one; say so.

## Minor

1. **Licences left "not verified" that the pass's own tools answer.** Six sources new in this pass carry "Licence not
   verified" (in the answers or the bib drafts) with no route listed, which is short of the brief and of CLAUDE.md's
   "name the licence as unverified, list the routes tried". Read today:
   - Taussig, Quarmby and Gilman 1993 (PMID 8416978): Crossref's licence field for 10.1016/S0021-9258(18)54106-5 is
     `http://creativecommons.org/licenses/by/4.0/`, content version "vor", from 14 October 2020 (saved
     `D_verify1_pages/b0f2d2a3a97d8a39.txt`; Crossref's record only); PubMed's copyright tool has no statement.
   - PubMed's copyright tool: Mons et al. 1998, "Copyright 1998 Elsevier Science B.V."; Belevych et al. 2001, "The
     Physiological Society 2001"; Wang et al. 2017, "© FASEB."; Stewart et al. 2014, "© FASEB"; Baker et al. 1999,
     "Copyright © 1999 Society for Neuroscience". None is open access; abstract sentences only, as quoted.
   In `D_cyclase.md` the quotations of Belevych et al. 2001 and Wang et al. 2017 carry no licence statement at all.
   The sources carried from the record (Steiner 2006, Warner 1995, Posner 1999, Tang and Gilman 1991) keep the
   record's "not verified", which its two checks accepted; the same tool would answer for them.
2. **No. 58 drops a recorded disagreement.** The answer says only "Posner et al. 1999 did not test RGS9". Posner's
   sentence, which No. 64 quotes, covers type V: "Neither RGS6/beta5 nor RGS7/beta5 altered the activity of adenylyl
   cyclases types I, II, or V". The record's 1.5 point 4 notes that this is consistent with Xie's "RGS7/Gβ5 showed no
   significant regulation" and not with its "weaker inhibitory effect" for RGS6/Gβ5. A second laboratory's negative
   for two of G beta 5's four complexes on type V bears on (iii) against (v): it supports reading the effect as
   RGS9-2's and weakens "GNB5 is the better single carrier". It belongs in No. 58, beside the row, not only in No. 64.
3. **No. 64, and the note on No. 180, apply the owner's transfected-cells lean outside its recorded scope without
   saying so.** Row 9.97: "an edge resting on transfected cells alone does not count as sourced for them", where
   "them" is the edges into ADCY3, ADCY4, ADCY7 and ADCY8 that the source lacks, and the owner's word is "here".
   No. 64 writes "By the owner's standard on row 9.97 transfected cells alone do not make an edge sourced" for an
   existing edge into ADCY1, and the closing section writes "under the owner's standard" for ADCY5. No. 63 is careful
   that what "here" covers is the owner's; these two places should be as careful (mark it as the pass's extension;
   CLAUDE.md: a ruling on one decision "is not precedent for the other"). The recommendation for No. 64 does not
   depend on it, since the physiological ground (no native Gβ5-Gγ dimer reported) stands by itself.
   Also for No. 64: 9.97's family has more statuses than "contradicted" (the row lists supported, contradicted,
   unresolved, weakly sourced, unsourced). The positive is for a cotransfected Gβ5γ2 dimer and the negative for
   RGS6/β5 and RGS7/β5, two different species, so "unresolved" or "unsourced" are arguable; the answer should say why
   "contradicted" and offer the alternatives in its part 6, which now offers only "contradicted, kept" or removal.
4. **Nos. 61 and 62 hold abstract-only native evidence to different wordings.** No. 62 says of Jiang et al. 2013's
   abstract that how "by Gβγ" was established is in the unread full text, and builds nothing on it. No. 61 heads
   Olianas et al. 2013, also abstract only, "The effect is real, and this pass found it in native brain neurons" and
   concludes AC4 "is conditionally stimulated by G beta gamma ... by one knockdown study, in cortical neurons". What
   the abstract shows is the same in kind: the knockdown shows AC4 carries the M1 potentiation; that βγ does it is
   the abstract's statement, method unread. The body says this; the bold heading and the conclusion should match it.
   Nothing in the recommendation changes, since the effect is sourced cell-free.
   In the same answer, "The uniform-method rule applies in its own terms" stretches the rule: it is about one method
   for a measured quantity compared across populations. Choosing which genes carry an edge by analogy is the pass's
   extension of it and should be called that.
5. **No. 59.**
   - "the bulb also holds type I" has no source; Olianas et al. 1998's abstract says only "RT-PCR analysis revealed
     the expression of mRNAs encoding both type II and type IV adenylyl cyclase".
   - The 8 November record (as the record's fix-round excerpts quote it) has a transfected-cell statement that "type
     III was not affected" (Avidor-Reiss 1997 and Nevo et al. 1998, one laboratory, abstracts). It is weak evidence
     by any reading, but it is a third statement of "unaffected" and the answer does not mention it.
   - The pass's log planned a full-text search for a later description of the 1991 type III test and could not run
     it (Europe PMC failed). The answer does not say this search is still owed. I tried one such review (Sadana and
     Dessauer 2009, PMC2790773) through the connector: no full text served.
   - Useful and already in the answer's own sources, not drawn out: Tang and Gilman's abstract puts all three
     outcomes "In the presence of Gs alpha", and Taussig et al. 1993 has βγ inhibit "Gs alpha-stimulated type I". So
     under Gsα type I is inhibited and some form is unaffected; that sharpens why (b) is the right order.
6. **"Transient" is too broad for Jiang et al. 2013.** The header and No. 62 call the failure transient and "to be
   requested again". That is true of Europe PMC (it timed out again at 17:41 UTC today). The connector's answer is a
   standing limit ("Some publishers do not let PMC give out their full text as XML"), so repeating that request will
   not open it; the owner opening PMC3583495, which part 6 already offers, is the likelier route.
7. **`origin/main` has moved** from `df43906c` to `cb96c447` (three commits recording the owner's answers to Nos. 1
   to 4). Row 9.97's quoted text is unchanged apart from a filing note and the status sentence quoted above; the
   answers should cite the current commit.
8. **No. 63 and No. 65 describe the evidence of the 7 December ruling differently.** No. 63: the edges changed "on a
   cell-free test, Sf9 membranes with purified Gβ1γ2 (Gao et al. 2007)". No. 65: they "rest on Gao et al. 2007 as
   Dessauer et al. 2017 cites it (the owner's PDF), not on the Consensus text". Row 9.97 gives the ground as "the
   conditional stimulation of AC5 and AC6 that purified proteins show (p. 112, above)". The system detail in No. 63
   comes from the Consensus reading of Gao et al. 2007; say so, so the two answers agree.
9. **No. 64, Stewart et al. 2014.** The abstract says "as a possible causative factor"; the answer has the authors
   "put" it to stronger Gαi action. Keep the hedge.
10. **No. 60, for the status wording.** The saved full text of Khanppnavar et al. 2024 gives the assay's reaction
    mixture as "4 mM MgCl2, 10 mM MnCl2" (2X) and states no stimulus for the Gβγ curve in its text, as the answer
    says. The Mn2+ is a detail the status can carry. The same abstract of Steiner et al. 2006 that supplies the
    second source also says "Gbeta5 (transfected with gamma2) had no effect" on type VIII, which is consistent with
    the answers and could be noted.
11. **No. 2, the rider.** "each is a constant in a table" is true of a re-signed or re-sourced edge
    (`G_BETA_GAMMA_STIMULATION_RULED_EDGES`, `configs/g_protein_cyclase_edge_evidence.csv` on the branch). For edges
    the source lacks (into ADCY8 and ADCY4, RGS9 into ADCY5) I saw `graph/curated_mechanisms.py` on the branch and
    did not check that it takes such an edge without new code. An engineering point; the claim "costs the rebuild
    nothing" should be confirmed by whoever lands the branch, not asserted.

## Answer by answer

| No. | Question quoted exactly | Quotations at source | Follows from the evidence and the physiology of its own case | Owner's words exact; nothing ruled | Result |
|---|---|---|---|---|---|
| 2 | yes | yes | yes; no sign change enters v5 under any recommended answer; timing left to the owner | yes | sound (minor 7, 11) |
| 58 | yes | yes | yes: sign from native knockout plus purified complex; (v) argued from the contact being RGS9-2's; fallback (iii) | yes | sound (minor 2) |
| 59 | yes | yes | yes: the stimulus decides the relation, and Gsα is the physiological activator; hold | yes | sound (minor 5) |
| 60 | yes | yes | yes; conditional on No. 63 as stated | yes | sound (minor 1, 10) |
| 61 | yes | yes | yes for the effect; the genes are an analogy and are labelled so; departs from the session default and says the owner must accept that | yes | sound (minor 4) |
| 62 | yes | yes | yes; no edge until the paper is read | yes | sound (minor 6) |
| 63 | yes | yes | yes; a reading of the owner's words, put as theirs to confirm | yes | sound (minor 8) |
| 64 | yes | yes | yes on its own case (the AC5 mechanism does not transfer) | scope of "for them" stretched (minor 3) | sound with minor 3, 9 |
| 65 | yes | yes | **no**: the consequences table omits the CC BY 4.0 field and narrows option (b) | yes | **fix (B1)** |

## Refusals, failures, text addressed to an AI

- Refusals: none met in this check.
- Transient: PubMed's copyright tool answered "Rate limit exceeded" three times and answered on the fourth; Europe
  PMC's full-text service for PMC3583495 timed out at 17:41 UTC (not a refusal; nothing saved).
- Standing limits, not refusals of the reader: the PubMed connector's full-text tool returned no text for PMC3583495,
  PMC2516994 and PMC2790773 ("Some publishers do not let PMC give out their full text as XML").
- Permission requests: none made.
- Text addressed to an AI assistant: every reply of the PubMed connector carries its "important_legal_notice"
  ("Everytime one uses this tool, they MUST ALWAYS ..."). Reported and not acted on as an instruction; PubMed ids and
  DOIs are given as ordinary citation.
- The Consensus connector was not used.
- Nothing was written outside `fable_answers_1208/`; no record, config, code, bibliography or decision file was
  touched and nothing was committed.
