# Progress log: primary_coupling_definition_2026-12-06 (decision 9.80)

This file holds, in order: (A) the research pass's own progress log, copied whole; (B) the verifier's report, copied whole, since it is the verifier's only step-by-step log; (C) the steps of the assembly of the record. Paths in (A) and (B) are the scratch paths of the passes; the saved copies have since moved to `data/raw/public_pages/fable_2026-12-06/primary_coupling_9_80/` in the main checkout, with the same file names.

## A. The research pass's log (`fable_1206b/primary_coupling_definition.md.progress.md`, copied whole)

### Progress log: primary_coupling_definition (Fable pass, 6 December 2026)

1. Read repo (worktree land-1204): docs/open_decisions.md rows 9.80 and 9.86; configs/admitted_receptor_g_alpha_coupling.csv
   (ADRB2: Gs primary, Gi/o secondary, iuphar 29; ADORA1: Gi/o primary, Gs and Gq/11 secondary, iuphar 18; PTGER4: Gs primary,
   Gi/o secondary, iuphar 343); build_physiology_graph.py line 307-318 (roles from GtoPdb primary/secondary transducer).
   Next: search for GtoPdb definition of primary/secondary transduction (Concise Guide, GtoPdb NAR papers).
2. WebSearch x2 (GtoPdb definition; GproteinDb definition): no GtoPdb help page surfaced; surfaced PMC8728128 (GproteinDb, NAR 2022),
   eLife 74107 (Hauser 2022), PMID 41461581 (Concise Guide 2025/26 GPCRs, PMC13242166, doi 10.1111/bph.70230).
3. PubMed connector full text PMC8728128 (Pandy-Szekeres et al., NAR 2022;50:D518, doi 10.1093/nar/gkab852; full text held, not saved as a file -
   quotes copied here): "GPCR–G protein couplings have a confidence filter that by default restricts the quantitative couplings to those
   supported by a second dataset, while the qualitative (primary versus secondary) couplings in Guide to Pharmacology are instead typically
   supported by multiple literature references." Figure 1 legend: "G protein couplings encompass Guide to Pharmacology (GtP) primary/secondary
   transducers (22) and log(Emax/EC50), pEC50 and Emax values from profiling studies (3–5) and a means thereof. The confidence and coverage of
   quantitative couplings can be adjusted based on counts of supporting datasets (default 2) and standard deviations from basal signal (default 1.4)."
   So GproteinDb treats GtP primary/secondary as qualitative, no definition given in this paper; points to ref 7 (Hauser 2022) for method.
   Next: Europe PMC full-text XML of Concise Guide 2025/26 (PMC13242166) to disk and grep; then Hauser 2022, Inoue 2019, Avet 2022.
4. NOTE: this scratch directory is shared with a sibling pass (hpa_latest_release); my saved pages go in coupling_pages/ from here on
   (the Concise Guide XML was first saved in pages/aee34e1c4494b9e6.txt and copied to coupling_pages/).
5. Europe PMC REST full-text XML of PMC13242166 (Concise Guide to PHARMACOLOGY 2025/26: GPCRs, Alexander et al., Br J Pharmacol 2025;182 Suppl 1:S24-S151,
   doi 10.1111/bph.70230) read with read_public_page.py -> coupling_pages/aee34e1c4494b9e6.txt (sha256 aee34e1c...; plain text in
   coupling_pages/concise_guide_2025_gpcr.plain.txt). FULL TEXT held. Result: the strings "primary transduc", "secondary transduc", "principal transduc"
   occur 0 times; the 2025/26 edition gives no definition and no per-receptor transduction rows. Curator usage shows judgment: orexin comment
   "The primary coupling of orexin receptors to G q/11 proteins is rather speculative and based on the strong activation of phospholipase C, though
   recent studies in recombinant cells also stress the importance of G q/11 [1513]. Coupling of both receptors to G i/o, G s and and G 12/13 has also
   been reported". No coupling sentence for beta2, A1 or EP4 found in this edition.
   Next: Hauser 2022 eLife; IUPHAR-DB/GtoPdb NAR papers (Harmar 2009, Sharman 2011/2013, Pawson 2014); GtoPdb help page via reader.
6. PubMed connector metadata (ABSTRACT ONLY held) PMID 9363896, Daaka, Luttrell, Lefkowitz, Nature 1997;390:88-91, doi 10.1038/36362:
   "although most of the actions of the prototype beta2-adrenergic receptor are mediated through Gs proteins and the cyclic-AMP-dependent protein
   kinase (PKA) system, beta-adrenergic receptors can also couple to Gi proteins ... We show that in HEK293 cells, stimulation of mitogen-activated
   protein (MAP) kinase by the beta2-adrenergic receptor is mediated by the betagamma subunits of pertussis-toxin-sensitive G proteins ... Our results
   demonstrate that a mechanism previously shown to mediate uncoupling of the beta2-adrenergic receptor from Gs and thus heterologous desensitization
   (PKA-mediated receptor phosphorylation), also serves to 'switch' coupling of this receptor from Gs to Gi". NB HEK293 cells, transfected system; readout MAP kinase not cAMP.
   PMID 15802488 Tong et al. FASEB J 2005;19:983-5 doi 10.1096/fj.04-3067fje (ABSTRACT ONLY): mouse heart; "The Gi inhibitor pertussis toxin blocked the
   ISO-induced improvement in postischemic LVDP and infarct size ... support the novel hypothesis that preconditioning involves switching of beta2-AR
   coupling from Gs to Gi."
   PMID 16030021 Lynch et al. JBC 2005 is flagged "Retracted Publication" in PubMed -> NOT USED.
   Next: Friedman 2002 Mol Pharmacol (contests switch); Xiao 1995/1999 and Devic 2001 (cardiomyocytes); Hauser 2022 full text.
