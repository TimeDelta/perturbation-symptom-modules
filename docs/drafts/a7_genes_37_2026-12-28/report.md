# The A7 readmission bar applied to 37 genes: an unchecked Fable reading of 28 December 2026

Class: draft. Written 28 December 2026.

**What this is, and what it is not.** This is a Fable pass's report, preserved because it exists nowhere else: it
was produced in a container's scratchpad, which does not outlive the container, and the owner asked for it to be
kept ("Preserve it"). The pass that asked for it said "Report only, nothing committed or pushed", and that holds:
**nothing here is claimed, no row is edited from it, no gene is readmitted, and no verdict in it has been checked.**
It is evidence to work from in the morning, not a finding.

**What it answers.** Decision A7 excludes HP:0007018 from three constructs because it is a diagnosis-level term and
HPO annotates per disease. The owner's bar for readmitting a gene: a gene stays excluded "unless there's literature
directly tying the gene to specific used construct(s) instead of ADHD as a whole". An earlier pass settled 44 genes;
this is the remaining 37, which this session verified against its own extraction from the HPO annotation file before
the pass began, the two lists agreeing exactly.

**What has NOT been done to it**, each of which must happen before anything is claimed:

- **The quotations are not independently checked.** The pass ran its own checker, which is not the independent one;
  the mechanical word-for-word check this project runs on Opus has not been done.
- **The licences are not verified**, which is an Opus step.
- **The pass read orthologue models and protein names as naming the gene** - mouse Atp1a3 for ATP1A3, Cav2.2 for
  CACNA1B, GLT1 for SLC1A2. It says itself that under a stricter reading of the owner's no-analogy rule "most
  gene-level ties become questions". How strictly that rule is read here is the owner's and is not settled.
- **Mostly abstracts.** Full text was read for four genes and eight negative checks. "No literature found" means the
  search words did not join the gene in what was searched, not that nothing exists.
- **Four searches were narrow** and two kinds of search were not run as phrases.
- **Six questions in it are for the owner** and are to be put to them in the morning, in their own word.

**Provenance.** The 111 saved answers and full texts are NOT committed, as every third-party page is kept out of
git; `manifest.tsv` beside this file records each one's address, fetch time and SHA-256, so any quotation can be
traced and re-fetched. `report.progress.md` is the pass's own log, kept because the project's rule on research
passes exists so that work survives the pass.

---

# Decision A7: the owner's readmission bar applied to the remaining 37 genes

Research pass on Fable, 28 December 2026 (UTC). Not committed; for the starting session to check.

The bar (the owner): a gene stays excluded "unless there's literature directly tying the gene to specific used construct(s)
instead of ADHD as a whole".

## How each verdict is worded

- **TIED (gene-level)**: a source names the gene and attributes a phenotype in use to the gene's own function (a model with the
  gene altered, or a human genotype-phenotype study of the gene). Proposed for readmission in that construct.
- **TIED via disease**: a source names the gene, but the phenotype is reported as a feature of the named syndrome the gene
  causes. Brought to the owner as a question; not decided here.
- **Adjacent only**: the tie is to something not in use (working memory, executive function, intellectual disability,
  developmental delay, or "ADHD" as a diagnosis). Stays excluded.
- **No literature found**: searches named, nothing tying the gene to the construct. Stays excluded; this is a finding.
- **Contested**: sources disagree; left for decision 9.122's gate.

For **hyperactivity** the crosswalk row at commit ef8071eb lists no phenotype names, so every hyperactivity verdict below is a
tie to hyperactivity itself as the root HP:0000752 names it; no other name is read in.

Every quotation is from the abstract as PubMed holds it unless a section says full text. Licences are recorded as read, not
verified (that runs on Opus).

## Sources and searches used for every gene

- **Europe PMC REST search** (`www.ebi.ac.uk/europepmc/webservices/rest/search`, one request a second): q1 = gene or its
  disease name in the title, with hyperactiv*/impulsiv*/disinhibit*/hypersexual*/gambling in title or abstract; q2 = the same
  with the gene in the abstract; q5 = gene in title with those words in the body of open-access full texts. Raw answers are
  saved in `pages/<GENE>_q1_*.json`, `_q2_`, `_q5_`, each with a `.meta` file (address, time, SHA-256).
- **PubMed connector** as the second source for every gene on which Europe PMC gave nothing usable.
- **Europe PMC open-access full text** (`pages/PMC*_fulltext.xml`) where a section says "full text".
- Europe PMC joins the labelled parts of a structured abstract without a space ("...syndrome.Results: The..."); the quotes
  below are cut inside one part so they can be matched word for word.

**Cognitive impairment** is not at issue for these 37: the brief says each already reaches that construct by a term other than
HP:0007018. Each section therefore gives verdicts for **hyperactivity** and **disinhibition_or_impulsivity**, and notes a
cognitive tie only where one was met on the way.

---

## 1. AARS1

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5 (`pages/AARS1_q1_*`, `_q2_*`, `_q5_*`); PubMed connector search
  `(AARS1 OR AARS OR "alanyl-tRNA synthetase") AND (hyperactivity OR impulsivity OR "attention deficit" OR memory)`, 8 hits,
  all acronym noise ("AAR", "K-AARS" rating scale) or unrelated.
- Met on the way: one sibling case report naming AARS and CACNA1A together, cognitive decline only (PMID 38689878,
  doi:10.3389/fneur.2024.1376643). No in-use phenotype attributed to AARS1.

## 2. ABCD1

- **Hyperactivity: TIED via disease** (childhood cerebral X-linked adrenoleukodystrophy). Tie is to hyperactivity as the root
  names it.
  - J Inherit Metab Dis 2021, PMID 34499753, doi:10.1002/jimd.12435: "Psychiatric problems
    (hyperactivity, aggression, and atypical behavior) were considerably more common and severe among patients with frontal
    lesions."
  - Case series from Brazil, Rev Paul Pediatr 2019, PMID 31241695: "The majority (79%) of patients had cerebral demyelinating
    inflammatory adrenoleukodystrophy, presenting aphasia, hyperactivity and vision disorders as the main initial symptoms."
