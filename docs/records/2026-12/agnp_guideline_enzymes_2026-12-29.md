# What the AGNP 2026 guideline says about the enzymes of the 47 medications with no sourced clearing enzyme

Research pass of 29 December 2026, on Fable 5.2 (claude-fable-5-2) throughout. Repository at commit `859a8efd` on
`main`. The pass wrote this report and its log (`agnp_guideline_enzymes_2026-12-29.progress.md`) and nothing else: no
code, config, CSV or decision row was edited, and nothing was committed.

**Source.** Hart XM, Gründer G, Hiemke C, et al. Consensus Guidelines for Therapeutic Drug Monitoring in
Neuropsychopharmacology: Update 2026. Pharmacopsychiatry 2026;59(4):166-295. PMID 42392224, DOI 10.1055/a-2860-7861.
Licence CC BY 4.0 (verified by the session from page 91 of the PDF; not verified again here). Read from the owner's
copy, `data/raw/owner_supplied/2026-12-29/Hart_2026_AGNP_TDM_consensus_guidelines.pdf` (130 pages, SHA-256
`d99ccf0a22a79128644d41442be5e10ee2ba53c2e03221419d0e4118ca89e2b7`), with `pdfplumber` 0.11.10 under `python3 -I`.
The file was not copied, changed or committed. Nothing was fetched from any site. Page numbers below are given as
"PDF p / journal p"; the journal page is the PDF page plus 165.

**The question.** Section 9.2 of `clearing_enzyme_coverage_2026-12-08.md` lists 47 medications for which no source
read names a member enzyme. For each one the guideline covers: the enzymes it names, any fraction or rank, the exact
wording, the work it cites, and whether that agrees with the row in `proposed_clears_rows.csv`.

## 1. Summary

- **Coverage.** The guideline names 18 of the 47 somewhere in its 130 pages. **16 have a row in its Table 1** ("Enzymes
  and efflux transporters involved in the metabolism and distribution of neuropsychopharmacological compounds", PDF
  pp. 7-11 / journal pp. 172-176). Phenelzine and methsuximide are in the guideline but have no Table 1 row, so it says
  nothing on their enzymes. The other 29 are not named anywhere in it (list in section 5).
- **Member genes.** In **11** of the 16, Table 1 names at least one member enzyme outright: bromazepam,
  chlordiazepoxide, disulfiram, dothiepin, fluphenazine, flurazepam, hydroxyzine, moclobemide, oxcarbazepine,
  pergolide and primidone. In **2** more it names a family that decision 9.202 has already ruled a closed HGNC
  group: rivastigmine ("Cholinesterase", group 3435, ACHE and BCHE) and tranylcypromine ("MAO, unclear", group 4072,
  MAOA and MAOB). In the remaining 3 it names no enzyme gene: benperidol ("Unknown"), hydroxybutyrate (two enzymes by
  activity) and sulpiride ("Renal clearance" and a transporter).
- **How far those 13 can be trusted for a row** (section 2 has the reasons):
  - *Four carry the guideline's in-vivo mark (bold)* and are the firmest: bromazepam (CYP2C19, CYP3A4), dothiepin
    (CYP2C19), fluphenazine (CYP2D6) and moclobemide (CYP2C19).
  - *Rivastigmine* only repeats the family the FDA label already gives; the guideline cites no work for it.
  - *Eight need the cited work read before an edge is drawn*, because the work cited does not, by its title or its
    date, show that the named enzyme acts on the parent compound: chlordiazepoxide, disulfiram, flurazepam,
    hydroxyzine, oxcarbazepine, pergolide, primidone and tranylcypromine. The unbolded second enzymes of dothiepin and
    moclobemide (CYP2D6 in both) belong here too.
- **Fractions under decision 9.207: none.** Table 1 gives no share of dose, no share of metabolism in vitro and no
  fold change for any compound. Its only grading is bold type, a threshold on an in-vivo interaction (quoted in
  section 2), which is a yes or no and not a figure. Tables 5 to 7 give no fraction for these medications either.