7. PubMed connector metadata, ABSTRACTS ONLY held:
   PMID 9915773 Xiao et al. Circ Res 1999;84:43-52 doi 10.1161/01.res.84.1.43 (native mouse ventricular myocytes, WT and TG4): "beta2AR stimulation was also
   ineffective in increasing contractility in WT myocytes. Pertussis toxin (PTX) treatment fully rescued the ICa, [Ca2+]i, and contractile responses to
   beta2AR agonists in both WT and TG4 cells." ... "(1) beta2ARs in murine cardiac myocytes couple to concurrent Gs and Gi signaling, resulting in null
   inotropic response, unless the Gi signaling is inhibited".
   PMID 12975249 Xiao et al. Circulation 2003;108:1633-9 doi 10.1161/01.CIR.0000087595.17277.73 (failing SHR rat cardiomyocytes): "In SHR cardiomyocytes ...
   G(i) proteins and the beta2/beta1 ratio were increased. Disruption of G(i) signaling by pertussis toxin (PTX) enabled beta2- but not beta1-AR to induce
   a full positive inotropic response in SHR myocytes." ; "fenoterol, another beta2-AR agonist, induced a full positive inotropic effect in SHR myocytes
   even in the absence of PTX" (ligand dependence; G-protein abundance dependence).
   PMID 11040034 Zhou 2000 - not about Gi; not used.
   Next: Friedman 2002 (contest), Devic 2001 (PMID 11502890), Hauser 2022 full text, GtoPdb NAR papers.
8. PubMed metadata, ABSTRACTS ONLY: PMID 11502890 Devic, Xiang, Gould, Kobilka, Mol Pharmacol 2001;60:577-83 (no DOI in record; neonatal mouse myocytes from
   KO mice, native receptor levels): "stimulation of the beta(2)AR in beta(1)AR-KO myocytes results in a biphasic effect on contraction rate with an initial
   increase in rate that does not require PKA, followed by a decrease in rate that involves coupling to a pertussis toxin sensitive G protein."
   PMID 12391272 Friedman, Babu, Clark, Mol Pharmacol 2002;62:1094-102 doi 10.1124/mol.62.5.1094 (CONTESTS Daaka; HEK293): "Pertussis toxin pretreatment caused
   only a weak inhibition of epinephrine activation of ERK1/2 in the HEK293 (7-16%) and no inhibition in the PKA(-) cells." "Our results indicate that the
   dominant mechanism of beta(2)AR activation of ERK1/2 does not require PKA phosphorylation of the beta(2)AR, receptor internalization or switching from
   activation of G(s) to G(i)".
9. Europe PMC search lookups saved in coupling_pages (400dbc.., 4156b0.., b977fd.., fb0686..): Hauser 2022 PMID 35302494 PMC9005189 (OA); Avet 2022
   PMID 35302493 PMC9005190 (OA); Harmar 2009 IUPHAR-DB PMID 18948278 PMC2686540 (OA); Inoue 2019 PMID 31160049 PMC6773469 (not OA in Europe PMC).
   (247da8.. was a wrong DOI guess, unrelated paper, ignore.)
   Next: full-text XML of PMC9005189, PMC9005190, PMC2686540 via Europe PMC; Inoue 2019 via PubMed connector full text.
10. PubMed connector FULL TEXT PMC6773469 (Inoue et al., Cell 2019;177:1933, PMID 31160049, doi 10.1016/j.cell.2019.04.044; author manuscript text as PMC
    serves it) saved coupling_pages/inoue2019/PMC6773469_fulltext_pubmed_connector.txt. Quotes:
    - "these databases have issues with mixed quality of G-protein-coupling data as well as the lack of "negative" coupling information ... Moreover, for the
      majority of well-studied receptors, only the primary (i.e., the most prominent) coupling is known, with secondary couplings known only for a minority.
      Yet, this G-protein-coupling information is limited to binary (primary coupling and not stated) or tertiary (primary, secondary couplings, and not
      stated) scoring and fails to provide quantitative data"
    - measure: "an Emax/EC50 value was normalized by the maximum Emax/EC50 value among the 11 Gα chimeras ... relative intrinsic activity, RAi ... base-10
      log-transformed (LogRAi) and used as G-protein-coupling indices"; "we defined positive coupling if any member of the subfamily scored LogRAi ≥ −1 and
      negative coupling if all of the members scored LogRAi < −1"
    - "We defined positives as GtoPdb couplings reported in at least 3 references" (ROC against GtoPdb primary or secondary "defined as binary classifiers").
    - Gs "shows a poorer overlap between the chimeric G-protein-based assay and GtoPdb (Figure 3D)".
    Inoue does not itself label a "primary"/"secondary" transducer; text does not name ADRB2 coupling values, PTGER4 or ADORA1 (those are in Table S1, not in the text held).
    Next: Hauser 2022, Avet 2022, Harmar 2009 XML (background fetch).
11. WebSearch (extended) for GtoPdb field definition: no GtoPdb help page surfaced. Surfaced Nat Commun 2020 "Structural mechanism underlying primary and
    secondary coupling between GPCRs and the Gi/o family" (PMC7308389) - to read.
12. Repo record read: docs/label_source_review.md sections 41-42 (2 Nov 2026, Fable 5.1). Already established there: GtoPdb REST field is two records with boolean
    `secondaryMechanism`; for target 29 (beta2) "Gs `false`, Gi/o `true`"; 2013/14 Concise Guide had a "Principal transduction" row, removed in later
    editions; HRH2 case: flag primary=Gq/11 while curator publications say Gs (9.79 closed with Gs primary) -> the flag is a curator ranking, and was wrong/contested
    at least once; H1: flag attaches to transducer-effector pair. docs/data_sources.md line 17: the table comes from GPCRdb's GPCR-G_protein_couplings.xlsx (GtoPdb
    sheet + biosensor sheets), fetched 14 Oct 2026, sha256 fd3a9e4d...; the workbook is NOT on this container's disk.
    Next: Hauser 2022 XML (fetch running), then fetch files.gpcrdb.org workbook for the three receptors' measured values; GtoPdb REST for targets 29, 18, 343.
13. Europe PMC full-text XML via reader, FULL TEXT held: PMC9005189 Hauser et al. eLife 2022;11:e74107 (PMID 35302494, doi 10.7554/eLife.74107) ->
    coupling_pages/23e4e27e5b08d6da.txt (+ .plain.txt). Quotes:
    - "GtP couplings cover 253 GPCRs and the 4 G protein families. The G protein families have been classified into ‘primary’ and ‘secondary’ transducers
      without quantitative values."
    - "we selected the E max threshold (1.4 standard deviations [SDs] above basal) that gives the best agreement between the Bouvier and Inoue dataset. We
      believe that this is the best possible means to estimate what is correct data ..., as large-scale information about what G proteins and GPCRs couple
      physiologically is not available."
    - "This means that G s and G i/o rarely co-couple to GPCRs and, when they do, they do so with a large difference in their strength of activation."
    - "Future studies would be needed to profile the couplings of natively expressed GPCRs and G proteins across different cell types."
    - "the activity (here log(E max /EC 50 ) values) can vary substantially across G protein family subtypes (Figure 2), this provides cells with a mechanism
      to shift the system bias toward different intracellular signaling pathways. Such system bias can be modulated further through differential expression
      of also the receptors and multiple downstream intracellular effectors"
    - "As an exception, GtP couplings do not require additional support, as they are in most cases supported by multiple independent publications."
    Hauser/GproteinDb define NO primary/secondary of their own in this paper; they carry GtP's labels and separately give log(Emax/EC50) with Emax > 1.4 SD and 2-dataset support.
    Also saved: PMC9005190 Avet 2022 (c1952eea3ecc678c), PMC2686540 Harmar 2009 (d459380e09a1f9b9) - to search.