- **Disinhibition or impulsivity: TIED via disease** (adult and adolescent cerebral adrenoleukodystrophy). Phenotypes named:
  Disinhibition, Impulsive behaviour, Hypersexuality.
  - J Clin Psychiatry 1999 (review with a case), PMID 10453801, doi:10.4088/jcp.v60n0708: "Most commonly, these patients
    manifest signs of mania including disinhibition, impulsivity, increased spending, hypersexuality, loudness, and
    perseveration."
  - Case report, Cureus 2026, PMID 42966968, doi:10.7759/cureus.117273: "Behavioral examination revealed overfamiliarity,
    disinhibited language, emotional lability, impaired judgment, and perseverative illness-related preoccupation."
- Via disease: every source describes the symptom as part of cerebral demyelination in the syndrome; none attributes it to
  the ABCD1 protein's own function, and several say the picture is "misdiagnosed" as ADHD (PMID 17342190, 16380594), which is
  the diagnosis-level reading A7 excludes.

## 3. ATP1A2

- **Hyperactivity: not tied; the one gene-level source points the other way.** J Neurosci 2007, PMID
  17234593, doi:10.1523/jneurosci.4464-06.2007: "Here we show that mice heterozygous for the alpha2 isoform display increased
  anxiety-related behavior, reduced locomotor activity, and impaired spatial learning in the Morris water maze." (The abstract
  names the Na,K-ATPase alpha2 isoform, whose gene is Atp1a2; the title says "Na,K-ATPase alpha isoform genes".)
- **Disinhibition or impulsivity: no literature found.**
- Adjacent only: one patient with an ATP1A2 mutation had "a history of complex partial seizures,
  attention-deficit/hyperactivity disorder, and fine motor difficulty" (PMID 29610157, doi:10.1542/peds.2017-0852), which is
  the diagnosis as a whole. "Hyperactivity" in PMID 32237043 is of astrocytes, not behaviour.
- Tried: Europe PMC q1, q2; PubMed connector (16 hits on the wider term list, none behavioural beyond the above).

## 4. ATP1A3

- **Hyperactivity: TIED (gene-level, mouse orthologue).**
  - Behav Brain Res 2011, PMID 20850480, doi:10.1016/j.bbr.2010.09.009: "The Atp1a3 mutant mice showed hyperactivity, spatial
    learning and memory deficits, and increased locomotion induced by methamphetamine."
  - eNeuro 2024, PMID 39111836, doi:10.1523/eneuro.0101-24.2024: "Atp1a3 +/D801Y mice displayed robust phenotypes:
    hyperactivity, diminished posture consistent with hypotonia, and deficiencies in beam walk and wire hang tests."
- **Disinhibition or impulsivity: gene-level source found, direction not stated in what could be read: a question for the
  owner.** Phenotype named: Impulsive behaviour.
  - Epilepsia 2015, PMID 25523819, doi:10.1111/epi.12878 (D801N knock-in mouse): "They had abnormal impulsivity, memory, gait,
    motor coordination, tremor, motor control, endogenous nociceptive response, paroxysmal hemiplegias, diplegias, dystonias,
    and SRS, as well as predisposition to kindling, to flurothyl-induced seizures, and to sudden unexpected death."
  - The abstract says "abnormal", not "increased". **Full text not read**: Europe PMC holds no PMC copy, and the publisher's
    page (onlinelibrary.wiley.com, from https://doi.org/10.1111/epi.12878) answered 403 to `experiments/read_public_page.py`
    on 28 December 2026; the refusal is respected. The owner's PDF or library access would settle the direction.
  - Adjacent: Myshkin (Atp1a3 missense) mice "model mania-related symptoms of bipolar disorder including increased activity,
    risk-taking behavior and reductions in sleep" (PMID 24342563, doi:10.1016/j.neuroscience.2013.12.011). Risk-taking is not
    a listed phenotype name and is not substituted for one.
- Met on the way (cognitive, not at issue): "spatial learning and memory deficits" in the first quote above.

## 5. ATP6V1A

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5; PubMed connector `ATP6V1A[tiab] AND (hyperactivity OR hyperactive OR impulsivity OR impulsive
  OR disinhibition)`, one hit.
- That hit is about **another gene**: "The ATP6V1B2 DDOD/DOORS-Associated p.Arg506* Variant Causes Hyperactivity and Seizures
  in Mice" (PMID 37628590, doi:10.3390/genes14081538). ATP6V1B2 is a different subunit of the same pump; under the no-analogy
  rule it says nothing about ATP6V1A and is not used.

## 6. CACNA1A

- **Disinhibition or impulsivity: TIED (gene-level, human deletions and a conditional mouse).** Phenotype named: Impulsive
  behaviour.
  - Mol Psychiatry 2021, PMID 34127816, doi:10.1038/s41380-021-01175-1: "CACNA1A deletions cause epilepsy, ataxia, and a
    range of neurocognitive deficits, including inattention, impulsivity, intellectual deficiency and autism." and "GABA
    release from PV-expressing GABAergic interneurons (PV-INs) is reduced in PVCre;Cacna1ac/+ mutants, resulting in
    impulsivity, cognitive rigidity and inattention."
  - One citation only; no second independent gene-level source for impulsivity was found.
- **Hyperactivity: not tied on what was found (thin).** One child with episodic ataxia type 2, hedged by its authors: "EA2
  may present with still unknown genetic mutations in adults, and with large and various phenotypes in children, such as short
  attacks of imbalance or permanent imbalance, cognitive deficiency, and possibly strabismus and hyperactivity." (PMID
  19864665, doi:10.1136/jnnp.2008.159103; via disease.) A Drosophila paper reports hyperactivity in mutants of cacophony,
  "the Drosophila ortholog of the Cav2 gene family" (PMID 34015490, doi:10.1016/j.nbd.2021.105394): one fly gene standing for
  CACNA1A, CACNA1B and their family, so it is not gene-specific and is not used for either gene.
- Met on the way (cognitive, not at issue): "inattention" in both quotes above (Disturbance in attention).

## 7. CACNA1B

