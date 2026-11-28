# Decision 9.28 and amendment item 31: the EMA assessment reports, read

Status: a record. Read on Fable on 28 November 2026, continued from the pass of 27 November 2026, which fetched every
document and stopped before the reading. Nothing is ruled. Row 9.28 of `docs/open_decisions.md` and the tables are not
edited: the commits that add this record leave `docs/open_decisions.md`, `configs/ema_assessment_reports.csv`,
`docs/data_sources.md` and `docs/records/2026-10/pet_occupancy_feasibility.md` as they were, and the text that sections
6 and 7 propose for them is kept below as a proposal for the owner and the session, since the pass leaves the choices
it rests on to the owner. The pass's saved copies, extracted texts, working scripts and progress log are in
`data/raw/public_pages/fable_passes_2026-11-27/decision_9_28/` (`pages/`, `work/`, `report.progress.md`), which git does
not track; the `pages/` and `work/` paths below are relative to that folder. Its readings table is committed beside
this record as `decision_9_28_epar_readings_2026-11-28.csv`, an attachment of this record: the cells that faults M2,
M3, M9, M10 and M13 reach are corrected, a last column `corrected_on_commit` names each correction, and `saved_copy` is
written from the repository root. Its bibliography entries are merged into `docs/references.bib`, with M5 to M8
corrected in their notes.

An independent quote check of the pass's 197 quotations against the saved copies and the repository
(`data/raw/public_pages/fable_2026-11-28/quote_check_decision_9_28.md`, also not tracked) found the transcription sound
and found thirteen faults, M1 to M13, all corrected on commit and marked "(corrected on commit)" where they occur here
(M6 and M7 occur only in the bibliography notes; section 9 lists where each is corrected). Four of them change what the
pass says: the ellipsis in the cariprazine PET quotation hid a change of study, so the doses read as the wrong study's
(M1); guanfacine's report does say something on rat brain (M2); agomelatine's report has an in vivo rat CNS sentence
(M3); and bupropion is in the `bb9895c` table as admitted with a Kp,uu,brain of 2.0 (1.0-3.3), so the pass's "not
found" holds only for the four drugs the check names (M4). Section 10 lists what the check could not verify from disk
(U1 to U8). The pass reports that the PubMed connector's replies each carry an "important_legal_notice" addressed to
the assistant, saying the tool's user "MUST ALWAYS" attribute PubMed and include DOI links; it was not treated as an
instruction. Neither the pass nor the check found text addressed to an AI assistant in the EMA pages and documents, the
Europe PMC records or the Health Canada responses.

Read on Fable. Started 27 November 2026, stopped at Fable's limit after the fetching, continued and finished 28
November 2026. Progress log: `report.progress.md`. Readings table: `ema_assessment_report_readings.csv` (committed as
`docs/records/2026-11/decision_9_28_epar_readings_2026-11-28.csv`). Bibliography entries: `bib_entries.bib` (merged
into `docs/references.bib`). Nothing in the repository was edited.

## 1. What was read