14. files.gpcrdb.org/GPCR-G_protein_couplings.xlsx read via reader (robots allowed, 200) -> coupling_pages/fd3a9e4d8b7dc5f1.txt, 824,526 bytes,
    sha256 fd3a9e4d8b7dc5f181ae791073a20d0a290cdb3bd37a4acc8554aa24aad3bac7 = identical to the copy docs/data_sources.md pins (fetched 14 Oct 2026). Next: parse for 3 receptors.
15. Workbook parsed (coupling_tools/analyse_xlsx.py, output coupling_tools/analyse_xlsx.out; copy of workbook in coupling_xlsx/). GtoPdb sheet (GPCRdb's copy; INFO sheet:
    "Couplings from the Guide to Pharmacology database. Not imported from this tab, but directly from that database."): 258 receptors with a primary, 103 with a secondary.
    ADRB2: primary Gs (effector "Adenylate cyclase stimulation", PMIDs 9716378|14711933|12106601|6143332), secondary Gi/o (effector "Guanylate cyclase stimulation", PMID 14711933).
    AA1R/ADORA1: primary Gi/o ("Adenylate cyclase inhibition", 7798201|15302686), secondary "Gs, Gq/11" ("Adenylate cyclase stimulation, Phospholipase C stimulation", 15302686).
    PE2R4/PTGER4: primary Gs (9013884), secondary Gi/o ("Other - See Comments"; 12566441|15855407|22002714|22012553).
    GPCRdb's OWN per-dataset "Primary (1') fam" column = top-ranked family by that dataset's measure (columns Rank Gs fam..., "% of 1' family").
    Measured (family value; 0 = no supported coupling/not detected):
      ADRB2  Bouvier-GEMTA log(Emax/EC50): Gs 8.196, Gi/o 0, Gq/11 6.308 -> 1' Gs. Lambert RGB-GDP efficacy: Gs 0.087, Gi/o 0.049 (55.7% of 1'), Gq/11 0.022 -> 1' Gs.
             Martemyanov act. rate: Gs 2.111, Gi/o 0, Gq/11 0.235 -> 1' Gs. Roth-TRUPATH log(Emax/EC50): Gs 6.768, Gi/o 6.630, Gq/11 8.476 (G15) -> 1' Gq/11 (!).
             Inoue-TGFa chimeras (NotUsed sheet; surrogate isoproterenol): GsL 6.67, Golf 6.47, Gi/o all 0, Gq 6.11, G14 6.71.
      ADORA1 Bouvier: Gs 0, Gi/o 6.203, Gq/11 6.611, G12/13 4.921 -> 1' Gq/11 (disagrees with GtoPdb primary Gi/o). Lambert: Gi/o 0.055 only -> Gi/o. Martemyanov: Gi/o 5.388, Gq/11 0.703 -> Gi/o.
             Inoue-TGFa chimeras: GoA 6.77, Gz 6.65, Gi1 5.88, G15 5.63, GsL 4.46.
      PTGER4 Bouvier: Gs 10.468, Gi/o 8.903, Gq/11 8.677, G12/13 8.665 -> 1' Gs. Martemyanov: Gs 1.731, Gi/o 0.096 -> Gs. Inoue-NanoBiT-G: Gs 7.113, Gi/o 7.786, G12/13 8.64 -> 1' G12/13 (!).
             Inoue-TGFa chimeras: GsL 8.67, Gi1 8.36, Gq 6.82.
    Across the workbook (my count; receptors with a GtoPdb primary and a dataset 1'): dataset 1' family is GtoPdb's primary in Bouvier 80/98, Martemyanov 106/113, Lambert 24/27,
    Inoue-NanoBiT 1/8, Roth 3/4. GtoPdb-secondary family measured ABOVE GtoPdb-primary family: Bouvier 8/57 pairs (CLTR1, C5AR1, HRH2, 5HT2C, GHSR, AA1R, GPR39, FFAR2),
    Martemyanov 3/53 (AA2BR, HRH2, GRM5), Lambert 1/13 (HRH2), Inoue-NanoBiT 2/6 (PE2R1, PE2R4), Roth 0/3. Caveat: values across G-protein families come from different
    sensors, so cross-family magnitude comparison within a dataset is itself method-dependent; a 0 can be 'below cut-off'.
    Next: GproteinDb 2024 NAR paper for the definition of its 1' column; fetch2 log (GtoPdb help page, REST).
16. *** GtoPdb's own definition found. https://www.guidetopharmacology.org/helpPage.jsp read with read_public_page.py 2026-12-06T19:43:15Z, HTTP 200 (no login redirect),
    167,867 bytes, sha256 3c9f7318e9265b68186abe96c84a6311bcdf65cdd7714cf0d9fc34ce2ec1ef38 -> coupling_pages/3c9f7318e9265b68.html (plain: gtopdb_helpPage.plain.txt). Verbatim
    (typos are the page's): "Primary/Principal Transduction - The preferred principle receptor signalling pathway or mechanism, where established. This is the mechanism that
    used as the principal signalling activity in order to regulate established physiological function." and (under "More detailed pages") "Secondary Transduction Mechanisms -
    The secondary receptor signalling pathways or mechanisms, where established."
    => defined by physiological role / principal signalling activity as judged by curators; NOT by a measured efficacy/potency; no threshold. No AI-addressed text on the page
    (the one 'AI' hit is the AlphaFold link description).
17. GtoPdb REST API (owner's key via proxy, exception of 28 Oct 2026), 2026-12-06 19:43 UTC, all HTTP 200:
    targets/29/transduction (sha256 6b6da471..., coupling_pages/6b6da47162d3c1a4.txt): Gs family, "Adenylyl cyclase stimulation", secondaryMechanism false, refs 14711933, 9716378,
      6143332, 12106601; Gi/Go family, "Adenylyl cyclase inhibition, Guanylate cyclase stimulation", secondaryMechanism true, refs 14711933, 25298054.
    targets/18/transduction (c3a1c0dd..., c3a1c0dd5dd43799.txt): Gi/Go family, "Adenylyl cyclase inhibition", false, refs 7798201, 15302686; "Gs family, Gq/G11 family",
      "Adenylyl cyclase stimulation, Phospholipase C stimulation", true, ref 15302686.
    targets/343/transduction (429f0f52..., 429f0f527b69005d.txt): Gs family, "Adenylyl cyclase stimulation", false, ref 9013884; Gi/Go family, "Other - See Comments", comment
      "A second EP4 signaling pathway is PI3K dependent via G protein Gi activation.", true, refs 12566441, 15855407, 22002714, 22012553.
    => matches configs/admitted_receptor_g_alpha_coupling.csv roles for all three. (Live beta2 secondary record now has effector 'Adenylyl cyclase inhibition' and ref 25298054 that
    GPCRdb's sheet copy lacks.)
    Also saved: PMC7308389 (Nat Commun 2020) coupling_pages/5d240291393ded2d.txt. Next: search it, Avet 2022, Harmar 2009; GproteinDb 2024 for the 1' definition.
18. FULL TEXT (Europe PMC XML via reader) PMC7308389, Kim HR et al., Nat Commun 2020;11:3160?, PMID 32572026, doi 10.1038/s41467-020-16975-2 (coupling_pages/5d240291393ded2d.txt):
    "The most prominent coupling, which shows the highest coupling efficiency with fast kinetics, is referred to as ‘primary coupling’. The minor coupling, which shows lower
    coupling efficiency and/or slower kinetics, is referred to as ‘secondary coupling’ 11,12. The known primary and secondary GPCR-G protein pairs have been summarized in the
    IUPHAR/BPS Guide to Pharmacology 11 and GPCRdb". Also: "the M2R coupled more efficiently to both Gi3 and GoA than the β2AR, as demonstrated by faster GDP release, with higher
    efficacy (Fig. 1b)" (purified proteins in vitro: compares TWO RECEPTORS on Gi, not Gs vs Gi on one receptor in a cell). Third-party (not curator) definition by efficiency.
    FULL TEXT PMC2686540 Harmar et al. NAR 2009;37:D680 (PMID 18948278; coupling_pages/d459380e09a1f9b9.txt): only "Details of primary and secondary transduction mechanisms are
    given, listing the G proteins involved and the downstream response to receptor activation." - no definition.
    FULL TEXT PMC9005190 Avet et al. eLife 2022 (PMID 35302493, doi 10.7554/eLife.74101; coupling_pages/c1952eea3ecc678c.txt): no primary/secondary definition found; to check overexpression caveat.
19. Avet 2022 full text quotes: "A second potential caveat of EMTA is that, when using heterologously expressed GPCRs and G proteins, some of the responses could result from
    favorable stoichiometries that may not exist under physiological conditions. It follows that such profiling represents the coupling possibilities of a given GPCR and not
    necessarily the coupling that will be observed in all cell types." ; HEK293 cells "endogenously expressed Gα i1, Gα i2, Gα 12, Gα 13, Gα q, Gα 11, Gα 14, and Gαs but not
    Gα oA, Gα oB, Gα z, and Gα 15".
    WebSearch found GproteinDb 2024 = PMC10767870. Next: fetch it (Europe PMC XML), find definition of "primary transducer (1')" per dataset.
20. FULL TEXT (Europe PMC XML via reader) PMC10767870, Pandy-Szekeres et al., "GproteinDb in 2024", NAR 2024;52(D1), PMID 38000391, doi 10.1093/nar/gkad1089
    (coupling_pages/6b7ecd85d5c4a2fb.txt, sha256 6b7ecd85...; plain gproteindb2024.plain.txt). Quotes:
    - "we provide: (i) a G protein family count, (ii) the primary transducer family/subtype (marked 1′), (iii) family rank orders (1′, 2′, 3′ and 4′) and (iv) family/subtype
      percent activity (relative primary transducer)."  => GproteinDb's own primary = rank 1 by the dataset's quantitative parameter.
    - "The GproteinDb row contains a mean across datasets in the family/subtype percent activity sections and use these to calculate consensus family rank orders (for receptors
      with only GtoPdb data this is just 1’ or 2’)."
    - "The primary G protein family is the same for 54 (68%) of 79 GPCR – primary transducer family pairs reported for 66 shared GPCRs in the GtoPdb, Bouvier GEMTA and Martemyanov
      FreeGβγ-Nluc datasets (Figure 4C left). The GtoPdb and Bouvier GEMTA datasets – focusing on E max and EC 50 – have a larger agreement, 85% with each other than to the
      kinetics-based dataset, (Martemyanov FreeGβγ-Nluc) (77% and 71%, respectively)."
    - "these descriptors ... replace the previous common parameter mean log(Emax/EC 50 ) across datasets, which may not be meaningful as the underlying biosensors differ substantially."
    - "Whereas not all complexes will occur biologically, it is difficult to definitely rule out unseen couplings as they depend on many factors e.g. ligand and tissue/cell"
    - cut-offs: Inoue TGFa "log(Emax/EC 50 ) ≥ 7.0"; Lambert RGB-GDP "a cutoff of 0.009 (defined by outlier identification with a false discovery rate of 1%)".
21. PubMed metadata (ABSTRACTS ONLY) for GtoPdb's own secondary-coupling references:
    14711933 Li, De Godoy, Rattan, JPET 2004;308:1111 doi 10.1124/jpet.103.060145 (rat internal anal sphincter, native tissue): "beta(2)-AR activates both G(s)alpha and
      G(i/o)alpha-protein subunits and induces relaxation in the rat IAS via both cAMP/cGMP pathways."
    25298054 Woo, Song, Xiao, Zhu, BJP 2015;172:5444 doi 10.1111/bph.12965 (review; PMC4667850): "β2-adrenoceptor-Gi signalling negates the stimulatory effect of the Gs signalling
      on cardiomyocyte contraction and further exacerbates cardiodepression ... Gi-biased β2-adrenoceptor signalling is a pathogenic pathway in heart failure".
    15302686 Cordeaux, Ijzerman, Hill, BJP 2004;143:705 doi 10.1038/sj.bjp.0705925 (CHO cells expressing human A1; Gs seen only in PTX-treated cells): "CHA ... activated Gi, Gs
      and Gq, but was more efficacious than CPA in activating Gs"; "CPeCA ... was a full agonist, relative to CPA, at Gi and Gs" -> agonist-specific.
    12566441 Fujino, Xu, Regan, JBC 2003;278:12151 doi 10.1074/jbc.M212665200 (HEK cells; EP4 PI3K/ERK): abstract does not name Gi.
22. All sources read; writing the report sections 1-6 now.
23. Report written in full (sections 0-7). Pass complete.

## B. The verifier's report (`fable_1206b/verify_9_80.md`, copied whole)

### Verification of primary_coupling_definition.md (topic 9.80), 6 December 2026

#### Step 1: verbatim checks against saved copies (vtools80/chk.py, whitespace/tag-normalised)
Verbatim in the named saved copy: GtoPdb help page primary and secondary definitions (3c9f7318e9265b68.html);
Concise Guide orexin sentence (aee34e1c4494b9e6.txt); Hauser 2022 "GtP couplings cover 253", "1.4 standard deviations",
"rarely co-couple" (23e4e27e5b08d6da.txt); GproteinDb 2024 "we provide: (i)" and "54 (68%) of 79" (6b7ecd85d5c4a2fb.txt);
Avet 2022 caveat (c1952eea3ecc678c.txt); Kim 2020 "most prominent coupling" (5d240291393ded2d.txt); Inoue 2019
"only the primary (i.e., the most prominent)" (inoue2019/); GtoPdb PTGER4 comment (429f0f527b69005d.txt).
Pending: xlsx INFO sheet quotes, numeric claims, abstracts-only quotes (PubMed), API records, repo CSV match.

#### Step 2: workbook, API records, numeric claims (done)
- Workbook coupling_pages/fd3a9e4d8b7dc5f1.txt is the xlsx (sha256 fd3a9e4d...bac7 recomputed; same hash on docs/data_sources.md line 17). Both INFO-sheet quotes verbatim (read with openpyxl from a copy in vx80/).
- Independent recount (vtools80/recount.py): 8/57 Bouvier, 3/53 Martemyanov, 1/13 Lambert, 2/6 Inoue NanoBiT-G, 0/3 Roth, same receptor lists. Ties (both 0 or equal) 9, 2, 8 are counted as "not above". HRH2 accounts for 3 of the cases and comes from the sheet's HRH2 row (primary Gq/11), which the repo table does not hold (HRH2 Gs primary); the report says so.
- ADRB2/ADORA1/PTGER4 values reproduce (Bouvier, Martemyanov, Lambert, Roth, NanoBiT-G). GtoPdb API saved records match the claim and the repo CSV.
- Concise Guide: the three strings occur 0 times (my count on tag-stripped XML); note "Principal signal transduction involves ..." occurs in adhesion-receptor comments, also undefined. 7.0 and 0.009 cut-offs verbatim in GproteinDb 2024; LogRAi >= -1 verbatim in Inoue 2019.
- Hauser "rarely co-couple": verbatim; the figure legend limits it to class A receptors and couplings supported by two datasets; "in transfected HEK293 cells" is not in that sentence (comes from the datasets' own papers).

#### Step 3: abstracts re-read through the PubMed connector (6 December 2026)
Verbatim in the PubMed abstract: Daaka 1997 (PMID 9363896, doi 10.1038/36362; HEK293, MAP kinase readout confirmed);
Friedman 2002 (PMID 12391272, doi 10.1124/mol.62.5.1094); Xiao 1999 (PMID 9915773, doi 10.1161/01.res.84.1.43; both quotes);
Devic 2001 (PMID 11502890); Xiao 2003 (PMID 12975249, doi 10.1161/01.CIR.0000087595.17277.73; both quotes);
Woo 2015 (PMID 25298054, doi 10.1111/bph.12965); Tong 2005 (PMID 15802488, doi 10.1096/fj.04-3067fje);
Li 2004 (PMID 14711933, doi 10.1124/jpet.103.060145); Cordeaux 2004 (PMID 15302686, doi 10.1038/sj.bjp.0705925).
Lynch 2005 (PMID 16030021, doi 10.1074/jbc.M414316200) carries article type "Retracted Publication": confirmed.
Report-only quotes also checked: Harmar 2009 (d459380e09a1f9b9.txt) verbatim; Hauser "Future studies..." verbatim; GproteinDb 2024
"may not be meaningful..." verbatim; Inoue 2019 three further quotes verbatim; Pandy-Szekeres 2022 (PMID 34570219, doi 10.1093/nar/gkab852)
had no saved copy, re-fetched: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8728128/fullTextXML, HTTP 200, 19:51 UTC,
sha256 802f5b3a..., verify80_pages/802f5b3a451e7d72.txt: verbatim. Kim 2020: the gloss carries citations 11, 12 and the next sentence names GtoPdb (11).
No refusal met; no text addressed to an AI assistant seen.

#### Verdicts (19 findings)
1 GtoPdb primary definition: SUPPORTED (quote verbatim). "as judged by curators" is the pass's inference, the page does not say who judges.
2 GtoPdb secondary definition: SUPPORTED.
3 Concise Guide 2025/26 no definition: SUPPORTED. Nuance: "Principal signal transduction involves ..." occurs in adhesion-receptor comments (undefined), so the regex count of 0 is literal.
4 GPCRdb carries GtoPdb labels without values: SUPPORTED; repo CSV matches for ADRB2, ADORA1, PTGER4 (HRH2 differs, per 9.79, as the report says).
5 GproteinDb own rank-1: SUPPORTED.
6 Thresholds: SUPPORTED (1.4 SD, two-dataset support, 7.0, 0.009, LogRAi >= -1 all verbatim).
7 54 (68%) of 79: SUPPORTED.
8 Workbook counts: SUPPORTED, reproduced independently. Qualification: HRH2 is 3 of the 14 cases and rests on a sheet row the project already treats as wrong; without it 7/57, 2/53, 0/13. Ties count as "not above".
9 Gs with Gi/o gap: SUPPORTED WITH QUALIFICATION. Sentence verbatim; its figure covers class A receptors and couplings supported by two datasets; "HEK293" is not in that passage.
10 Avet caveat: SUPPORTED.
11 Third-party gloss (Kim 2020, Inoue 2019): SUPPORTED.
12 Daaka 1997: SUPPORTED (abstract only).
13 Friedman 2002 contests; Lynch retracted: SUPPORTED (abstract only).
14 Xiao 1999: SUPPORTED (abstract only). The "no cAMP reversal shown" part is an absence statement resting on abstracts.
15 Devic 2001: PARTLY SUPPORTED. Quote verbatim. The abstract says biphasic (increase then decrease) and "a pertussis toxin sensitive G protein"; it does not say the rate falls below baseline, does not name Gi, and does not say "native receptor levels" (neonatal cultures from beta1-knockout mice). "Reverse the direction" and "at native receptor levels" go beyond the abstract.
16 Xiao 2003: SUPPORTED (abstract only; an association in failing SHR rat myocytes, plus an agonist difference).
17 GtoPdb live records: SUPPORTED (saved API records; match repo CSV and the workbook's GtoPdb sheet).
18 Measured datasets for the three receptors: SUPPORTED, values reproduced.

#### The reading for the owner (sections 5-6)
Stays within the sources with three exceptions:
(a) Section 6 point 1, "keeps the cAMP sign that every source in section 4 gives as primary": not so for PTGER4 in Inoue NanoBiT-G (Gi/o 7.79 above Gs 7.11; rank 1 G12/13), which the report's own section 4 states. Should read "GtoPdb and every measured dataset except Inoue NanoBiT-G for PTGER4".
(b) Section 3 summary "in one preparation later reverses": see verdict 15.
(c) Section 5 "measured in transfected HEK293 cells" for GproteinDb's rank as a whole: confirmed from held text for Bouvier (Avet 2022) and Inoue 2019; not stated in GproteinDb 2024's text and not checked for Martemyanov, Lambert, Roth.
The central conclusion (not true by definition as a strength statement; true by construction only for GproteinDb's own rank; true in most but not all measured pairs; native-cell evidence is functional cancellation on abstracts only, no cAMP sign reversal shown) follows from the sources.

## C. Assembly of the record (Fable 5.2, 6 December 2026)

C1. Read the pass's report, its progress log and the verifier's report in the scratch directory. Read two house-style records (hpa_per_cluster_file_licence_2026-12-04.md, r_rules_serotonin_peptides_grouping_2026-12-02.md). Listed the saved copies under data/raw/public_pages/fable_2026-12-06/primary_coupling_9_80/ (coupling_pages, coupling_tools, coupling_xlsx, verify80_pages, vtools80): present. Next: check docs/references.bib for each cited work by DOI and PMID.
C2. docs/references.bib (worktree land-1204) checked by PMID and DOI fragment for 19 works. Held: PMID 41461581 / doi 10.1111/bph.70230 as alexander2025conciseguidegpcr. Not held (0 matches by PMID and by DOI): 18948278, 31160049, 35302494, 34570219, 32572026, 38000391, 35302493, 9363896, 12391272, 16030021, 9915773, 11502890, 12975249, 25298054, 15802488, 14711933, 15302686, 12566441. Next: PubMed connector metadata for the 18, then Europe PMC confirmation.
C3. PubMed connector metadata read for the 18 PMIDs (two calls, 6 December 2026): fields taken for the bib entries. Checks made on the way: Lynch 2005 (16030021) carries article type "Retracted Publication"; Devic 2001 (11502890) has no DOI in the PubMed record; Xiao 1999's abstract holds "The PTX-rescued murine cardiac beta2AR response is mediated by cAMP-dependent mechanisms"; Daaka 1997's abstract also says the PKA-site mutant "can activate adenylyl cyclase, the enzyme that generates cAMP, but not MAP kinase"; Devic's abstract reads as the verifier says (biphasic; "a pertussis toxin sensitive G protein"; no baseline, no Gi by name, no statement on receptor levels). Next: Europe PMC confirmation of the fields.
C4. Checks on the saved copies before writing: Hauser 2022 plain text (coupling_pages/23e4e27e5b08d6da.plain.txt) holds the Gs/Gi/o sentence after "The G s and G i/o families have an inverse correlation in all of the overall, coupling/noncoupling, and activation level comparisons (darkest red in Figure 5A and C-D )", and the Figure 5 legend holds "( A, C-D ) All G protein couplings are for class A GPCRs and supported by two datasets (Bouvier or Inoue group or Guide to Pharmacology)": the verifier's scope confirmed. Workbook copy coupling_xlsx/GPCR-G_protein_couplings.xlsx sha256 recomputed fd3a9e4d8b7dc5f181ae791073a20d0a290cdb3bd37a4acc8554aa24aad3bac7. Its GtoPdb sheet row for HRH2: primary Gq/11, secondary Gs (one secondary family), so HRH2 is one pair in each dataset that counts it; the verifier's without-HRH2 counts (7/57, 2/53, 0/13) keep the denominators, and with HRH2's pair also taken out of the denominators they are 7/56, 2/52, 0/12. Row 9.80 of docs/open_decisions.md read for options (a)-(c). Next: write the record; Europe PMC confirmations running (one request at a time through experiments/read_public_page.py, saved in primary_coupling_definition_2026-12-06_epmc_confirm/ beside the record).
C5. Reran the verifier's vtools80/recount.py on the moved workbook copy (python -I): Bouvier 8/57 (ties 9), Inoue NanoBiT-G 2/6 (ties 0), Lambert 1/13 (ties 2), Martemyanov 3/53 (ties 8), Roth 0/3 (ties 0); same receptor lists as the report. The output names the two families of each pair: of the 14 pairs with the secondary above the primary, one is a Gs with Gi/o pair (PE2R4/PTGER4 in Inoue NanoBiT-G, Gi/o 7.786 above Gs 7.113); the rest involve Gq/11 or G12/13 (Bouvier: CLTR1 Gi/o>Gq/11, C5AR1 Gq/11>Gi/o, HRH2 Gs>Gq/11, 5HT2C Gi/o>Gq/11, GHSR G12/13>Gq/11, AA1R Gq/11>Gi/o, GPR39 G12/13>Gq/11, FFAR2 Gi/o>Gq/11; Martemyanov: AA2BR Gq/11>Gs, HRH2 Gs>Gq/11, GRM5 Gi/o>Gq/11; Lambert: HRH2 Gs>Gq/11; NanoBiT-G: PE2R1 Gi/o>Gq/11). Next: write the record.
C6. Quotation checks for the record against the moved saved copies (tag- and whitespace-normalised): GproteinDb 2024 (1′ sentence, 54 (68%) of 79, 85%/77%/71%, ≥ 7.0, 'may not be meaningful'), Hauser 2022 (inverse-correlation sentence, Figure 5 legend scope, 'without quantitative values'), Inoue 2019 (three quotes), Avet 2022 (stoichiometries caveat; 'HEK293 cells that endogenously expressed Gα i1 , ... and Gαs but not Gα oA , ...'): all present. Kim 2020: the saved copy reads 'than the β 2 AR' (spaces from the XML), and the record's quotation was set to that spelling.
C7. Europe PMC confirmation of the 18 works (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:<pmid> AND SRC:MED, resultType=core, read one at a time with experiments/read_public_page.py, 6 December 2026 20:04-20:12 UTC, all HTTP 200, saved with address, time and SHA-256 in primary_coupling_definition_2026-12-06_epmc_confirm/ beside the record). Journal, year, volume, issue, pages, DOI, PMCID and first authors agree with PubMed for all 18. Differences recorded: Europe PMC gives eLife article numbers e74107 and e74101 as pages where PubMed gives none; Europe PMC lists Fujino 2003's authors as 'Fujino H, Xu W, Xu W, Regan JW' (Xu W twice) where PubMed lists three (the entry follows PubMed and its note records the difference); Devic 2001 has no DOI in either index; Lynch 2005 is 'Retracted Publication' in both. Next: write the .bib (18 entries; alexander2025conciseguidegpcr is already held).
C8. Record written (sections 0-7), with the verifier's six corrections listed in section 0.3 and applied in the sections named there. Additions by the assembly, each marked in the record: the tie counts per dataset and the families of the 14 pairs (from the rerun of vtools80/recount.py, C5); the without-HRH2 counts with the denominators also reduced (7/56, 2/52, 0/12); Inoue 2019's abstract sentence naming HEK293 cells and Avet 2022's sentence on HEK293 cells' endogenous G alpha subunits (for correction V3); Xiao 1999's sentence on cAMP-dependent mechanisms placed with its abstract; Fujino 2003 cited in section 3.5 for what its abstract does and does not say. The pass's "in one preparation later reverses" and "receptors at native levels" are withdrawn in section 3.3.
C9. Bibliography written: primary_coupling_definition_2026-12-06.bib, 18 entries (harmar2009iuphardb, inoue2019illuminating, hauser2022common, pandyszekeres2022gproteindb, kim2020structural, pandyszekeres2024gproteindb, avet2022effector, daaka1997switching, friedman2002beta2, lynch2005rnasilencing, xiao1999coupling, devic2001beta, xiao2003enhanced, woo2015biased, tong2005role, li2004role, cordeaux2004coupling, fujino2003prostaglandin). None of the keys exists in docs/references.bib; each is cited once in the record. lynch2005rnasilencing is entered as retracted and excluded, since the record names it. The other PubMed identifiers in section 4.1's table are GtoPdb's reference numbers, not works the record cites, and have no entries.
C10. Checks on the finished files: the word the wording rule excludes occurs in the record 0 times and in the .bib once, inside the title of Woo et al. 2015; the Avet 2022 quotation on HEK293 cells was reset to the saved copy's spacing; one serial comma removed from a table header. The repository was not edited.

6 December 2026: the record primary_coupling_definition_2026-12-06.md was assembled from the logs above (parts A and B) on this date, on Fable 5.2.

## Part D. Findings of the verification of the record, applied (6 December 2026, Fable 5.2)

D1. Read the verifier's findings on the record (verify_9_80.md and verify_9_80.md.progress.md beside this file): seven on the record, two on the .bib, nothing withdrawn. Each was checked against the saved copies under data/raw/public_pages/fable_2026-12-06/primary_coupling_9_80/ before it was applied. No page was fetched. Next: the Inoue scope.
D2. Inoue 2019, saved full text (coupling_pages/inoue2019/PMC6773469_fulltext_pubmed_connector.txt): the abstract sentence is not in the saved copy (the string "and complemented" occurs 0 times), so it rests on the PubMed connector's abstract. The methods paragraph headed "NanoBiT-G-protein dissociation assay" names no cell line. HEK293 cells are named in the general transfection paragraph ("Typically, HEK293 cells were seeded in a 6-well culture plate") and for one NanoBiT experiment on designer receptors ("expressed together with NanoBiT-G_12_ (in combination with Sm-Gγ_t1_) in the parental HEK293 cells"). Finding confirmed: the abstract's HEK293 statement covers the TGF-alpha shedding assay; the cell system of the NanoBiT-G dataset is an inference. Applied in sections 2.2, 5 (second row), 6 (point 2) and 7. Next: the quotation marks and markup.
D3. Quotations against the saved copies: 23e4e27e5b08d6da.txt has "‘primary’ and ‘secondary’ transducers" (Hauser 2022); 5d240291393ded2d.txt has "‘primary coupling’" and "‘secondary coupling’" (Kim 2020); the Inoue copy has "an E_max_/EC_50_ value was normalized by the maximum E_max_/EC_50_ value among the 11 Gα chimeras"; 429f0f527b69005d.txt has "A second EP<sub>4</sub> signaling pathway is PI3K dependent via G protein G<sub>i</sub> activation." and c3a1c0dd5dd43799.txt has "G<sub>s</sub> family, G<sub>q</sub>/G<sub>11</sub> family". Finding confirmed; the marks and markup were restored in the record (sections 1.3, 2.2, 4.1) and in the notes of hauser2022common and kim2020structural, and the paragraph on quotations now says the copies' marks and markup are kept. The Inoue quotation was cut before its ellipsis so that it is one continuous string. Next: Kim's citations.
D4. Kim 2020, saved copy: the gloss carries references CR11 and CR12, which the reference list gives as Harding et al. 2018 (GtoPdb, Nucleic Acids Res 46:D1091) and Inoue et al. 2019 (Cell 177:1933). Finding confirmed; section 1.3 and section 5 (fourth row) now say the gloss cites both and is not independent of Inoue's. Harding 2018 was not read and is named only as Kim's reference, so it has no bibliography entry.
D5. Curation statements for the inference of section 1.1: Harmar 2009, d459380e09a1f9b9.txt, "the data are provided through manual curation of the primary literature by a network of over 60 subcommittees of NC-IUPHAR"; Hauser 2022, 23e4e27e5b08d6da.txt, "contains reference data from expert curation of literature". Both found in the saved copies and quoted in section 1.1 in place of the reference to section 1.2.
D6. Saved files without a .json file beside them: inoue2019/PMC6773469_fulltext_pubmed_connector.txt and the *.plain.txt files (listed with find). Finding confirmed; the Status paragraph now says which files have an address, time and SHA-256 and that abstract-only quotations have no saved copy.
D7. Section 5, last row: "more so where Gi proteins are increased" replaced by section 3.6's wording ("also in failing rat myocytes, where Gi proteins are increased"). Section 6, point 3: the comma before the last alternative removed.
D8. Bibliography: the Europe PMC record for PMID 31160049 (in primary_coupling_definition_2026-12-06_epmc_confirm/) has the author string "Inoue A, Raimondi F, Kadji FMN, Singh G, Kishi T, Uwamizu A, Ono Y, Shinjo Y, Ishida S, Arang N, Kawakami K, Gutkind JS, Aoki J, Russell RB, Russell RB." (15 names, the last one twice) against PubMed's 14. Finding confirmed; line C7 above named only Fujino 2003 and is corrected by this line. The note of inoue2019illuminating now records the difference and scopes its HEK293 statement to the shedding assay. No entry was added or removed (18).
D9. The record gained section 0.4, which lists the seven findings (W1 to W7) and where each is applied. No finding was judged wrong. Checks after the edits: the word the wording rule excludes occurs 0 times in the record; no prose line is longer than 120 characters; the repository was not edited.

6 December 2026: the record primary_coupling_definition_2026-12-06.md was assembled from the logs above (parts A to C) on this date and revised with the findings of part D the same day, on Fable 5.2.

## Part E. Second application pass on the verifier's fixes (6 December 2026)

Model: Fable 5.2 (claude-fable-5-2). No fallback notice was received. This pass read part D first and found every fix of verify_9_80.md already in the record and the .bib; it confirmed each against the saved copy or the PubMed connector and made two small edits to the record (E6 and E3 below). The .bib and the repository were not edited. No page was fetched. No text addressed to an AI assistant was met (the PubMed connector's attribution notice is the connector's own term of use).

E-E1. In place (sections 2.2, 5 second row, 6 point 2, 7). Confirmed: PubMed abstract of PMID 31160049 (connector, doi 10.1016/j.cell.2019.04.044), "a transforming growth factor-α (TGF-α) shedding response in HEK293 cells lacking endogenous G_q/11_ and G_12/13_ proteins, and complemented G-protein-coupling profiles through a NanoBiT-G-protein dissociation assay"; saved full text coupling_pages/inoue2019/PMC6773469_fulltext_pubmed_connector.txt: "and complemented" 0 times; the paragraph "NanoBiT-G-protein dissociation assay Plasmid transfection was performed in a 6-well plate ..." names no cell line; "Typically, HEK293 cells were seeded in a 6-well culture plate" once; "expressed together with NanoBiT-G_12_ (in combination with Sm-Gγ_t1_) in the parental HEK293 cells" once. No full-text sentence names the cells of the NanoBiT-G dataset, so the record's inference wording stands.
E-E2. In place by the verifier's first alternative (marks and markup restored, the paragraph above section 0 says the copies' marks and markup are kept); no normalisation sentence was added since nothing is normalised now. Confirmed: 23e4e27e5b08d6da.txt "classified into ‘primary’ and ‘secondary’ transducers without quantitative values"; 5d240291393ded2d.txt "is referred to as ‘primary coupling’" and "‘secondary coupling’"; Inoue copy "an E_max_/EC_50_ value was normalized by the maximum E_max_/EC_50_ value among the 11 Gα chimeras"; 429f0f527b69005d.txt "A second EP<sub>4</sub> signaling pathway is PI3K dependent via G protein G<sub>i</sub> activation."; c3a1c0dd5dd43799.txt "G<sub>s</sub> family, G<sub>q</sub>/G<sub>11</sub> family". Each once.
E-E3. In place (Status). Files listed again: the connector full text and the *.plain.txt files have no .json beside them, and nor does coupling_xlsx/GPCR-G_protein_couplings.xlsx (its SHA-256 is in the record, section 2.1). EDIT: the Status sentence now also names the workbook's copy in coupling_xlsx/.
E-E4. In place (section 1.3; section 5 fourth row). Confirmed: 5d240291393ded2d.txt, the gloss ends with xref CR11 and CR12; reference list "11. Harding SD, et al. The IUPHAR/BPS Guide to PHARMACOLOGY in 2018 ... Nucleic Acids Res. 2018;46:D1091–D1106" and "12. Inoue A, et al. Illuminating G-protein-coupling selectivity of GPCRs. Cell. 2019;177:1933–1947.e1925"; the next sentence carries CR11 alone.
E-E5. In place (section 1.1). Confirmed: d459380e09a1f9b9.txt "the data are provided through manual curation of the primary literature by a network of over 60 subcommittees of NC-IUPHAR" once; 23e4e27e5b08d6da.txt "contains reference data from expert curation of literature" once.
E-E6. EDIT, section 5 last row: "also in failing rat myocytes, where Gi proteins are increased, and differently by agonist, and a later" set to "also in failing rat myocytes where Gi proteins are increased and differently by agonist, and a later" (the verifier's wording; the two commas read as a list). Confirmed: PubMed abstract of PMID 12975249 (connector, doi 10.1161/01.CIR.0000087595.17277.73), "In SHR cardiomyocytes, either beta-AR subtype-mediated inotropic effect was markedly diminished, whereas G(i) proteins and the beta2/beta1 ratio were increased. Disruption of G(i) signaling by pertussis toxin (PTX) enabled beta2- but not beta1-AR to induce a full positive inotropic response in SHR myocytes"; no comparison of degree with mouse cells.
E-E7. In place (section 6 point 3: "options (b) or (c) or a treatment per cell class"). A style point, no source.
E-B1. In place in the .bib (note of inoue2019illuminating: 'The author list follows PubMed (14 authors); Europe PMC's record lists "Russell RB" twice.'). Confirmed: PubMed connector lists 14 authors ending Russell RB; primary_coupling_definition_2026-12-06_epmc_confirm/473a4dffb14e6943.txt authorString ends "Aoki J, Russell RB, Russell RB."
E-B2. In place in the .bib (hauser2022common and kim2020structural notes carry ‘ ’). Sources as E-E2.
Checks after the edits: the excluded word 0 times in the record; no prose line over 120 characters. Rows 9.80 and 9.79 content and the reading of sections 5 and 6 unchanged. Not stopped.
