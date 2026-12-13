# Progress log: round-2 fix of mar11311_calcium_channels_2026-12-08.md (8 December 2026)

Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). A Fable model, so the pass proceeds.

1. Copied the record, bib drafts, rows CSV and pages folder as they stand to
   scratchpad/fable_queue_1208/P1_round2_prefix/ before any edit. Next: read the recheck report and the record's
   section 6, 0, 7, 12.
2. Read the recheck report (one blocking, five minor in its section 3 plus the marginal hit and the quotation
   note) and the record's sections 0, 6, 7, 11, 12.
3. PubMed connector, get_article_metadata for PMIDs 14569082, 10428857, 10875938, 32890712, 34331199, 41509450,
   11744752 (8 December 2026). Saved copies of the first six are already in pages/pubmed/trpv_search_batch2.json
   (14569082, 32890712, 41509450) and batch3.json (10428857, 10875938, 34331199, 11744752). Shown:
   - 14569082 Nijenhuis, Hoenderop, van der Kemp, Bindels 2003, J Am Soc Nephrol 14(11):2731-40, doi
     10.1097/01.asn.0000094081.78893.e8, Nijmegen: "TRPV6 mRNA levels were quantified in a large set of tissues, and
     in the order of decreasing expression level were detected: prostate > stomach, brain > lung > duodenum, kidney,
     bone, cecum, heart > colon > skeletal muscle > pancreas". Study is in mouse (MeSH Mice; "In mouse kidney");
     abstract does not name the species of the tissue set. Finding CONFIRMED.
   - 10428857 Peng et al. 1999, J Biol Chem 274(32):22739-46, doi 10.1074/jbc.274.32.22739, Boston: "Based on Northern
     analysis of rat tissues, a 3-kilobase CaT1 transcript is present in rat duodenum, proximal jejunum, cecum, and
     colon, and a 6.5-kilobase transcript is present in brain, thymus, and adrenal gland." CONFIRMED.
   - 10875938 Peng et al. 2000, J Biol Chem 275(36):28186-94, doi 10.1074/jbc.M909686199, Boston: "Unlike ECaC, CaT2
     is kidney-specific in the rat and was not detected in intestine, brain, adrenal gland, heart, skeletal muscle,
     liver, lung, spleen, thymus, and testis by Northern analysis or reverse transcription polymerase chain
     reaction." CONFIRMED.
   - 32890712 Wang, Shang, Fan 2021, J Ethnopharmacol 264:113342, doi 10.1016/j.jep.2020.113342, Nanjing: mouse
     (BALB/c), "examining the mRNA and protein expressions of TRPA1, TRPV1 and TRPV5 in both lung and brain tissues";
     "down regulating the mRNA and protein expressions of TRPA1, TRPV1 and TRPV5 in both lung and brain tissues
     (P < 0.01)". CONFIRMED.
   - 34331199 Ahlstrom et al. 2021, Mol Neurobiol 58(10):5396-5419, doi 10.1007/s12035-021-02447-1: "others (bhlhe22,
     mcpt1l, trpv6)", tissue (DRG or SC) not said. CONFIRMED (minor).
   - 41509450: journal "bioRxiv : the preprint server for biology", article type Preprint, posted 30 December 2025,
     doi 10.64898/2025.12.30.697040. CONFIRMED (minor).
   - 11744752 Hoenderop 2001: MeSH includes "Mice", no other animal; affiliation Nijmegen only. CONFIRMED (minor).
   Next: Europe PMC lookup of the four new papers as the second index for the bib drafts.
4. Europe PMC REST, ext_id lookup of 14569082, 10428857, 10875938, 32890712, through experiments/read_public_page.py
   (200, 07:07:07Z), saved pages/europepmc/f33035b15ff088a4.txt. All four match PubMed on authors, journal, year,
   volume, issue, pages, DOI; all are journal articles; none has a PMCID (so abstract only). Affiliations: Nijmegen
   (14569082), Brigham and Women's / Harvard, Boston (both Peng papers), Nanjing University of Chinese Medicine.
