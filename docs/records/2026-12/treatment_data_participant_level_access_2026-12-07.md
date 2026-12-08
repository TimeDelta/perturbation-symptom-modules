# Participant-level data for the treatment-differentiation case and what reaching it takes (pass G2, 7 December 2026; checked on Fable the same day)

**Status.** A research record, unregistered; the session that asked for it registers it after an independent check. It
holds pass G2's report with every correction of its check applied in place and marked, the items the check found
missing added and marked, and a table of where each is applied (section 0.2). It proposes and does not rule; the steps
of section 9 are things the owner may or may not do.

**Which model wrote what.** Pass G2: Fable 5.2 (`claude-fable-5-2`), 7 December 2026. Its check
(`G2_participant_level_access.verify.md`): Fable 5.2, the same day; verdict "G2's report is accurate in what it quotes
and counts, and its main practical conclusion holds", with five things to correct or add. This record and its section
12: Fable 5.2, no fallback, 8 December 2026. No part of it ran on another model.

**No graph.** Nothing here is measured on any graph, release, build or model. It reports what providers' own pages
said on 7 December 2026 about access to data; the counts are of subjects and data elements printed on those pages.

**Repository state read.** The pass read worktree `land-1204` at `f79c98c4`; the check at `12b44b32`. Rows 9.131 and
9.162 were read again on `origin/main` at `5a6cd996` for this record: 9.131 is unchanged, and 9.162's "In parallel"
sentence is unchanged.

**Saved pages.** Every page the pass and the check saved is copied to
`treatment_data_participant_level_access_2026-12-07_pages/`, each with the reader's record of address, time and
SHA-256. A path written `pages/...` in the text below is under that folder; `check_pages/...` is the check's
`verify_G2/pages/...`, copied to its `check_pages/` subfolder. Every page was read on 7 December 2026 with
`experiments/read_public_page.py` unless a line says otherwise; the pages under `fix_pages/` were read on 8 December
2026 (section 12.1).

**How to read the marks.** **[corrected, G2-n]** marks text changed by correction n of section 0.2; **[added by the
check]** marks text the pass did not have. **[corrected by the check]**, without a number, marks the one correction
of the check that is not among the nine numbered in 0.2 (the banner's extent, section 3.1; listed in 0.3).
**[fix, 8 December]** marks text changed after the record's own verification; each is listed in the last section.
Sections 12 to 14 are additions. "Compound", "medication" and "treatment"
are used throughout; file and data-structure names keep their own words.

The owner's worry (7 December 2026): "i'm just worried i don't have the data needed for the treatment differentiation
case". **[fix, 8 December]** This is the whole of the owner's message of 7 December 2026, 15:28 UTC, in the session's
transcript; it is in no committed file, so it cannot be checked against the repository.

## 0. Summary of the record

### 0.1 The answer as it stands after the check

Participant-level data with one column per scale item exist at the NIMH Data Archive (STAR\*D, CATIE, CO-MED, STEP-BD,
EMBARC) and, by the sponsors' accounts, behind Vivli, YODA and MSD's application. At the archive the obstacle is the
role of lead recipient: a graduate student cannot lead and can be an Other Recipient under a faculty lead recipient of
the same institution, with the institution's signing official signing. Two requests are needed if EMBARC is wanted.
Access is free, downloadable, for one year. The archive's tutorials of 2021 and 2024 give "up to 10 business days" for
its review; the pass's own estimate for the whole route is three to eight weeks; sponsor routes take months. The
"under review for potential modification" banner is still on the archive's pages. Whether record-level files may
enter an assistant session is a question for the archive or the signing official (section 12.1). Tests 2 and 3 as
registered do not need participant-level data; the direct test in patients does.

### 0.2 The check's corrections and where each is applied

| | The pass's wording | Corrected to | Applied in |
|---|---|---|---|
| G2-1 | the permission group of the five collections "not established" | two groups, read on the archive's public Study pages: "NDA-GRU" (STAR\*D, CATIE, CO-MED, STEP-BD) and "NIMH Data Archive" (EMBARC); so two requests | 1 item 7; 3.4; 9 step 3; 10 |
| G2-2 | "none of the five routes is closed to a graduate student's project" | established for the archive only (as an Other Recipient); no rank rule stated on Vivli's and YODA's pages; MSD unknown; Clinical Study Data Request not read | 1 item 1 |
| G2-3 | the Federal Register notice "not read" | read, with the clearance package, on reginfo.gov | 1 item 7; 3.5; 10 |
| G2-4 | "six collection pages" (section 2), "ten" (section 10) | eleven are saved | 2; 10 |
| G2-5 | "Requires IRB Approval: Yes / No" | no slash in the form | 3.3 |
| G2-6 | the raw-dataset sentence attributed to "Lilly, GSK pages" | it is Lilly's; GSK's says "dataset" | 4.2 |
| G2-7 | step 3: "The owner and the faculty member each create an archive account" | the owner need not create one first | 9 step 3 |
| G2-8 | STAR\*D: "item scores at each visit" | not supported by anything read; the schedule is to be read from the collection's documents | 8 |
| G2-9 | vortioxetine under Lundbeck and asenapine under MSD, stated as fact | both unconfirmed by the sponsors' own listing rules | 8 |

Of 149 quoted fragments the check searched for in its own re-extraction of the 56 saved files, 145 are word for word;
the other four are corrections G2-5 and G2-6 and two differences of spacing. The SHA-256 of each saved file matched
its record (55 of 55). Every subject count, element count and metric was recounted from the saved files and matches.
For this record twelve key quotations were searched again in the saved files (the two attestations of the
certification, its date and term 1; the tutorial's review time, cost and duration; the banner, on 12 saved pages;
EngageZone's notice; Vivli's statistician rule; YODA's median of 80 days; GSK's routing sentence): all found.

### 0.3 What the check found missing and where it is added

| Missing from the pass | Added in |
|---|---|
| NIH's notice NOT-OD-25-081 on generative AI tools and controlled-access data | 3.3 (pointer); 12.1 |
| The permission groups | 3.4 |
| The Federal Register notice and Supporting Statement A | 3.5 |
| The review-time sentence in the 2021 tutorial; the banner's exact extent | 3.3; 3.1 |
| Three further points of the certification (deletion attestation; data use limitations; a lead recipient who moves) | 3.3 |
| STEP-BD's further randomized pathways; EMBARC's "Blinded Clinical Trial: Yes" and size gap | 3.4 |
| Vivli's time in numbers (a search summary); Clinical Study Data Request's 2019 figure | 4.2 |
| What neither pass did | 10 |
| The check's verdict on each of the pass's conclusions | 13 |

## 1. The answer in short

1. **The data exist; what differs between the routes is who has to sign and how long it takes.** **[corrected,
   G2-2; the pass had "none of the five routes is closed to a graduate student's project"]** What is established: the
   archive lets a student work on the data as an Other Recipient but not lead; Vivli's and YODA's pages state no rank
   rule, which is an absence on the pages read and not a statement that a student-led request is accepted; MSD's
   position is unknown; Clinical Study Data Request's terms were not read. On the last three the institution signs the
   agreement, and whether the owner's institution lets a student be the named investigator is its own rule. Participant-level data with one column per scale item are held at the NIMH Data Archive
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
7. **One thing about the archive is still not established**, the current text of its standard operating procedure 4a
   (the page is rendered by script and a request to the content service behind it was denied by the session's
   permission check). **[corrected, G2-1 and G2-3]** The pass listed two more, which its check then read: the
   permission groups are printed on the archive's public Study pages, and there are two ("NDA-GRU" for STAR\*D, CATIE,
   CO-MED and STEP-BD; "NIMH Data Archive" for EMBARC), so EMBARC needs a second request with its own certification;
   and the Federal Register notice of 3 June 2026 is readable through the government's clearance site (section 3.5).

