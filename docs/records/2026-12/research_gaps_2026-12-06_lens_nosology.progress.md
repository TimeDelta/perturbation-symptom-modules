# Progress log: lens "nosology" (Fable research pass, 6 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The working log of the nosology lens
> (`research_gaps_2026-12-06_lens_nosology.md`), Fable 5.2 throughout. The filing note of
> `research_gaps_2026-12-06.md` gives the models of the whole pass, its checks and where each scratch path named here
> is filed.

Model: claude-fable-5-2. No fallback notice at start. Repository not edited.
Saved copies: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_nosology/

## Step 0 (start)
- Read profile.md sections 5 to 11 and the orchestrator's profile summary. docs/references.bib holds no entry on RDoC, HiTOP or nosology frameworks (grep).
- Next: PubMed searches for (a) HiTOP limits and clinical utility, (b) RDoC critique and what is missing, (c) network approach challenges, (d) biotypes and replication, (e) validators of a nosology and treatment utility, (f) symptom-level pharmacology and transdiagnostic treatment, (g) genetics-informed nosology.

## Step 1: PubMed searches (connector), 6 Dec 2026
- Nine queries run (HiTOP utility/limits; RDoC progress/critique; nosology validators; network approach challenges; biotypes replication; symptom-specific compound effects [1 hit only, query too narrow, to be repeated]; cross-disorder genetics and nosology; heterogeneity/comorbidity; transdiagnostic reviews).
- Metadata for 79 records saved: pages_nosology/pubmed_meta_batch1.json to batch4.json (abstracts only so far). Helper: gaps/meta.sh.
- Candidates for full text: Kotov 2022 (PMID 35650658), HiTOP treatment selection 2025 (PMC12605141), HiTOP neurobiology review 2024 (PMC11529694), Cuthbert 2022 RDoC (PMC9187047), brain-based subtyping review 2023 (PMC10038896), McNally/Bringmann? 2021 network controversies (PMID 33228401), Fusar-Poli 2019 transdiagnostic review (PMC6502428), Allsopp 2019 (PMID 31279246), Beijers 2019 (PMID 30824865), Grotzinger 2026 Nature 14 disorders (PMC12779569), Andreassen 2023 (PMC9840515), Waszczuk 2020 (PMC6980897).
- Next: further searches (symptom-level treatment effects, pharmacology and HiTOP/RDoC, validators and clinical utility, symptom-level genetics, mechanism-based classification), then full texts.

## Step 2: second round of searches and first full texts
- Six more PubMed queries; metadata saved as pubmed_meta_batch5.json and batch6.json (abstracts).
- Full texts read through the PubMed connector and saved in pages_nosology/ (PMCID.txt, each with a source header):
  - PMC12605141 (PMID 41234426, HiTOP and treatment selection, Front Psychiatry 2025): scoping review; "exactly which factors, and how to leverage them, and for which disorders and treatments, cannot yet be determined by the existing literature"; "the field is still in its infancy and definite conclusions cannot be drawn". Review covers CBT for internalizing only; no pharmacological moderators reviewed.
  - PMC11529694 (PMID 39480338, DeYoung et al. 2024, J Psychopathol Clin Sci): "HiTOP is a descriptive system that classifies clinical phenomena without specifying their etiology or mechanisms"; causal designs "using pharmacology, neurostimulation, or psychotherapy are needed"; manipulations such as "gene knock-outs" "often affect a range of behaviors".
  - PMC9187047 (PMID 35692384, Cuthbert 2022): returned inline; quotes kept in PMC9187047_quotes.txt. Granularity "is not obvious"; integration across units "in some respects aspirational".
  - PMC10038896 (PMID 36841702, Brucar et al. 2023, Biol Psychiatry): of brain-based subtyping studies, differential treatment response by subtype assessed in 0%; "no studies used their identified subtypes for predictive validation".
  - PMC12779569 (PMID 41372416, Grotzinger et al. Nature 2026) and PMC7273646 (PMID 32498707, Kappelmann et al. 2020 SOrT): saved, not yet read.