One assessment document per drug for the 23 drugs of `configs/ema_assessment_reports.csv` (16 "newer drug lacking a
Kp,uu,brain or a central-exposure chain", 7 item 31(a) failures), each fetched from `www.ema.europa.eu` with
`experiments/read_public_page.py` on 27 November 2026 and saved in `pages/` with its address, time and SHA-256 (the
sidecar `.json` beside each file; `work/fetch_log.jsonl` lists all 59 requests). Nine PDFs first answered HTTP 429 and
all nine were read on retry at 15-second pacing, so no retry is owed. Every document was read in full text
(`pdftotext -layout`, in `work/text/`), searched for brain, CNS, central, barrier, occupancy, PET, CSF and
autoradiography sentences, and each quotation used below was checked by script against the extracted page
(`work/build_readings.py`: 23 rows, 0 quotations not found).

| drug | document read | EMA reference, date | pages | saved copy (SHA-256 begins) |
|---|---|---|---|---|
| agomelatine | Valdoxan, CHMP assessment report | EMEA/655251/2008, 20 Nov 2008 | 66 | `pages/8f09ec9f37a40fbc.pdf` |
| brexpiprazole | Rxulti, assessment report | EMA/556923/2018, 31 May 2018 | 172 | `pages/fc214abe90e135ad.pdf` |
| brivaracetam | Briviact, assessment report | EMA/CHMP/822086/2015, 19 Nov 2015 | 121 | `pages/351b0fb440b19b71.pdf` |
| bupropion | Mysimba (naltrexone/bupropion), assessment report | EMA/805547/2015, 18 Dec 2014 | 135 | `pages/b66c70c005ea33eb.pdf` |
| cariprazine | Reagila, assessment report | EMA/CHMP/353055/2017, 18 May 2017 | 162 | `pages/6496fc3c47c6f838.pdf` |
| desvenlafaxine | Pristiqs, withdrawal assessment report (Day 180) | EMEA/207284/2008, 15 Nov 2007 | 29 | `pages/a7f207c1ace78b9c.pdf` |
| guanfacine | Intuniv, assessment report | EMA/CHMP/534329/2015, 23 Jul 2015 | 88 | `pages/2bf257e95744ad7a.pdf` |
| istradefylline | Nouryant, refusal assessment report | EMA/CHMP/446813/2021, 11 Nov 2021 | 344 | `pages/bb8dad9c6271b20b.pdf` |
| lurasidone | Latuda, assessment report | EMA/113836/2014, 23 Jan 2014 | 147 | `pages/f82ea122ab8c955a.pdf` |
| milnacipran | Impulsor, refusal assessment report | procedure EMEA/H/C/001122; cover undated, refusal 19 Nov 2009 per EMA's page | 50 | `pages/9b42bfdbffe7a4b8.pdf` |
| pitolisant | Wakix, assessment report | EMA/828546/2015, 19 Nov 2015 | 102 | `pages/8df6c2f6f76fae49.pdf` |
| sodium oxybate | Xyrem, scientific discussion | undated module | 30 | `pages/78551abfd816ea9f.pdf` |
| solriamfetol | Sunosi, assessment report | EMA/686622/2019, 14 Nov 2019 | 128 | `pages/8405642e4f121a69.pdf` |
| topiramate | Qsiva (phentermine/topiramate), refusal assessment report | EMA/CHMP/108692/2013, 21 Feb 2013 | 91 | `pages/7fb365805ac41e2d.pdf` |
| vortioxetine | Brintellix, assessment report | EMA/699150/2013, 24 Oct 2013 | 159 | `pages/2c01c880ac4273a7.pdf` |
| zuranolone | Zurzuvae, assessment report | EMA/264858/2025, 24 Jul 2025 | 156 | `pages/7dfeba31185018a1.pdf` |
| dextromethorphan | Nuedexta (dextromethorphan/quinidine), assessment report | EMA/CHMP/80029/2013, 25 Apr 2013 | 70 | `pages/cae7439b8521fa56.pdf` |
| valdecoxib | none exists (see 4); Dynastat (parecoxib), scientific discussion, read instead | undated module | 20 | `pages/4a46ecf847885ff2.pdf` |
| celecoxib | Onsenal, scientific discussion | updated until 1 May 2004 | 32 | `pages/f5e0f9dd06382c6d.pdf` |
| ketoprofen | Diractin gel, withdrawal assessment report | EMEA/CHMP/435233/2008, 23 Oct 2008 | 24 | `pages/4b2fe819f3e3ad33.pdf` |
| pioglitazone | Actos, scientific discussion | updated until 1 Oct 2003 | 24 | `pages/e7cdf6a37dbd1375.pdf` |
| ribavirin | Rebetol, scientific discussion | updated until 5 Sep 2004 | 26 | `pages/283b23a6aceae95f.pdf` |
| ibuprofen | Pedea, scientific discussion | undated module | 49 | `pages/7a52868138ff7872.pdf` |

Four quotations (Xyrem p13 "The precise mechanism ...", Nuedexta p12 and p13, Onsenal p7) come from documents that
EMA overprints with "Medicinal product no longer authorised"; `pdftotext` interleaves the watermark's letters between
lines ("anti- uc cataplectic"), and those letters are removed in the quotations here. Every other quotation of
sections 2 to 6 was matched verbatim against the extracted text or the saved record (92 checked), but one (corrected
on commit, M5): section 2's ">= 7.6-fold", where the source has "≥ 7.6-fold", now corrected there.

Not read: the other products of the same drugs (17 further pioglitazone products, 5 ribavirin, 2 ibuprofen, Thymanax
and the two refused 2006 agomelatine applications, Paxneury, Ozawade, Milnacipran Pierre Fabre Medicament). They are
generics, duplicates or combinations of the originator read here; none was opened, so nothing is claimed about them.

## 2. The headline: what the reports give and what they do not

1. **No report gives a Kp,uu,brain.** No unbound brain-to-plasma ratio and no unbound brain concentration appears in
   any of the 23 texts (search for "Kp,uu", "unbound ... brain", "brain ... unbound", "free fraction", "brain ECF",
   "interstitial": one near-hit, Sunosi p28, "The duration of exposure to solriamfetol in brain ECF was longer than
   the duration observed in plasma", with no value). So the reports do **not** close part (c) as item 31 registers it
   ("a measured penetration at or above 0.1"). Row 9.28 says "EPARs reach the part (c) gap"; they reach it with
   evidence of a different kind, not with the registered quantity.
2. **What they give for the 16 newer drugs** (section 3 quotes each):
   - human PET occupancy at the mechanism target, with numbers: **brexpiprazole, cariprazine, istradefylline,
     lurasidone, vortioxetine** (5);
   - an animal **total** brain-to-plasma ratio as a number: **brivaracetam** ("close to unity"), **cariprazine**
     ("≥ 7.6-fold"; corrected on commit, the pass wrote ">=", M5), **istradefylline** (Kp 1.69 to 2.21) (3, two of
     them also in the PET group);
   - a human CSF-to-plasma ratio: **cariprazine** (5%-10%);
   - a qualitative statement only, with no number of any kind (nine; corrected on commit, the pass counted eight,
     M2): agomelatine (an in vitro model, and an in vivo rat sentence, section 3; corrected on commit, the pass wrote
     "in vitro model only", M3), desvenlafaxine, guanfacine (published rat and foetal brain distribution, no ratio;
     corrected on commit, M2), milnacipran, pitolisant, sodium oxybate, solriamfetol ("similar to blood"), topiramate,
     zuranolone;
   - nothing on brain distribution (one; corrected on commit, the pass counted two, M2): bupropion (Mysimba relies on
     literature and does not name the brain for bupropion; corrected on commit, the pass wrote "does not name the
     brain", M12: the p23 Distribution paragraph has "Detectable radioactivity could be observed in brain and plasma
     96 hours post dosing.", which follows a naltrexone sentence and so by context belongs to the naltrexone
     autoradiography). The pass also put guanfacine here, reading the report's sentence that a brain distribution lag
     "was not observed"; the same paragraph continues "However, published information indicates that the parent drug
     may be the major constituent of the radioactivity in the rat brain." (corrected on commit, M2; section 3).
     Vortioxetine has no non-clinical brain statement either; its PET is its evidence, as lurasidone's rat statement
     carries no ratio;
   - **three statements that read against high penetration** (corrected on commit, the pass found two, M3):
     desvenlafaxine, "the radioactivity tissue: plasma ratio was low in the brain" (Pristiqs p9), and brexpiprazole,
     "Concentrations in the CNS were generally lower than in plasma" (Rxulti p29, rat), both drugs still showing a
     central effect in the same reports; and agomelatine, "The levels in the CNS were relatively low and quickly
     eliminated." (Valdoxan p9, rat distribution).
3. **Part (a), a stated central action.** For the 16 newer drugs every report states or implies a central action;
   six assert it in a sentence that names the drug (brivaracetam, bupropion, desvenlafaxine, pitolisant, sodium
   oxybate, and lurasidone by its brain occupancy), the rest hedge ("suggest", "hypothesized", "not fully
   understood") or name a receptor location, and topiramate's report states no site at all. For the 7 item 31(a)
   failures: **one** report has a sentence of the kind item 31(a) asks for, **dextromethorphan** ("Dextromethorphan is
   the pharmacologically CNS-active component of Nuedexta", p13), and dextromethorphan is one of the two drugs whose
   exclusion rests on "no label section read", the case item 31(b) sends to a second agency. The other six give
   nothing: celecoxib only a penetration sentence, the rest silence, except that pioglitazone's report has a CNS
   safety-pharmacology sentence, "Pioglitazone did not exert relevant effects on the CNS or ANS in mice and cats" (Actos
   p3), of the same kind as the ribavirin one quoted in section 4 (corrected on commit, M13).

## 3. The 16 newer drugs, report by report

Format: (a) = the sentence nearest to a stated central action; (c) = what the report says about brain exposure. Page
numbers are PDF pages; sections are the report's own headings. All full text.

**agomelatine** (Valdoxan). (a) "In vivo, agomelatine elicited a dose-dependent elevation in extracellular levels of
both dopamine and noradrenaline in the frontal cortex of freely moving rats, which probably involves blockade of
5-HT2C receptors." (p17, 2.4 Clinical aspects, Mechanism of action). (c) "In an in vitro blood-brain barrier model,
agomelatine and 7DP cross at a high grade, 3HP at an intermediate and DAPACID at a low grade." (p10, 2.3 Non-clinical
aspects, Pharmacokinetics). (c, rat, in vivo) "The levels in the CNS were relatively low and quickly eliminated." (p9,
Pharmacokinetics, rat distribution; corrected on commit, M3: the pass missed this sentence, which reads against high
penetration as the desvenlafaxine sentence does). No in vivo brain concentration, no PET, no CSF. The report has more
than the two sentences with "brain" or "CNS" about the drug that the pass counted (corrected on commit, M3): besides
p9, at least "studies assessing CNS safety" (p8), "CNS depression at high doses" (p8), "a dose-related sedatory effect
of agomelatine on the CNS" (p10) and "main CNS-related effects of agomelatine were slight CNS depressant action" (p62).

**brexpiprazole** (Rxulti). (c, human PET, single dose, healthy subjects, study 331-07-202) "plasma brexpiprazole
concentration up to ~64 ng/mL (reached after 6 mg brexpiprazole administration) corresponded to more than 80%
(Omax=89.2%, EC50=8.13 ng/mL) and 90% (Omax=95.4%, EC50=7.75 ng/mL) dopamine D2/D3 receptor occupancy in the putamen
and caudate nucleus, respectively." (p61, 2.4.3 Pharmacodynamics). (c, steady state, patients, study 331-09-219) "A
higher receptor occupancy was observed following treatment with brexpiprazole 4 mg/day vs 1 mg/day (67% vs. 27% for
D2 and 45% vs. 28% for 5-HT2A, respectively). D3 receptors resulted bound only upon administration of brexpiprazole
4 mg/day (31%). Negligible occupancy was detected at 5-HT1A receptors and SERT" (p62, same section). (c, rat)
"Concentrations in the CNS were generally lower than in plasma and were quantifiable up to 24 hr post-dose in males"
(p29, 2.3.3 Pharmacokinetics, Distribution), and of the major metabolite, "DM-3411 brain penetration has been shown
to be poor" (p56). **The report disagrees with itself and with the publication of the same study**: p84 gives
"predicted steady-state D2 receptor occupancies of 79.3% at brexpiprazole 1 mg/day, 88.8% at brexpiprazole 2 mg/day,
and 95.1% at brexpiprazole 4 mg/day", against the 27% and 67% it reports as observed on p62; and Girgis et al. 2020
(section 5) report 64% and 80% for that study.

**brivaracetam** (Briviact). (a) "Brivaracetam (also referred to as BRV in this report) binds to SV2A in the brain,
which is believed to be the primary mechanism for its anticonvulsant activity." (p10, 2.1 Introduction, About the
product). (c) "PK/PD studies in audiogenic seizure-prone mice showed that BRV distributed rapidly to the target brain
tissues. Brain concentrations peaked at 15 minutes after oral dosing and directly paralleled pharmacological
activity, without any time delay or hysteresis. In mice and rats, brain-to-plasma ratios equilibrated very rapidly
and were close to unity irrespective of the dosing route or gender or sampling time." (p24, 2.3.3 Pharmacokinetics
(PK), Distribution). Also "BRV is a not a substrate of P-glycoprotein (P-gp) transport protein" (p39). A total ratio,
not an unbound one; no human PET in this report (the repository already holds PMID 30924924 for it).

**bupropion** (Mysimba, with naltrexone). (a) "Furthermore, both bupropion and naltrexone act in the mesolimbic
reward system to influence eating behaviour." (p12, 2.1 Introduction), and "Bupropion is a selective inhibitor of the
neuronal re-uptake of catecholamines (noradrenaline and dopamine)." (p43, 2.4.3 Pharmacodynamics). (c) nothing for
the brain: "The result of the literature tissue distribution study reveals that Bupropion is widely distributed in
body tissue. The majority of the parent compound and its metabolites are primarily distributed to the elimination
organs (e.g. liver and kidney)." (p23, 2.3.3). The same paragraph's "Detectable radioactivity could be observed in
brain and plasma 96 hours post dosing." follows a naltrexone sentence and by context belongs to the naltrexone
autoradiography, so the brain is not named for bupropion (corrected on commit, M12). The two PET studies in the report
are of naltrexone at opioid receptors, not of bupropion.

**cariprazine** (Reagila). (c, rat) "Cariprazine readily crosses the blood-brain barrier after oral administration in
rats (brain-to-plasma AUC ratio was ≥ 7.6-fold)." (p19, 2.4.3 Pharmacokinetics, Distribution). (c, human CSF) "The
concentrations of cariprazine, DCAR, and DDCAR in cerebrospinal fluid were approximately 5%-10%, 4%-6%, and 3%-8% of
the respective concentrations in plasma following subchronic administration for 15 days." (p38, 2.5.2
Pharmacokinetics, Distribution). (c, human PET) "In study RGH-MD-14 performed in patients with schizophrenia, maximum
occupancy of ≥ 90% of the D3/D2 receptors at 3 mg/day; at a 1.5-mg/day dose, 76% to 86% occupancy of the D3/D2
receptors was observed across all brain regions including basal ganglia structures, i.e., caudate nucleus, putamen,
and nucleus accumbens. In study RGH-PK-15, near complete receptor occupancy at both D2 and D3 receptor types was
observed at 12 mg/day after 15 days of dosing for cariprazine and its metabolites in patients with schizophrenia. At
the lowest dose of 1 mg/day, mean D3 and D2 occupancy was 76% (range 58% to 89%) and 45% (range 14% to 64%),
respectively. At the dose of 3 mg/day, mean D3 and D2 occupancy was 92% (range 86% to 96%) and 79% (range 68% to 88%),
respectively." (p43, 2.5.3 Pharmacodynamics, under the heading "D3/D2 Receptor Occupancy" on p42). (Corrected on
commit, M1: the pass's quotation put "[...]" where the RGH-PK-15 sentence stands, so the 1 and 3 mg/day figures read as
RGH-MD-14's; they are RGH-PK-15's, which section 5 names correctly. RGH-MD-14 used [18F]fallypride in 8 patients for 14
days (Reagila p34). The pass cited "p42-43"; the quotation is wholly on p43.) **This supplies the number
`docs/records/2026-10/pet_occupancy_feasibility.md` lists as unread for cariprazine.**

