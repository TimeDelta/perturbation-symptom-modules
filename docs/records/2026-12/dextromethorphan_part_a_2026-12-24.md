# Dextromethorphan's part (a) reading, 24 December 2026

Status: the record behind decision 9.117's part (a) ruling of 24 December 2026. The ruling is the owner's, in his
words below; everything else here is this session's reading, and the two limitations in sections 4 and 5 are
recorded rather than acted on. Every source named was read at its own address on the date given, in this session,
except where a line says otherwise.

## 1. What part (a) asks for

Rule 14(a) as amendment item 31 tightens it: a qualitative statement of **central action**, not of penetration,
which part (c) measures as Kp,uu,brain; in a sentence that names the drug, where "It" or "the drug" counts
(item 31 a(ii)); and not a receptor-location sentence. A stated target with no central-anatomy word belongs to
part (b) (item 31 d). Item 31(b) allows a second medicines agency only where no pharmacology section could be read
at all, which is dextromethorphan's case: its United States label is an over-the-counter Drug Facts label, and
`configs/label_central_action.csv` records it as "no label section read", 0 sections. Item 31(b) names a European
summary of product characteristics, section 5.1, as the route for exactly this case. The reading itself is the
owner's; decision 3.2 is the precedent.

## 2. The ruling

Asked which source part (a) should rest on, the owner answered "Both, EMA as the source" (00:29Z), and, after being
shown what section 4 below found, "EMA stays the source" (00:35Z). So both readings stand in the record and the
cited source is the Nuedexta assessment report.

## 3. The EMA sentence, read at source

`https://www.ema.europa.eu/en/documents/assessment-report/nuedexta-epar-public-assessment-report_en.pdf`
(EMA/CHMP/80029/2013, 25 April 2013), read 24 December 2026. The file EMA serves is **byte for byte the copy the
Fable pass of 27 November 2026 saved**: sha256 `cae7439b8521fa567f0b86637ef3734aa39a20da62fa60921ccb709c7fff9715`,
70 pages, both as `docs/records/2026-11/decision_9_28_epar_reading_2026-11-28.md` records them. Page 13, section
"2.3.3. Pharmacokinetics":

> Dextromethorphan is the pharmacologically CNS-active component of Nuedexta; however, in most people DM is rapidly
> metabolised to DX by CYP2D6. The glucuronidated form of DX is unable to cross the blood-brain barrier. Quinidine
> inhibition of CYP2D6 enhances DM uptake by CNS tissues.

The first clause names the drug and states central activity rather than penetration, so it meets part (a) on its
face. Page 7 carries a second assertion of the same kind, "The CNS-active substance is dextromethorphan". The
sigma-1 sentence of page 12 is introduced by "It is postulated" and states where receptors are, so the 28 November
reading is right to reject it under item 31 a(ii). EMA's terms permit reproduction with acknowledgement, verified in
`docs/data_sources.md`. The document is watermarked "Medicinal product no longer authorised", which fits the
withdrawn status `configs/ema_assessment_reports.csv` records.

## 4. The limitation the EMA sentence carries, which the owner ruled with in hand

The sentence describes dextromethorphan as the CNS-active component **of a combination**, and the report's stated
product concept (page 7) is "to include quinidine to inhibit the 2D6-mediated metabolic conversion of
dextromethorphan to dextrorphan, therefore increasing the plasma levels of dextromethorphan". The same passage says
that without quinidine most people metabolise dextromethorphan rapidly and that the metabolite cannot cross the
blood-brain barrier. This perturbation's labels come from single-ingredient antitussive products taken without
quinidine. **The report names the medulla nowhere** and mentions the cough only as an adverse-event term, so it
cannot supply an antitussive central-action sentence at all. So part (a)'s cited sentence is a statement about the
drug at quinidine-raised exposure, where the UK reading of section 6 is about the exposure the labels come from.
The owner was told this before he confirmed the source.

## 5. A disagreement to hold beside part (b)