## 2. What was read, and the limits

- **Read on the provider's own pages:** the archive's Data Use Certification (PDF, "Last updated: July 2026"), its
  landing page, eleven collection pages **[corrected, G2-4; the pass had six here and ten in section 10]**, five data-structure definitions from its public data dictionary, its access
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

Present on every rendered archive page read on 7 December 2026 (the landing page `https://nda.nih.gov/landing_page.html`, saved
`pages/5604e6bdb798eb4c.html`, and the collection and study pages; the script shell at `/nda/access-data-info` and the
dictionary service's JSON carry no such text) **[corrected by the check]**; present and unchanged when the check read
the landing page again at 15:53 UTC the same day. The full text:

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
| Ethics review | "Recipients are responsible for determining whether their proposed research with data from the NIMH Data Archive necessitates consultation with their Institutional Review Board." The form has a field "Requires IRB Approval: Yes No" (two tick boxes; the pass wrote a slash **[corrected, G2-5]**) filled per permission group. | DUC term 5 and section 1 |
| Review time | "Once NDA receives a Data Use Certification, it is: 1. Checked for completeness. 2. Sent to the Data Access Committee (DAC) for review and approval. This process can take up to 10 business days, and additional clarification of your research plan may be requested." **This is the April 2024 tutorial; the current procedure page was not read (section 10).** **[added by the check]** The same sentence is in the archive's September 2021 tutorial (saved `pages/05372ad7d6e100bd.pdf`), so it was the archive's statement from 2021 to 2024. | tutorial p. 9 |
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
institution's own systems by the listed recipients, and only aggregate results leave them. **[added by the check]** NIH
has a notice that bears on this, NOT-OD-25-081; what it says, how it was read and why it is a question and not a
finding are in section 12.1.

**[added by the check]** Three further things the certification holds: in section 4, a second tick box by which the
lead recipient attests that "all previously accessed NDA datasets with the exception of datasets from active DARs were
deleted" (no burden for a first request, but one of the things the faculty member signs); in section 3, that for
controlled-access data the statement "must demonstrate adherence to the consent-based data use limitations described
in the NDA Permissions Dashboard" (for the four "NDA-GRU" collections the limitation shown is "Limited to General
Research Use.", which a study of treatment differentiation fits); and in term 1: "If the Lead Recipient changes
institutions, a new DAR can be submitted by the Lead Recipient's institution or a new Lead Recipient can submit a new
DAR.", so a lead recipient who moves ends the access.

### 3.4 Collections with item-level ratings across treatment arms

Collection pages `https://nda.nih.gov/edit_collection.html?id=<id>`, saved under `pages/collections/`. Subject counts
are the "Shared Data" tab's. "Limited to General Research Use." is each page's data use limitation where shown.

| Collection | Id | Subjects shared | Treatment arms (the page's description, or as noted) | Rating structures shared (subjects) |
|---|---|---|---|---|
| STAR\*D | 2148 | 4,266 | sequences of medication and psychotherapy after an initial antidepressant; augmenting or switching (page). The arms by level are in the trial's papers, not re-read here. | Hamilton Rating Scale for Depression (4041), Quick Inventory of Depressive Symptomatology (4039), Inventory of Depressive Symptomatology (3890), Level Exit Form (4041), Side Effects (3671), Patient-Rated Inventory of Side Effects (3672), Clinic Visit (3680) |
| CATIE schizophrenia | 2081 | 1,460 | "perphenazine, fluphenazine decanoate, clozapine, olanzapine, quetiapine, risperidone and ziprasidone"; "rerandomized to a new treatment in the event of treatment failure" | Structured Clinical Interview for the Positive and Negative Syndrome Scale (1450), Calgary Depression Rating Scale (1451), Clinical Global Impression of Severity (1452), Treatment Variables (1460), Phase Discontinuation Variables (1460), Neurocognitive Battery (1434), adverse events (1451) |
| CO-MED | 2158 | 816 | two medications in combination as first step against one (page); an associated study's abstract on the STAR\*D page names "citalopram, escitalopram, bupropion SR plus escitalopram, and venlafaxine plus mirtazapine" across the two trials | Hamilton Rating Scale for Depression (665), Inventory of Depressive Symptomatology (665), Quick Inventory (665), Clinical Trials: Randomization (665), side-effect scales (633, 665) |
| EMBARC | 2199 | 336 | the page's description gives the planned design ("citalopram, bupropion, and cognitive behavioral therapy"); the trial as published differs, which was not re-read here and should be checked before use. **[added by the check]** The page marks it "Blinded Clinical Trial: Yes" and gives "three treatment conditions (n=225 each)" against 336 subjects shared, a second reason to check | Hamilton Rating Scale for Depression (332), Quick Inventory (336), Mood and Anxiety Symptom Questionnaire (334), Snaith-Hamilton Pleasure Scale (335), Clinical Global Impression (287), plus EEG and MRI |
| STEP-BD | 2147 | 4,551 | "several different studies"; includes a randomized refractory-depression pathway (exit form, 66 subjects). **[added by the check]** Its page also lists supporting documents "RAD Randomization", "PAD Randomization" and "REFD Randomization", and the `madrs01` and `ymrs01` definitions carry "step pathway" and "days since randomization" columns: more randomized pathways than the one named, and the more relevant material for the bipolar-depression distinction of test 2 | Montgomery-Asberg Depression Rating Scale (3931), Young Mania Rating Scale (3927), Clinical Monitoring Form (3732), Affective Disorders Evaluation (4107) |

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

**[added by the check: the permission groups, section 5.1 of the check]** The archive's Study pages are plain HTML and
print, for each collection a study used, its permission group (read 7 December 2026 with
`experiments/read_public_page.py`; saved under `check_pages/b/` and `check_pages/c/`):

| Collection | Permission group as printed | Read on |
|---|---|---|
| 2148 STAR\*D | "NDA-GRU", "Data Use Limitations: Limited to General Research Use." | `https://nda.nih.gov/study.html?id=608` (address from a web search); also `?id=1307` |
| 2081 CATIE | "NDA-GRU" | `https://nda.nih.gov/study.html?id=1000` |
| 2158 CO-MED | "NDA-GRU" | `https://nda.nih.gov/study.html?id=1307` |
| 2147 STEP-BD | "NDA-GRU" | `https://nda.nih.gov/study.html?id=437` |
| 2199 EMBARC | "NIMH Data Archive" | `https://nda.nih.gov/study.html?id=1307` and `?id=1336` |

So one request covers STAR\*D, CATIE, CO-MED and STEP-BD, and EMBARC is a separate request with its own certification
and signatures; the certification says "Access to shared record-level data in NDA is provisioned at the level of a
Permission Group." Still not established: whether either group requires institutional sponsorship or review-board
approval (filled per group on the dashboard, which needs an account). A Study page was created when its study was
shared; the group shown is taken to be current because the same label appears on five pages, but the dashboard is the
authority.

A definition says which columns exist, not which a collection filled; that is seen only after access. The published
item-level analyses of STAR\*D (one on its page analyses "item three" of the Hamilton scale across all four levels) show
the items are populated there.

### 3.5 The Federal Register notice and what changed in July 2026 (added by the check)

The pass met a visitor check at federalregister.gov (a refusal, respected) and named omb.report as an unread second
source. omb.report answered 403 to the reader on 7 December 2026, a refusal, respected. The government's clearance
site holds the same package and was readable:

- `https://www.reginfo.gov/public/do/PRAViewICR?ref_nbr=202606-0925-001` (saved `check_pages/b/4699dd49f8b1b20c.html`):
  control number 0925-0667; "Revision of a currently approved collection"; "Date Received in OIRA: 06/03/2026";
  "Approved without change"; "Conclusion Date: 07/06/2026"; expiration 07/31/2029; 60-day notice "91 FR 10621
  03/04/2026"; 30-day notice "91 FR 33185 06/03/2026"; public comments: No.
- The 30-day notice itself (saved `check_pages/d/36f211dabb3c7d8d.pdf`): Federal Register vol. 91, no. 106, 3 June
  2026, pages 33185 to 33186, "[FR Doc. 2026-11045 Filed 6-2-26; 8:45 am]". It states 950 access requests a year at 90
  minutes each.
- Supporting Statement A, dated April 29, 2026 (saved `check_pages/d/d4b2697889d74ca7.txt`, a Word file), section
  A.15: "For the DUC, NDA has updated the wording of the user attestations, updated data use terms and conditions, and
  updated formatting and hyperlinks."; "New checkboxes are included to signal the specific awarenesses of the lead
  recipient and the signing official to new policies and standards. Also, new instructions are included for reporting
  Data Use Violations."

It says nothing about the banner, a review of the repository, review times or trainees. So the July 2026 form is a
revision of attestations and terms, and the clearance record gives no sign of what the banner's "potential
modification" would be.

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
| Time | "On average it takes a few months to access data in the Vivli platform, but the timeline will vary depending on the number of data contributors, the number of studies, and your availability to respond to comments." A change after approval (lead, statistician, studies, analysis plan) "could take an additional 2-5 months"; studies can be added after approval "one time". **[added by the check]** A web search summary attributes to a Vivli page "an average of 5.4 months" from submission to data access; the page was not found (Vivli's request page shows the timeline as an image), so that is a search summary and not a reading. Clinical Study Data Request's news page, which the pass saved, reports the time from request form to access falling "from 200 days in 2018 to 139 days in 2019". | FAQ; request guide; policies |
| Cost | "Requesting data is free and available to everyone." The standard environment: "No charge, 365 days / $12/day after 365 days" (2 CPUs; "Office 365, Jupyter Notebook, Python, STATA and R"); with SAS, "No charge, 90 days / $25/day after 90 days"; a GPU machine from "$50/day". Prices are headed "Computer Charge (for 2025)". | FAQ; `/resources/vivli-secure-research-environment/` |
| Environment | Per member: "Users either can access the data by downloading it or have access to a remote desktop workspace in a secure virtual research environment." The company members read here all use the environment. "Users may bring in their own data, tools, algorithms, and statistical software ... upon request." "You may request to export intermediate or final results". The environment "does not support Docker". | FAQ; environment page; request guide |
| Duration | "The Data Use Agreement allows for 1 year for accessing the data from the date it was executed by Vivli."; "DUA extensions are given in 1-year intervals." | request guide 3.4, section 13 |
| Publication duties | A copy of any publication to Vivli "at least 30 days prior to journal submission"; if nothing is publishable, a summary of results, posted with the analysis plan. | request guide, section 14 |
| Item-level data | Not stated scale by scale. Members provide the "Raw dataset. This is the data collected for each patient in the clinical study" (Lilly's page; GSK's reads "Raw dataset . This is the dataset collected for each patient in the clinical study." **[corrected, G2-6]**) and the analysis-ready dataset, with the annotated case report form and dataset specifications. Item scores are part of what a case report form collects, and the published item-level analyses of Lilly's and GSK's trials were made from such datasets (test 3 record). Whether a given trial's package has them is asked through Vivli's enquiry form before a request. | member pages |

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
| **NIMH: STAR\*D** | Little: its patients are one diagnosis. It could show whether presentations the guidelines separate inside depression (for example with prominent anxiety or insomnia) are separable by item profile at baseline, as a description. | Item-level change on the Hamilton and QIDS items under citalopram at level 1 (no placebo arm, so change and not placebo-controlled effect), and randomized comparisons between switch and augmentation options at level 2. | **The main dataset for it**: up to four treatment steps in the same patients (9.131). **[corrected, G2-8]** The pass's "with item scores at each visit" is not supported by anything it read: the collection page gives counts of subjects per structure, not the assessment schedule. From general knowledge of the trial, not verified, the Hamilton scale was rated by telephone at entry to and exit from each level and the Quick Inventory at clinic visits; the collection lists an "IVR Form" (4041) and "Research Outcomes Assessors" (1857) beside "Clinic Visit" (3680). Which scale is available at which time point should be read from the collection's documents before the patient test is designed around it. |
| **NIMH: CO-MED** | as STAR\*D | Randomized item-level contrasts between one antidepressant and two combinations; small (665 with ratings). | A second depression sample for replication; already paired with STAR\*D in published work listed on the STAR\*D page. |
| **NIMH: CATIE** | Little | Randomized head-to-head PANSS item contrasts among five or more antipsychotics in one population and one effect measure, which the published data lack for all but risperidone and paliperidone. | **The psychosis counterpart**: re-randomization after treatment failure in the same patients. |
| **NIMH: EMBARC, STEP-BD** | STEP-BD holds bipolar depression with MADRS and YMRS items, the presentation the test 2 record flags as inseparable from unipolar depression by construct set alone. | EMBARC: a placebo-controlled antidepressant contrast with item scores, if its arms are as published (to check). | Supplementary. |
| **Vivli: Lilly, GSK** | None | The trials behind three of the seven tabulated rows (SSRIs in part, duloxetine, lamotrigine) and the bupropion SR trial whose per-item outcomes are registered. With the raw data, one effect measure can be computed for every compound, which removes the cross-paper method differences the test 3 record lists. | None (single-step trials) |
| **Vivli: Lundbeck, Otsuka, AbbVie, Pfizer, Takeda, AstraZeneca** | None | Would turn "abstract only" compounds into rows (vortioxetine, brexpiprazole, cariprazine, vilazodone, levomilnacipran, sertraline, quetiapine among those the record names), subject to each sponsor's listing dates. **[corrected, G2-9: unconfirmed]** Vortioxetine's first approvals were, from general knowledge, in 2013, so under Lundbeck's own rule ("approved [...] after January 1st, 2014") it is an enquiry and not a listed study. | None |
| **YODA: Johnson & Johnson** | None | PANSS items for risperidone and paliperidone with active comparator arms; esketamine trials if listed. | None |
| **MSD** | None | Mirtazapine against placebo and against nine comparators on Hamilton items (37 trials), and asenapine against olanzapine on YMRS items: the head-to-head material the record calls the strongest. **[corrected, G2-9: unconfirmed]** MSD's page excepts products "co-developed with a partner or obtained from an external partner", and asenapine's rights have, from general knowledge, changed hands; both MSD assignments are to be asked of MSD. | None |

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
| 3 | The faculty member creates an archive account; the owner need not create one first **[corrected, G2-7]** (tutorial, p. 5: the lead recipient "can create a new user to add if they do not yet have an NDA account"; p. 9: "If any of your collaborating personnel did not have NDA accounts, these will be created upon approval."; creating one early does no harm). The faculty member opens the Data Permissions dashboard and completes one request for the permission group "NDA-GRU" (collections 2148, 2081, 2158 and 2147) and, if EMBARC is wanted, a second for "NIMH Data Archive" (collection 2199), each with its own certification and signatures; the two can run side by side **[corrected, G2-1]**. Each request: title, Research Data Use Statement (purpose; data wanted; how accessed, managed and deleted), other recipients, signing official. The owner can draft the statement. | faculty member, with the owner's draft | accounts "1-3 business days" (a search summary of the archive's account procedure; not read on its page); the form itself "15 min to 1.5 hours" (stated on the form) |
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
- **[corrected, G2-1]** The permission groups are established (section 3.4): two groups, so two requests if EMBARC is
  wanted. **Still not established:** whether either group requires institutional sponsorship or review-board approval;
  the dashboard that lists that needs an account.
- **[corrected, G2-3]** The Federal Register notice of 3 June 2026 (document 2026-11045) was not read by the pass
  (federalregister.gov redirected to a check on the visitor: a refusal, respected; omb.report answered 403 to the
  check: a refusal, respected). The check read it and the clearance package on reginfo.gov (section 3.5).
- **The archive's account procedure** ("1-3 business days") is a search summary, not read on a page.
- **No study listing was read** on Vivli, YODA or MSD's application, so no compound is confirmed as requestable, and
  item-level availability per trial is inferred from published analyses and from the sponsors' description of a raw
  dataset.
- **MSD's current procedure document was not found** (404 at the address a search gave); MSD's terms are from its Vivli
  member page. Whether the legacy mirtazapine and asenapine trials are obtainable now is unknown.
- **Clinical Study Data Request's general terms** (review, agreement, environment) were not re-read, since GSK and
  Lilly have left it; other sponsors of psychiatric trials that may still use it were not surveyed.
- **No sweep of the archive** for further adult collections with item-level anxiety or psychosis ratings across
  treatment arms was made beyond the eleven **[corrected, G2-4; the pass had ten]** collection pages read; the archive's search is rendered by script.
- **EMBARC's arms**: the collection page describes the planned design; the published trial was not re-read.
- **Vivli's prices** are headed "for 2025"; a 2026 or 2027 table was not found.
- **[added by the check]** Clinical Study Data Request's own terms (who may request, review, environment) were asked for
  in the brief and not read by the pass or the check; other sponsors of psychiatric trials still on that platform were
  not surveyed. No provider was contacted, no account was created. The assessment schedule of STAR\*D and the
  sponsorship history of vortioxetine and asenapine are stated from general knowledge and marked so.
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

## 12. Added: routes and the source rules

### 12.1 NIH notice NOT-OD-25-081: what was found, how it was read, and why it is a question

**What the check reports.** Notice NOT-OD-25-081, "Protecting Human Genomic Data when Developing Generative Artificial
Intelligence Tools and Applications", released March 28, 2025 by the fetch tool's rendering **[fix, 8 December: the
date rests on that rendering alone and is not verified; NIH's news item below gives only its own date, May 22, 2025]**
(`https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-081.html`, address from a web search). In the fetch
tool's rendering, which passes text through a summarising step and gave the sentence in segments:

> "The GDS Policy and the Genomic Data User Code of Conduct state that sharing controlled-access data" [...] "with
> public generative AI tools (e.g., third party tools) via prompts or other user interfaces" [...] "is in violation of
> the provision on Non-Transferability, and by extension, the DUC."

The check says of this: "its rendering [...] should be confirmed on the page by a reader with a browser before it is
quoted in a record". **It has not been confirmed, so the wording above is not a verified quotation**; it stays here as
the fetch tool's rendering and is not relied on.

**[fix, 8 December] A second NIH publication, read and verified.** The record's verification found, by a web search,
NIH's own news item on the notice, and read it with `experiments/read_public_page.py` on 8 December 2026 at 07:25 UTC;
this step read it again at 07:57 UTC (HTTP 200, the site's robots file allowed it, no check on the visitor):
`https://grants.nih.gov/news-events/nih-extramural-nexus-news/2025/05/protecting-human-genomic-data-when-developing-generative-artificial-intelligence-tools-and-applications`,
saved `fix_pages/ced6286ae9050b4b.html` (the 07:25 copy, SHA-256
`ced6286ae9050b4b1dbacebb35aff8fce1599aee4aa5ba43d732827c7e286126`) and `fix_pages/a877c781b965d81f.html` (the 07:57
copy, SHA-256 `a877c781b965d81fa2fba8a890441d0ce30ba7a25a9cdf4ccdb5023f84b6b26a`; the two differ only in the host's
per-request script parameters and e-mail obfuscation, not in the article). It is an item of the NIH Extramural Nexus,
dated "May 22, 2025", and its text reads:

> "NIH issued a Guide notice ( NOT-OD-25-081 ) clarifying how to protect human genomic data obtained from NIH
> controlled-access repositories when using and developing generative artificial intelligence (AI) models consistent
> with the Genomic Data Sharing (GDS) Policy. The Guide notice, “ Protecting Human Genomic Data when Developing
> Generative Artificial Intelligence Tools and Applications ,” includes 1) a reminder that the GDS Policy does not
> allow users to share controlled-access data or their data derivatives with unauthorized users, including public
> generative AI tools, and 2) prohibits sharing of generative AI models and their parameters trained on human genomic
> data obtained from NIH controlled-access repositories. NIH intends to release future guidance outlining the
> responsible use and sharing of generative AI models based on controlled-access data."

What this settles and what it does not:

- **Verified, in NIH's words:** the notice exists under that number and title, and NIH summarises it as a reminder
  that the GDS Policy "does not allow users to share controlled-access data or their data derivatives with
  unauthorized users, including public generative AI tools". The substance the check reported no longer rests on the
  fetch tool's rendering.
- **A second point the check did not report:** the notice "prohibits sharing of generative AI models and their
  parameters trained on human genomic data obtained from NIH controlled-access repositories". Section 4.3 already
  says the project does not train a model on these data; the point is recorded here because it would bear on any
  later plan to fit a model to record-level files.
- **Still unverified:** the notice's own sentence (the three segments above) and its release date. Two further NIH
  pages the news item links under "Other Resources" were read on 8 December 2026 with the shell reader for them and
  hold neither: "Using Genomic Data Responsibly"
  (`https://sharing.nih.gov/accessing-data/accessing-genomic-data/using-genomic-data-responsibly`, which serves no
  robots file and redirects to
  `https://grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/accessing-data/using-genomic-data`;
  saved `fix_pages/3f663f8e9980f015.html`) and the Office of Science Policy's page on artificial intelligence
  (`https://osp.od.nih.gov/policies/artificial-intelligence/`, saved `fix_pages/2bdbcaa1e0e12b1d.html`); neither
  names the notice. The notice's own address was not requested again: the check on the visitor of 7 December stands
  as a refusal.
- **Still a question:** the news item, like the notice's title, speaks of "human genomic data". Whether NIH applies
  the notice to the archive's clinical ratings is not said on any page read.

How it would
reach the archive, on the certification the pass saved: term 1 is titled "Non-transferability of Agreement" and has
the recipient agree "not to distribute controlled-access data to any entity or individual not identified in the
request"; section 9 has the lead recipient and signing official certify that they "will abide by the Data Use Terms and
Conditions defined in this DUC and the Genomic Data User Code of Conduct"; section 4 speaks of "NIH controlled-access
data under the GDS Policy". The notice does not name the archive, and its title is about genomic data.

**What follows, as the check's inference and not a finding** (the Opus critic of the G3 check and the Fable recheck
both read it so): on the stricter reading, record-level files from the archive do not go into an assistant's session,
a prompt, or a cloud coding environment that is not one of the institution's attested systems. That would not block
the work: the structure definitions are public, so analysis code can be written and tested against synthetic tables
with the real column names (`hrsd01`, `qids01`, `panss01`, `madrs01`, `ymrs01`) and run by a listed recipient on the
institution's system, with only aggregate results brought back. The same shape applies inside Vivli's and YODA's
environments. Whether NIH applies the notice to the archive's clinical ratings is for the archive's Help Desk or the
signing official to say, and then for the owner.

