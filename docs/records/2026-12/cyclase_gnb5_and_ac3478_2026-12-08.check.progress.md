# Check progress log: cyclase_gnb5_and_ac3478_2026-12-08

Model stated by system prompt: Fable 5.2 (claude-fable-5-2). Started 8 December 2026.

- Step 1: read brief (P4_cyclase_edges.md). Next: read record, progress log, saved pages.
- Step 2: read the record (447 lines, sections 0-7), the pass's progress log (steps 0-19), P4_epmc_retry.log, and the
  saved excerpt files in ..._pages/ (xie2012, gao2007, diel2006, zimmermann/jiang/khanppnavar, pubmed abstracts) and
  SIGNOR page 9ca6a0909966a5aa.txt. SIGNOR sentence and ids 264998/264996/267850/264993-5 are in the saved page as quoted.
  Next: independent re-read of sources (PubMed connector metadata for every PMID; full texts Xie, Diel, Gao, Zimmermann),
  OmniPath counts, Dessauer reference list, licences, bib drafts.
- Step 3 (PubMed connector, get_article_metadata, 28 PMIDs; get_full_text_article PMC3580943). Connector replies carry
  the "important_legal_notice" addressed to an AI (reported, not acted on). RESULTS:
  * Identifiers all exist and match the record: 22932702/PMC3580943, 10521509, 9707174, 17110384, 8622641, 10840031,
    12738888/PMC164494, 9442071, 21303898 (Pharmacol Rev 63(1):182-217), 38182074, 16275644, 9751186, 8900209,
    1946437/PMC52891, 8600828, 1312225, 18541530/PMC2516994, 23229509/PMC3583495, 8700117, 23842570, 38351373/PMC10933263,
    15925485, 38589608/PMC11329361, 10812978, 20505140/PMC3040980, 16967511, 1962211, 28255005/PMC5394921. DOIs match.
  * Xie 2012 FULL TEXT re-read independently: every Xie quotation in the record (1.2, 1.4, 1.6, 2.5) is in the text
    word for word (Gb5-/- cAMP; reconstituted striatal membranes; Sf9 AC5 + N364H Fig 2E; "First, direct physical
    association..."; pull-down "core Gb5-GGL module"; Fig 2 legend EC50 164/27/584/560; caveat; "obligate complexes";
    "approximately 80%"; "enriched in the striatum"). Abstract sentence "directly interacted with and suppressed the
    basal activity of AC5" is in PubMed's abstract (with "Gβ(5)").
  * Abstract quotations confirmed word for word in PubMed's abstracts: Posner 1999 (both), Bayewitch FASEB, Bayewitch JBC,
    Thomas & Hoffman, Witherow, Chen 2003, El Atiallah, Rhee, Gao & Gilman, Warner, Federman, Jiang 2013, Yoshimura,
    Ehrlich, Steiner, Yen, Simonds & Zhang, Gao 2007 abstract.
  * MINOR: Witherow "rat brain and retina by its indexing": MeSH has Rats and Brain, no retina term; the retina species
    is not given by the indexing.
  * NOT YET VERIFIED: Jiang 2008 quotation (abstract does not contain it; Consensus excerpt), Duan 2010 "highly expressed
    in lymphocytes and macrophages" (abstract says "highly expressed in the immune system"), Diel/Gao/Zimmermann full
    text quotations, Khanppnavar quotations, licences, OmniPath counts, Dessauer reference list, bib drafts.
  Next: full texts via PubMed connector (PMC2516994, PMC3583495, PMC3040980, PMC5394921, PMC52891) and Consensus.
- Step 4. Diel 2006 FULL TEXT re-read independently via Consensus get_full_text (doi 10.1074/jbc.M511045200, chars
  0-39,931 of 41,766). Every Diel quotation in the record is there: "ACIII was not neutral but was inhibited by Gβγ ...
  calmodulin (Fig. 5B) as well as by forskolin (not shown)"; "Recombinant bovine Gβ1γ2 was heterologously expressed in
  Sf9 cells and purified"; ack "Gβ1 (M13236), tagged Gγ2 (K02199)"; Fig 5B legend "100 μM forskolin, 2 μM calmodulin,
  and 30 μM Ca2+"; "Gβγ is a conditional regulator ..."; refs 9-13 = Tang&Gilman, Gao&Gilman, Yoshimura 1996, Steiner,
  Bayewitch FASEB. ACIII cDNA species not stated: confirmed. PubMed connector for PMC2516994: "PMC sent no full text"
  (same as the pass met). Consensus replies end with citation instructions addressed to an AI (reported, not acted on).
  Next: Gao 2007 and Zimmermann 1996 via Consensus; Europe PMC fullTextXML for Jiang 2008, Duan 2010 via reader.