**desvenlafaxine** (Pristiqs, application withdrawn; indication was vasomotor symptoms). (a) "DVS blocks the reuptake
of both 5-HT and NE in the brain causing an increase in their levels in the extracellular spaces in the brain." (p6,
II. EXECUTIVE SUMMARY / II.1 Problem statement; corrected on commit, M9: the pass wrote "introduction", a heading the
document does not have). (c) "The radioactivity tissue: plasma ratios were highest in the urinary bladder, liver,
kidney, and the gastrointestinal tract, while the radioactivity tissue: plasma ratio was low in the brain. [...] The
brain: plasma ratios in two brain penetration studies were higher than in the tissue distribution study." (p9,
Pharmacokinetics), and "the major metabolites of desvenlafaxine do not partition into brain tissues" (p10). No number.

**guanfacine** (Intuniv). (a) "Guanfacine HCl is a selective alpha2–adrenergic agonist. Its mechanism of action in
ADHD is not fully understood; however, non-clinical data suggest it acts by stimulating alpha2A-adrenoreceptors
located in the locus coeruleus (midbrain), which projects to the prefrontal cortex" (p7, 2.1 Introduction, About the
product); also "guanfacine may improve cognitive and behavioural performance by an action at postsynaptic
α2A-adrenoceptors in the frontal cortex" (p13, 2.3.1 Pharmacology; corrected on commit, M10: the pass's "α 2A
-adrenoceptors" kept the extractor's subscript spaces). (c) qualitative statements from the literature, with no ratio
(corrected on commit, M2: the pass wrote "(c) none"): "This may explain why a lag-time of distribution to brain tissue
(reported in literature, of interest in view of its central site of action) was not observed. The range of sampled
tissues was limited." (p16, 2.3.2 Pharmacokinetics, Distribution). The same paragraph continues "However, published
information indicates that the parent drug may be the major constituent of the radioactivity in the rat brain.", gives
a pregnant-rat study "with data in brain, liver, blood and placenta of pregnant female rats, in foetal brain and liver
and in amniotic fluid", in which "the concentration in foetal brain was relatively high and only little lower (early
time points) or even higher (late time points) than that in the maternal brain" (p16), and p17 adds "According to
published information, radioactivity in tissues (brain, liver, foetus) consists for a larger part of unchanged parent
compound than radioactivity in plasma."