**How it was read: a finding for the owner, not repaired here.** The check's log: "the shell reader met a visitor
check (refusal, respected for that route); read with the fetch tool". CLAUDE.md: "A refusal by the site is respected.
A page behind a robots rule or a check that the visitor is human is not read through a cache, a mirror or a solved
challenge", and "A page that carries a check that the visitor is human stays a refusal at any status". The fetch tool
is none of the three things named, and the address came from a search, so no permission prompt was involved; but the
same page had just answered an automated reader with a check on the visitor, and it was then read by another
automated reader. Whether that is within the rule is the owner's to say. **[fix, 8 December]** What this record relies
on is NIH's news item quoted above, read with the shell reader; nothing is relied on from the fetch tool's rendering,
which is kept, flagged, as what the check reported. The address for the owner to open, for the notice's own sentence
and date, is the notice's address above.

### 12.2 Routes, refusals and denials

- **Read with `experiments/read_public_page.py`** (addresses from web searches or from links on pages read): every
  provider page quoted. **[fix, 8 December]** The reader's records show three hosts serve no robots file ("none
  served, which the protocol treats as no restriction"): `nda.nih.gov` (27 records), `www.reginfo.gov` (5) and
  `s3.amazonaws.com` (2, the archive's tutorials); each other site's robots file was read first and allowed the page.
- **Refused, and respected:** federalregister.gov (redirect to a check on the visitor; the pass); omb.report (403; the
  check); the shell reader on the NIH notice (a check on the visitor; the check). **[fix, 8 December]** The first two
  were replaced by `www.reginfo.gov`, the clearance site of the Office of Management and Budget. That site is not
  NIH's and not the Federal Register's: the copy of the notice there
  (`https://www.reginfo.gov/public/do/DownloadDocument?objectID=169475601`) is part of the package NIH submitted for
  clearance. This record reads that as the provider's other publication and not as a mirror, but it is the same kind
  of step as the one question 3 of section 14 puts to the owner (a document met behind a check on the visitor on one
  host, then read on another host), so question 3 now names both.
- **Denied by the session's permission check, which is not an unanswered request:** the pass's request to the content
  service behind the archive's procedure page (`strapi.nimhda.org`), "DENIED by the session's permission classifier
  ('Unauthorized Access')"; not retried, not worked around. **The page affected is the archive's standard operating
  procedure 4a** (`https://nda.nih.gov/nda/standard-operating-procedures`), which is therefore unread, not "not
  retrieved"; the owner can open it in a browser.
- **Read with the fetch tool:** the archive's procedure page (an empty script shell came back) and the NIH notice
  (section 12.1).
- **[fix, 8 December] Read on 8 December 2026 with `experiments/read_public_page.py`** (addresses from a web search
  and from links on the page read): NIH's news item on the notice and two NIH pages it links (section 12.1). None
  refused. One further address the verification's search returned, `https://sharing.nih.gov/node/221`, redirects to
  NIH's general sharing-policies page and does not hold the notice (the verification's finding; its copy is in its
  own working folder and is not copied here).