Printed page 25, section 2.4.3: "Dextromethorphan is a sigma-1 receptor agonist and an uncompetitive NMDA receptor
antagonist. In addition it shows affinity for the serotonin transporter (SERT) and for the 5-HT1B/D receptor." The
report puts those targets on the parent. The Benylin summary of product characteristics puts the sigma binding and
the NMDA antagonism on **dextrorphan**, the metabolite, and the NMDA antagonism only "in larger than therapeutic
doses". Part (b) rests on SIGMAR1 and GRIN2A (`configs/centrally_acting_drugs.csv`: CID100003008, both
brain-expressed, Kp,uu,brain 0.825, species "other animal", one value, from `hu2025.csv`) and was ruled on
15 October 2026 under 9.7b. Nothing here changes it; under the manual-curation rule of `CLAUDE.md` a disagreement
between sources is recorded beside the row rather than settled silently.

## 6. The UK reading, verified and kept as a comparison only

Read at `www.medicines.org.uk` on 23 December 2026, whose robots file allows the product pages. The sentence the
Fable pass of 8 November 2026 proposed is exact, in **BENYLIN DRY COUGHS 7.5mg/5ml Syrup** (PL 15513/0051, eMC
product 1523), section 5.1: "Dextromethorphan is a non-opioid antitussive drug. It exerts its antitussive activity
by acting on the cough centre in the medulla oblongata, raising the threshold for the cough reflex." Section 2
confirms a single active ingredient. The page reads "Last updated on emc: 30 Sep 2026", before that pass read it, so
the document has not changed under the saved digest.

A **second single-ingredient UK label corroborates it in its own words**, and this one names the drug outright:
**Robitussin Dry Cough Medicine** (PL 44673/0207, eMC product 11927), section 5.1: "Dextromethorphan hydrobromide is
a cough suppressant which has a central action on the cough centre in the medulla." It was not in the repository
before this record.

**Why it is a comparison and not the source.** The eMC's own terms, read at
`www.medicines.org.uk/emc/privacy-notice-and-legal` on 23 December 2026, list under prohibited use "to create or
populate a database or knowledge bank (electronic or otherwise) that includes material downloaded or otherwise
obtained from the Website", "to transmit or re-circulate any material obtained from the Website to any third
party", and "to create additional information or summarise content". Allowed use is reproduction "for private study
or personal use ... reproduced accurately and not being used in a misleading context and emc must always be
referenced as the source". That is the same constraint under which decision 9.117 keeps flupentixol out of
`configs/curated_label_events.csv`, and it is why the eMC address and sentence were taken out of
`configs/admitted_atc_prefixes.csv` by this change. **Unsettled, and not this session's to settle**: a separate
sentence of those terms, "The material on the site must not be used, reproduced, linked to and/or sold for
commercial benefit", and a closing list saying the terms "apply directly to all organisations in the UK who gain
commercially", leave it genuinely unclear whether the database clause binds a public academic repository. The
repository is public.

## 7. The correction this change makes to the config

`configs/admitted_atc_prefixes.csv` attributed to "the Nuedexta EPAR section 5.1" the sentence "Dextromethorphan
hydrobromide is the pharmacologically active ingredient that acts on the central nervous system (CNS)". **That
sentence is in no document this project has read.** It appears nowhere else in the repository, it carries no
address, saved copy or digest, and an assessment report has no section 5.1, which is a summary-of-product-
characteristics number; the assessment report's own sections are numbered 2.x. The pass of 8 November 2026 may have
read Nuedexta's product information and called it the EPAR. It is withdrawn, and the page 13 sentence of section 3
replaces it.

## 8. One confirmation of the row's own reasoning

Both single-ingredient UK labels print **ATC code: R05DA09** in section 5.1. So dextromethorphan's own substance
code is outside group N and the admission rests on rule 14 rather than on a code, as decision 9.117 reads it.
Nuedexta's N07XX59 is the combination's code, the same shape as the group-N combination codes the row already notes
for codeine and hydrocodone.

## 9. What this session could not check

- Nothing in sections 3, 5, 6 or 8 is unverified; each was read at the address given on the date given.
- The quotations of section 3 were located in the page's extracted text rather than read character by character
  against the rendered PDF.
- Whether the eMC's database clause binds a public academic repository (section 6).
- Whether any reader or test guards `configs/admitted_atc_prefixes.csv` against an eMC citation the way the curated
  label reader guards its own file. The owner's standing rule is not to read the code for what the model does, so
  that is a question for the session that holds the code.
