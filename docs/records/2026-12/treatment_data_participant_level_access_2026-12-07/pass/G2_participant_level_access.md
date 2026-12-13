# Pass G2: participant-level data and what reaching it takes

Written 7 December 2026 on Fable 5.2 (`claude-fable-5-2`). Scratch report, not a repository document. Repository state
read: worktree `land-1204` at `f79c98c4` (read-only). Progress log: `G2_participant_level_access.progress.md` beside this
file; saved pages under `pages/` beside this file, each with its address, time and SHA-256. Every page was read on
7 December 2026 with `experiments/read_public_page.py` unless a line says otherwise. Following the wording rule of
CLAUDE.md, this report says "compound", "medication" or "treatment"; file and data-structure names are left as they are.

The owner's worry (7 December 2026): "i'm just worried i don't have the data needed for the treatment differentiation
case".

## 1. The answer in short

1. **The data exist and none of the five routes is closed to a graduate student's project; what differs is who has to
   sign and how long it takes.** Participant-level data with one column per scale item are held at the NIMH Data Archive
   for STAR\*D, CO-MED, EMBARC, STEP-BD (depression and mania scales) and CATIE (PANSS), and the companies' trials are
   requestable through Vivli and the Yale Open Data Access (YODA) project.
2. **The NIMH block is on the role of lead recipient, not on the student's access.** The current certification (July
   2026) has the signing official attest that the requester is not a trainee, and the same form asks the lead recipient
   to list "all individuals who will access, use, or analyze the data regardless of position title". So the owner can
   work on the data as an "Other Recipient" if a faculty member of the owner's own institution is lead recipient and the
   institution's signing official signs. Access is free, the data can be downloaded, and the archive's 2024 tutorial
   says review "can take up to 10 business days". This is the shortest route by a wide margin, and its lead time is
   mostly inside the owner's institution.
3. **Vivli and YODA state no rank requirement for the lead researcher; the institution signs the agreement.** Vivli
   requires a qualified statistician on the team and says access takes "a few months" on average; YODA's own metrics
   give a median of 80 days from a complete request to data access. Both confine the analysis to a remote environment.
4. **Two things in the prior record have changed.** GSK and Lilly no longer take requests through Clinical Study Data
   Request (both now route through Vivli; quoted in section 4), and MSD's EngageZone "was retired and replaced at the
   end of 2024" (MSD's trials are now requested through MSD's own application and analysed in Vivli's environment;
   section 6).
5. **The banner is still on the archive's pages.** It reads, in full: "This repository is under review for potential
   modification in compliance with Administration directives." It says nothing about what may change or when.
6. **For the claim of decision 9.162, participant-level data are not required for tests 2 and 3 as registered**, which
   run on guideline text and published item-level analyses. What participant-level data add is (a) more compounds and
   uniform effect measures for test 3, and (b) the direct test in patients that 9.131 names. Section 8 says which route
   adds what.