- **Stale addresses** (404): `nda.nih.gov/disclaimer.html`; the YODA address of the earlier pass; MSD's procedure
  document. Each was replaced by a second source named in the text.
- **Search summaries, not readings**, marked where they stand: the archive's "1-3 business days" for an account;
  Vivli's "5.4 months".
- No permission request to the owner was made by the pass or the check, so none went unanswered. No account was
  created, nothing was submitted, and nothing of the owner's went into a request.
- No page read is reported to carry text addressed to an AI assistant. **[fix, 8 December]** The four pages under
  `fix_pages/` were searched for such text and carry none; the three on `grants.nih.gov` carry a notice to all
  readers that NIH's websites are changing, on which nothing was done.

### 12.3 Licences and peer review

The record relies on no dataset and takes no data from any provider. It quotes the providers' own statements of their
terms in short extracts, each with its address, and keeps copies of the pages as the provenance of those quotations.
The copies in `_pages` are the providers' documents (the archive's certification and tutorials; Vivli's guide,
agreement and worksheet; GSK's document; YODA's procedures and Janssen agreement; a Federal Register notice and its
supporting statement); none carries an open licence that was read, and the Federal Register notice and the archive's
forms are U.S. government documents. Whether the copies are committed with the record or kept outside the repository
is for the session; 34 MB in all. No paper is cited, so the rules on peer review and preprints are not engaged.