- **Contradictions with a row as it stands: none.** All 18 rows hold no gene, and where a row holds a family
  (rivastigmine, phenelzine, oxcarbazepine) the guideline agrees or is silent. Three things to read with care, none a
  contradiction of the CSV: (a) moclobemide, where Table 1 lists CYP2D6 while the abstract the earlier sweep read
  (PMID 8880082, which is the guideline's own reference 469) found CYP2D6 "does not play a major role"; (b)
  disulfiram, where the cited work's title places the five CYPs on a metabolite, as section 9.2 already said of the
  papers it found; (c) hydroxybutyrate, where the guideline prints "GHB-hydrogenase" for what the label calls "GHB
  dehydrogenase".
- **The guideline is a secondary source.** Every Table 1 cell cites other works (or none) and reports no data of
  the guideline's own. A row built from it rests on one secondary source until the cited work is read, and the
  guideline is not a second independent source for any row whose first source is a work it cites.

## 2. How to read Table 1

- **Bold.** The table note (PDF p. 11 / journal p. 176): "If a co-administered representative perpetrator (inhibitors:
  Table 3; inductors: Table 4) changed the plasma concentration of the victim drug in vivo by at least 50 %, the
  respective enzyme/efflux transporter is indicated in bold." Bold was read per word from the PDF's font
  (`ThiemeArgo2011-Bold`), not by eye. **Kind of figure:** a threshold on a fold change in vivo. It is not a share
  of dose and not a share of metabolism in vitro, and the table gives the threshold only, not the measured change.
- **The table does not say which step an enzyme acts on.** The note to Table 7 (PDF p. 73 / journal p. 238):
  "Information given in this table refers to distinct metabolic degradations, whereas Table 1 considers metabolizing
  CYP enzymes for all degrading pathways." So an enzyme in a Table 1 cell may act on a metabolite and not on the
  parent. Decision 9.97 asks that a source name the gene *for that step*; for a `clears` row that step is the
  parent's removal. This is why several cells below are marked "step not shown".
- **No order is stated.** The table does not say that the first enzyme listed is the main one, so list order is not
  read as a rank here.
- **"Unknown".** The same note: "In the case of drug metabolites for which the forming enzyme(s) has/have not been
  described, “unknown” was added to the enzyme/transporter column."
- The CPIC column reads "–" for all 16 except oxcarbazepine, whose entry concerns HLA genes and not an enzyme.

## 3. Every medication checked

Order is that of section 9.2. "T1" is Table 1. Bold enzymes are marked **(bold)**. "Gene proposed" is what this pass
would put on the row under decisions 9.97 and 9.202; "hold" means a member is named but the cited work should be read
first; the session decides.