7. **Three things about the archive were not established** and are listed in section 10: the current text of its
   standard operating procedure 4a (the page is rendered by script and a request to the content service behind it was
   denied by this session's permission check), the name of the permission group STAR\*D and CATIE belong to, and the
   Federal Register notice of 3 June 2026 on the certification form (the site answered with a check on the visitor).

## 2. What was read, and the limits

- **Read on the provider's own pages:** the archive's Data Use Certification (PDF, "Last updated: July 2026"), its
  landing page, six collection pages, five data-structure definitions from its public data dictionary, its access
  tutorial ("Last Updated: APRIL 2024"); Vivli's FAQ, process page, policies, request guide (version 3.4, June 2024),
  Data Use Agreement (v. 1.4, April 2025), request worksheet (4.1, October 2026), research-environment page and nine
  member pages; two pages of Clinical Study Data Request; GSK's data-sharing document (July 2025); EngageZone's home
  page; YODA's request page, review page, release procedures (January 2025), Janssen agreement (January 2024) and
  metrics (as of 1 July 2026).
- **Addresses** came from web searches or from links on the pages read; pages were then read and saved with the
  repository's reader, which read each site's robots file first. No account was created, nothing was submitted, and
  nothing of the owner's went into a request.
- **Not read:** anything behind a login (the archive's permissions dashboard, Vivli's and YODA's study search and
  request forms, MSD's application). So **which individual company trials are listed, and whether a given trial's
  dataset carries item scores, was not checked study by study**; it rests on the sponsors' statements about what a
  dataset contains and on the published analyses already in the test 3 record.
- **Lead times** that are not quoted from a provider are this pass's estimates and are marked "estimate".

## 3. NIMH Data Archive

### 3.1 The banner

Present on every archive page read on 7 December 2026 (the landing page `https://nda.nih.gov/landing_page.html`, saved
`pages/5604e6bdb798eb4c.html`, and the collection pages of section 3.4). The full text:

> "This repository is under review for potential modification in compliance with Administration directives."

Nothing on the pages read says what is under review, what could change, or a date. Beside it the landing page carries a
notice of "NDA Office Hours" on "Wednesday, December 9th at 3:00PM ET"; the link behind it was not followed. The
practical reading is the one 9.131 already holds: the terms below are the terms on the day they were read, and a request
made sooner is exposed to fewer changes than one made later. That is an inference, not something the archive states.

### 3.2 Who may request, and what is signed

Source: "NIMH Data Archive Data Use Certification", "Last updated: July 2026", OMB Control Number 0925-0667, "Expiration
Date: 07/31/2029", 12 pages, `https://nda.nih.gov/ndapublicweb/Documents/NDA+Data+Access+Request+DUC+FINAL.pdf` (saved
`pages/1478adf0964cc50f.pdf`).

- **The lead recipient cannot be a graduate student.** Section 8, "Attestation on Principal Investigator Credentials",
  ticked by the institution's signing official:

  > "By checking this box, I attest that the Data Access Requester is a permanent employee of this sponsoring
  > institution at a level equivalent to, but not limited to, that of an academic professor (e.g., assistant, associate,
  > or non-tenure or tenure-track professor) or senior researcher. This does not include lab technicians or trainees,
  > e.g., post-docs or graduate students. I also attest that all other recipients are associated with the sponsoring
  > institution."

- **A graduate student can be a recipient.** Section 7, "Other Recipient(s)":

  > "All Other Recipients should have the same Institutional Affiliation as the Lead Recipient. Collaborators at other
  > Institutions should submit a separate Data Use Certification."
  >
  > "List all individuals who will access, use, or analyze the data regardless of position title or data use role. This
  > should include any IT staff who clean or manage the data."

  The tutorial (below) confirms what approval gives them: "Once approved, access is granted to all personnel listed on
  the DUC and is valid for one full year."
- **What the faculty lead recipient signs:** the certification itself (section 9, with the signing official), including
  the 18 terms, and one attestation of their own (section 4): "I, as the PI requesting access to this data, attest that
  data will be secured, at a minimum, in accordance with NIST SP 800-171 or the equivalent ISO/IEC 27001/27002
  standards". They also write or approve the Research Data Use Statement and submit from their own account: "Lead
  Recipients must submit the Data Use Certification from the NIMH Data Archive Permissions Dashboard".
- **What the signing official signs:** three attestations (data security on the institution's systems; "I certify that
  I am affiliated with the sponsoring institution and meet the criteria of the DUC"; the credentials attestation quoted
  above) and the signature. The form defines the role: "the individual that has institutional authority to legally bind
  the institution in grants administration matters ... typically located in its Office of Sponsored Research or
  equivalent". Where a permission group requires institutional sponsorship, it "requires the signature of an Authorized
  Institutional Business Official and an active Federal Wide Assurance (FWA) number".
- **Prerequisites** (tutorial, "Last Updated: APRIL 2024",
  `https://s3.amazonaws.com/nda.nih.gov/cms/prod/Accessing%2BShared%2BData%2BApr2024.pdf`, saved
  `pages/nda2/e0c2ab1b564b82c5.pdf`): "You must be affiliated with an NIH-recognized research institution, defined by
  registration in the NIH's eRA (Electronic Research Administration) Commons system."; "Your institution must also
  maintain an active Federalwide Assurance (FWA) with the Office of Human Protections."; "You must have a
  research-related need to access the data." And: "Signing Officials are defined by the assignment of the "SO" role in
  your institution's eRA Commons profile."; "Signatures cannot be typed; they must be either digitally or physically
  signed."

### 3.3 Proposal, review time, cost, environment, duration

| Question | What the archive says | Where |
|---|---|---|
| Proposal | A title and a "Research Data Use Statement": "Describe the purpose of the scientific investigation ... Describe how NDA data will be accessed by all recipients on this DUC. If data will be downloaded, describe how the data will be managed throughout the course of the proposed research, including the plan for data deletion." The tutorial lists "Your research question or interest", "The general data you are interested in", "How the data will be accessed". The form's own burden estimate: "15 min to 1.5 hours per response". | DUC section 3; tutorial p. 4 |
| Ethics review | "Recipients are responsible for determining whether their proposed research with data from the NIMH Data Archive necessitates consultation with their Institutional Review Board." The form has a field "Requires IRB Approval: Yes / No" filled per permission group. | DUC term 5 and section 1 |
| Review time | "Once NDA receives a Data Use Certification, it is: 1. Checked for completeness. 2. Sent to the Data Access Committee (DAC) for review and approval. This process can take up to 10 business days, and additional clarification of your research plan may be requested." **This is the April 2024 tutorial; the current procedure page was not read (section 10).** | tutorial p. 9 |
| Cost | "Qualified researchers can request access to shared data within the NIMH Data Archive (NDA) free of charge." | tutorial p. 2 |
| Environment | Not remote-only: "Once approved, researchers can download, or access in place, their desired data". Downloaded data are kept on systems meeting NIST SP 800-171; a box is ticked if "cloud computing and/or a third-party system" is used. | tutorial p. 2; DUC sections 4, 5 |
| Redistribution | "not to distribute controlled-access data to any entity or individual not identified in the request"; sharing only with researchers "listed on a non-expired DUC for the same Permission Group". | DUC term 1 |
| Duration | "for a period of one year and this DUC will automatically terminate at that time"; renewal with a progress report, which "will become an option 60 days prior to the DAR expiration date". At close-out, "destroy all copies, versions, and data derivatives of the data". | DUC terms 17, 9; tutorial p. 10 |
| Publication duties | An "NIMH Data Archive Study" is created "for each publication, computational pipeline, or other public disclosure of results ... whether reporting positive or negative results"; no subject-level derived data are distributed without the Help Desk's approval. | DUC terms 11, 3 |
| Adding a recipient later | An updated certification "newly signed by the lead recipient and the institutional Signing Official", sent to the Help Desk. So the owner is better listed from the start. | tutorial p. 10 |
| Moving institution | "Recipients who change institutional affiliation will be removed from the DUC and must submit a new request". | DUC term 1 |

A point for the owner's institution, not settled here: the certification binds where the data may sit and who may
touch them. Whether a cloud coding session may hold the downloaded files is a question for the signing official under
sections 4 and 5 of the form; until it is answered, the safe assumption is that the analysis of these files runs on the
institution's own systems by the listed recipients, and only aggregate results leave them.

### 3.4 Collections with item-level ratings across treatment arms

Collection pages `https://nda.nih.gov/edit_collection.html?id=<id>`, saved under `pages/collections/`. Subject counts
are the "Shared Data" tab's. "Limited to General Research Use." is each page's data use limitation where shown.

| Collection | Id | Subjects shared | Treatment arms (the page's description, or as noted) | Rating structures shared (subjects) |
|---|---|---|---|---|
| STAR\*D | 2148 | 4,266 | sequences of medication and psychotherapy after an initial antidepressant; augmenting or switching (page). The arms by level are in the trial's papers, not re-read here. | Hamilton Rating Scale for Depression (4041), Quick Inventory of Depressive Symptomatology (4039), Inventory of Depressive Symptomatology (3890), Level Exit Form (4041), Side Effects (3671), Patient-Rated Inventory of Side Effects (3672), Clinic Visit (3680) |
| CATIE schizophrenia | 2081 | 1,460 | "perphenazine, fluphenazine decanoate, clozapine, olanzapine, quetiapine, risperidone and ziprasidone"; "rerandomized to a new treatment in the event of treatment failure" | Structured Clinical Interview for the Positive and Negative Syndrome Scale (1450), Calgary Depression Rating Scale (1451), Clinical Global Impression of Severity (1452), Treatment Variables (1460), Phase Discontinuation Variables (1460), Neurocognitive Battery (1434), adverse events (1451) |
| CO-MED | 2158 | 816 | two medications in combination as first step against one (page); an associated study's abstract on the STAR\*D page names "citalopram, escitalopram, bupropion SR plus escitalopram, and venlafaxine plus mirtazapine" across the two trials | Hamilton Rating Scale for Depression (665), Inventory of Depressive Symptomatology (665), Quick Inventory (665), Clinical Trials: Randomization (665), side-effect scales (633, 665) |
| EMBARC | 2199 | 336 | the page's description gives the planned design ("citalopram, bupropion, and cognitive behavioral therapy"); the trial as published differs, which was not re-read here and should be checked before use | Hamilton Rating Scale for Depression (332), Quick Inventory (336), Mood and Anxiety Symptom Questionnaire (334), Snaith-Hamilton Pleasure Scale (335), Clinical Global Impression (287), plus EEG and MRI |
| STEP-BD | 2147 | 4,551 | "several different studies"; includes a randomized refractory-depression pathway (exit form, 66 subjects) | Montgomery-Asberg Depression Rating Scale (3931), Young Mania Rating Scale (3927), Clinical Monitoring Form (3732), Affective Disorders Evaluation (4107) |

Seen by title only and not pursued, being paediatric: TADS (2145, 439 subjects), TORDIA (2150, 429), the RUPP anxiety
study (2152, 128); and CALM (2146, 3,501), a collaborative-care anxiety trial. A fuller sweep of the archive for adult
anxiety and psychosis trials was not made (section 10).

**Are the ratings held item by item? Yes, by the structure definitions**, which are public
(`https://nda.nih.gov/api/datadictionary/v2/datastructure/<name>`, saved under `pages/dictionary/`):

- `hrsd01`, "Hamilton Rating Scale for Depression", 264 elements: one column per item ("HRS Initial insomnia", "HRS
  Depressed mood", "HRS Psychic anxiety", "HRS Somatic anxiety", "HRS Suicide", "HRS Work and interests", "HRS
  Agitation", "HRS Libido", ...) with "Days since baseline" and "Treatment level".
- `qids01`, 85 elements: the 16 items ("QIDS Sleep onset insomnia" ... "QIDS Psychomotor agitation") and totals.
- `madrs01`, 50 elements: the ten items ("Reported sadness" ... "Apparent sadness"), week, days since baseline.
- `ymrs01`, 33 elements: the eleven items ("Elevated Mood" ... "Insight").
- `panss01`, 392 elements: the 30 ratings (`pos_p1`-`pos_p7`, `neg_n1`-`neg_n7`, `gps_g1`-`gps_g16`) besides the
  interview prompts.

A definition says which columns exist, not which a collection filled; that is seen only after access. The published
item-level analyses of STAR\*D (one on its page analyses "item three" of the Hamilton scale across all four levels) show
the items are populated there.

## 4. Vivli, and Clinical Study Data Request

### 4.1 GSK and Lilly now route through Vivli

- **GSK.** Clinical Study Data Request's own page for GSK
  (`https://clinicalstudydatarequest.com/Study-Sponsors/Study-Sponsors-GSK.aspx`, saved `pages/vivli/f40b58bbdcca292c.html`):
  "GSK studies listed on CSDR platform span the period from December 2000 to December 2022. Starting in 2023, all new
  data requests are directed to the Vivli platform (www.vivli.org) for further assessment and data sharing." GSK's own
  document, dated "July 2025" (`https://www.gsk-studyregister.com/gsk-patient-level-data-sharing-july2025.pdf`, reached
  by redirect from the 2023 address; saved `pages/vivli/97ce45a4e0ce8310.pdf`), has the same sentence and "GSK studies
  listed since December 2000 / To request data visit: www.Vivli.org".
- **Lilly.** Clinical Study Data Request's page for Lilly
  (`https://clinicalstudydatarequest.com/Study-Sponsors/Study-Sponsors-Lilly.aspx`, saved
  `pages/yoda_msd/06dbafeda41f613f.html`): "Lilly is no longer accepting data sharing requests via this Clinical Study
  Data Request consortium. Please refer to Lilly Clinical Study Data Sharing for details on how to make a data access
  request via an alternative platform." Lilly's Vivli member page (`https://vivli.org/ourmember/lilly/`): "Data
  requestors should use the Vivli Data request form to request Lilly data package(s)."

So the question the test 3 record left open is closed: for the duloxetine, paroxetine, bupropion and lamotrigine trials
behind the published item-level analyses, the route today is Vivli. Clinical Study Data Request still exists (its pages
carry "© 2026"); its news page's newest item is dated 16 March 2020. It was not examined further, since neither sponsor
of interest takes requests there.

### 4.2 Vivli's terms

| Question | What Vivli says | Where (all vivli.org; saved under `pages/vivli/` and `pages/vivli2/`) |
|---|---|---|
| Who may request | "To request data, a researcher or team must first create an account on Vivli and submit a research proposal. You do not have to be a member to request data using Vivli." No rank is required of the lead researcher in any page read; the worksheet's degree field says "(If the degree is in progress, enter the current year and make a note in the Education box above)". | `/resources/faqs/`; request worksheet 4.1 (`/drf-worksheet`, October 2026) |
| Who signs | The agreement is with the institution: "WHEREAS, Recipient is an institution that desires access"; the worksheet: "list only one organization (full name) under which you will carry out the research and which will sign the Data Use Agreement"; "The Institution Official is the authorized signatory for the institution." The agreement "is non-negotiable". A team member at another institution "will need to have a DUA in place from their institution". | Data Use Agreement v. 1.4 (April 2025); worksheet; DocuSign instructions (2023); request guide 3.4 |
| Statistician | "All research teams submitting a Vivli data request must include a qualified statistician. The statistician must have a degree in statistics, or similar field, or publications relevant to the proposed research where the individual conducted the statistical analysis." The lead researcher may be the statistician if they meet this. | Policies in Brief (V 1.0, 28 October 2022); worksheet |
| Proposal | Title and design, "Lay summary explaining the relevance of the project to science and public health", specific aims and hypotheses, "Project timeline, dissemination and publication plan", "Statistical Analysis Plan", "Information about funding", conflicts of interest, the list of studies. The plan is published when the paper is. | request guide 3.4 (June 2024) |
| Review | Three steps: "Vivli Administrator form check", "Data Contributor Review — Check feasibility of fulfilling request", "Approving Entity, Scientific Panel, or Independent Review Panel — Reviews based upon the merits of the research proposal." | `/about/data-request-review-process/` |
| Time | "On average it takes a few months to access data in the Vivli platform, but the timeline will vary depending on the number of data contributors, the number of studies, and your availability to respond to comments." A change after approval (lead, statistician, studies, analysis plan) "could take an additional 2-5 months"; studies can be added after approval "one time". | FAQ; request guide; policies |
| Cost | "Requesting data is free and available to everyone." The standard environment: "No charge, 365 days / $12/day after 365 days" (2 CPUs; "Office 365, Jupyter Notebook, Python, STATA and R"); with SAS, "No charge, 90 days / $25/day after 90 days"; a GPU machine from "$50/day". Prices are headed "Computer Charge (for 2025)". | FAQ; `/resources/vivli-secure-research-environment/` |
| Environment | Per member: "Users either can access the data by downloading it or have access to a remote desktop workspace in a secure virtual research environment." The company members read here all use the environment. "Users may bring in their own data, tools, algorithms, and statistical software ... upon request." "You may request to export intermediate or final results". The environment "does not support Docker". | FAQ; environment page; request guide |
| Duration | "The Data Use Agreement allows for 1 year for accessing the data from the date it was executed by Vivli."; "DUA extensions are given in 1-year intervals." | request guide 3.4, section 13 |
| Publication duties | A copy of any publication to Vivli "at least 30 days prior to journal submission"; if nothing is publishable, a summary of results, posted with the analysis plan. | request guide, section 14 |
| Item-level data | Not stated scale by scale. Members provide the "Raw dataset. This is the data collected for each patient in the clinical study" and the analysis-ready dataset (Lilly, GSK pages), with the annotated case report form and dataset specifications. Item scores are part of what a case report form collects, and the published item-level analyses of Lilly's and GSK's trials were made from such datasets (test 3 record). Whether a given trial's package has them is asked through Vivli's enquiry form before a request. | member pages |

### 4.3 Conditions set by individual members that bear on this project

- **GSK** (`/ourmember/gsk/`): "Further research must therefore study the medicine or disease that was researched in
  the original studies."; "Research teams must be appropriately qualified and should include a biostatistician to
  perform analyses."; and

  > "Data will not be provided to the requesters to construct an AI-ML model that will serve as the foundation for a
  > commercial product or where the codes, scripts, parameters, final model, resulting software are not made accessible
  > to the wider community via an open-source platform like GitHub, regardless of publication."

  GSK's document adds: "Access to GSK data is provided only for a period of 12 months." and that the agreement "includes
  requirements to publish results of the analysis in a scientific journal or pre-print option and open-source release
  of any software or models."
- **Lilly** (`/ourmember/lilly/`): "data are provided in a secure research environment"; "Data will not be provided to
  requestors to construct an AI-ML model that will serve as the foundation for a commercial product."; review by "a
  fully independent review panel"; studies in a US submission "on or after 1999" are listed.
- **AstraZeneca** (`/ourmember/astrazeneca/`): "reserves the right to decline requests for data where proposed research
  will involve Artificial Intelligence (AI) solutions deemed High or Very High risk level and where risk of patient
  re-identification persists alongside significant commercial risk to AstraZeneca."
- **Lundbeck**: trials "for products and indications approved in the United States and/or the European Union after
  January 1st, 2014, will be listed"; older ones by enquiry. **Otsuka**: data "filed with the US and EU medicines
  regulatory agencies on or after January 1, 2014". **AbbVie**: its own studies "completed as of May 1, 2004, and from
  legacy Allergan products Phase II-IV interventional clinical studies in patients completed after 2008". Pfizer and
  Takeda are members and share through the Vivli request form.

The project does not train a model on these data; it would compare relief profiles derived elsewhere with item-level
effects computed inside the environment. How a reviewer classes that under the clauses above is theirs to decide; the
proposal should say it plainly. The open-source condition is one the project already meets in intent, and the
"medicine or disease that was researched" condition fits an analysis of each compound's effect on its own trial's
symptom scale.

## 5. The Yale Open Data Access project (Johnson & Johnson)

The address the earlier pass tried returned 404; the working pages are `https://yoda.yale.edu/request/` and those
below (saved under `pages/yoda_msd/`).

| Question | What YODA says | Where |
|---|---|---|
| Who may request | "The Principal Investigator must be affiliated with an academic institution, research or healthcare organization, or government agency that will be required to certify by signing the Data Use Agreement that the organization assumes full responsibility for the research on behalf of the Principal Investigator, that the data will not be used in pursuit of litigation or for commercial interest, and that Human Research Protection Trainings have been completed." No rank requirement appears in the procedures (searched for student, trainee, faculty). | Data Release Procedures, "Last Updated January 2025" |
| Who signs | The principal investigator and the "DATA USER'S INSTITUTION" (signature block), against Yale University. | Janssen agreement, January 2024 |
| Proposal | Key personnel's "Names, degrees, and SCOPUS IDs (if available)"; funding source; "Conflict of Interest form for the PI and Key Personnel"; "Data Use Agreement Training"; a research proposal on the PDF template: "project title, scientific abstract, brief project background and statement of project significance, specific aims, research methods, narrative summary, project timeline, dissemination plan, and bibliography"; the trials requested; "redacted full CSRs or IPD". | `/request/`; procedures section 2 |
| Review time, stated | "The YODA Project estimates that a decision to grant or deny data access will be made within 30 days of receipt of the complete data request."; "The goal is to provide access to data within 30 days of the YODA Project's receipt of the researcher's signed Data Use Agreement." | `/request/data-request-review-process/` |
| Review time, reported | "Metrics as of July 1, 2026": complete request to data access "Median: 80", "IQR: 50.5-126", "Range: 9-714" days (n=531); submission to decision median 25; decision to fully executed agreement median 35 (IQR 16-72.5); executed agreement to access median 4. | Dashboard Metrics, July 2026 |
| Cost | "Yale will provide access to the Data ... at no cost to Data User. However, Data User shall bear its own costs regarding the conduct of the Research." | Janssen agreement 1.2 |
| Environment | "For requests approved to access participant-level data sets, all work on the data must take place within the secure platform. ... researchers have access to analytical tools, such as Stata, R, RStudio, Notepad, and OpenOffice. If needed, researchers are able to upload additional data sets to the secure platform."; "Data User shall not export the Data to any data platform other than the secure data platform"; "A maximum of three researchers will be granted access to the data platform per approved research proposal." Python is not in the list quoted. | procedures section 7; Janssen agreement 2 |
| Duration | "This Agreement will remain in effect for one (1) year from the Effective Date. At the discretion of Yale, this agreement may be eligible for renewal for additional one-year periods for on-going projects". | Janssen agreement 10.1 |
| Public posting | "The YODA Project will publicly post all data requests and associated registration materials, including Research Proposals". So the proposal, with the principal investigator's name, becomes public. | review-process page |
| Item-level data | Not stated scale by scale. The published PANSS item analysis of 18 risperidone and paliperidone trials (test 3 record) was made through this route, so the items are held for those trials. | test 3 record, section 8 |

## 6. MSD: EngageZone is retired

`https://engagezone.msd.com` (saved `pages/yoda_msd/269cb9b23ee176fd.html`):

> "EngageZone was retired and replaced at the end of 2024. If you were an EngageZone user, please contact your MSD
> Representative for more information."

The page still links a "DataSharing Application" and a procedure document; the procedure's address found by search
returned 404. The current terms were read on MSD's Vivli member page
(`https://vivli.org/ourmember/merck-sharp-dohme-llc-rahway-nj-usa/`, saved `pages/yoda_msd/c89dcfc2794bd78f.html`):

- Route: "external data requestors must submit a Data Sharing Request proposal via the External Data Sharing
  Application with their research proposal for consideration. If the request is approved and a Data Sharing Agreement
  (DSA) signed, MSD will upload the anonymized data into the Vivli platform for use by researchers in the secure Vivli
  research environment."
- Who: "Only qualified researchers with appropriate competencies who are engaged in rigorous, independent, and novel
  scientific research can submit a request"; "The research team must include a trained biostatistician." No rank is
  named; whether MSD's committee accepts a student as lead is not stated and would be asked of MSD.
- Proposal: "Background and rationale", "Objectives of the research", "Scientific Hypothesis", "Statistical analysis
  plan", "Publication plan", "Curricula Vitae of all researchers including the biostatistician".
- Review: "an internal MSD review committee comprised of subject matter experts", with an External Scientific Review
  Board where validity is questioned and a steering committee's final decision. No time is stated.
- Environment: "controls are in place to prevent the download of anonymized data provided for access".
- Scope: "MSD-sponsored global interventional clinical trials that are published on ClinicalTrials.gov"; data "made
  available for request approximately 18 months after clinical trial completion"; exceptions where the product "was
  co-developed with a partner or obtained from an external partner".
- "Funding requests are not supported under this procedure."

The 37 mirtazapine trials of the 2024 paper were requested "through the EngageZone portal"; whether the same legacy
trials are obtainable through the replacement was not established and is the first thing to ask MSD.

## 7. The routes side by side

| | NIMH Data Archive | Vivli (GSK, Lilly, Lundbeck, Otsuka, AbbVie, Pfizer, ...) | YODA (Johnson & Johnson) | MSD |
|---|---|---|---|---|
| Can the owner be the named requester? | No (lead recipient must not be a trainee); yes as an Other Recipient | No rank stated; degree may be "in progress"; a faculty co-investigator strengthens the qualifications review (this pass's judgement) | No rank stated | No rank stated; "qualified researchers" |
| Who else must sign | Faculty lead recipient; signing official (eRA Commons SO role) | Institution official, on a non-negotiable agreement | The owner's institution | A data sharing agreement with MSD |
| Extra people needed | none | a qualified statistician | none stated | "a trained biostatistician" |
| Proposal | a data use statement (short) | full proposal with analysis plan | full proposal on a template | full proposal, CVs |
| Review time | "up to 10 business days" (2024) | "a few months" on average | median 80 days to access (July 2026) | not stated |
| Cost | free | free; $12 a day after 365 days | free | not stated; Vivli environment terms |
| Where the analysis runs | downloaded, on compliant institutional systems | remote environment; results exported on request | remote platform only; three users | Vivli environment; no download |
| Duration | one year, renewable | one year, extensions by the year | one year, renewable | not stated |
| Item scores held | yes, by structure definition | in the raw datasets; ask per trial | yes for the PANSS trials analysed | ask MSD |
| Proposal made public | a summary of use and the recipient's name may be posted (term 15) | the analysis plan on publication | the whole request, on receipt | not stated |

## 8. What each route would add

Decision 9.162's tests 2 and 3 are registered against published knowledge: guideline text for test 2, "published trial
analyses that report effects per symptom item" for test 3. Neither needs participant-level data to run. The test 3
record's verdict ("Feasible as a descriptive known-answer check; not as a powered test across many compounds") is the
gap participant-level data would narrow, and the direct test in patients is the "in parallel" item of 9.162.

The compound-to-sponsor assignments in the two right-hand columns are from the papers cited in the test 3 record where
it names them, and otherwise from general knowledge of who sponsored which trials; **no platform's study listing was
read**, so each is to be confirmed by an enquiry before it is counted.

| Route | Test 2 (guideline distinctions) | Test 3 (derived relief against item-level effects) | Direct test in patients (9.131) |
|---|---|---|---|
| **NIMH: STAR\*D** | Little: its patients are one diagnosis. It could show whether presentations the guidelines separate inside depression (for example with prominent anxiety or insomnia) are separable by item profile at baseline, as a description. | Item-level change on the Hamilton and QIDS items under citalopram at level 1 (no placebo arm, so change and not placebo-controlled effect), and randomized comparisons between switch and augmentation options at level 2. | **The main dataset for it**: up to four treatment steps in the same patients with item scores at each visit (9.131). |
| **NIMH: CO-MED** | as STAR\*D | Randomized item-level contrasts between one antidepressant and two combinations; small (665 with ratings). | A second depression sample for replication; already paired with STAR\*D in published work listed on the STAR\*D page. |
| **NIMH: CATIE** | Little | Randomized head-to-head PANSS item contrasts among five or more antipsychotics in one population and one effect measure, which the published data lack for all but risperidone and paliperidone. | **The psychosis counterpart**: re-randomization after treatment failure in the same patients. |
| **NIMH: EMBARC, STEP-BD** | STEP-BD holds bipolar depression with MADRS and YMRS items, the presentation the test 2 record flags as inseparable from unipolar depression by construct set alone. | EMBARC: a placebo-controlled antidepressant contrast with item scores, if its arms are as published (to check). | Supplementary. |
| **Vivli: Lilly, GSK** | None | The trials behind three of the seven tabulated rows (SSRIs in part, duloxetine, lamotrigine) and the bupropion SR trial whose per-item outcomes are registered. With the raw data, one effect measure can be computed for every compound, which removes the cross-paper method differences the test 3 record lists. | None (single-step trials) |
| **Vivli: Lundbeck, Otsuka, AbbVie, Pfizer, Takeda, AstraZeneca** | None | Would turn "abstract only" compounds into rows (vortioxetine, brexpiprazole, cariprazine, vilazodone, levomilnacipran, sertraline, quetiapine among those the record names), subject to each sponsor's listing dates. | None |
| **YODA: Johnson & Johnson** | None | PANSS items for risperidone and paliperidone with active comparator arms; esketamine trials if listed. | None |
| **MSD** | None | Mirtazapine against placebo and against nine comparators on Hamilton items (37 trials), and asenapine against olanzapine on YMRS items: the head-to-head material the record calls the strongest. | None |

Two cautions on what participant-level data would not change. The scales still do not rate 7 of the 24 constructs (test
3 record), whatever the data source. And the uniform-method rule of CLAUDE.md still confines comparisons to one scale
and population; raw data make the effect measure uniform, not the instrument.

## 9. What the owner would have to do, in order

Steps 1 to 4 are the NIMH route, which is the only one that serves the direct patient test and is the fastest. Steps 5
to 7 are optional and serve test 3 only. Times quoted from a provider are marked "stated"; the rest are this pass's
estimates and depend on the owner's institution.

| # | Step | Who acts | Lead time |
|---|---|---|---|
| 1 | Ask a faculty member at the owner's own institution (the adviser is the natural choice) to be lead recipient, with the owner listed as an Other Recipient. Show them section 3.2: what they attest is data security to NIST SP 800-171 and the terms of use; the request is theirs to submit. | the owner, then the faculty member | days (estimate) |
| 2 | Find the institution's signing official (the person with the "SO" role in eRA Commons, usually in the sponsored-research office) and ask two things: will they sign the certification for this request, and on which institutional systems may the downloaded files be held. Ask the review board office whether a determination is needed for secondary analysis of de-identified data ("Recipients are responsible for determining whether their proposed research ... necessitates consultation with their Institutional Review Board"). | the owner or the faculty member | one to four weeks (estimate; institutional offices are the slow part) |
| 3 | The owner and the faculty member each create an archive account. The faculty member opens the Data Permissions dashboard, finds the permission group that holds collections 2148, 2081, 2158, 2199 and 2147 (not established here; section 10), and completes the request: title, Research Data Use Statement (purpose; data wanted; how accessed, managed and deleted), other recipients, signing official. The owner can draft the statement. | faculty member, with the owner's draft | accounts "1-3 business days" (a search summary of the archive's account procedure; not read on its page); the form itself "15 min to 1.5 hours" (stated on the form) |
| 4 | Lead recipient and signing official sign the generated certification by hand or digitally; the faculty member uploads it. The archive checks it and sends it to the Data Access Committee. | faculty member, signing official, then the archive | "up to 10 business days" (stated, 2024 tutorial), longer if clarification is asked |
| | **NIMH total** | | **about three to eight weeks from the first conversation (estimate)**, one year of access, renewable from 60 days before expiry |
| 5 | (Optional, test 3.) Decide which sponsors' trials are worth a request, starting from the test 3 record's table. Use each platform's enquiry form to confirm that a trial is listed and that its dataset holds item scores. Name a statistician for Vivli and MSD. | the owner; a statistician | two to six weeks (estimate; Vivli says it aims to answer support questions "within 1-2 business days", sponsors' answers to enquiries are not timed) |
| 6 | (Optional.) Write the proposal with an analysis plan. One Vivli request can span several members' studies, at the price of each member reviewing it; YODA and MSD are separate requests. Say in it that relief profiles are derived elsewhere and only compared with item effects inside the environment, and that code is released openly. The institution official signs each agreement without negotiation. | the owner, co-investigators, institution official | Vivli: "a few months" on average (stated). YODA: median 80 days, interquartile range 50.5 to 126 (reported, July 2026). MSD: not stated. |
| 7 | (Optional.) Run the analysis in the remote environment and request export of aggregate results. On YODA, R and Stata are named and Python is not; three users at most. Send the manuscript to Vivli 30 days before submission. | the owner | one year of access per agreement, renewable by the year; Vivli's standard environment is free for 365 days |

If only one thing is started this week, it is step 1, because every later NIMH step waits on a named faculty lead
recipient, and because the banner means the terms read today are not promised for later.

For the exam itself: tests 1 to 3 do not wait on any of this. The direct patient test can be stated as planned, with the
access route and its lead time, which this report documents.

## 10. Not completed, and unverified

- **The archive's standard operating procedure 4a was not read.** The page
  (`https://nda.nih.gov/nda/standard-operating-procedures`) is rendered by script from a content service on another
  host; this session's permission check denied the request to that service and it was not retried. The review time
  ("up to 10 business days") and the prerequisites therefore rest on the archive's April 2024 tutorial, which predates
  the July 2026 certification. The certification itself points to that page for "a description of sponsorship
  requirements". A reader with a browser can open the page directly.
- **The permission group of STAR\*D, CATIE, CO-MED, EMBARC and STEP-BD was not established**; the field is filled by
  script on the collection pages. It decides whether one request covers all five and whether institutional sponsorship
  and review-board approval are required for it. The dashboard that lists it needs an account.
- **The Federal Register notice of 3 June 2026** on the clearance of the archive's forms (document 2026-11045) was not
  read: the site redirected to a check on the visitor, which is a refusal and was respected. It may explain what
  changed in the July 2026 certification. A second source (omb.report holds the clearance documents) was found by
  search and not read.
- **The archive's account procedure** ("1-3 business days") is a search summary, not read on a page.
- **No study listing was read** on Vivli, YODA or MSD's application, so no compound is confirmed as requestable, and
  item-level availability per trial is inferred from published analyses and from the sponsors' description of a raw
  dataset.
- **MSD's current procedure document was not found** (404 at the address a search gave); MSD's terms are from its Vivli
  member page. Whether the legacy mirtazapine and asenapine trials are obtainable now is unknown.
- **Clinical Study Data Request's general terms** (review, agreement, environment) were not re-read, since GSK and
  Lilly have left it; other sponsors of psychiatric trials that may still use it were not surveyed.
- **No sweep of the archive** for further adult collections with item-level anxiety or psychosis ratings across
  treatment arms was made beyond the ten collection pages read; the archive's search is rendered by script.
- **EMBARC's arms**: the collection page describes the planned design; the published trial was not re-read.
- **Vivli's prices** are headed "for 2025"; a 2026 or 2027 table was not found.
- **Peer review:** this pass cites providers' own pages and documents for their terms, not papers; no preprint is
  cited.

## 11. What this changes in the earlier records

- `docs/records/2026-12/item_level_trial_effects_2026-12-05.md`, section 8: the access route for the Lilly duloxetine
  trials, the GSK paroxetine trials and the GSK lamotrigine trials is now Vivli, not Clinical Study Data Request; the
  MSD route is no longer "the EngageZone portal"; the YODA request page exists at `https://yoda.yale.edu/request/`.
  These are corrections for a session to make with a dated note; this pass did not edit the repository.
- `docs/open_decisions.md`, row 9.131: its account of the obstacle stands and is confirmed on the July 2026
  certification. Two additions it does not have: the same form lets the owner be an Other Recipient under a faculty
  lead recipient, and the data may be downloaded. Whether to add them is the owner's and the recording session's.