## 13. Added: the check's verdict on each of the pass's conclusions

| The pass's conclusion | Follows? (the check) |
|---|---|
| The archive bars a graduate student as lead recipient and admits one as an Other Recipient | Yes. Both sentences are in the July 2026 certification (sections 8 and 7), and the tutorial says access "is granted to all personnel listed on the DUC". The signing official also attests "that all other recipients are associated with the sponsoring institution" |
| The archive is free, allows download, lasts a year, and is the fastest route | Yes for free, download and one year. "Fastest" rests on a 2021 to 2024 statement of the review time and on the pass's estimate of the institution's own steps; reasonable, not confirmed on the current procedure page |
| GSK and Lilly now route through Vivli | Yes, on Clinical Study Data Request's own pages and GSK's July 2025 document |
| EngageZone is retired; MSD requests go through MSD's application into Vivli's environment | Yes. Whether the legacy mirtazapine trials remain obtainable is unknown |
| Vivli and YODA state no rank requirement | Yes as a statement about the pages read; not a statement that a student-led request is accepted |
| Item-level data are held | For the archive: yes by structure definition; filled columns are seen only after access. For the companies: inferred from published analyses and the description of a raw dataset; no study listing was read |
| Tests 2 and 3 as registered do not need participant-level data | Yes; row 9.162 words test 3 as "published trial analyses that report effects per symptom item" and places the patient test "In parallel" |
| The banner means a request made sooner is exposed to fewer changes | An inference, marked as one. The clearance record of July 2026 shows no pending change, which neither supports nor contradicts it |
| "About three to eight weeks" for the archive route | An estimate, marked as one. With EMBARC it is two requests, which can run side by side |