| Medication | In guideline | T1 cell (as printed) | Gene proposed | Against the row |
|---|---|---|---|---|
| articaine | no | | | |
| etomidate | no | | | |
| hydroxybutyrate | T1, PDF p8 | GHB-hydrogenase, succinic semialdehyde/ aldehyde dehydrogenase | none (activity names) | agrees in kind with the label |
| naratriptan | no | | | |
| oxcarbazepine | T1, p10 | AKR, UGT2B15, P-gp (ABCB1) | UGT2B15: hold (step not shown); AKR: none | agrees with "reductases and UGT"; adds a member |
| oxymorphone | no | | | |
| phenelzine | named, no T1 row | | none from the guideline | no statement |
| pyridostigmine | no | | | |
| remifentanil | no | | | |
| rivastigmine | T1, p10 | Cholinesterase | ACHE, BCHE (9.202), family already on the row | agrees |
| lasmiditan | no | | | |
| scopolamine | no | | | |
| benztropine | no | | | |
| butorphanol | no | | | |
| chlordiazepoxide | T1, p7 | CYP3A4, UGT | CYP3A4: hold; UGT: none | row empty |
| disulfiram | T1, p8 | CYP1A2, CYP2A6, CYP2B6, CYP2E1, CYP3A4 | hold all five (cited for a metabolite) | row empty |
| droperidol | no | | | |
| dyclonine | no | | | |
| fluphenazine | T1, p8 | CYP2D6 **(bold)**, P-gp (ABCB1) | CYP2D6 | row empty |
| flurazepam | T1, p8 | CYP2C19, CYP3A4 | hold both (cited work is from 1970) | row empty |
| hydroxyzine | T1, p9 | CYP3A4, alcohol dehydrogenase | CYP3A4: hold; alcohol dehydrogenase: none here | row empty |
| isocarboxazid | no | | | |
| mepivacaine | no | | | |
| meprobamate | no | | | |
| methohexital | no | | | |
| methsuximide | named, no T1 row | | none | no statement |
| molindone | no | | | |
| neostigmine | no | | | |
| pentazocine | no | | | |
| primidone | T1, p10 | CYP2C9, CYP2C19, CYP2E1 | hold all three (same sources as phenobarbital) | row empty |
| procaine | no | | | |
| prochlorperazine | no | | | |
| thiothixene | no | | | |
| tranylcypromine | T1, p11 | MAO, unclear | MAOA, MAOB by 9.202's reading: hold | row empty |
| trihexyphenidyl | no | | | |
| benperidol | T1, p7 | Unknown | none | agrees with the gap |
| betahistine | no | | | |
| bromazepam | T1, p7 | CYP2C19 **(bold)**, CYP3A4 **(bold)** | CYP2C19, CYP3A4 | row empty |
| dothiepin | T1, p8; Table 7, p73 | CYP2C19 **(bold)**, CYP2D6 | CYP2C19; CYP2D6: hold | row empty |
| ethotoin | no | | | |
| methysergide | no | | | |
| moclobemide | T1, p9; Table 7, p73 | CYP2C19 **(bold)**, CYP2D6 | CYP2C19; CYP2D6: hold | row empty; see tension (a) |
| pergolide | T1, p10 | CYP3A4 | hold (cited work is an inhibition screen) | row empty |
| procyclidine | no | | | |
| secobarbital | no | | | |
| sulpiride | T1, p11 | Renal clearance, P-gp (ABCB1) | none (no enzyme named) | row empty |
| thiopental | no | | | |

## 4. Detail for the 18 the guideline names

Each quotation is the Table 1 row as the PDF text gives it: name, enzyme cell, CPIC cell ("–" where empty) and
reference numbers. Reference entries are quoted from the guideline's own list (PDF pp. 93-112); none of the cited
works was opened.

### 4.1 Hydroxybutyrate (PDF p. 8 / journal p. 173)
- Row: "Gammahydroxybutyric acid (GHB)", enzyme cell "GHB-hydrogenase, succinic semialdehyde/ aldehyde dehydrogenase",
  CPIC "–", reference 236. No bold.
- Cited: 236, "Liechti ME, et al. Pharmacokinetics and pharmacodynamics of gamma-hydroxybutyrate in healthy
  subjects. Br J Clin Pharmacol 2016;81:980–988".
- Gene: **none**. Both are names of an activity, and "GHB-hydrogenase" is the guideline's own wording (the US label
  says "GHB dehydrogenase"). Neither is an HGNC group name read here, and succinic semialdehyde dehydrogenase acts on
  the metabolite, as section 9.2 already records. No figure.
- Against the row: the CSV row still reads `none named`; the guideline agrees with the label's sentence that section
  9.2's correction quotes. It is a second source for the fact that the route is a dehydrogenase, not for a gene.

### 4.2 Oxcarbazepine (PDF p. 10 / journal p. 175)
- Row: "Oxcarbazepine AKR, UGT2B15, P-gp (ABCB1) (HLA-B (A), HLA-A: no recommendation (C))" with references
  "100 , 152 , 238 , 305". No bold.
- Cited: 100, "Oda S, et al. A comprehensive review of UDP-glucuronosyltransferase and esterases for drug development.
  Drug Metab Pharmacokinet 2015;30:30–51"; 152, the CPIC HLA guideline (Phillips 2018); 238, "Barski OA, Tipparaju
  SM, Bhatnagar A. The aldo-keto reductase superfamily and its role in drug metabolism and detoxification. Drug Metab
  Rev 2008;40:553–624"; 305, "Wang P, et al. First Analysis of the Association Between CYP3A4/5, ABCB1 Genetic
  Polymorphisms and Oxcarbazepine Metabolism and Transport in Chinese Epileptic Patients [...]. J Pharm Pharm Sci
  2015;18:256–265".