- Step 5. Gao 2007 FULL TEXT re-read via Consensus (doi 10.1074/jbc.M607522200, chars 0-39,786 of 48,738): quotations
  confirmed ("Using overexpression of ACV, ACVI, and Gβγ subunits, Bayewitch et al. (47) ..."; "may be due to some
  indirect effect"; "Gβ1γ2 increased the activation of hACV and hACVI by forskolin or Gαs"; "In cells, Gβ and Gγ
  subunits form an obligate heterodimer"; rabbit isoforms; Gβ2 from mouse brain library, Gβ1 also binds). No Gβ5.
  Zimmermann & Taussig 1996 FULL TEXT re-read via Consensus (doi 10.1074/jbc.271.43.27161, whole, 38,078 chars):
  confirmed "G protein βγ subunits were purified from bovine brain following procedures by Sternweis and Robishaw";
  "type IV is stimulated by βγ in the presence of rGsα ... no stimulation ... in the absence of rGsα"; Fig 2 legend
  0.03 / 0.08 / 0.4 / 0.03 / 1.3; "exhibit almost identical regulatory patterns ...". MINOR: Fig. 5 legend reads
  "varying amounts of recombinant βγ" (the pass's excerpt file notes it; the record does not, while saying "Every
  preparation named is βγ purified from bovine brain").
  Europe PMC fullTextXML via reader, 03:32Z: PMC2516994, PMC3040980, PMC5394921 all HTTP 500 (transient, not refusals;
  saved nothing). Next: Consensus for Jiang 2008 / Duan 2010; Khanppnavar saved copy; saved Crossref/EPMC pages; OmniPath.
- Step 6. Khanppnavar 2024 quotations confirmed in the saved Europe PMC XML (main checkout
  data/raw/public_pages/fable_2026-11-28/steiner_and_superseded/pages/bca6bbbe0179503e.txt): "AC8 was inhibited by
  Gβ1γ2 subunits, consistent with previous observations (Tang and Gilman, 1991)"; "Gβγ inhibits AC8 with lower
  micromolar affinity with an IC50 of 0.4 μM"; "expressed bovine AC8 in human embryonic kidney 293"; CC BY 4.0 licence
  sentence as quoted. NOTE the file is in the MAIN checkout, not in the worktree (record's section 7 path is relative).
- Step 7. KEY FINDING. Consensus get_full_text (the route the pass used for Diel, Gao, Zimmermann) SERVES two papers
  the record reports as unread "only by a failing service":
  (a) Jiang 2008, doi 10.1074/jbc.M803281200: chars 0-39,146 of 50,518 returned (saved
      fable_queue_1208/P4_check_pages/consensus_jiang2008_duan2010_fulltext_2026-12-08.txt). The record's quotation
      "Despite the complete lack of second peak responses induced by the non-Gs pathways ... depend totally on AC7" IS
      there verbatim. Context the record lacks: in AC7-/- BMDMs the second peaks after S1P (Fig 3C), C5a (Gi, 3D) and
      UDP (Gq, 3E) are all abolished; for S1P the paper says "In the case of AC7, modulation by S1P is mediated by the
      α subunit of G13 rather than its βγ subunits" and pertussis toxin did not affect the S1P enhancement; as background
      "The type II subclass of ACs, which includes AC2, AC4, and AC7, can be regulated by Gβγ subunits. Once activated
      by Gs, their activities can be further enhanced by direct binding of βγ subunits from the Gi pathway". No βγ
      scavenger test in BMDMs in the part read. So "non-Gs pathways" in the quoted sentence is three pathways, one of
      which (G13) the paper says is NOT βγ.
  (b) Gao & Gilman 1991, doi 10.1073/pnas.88.22.10178: WHOLE article (29,343 chars). "The βγ subunit complex has no
      effect on type IV adenylyl cyclase when tested alone. However, in the presence of activating concentrations of
      Gsα, enzymatic activity is increased roughly 5-fold by nanomolar concentrations of βγ" (Fig. 5: Sf9 cell
      membranes; rat testis cDNA library); acknowledgments: "Ethan Lee for the bovine brain βγ subunit complex". So no
      named dimer; bovine brain mixture. Record 2.4 says this article was "not served today" and guesses "by its date
      it will have used a brain preparation"; section 5 says it is "inferred by no one here".
  Duan 2010 (doi 10.4049/jimmunol.0903474, Consensus full text): "One of the isoforms, AC VII (AC7), is highly
  expressed in lymphocytes and macrophages (27–29)" CONFIRMED verbatim.
  Consensus: Jiang 2013 (10.1124/mol.112.082446) "no full text: open access, but Consensus holds no text for it";
  Beaulieu 2011 (10.1124/pr.110.002642) "blocked: not open access ..." (agrees with the record).
  Next: rest of Jiang 2008 (cursor); PubMed full text for PMC3583495; Dessauer 2017; saved Crossref/EPMC pages; OmniPath.
- Step 8. Jiang 2008 remainder read (Consensus cursor, chars 39,146-50,518; whole article now read by the checker).
  βγ in this paper: scavenger (Grk-PH domain) and rgRGS tests are in TRANSFECTED HEK 293 cells expressing AC2 or AC7
  ("sequestration of Gβγ with the Grk-PH domain reduced the effect of S1P only in cells expressing AC2"); "the
  activities of both AC2 and AC7 can be modulated by Gβγ" is stated, not tested in BMDMs. In BMDMs the evidence is the
  loss of the C5a (Gi) second peak in AC7-/- cells. So Jiang 2008 shows a Gi-pathway effect that needs AC7, not βγ
  itself, in the native cells. PubMed connector: "PMC sent no full text" for PMC3583495 (Jiang 2013) and PMC5394921
  (Dessauer 2017). Jiang 2013 stays abstract-only for the checker too (Consensus holds no text; Europe PMC 500).
  Next: saved Crossref / Europe PMC / OpenAlex pages, SIGNOR licence page, Dessauer reference list, OmniPath counts.
- Step 9. Saved pages: all 13 reader-saved files match their recorded SHA-256. Crossref licence fields confirmed for
  Diel (CC BY 4.0 vor from 2020-10-02), Gao 2007 (2020-09-21), Zimmermann (2020-11-05), Jiang 2008 (2020-10-02);
  Bayewitch = Wiley terms; Xie = no licence field; Yen = Springer TDM. SIGNOR licence sentence found on the saved
  documentation page. OpenAlex: Bayewitch closed. Europe PMC list: 20 of 20 records; Thomas & Hoffman DOI
  10.1016/s0026-895x(25)09084-4 as recorded. Dessauer reference list: 550 refs; holds 9707174, not 9442071; holds
  Xie, Gao 2007, Thomas & Hoffman, Diel, Ehrlich, Gao & Gilman; not Steiner. All as the record says.
- Step 10. OmniPath (main checkout data/raw/omnipath, 23 Nov 2026 download; not in the worktree): 8 rows with a
  GNB*/GNG* source into ADCY*, 10 edges after splitting GNB1_GNG2 (the tenth is GNGT1>ADCY1); none into ADCY3/4/7/8;
  23 rows with source GNB5; no RGS9>ADCY5 row. Evidences file for GNB5>ADCY5 and GNB5>ADCY1: negative = SIGNOR
  (21303898, binding) + KEGG pathwayextra (no reference); positive = KEGG pathwayextra (no reference). All confirmed.
- Step 11. PubMed search "(Gbeta5 OR "G beta 5" OR GNB5) AND adenylyl cyclase": 8 records, the same 8 PMIDs. A second
  search "(RGS9 OR RGS9-2) AND adenylyl cyclase AND striatum": 3 records (22932702, 38182074, 12603835 = Taymans 2003,
  RGS2/RGS4 expression, not a second source). No independent second source for RGS9-2/Gβ5 on AC5 found by the checker.
- Step 12. Owner's rulings: brief quotes carried exactly ("D24 as recommended", "5 ok", "only if they can be sourced",
  "6 i lean toward transfected-only not counting as sourced here", the 2 November ruling). D2 "Option a" is in
  questions1207/owner_answers_1208.md line 77. The 2 November ruling's original context (label_source_review.md line
  4612) is removal on a negative, as the record says; BUT open_decisions.md rows at lines 219 and 229 already apply it
  to positive support from transfected/heterologous systems ("does not admit alone"), which question 6 does not say.
  8 November record: Dessauer p. 112 sentence, Sunahara p. 470 sentence, "full weight, not Gs-weighted", "a
  Gβγ-sensitive isoform" all present there as the record quotes them (not re-read at source by the pass or by me:
  Dessauer full text not served by PubMed connector or Europe PMC today).