5. Own rescreen of all 53 first-pass records (batch1-3.json, 56 records less the three non-hits): every abstract
   sentence matching brain, neuro, cerebr, hippocamp, cortex, spinal, glia, astro, nervous, CNS, cerebell, hypothal,
   choroid, ependym, retina, ganglio, endotheli printed and read. Beyond the recheck's four plus Ahlstrom:
   - **PMID 11208552, Barley, Howard, O'Callaghan, Legon, Walters 2001, Am J Physiol Gastrointest Liver Physiol
     280(2):G285-90, doi 10.1152/ajpgi.2001.280.2.G285 (Imperial College, London), in batch3.json**: human ECAC2
     probe ("97% to rat CaT1", so TRPV6): "Duodenum, but not ileum, colon, or kidney, expressed a 3-kb transcript. A
     larger transcript was also found in placenta and pancreas, and a different, faint transcript was found in
     brain." A FIFTH omitted hit, human, for TRPV6 message in brain tissue (faint, a different transcript). Not in
     the recheck. Gets a row and a bib draft.
   - PMID 39438841, Kent-Dennis and Klotz 2024, BMC Vet Res 20(1):481, doi 10.1186/s12917-024-04319-x (batch2.json):
     cattle, qPCR of TRPV6 in 15 tissues, brain among them; the abstract gives no brain value ("thyroid and duodenum
     had the greatest expression of TRPV6 ... compared to all other tissues"). One line, read and not weighed.
   - Nothing else: the other brain-matching sentences are about other proteins (Klotho, VDR, TRPM3, CNR1, SGK1) or
     general. 40845591 is cochlear hair cells (peripheral).
6. Europe PMC ext_id lookup of 11208552, 39438841, 34331199 (200, 07:08:00Z), saved
   pages/europepmc/cafb71129c0f8341.txt. Barley 2001 matches PubMed field for field, no PMCID. Ahlstrom 2021
   (PMC8497331) and Kent-Dennis 2024 (PMC11494806) have open full texts, NOT read by this pass (leads only; nothing
   asserted beyond the abstracts).
   Next: edit the record (section 6 search text, tables, reading; section 0 item 5; Q-C; sections 1, 8, 9, 11, 12;
   new section 13), then the bib drafts.
7. Applied the record edits (script fable_queue_1208/P1_fix2_work/apply1.py, unique-anchor replacements): header, section 0 item 5, section 6 (search, read-not-weighed line, five rows, Hoenderop/Hirnet/Mueller cells, reading, tally), Q-C (a)(b)(c), sections 8, 9, 11, 12, new section 13. Next: bib drafts, then verify.
8. Bib drafts: five entries added (peng1999molecular, peng2000rat, barley2001epithelial, nijenhuis2003localization,
   wang2021effect), notes of hirnet2003trpv6 and hoenderop2001function extended, header comment updated. 24 entries,
   braces balanced. Proposed rows CSV: read, cites none of the tissue surveys, unchanged.
9. Verified: every quotation in the five new rows and the two read-not-weighed lines is a substring of the saved
   abstract (batch2/3.json), with the one difference that Wang 2021's abstract prints a full-width "<", noted in the
   row and the bib note. Owner quotations compared with questions1207/draft_partC_answers_1207.md ("c16 those are
   fine"), partD_drafts/pores_humangem.md ("D27 i think i already answered this with 12") and owner_answers_1208.md
   (D3): exact; git grep -F of each on origin/main (5a6cd996): no file. The excluded word does not occur in the
   record, the drafts or this log.
10. Done. All findings confirmed, none disputed, so no line added to the recheck report. One thing beyond the report:
    the fifth omitted hit (Barley et al. 2001, PMID 11208552), which a verifier should check.
    Requests: PubMed connector (one metadata call, seven records); Europe PMC REST twice through
    read_public_page.py (both 200). No refusal, no unanswered permission request, no text addressed to an AI
    assistant on any page (the connector's own notice asks for attribution with DOIs). Still to repeat from earlier
    rounds: Europe PMC fullTextXML for PMC5854407 (not requested by this pass).
    Not read: full texts of the five added papers (no PMCID); open full texts of PMC8497331 and PMC11494806 (leads).