- Gene: **UGT2B15 is a member named outright; hold.** Step not shown: the compound is reduced to its monohydroxy
  derivative, which is then conjugated, and Table 1 does not say whether UGT2B15 acts on the parent or on that
  derivative. Oda 2015 (a review, itself secondary) is the work to read. **AKR: no gene.** The guideline's own
  reference calls it a "superfamily"; it is a class with many members, of the kind 9.202 excludes ("UGT", "esterases").
  ABCB1 is a transporter, not a clearing enzyme.
- Against the row: agrees with "cytosolic reductases and UGT, not named" and narrows both words. Two supplied papers
  on this reduction (Malatkova 2014, Ichida 2023) belong to other passes and were not opened.

### 4.3 Phenelzine (no Table 1 row)
- Named at PDF p. 4 / journal p. 169 as a compound new to this update, and in Table 6 (PDF p. 66 / journal p. 231):
  "Phenelzine n/a n/a n/a n/a n/a n/a No DRRs calculated due to incomplete PK data/poor data basis." Its references
  (1117-1121) are on plasma levels and assays. **No enzyme statement.** The row's family (monoamine oxidase, from the
  FDA label; MAOA and MAOB under 9.202) gains nothing and loses nothing.

### 4.4 Rivastigmine (PDF p. 10 / journal p. 175)
- Row: "Rivastigmine Cholinesterase –", and the reference cell is empty. No bold.
- Gene: **ACHE and BCHE**, by decision 9.202 (group 3435), which the row already reaches from the FDA label. The
  guideline writes the singular family word and names no member.
- Against the row: agrees. Because the cell cites nothing, the guideline's basis cannot be told apart from the product
  information; it is recorded as a second document that states the family, **not as an independent second source**.

### 4.5 Chlordiazepoxide (PDF p. 7 / journal p. 172)
- Row: "Chlordiazepoxide CYP3A4, UGT – 159". No bold.
- Cited: 159, "Skov L, et al. Postmortem Brain and Blood Reference Concentrations of Alprazolam, Bromazepam,
  Chlordiazepoxide, Diazepam, and their Metabolites and a Review of the Literature. J Anal Toxicol 2016;40:529–536".
- Gene: **CYP3A4 named outright; hold.** The cited work is a post-mortem concentration study with a literature
  review, so it is at best a third-hand statement, and the step is not shown. **UGT: no gene** (a class, per 9.202).
- Against the row: the row is empty ("label silent"); nothing to contradict.

### 4.6 Disulfiram (PDF p. 8 / journal p. 173)
- Row: "Disulfiram CYP1A2, CYP2A6, CYP2B6, CYP2E1, CYP3A4 – 197". No bold.
- Cited: 197, "Madan A, Parkinson A, Faiman MD. Identification of the human P-450 enzymes responsible for the
  sulfoxidation and thiono-oxidation of diethyldithiocarbamate methyl ester: role of P-450 enzymes in disulfiram
  bioactivation. Alcohol Clin Exp Res 1998;22:1212–1219".
- Gene: **five members named outright; hold all five.** By its title the cited work identifies the enzymes acting on
  diethyldithiocarbamate methyl ester, a metabolite, in the compound's bioactivation. Putting them on the parent's
  `clears` row would move a gene from one step to another, which 9.97 bars. In vitro; no figure.
- Against the row: empty. Consistent with section 9.2 ("the papers concern its metabolite").
- Elsewhere: Table 3 (PDF p. 15 / journal p. 180) lists it as an inhibitor, "Disulfiram CYP2E1 422"; that is the
  compound acting on an enzyme, not being cleared by it.

### 4.7 Fluphenazine (PDF p. 8 / journal p. 173)
- Row: "Fluphenazine CYP2D6, P-gp (ABCB1) – 84 , 85", with CYP2D6 in bold.
- Cited: 84, "Zhou SF. Polymorphism of human cytochrome P450 2D6 and its clinical significance: part II. Clin
  Pharmacokinet 2009;48:761–804"; 85, "Zhou SF, Liu JP, Chowbay B. Polymorphism of human cytochrome P450 enzymes and
  its clinical impact. Drug Metab Rev 2009;41:89–295". Both are reviews.
