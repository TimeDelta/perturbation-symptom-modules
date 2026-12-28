# Progress log: A7 readmission bar applied to 37 genes (Fable pass, started 28 December 2026 UTC)

Method per gene: PubMed connector search (gene symbol with hyperactivity / impulsivity / disinhibition / attention / memory terms),
abstracts read through the connector's metadata tool, full text through its PMC full-text tool where needed. Second source
where PubMed gives nothing: Consensus search or Europe PMC. Quotes are copied from the tool output and saved under pages/.

Step 0 (20:02 UTC): no predecessor log in this directory. Crosswalk rows read from commit ef8071eb
(`git show ef8071eb:docs/symptom_crosswalk_fine.csv`): the hyperactivity row has an empty phenotype-name cell, as the brief says.
Next: AARS1.
Step 1: wrote epmc.py (Europe PMC REST, 1 req/s). Ran q1 (gene in title AND hyperactiv*/impulsiv*/disinhibit*/hypersexual*/gambling in title or abstract) for all 37; raw JSON in pages/*_q1_*.json, extracts in q1/. Zero title hits: AARS1 ATP6V1A CTSH DHDDS DNM1 GNE HERC2 IVD NAA60 POLD1 SLC13A5 SLC38A3 SYNJ1 -> need wider q2. Next: read q1 extracts gene by gene, AARS1 first.
Step 2: read q1 extracts for ABCD1, ATP1A2, ATP1A3, CACNA1A, CACNA1B, CYP27A1, GALC, GALT, HCN1, KMT2B.
- ABCD1: hyperactivity as feature of childhood cerebral ALD (PMID 34499753, 37426867, 31241695); disinhibition/impulsivity/hypersexuality in adult-onset ALD (PMID 10453801; 42966968; 29390592). All via disease.
- ATP1A2: Moseley 2007 (PMID 17234593, pages/ATP1A2_moseley_*.json): alpha2 het mice REDUCED locomotor activity -> no hyperactivity tie. PMID 29610157 only ADHD history.
- ATP1A3: Atp1a3 mutant mice hyperactive (PMID 20850480; 39111836; 17234593 alpha3 het increased locomotor activity). Gene-level.
- CACNA1A: PMID 34127816 impulsivity + inattention, human deletions and PV-Cre Cacna1a mice. Gene-level. Hyperactivity: only Drosophila cac (family orthologue), need q2.
- CACNA1B: Cav2.2 KO hyperactive (PMID 12890773, 42426132). Gene-level.
- CYP27A1: ADHD-as-diagnosis reports (39967585, 20414172, 41064050); one bvFTD-like case with disinhibition (36959818).
- GALC: only ADHD as a whole (40391866). GALT: mouse model hyperactivity (39894675) - read full abstract next. HCN1: nothing behavioural. KMT2B: ADHD only (GeneReviews 29697234; 38425714).
Next: q2 (gene in abstract) for the zero-hit and weak genes.
Step 3: q2 (gene in abstract) read for AARS1, ATP6V1A, CACNA1A, DNM1, GALC, HCN1, HERC2, IVD, KMT2B, SYNJ1; zero hits again for CTSH DHDDS GNE NAA60 POLD1 SLC13A5 SLC38A3.
- AARS1: nothing (Europe PMC q1,q2; PubMed connector search 8 hits all irrelevant: AAR/K-AARS acronyms). No literature found.
- ATP6V1A: only ATP6V1B2 mouse (another subunit; not usable, no analogy). - DNM1, HERC2, SYNJ1, HCN1: nothing behavioural. IVD: one ASD case. KMT2B: ADHD as diagnosis only.
- GALC: PMID 32661301 variants associated with ADHD as diagnosis (adjacent); PMID 40391866 same. 
- GALT: PMID 39894675 full abstract read (pages/GALT_GALC_full_*.json): GalT-KO mice "anxiety driven hyperactivity". PMID 31627760 systematic review: attention, memory impaired in classical galactosemia (via disease).
- CACNA1A hyperactivity: only one EA2 child (PMID 19864665, hedged "possibly").
Next: read q1 for NSD1, OCRL, OTC, PANK2, PIK3CA, POLE, PTEN.
Step 4: q1 read for NSD1, OCRL, OTC, PANK2, POLE.
- NSD1: Sotos syndrome: impulsivity and activity raised (PMID 26418839), hyperactivity (38673476, 38434199). Via disease.
- OCRL: q1 nothing behavioural -> targeted Lowe syndrome behaviour search next. - POLE: nothing.
- OTC: ADHD as diagnosis (GeneReviews 24006547; 20406775); one case with "impulsive behavior" (36827025). 
- PANK2: one PKAN patient "hyperactivity, disinhibition, and euphoria" (15390030); ADHD dx case (37139068). Look for PKAN impulsivity in reviews.
Next: PTEN, PIK3CA targeted; OCRL, PANK2 targeted.
Step 5: PTEN and PIK3CA targeted (pages/PTEN_q3_*, PTEN_q4_*, PIK3CA_q3_*).
- PTEN: PMID 31594918 (Busch 2019) PTEN mutations -> "attention, impulsivity" profile: gene-level, human. Hyperactivity: NS-Pten KO "more active in the open field" (24795561); Pten mutant mice "Increased spontaneous locomotor activity" read by authors as anxiety (17706614). Word hyperactivity not used for behaviour.
- PIK3CA: nothing behavioural in q1/q3. Check PMID 33431926 abstract.
Next: SCN1A, SCN3A, SCN8A, SLC1A2, SLC2A1, SMPD1, UBE3A.
Step 6: q1 read for SCN1A, SCN3A, SCN8A.
- SCN1A: Scn1a+/- mice hyperactivity: PMID 36240579 ("pronounced hyperactivity"), 35013317, 37812819. Gene-level. Impulsivity not seen in first 25; check.
- SCN3A: nothing behavioural (only Nav1.3 channel 'hyperactivity'). 
- SCN8A: Scn8a RL/+ mice hyperactivity (33658654; 35153788). Gene-level. Human reports ADHD as diagnosis (16236810, 32853054).
Next: SLC1A2, SLC2A1, SMPD1, UBE3A.
Step 7: q1 read for SLC1A2, SLC2A1, SMPD1, UBE3A; SCN1A impulsivity search (pages/SCN1A_imp_*).
- SLC1A2: PMID 34166912 GLT1-reduced mice "hyperactivity, impulsivity and impaired memory"; PMID 36543780 SLC1A2 variant knock-in mice "hyperactive phenotype". Gene-level, both constructs.
- SLC2A1: ADHD as diagnosis only so far (42509908, 38803061). Targeted search next.
- SMPD1: nothing behavioural; ADHD association as diagnosis (32661301).
- UBE3A: Angelman syndrome "hyperactivity" (16027444, 35225435) via disease. Check mouse activity direction.
- SCN1A impulsivity: Dravet syndrome caregivers/patients (39067307, 36495797, 24412860). Via disease.
Next: targeted UBE3A mice, GLUT1, Lowe, PKAN, CTX, PIK3CA 33431926.
Step 8: targeted searches (pages/UBE3A_mice_*, SLC2A1_q3_*, OCRL_q3_*, PANK2_q3_*, PIK3CA_PANK2_full_*).
- UBE3A: maternal Ube3a-deficient mice show HYPOactivity (36139390; gain-of-function Q588E also hypoactivity 40097479) while Angelman syndrome descriptions list hyperactivity -> sources disagree -> contested (hyperactivity).
- SLC2A1: one GLUT1-DS case with hyperactivity (34674205), ADHD dx cases. Thin, via disease.
- OCRL: Lowe syndrome maladaptive behaviours = tantrums, stubbornness, stereotypy (8599350, 8488875); no hyperactivity/impulsivity named.
- PANK2: case reports only: "impulsivity, and disinhibition" (31738088), "hyperactivity, disinhibition, and euphoria" (15390030). Via disease.
- PIK3CA: Pik3ca+/- mice "no obvious behavioral abnormalities" (33431926). No tie.
Next: full-text search (q5) for zero-hit genes; then write sections.
Step 9: q5 full-text search (open-access subset) for genes with nothing; wrote ft.py (Europe PMC fullTextXML, saved pages/PMC*_fulltext.xml).
- HCN1: PMID 35972069 (eLife 2022, PMC9481245 full text): "Hcn1 GD/+ and Hcn1 MI/+ animals showed locomotor hyperactivity in the open field". Gene-level.
- SLC13A5: PMID 40208862 (PLoS Biol 2025, PMC12047791 full text): zebrafish slc13a5 mutants "hyperactive"; PMID 41712282 (JCI 2026, PMC13078891): "decrease in hyperactivity during the sleep cycles" after AAV9/SLC13A5 - need to confirm model. 
- DNM1 (PMC7986544): only neuronal-network 'hyperactivity', none behavioural. HERC2 (PMC5302898): Herc2+/530 mice, abstract: "impaired motor synchronization"; hyperactivity only as an Angelman feature. OCRL temper outbursts (PMC6851695): impulsivity only as a definition of executive function. KMT2B (PMC7296679), IVD (PMC4750580), SCN3A (PMC12916406), SLC13A5 (PMC10492862): ADHD as diagnosis or nothing.
Next: targeted CYP27A1/CTX, SYNJ1, ATP6V1A, DHDDS, SLC38A3, NAA60, then PubMed second-source searches; then write sections.
Step 10: second-source PubMed connector searches ([tiab]) for ATP6V1A, CTSH, DHDDS, DNM1, GNE, HERC2, IVD, NAA60, POLD1/POLE, SLC38A3, SYNJ1, SCN3A, SMPD1, GALC, PIK3CA, OCRL, KMT2B: nothing new (abstracts read: pages/pubmed_second_source_1_*, _2_*; all acronym noise, ADHD-as-diagnosis, or other genes).
- CYP27A1 targeted (pages/CYP27A1_q3_*): same three reports. SYNJ1 targeted: nothing behavioural.
- SLC13A5 JCI 2026 (PMC13078891) confirmed Slc13a5-KO mouse; "hyperactivity during the sleep cycles".
- ATP1A3 impulsivity: PMID 25523819 (D801N knock-in, "abnormal impulsivity, memory"; direction not in abstract); Myshkin "increased activity, risk-taking behavior" (24342563), "hyperambulation" (22520507).
Next: check 25523819 full text for direction; GalT mouse original paper; then write all sections.
Step 11: publisher page for PMID 25523819 (https://doi.org/10.1111/epi.12878 -> onlinelibrary.wiley.com) answered 403 to experiments/read_public_page.py at 2026-12-28T20:18:51Z: refusal respected; no PMCID in Europe PMC. GalT mouse search (pages/GALT_mouse_*): PMID 31604675 lists the GalT-/- phenotype without hyperactivity. Next: write sections 1-12.
Step 12: wrote report.md sections 1-12 (AARS1..GALC). Next: sections 13-25.
Step 13: wrote sections 13-25 (GALT..POLD1). Next: sections 26-37, table, counts.
Step 14: GALT full text read (PMC11788002): GalT-KO 'more active than the WT mice, with significantly greater distance moved in the open field arena'. GALT section rewritten as gene-level tie. PMC7359313 (sphingolipid ADHD paper) full text: GALC/SMPD1 only at diagnosis level. Next: sections 26-37.
Step 15: wrote sections 26-37 (POLE..UBE3A). Next: summary table, counts, owner questions; then verify quotes mechanically against saved pages.
Step 16: wrote table, counts, owner questions, assumptions. check_quotes.py: quoted passages verified against saved pages. Report complete at report.md. Remaining: none (handback).