**istradefylline** (Nouryant, refused). (a) "Istradefylline is a selective adenosine A2A receptor antagonist. Among
four adenosine receptor subtypes (A1, A2A, A2B and A3) within the human central nervous system, the adenosine A2A
receptor is located almost exclusively in the basal ganglia. [...] It is hypothesized that blockage of the A2A
receptors by istradefylline reduces the excitability of this indirect pathway" (p82, 2.4.3 Pharmacodynamics,
Mechanism of action). (c, rat) "The brain-to-plasma concentration ratios (Kp) for istradefylline and its metabolites
ranged from 1.69 to 2.21 for istradefylline and from 1.42 to 2.85 for M1 at 0.5 to 6 hours after administration"
(p25, 2.3.2 Pharmacokinetics; 3 mg/kg oral 14C-istradefylline). (c, human PET, study 6002-EU06, 12 healthy men, 14
days) "PET showed that over 90% RO was achieved with daily doses of greater than 5 mg istradefylline for 14 days
[...] the half saturation dose (ED50) for istradefylline for each region of interest estimated from total tissue
volume of distribution was 0.55 mg for caudate, 1.28 mg for cerebellum, 0.49 mg for putamen, 0.47 mg for thalamus,
and 0.30 mg for nucleus accumbens." (p82, Primary pharmacology). The CHMP's own caveat: "this study was conducted in
healthy subjects [...] the positron emission tomography scan results from healthy subjects are not necessarily
predictive for the selection of the minimally effective dose of istradefylline in patients with PD" (p101).

**lurasidone** (Latuda). (c, rat) "Lurasidone distributed into most tissues including the brain; it also crossed the
placenta" (p17, 2.3.3 Pharmacokinetics). (c, human PET, study D1050180, 20 healthy men, single dose, [11C]raclopride)
"Mean D2 receptor occupancies for the 3 brain regions ranged from 41.3%-43.3% (10 mg), 51.0%-54.8% (20 mg),
63.1%-67.5% (40 mg), 77.4%-84.3% (60 mg), and 72.9%-78.9% (80 mg)." (p35, 2.4.3 Pharmacodynamics). The CHMP set the
second, investigator-initiated PET study aside: "the CHMP felt that results were not directly applicable to the
proposed product" (p39).

**milnacipran** (Impulsor, refused; indication was fibromyalgia). (a) "With respect to the mechanism of action some
data were reported which suggest that the analgesic effects might be related to inhibition of NE and 5-HT uptake at
the supraspinal level. Primary pharmacodynamic data obtained from non-clinical species do not allow concluding safely
that milnacipran alleviates symptoms of FMS." (p10, 2.3 Non-clinical aspects, Primary pharmacodynamics). (c)
"Cerebral tissues showed labelling in all nonclinical species." (p11, Pharmacokinetics). No number, no PET.

**pitolisant** (Wakix). (a) "It triggers a long-lasting activation of histaminergic neurons in brain, a neuronal
system involved in the maintenance of wakefulness, attention and cognition. Pitolisant crosses the blood-brain
barrier and elicits histamine release in the whole CNS accompanied by release of other wake-promoting
neurotransmitters (dopamine, noradrenaline and acetylcholine) in cerebral cortex, presumably via an indirect
mechanism." (p37, 2.4.3 Pharmacodynamics, Mechanism of action; corrected on commit, M10: the pass's
"wake- promoting" is the source's "wake-promoting" broken at a line end). (c) "Pitolisant crosses the blood-barrier
barrier in animal models." (p34, 2.4.2 Pharmacokinetics, Distribution; the wording is the report's). No ratio and no
PET.

**sodium oxybate** (Xyrem). (a) "Sodium oxybate is a central nervous system depressant" (p13, 3.3.2 Primary and
Secondary pharmacology), with "The precise mechanism by which sodium oxybate produces anti-cataplectic activity in
patients with narcolepsy is unknown." just above it. (c) "GHB distributed rapidly to the brain of rats, dogs and
monkeys, producing brain concentrations several orders of magnitude above the physiological level. In the dog, the
highest concentration was found in the white matter of the temporal lobe." (p5, 2.3.2 Distribution). No ratio.

**solriamfetol** (Sunosi). (a) "In vitro results indicate that solriamfetol has dual reuptake inhibition activity at
dopamine (DA) and norepinephrine (NE) transporters and that this activity is associated in vivo with an increase in
extracellular concentration of DA in the striatum and of NE in the prefrontal cortex as measured by microdialysis in
rats" (p11, About the product). The CHMP qualifies it: "The fact that the potential mechanism(s) of action of
solriamfetol has/have not been fully characterized is expressed in SmPC section 5.1." (p36), and "no significant
binding of solriamfetol to brain monoamine transporters (DAT, NET, and SERT) could be evidenced by autoradiography"
(p36). (c) "Although solriamfetol is a basic, charged, hydrophilic molecule, it crosses the blood-brain barrier with
radioactivity concentrations in whole brain similar to blood. The duration of exposure to solriamfetol in brain ECF
was longer than the duration observed in plasma" (p28, 2.3.3 Pharmacokinetics, Distribution).

**topiramate** (Qsiva, with phentermine, refused; indication was obesity). (a) none with a site: "Topiramate, a
fructose monosaccharide derivative with sulphamate functionality, is a neurotherapeutic agent approved for treatment
of seizure disorders [...] Available pharmacological evidence suggests that topiramate-induced weight loss results
from increased energy expenditure, decreased energy efficiency, and decreased caloric intake." (p8, 2.1, About the
product). (c) "TPM has low volume of distribution and distributes readily across blood-brain barrier, placenta and
milk." (p17, 2.3.3 Pharmacokinetics). No number.

**vortioxetine** (Brintellix). (a) "Data from serotonergic receptor and transporter occupancy studies coupled with
neuronal firing and microdialysis studies in rats suggest that the targets interact in a complex fashion, leading to
modulation of neurotransmission in several systems, including the serotonin, norepinephrine, dopamine, histamine,
and acetylcholine systems within the rat forebrain." (p9, 2.1 Introduction). (c, human PET) "two positron emission
tomography (PET) studies have been conducted using 5-HT transporter ligands (11C-MADAM or 11C-DASB) to quantify the
5-HT transporter occupancy in the brain across different dose levels. The mean 5-HT transporter occupancy in the
raphe nuclei was approximately 50% (40-70% range) at 5 mg/day, 65% (31-83% range) at 10 mg/day and increased to above
80% (71-97% range) at 20 mg/day." (p44, 2.4.3 Pharmacodynamics, Primary pharmacodynamics). The CHMP adds: "The primary
pharmacodynamics of vortioxetine are poorly understood since the observations from in vitro and animal studies could
not be replicated in humans." (p44). No non-clinical brain distribution statement in 159 pages.

**zuranolone** (Zurzuvae). (a) "The mechanism of action in the treatment of PPD is not fully understood, but like the
endogenous NAS, allopregnanolone, zuranolone is considered a potent positive allosteric modulation of the GABAA
receptor." (p14, 2.2 About the product); "significantly enhanced both phasic and tonic currents after acute
administration as recorded from rat brain slide preparations" (p24, 2.5.2.1). (c) "rapid and high distribution to the
brain" (p26, 2.5.3 Pharmacokinetics; mice, rats, dogs) and "extensive tissue distribution (especially to the brain)"
(p44, 2.5.7). No ratio is printed in the public report.

## 4. The 7 item 31(a) failures that have an EMA document