- **Hyperactivity: TIED (gene-level, mouse orthologue).**
  - J Neurosci 2003, PMID 12890773, doi:10.1523/jneurosci.23-17-06793.2003: "Cav2.2-/- mice did not display an overt metabolic
    phenotype but were hyperactive, demonstrating a 20% increase in activity under novel conditions and a 95% increase in
    activity under habituated conditions during the dark phase, compared with wild-type littermates."
  - Sci Rep 2026, PMID 42426132, doi:10.1038/s41598-026-60827-w: "The mice are characterized by hyperactivity, explorative
    behavior, and sometimes experience seizures."
  - Both name the channel (Cav2.2, the alpha1B subunit) that CACNA1B encodes; the 2003 title reads "N-type calcium channel
    alpha1B subunit (Cav2.2) knock-out mice display hyperactivity and vigilance state differences".
- **Disinhibition or impulsivity: no literature found** (Europe PMC q1; the Drosophila cacophony paper is set aside as under
  CACNA1A).

## 8. CTSH

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5 (0 hits each); PubMed connector `(CTSH[tiab] OR "cathepsin H"[tiab]) AND (hyperactivity OR
  impulsivity OR impulsive OR disinhibition OR "attention deficit")`, 0 hits.

## 9. CYP27A1

- **Hyperactivity: adjacent only (the diagnosis as a whole); stays excluded.** Cerebrotendinous xanthomatosis is reported with
  ADHD as a diagnosis: "We describe two siblings with an early psychiatric presentation of CTX-associated
  attention-deficit/hyperactivity disorder and oppositional defiant disorder, also associated with a mild intellectual
  disability and major behavioral impairments." (PMID 20414172, doi:10.1017/s1092852900000067); and an adult whose CTX was
  "masquerading as adult ADHD" (PMID 39967585, doi:10.3389/fpsyt.2025.1528204). No source names hyperactivity apart from the
  diagnosis.
- **Disinhibition or impulsivity: one case report, via disease (thin): a question for the owner.** Phenotype named:
  Disinhibition. Front Neurol 2023, PMID 36959818, doi:10.3389/fneur.2023.1131888 (CTX with a novel CYP27A1 mutation
  mimicking behavioural variant frontotemporal dementia): "She showed disinhibition, such as hoarding and becoming aggressive
  over trifles; compulsive behavior, such as closing doors; apathy; and dietary change."
- Tried: Europe PMC q1, q2 and a targeted CTX search (`pages/CYP27A1_q3_*`).

## 10. DHDDS

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5 (0 hits each); PubMed connector `DHDDS[tiab] AND (hyperactivity OR hyperactive OR impulsivity
  OR impulsive OR disinhibition OR "attention deficit")`, 0 hits.

## 11. DNM1

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5; PubMed connector (2 hits: an ADHD pathway analysis and a mouse proteome paper, neither
  attributing a phenotype to DNM1). Full text of the Dnm1 "fitful" mouse paper read (PMID 33372033, PMC7986544): its
  "hyperactivity" is of neuronal networks in culture, and it reports them "not hyperactive"; nothing behavioural.

## 12. GALC

- **Hyperactivity: adjacent only (the diagnosis as a whole); stays excluded.** **Disinhibition or impulsivity: no literature
  found.**
  - Transl Psychiatry 2020, PMID 32661301, doi:10.1038/s41398-020-00881-8: "Successful local replication for associations
    with variants in GALC, SMPD1, and CERS6 was demonstrated in both replication cohorts." The association is with ADHD as a
    diagnosis ("associations between ADHD and variants in eight genes"), which is exactly what the owner's bar sets aside.
  - Eur J Neurol 2025, PMID 40391866, doi:10.1111/ene.70206, repeats it: "Emerging evidence suggests that heterozygous GALC
    variants may contribute to multiple sclerosis, attention-deficit hyperactivity disorder, and synucleinopathies."
- Tried: Europe PMC q1, q2, q5; PubMed connector `(GALC OR Krabbe OR twitcher) AND (hyperactivity OR impulsivity OR impulsive
  OR disinhibition) NOT reflexes` (the same two papers).

## 13. GALT

