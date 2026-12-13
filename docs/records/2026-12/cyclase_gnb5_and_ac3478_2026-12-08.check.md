# Independent check of `cyclase_gnb5_and_ac3478_2026-12-08.md` (decision 9.97, pass P4)

Checked on 8 December 2026 on Fable 5.2 (`claude-fable-5-2`, the model the system prompt states; no fallback notice
seen). Record checked: `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md` (447 lines, sections 0 to 7), with
its bibliography drafts, its `_pages/` folder, its progress log and its brief
(`fable_queue_1208/P4_cyclase_edges.md`, session scratchpad). Progress log of this check:
`cyclase_gnb5_and_ac3478_2026-12-08.check.progress.md` beside this file (the working copy is
`fable_queue_1208/P4_cyclase_edges.check.progress.md`). Pages the check saved:
`fable_queue_1208/P4_check_pages/`.

**This check rules nothing and changes nothing but this file and its log.** It did not edit the record.

## Verdict: fix

The record's Pass 1 (GNB5 into ADCY5) stands as written: every quotation was found at its source, the counts
reproduce, and the options are put to the owner without a ruling. Pass 2 has two blocking findings, both in the
ADCY7 and ADCY4 material and both fixable in the record: one quotation is cut so that it says of AC7 what its source
says of AC2, and two papers the record reports as unreadable "only by a failing service" are served in full by the
route the pass itself used for three other papers, and what they say changes what the record puts to the owner. The
four proposed rows (GNB1 and GNG2 into ADCY3 and into ADCY8) are not touched by either finding.

## 1. Blocking findings

### B1. The Jiang et al. 2007 quotation is cut so that it changes what the source says (record 2.1, second bullet)

The record, on AC7 in macrophages: "the 2007 paper of the same laboratory proposes 'the Gi-dependent effects of C5a
via a βγ mechanism'". The sentence in the paper (Jiang et al. 2007, J Biol Chem, doi 10.1074/jbc.M609695200, read by
this check through Consensus, characters 0 to 39,891 of 42,686) is:

> "RAW 264.7 cells minimally express four adenylyl cyclases, AC2, AC3, AC7, and AC9, where **AC2 could account for**
> the Gi-dependent effects of C5a via a βγ mechanism and AC3 could respond to stimulation via calcium/calmodulin."

The source assigns the βγ mechanism to AC2. The pass's own excerpt file
(`zimmermann1996_jiang2008_khanppnavar2024_excerpts_2026-12-08.md`) holds the sentence with "AC2 could account for";
the record dropped those words, and in a paragraph about who assigns AC7's "non-Gs" enhancement to Gβγ the cut
quotation reads as support for AC7. The words quoted are in the source; what the record uses them for is not.
**Fix:** quote the sentence whole and say it is said of AC2; give the paper an identifier in the record (it has
none) and a bibliography draft.

### B2. Two papers reported as unread for want of a route were readable by the route the pass used (2.1, 2.2, 2.4, 5)

The record says Jiang et al. 2008 "was not read in full, because PubMed Central sent no text for either paper and
Europe PMC's full-text service was failing", offers the owner option (c) for ADCY7, "wait for the full text of Jiang
et al. 2008 and 2013 ... (both are in PubMed Central and were closed today only by a failing service)", and says of
ADCY4 that "the full text of Gao and Gilman 1991 (a scanned article, not served today) is the one place left to
look, and by its date it will have used a brain preparation". The pass read Diel 2006, Gao 2007 and Zimmermann and
Taussig 1996 through Consensus's full-text tool and did not ask it for these two. This check did (8 December 2026):

- **Gao and Gilman 1991** (doi 10.1073/pnas.88.22.10178): the whole article, 29,343 characters. "The βγ subunit
  complex has no effect on type IV adenylyl cyclase when tested alone. However, in the presence of activating
  concentrations of Gsα, enzymatic activity is increased roughly 5-fold by nanomolar concentrations of βγ" (results;
  Fig. 5 is on "Sf9 cell membranes containing type IV adenylyl cyclase"; the cDNA is from a rat testis library).
  Acknowledgments: "Ethan Lee for the bovine brain βγ subunit complex". So the paper names no dimer; it used the
  bovine brain mixture. The record's "one place left to look" has been looked in and does not settle the genes, and
  its "by its date it will have used a brain preparation" is an inference the record's own section 5 disclaims
  ("inferred by no one here and simply not known").