- PMC sent no full text for PMC9453916 (Stein et al. 2022, World Psychiatry) and PMC6502428 (Fusar-Poli et al. 2019): abstracts only so far. Second route tried: Europe PMC REST fullTextXML via experiments/read_public_page.py: HTTP 500 and a timeout, both transient, not refusals. TO REPEAT later in this pass.
- Next: read Grotzinger 2026 and Kappelmann 2020; search Consensus for validators/clinical utility and symptom-level pharmacology; retry Europe PMC.

## Step 3: Consensus searches and second batch of full texts
- Three Consensus searches (validators and clinical utility; symptom-specific compound effects; classification from pharmacology or molecular pathways). Result lists saved: pages_nosology/consensus_1_validators.txt, consensus_2_symptom_specific.txt, consensus_3_pharm_taxonomy.txt. These carry abstracts and some open-access excerpts; an excerpt is not a full-text read.
- PubMed metadata for 14 of those saved as pubmed_meta_batch7.json.
- Full texts read (PubMed connector):
  - PMC7617853 McCutcheon et al. 2025 Biol Psychiatry "Psychotropic Taxonomies" (inline; quotes in inline_fulltext_quotes.txt). CLOSEST STATED GAP to the project: molecular effects of compounds and clinical effects must be put "in the same 'representational space'"; existing schemes sit at "the poles" (molecular targets, clinical disorders); work so far "has remained connected to existing diagnostic categories".
  - PMC12240818 Kas et al. 2025 Mol Psychiatry roadmap (inline): "'bottom-up' rebuilding of syndromes and symptoms, starting from biological processes"; even for monogenic syndromes the link from genetic etiology to clinical manifestation "still unclear"; consensus mechanism on predictive validity "has yet to be developed".
  - PMC9867733 Boschloo et al. 2023 (inline): SSRIs act directly on depressed mood and psychic anxiety; HDRS items capture adverse effects too; item reliability an open question.
  - PMC11825625 Seifert et al. 2025 (inline): proposes classification by compound responsiveness; symptom-grouped trials "rarely performed so far"; retrospective symptom-to-compound matching "not trivial".
  - PMC12017357 McGorry et al. 2025, PMC11731826 Kotov et al. 2024 psychosis superspectrum II, PMC8165014 Michelini et al. 2021, PMC6859953 Ruggero et al. 2019: saved, to read next.
- Kappelmann et al. 2020 (PMC7273646), read: "it remains unclear whether true symptom-specific" effects exist between psychotherapy and medication; item reliability low. This is evidence against expecting strong item-level differences and belongs in the fit column.
- Next: read the four saved texts; search Fried/Nesse heterogeneity, Hieronymus 2024 item-level, receptor-profile clustering of antipsychotics (McCutcheon 2023), Eaton 2023, Kotov 2022 limits; inverse step (assignable at presentation); monogenic/IEM psychiatric presentations in nosology.