- Gene: **CYP2D6**, a member named outright and bold (an in-vivo change of at least 50 % with a perpetrator; a
  threshold on a fold change, no number given). The primary study behind the bold is not identified by the cell.
- Against the row: empty; nothing to contradict.

### 4.8 Flurazepam (PDF p. 8 / journal p. 173)
- Row: "Flurazepam CYP2C19, CYP3A4 – 229". No bold.
- Cited: 229, "Schwartz MA, Postma E. Metabolism of flurazepam, a benzodiazepine, in man and dog. J Pharm Sci
  1970;59:1800–1806".
- Gene: **CYP2C19 and CYP3A4 named outright; hold both.** A 1970 paper predates the naming of these enzymes, so the
  cited work cannot be where the member names come from; the cell's real basis is not given. Step not shown (the
  guideline's Table 6 row lists N-desalkylflurazepam as the measured metabolite).
- Against the row: empty.

### 4.9 Hydroxyzine (PDF p. 9 / journal p. 174)
- Row: "Hydroxyzine CYP3A4, alcohol dehydrogenase – 123 , 243". No bold.
- Cited: 123, "Altamura AC, et al. Understanding the pharmacokinetics of anxiolytic drugs. Expert Opin Drug Metab
  Toxicol 2013;9:423–440"; 243, "Di L, et al. The role of alcohol dehydrogenase in drug metabolism: beyond ethanol
  oxidation. aaps j 2021;23:20". Both are reviews.
- Gene: **CYP3A4 named outright; hold** until one of the reviews' primary sources is read. **Alcohol dehydrogenase:
  no gene proposed here.** Whether that word resolves to exactly one closed HGNC group was not checked (this pass
  read no source but the guideline); it is a question for the session under 9.202, and Di 2021 may name the member.
- Against the row: empty.

### 4.10 Methsuximide (no Table 1 row)
- Table 6 (PDF p. 64 / journal p. 229): "Methsuximide = mesuximide = methosuximide" with "Desmethylmethsuximide" as
  the measured metabolite; Table 4 (PDF p. 17 / journal p. 182) lists it as an inducer, "Mesuximide UGT 536 , 537".
  **No statement of an enzyme that clears it.** N-demethylation is implied by the metabolite's name; no enzyme.

### 4.11 Primidone (PDF p. 10 / journal p. 175)
- Row: "Primidone CYP2C9, CYP2C19, CYP2E1 – 221 , 322 – 324". No bold.
- Cited: 221, Johannessen Landmark 2020 (Expert Opin Drug Metab Toxicol 16:227–238); 322, Anderson 2004 (Neurology
  63:S3–S8); 323, "Kapetanović IM, et al. Mechanism of valproate-phenobarbital interaction in epileptic patients.
  Clin Pharmacol Ther 1981;29:480–486"; 324, Zaccara and Perucca 2014 (Epileptic Disord 16:409–431).
- Gene: **three members named outright; hold all three.** The same four references stand on the phenobarbital row
  ("Phenobarbital CYP2C19, UGT1A4, CYP2C9, CYP2E1 – 221 , 322 – 324"), and one of them is about phenobarbital by its
  title. Phenobarbital is a metabolite of primidone, so the cell may list the metabolite's enzymes: step not shown.
- Against the row: empty. Table 4 also lists primidone as an inducer of five CYPs, which is not clearance.