- **Hyperactivity: TIED (gene-level, mouse orthologue), one paper, read in full text.**
  - J Inherit Metab Dis 2025, PMID 39894675, doi:10.1002/jimd.70002, full text PMC11788002
    (`pages/PMC11788002_fulltext.xml`), GalT-KO mice. Abstract: "The long-term treatment of MI at a lower dose demonstrated
    promising improvements in motor deficit and anxiety driven hyperactivity in the mutant mice." Results: "Evaluation of the
    distance traveled in the whole arena between the control and GalT -KO groups showed that the mutant mice were more active
    than the WT mice, with significantly greater distance moved in the open field arena (Figure 3A,B )."
    (In the XML the hyphens of "long-term" and "-KO" are the character U+2010, and the spacing around "GalT" is the
    tag-stripping's; a checker should match on the words.)
  - Caveats for the owner: one paper; its authors call the hyperactivity "anxiety driven"; an earlier paper on the same model
    lists its phenotype without it: "Previously, we constructed a GalT-/- (GalT-deficient) mouse model that exhibits galactose
    sensitivity in the newborn mutant pups, reduced fertility in adult females, impaired motor functions, and growth
    restriction in both sexes." (PMID 31604675, doi:10.1016/j.ymthe.2019.09.018).
- **Disinhibition or impulsivity: no literature found.**
- Met on the way (cognitive, not at issue, via disease): a systematic review of classical galactosemia, PMID 31627760,
  doi:10.1186/s13023-019-1215-1: "A large proportion of the patients perform on an impaired level on attention, memory and
  vocabulary."
- Tried: Europe PMC q1, q2 and two targeted searches (`pages/GALT_q3_*`, `pages/GALT_mouse_*`).

## 14. GNE

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5 (0 hits each); PubMed connector `("GNE myopathy" OR "GNE gene" OR "UDP-N-acetylglucosamine
  2-epimerase") AND (hyperactivity OR impulsivity OR impulsive OR disinhibition OR "attention deficit")`, 0 hits. The bare
  symbol "GNE" was not searched alone because it is also a common abbreviation.

## 15. HCN1

- **Hyperactivity: TIED (gene-level, knock-in mice carrying patient variants), from full text.**
  - eLife 2022, PMID 35972069, doi:10.7554/elife.70826, full text PMC9481245 (`pages/PMC9481245_fulltext.xml`): "Hcn1 GD/+
    and Hcn1 MI/+ animals showed locomotor hyperactivity in the open field, with significant increases in distance moved and
    running speed, but a reduction in the center versus border zone occupancy ratio, potentially indicative of increased
    anxiety-like behavior in both lines"
  - One paper, two mouse lines. No second independent source was found. (The quote is from the tag-stripped XML; the
    genotype superscripts print as "GD/+" and "MI/+".)
- **Disinhibition or impulsivity: no literature found.** "Disinhibition" in the HCN1 hits is neuronal (ketamine and
  pyramidal cells), not behaviour.
- Tried: Europe PMC q1, q2, q5. "Bladder hyperactivity" (PMID 28428632) is not the phenotype.

## 16. HERC2

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5; PubMed connector (one hit, a cancer review). Full text of the Herc2 mouse paper read (PMID
  27528230, doi:10.18632/oncotarget.11270, PMC5302898): the abstract's behavioural finding is "Behavioural analysis of
  heterozygous mice identified an impaired motor synchronization with normal neuromuscular function."; hyperactivity appears
  only in its introduction, as a feature of Angelman syndrome, which is UBE3A's syndrome and not evidence about HERC2.

## 17. IVD

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5; PubMed connector (one hit). That hit reports one patient "with isovaleric acidemia and autism
  spectrum disorder (ASD)" (PMID 32880084, doi:10.1007/s10803-020-04682-2); the ADHD in the same sentence belongs to a
  patient with a different disorder. Searched by enzyme and disease name, since "IVD" alone is an abbreviation for other
  things.

## 18. KMT2B

- **Hyperactivity: adjacent only (the diagnosis as a whole); stays excluded.** **Disinhibition or impulsivity: no literature
  found.**
  - GeneReviews, "KMT2B-Related Disorders", PMID 29697234: "neurobehavioral/psychiatric manifestations (e.g.,
    attention-deficit/hyperactivity disorder, anxiety, depression, and obsessive-compulsive disorder.)"
  - Case report, Front Genet 2024, PMID 38425714, doi:10.3389/fgene.2024.1346044: the proband "presented with speech delay,
    microcephaly, poor weight gain, attention-deficit and hyperactivity disorder, dysmorphism, intellectual disabilities and
    joint hyperlaxity".
- Both name the diagnosis, as a feature of the syndrome. Tried: Europe PMC q1, q2, q5; PubMed connector (the same two).

## 19. NAA60

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5 (0 hits each); PubMed connector `NAA60[tiab] AND (hyperactivity OR impulsivity OR impulsive OR
  disinhibition OR "attention deficit" OR behavior OR behaviour OR psychiatric)`, 6 hits, of which the five returned were
  read: four describe primary familial brain calcification with "psychiatric symptoms" unspecified (for example PMID
  38480682, doi:10.1038/s41467-024-46354-0) and the fifth (PMID 40251908) has no sentence on behaviour.

## 20. NSD1

- **Hyperactivity: TIED via disease** (Sotos syndrome). **Disinhibition or impulsivity: TIED via disease** (Sotos syndrome).
  Phenotype named: Impulsive behaviour.
  - Am J Med Genet A 2015, PMID 26418839, doi:10.1002/ajmg.a.37373 ("The behavioral characteristics of Sotos syndrome", 38
    individuals): "Impulsivity and levels of activity were also significantly higher relative to those with Down syndrome and
    comparable to those with ASD."
  - Review, J Clin Med 2024, PMID 38673476, doi:10.3390/jcm13082204: "Slow intellectual and language development, aggressive
    outbursts, anxiety, autism spectrum disorder, and hyperactivity are present in the newest studies."
- Via disease: both describe the behavioural phenotype of the syndrome; neither attributes it to NSD1's function. The first
  compares against Down syndrome and autism groups, so it is a measured difference and not a diagnosis count. The first
  source's word for hyperactivity is "levels of activity" (the same abstract lists the questionnaire domain as "overactivity").

## 21. OCRL

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Lowe syndrome has a described behavioural phenotype, but it is of other behaviours: "Maladaptive behaviors, particularly
  stubbornness, temper tantrums, and stereotypic behaviors, were very frequent (> 80%)." (PMID 8488875,
  doi:10.1002/ajmg.1320460312; and PMID 8599350, doi:10.1002/ajmg.1320590304). None is a phenotype in use under these two
  constructs, and none is substituted.
- Tried: Europe PMC q1, a targeted Lowe syndrome search (`pages/OCRL_q3_*`), q5; full text of the temper-outburst study read
  (PMID 31144417, PMC6851695), where impulsivity appears only in a definition of executive function; PubMed connector (one
  unrelated hit).

## 22. OTC

- **Hyperactivity: adjacent only (the diagnosis as a whole); stays excluded.** GeneReviews, "Ornithine Transcarbamylase
  Deficiency", PMID 24006547: "typical neuropsychological complications include developmental delay, learning disabilities,
  intellectual disability, attention-deficit/hyperactivity disorder, and executive function deficits." Executive function is
  adjacent and not in use.
- **Disinhibition or impulsivity: one case report, via disease (thin): a question for the owner.** Phenotype named:
  Impulsive behaviour. Medicine (Baltimore) 2023, PMID 36827025, doi:10.1097/md.0000000000033055: "She had behavioral problems
  since childhood, including depressed mood, irritability, and impulsive behavior; however, they were considered OTC-mediated
  nonspecific psychiatric symptoms."
- Tried: Europe PMC q1 by enzyme and disease name ("OTC" alone is an abbreviation for other things).

## 23. PANK2