**dextromethorphan** (label verdict "no label section read"; Nuedexta, with quinidine, for pseudobulbar affect).
"Dextromethorphan is the pharmacologically CNS-active component of Nuedexta; however, in most people DM is rapidly
metabolised to DX by CYP2D6. The glucuronidated form of DX is unable to cross the blood-brain barrier. Quinidine
inhibition of CYP2D6 enhances DM uptake by CNS tissues." (p13, 2.3.3 Pharmacokinetics). "It is postulated that in PBA
the selectivity for sigma-1 may be beneficial as this is located in areas of the brain involved in regulation of
pathways that coordinate emotional output, namely the brainstem and cerebellum." (p12, 2.3.2 Pharmacology). "Through
its binding to the NMDA, sigma-1, SERT and 5-HT1B/D receptors, dextromethorphan is thought to have a modulatory
effect on neurotransmission involving glutamate, monoamines (including serotonin), as well as ion channel function."
(p26, 2.4.3). The first sentence names the drug and states central activity, not penetration; the second is a
receptor-location sentence of the kind item 31 a(ii) rejects. **This is the one case where a second agency supplies a
part (a) sentence for a drug whose US label was not read at all**, which is the trigger item 31(b) registers. Whether
it admits dextromethorphan is a reading for the owner (decision 3.2 is the precedent); it is proposed here, not made.

**valdecoxib** (label verdict "no label section read", HTTP 404). **EMA publishes no assessment document for it.** The
three product pages (Bextra, Valdyn, Valdyn previously Kudeq; `pages/95e6cbd07cd96280.html`, `bbc1782402d14bda.html`,
`caec8e4d633a3be1.html`) list no document; the conventional address
`.../scientific-discussion/bextra-epar-scientific-discussion_en.pdf` answers 404. Second route, same agency: the
Dynastat scientific discussion (parecoxib, the prodrug of valdecoxib), which says only "Protein binding is high for
parecoxib, valdecoxib and M1. The majority of tissue concentrations were equivalent to that of plasma, including
amniotic fluid, milk and pigmented tissues." (p6, Pharmacokinetics) and names neither the brain nor a central action.
Third route, another agency: Health Canada's drug product API returned an empty list for brand "bextra" and for
ingredient "valdecoxib" (`pages/4f53cda18c2baa0c.*`). So the three csv rows for valdecoxib index pages with nothing to
read. Routes not tried: Health Canada's DPD web search form, and the archived US label at Drugs@FDA.

**celecoxib** (verdict "no such sentence", 30 sections read; Onsenal, for familial adenomatous polyposis). "Celecoxib
has been shown to pass the blood-brain barrier, to pass the placenta and to be excreted in milk." (p7,
Pharmacokinetics). That is a penetration sentence, which item 31(a) stopped accepting. The only CNS sentence is about
the enzyme and does not name the drug: "COX-2 is probably also involved in [...] central nervous system functions
(fever induction, pain perception and cognitive function)." (p1, Introduction). Nothing for part (a); and a US label
was read, so item 31(b) does not open a second agency here.

**ketoprofen** (Diractin, a topical gel, application withdrawn). No brain, CNS or central sentence in 24 pages; the
pharmacokinetics are of systemic absorption through skin.

**pioglitazone** (Actos). "Pioglitazone is a thiazolidinedione compound that acts as a peroxisome proliferator
activating receptor (PPAR)-γ agonist" (p1); "Maximum exposure was observed in the liver and brown fat." (p4,
Distribution). The brain is not named. The report does have a CNS safety-pharmacology sentence, "Pioglitazone did not
exert relevant effects on the CNS or ANS in mice and cats" (p3), of the same kind as the ribavirin one below (corrected
on commit, M13).

**ribavirin** (Rebetol). "Ribavirin was tested in the cardiovascular, gastrointestinal, renal, and central nervous
systems in rats following a single oral dose of 200 mg/kg. No significant changes were found" (p5). No brain
distribution, no central action.

**ibuprofen** (verdict "only an adverse-event sentence"; Pedea, intravenous, for patent ductus arteriosus in preterm
newborns). "Ibuprofen was shown in the newborn piglet not to affect cerebral vascular resistance or have any
significant effects on total or regional cerebral blood flow" (p7, Secondary pharmacodynamics); "Studies of
distribution in human body fluids, e.g. synovial, skin blister, CSF, have been carried out (Brocks et al., 1999); as
they are not directly relevant to the application they are not further discussed" (p17). No central action.

**Reading of the seven together.** Row 9.28 says of pioglitazone and ibuprofen that they "are not central drugs", and
the reports give no reason to change that. The row counts 2 part (a) failures with an EPAR because it counts
authorised products; with withdrawn and refused products the csv holds 7, and of those 7 only dextromethorphan gains
anything from the EMA text.

## 5. Second sources, and where they disagree

The reports are one source each. Where a report gives a number that could be used, a second source was read through
the PubMed connector and confirmed at Europe PMC.