- **Jiang et al. 2008** (doi 10.1074/jbc.M803281200): the whole article in two parts, 50,518 characters. The
  record's quotation ("Despite the complete lack of second peak responses induced by the non-Gs pathways ... depend
  totally on AC7") is there word for word. What the record's row does not carry:
  - the "non-Gs pathways" of that sentence are three: S1P (Fig. 3C), C5a (Fig. 3D) and UDP (Fig. 3E), which the
    paper assigns to G13, Gi and Gq/calcium. "Addition of C5a or UDP following that of ISO induced 2nd cAMP peak
    responses in wild type and AC7 +/- heterozygous BMDMs ... However, these 2nd peak responses were all abolished in
    AC7-deficient BMDMs."
  - for the S1P route the paper says the opposite of a βγ mechanism: "In the case of AC7, modulation by S1P is
    mediated by the α subunit of G13 rather than its βγ subunits", and pertussis toxin did not affect it.
  - βγ was tested with a scavenger (the Grk-PH domain) only in transfected HEK 293 cells expressing AC2 or AC7:
    "sequestration of Gβγ with the Grk-PH domain reduced the effect of S1P only in cells expressing AC2." No βγ
    scavenger was used in the knockout macrophages.
  - that AC7 is βγ-regulated is stated as background, on citation: "The type II subclass of ACs, which includes
    AC2, AC4, and AC7, can be regulated by Gβγ subunits. Once activated by Gs, their activities can be further
    enhanced by direct binding of βγ subunits from the Gi pathway."
  So in the native cells Jiang 2008 shows that a Gi-pathway (C5a) enhancement needs AC7; it does not test βγ there.
  That is the question option (c) said the full text "decide[s]", and for this paper it is now answerable.
- **Jiang et al. 2013** stays abstract-only for this check too: Consensus "open access, but Consensus holds no text
  for it"; the PubMed connector "PMC sent no full text for PMC3583495"; Europe PMC's `fullTextXML` HTTP 500 at
  03:32 UTC (transient, not a refusal).

Why this is blocking: CLAUDE.md, "A failed source is not a finished search", and the record tells the owner that
two reads are waiting on a service when one of them leaves ADCY4's gene question exactly where it was and the other
bears directly on option (c). **Fix (research, on Fable):** read both from the route above (this check's copy of the
Jiang 2008 and Duan 2010 reply is `fable_queue_1208/P4_check_pages/consensus_jiang2008_duan2010_fulltext_2026-12-08.txt`;
the Gao and Gilman reply was not saved whole and should be fetched again), then rewrite the ADCY7 row and its
paragraph in 2.1, the ADCY7 line of 2.2, both paragraphs of 2.4 (option (c) then concerns Jiang 2013 alone), the
two lines of section 5, question 5 of section 6 and the two `note` fields in the bibliography drafts. The checker's
reading above is offered for that pass to verify, not as a ruling on AC7.

## 2. Minor findings

1. **Zimmermann and Taussig 1996, one legend.** Fig. 5's legend reads "varying amounts of recombinant βγ", against
   the methods' "G protein βγ subunits were purified from bovine brain". The pass's excerpt file notes it; the record
   says "Every preparation named is βγ purified from bovine brain" and builds option (d) on it. Neither wording names
   a subunit, so the reading holds, but the discrepancy belongs beside the row.