## 14. Questions for the owner

These are gathered with the others at the end of the G3 record
(`treatment_data_precedent_and_sufficiency_2026-12-07.md`, section 11); the ones that arise here:

1. Whether to ask a faculty member of the owner's institution to be lead recipient, with the owner as an Other
   Recipient (section 9, step 1). Nothing else on the archive route can start before it.
2. Whether EMBARC is wanted at all (a second request; it already overlaps the model's data, row 9.131).
3. The NIH notice (section 12.1): whether reading it through the fetch tool after the shell reader met a check on the
   visitor was within "A refusal by the site is respected"; **[fix, 8 December]** with it, whether reading the Federal
   Register notice's copy on the Office of Management and Budget's clearance site, after federalregister.gov answered
   with a check on the visitor, was within the same rule (section 12.2; this record read it as the provider's other
   publication); and, for the archive's Help Desk or the signing official first, whether record-level files may enter
   an assistant session or a cloud coding environment at all, given that NIH's news item on the notice speaks of
   "human genomic data" and the archive's ratings are clinical.
4. Whether row 9.131 gains the two additions the pass names in section 11 (the owner may be an Other Recipient; the
   data may be downloaded), and now a third from the check (two permission groups).
5. The pages only a browser can open: the archive's standard operating procedure 4a; the permissions dashboard (needs
   an account); and **[fix, 8 December]** the NIH notice's own page, for its own sentence on generative AI tools and
   its release date only. That the notice exists, its title and NIH's summary of it are verified on NIH's news item
   (section 12.1) and need no browser.