| claim | EPAR | second source | result |
|---|---|---|---|
| cariprazine PET, patients, 15 days | 1 mg/day: D3 76%, D2 45%; 3 mg/day: D3 92%, D2 79% (Reagila p43) | Girgis et al. 2016, *Psychopharmacology* 233:3503-12, PMID 27525990, **full text**: "At the lowest dose of 1 mg/day, mean D3 and D2 receptor occupancy on day 15 was 76 % (range 58–89 %) and 45 % (range, 14–64 %), respectively. At the intermediate 3-mg/day dose, mean D3 and D2 receptor occupancies were 92 % (range, 86–96 %) and 79 % (range, 68–88 %)" (Results, PET results) | agree, same study (RGH-PK-15) |
| cariprazine CSF | 5%-10% of plasma (Reagila p38) | same paper, full text: "The CSF/plasma ratio observed in this study was comparable to the free fraction in plasma (∼4 %), indicating equilibration of free drug and its active metabolites across the blood-brain barrier between plasma and CSF compartments." (Discussion) | agree; the paper adds the unbound reading the EPAR omits |
| cariprazine rat brain:plasma | AUC ratio ≥ 7.6 (Reagila p19) | Gyertyán et al. 2011, *Neurochem Int* 59:925-35, PMID 21767587, abstract only: "Cariprazine 10mg/kg had good blood-brain barrier penetration, with a brain/plasma AUC ratio of 7.6:1." | agree, probably the same study, so one source in substance |
| brexpiprazole PET, patients, 10 days (study 331-09-219) | D2 27% at 1 mg/day, 67% at 4 mg/day; D3 31% at 4 mg/day (Rxulti p62) | Girgis et al. 2020, *Neuropsychopharmacology* 45:786-792, PMID 31847007 (NCT01854944), abstract only: "occupancies reaching 64 ± 8% (mean +/- SD) following 1 mg/day and 80 ± 12% following 4 mg/day. D3 receptor availability increased following 1 mg brexpiprazole treatment and did not change with 4 mg." | **disagree**, on D2 at both doses and on D3. Not settled here: the paper's full text could not be read (below) |
| istradefylline PET | >90% occupancy above 5 mg/day; ED50 0.49-0.55 mg in striatum (Nouryant p82; healthy men, [11C]-istradefylline) | Brooks et al. 2008, *Synapse* 62:671-81, PMID 18566974, abstract only: "the ED(50) of cold KW-6002 was 0.5 mg in the striatum. Over 90% receptor occupancy was achieved with daily oral doses of greater than 5 mg." | agree, same study |
| istradefylline PET | as above | Ishibashi et al. 2018, *Neuropharmacology* 143:106-112, PMID 30253174, abstract only, **the repository's current source**: "Maximal A2AR occupancy and ED50 were 93.5% and 28.6 mg in the ventral striatum, 69.5% and 10.8 mg in the caudate, and 66.8% and 14.8 mg in the putamen" (patients with Parkinson's disease, 11C-preladenant) | **disagree**: ED50 about 0.5 mg against 10.8 to 28.6 mg, a 21.6- to 57-fold difference in the dose for half occupancy on the quoted numbers (10.8 / 0.5 and 28.6 / 0.5), and 20-fold (caudate, 10.8 / 0.55), 30-fold (putamen, 14.8 / 0.49) and 95-fold (ventral striatum against nucleus accumbens, 28.6 / 0.30) matched by region (corrected on commit, M11: the pass wrote "a 20- to 50-fold difference"), with different tracers and populations. Not settled here |
| lurasidone PET | 41.3%-43.3% (10 mg) to 72.9%-78.9% (80 mg) (Latuda p35) | the repository's quote of Wong et al. 2013, PMID 23649882 (`pet_occupancy_feasibility.md` line 305; not re-read in this pass) | agree, same study |
| vortioxetine PET | about 50% at 5 mg, 65% at 10 mg, above 80% at 20 mg (Brintellix p44) | Stenkrona et al. 2013, *Eur Neuropsychopharmacol* 23:1190-8, PMID 23428337, abstract only: "5-HTT occupancy ranged from 2 (mean, 2.5 mg day 1) to 97% (60 mg day 9). The apparent affinity [...] corresponding oral dose (KD(ND)-dose) to 8.5 mg" | compatible (a half-occupancy dose of 8.5 mg sits between the EPAR's 5 and 10 mg figures) |
| brivaracetam rodent brain:plasma | "close to unity" (Briviact p24) | Nicolas et al. 2016, *Epilepsia* 57:201-9, PMID 26663401, abstract only: "In rodents, BRV consistently showed a faster entry into the brain than LEV" | the abstract supports fast entry and gives no ratio: the value rests on the EPAR alone |

No second source was sought for the qualitative statements (agomelatine, desvenlafaxine, guanfacine, milnacipran,
pitolisant, sodium oxybate, solriamfetol, topiramate, zuranolone): there is no value to check, and each row of the
readings table says "EPAR alone".

Not read, and why: the full text of Girgis et al. 2020 (the PubMed connector returned "PMC sent no full text for
PMC7075883"; Europe PMC's `fullTextXML` answered HTTP 500 twice on 28 November; `www.nature.com`'s robots file
disallows the article page, a refusal that was respected). Areberg et al. 2012 (PMID 21985522), the other vortioxetine
PET study, has no abstract in PubMed or Europe PMC and is not relied on.

## 6. Corrections to the repository's records

Proposals for the owner and the session: the commits that add this record apply none of them (note of 28 November
2026, on commit).

1. **`configs/ema_assessment_reports.csv`, Xyrem row.** `medicine_status` is `Authorised`; EMA now lists it as
   `Withdrawn`. EMA's page (`pages/7006859f99074728.html`, read 27 November 2026): "On 21 September 2026, the European
   Commission withdrew the marketing authorisation for Xyrem (sodium oxybate) in the European Union (EU). The
   withdrawal was at the request of the marketing authorisation holder, UCB Pharma S.A., which notified the European
   Commission of its decision to permanently discontinue the marketing of the product for commercial reasons." EMA's
   medicines table of 28 November 2026 agrees (withdrawal date 21/09/2026). The assessment document stays published.
   Corrected row:
   `sodium oxybate,"newer drug lacking a Kp,uu,brain or a central-exposure chain",Xyrem,EMEA/H/C/000593,Withdrawn,13/10/2005,N07XX04,https://www.ema.europa.eu/en/medicines/human/EPAR/xyrem`
2. **Same file, ibuprofen row for EMEA/H/C/006129.** The product was renamed and its page moved. Corrected row, from
   EMA's table of 28 November 2026:
   `ibuprofen,item 31(a): only an adverse-event sentence,Vlustozik (previously Ibuprofen Gen.Orph),EMEA/H/C/006129,Authorised,16/02/2024,C01EB16,https://www.ema.europa.eu/en/medicines/human/EPAR/vlustozik`
3. **Row 9.28's count of authorised products.** "12 of the 12 are the newer drugs" with an authorised centrally
   approved product was true on 14 October 2026 and is 11 today, sodium oxybate having lost its authorisation; "14
   have an authorised centrally approved product" becomes 13. The EPAR itself is unaffected. As history the row
   stands; a dated addition should say so (section 7).
4. **Row 9.28 names a file that does not exist**: `docs/ema_assessment_report_coverage.json`. The file is
   `docs/generated/ema_assessment_report_coverage.json` (the script's default `--summary`).
5. **`experiments/match_ema_assessment_reports.py` has no fetchable input.** Its `--ema-table` default,
   `data/raw/ema/medicines-output-medicines-report_en.xlsx`, is not in the checkout and no script fetches it (`git
   grep medicines-output` finds only the argument). The table was fetched today for this pass:
   `https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx`, HTTP 200, 907,990
   bytes, SHA-256 `ac628cb616778e0d85ca8c5dec8609c1e131f1150abd796bd69d638369b044ce`
   (`work/ema_table_2026-11-28.xlsx`). EMA regenerates it, so a pinned hash would go stale; the fix is engineering and
   is the session's.
6. **The matcher's exact-name matching misses nothing today.** Against the 28 November table, none of the 42
   unmatched drugs has a word-boundary substring match in either name column, and no matched drug has a further
   product (`work/nearmiss.py`). Zurzuvae's empty `marketing_authorisation_date` is EMA's own blank cell (its
   European Commission decision date is 30/10/2025), not a matcher fault.
7. **`docs/data_sources.md` line 19** says the EPARs are "**not yet read** (the work decision 9.28 leaves)". After
   this pass: read on 27 and 28 November 2026, one originator document per drug for all 23 drugs.
8. **`docs/records/2026-10/pet_occupancy_feasibility.md`, on cariprazine** (lines 49 and 340: "behind a paywall this
   pass did not open", "the papers are not open access and their abstracts do not carry the occupancy figure",
   PMID 27525990). For this paper both statements are wrong: Europe PMC marks it open access under CC BY
   (`pages/f46be922aea5e1f2.txt`: `isOpenAccess` "Y", `license` "cc by"; full text PMC5035321, saved
   `pages/51dd3ac0a515f75d.txt`), and its abstract reads "At the lowest cariprazine dose (1 mg/day), mean D3 and D2
   receptor occupancies were 76 and 45 %, respectively". That document is a dated record, so the correction is a
   dated addition, not an edit. The licence sentence itself was not located in the saved XML (the words "Creative
   Commons" and "Open Access" do not occur in it), so the CC BY reading rests on Europe PMC's metadata field alone and
   should be verified on the article before any redistribution. The saved XML's only `<permissions>` element reads
   "© Springer-Verlag Berlin Heidelberg 2016", which the pass did not mention: the CC BY reading rests only on Europe
   PMC's `license` field while the saved copy of the article states a publisher's copyright, and this bears directly
   on the proposal that the record's "not open access" is wrong (corrected on commit, M8).
9. **The same record's istradefylline value** rests on Ishibashi et al. 2018 alone; the EMA report and Brooks et al.
   2008 give a half-occupancy dose 21.6 to 57 times lower on the quoted numbers, and 20 to 95 times lower matched by
   region (section 5; corrected on commit, M11: the pass wrote "20 to 50 times lower"). Both belong beside the row.

## 7. Text for the session to commit (proposed; the owner confirms readings before a push)

Kept as a proposal for the owner and the session: none of 7a to 7e is applied by the commits that add this record,
since the pass leaves the choices they rest on to the owner (note of 28 November 2026, on commit). The corrections
marked below are the quote check's, made in the proposed text so that it would not carry them.

**7a. Dated addition to row 9.28 of `docs/open_decisions.md`** (append to the first cell by anchored replacement; do
not rewrite the row):

> **Read, 27 and 28 November 2026 (Fable pass; `configs/ema_assessment_report_readings.csv`).** One assessment
> document was read in full for each of the 23 drugs of `configs/ema_assessment_reports.csv`. **No report gives a
> Kp,uu,brain**, so the EPARs do not supply part (c)'s registered quantity. What they give for the 16 newer drugs:
> human PET occupancy with numbers for five (brexpiprazole, cariprazine, istradefylline, lurasidone, vortioxetine); an
> animal total brain-to-plasma ratio for three (brivaracetam "close to unity", cariprazine "≥ 7.6-fold",
> istradefylline 1.69 to 2.21); a human CSF ratio for cariprazine (5%-10% of plasma); a qualitative statement only
> for nine, guanfacine's from the published literature (corrected on commit, M2: the pass wrote "for eight"); and
> nothing on the brain for bupropion (corrected on commit, M2: the pass wrote "for bupropion and guanfacine"). Three
> reports read against high penetration (corrected on commit, M3: the pass wrote "Two"): desvenlafaxine ("the
> radioactivity tissue: plasma ratio was low in the brain"), brexpiprazole ("Concentrations in the CNS were generally
> lower than in plasma", rat) and agomelatine ("The levels in the CNS were relatively low and quickly eliminated.",
> rat; corrected on commit, M3). Of the 7 item 31(a) failures with an EMA document, only
> dextromethorphan gains a sentence ("Dextromethorphan is the pharmacologically CNS-active component of Nuedexta"),
> and it is a "no label section read" drug, item 31(b)'s case; valdecoxib has no EMA document at all (three product
> pages, none with a file). Two disagreements between sources are recorded and not settled: brexpiprazole's
> steady-state D2 occupancy (EPAR 27% and 67% at 1 and 4 mg/day; Girgis et al. 2020, 64% and 80%) and
> istradefylline's half-occupancy dose (EPAR and Brooks et al. 2008, about 0.5 mg; Ishibashi et al. 2018, 10.8 to
> 28.6 mg). Since 14 October Xyrem's authorisation was withdrawn (21 September 2026), so 11 of the newer drugs, not
> 12, have an authorised product; the summary file is `docs/generated/ema_assessment_report_coverage.json`.

and to the second cell: "the EPARs are read; what remains is the owner's ruling on (i) whether PET occupancy or a
total brain-to-plasma ratio may stand in part (c)'s place for the named stratum, and (ii) dextromethorphan under item
31(b)".

**7b. New file `configs/ema_assessment_report_readings.csv`** (23 rows; in this folder as
`ema_assessment_report_readings.csv`). Columns: `drug, why_wanted, ema_medicine_read, document_address,
ema_document_reference, document_date, read_on, sha256, saved_copy, central_action_quote, central_action_page,
central_action_section, central_action_reading, brain_exposure_quote, brain_exposure_page, brain_exposure_section,
brain_exposure_kind, second_source`. Each row names its sources, and a row resting on the EPAR alone says "EPAR
alone". The `saved_copy` column points into this pass's `pages/`; the PDFs are EMA's and can be fetched again from
`document_address` and checked against `sha256`. A new document or data file is registered in
`configs/documentation_registry.json` before it is committed.

Note of 28 November 2026, on commit: the table is committed beside this record as
`docs/records/2026-11/decision_9_28_epar_readings_2026-11-28.csv`, as the record's attachment, with the cells faults
M2, M3, M9, M10 and M13 reach corrected, a nineteenth column `corrected_on_commit` naming each correction, and
`saved_copy` written from the repository root (`data/raw/public_pages/fable_passes_2026-11-27/decision_9_28/pages/`).
The register lists Markdown documents only, so the attachment is named in this record's register entry. The proposal
to place the table in `configs/` is not applied.

**7c. The two corrected rows of `configs/ema_assessment_reports.csv`**: section 6, items 1 and 2. Re-running the
matcher on today's table would write the same two changes.

**7d. `docs/data_sources.md` line 19**: replace "whose EPARs are **not yet read** (the work decision 9.28 leaves)"
with "whose EPARs were read on 27 and 28 November 2026, one originator document per drug
(`configs/ema_assessment_report_readings.csv`)".

**7e. The named stratum** (item 31 a(i): "the excluded-but-plausible drugs are reported as a named stratum"). From
`configs/centrally_acting_drugs.csv` as committed on 12 October 2026 (commit `bb9895c`, built on the v4 build; history,
not a statement about the current graph), these newer drugs carried the verdict "target only, no measured
Kp,uu,brain": agomelatine, brexpiprazole, brivaracetam, cariprazine, guanfacine, hydroxybutyrate (sodium oxybate),
istradefylline, lurasidone, pitolisant; milnacipran and desvenlafaxine carried "no brain-expressed target". The EMA
reading splits that stratum by the evidence each has, which is the annotation proposed for it:

| stratum member | EMA evidence of central exposure | kind |
|---|---|---|
| brexpiprazole, cariprazine, istradefylline, lurasidone | human PET occupancy at the mechanism target | measured in humans |
| brivaracetam | rodent total brain:plasma about 1 | measured in animals, total not unbound |
| agomelatine, pitolisant, sodium oxybate, milnacipran, guanfacine | qualitative statement; agomelatine's in vivo rat sentence, "The levels in the CNS were relatively low and quickly eliminated.", reads against high penetration (corrected on commit, M3) | not measured in the report |
| desvenlafaxine | "low in the brain" for total radioactivity | reads against |

(Corrected on commit, M2: the pass had a row "guanfacine | none | -"; guanfacine's report gives qualitative statements
from the published literature on rat and foetal brain, with no ratio, section 3.)

Vortioxetine (human PET), solriamfetol, topiramate and zuranolone (qualitative) are in the EMA set but their verdicts
were not found under those names in that table (a row named "Lu", with targets HTR1A, SLC6A4 and HTR3A and verdict
"admitted", is probably vortioxetine's code name Lu AA21004; that is an inference), so their stratum membership should
be read from the current table by the session, not from this report. Bupropion (none) is in that table (corrected on
commit, M4: the pass wrote that its verdict too was "not found under those names"): the row "bupropion" has verdict
"admitted", targets SLC6A3 and SLC6A2 and `kpuu_brain` 2.0 (range 1.0 to 3.3), so on that table bupropion was admitted,
not a stratum member, and the pass's own readings table cites that row; the "not found" holds only for vortioxetine,
solriamfetol, topiramate and zuranolone, for which the check found no row under any of those names.

## 8. What stays open

- Whether dextromethorphan's sentence admits it under item 31(a) through 31(b): the owner's reading.
- Whether PET occupancy or a total brain-to-plasma ratio may be recorded against part (c) for the stratum: a
  modelling decision, and under the physiology-first rule one that needs the owner.
- The brexpiprazole and istradefylline disagreements (section 5).
- Valdecoxib: no second-agency text found; two routes untried (section 4).
- The other 32 products of the csv were not opened.

## 9. The faults the independent quote check found, and where each is corrected

Added on commit, 28 November 2026, from `data/raw/public_pages/fable_2026-11-28/quote_check_decision_9_28.md`.

| fault | what the check found | corrected in |
|---|---|---|
| M1 | the "[...]" in the Reagila p43 quotation removed the sentence where the report moves from study RGH-MD-14 to study RGH-PK-15, so the 1 and 3 mg/day figures read as RGH-MD-14's; the quotation is on p43, not p42-43 | section 3, cariprazine |
| M2 | guanfacine said to have nothing on brain distribution; Intuniv p16-17 has literature-based rat and foetal brain sentences, with no ratio | sections 2, 3 (guanfacine), 7a and 7e, and question 6 below; the readings table, guanfacine `brain_exposure_kind` |
| M3 | agomelatine's in vivo "The levels in the CNS were relatively low and quickly eliminated." (Valdoxan p9) missed, so the count of its CNS sentences and the list of reports that read against high penetration were wrong | sections 2, 3 (agomelatine), 7a and 7e, and question 6 below; the readings table, agomelatine `brain_exposure_kind` |
| M4 | bupropion's verdict said not to be in the `bb9895c` table; it is there, "admitted", Kp,uu,brain 2.0 (1.0 to 3.3) | section 7e |
| M5 | ">= 7.6-fold" for the source's "≥ 7.6-fold" | sections 1 and 2; the notes of `gyertyan2011cariprazine` and `ema2017reagila` in `docs/references.bib` |
| M6 | the `girgis2016cariprazine` note's `(~4 \%)` for the source's "(∼4 %)": in BibTeX `~` is a tie and would print as a space, dropping the "approximately" | `docs/references.bib` |
| M7 | the `girgis2020brexpiprazole` note's `64 +/- 8\%` and `80 +/- 12\%` for the source's "64 ± 8%" and "80 ± 12%" | `docs/references.bib` |
| M8 | the saved XML's only `<permissions>` element, "© Springer-Verlag Berlin Heidelberg 2016", goes unmentioned beside the CC BY reading | section 6 item 8 and the last question below; the `girgis2016cariprazine` note |
| M9 | Pristiqs p6 cited as "introduction", where the quotation is under "II. EXECUTIVE SUMMARY / II.1 Problem statement"; cariprazine's "p42-43" | section 3 (desvenlafaxine, cariprazine); the readings table, desvenlafaxine `central_action_section` |
| M10 | line-break artefacts inside quotation marks: "wake- promoting" (Wakix p37) and "α 2A -adrenoceptors" (Intuniv p13) | section 3 (pitolisant, guanfacine); the readings table, pitolisant `central_action_quote` |
| M11 | "20- to 50-fold" and "20 to 50 times": 21.6 to 57 on the quoted numbers, 20, 30 and 95 matched by region | section 5 and section 6 item 9 |
| M12 | bupropion "does not name the brain": the Mysimba p23 brain sentence belongs by context to the naltrexone autoradiography | sections 2 and 3 (bupropion) |
| M13 | "the rest silence": Actos p3 has a CNS safety-pharmacology sentence of the same kind as ribavirin's | sections 2 and 4 (pioglitazone); the readings table, pioglitazone `central_action_reading` |

Beyond these, the check found that all 60 saved copies match their sidecar hashes, that the 23 page counts and the
covers match the section 1 table, that the 22 repository quotations are where the pass says they are, and that all 24
bibliography entries match the saved Europe PMC records or the EMA documents' covers and sidecars.

## 10. What the independent quote check could not verify from disk

- **U1.** No PubMed record is saved (the connector's text "cannot be piped to disk"), so the PubMed half of "every
  field read from the PubMed record ... and confirmed against Europe PMC" cannot be checked; the Europe PMC half agrees
  on every field of all 7 papers.
- **U2.** The connector's full-text read of PMC5035321, its message "PMC sent no full text for PMC7075883", and
  "[Abstract not available]" for PMID 21985522 exist only in the pass's own transcription,
  `pages/pubmed_connector_2026-11-28.txt`.
- **U3.** The Health Canada query for brand "bextra" is not on disk. The file name is the content hash and every empty
  answer has the same hash, so the brand query, if it was made, saved to the same name and its sidecar was
  overwritten; `pages/4f53cda18c2baa0c.*` supports only the `ingredientname=valdecoxib` query.
- **U4.** Study identities stated as fact appear in no saved copy: Girgis et al. 2016 is RGH-PK-15; Girgis et al. 2020
  (NCT01854944, in its Europe PMC record) is 331-09-219, and the Rxulti report names no NCT number; Brooks et al. 2008
  is 6002-EU06; Wong et al. 2013 is D1050180. Each is consistent with the designs and figures in the saved texts.
- **U5.** Wong et al. 2013 is not on disk; the lurasidone comparison rests on the repository's quotation
  (`docs/records/2026-10/pet_occupancy_feasibility.md` line 305, present).
- **U6.** Europe PMC's `fullTextXML` answering HTTP 500 twice for PMC7075883, and the robots refusal of
  `www.nature.com`, have no sidecar or log line.
- **U7.** "Not read: the other products" is a claim about what was not opened, so nothing on disk can check it.
- **U8.** Whether an empty list from Health Canada's `activeingredient` endpoint means that no product exists; the
  saved body is only "[]".

## For the owner

The pass's questions for the owner, as it wrote them, corrected where a fault touches them.

1. Dextromethorphan: the Nuedexta report says "Dextromethorphan is the pharmacologically CNS-active component of
   Nuedexta" (p13, 2.3.3), and its US label verdict is "no label section read", item 31(b)'s trigger. Whether that
   sentence admits it under part (a) is your reading; it is proposed, not made.
2. Part (c): no EPAR gives a Kp,uu,brain. Do you want human PET occupancy (5 drugs) or a total brain-to-plasma ratio
   (3 drugs) recorded against part (c) for the named stratum, or only as an annotation of the stratum? This is a
   modelling choice under the physiology-first rule.
3. Brexpiprazole steady-state D2 occupancy (study 331-09-219): the Rxulti report says 27% at 1 mg/day and 67% at 4
   mg/day (p62); Girgis et al. 2020 (PMID 31847007, abstract, https://doi.org/10.1038/s41386-019-0590-6) says 64 ± 8%
   and 80 ± 12%. The same report predicts 79.3% and 95.1% on p84. Recorded, not settled; the paper's full text could
   not be read.
4. Istradefylline: the Nouryant report and Brooks et al. 2008 (PMID 18566974, https://doi.org/10.1002/syn.20539) give a
   half-occupancy dose of about 0.5 mg in healthy men; the repository's only source, Ishibashi et al. 2018 (PMID
   30253174, https://doi.org/10.1016/j.neuropharm.2018.09.036), gives 10.8 to 28.6 mg in patients with a different
   tracer. Both belong beside the row.
5. Valdecoxib has no second-agency text: the three EMA pages hold no document, the conventional EPAR address is 404,
   the Dynastat (parecoxib) discussion does not name the brain, and Health Canada's API returns nothing. Untried
   routes: Health Canada's DPD search form (https://health-products.canada.ca/dpd-bdpp/) and the archived Bextra label
   at Drugs@FDA.
6. Section 7a of report.md (section 7a of this record) is a proposed dated addition to row 9.28, corrected on commit
   for M2 and M3: guanfacine moved from "nothing on the brain" to the qualitative statements, and agomelatine added to
   the reports that read against high penetration. It records a reading, so under the pushing rule it waits for your
   confirmation before it is pushed.
7. Girgis et al. 2016 (cariprazine PET, https://doi.org/10.1007/s00213-016-4382-y): Europe PMC's metadata says open
   access, CC BY, but the licence sentence was not found in the saved XML, and the saved XML's only `<permissions>`
   element reads "© Springer-Verlag Berlin Heidelberg 2016" (corrected on commit, M8). Verify it on the article before
   anything from it is redistributed.