### 4.12 Tranylcypromine (PDF p. 11 / journal p. 176)
- Row: "Tranylcypromine MAO, unclear – 369". No bold.
- Cited: 369, "Baker GB, et al. Metabolism of monoamine oxidase inhibitors. Cell Mol Neurobiol 1999;19:411–426".
- Gene: the word "MAO" resolves to group 4072 (MAOA and MAOB) as 9.202 reads it for phenelzine. **Hold.** The cell
  itself adds "unclear"; the compound is an irreversible inhibitor of the same enzymes (Table 6, PDF p. 69: "No DRRs
  calculated due to irreversible enzyme inhibition"), so whether MAO removes an appreciable share of it, or is named
  because it is the target, cannot be told from the cell. Baker 1999 is the work to read. No figure.
- Against the row: empty. Table 3 lists it as an inhibitor of CYP2A6 (not clearance).

### 4.13 Benperidol (PDF p. 7 / journal p. 172)
- Row: "Benperidol Unknown – 115". Cited: 115, Seiler 1994 (Psychopharmacology 116:457–463), a pharmacokinetic
  study.
- Gene: **none**. The guideline says the enzyme is unknown, which agrees with the row's gap and is itself worth
  recording as a searched-and-not-found statement by a 2026 consensus.

### 4.14 Bromazepam (PDF p. 7 / journal p. 172)
- Row: "Bromazepam CYP2C19, CYP3A4 – 123 , 124", both enzymes in bold.
- Cited: 123, Altamura 2013 (as above); 124, "Ochs HR, et al. Bromazepam pharmacokinetics: influence of age, gender,
  oral contraceptives, cimetidine, and propranolol. Clin Pharmacol Ther 1987;41:562–570".
- Gene: **CYP2C19 and CYP3A4**, members named outright, each bold (in-vivo change of at least 50 %; threshold on a
  fold change). Caution: the one primary work cited is from 1987 and by its title tests cimetidine and propranolol,
  neither a selective probe, so the attribution to these two members probably comes through the review.
- Against the row: empty ("no source read").

### 4.15 Dothiepin (PDF p. 8 / journal p. 173; Table 7, PDF p. 73 / journal p. 238)
- Row: "Dothiepin (dosulepin) CYP2C19, CYP2D6 – 200", CYP2C19 in bold, CYP2D6 not.
- Table 7 row: "Dothiepin = dosulepin N-Desmethyldothiepin 0–1.4 (n = 50) CYP2C19 867" (column "Major CYP enzymes
  involved"). This one does name the step: N-demethylation of the parent by CYP2C19.
- Cited: 200, "Yu DK, et al. Pharmacokinetics of dothiepin in humans: a single dose dose-proportionality study. J
  Pharm Sci 1986;75:582–585", which by date and title cannot name the CYPs; 867 in the reference list is "Zhong Y, et
  al. Effect of CYP2D6 * 10 and APOE polymorphisms on the efficacy of donepezil [...]", a paper on another compound,
  so the Table 7 reference looks like a slip in the guideline.
- Gene: **CYP2C19** (named outright, bold in Table 1, and tied to the parent's N-demethylation in Table 7).
  **CYP2D6: hold** (named, not bold, step not shown). Neither cited work supports either; a primary source is owed.
- Against the row: empty.

### 4.16 Moclobemide (PDF p. 9 / journal p. 174; Table 7, PDF p. 73)
- Row: "Moclobemide CYP2C19, CYP2D6 – 285", CYP2C19 in bold, CYP2D6 not.
- Cited: 285, "Gram LF, et al. Moclobemide, a substrate of CYP2C19 and an inhibitor of CYP2C19, CYP2D6, and CYP1A2: a
  panel study. Clin Pharmacol Ther 1995;57:670–677", a primary in-vivo study whose title names the compound a
  substrate of CYP2C19.
- Table 7: "Moclobemide Moclobemide N-oxide 0.8–2.5 (n = 6) 469", with the enzyme column empty; 469 is "Hartter S, et
  al. The role of cytochrome P450 2D6 in the metabolism of moclobemide. Eur Neuropsychopharmacol 1996;6:225–230".
  Table 3 (PDF p. 16) lists it as an inhibitor of CYP2C19 and CYP2D6.
- Gene: **CYP2C19** (named outright, bold, and the cited primary work's title says so). **CYP2D6: hold.** Tension (a):
  section 9.2 records that the abstract of PMID 8880082, which is this reference 469, finds CYP2D6 "does not play a
  major role"; the title of Gram 1995 names CYP2D6 among the enzymes the compound inhibits, not those that clear it.
  So Table 1's unbolded CYP2D6 is at most a minor route. The N-oxidation the sweep found (flavin-containing
  monooxygenase, PMID 11531003) is not in Table 1 at all.
- Against the row: empty; no contradiction of the CSV.

### 4.17 Pergolide (PDF p. 10 / journal p. 175)
- Row: "Pergolide CYP3A4 – 318". No bold.
- Cited: 318, "Wynalda MA, Wienkers LC. Assessment of potential interactions between dopamine receptor agonists and
  various human cytochrome P450 enzymes using a simple in vitro inhibition screen. Drug Metab Dispos
  1997;25:1211–1214".
- Gene: **CYP3A4 named outright; hold.** By its title the cited work screens the compound as an *inhibitor* of CYP
  enzymes in vitro; inhibition of an enzyme does not show clearance by it. Read the paper before an edge is drawn.
- Against the row: empty.

### 4.18 Sulpiride (PDF p. 11 / journal p. 176)
- Row: "Sulpiride Renal clearance, P-gp (ABCB1) – 255". No bold. The levosulpiride row (PDF p. 9) cites the same work.
- Cited: 255, "Cho HY, Yoo HD, Lee YB. Influence of ABCB1 genetic polymorphisms on the pharmacokinetics of
  levosulpiride in healthy subjects. Neuroscience 2010;169:378–387", a study of the single enantiomer.
- Gene: **none**. No enzyme is named; "Renal clearance" says the compound leaves unchanged, and ABCB1 is a
  transporter. The statement would support moving sulpiride to the class of section 9.3 (no enzyme clears it to an
  appreciable extent) once a source on the racemate itself says so; the guideline's cell rests on the enantiomer.
- Against the row: empty.

## 5. The 29 the guideline does not name

Searched over all 130 pages by name, by synonym (hyoscine, benzatropine, tiotixene, dosulepin, mesuximide, oxybate)
and by word stem, to catch a name split across a line: articaine, etomidate, naratriptan, oxymorphone, pyridostigmine,
remifentanil, lasmiditan, scopolamine, benztropine, butorphanol, droperidol, dyclonine, isocarboxazid, mepivacaine,
meprobamate, methohexital, molindone, neostigmine, pentazocine, procaine, prochlorperazine, thiothixene,
trihexyphenidyl, betahistine, ethotoin, methysergide, procyclidine, secobarbital and thiopental. Most are
anaesthetics, analgesics, anticholinergics or migraine medications, outside the guideline's scope. For these the
guideline is not a route, and section 9.2's other routes stand.

## 6. Works a later pass would read (named by the guideline; none opened here)

- Moclobemide: Gram 1995 (ref 285), for CYP2C19 in vivo and any figure. Likely the best single gain.
- Fluphenazine: Zhou 2009 (refs 84, 85) and through them the primary interaction study behind the bold.
- Bromazepam: Altamura 2013 (ref 123), Ochs 1987 (ref 124). Dothiepin: a primary source is owed; refs 200 and 867 do
  not serve.
- Oxcarbazepine: Oda 2015 (ref 100) for the step UGT2B15 acts on; Barski 2008 (ref 238) for an AKR member.
- Tranylcypromine: Baker 1999 (ref 369). Hydroxyzine: Di 2021 (ref 243). Pergolide: Wynalda 1997 (ref 318).
- Disulfiram: Madan 1998 (ref 197). Primidone: Anderson 2004 (ref 322), Zaccara 2014 (ref 324). Chlordiazepoxide:
  Skov 2016 (ref 159). Flurazepam: no usable reference is given.

## 7. What was not checked

- No cited work was opened, so every "hold" above is a reading of a title, a date and the table, not of the work.
- The quotations are the PDF's text layer as `pdfplumber` gives it, row by row; cell boundaries were inferred from
  the column order and, for bold, from the font of each word. The pages were not rendered and read as images. In
  the reference entries a hyphen at a line break was closed up and "[...]" marks words left out.
- Whether "alcohol dehydrogenase" or "AKR" resolves to exactly one closed HGNC group was not looked up.
- Tables 2 to 4 were read only where one of the 18 appears in them; the running text (PDF pp. 12-56, 74-91) was
  searched by name and not read through, and no passage there names an enzyme for any of the 47.
- Medications outside the 47 were not checked, so this report says nothing on whether Table 1 agrees with the rows
  that already hold a gene.
- The licence was not verified again, no `docs/references.bib` entry was built, and the mechanical check that each
  quotation is word for word in the PDF is owed to an Opus step, as CLAUDE.md assigns it.