- **Disinhibition or impulsivity: two case reports, via disease: a question for the owner.** Phenotypes named:
  Disinhibition, Impulsive behaviour.
  - Int J Neurosci 2020, PMID 31738088, doi:10.1080/00207454.2019.1694924 (adult-onset PKAN): "The patient showed atypical
    phenotype of Pantothenate Kinase-associated Neurodegeneration, characterized by language deficits, dixesecutive, and
    psychiatric manifestations, such as obsessive ideation, impulsivity, and disinhibition." ("dixesecutive" is the
    abstract's own spelling.)
  - Mov Disord 2005, PMID 15390030, doi:10.1002/mds.20282 (two brothers): "paranoia was associated with depression and
    aggressive behavior in Patient 1, whereas Patient 2 had hyperactivity, disinhibition, and euphoria."
- **Hyperactivity: one patient, via disease (thin).** The second quote above is the only source; a further report describes
  PKAN "confused with" ASD and ADHD (PMID 37139068, doi:10.3389/fneur.2023.1118076), which is the diagnosis.
- Tried: Europe PMC q1 and a targeted PKAN search (`pages/PANK2_q3_*`).

## 24. PIK3CA

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- The one gene-level behavioural source found is negative: Sci Rep 2021, PMID 33431926, doi:10.1038/s41598-020-79416-6
  (Pik3ca+/- mice): "These mice appeared normal, exhibited no obvious behavioral abnormalities, and no body weight changes."
- Adjacent only: case reports with ADHD as a diagnosis or under assessment (PMID 34969807, 33492467). Nearly all
  "hyperactivity" hits for PIK3CA are pathway hyperactivation in tumours.
- Tried: Europe PMC q1 (45 hits), a targeted behavioural search (`pages/PIK3CA_q3_*`), q5; PubMed connector (4 hits).

## 25. POLD1

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5 (0 hits each); PubMed connector `(POLD1 OR POLE OR "polymerase epsilon" OR "polymerase delta")
  AND (hyperactivity OR impulsivity OR impulsive OR "attention deficit") AND (syndrome OR patients)`: 47 hits, of which only the five ranked
  first were read (ADHD imaging, stroke neglect, personality-disorder imaging); none is about the gene, and the match is
  on the ordinary word "pole". The other 42 were not read.

## 26. POLE

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1 by "POLE1", "polymerase epsilon" and "POLE mutation" (one hit, tumour biology: "CDK2 hyperactivity",
  PMID 33152268), q5 (0 hits); PubMed connector, the joint POLD1/POLE search described under POLD1. The bare word "POLE" is
  an ordinary English word and returns noise.

## 27. PTEN