2. **"Two laboratories" for ADCY4** (2.2, 2.4). The three papers are from three groups (Gao and Gilman, Dallas;
   Warner, Basi and Rebois; Zimmermann and Taussig, Ann Arbor, using Gao and Gilman's baculovirus). Say which two
   are meant, or three.
3. **Witherow et al. 2000, "rat brain and retina by its indexing"** (1.4). PubMed's indexing gives "Rats" and
   "Brain"; it has no retina term, so the retina's species is not given by the indexing.
4. **Yen et al. 2024 is cited for Gβ1γ2 with the dimer unread** (1.5 point 3 against section 5). The full text is
   served by the PubMed connector (PMC11329361): "Human Gβ1γ2 could also enhance AC5 activity after incubation with
   Gαs·GTPγS"; "Geranylgeranylated human Gβ1γ2 ... was purified from Sf9 cells". The attribution is right; the record
   should rest it on the full text, which was one call away.
5. **Bibliography drafts missing for papers the record quotes.** Not in the 20 drafts and not in
   `docs/references.bib`: Simonds and Zhang 2000 (PMID 10812978), El Atiallah et al. 2024 (PMID 38182074), Duan et
   al. 2010 (PMID 20505140), Jiang et al. 2007. The brief asks for an entry for every new paper read.
6. **Question 6 on the 2 November ruling.** The record says the ruling "was said of removing an edge". That is its
   origin (`docs/label_source_review.md`, the Sunahara section: "On whether insensitivity shown only in a
   reconstituted or transfected system may remove an edge"). But `docs/open_decisions.md` rows 9.99 and 9.109
   already apply it to evidence for a coupling (9.109: heterologous observations the ruling "does not admit alone").
   The owner should see that when answering question 6, since ADCY3 rests on one reconstituted source.
7. **An unsourced remark in a file to be committed.** `_pages/pubmed_connector_abstracts_2026-12-08.md` sets Wang
   and Burns 2006 aside with "first author's later work is under a published cloud". The record gives other reasons
   (binding, no subunit named) and they suffice; the remark about a person is sourced nowhere and should be removed
   or sourced before the folder is filed.
8. **Paths.** The Khanppnavar full text (section 7) and the OmniPath download are in the main checkout only; the
   path in section 7 does not resolve from the worktree the record sits in. Say "main checkout", as section 0 does
   for OmniPath.
9. **Times.** Section 5 gives the Europe PMC failures as 02:15 to 02:30 UTC; the retry log runs to 02:35.

## 3. What was checked and found sound

**Quotations, each re-read at its source by this check (not only in the pass's excerpt files):**

| Source | Route of this check | Result |
|---|---|---|
| Xie et al. 2012 (PMID 22932702, PMC3580943) | PubMed connector, full text | all ten quotations of 1.2, 1.4, 1.6 and 2.5 found word for word, the Fig. 2 legend's four EC50 values included |
| Diel et al. 2006 (PMID 16275644) | Consensus, full text | all found: the ACIII inhibition, "Recombinant bovine Gβ1γ2", the baculovirus accessions, the Fig. 5B conditions, "conditional regulator", references 9 to 13 |
| Gao et al. 2007 (PMID 17110384) | Consensus, full text (to character 39,786) | all found; Gβ5 absent from the text read |
| Zimmermann and Taussig 1996 (PMID 8900209) | Consensus, full text | all found, the five Fig. 2 values included; see minor 1 |
| Khanppnavar et al. 2024 (PMID 38351373) | saved Europe PMC XML of 28 November (main checkout) | both quotations, "expressed bovine AC8" and the licence sentence found |
| Duan et al. 2010 (PMID 20505140) | Consensus, full text | "highly expressed in lymphocytes and macrophages" found |
| Jiang et al. 2008 (PMID 18541530) | Consensus, full text | quotation found; context missing (B2) |
| Jiang et al. 2007 | Consensus, full text | quotation cut (B1) |
| Abstracts: Posner 1999, Bayewitch 1998 (both), Thomas and Hoffman 1996, Witherow 2000, Chen 2003, El Atiallah 2024, Rhee 1998, Gao and Gilman 1991, Warner 1995, Federman 1992, Jiang 2013, Yoshimura 1996, Ehrlich 2013, Steiner 2006, Yen 2024, Simonds and Zhang 2000, Gao 2007 | PubMed connector, article metadata | every quotation found word for word |
| SIGNOR-264998 and its five sibling rows | saved `9ca6a0909966a5aa.txt` | sentence, ids, mechanism, tissue code as quoted |
| Dessauer 2017 p. 111 and p. 112, Sunahara 1996 p. 470, "full weight, not Gs-weighted" | the 8 November record, as the record says | present there as quoted; not re-read at source by the pass or by this check (Dessauer's full text is served today by neither the PubMed connector nor Europe PMC) |

**Identifiers.** All 28 PubMed ids in the record exist with the journals, years, volumes, pages, DOIs and PMC ids
given. No preprint is cited; every source is a journal article.

**Licences.** SIGNOR's sentence is on the saved documentation page. Crossref's licence field reads
`http://creativecommons.org/licenses/by/4.0/`, version of record, from 2 October 2020, 21 September 2020, 5 November
2020 and 2 October 2020 for Diel, Gao, Zimmermann and Jiang 2008, and the record states the disagreement with Europe
PMC and PubMed rather than settling it. Khanppnavar's CC BY 4.0 sentence is in the article. The record names every
other licence as not verified and takes quotations only.

**Counts, rerun on the pinned OmniPath download of 23 November 2026 (main checkout; a download, not a graph).**
Eight rows from a G beta or G gamma gene into a cyclase, ten edges once GNB1_GNG2 is split (the tenth is GNGT1 into
ADCY1), none into ADCY3, ADCY4, ADCY7 or ADCY8; 23 rows with source GNB5; no RGS9 into ADCY5 row. The evidences file
gives GNB5 into ADCY5 and into ADCY1 as negative = SIGNOR (21303898, "binding") and KEGG `pathwayextra` with no
reference, positive = KEGG `pathwayextra` with no reference. Europe PMC's reference list for Dessauer 2017 has 550
entries, holds PMID 9707174 and not 9442071, and holds or lacks the other papers as 1.3 says. The PubMed search of
1.2 returns the same 8 records. All 13 reader-saved pages match their recorded SHA-256.

**Second sources.** Each proposed row says what it rests on: ADCY3 on one source, with the second sources tried
named; ADCY8 on purified protein plus an independent transfected study. The record says the RGS9-2/Gβ5 reading rests
on one laboratory; a second search by this check ("(RGS9 OR RGS9-2) AND adenylyl cyclase AND striatum", 3 records)
found no independent test either.

**The owner's rulings and the brief.** The owner's words are carried exactly ("D24 as recommended", "5 ok", "only if
they can be sourced", "6 i lean toward transfected-only not counting as sourced here", the 2 November ruling, D2
"Option a"). The record rules nothing: GNB5 into ADCY5 is five options, the four rows are proposals, ADCY4 and ADCY7
get no gene, the session's "genes only where a source names them" is labelled a default and not a ruling, and the
rebuild is named as the owner's question. Every item of the brief has its section: the SIGNOR sentence and the
review's unread state with the routes tried (1.1), the primary tests (1.2), the Bayewitch identity (1.3), the dimer
statements (1.4), the options (1.6), the four isoforms (2.1 to 2.4), expression (2.5), the rebuild (3), licences
(4), refusals and text addressed to an AI (5), bibliography drafts (see minor 5). The word the brief bars is absent
from the record and from the drafts.

## 4. Refusals, transient failures and text addressed to an AI met by this check

- Europe PMC `fullTextXML` for PMC2516994, PMC3040980 and PMC5394921: HTTP 500 at 03:32 UTC, 8 December 2026
  (transient; not refusals; to be requested again).
- PubMed connector: "PMC sent no full text" for PMC2516994, PMC3583495 and PMC5394921.
- Consensus: Beaulieu and Gainetdinov 2011 "blocked: not open access, retracted, or no open-access copy held" (as
  the record found); Jiang 2013 "no full text".
- No permission request was made or left unanswered.
- The PubMed connector's replies carry an "important_legal_notice" telling the reader what it "MUST ALWAYS" do, and
  the Consensus connector's description carries citation instructions. Both are text addressed to an AI assistant;
  reported, not acted on as instructions. PubMed ids and DOIs are given above as ordinary citation.