## Step 4: remaining full texts, closest prior work, three more Consensus searches
- Read (saved PMCID.txt): McGorry et al. 2025 (PMC12017357): "None is yet fit for purpose"; HiTOP's lumping and splitting "is mathematically based ... which may or may not map on to treatment response or prognosis"; "it remains unknown what a new system will look like". Kotov et al. 2024 Mol Psychiatry (PMC11731826): nine listed limitations; "further research is needed in ... the impact of alternative diagnostic systems on objective criteria such as treatment outcomes"; "existing practice guidelines are tied to traditional disorders and will require translation to dimensional diagnosis"; "traditional diagnoses align poorly with psychotropic drug action". Michelini et al. 2021 (PMC8165014): HiTOP "remains agnostic with regard to the etiology". Ruggero et al. 2019 (PMC6859953): "more work is needed to prove its utility for improving patient care".
- Closest prior work found (abstracts, pubmed_meta_batch7/8.json): McCutcheon et al. 2023 Biol Psychiatry (PMID 37061079, PMC10914668), 27 antipsychotics by 42 receptors, 4 clusters predicting adverse and clinical effects out of sample; Hieronymus et al. 2024 EClinicalMedicine (PMID 39568633), item-level patient-level comparison of mirtazapine, SSRIs and amitriptyline; Boschloo et al. 2019 World Psychiatry (PMID 31059603); Mallard et al. 2022 Cell Genomics (PMID 35812988); Kim et al. 2024 Sci Rep (PMID 38402308), symptom clusters and prescriptions in UK Biobank.
- Consensus searches 4 to 6 (targets to symptoms, 2022 on; rare variants and nosology; network approach agenda). Search 4 saved as consensus_4_targets_to_symptoms.txt; 5 and 6 came inline, key abstract sentences kept in consensus_5_6_inline_notes.txt.
- Next: read McCutcheon 2023 limitations; check 2024 to 2026 fill candidates in search 4; verify Maj 2018 and Reed 2018 in PMC; retry Europe PMC for Stein 2022, Fusar-Poli 2019 and for bib confirmation; then write the report sections.

## Step 5: writing
- Report sections 0 and 1 written (how to read, summary table of nine gaps).
- Europe PMC confirmation of 40 PubMed records started in the background (gaps/epmc_confirm.sh, one request a second with backoff; log at pages_nosology/epmc/log.txt).
- Fill candidates read as abstracts (Consensus search 4): Martins et al. 2026 (antidepressant affinity map), Elmore et al. 2025 (adverse effects of six antipsychotics mapped to receptors), Cheng et al. 2026 (symptoms to circuits to transcripts within schizophrenia), Tozzi et al. 2024 (six imaging biotypes that differ in treatment response), Lett et al. 2025 (brain-derived symptom dimensions), Davis et al. 2025 (HiTOP spectra across RDoC units).
- Next: write gaps 1 to 9 in full, then the bibliography.
- Gaps 1 to 4 written to the report. Next: gaps 5 to 9, ranking, bibliography.
- Gaps 5 to 9 and section 3 written. Kappelmann quote in gap 4 replaced by the full sentence after checking PMC7273646.txt lines 384-386.
- Europe PMC began answering (7 records confirmed so far at this step).
- Next: bibliography from the PubMed records, compared with the Europe PMC records as they arrive.
- Report section 4 (record of the search) written. Scratch bibliography generated by gaps/make_bib.py: 42 entries from PubMed records; Europe PMC confirmation done for 10 at this point, loop still running against a slow service.
- Next: wait for the confirmation loop (bounded), regenerate the bibliography, final check of quotes, return.

## Step 6: finished (6 December 2026)
- Europe PMC confirmation complete: 42 bibliography entries, 40 agree with the PubMed record on title, year, volume and pages; 2 differ only in that Europe PMC gives an article number where the PubMed connector gives no pages (Mallard et al. 2022; Szarpak et al. 2026), recorded in each note. Records saved in pages_nosology/epmc/ with the request log in log.txt (transient 500/503/timeouts were repeated on the same host).
- Files: report lens_nosology.md (sections 0 to 4, nine gaps); bibliography lens_nosology.bib; saved copies pages_nosology/.
- Owed, for a later pass: full texts of Kotov et al. 2022 (Psychol Med), Stein et al. 2022 and Fusar-Poli et al. 2019 (World Psychiatry); Maj 2018 checked against PMC5980436; McCutcheon et al. 2023 limitations section; a pass on psychiatric presentations of inborn errors of metabolism for gap 6; the titles named in gap 4 (Piazza 2025, Leucht 2026, Zhuo 2026) belong to decision 9.162's item-level pass.
- No fallback notice received; model claude-fable-5-2 throughout. Repository not edited.
