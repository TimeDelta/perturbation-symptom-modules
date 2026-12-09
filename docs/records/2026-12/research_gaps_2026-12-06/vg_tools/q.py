import re,sys,unicodedata
D='pages_genetic/'
Q=[
("PMC11810702","the precise mechanisms by which specific metabolic deficits contribute to distinct psychiatric phenotypes remain largely unknown. This challenge is further complicated by the general underreporting and limited characterization of psychiatric symptoms in individuals with metabolic diseases."),
("PMC11810702","424 IEMs were associated with psychiatric deficits, representing 26.2% of all conditions surveyed"),
("PMC11752161","Neuropsychiatric symptoms can be seen at presentation of almost all IEMs that affect the central nervous system (CNS)."),
("PMC11752161","preceded diagnosis by 8–10 years in 85% of cases"),
("PMC12023381","the relevance of a rare genetic diagnosis, and/or the molecular pathway affected by a rare variant, with respect to psychotropic medication management for most children with NDDs is unknown, and is a recognized clinical and research priority for this community"),
("PMC12023381","We were underpowered given small sample sizes"),
("PMC12700805","Rare genetic factors have been shown to substantially contribute to mental illness, but so far, no precision treatments for mental disorders have been described."),
("PMC12700805","four individuals with GRIN2A_null_-related mental disorders were treated open label"),
("PMC12700805","all four individuals experienced phenotypic improvements"),
("PMC8656349","Gene dosage is important in many such disorders, with too much or too little causing symptoms, presenting challenges in titrating therapy"),
("PMC8656349","This reporting bias, which is likely to be present for most RGDs, complicates comparisons across neuropsychiatric domains and between RGDs."),
("PMC9897196","caused by GoF variants, tend to respond to sodium channel blockers (SCBs), whereas those with LoF variants do not"),
("PMC13156037","10 out of 11 drugs tested found to ameliorate at least one mutant behavioral phenotype in vivo"),
("PMC13156037","It remains unclear how disrupting NDD genes with distinct functions yields similar outcomes."),
("PMC13156037","was highly cell-type-specific"),
("PMC13156037","convergent networks did not predict behavioral stratification of zebrafish mutants"),
("PMC12462468","Despite the clear clinical need, predicting molecular disease mechanisms remains difficult"),
("PMC12462468","43% of dominant and 49% of mixed-inheritance genes harbouring both loss-of-function and non-loss-of-function mechanisms"),
("PMC12462468","different disease phenotypes of the same gene may require distinct treatment strategies tailored to the underlying mechanism"),
("PMC9259657","nearly all the VEPs we tested perform worse on DN and GOF mutations"),
("PMC10688473","To date, effective, practical methods for distinguishing GOF and LOF variants are lacking."),
("PMC9742861","it remains mostly unknown whether the deletion- and duplication-associated phenotypes for reciprocal GDs are driven by the same bidirectionally dosage sensitive gene or by two (or more) independent haploinsufficient and triplosensitive genes."),
("PMC11977994","our analysis does not account for direction of effect, either of the drug (agonist vs. antagonist) or of the genetic association. This is primarily due to a lack of annotations in the source databases we used."),
("PMC12488494","efforts to predict gene-disease-specific DOE also remain limited"),
("PMC12488494","a macro-averaged AUROC of 0.59"),
("PMC12325985","only a few of the genes having more than 15 GoF and 12 LoF variants"),
("PMC11568765","22% of the associations exhibited a mirror effect"),
("PMC13347943","average LoF and duplication effects are in the same direction, as we observe for many traits"),
("PMC12781092","One crucial limit to the predictive power of these networks is the lack of information on the logic of the interactions, namely the direction of signal flow and its activation/repression effect (sign)."),
("PMC7615290","it remains unexplained why many different CNVs escalate vulnerability for the same developmental and psychiatric disorders"),
("PMC9812786","Understanding where and how convergence arises between genetic variation and neurodevelopmental processes, and how this relates to the distinct psychiatric manifestations associated with certain pathogenic risk variants, remains a challenge for the field."),
("PMC12283356","we lack a coherent mapping of genetic variation to phenotypes."),
("PMC11835590","genotype explained limited variation in these scores (η² between 11.8 and 21.4%), indicating more convergence than divergence in autism phenotype across rare variant genotypes"),
("PMC8022239","variability between groups was low (1% to 21% depending on trait)"),
("PMC13020049","It remains unclear to what extent this phenotypic diversity can be attributed to the disease-causing genes"),
("PMC13020049","resulted in only a modest improvement in predictions"),
("PMC10998895","less than 10% of publications provided details regarding neuropsychiatric diagnoses and “behavioural issues”"),
("PMC10767975","the subjective and contextual nature of behavioral abnormalities creates challenges for representation as ontology terms"),
("PMC10767975","two workshops in 2023 to create new behavioral terms and improve the structure of the behavioral portion of the HPO"),
("PMC12820783","ontologies remain largely absent in mental health research and clinical care"),
("PMC11017562","We currently know little about the psychiatric phenotypes of rare genetic variants associated with ASD"),
("PMC11017562","the extent to which psychiatric phenotypes differ across these groups remains unclear."),
("PMC7710064","we consider the absence of knowledge about an association as a negative association"),
("PMC7710064","However, current gene–phenotype associations in databases are not complete"),
("PMC7710064","The reason for this nearly perfect prediction is that most of the OMIM diseases are associated with only one gene and share almost same phenotype annotations as their associated genes"),
("PMC12184500","benchmarking data used for validation are severely biased to the extent that a simple predictive model that uses bias as the only feature outperforms sophisticated models"),
("PMC12184500","this bias persists even when different network snapshots are used for evaluation"),
("PMC10848215","We discover that performance attributable to factors other than degree is often only a small portion of overall performance."),
("PMC13242216","may introduce bias as the model can “memorize” known associations rather than learning generalizable patterns from phenotype data alone (Alghamdi et al. 2022), or predict entirely based on the number of times a certain disease or gene was seen during training (Smaili et al. 2019)"),
("PMC9345000","genomic associations have largely been established for categorical diagnoses but the effects of variants on multiple phenotypes and dimensional traits has not been investigated on a large scale"),
("PMC9345000","very little is known about the mechanisms by which genomic variants increase risk for NPDs"),
("PMC9345000","non-additive effects involving variants at different loci remain elusive"),
("PMC10213133","the dimensions that contribute to this risk remain unclear"),
("PMC13338134","the biological mechanisms underlying this variability remain poorly understood"),
]
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('“','"').replace('”','"').replace('’',"'").replace('–','-').replace('—','-').replace('‐','-').replace('_','')
    return re.sub(r'\s+',' ',s).lower()
def loose(s): return re.sub(r'[^a-z0-9]','',norm(s))
for f,q in Q:
    t=open(D+f+'.txt',encoding='utf-8',errors='replace').read()
    if norm(q) in norm(t): r='EXACT'
    elif loose(q) in loose(t): r='LOOSE'
    else:
        w=loose(q); lt=loose(t); k=len(w)
        while k>10 and w[:k] not in lt: k-=5
        r='MISS (prefix match %d/%d chars)'%(k,len(w))
    print(r,f,q[:70])