## Files

Beside this record in `docs/records/2026-12/`:

- `treatment_data_participant_level_access_2026-12-07.progress.md`: the pass's log, the check's log, this step's note.
- `treatment_data_participant_level_access_2026-12-07_pages/`: the pass's saved pages (`collections/`, `dictionary/`,
  `nda2/`, `spa/`, `vivli/`, `vivli2/`, `yoda_msd/` and five files at the top) and, under `check_pages/`, the check's
  (`a/` to `d/`, `ssa.txt`; **[fix, 8 December]** the check's `e/` is empty, here as in the check's own folder, and
  git will not carry it) and, under `fix_pages/`, the four pages read on 8 December 2026 (section 12.1); each page
  with the reader's record beside it.
- `treatment_data_participant_level_access_2026-12-07/`: `pass/` (the report as first written) and `check/` (the
  check's report and its two scripts).
- `treatment_data_participant_level_access_2026-12-07_bib_drafts.bib`: a note only; the record cites no paper.
- `treatment_data_participant_level_access_2026-12-07.recheck.md` and `.recheck.progress.md`: the verification of this
  record (round 1, 8 December 2026); `treatment_data_participant_level_access_2026-12-07.fix.progress.md`: the log of
  the corrections made after it.

The originals stay in scratch under
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/treatment_data_1207/`.

## Corrections after the check (8 December 2026)

Made on Fable 5.2 (`claude-fable-5-2`), no fallback, after round 1 of the record's verification
(`treatment_data_participant_level_access_2026-12-07.recheck.md`). Each is marked **[fix, 8 December]** where it
stands. The record as it stood before them is kept in scratch under `fable_queue_1208/S4-G2_round2_prefix/`. Nothing
here is measured on a graph. No finding was disputed.

| Finding of the verification | Correction | Re-read for it |
|---|---|---|
| B1 (blocking), sections 12.1 and 14 question 5: the notice's wording left unconfirmed after one route, no second source tried | 12.1 gains NIH's Extramural Nexus item of May 22, 2025 with its full quotation, address, times and two saved copies; the block quotation stays, flagged as the fetch tool's rendering and not relied on; the second point (no sharing of generative AI models and their parameters trained on such data) is recorded; question 5 is narrowed to the notice's own sentence and date; question 3 says the item speaks of "human genomic data". Whether the notice reaches the archive's clinical ratings stays a question | The news item, read again with `experiments/read_public_page.py` at 07:57 UTC (200, robots allowed, no visitor check), `fix_pages/a877c781b965d81f.html`; the verification's copy of 07:25 UTC, `fix_pages/ced6286ae9050b4b.html`, hash matched; the quotation found word for word in both. Two NIH pages the item links were read for the notice's own sentence and do not hold it (`fix_pages/3f663f8e9980f015.html`, `fix_pages/2bdbcaa1e0e12b1d.html`). The notice's own page was not requested |
| Minor 1, 12.2 first bullet: three hosts, not one, serve no robots file | The bullet names `nda.nih.gov` (27), `www.reginfo.gov` (5) and `s3.amazonaws.com` (2) | The robots answer in every reader record under `_pages` (70 records before this step), counted by host |
| Minor 2, 12.2 second bullet: "by their issuer" inexact | reginfo.gov is named as the Office of Management and Budget's clearance site; one line says the step is of the same kind as question 3's, and question 3 names both | The address in the reader's record of `check_pages/d/36f211dabb3c7d8d.pdf`; section 3.5 |
| Minor 3, 12.1: "released March 28, 2025" unflagged | Flagged as resting on the fetch tool's rendering alone | The news item: "March 28" does not occur on it; its own date is "May 22, 2025" |
| Minor 4, Files: `check_pages` "`a/` to `e/`" | "`a/` to `d/`", with a note that `e/` is empty; `fix_pages/` and the verification's files added to the list | Directory listing of `_pages/check_pages/` |
| Minor 5, marks: "[corrected by the check]" undefined; "eleven" in section 10 unmarked | The header defines the unnumbered mark; section 10's sweep bullet carries "[corrected, G2-4; the pass had ten]" | Sections 0.2, 0.3, 3.1 and 10 of this record |
| Minor 6, header: the owner's sentence is in no committed file | The header says where it is from and that it is not in the repository | The session transcript: the owner's message of 2026-12-07T15:28:42Z, word for word |