- **Disinhibition or impulsivity: TIED (gene-level, human genotype comparison).** Phenotype named: Impulsive behaviour.
  - Transl Psychiatry 2019, PMID 31594918, doi:10.1038/s41398-019-0588-1 ("Neurobehavioral phenotype of autism spectrum
    disorder associated with germline heterozygous mutations in PTEN"): "These analyses revealed a distinct
    neuropsychological profile associated with mutations in PTEN suggesting primary disruption of frontal lobe systems
    (i.e., attention, impulsivity, reaction time, processing speed, and motor coordination)."
  - One citation. It attributes the profile to the mutations and not to a named syndrome.
- **Hyperactivity: gene-level sources report raised activity but do not call it hyperactivity: a question for the owner.**
  - Front Mol Neurosci 2014, PMID 24795561, doi:10.3389/fnmol.2014.00027 ("Deletion of PTEN produces autism-like behavioral
    deficits and alterations in synaptic proteins"): "They exhibited less anxiety in the elevated-plus maze test and were more
    active in the open field test compared to WT mice."
  - Brain Res 2007, PMID 17706614, doi:10.1016/j.brainres.2007.06.074: "Increased spontaneous locomotor activity in the open
    field on the first and the second day of a 3-day continuous study suggested heightened anxiety in Pten mutant mice."
  - The two disagree on what the raised activity means (less anxiety in one, heightened anxiety in the other), and neither
    uses the root's word. In the PTEN literature "hyperactivity" otherwise means mTOR pathway or neuronal hyperactivity,
    which is not the phenotype.
- Met on the way (cognitive, not at issue): "attention" in the first quote (Disturbance in attention).
- Tried: Europe PMC q1 (165 hits) and two targeted searches (`pages/PTEN_q3_*`, `pages/PTEN_q4_*`).

## 28. SCN1A

- **Hyperactivity: TIED (gene-level, mouse orthologue).**
  - Epilepsy Behav 2022, PMID 36240579, doi:10.1016/j.yebeh.2022.108903 ("Behavioral phenotyping of young Scn1a
    haploinsufficient mice"): "In the open-field test, pronounced hyperactivity and increased thigmotactic behavior were
    evident in prepubescent and sexually mature Dravet mice."
  - Nat Commun 2022, PMID 35013317, doi:10.1038/s41467-021-27837-w: "Scn1a gene disruption leads to the development of
    seizures, often associated with sudden unexpected death in epilepsy (SUDEP) and behavioral alterations including
    hyperactivity, social interaction deficits and cognitive impairment starting from the second/third week of age."
- **Disinhibition or impulsivity: TIED via disease** (Dravet syndrome). Phenotype named: Impulsive behaviour.
  - Epilepsy Behav 2014, PMID 24412860, doi:10.1016/j.yebeh.2013.11.021 (21 patients): "Their cognitive profile was
    characterized by an attention deficit, an inability to inhibit impulsive responses, perseverative responses and deficit
    in planning function."
  - Epilepsy Behav 2024, PMID 39067307, doi:10.1016/j.yebeh.2024.109958 (caregiver tool): "The most common cognitive domains
    reported were attention difficulties and multitasking problems (18/24 caregivers), and impulsivity (17/24), while the
    most common psychiatric symptoms were temper tantrums (14/24), mood swings (13/24) and autism spectrum disorder
    (12/24)."
  - Via disease: both describe Dravet syndrome and neither names the gene in the quoted sentence; no gene-level (mouse)
    source for impulsivity was found.
- Met on the way (cognitive, not at issue): "cognitive impairment" and "attention deficit" in the quotes above.

## 29. SCN3A

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1 (2 hits, both about channel or circuit "hyperactivity", not behaviour), q5 with full text of the 2026
  review read (PMID 41725720, PMC12916406: no hyperactivity, impulsivity or disinhibition in its case tables as extracted);
  PubMed connector (one hit, PMID 42620054, without a sentence on behaviour).
- SCN1A and SCN8A are tied to hyperactivity above; under the no-analogy rule that says nothing about SCN3A.

## 30. SCN8A

- **Hyperactivity: TIED (gene-level, mouse orthologue).**
  - Neuropsychopharmacology 2021, PMID 33658654, doi:10.1038/s41386-021-00985-9 ("Autistic-like behavior, spontaneous
    seizures, and increased neuronal excitability in a Scn8a mouse model"): "Homozygous mutants exhibit tremors and a maximum
    lifespan of 22 days, while heterozygous mutants (RL/+) exhibit autistic-like behaviors, such as hyperactivity and
    learning and social deficits, increased seizure susceptibility, and spontaneous seizures."
  - Front Pharmacol 2022, PMID 35153788, doi:10.3389/fphar.2022.815950: "We also found that CBD treatment improved social
    behavior and reduced hyperactivity in the RL/+ mutants." (same mouse line, so not an independent model.)
- **Disinhibition or impulsivity: no literature found.**
- Adjacent only (human): heterozygotes "exhibit milder cognitive and behavioural deficits including attention deficit
  hyperactivity disorder (ADHD)" (PMID 16236810, doi:10.1136/jmg.2005.035667), which is the diagnosis. Most SCN8A
  "hyperactivity" hits mean channel or neuronal hyperactivity and were not used.

## 31. SLC13A5

- **Hyperactivity: gene-level in two model organisms, each with a caveat: a question for the owner.** Both from full text.
  - PLoS Biol 2025, PMID 40208862, doi:10.1371/journal.pbio.3002499, PMC12047791 (zebrafish slc13a5a/slc13a5b mutants):
    "The locomotion heatmaps further illustrate a hyperactivity phenotype of slc13a5 −/− larvae compared to WTs when exposed
    to acoustic startle". Caveat: zebrafish carry two co-orthologues, and the paper presents this as a model of SLC13A5
    epilepsy, adding that the daytime finding "is consistent with other epileptic zebrafish models".
  - J Clin Invest 2026, PMID 41712282, doi:10.1172/jci197503, PMC13078891 (Slc13a5-KO mice): "AAV9/SLC13A5 treatment had a
    greater effect when treated at P10, where there were a significant decrease in hyperactivity during the sleep cycles".
    Caveat: the hyperactivity is during sleep cycles and is reported through its correction; the sentence does not describe
    waking behaviour.
- **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2 (0 hits each), q5 (3 open-access full texts read; the third, PMID 37689798, names only "attention
  deficit hyperactivity disorder" in a list of diseases of related transporters).

## 32. SLC1A2

- **Hyperactivity: TIED (gene-level, mouse orthologue).** **Disinhibition or impulsivity: TIED (gene-level, mouse
  orthologue).** Phenotype named: Impulsive behaviour.
  - Biochem Biophys Res Commun 2021, PMID 34166912, doi:10.1016/j.bbrc.2021.06.057 ("Mice with reduced glutamate transporter
    GLT1 expression exhibit behaviors related to attention-deficit/hyperactivity disorder"): "Unlike conventional GLT1
    knockout mice, these mice survive to adulthood and exhibit ADHD-like phenotypes, including hyperactivity, impulsivity and
    impaired memory."
  - Cell Death Dis 2022, PMID 36543780, doi:10.1038/s41419-022-05457-6 ("Functional investigation of SLC1A2 variants
    associated with epilepsy"): "Furthermore, knock-in mice with disease-associated variants showed a hyperactive phenotype
    accompanied by reduced glutamate transporter expression." (supports hyperactivity only; the abstract does not say
    whether "hyperactive" is behavioural, so it is the weaker of the two.)
- The first source names the protein (GLT1, the product of Slc1a2) and frames the result as "ADHD-like", but it lists the
  three symptoms separately, which is what the owner's bar asks for. Impulsivity rests on that one paper.
- Supporting, not counted: an EAAT2 activator "reduced premature impulsive responses" in a rodent model of Parkinson's
  disease (PMID 39630405, doi:10.1007/s12035-024-04644-0); a pharmacological result in a disease model, not the gene altered.
- Met on the way (cognitive, not at issue): "impaired memory" in the first quote (Memory impairment).

## 33. SLC2A1

- **Hyperactivity: one case, via disease (thin).** Neuropediatrics 2022, PMID 34674205, doi:10.1055/s-0041-1736179 (a boy
  with GLUT1 deficiency syndrome): "His other clinical findings included focal seizures, paroxysmal exercise-induced
  dyskinesia (PED), ataxia, mild global developmental delay, and hyperactivity."
- Adjacent only: two case reports with ADHD as a diagnosis (PMID 42509908, doi:10.3390/children13070883; PMID 38803061,
  doi:10.1111/ene.16325).
- **Disinhibition or impulsivity: no literature found.** "Disinhibition" in PMID 36197967 is synaptic.
- Tried: Europe PMC q1 and a targeted GLUT1 search (`pages/SLC2A1_q3_*`).

## 34. SLC38A3

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1, q2, q5 (0 hits each); PubMed connector `(SLC38A3[tiab] OR SNAT3[tiab]) AND (hyperactivity OR
  hyperactive OR impulsivity OR impulsive OR disinhibition OR "attention deficit" OR locomotor)`, 0 hits.

## 35. SMPD1

- **Hyperactivity: adjacent only (the diagnosis as a whole); stays excluded.** **Disinhibition or impulsivity: no literature
  found.**
  - Transl Psychiatry 2020, PMID 32661301, doi:10.1038/s41398-020-00881-8: "Successful local replication for associations
    with variants in GALC, SMPD1, and CERS6 was demonstrated in both replication cohorts." The association is with ADHD as a
    diagnosis. Its full text (PMC7359313) was read for a symptom-level statement about SMPD1 and none was found; the one
    behavioural sentence there is about another gene ("CERS6-deficient mice present a hyperactive behavior") and is not used.
- "ASM hyperactivity" in PMID 28000031 is enzyme activity, not behaviour.
- Tried: Europe PMC q1, q5 (6 full-text hits, on schizophrenia, depression and alcohol); PubMed connector (2 hits, the paper
  above and PMID 42703087, which had no matching sentence).

## 36. SYNJ1

- **Hyperactivity: no literature found.** **Disinhibition or impulsivity: no literature found.**
- Tried: Europe PMC q1 (0), q2 (4 hits, all pathway or autophagy "hyperactive"), a targeted mouse search
  (`pages/SYNJ1_q3_*`, locomotor recovery after spinal cord injury only), q5 (0); PubMed connector (one hit, about LRRK2 in
  Drosophila).

## 37. UBE3A

- **Hyperactivity: CONTESTED; left for decision 9.122's gate.** The syndrome's descriptions list hyperactivity; the gene's
  mouse models report the opposite.
  - For (via disease, Angelman syndrome): Nucleic Acids Res 2005, PMID 16027444, doi:10.1093/nar/gki705: "Angelman syndrome
    (AS) is a neurogenetic disorder characterized by severe mental retardation, 'puppet-like' ataxic gait with jerky arm
    movements, seizures, EEG abnormalities, hyperactivity and bouts of inappropriate laughter." Also PMID 35225435,
    doi:10.1002/mgg3.1883: "characterized by severe cognitive disability, motor dysfunction, speech impairment,
    hyperactivity, and frequent seizures".
  - Against (gene-level, mouse): Cells 2022, PMID 36139390, doi:10.3390/cells11182815 (full deletion of Ube3a): "the
    maternally inherited Ube3a-deficient line exhibits robust motor dysfunction, as seen in the rotarod and DigiGait tests,
    and displays abnormalities in additional behavioral paradigms, including reduced nest building and hypoactivity".
  - A gain-of-function variant also gave hypoactivity in mice (PMID 40097479, doi:10.1038/s41598-025-92511-w: "These
    included pronounced motor deficits, hypoactivity, and reduced stereotypic behaviors."), so the mouse evidence does not
    point to hyperactivity in either direction of dosage.
- **Disinhibition or impulsivity: no literature found** for a phenotype in use. The crosswalk row itself sets aside
  Inappropriate laughter as "mostly the Angelman syndrome sign: UBE3A", so that sign is not counted here.
- Tried: Europe PMC q1 and a targeted Ube3a mouse search (`pages/UBE3A_mice_*`).

---

## Table of all 37

H = hyperactivity (tie to the root's own name, HP:0000752; the crosswalk row lists no phenotype names). D/I =
disinhibition_or_impulsivity. Cognitive impairment is not at issue for these genes (see the top of the report).

| # | Gene | H | D/I | Main source (PMID) |
|---|------|---|-----|--------------------|
| 1 | AARS1 | no literature found | no literature found | none |
| 2 | ABCD1 | via disease: question | via disease: question (Disinhibition, Impulsive behaviour, Hypersexuality) | 34499753; 10453801 |
| 3 | ATP1A2 | not tied (mouse shows reduced activity) | no literature found | 17234593 |
| 4 | ATP1A3 | **TIED gene-level** | gene-level, direction unread: question (Impulsive behaviour) | 20850480, 39111836; 25523819 |
| 5 | ATP6V1A | no literature found | no literature found | none (37628590 is ATP6V1B2) |
| 6 | CACNA1A | thin (one hedged case) | **TIED gene-level** (Impulsive behaviour) | 19864665; 34127816 |
| 7 | CACNA1B | **TIED gene-level** | no literature found | 12890773, 42426132 |
| 8 | CTSH | no literature found | no literature found | none |
| 9 | CYP27A1 | adjacent only (ADHD diagnosis) | thin (one case, via disease; Disinhibition) | 20414172; 36959818 |
| 10 | DHDDS | no literature found | no literature found | none |
| 11 | DNM1 | no literature found | no literature found | none |
| 12 | GALC | adjacent only (ADHD diagnosis) | no literature found | 32661301 |
| 13 | GALT | **TIED gene-level** (one paper) | no literature found | 39894675 |
| 14 | GNE | no literature found | no literature found | none |
| 15 | HCN1 | **TIED gene-level** (one paper) | no literature found | 35972069 |
| 16 | HERC2 | no literature found | no literature found | none |
| 17 | IVD | no literature found | no literature found | none |
| 18 | KMT2B | adjacent only (ADHD diagnosis) | no literature found | 29697234 |
| 19 | NAA60 | no literature found | no literature found | none |
| 20 | NSD1 | via disease: question | via disease: question (Impulsive behaviour) | 26418839, 38673476 |
| 21 | OCRL | no literature found | no literature found | 8488875 (other behaviours) |
| 22 | OTC | adjacent only (ADHD diagnosis) | thin (one case, via disease; Impulsive behaviour) | 24006547; 36827025 |
| 23 | PANK2 | thin (one case, via disease) | via disease, two cases: question (Disinhibition, Impulsive behaviour) | 15390030; 31738088 |
| 24 | PIK3CA | no literature found | no literature found | 33431926 (negative) |
| 25 | POLD1 | no literature found | no literature found | none |
| 26 | POLE | no literature found | no literature found | none |
| 27 | PTEN | gene-level, worded "more active": question | **TIED gene-level** (Impulsive behaviour) | 24795561, 17706614; 31594918 |
| 28 | SCN1A | **TIED gene-level** | via disease: question (Impulsive behaviour) | 36240579, 35013317; 24412860, 39067307 |
| 29 | SCN3A | no literature found | no literature found | none |
| 30 | SCN8A | **TIED gene-level** | no literature found | 33658654, 35153788 |
| 31 | SLC13A5 | gene-level with caveats: question | no literature found | 40208862, 41712282 |
| 32 | SLC1A2 | **TIED gene-level** | **TIED gene-level** (Impulsive behaviour) | 34166912, 36543780 |
| 33 | SLC2A1 | thin (one case, via disease) | no literature found | 34674205 |
| 34 | SLC38A3 | no literature found | no literature found | none |
| 35 | SMPD1 | adjacent only (ADHD diagnosis) | no literature found | 32661301 |
| 36 | SYNJ1 | no literature found | no literature found | none |
| 37 | UBE3A | **contested: 9.122's gate** | no literature found | 16027444 against 36139390 |

## Counts

| | Hyperactivity | Disinhibition or impulsivity |
|---|---|---|
| TIED gene-level (proposed for readmission) | 7: ATP1A3, CACNA1B, GALT, HCN1, SCN1A, SCN8A, SLC1A2 | 3: CACNA1A, PTEN, SLC1A2 |
| Nearly settled, a question for the owner | 4: ABCD1, NSD1, PTEN, SLC13A5 | 5: ABCD1, ATP1A3, NSD1, PANK2, SCN1A |
| Thin (one case report); excluded unless the owner counts it | 3: CACNA1A, PANK2, SLC2A1 | 2: CYP27A1, OTC |
| Contested, for decision 9.122's gate | 1: UBE3A | 0 |
| Stays excluded: literature found, but adjacent or against | 6: ATP1A2, CYP27A1, GALC, KMT2B, OTC, SMPD1 | 0 |
| No literature found | 16 | 27 |
| Total | 37 | 37 |

By gene: 9 genes have a gene-level tie in at least one construct (ATP1A3, CACNA1A, CACNA1B, GALT, HCN1, PTEN, SCN1A, SCN8A,
SLC1A2; SLC1A2 in both). 8 more have only a question, a thin report or a contested reading (ABCD1, CYP27A1, NSD1, OTC, PANK2,
SLC13A5, SLC2A1, UBE3A). 20 stay excluded from both constructs: 16 with no literature found in either (AARS1, ATP6V1A, CTSH,
DHDDS, DNM1, GNE, HERC2, IVD, NAA60, OCRL, PIK3CA, POLD1, POLE, SCN3A, SLC38A3, SYNJ1) and 4 with only adjacent or contrary
literature (ATP1A2, GALC, KMT2B, SMPD1).

Nothing here is decided: "proposed for readmission" is this pass's reading of the bar, for the session and the owner to
accept or not.

## Questions for the owner

1. **Does a symptom reported as a feature of the gene's own syndrome meet the bar, when no source attributes it to the
   gene's function?** This one ruling settles ABCD1 (both constructs), NSD1 (both), SCN1A (impulsivity) and PANK2
   (disinhibition and impulsivity). For NSD1 and SCN1A the sources are group studies of the syndrome; for ABCD1 the symptom
   comes from cerebral demyelination; for PANK2 there are two case reports.
2. **Does a single case report count?** CYP27A1 (disinhibition), OTC (impulsive behaviour), PANK2 (hyperactivity), SLC2A1
   (hyperactivity), CACNA1A (hyperactivity, which its authors hedge with "possibly"). This pass would leave all five
   excluded.
3. **PTEN, hyperactivity.** Two mouse papers report raised open-field activity ("more active", "Increased spontaneous
   locomotor activity") without the word hyperactivity, and read it in opposite ways. Does raised locomotor activity count as
   the root's hyperactivity?
4. **SLC13A5, hyperactivity.** Zebrafish mutants of the two co-orthologues are "hyperactive", in a seizure model; knockout
   mice show "hyperactivity during the sleep cycles". Does either count?
5. **ATP1A3, impulsivity.** The knock-in mouse abstract says "abnormal impulsivity" without a direction, and the publisher
   refused the reader. The article (doi:10.1111/epi.12878) from the owner's library access would settle it.
6. **UBE3A, hyperactivity** is left to decision 9.122's gate as the owner asked: the syndrome is described with
   hyperactivity, the gene's mouse models with hypoactivity.

## What was assumed, and what was not done

- **A model with the orthologue altered was read as a source that names the gene** (Atp1a3, Scn1a, Scn8a, Hcn1, Pten,
  GalT, Slc13a5 mice; slc13a5 zebrafish). Three sources name the protein and not the gene symbol: "Cav2.2" and "alpha1B
  subunit" for CACNA1B, "GLT1" for SLC1A2, and the Na,K-ATPase alpha2 and alpha3 isoforms in PMID 17234593. If the owner reads the
  no-analogy rule as excluding orthologues or protein names, every "TIED gene-level" for hyperactivity moves to a question.
  A fly gene standing for a whole family (cacophony, for CACNA1A and CACNA1B) and another subunit (ATP6V1B2, for ATP6V1A) were
  set aside as analogy.
- **Most verdicts rest on abstracts.** Full text was read only for PMC9481245 (HCN1), PMC11788002 (GALT), PMC12047791 and
  PMC13078891 (SLC13A5), and, for negative checks, PMC7986544, PMC5302898, PMC6851695, PMC10492862, PMC12916406, PMC7296679,
  PMC4750580, PMC7359313. A "no literature found" means no abstract (or open-access body, for the genes searched that way)
  joins the gene to those words; a phenotype mentioned only in a closed full text or a supplementary table would be missed.
- **Search words** were hyperactiv*, impulsiv*, disinhibit*, hypersexual*, gambling. "Compulsive shopping" and
  "Impulse-control disorder" were not searched as phrases; the one "increased spending" met is under ABCD1.
- **Not read:** PMID 25523819 full text (publisher answered 403; no PMC copy). For POLD1/POLE the PubMed search returned 47
  hits of which 5 were read.
- **Peer review:** every source cited for a verdict is a journal article indexed in MEDLINE. Preprints met in the searches
  were not cited. GeneReviews chapters (PMID 29697234, 24006547) are cited only for adjacent, diagnosis-level statements and
  never alone for a tie; their review status was not checked.
- **Licences** were not verified. The licence statement as it appears in each saved full-text XML is printed by `ft.py` and
  is in the XML; abstracts were read through Europe PMC's REST service.
- **Quotation check:** `check_quotes.py` finds 77 quoted passages of 25 or more characters word for word in the saved pages
  (whitespace, tags and hyphen characters normalised). It is a mechanical check by this pass, not the independent one.
- The PubMed connector's answers were read in the conversation and are not saved as files; the abstracts they pointed to were
  re-read through Europe PMC and are saved (`pages/pubmed_second_source_1_*`, `_2_*`).