- Step 13. Jiang 2007 (doi 10.1074/jbc.M609695200) read via Consensus (chars 0-39,891 of 42,686). The sentence is "RAW
  264.7 cells minimally express four adenylyl cyclases, AC2, AC3, AC7, and AC9, where AC2 could account for the
  Gi-dependent effects of C5a via a βγ mechanism and AC3 could respond to stimulation via calcium/calmodulin." The
  record (2.1, second bullet) quotes only "the Gi-dependent effects of C5a via a βγ mechanism" as what the laboratory
  "proposes" in a paragraph on AC7; the source assigns that mechanism to AC2. BLOCKING (quotation does not say what the
  record uses it for). Jiang 2007 has no identifier or bib draft in the record.
  Yen 2024 full text IS served by the PubMed connector (PMC11329361): "Human Gβ1γ2 could also enhance AC5 activity
  after incubation with Gαs·GTPγS"; "Geranylgeranylated human Gβ1γ2 ... purified from Sf9 cells". Confirms the record's
  1.5 point 3 attribution, which the record made without having read the dimer (its section 5 says so).
- Step 14. Bib drafts: 20 entries, fields agree with PubMed for those compared. Cited-and-quoted papers with no draft
  and not in docs/references.bib: Simonds & Zhang 2000 (10812978), El Atiallah 2024 (38182074), Duan 2010 (20505140),
  Jiang 2007. Forbidden word: absent from the record and the bib drafts. No preprint cited.
  Next: write the check report.
- Step 15. CHECK REPORT WRITTEN: docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.check.md (worktree
  fable-queue-1208). Verdict "fix": two blocking findings (B1 Jiang 2007 quotation cut, says of AC7 what the source
  says of AC2; B2 Jiang 2008 and Gao & Gilman 1991 reported unreadable though Consensus full text serves both, and
  their content changes ADCY7 option (c) and the ADCY4 "what would settle it"), nine minor. Record not edited. Done.
