# Progress logs behind the record `treatment_data_participant_level_access_2026-12-07.md`

## 1. The pass's log (Fable 5.2, 7 December 2026)

### Progress log: pass G2, participant-level data and what reaching it takes (7 December 2026)

Report: G2_participant_level_access.md (same directory). Saved pages: pages/ (same directory).
Model: Fable 5.2 (claude-fable-5-2). Worktree read: land-1204 at f79c98c4 (read-only).

#### Step 0 (start)
- Created scratch directory and this log. Next: read the prior records (test 3 section 8, test 2 record at 0d9e8533,
  rows 9.131 and 9.162) so nothing is repeated.

#### Step 1: prior records read (no network)
- docs/records/2026-12/item_level_trial_effects_2026-12-05.md section 8 (worktree f79c98c4): table of participant-level
  routes; left open: whether GSK/Lilly route through Vivli; YODA request page 404 at the address tried.
- docs/open_decisions.md row 9.131: STAR*D = NDA collection 2148 (4,266 subjects), obstacle = DUC attestation
  ("permanent employee", "does not include" graduate students), FWA, one year, banner "under review for potential
  modification".
- Next: NDA's own pages.

#### Step 2: NIMH Data Archive, own pages (read 7 December 2026 with experiments/read_public_page.py; robots: none served)
- https://nda.nih.gov/nda/access-data-info -> 200 but an empty JavaScript shell (text "NDA" only); saved
  pages/081b1e7ec7833c73.html. The new site is a single-page application; its text is not in the HTML.
- https://nda.nih.gov/ndapublicweb/Documents/NDA+Data+Access+Request+DUC+FINAL.pdf (address from a web search) -> read,
  saved pages/1478adf0964cc50f.pdf (sha256 1478adf0...), text in work/duc.txt. "Last updated: July 2026", OMB 0925-0667,
  expiration 07/31/2029, 12 pages. KEY QUOTES:
  - Section 8 attestation: "By checking this box, I attest that the Data Access Requester is a permanent employee of this
    sponsoring institution at a level equivalent to, but not limited to, that of an academic professor (e.g., assistant,
    associate, or non-tenure or tenure-track professor) or senior researcher. This does not include lab technicians or
    trainees, e.g., post-docs or graduate students. I also attest that all other recipients are associated with the
    sponsoring institution."
  - Section 7 Other Recipients: "List all individuals who will access, use, or analyze the data regardless of position
    title or data use role." "All Other Recipients should have the same Institutional Affiliation as the Lead Recipient."
    => a graduate student can be an Other Recipient under a faculty Lead Recipient.
  - Term 17: "for a period of one year and this DUC will automatically terminate at that time"; renewal or close-out.
  - Term 9: destroy all copies at close-out. Term 1: no redistribution except to recipients on a non-expired DUC for
    the same Permission Group.
  - Section 3 Research Data Use Statement: purpose; how accessed; "If data will be downloaded, describe how the data will
    be managed ... including the plan for data deletion." => download is allowed (not remote-only).
  - Section 4: NIST SP 800-171 attestation by PI and by the signing official.
  - Institutional sponsorship: "requires the signature of an Authorized Institutional Business Official and an active
    Federal Wide Assurance (FWA) number".
  - Term 11: an "NDA Study" must be created for each publication or public disclosure of results.
  - Burden: "15 min to 1.5 hours per response".
- https://nda.nih.gov/disclaimer.html -> 404 (search result address, stale).
- https://nda.nih.gov/landing_page.html -> read, pages/5604e6bdb798eb4c.html. BANNER PRESENT: "This repository is under
  review for potential modification in compliance with Administration directives." Also an Office Hours notice for
  "Wednesday, December 9th at 3:00PM ET".
- https://nda.nih.gov/edit_collection.html?id=2148 -> read, pages/4a881c20394163ae.html (STAR*D); same banner.
- Tutorial PDF Accessing+Shared+Data+Sept_2021-1.pdf saved pages/05372ad7d6e100bd.pdf (2021, history).
- Next: collection 2148 text (item-level structures), CATIE 2081, CO-MED, EMBARC; SOP 4a (review time).

#### Step 3: NDA collection pages (read 7 Dec 2026, read_public_page.py, saved pages/collections/, text in work/cNNNN.txt)
Each page carries the same banner. "Shared Data" tab lists data structures with subject counts:
- 2148 STAR*D: 4,266 subjects shared; "Limited to General Research Use."; Blinded: No. Structures incl. Hamilton Rating
  Scale for Depression (4041), Inventory of Depressive Symptomatology (3890), Quick Inventory of Depressive
  Symptomatology (4039), Level Exit Form (4041), Side Effects (3671), PRISE (3672), Clinic Visit (3680). DOI 10.15154/xx52-jp36.
- 2081 CATIE (a6a0993186d70f10.html): 1,460 subjects; General Research Use. Structures incl. "Structured Clinical Interview
  for the Positive and Negative Syndrome Scale" (1450), Calgary Depression Rating Scale (1451), CGI-S (1452), Treatment
  Variables (1460), Phase Discontinuation Variables (1460), Adverse Events (1451), Neurocognitive Battery (1434).
- 2158 CO-MED (7e16ba3f7c0bbd3f.html): 816 subjects shared; General Research Use. HRSD (665), IDS (665), QIDS (665),
  "Clinical Trials: Randomization" (665), FIBSER (633), SAFTEE (665).
- 2199 EMBARC (1415f786a107e4bd.html): 336 subjects. HRSD (332), QIDS (336), MASQ (334), SHAPS (335), CGI (287), plus EEG/MRI.
- 2147 STEP-BD (7dd082cca06eb7f5.html): 4,551 subjects; General Research Use. MADRS (3931), YMRS (3927), Clinical
  Monitoring Form (3732), Affective Disorders Evaluation (4107), Refractory Depression Randomized Care Pathway Exit Form (66).
- Also seen (titles only): 2145 TADS (439), 2146 CALM (3,501), 2150 TORDIA (429), 2152 RUPP Anxiety (128),
  2149/2151 RUPP autism trials. Paediatric; not pursued.
- "Permission Group:" field is empty in the static HTML (filled by script) for all; needs another route.
- Next: NDA data dictionary (are items stored one column per item?), SOP 4a for review times.

#### Step 4: NDA data dictionary (public JSON, read 7 Dec 2026; pages/dictionary/)
https://nda.nih.gov/api/datadictionary/v2/datastructure/{hrsd01,qids01,panss01,ymrs01,madrs01}
- hrsd01 "Hamilton Rating Scale for Depression", 264 elements: one column per item (hsoin "HRS Initial insomnia",
  hmdsd "HRS Depressed mood", hpanx "HRS Psychic anxiety", hsanx, hsuic, hintr, hslow, hagit, hsex ...), plus
  days_baseline, level ("Treatment level").
- qids01 85 elements: 16 item columns (vsoin ... vagit), totals.
- madrs01 50 elements: ten items (madrssad ... madrsaps), week, days_baseline.
- ymrs01 33 elements: eleven items (elevmood ... insight).
- panss01 392 elements (interview prompts plus ratings; item rating columns checked next).
=> ITEM-LEVEL DATA ARE HELD (structure definitions; whether every collection filled every column is only checkable
   after access). Structure definitions are public and need no account.
- panss01: rating columns pos_p1..pos_p7, neg_n1..neg_n7, gps_g1..gps_g16 present (30 items).

#### Step 5: NDA SOP 4a (review time) - first route failed
- https://nda.nih.gov/nda/standard-operating-procedures is an empty script shell (WebFetch returned only "NDA").
- The site's script bundle (pages/spa/4b032692e3a75f50.txt) shows the page text is loaded from a content service on
  another host (strapi.nimhda.org). A request to it was DENIED by the session's permission classifier ("Unauthorized
  Access"). Not retried, not worked around. So SOP 4a's current text is NOT READ. Second sources tried next: the
  April 2024 tutorial PDF, grants.nih.gov NIMH repository page, the Federal Register notice of 3 June 2026, omb.report.

#### Step 6: NDA second sources (read 7 Dec 2026)
- https://s3.amazonaws.com/nda.nih.gov/cms/prod/Accessing%2BShared%2BData%2BApr2024.pdf (search result; NDA's own
  tutorial, "Last Updated: APRIL 2024"), saved pages/nda2/e0c2ab1b564b82c5.pdf, text work/tut2024.txt. QUOTES:
  - "Qualified researchers can request access to shared data within the NIMH Data Archive (NDA) free of charge. Once
    approved, researchers can download, or access in place, their desired data"
  - prerequisites: "You must be affiliated with an NIH-recognized research institution, defined by registration in the
    NIH's eRA (Electronic Research Administration) Commons system."; "Your institution must also maintain an active
    Federalwide Assurance (FWA)"; "You must have a research-related need to access the data."
  - "The DUC must be signed by both the lead recipient and an authorized Signing Official from the lead recipient's
    institute. Signatures cannot be typed; they must be either digitally or physically signed."
  - "Signing Officials are defined by the assignment of the "SO" role in your institution's eRA Commons profile."
  - Review: "This process can take up to 10 business days, and additional clarification of your research plan may be
    requested." "Once approved, access is granted to all personnel listed on the DUC and is valid for one full year."
  - Renewal "will become an option 60 days prior to the DAR expiration date".
  - Adding a recipient later: updated DUC newly signed by lead recipient and SO, e-mailed to the Help Desk.
  - Research Data Use Statement covers: "Your research question or interest", "The general data you are interested
    in", "How the data will be accessed".
  NOTE: 2024 tutorial predates the July 2026 DUC; the 10 business days is the 2024 statement, not re-confirmed on the
  current SOP page (unread, step 5).
- https://s3.amazonaws.com/nda.nih.gov/cms/prod/nda_data_use_terms.pdf saved pages/nda2/e9d473a121af5d35.pdf.
- grants.nih.gov NIMH repository page saved pages/nda2/605871473725b5ef.html (general description only).
- federalregister.gov notice 2026-11045: redirected to unblock.federalregister.gov (a human check / robots) -> REFUSAL,
  respected, not read.
- Next: Vivli.

#### Step 7: Vivli, GSK, Lilly, CSDR (read 7 Dec 2026 with read_public_page.py; addresses from web searches; pages/vivli/)
- https://vivli.org/resources/faqs/ (f5d6051b3428d575.html; work/v_faq.txt). QUOTES:
  - "On average it takes a few months to access data in the Vivli platform, but the timeline will vary depending on the
    number of data contributors, the number of studies, and your availability to respond to comments."
  - "Requesting data is free and available to everyone. Data requestors who request data that are accessed through the
    secure research environment are charged a nominal cost for use of the secure research environment after a specified
    period of time"
  - "To request data, a researcher or team must first create an account on Vivli and submit a research proposal. You do
    not have to be a member to request data using Vivli."
  - "All users sign a Data Use Agreement ... the agreement is non-negotiable."
  - "Users either can access the data by downloading it or have access to a remote desktop workspace in a secure
    virtual research environment. On the member's page, a member will share if the data is available by download or
    within the research environment."
  - environment tools: "SAS, STATA, R, Python, Jupyter".
- https://vivli.org/about/data-request-review-process/ (b6e0078020cb23cc.html): three steps: "Vivli Administrator form
  check", "Data Contributor Review — Check feasibility of fulfilling request.", "Approving Entity, Scientific Panel, or
  Independent Review Panel — Reviews based upon the merits of the research proposal."
- Vivli Policies in Brief (redirects to .../2022/10/2022_10_28-Vivli-Policies-in-Brief.pdf; a8eb86e2c8e82395.pdf), V 1.0,
  10/28/2022: "Qualified Statistician—All research teams submitting a Vivli data request must include a qualified
  statistician. The statistician must have a degree in statistics, or similar field, or publications relevant to the
  proposed research where the individual conducted the statistical analysis."; DUA "non-negotiable"; re-review on
  change of PI, lead statistician, studies, SAP; add studies after approval "one time".
- How-To: Requesting Studies on Vivli, Version 3.4 (2024_06_12; ecef1015d32838e8.pdf; work/v_request.txt):
  - proposal: title and design, "Lay summary", "Project timeline, dissemination and publication plan", "Statistical
    Analysis Plan", "Information about funding".
  - "Vivli will send you the Data Use Agreement via DocuSign for your signature and, if needed, that of an institutional
    official at your organization."
  - "The Data Use Agreement allows for 1 year for accessing the data from the date it was executed by Vivli." "DUA
    extensions are given in 1-year intervals."
  - changes after approval: "This entire process could take an additional 2-5 months."
  - "You may request to export intermediate or final results from the Research Environment."
  - publication to Vivli "at least 30 days prior to journal submission".
  - team member at another institution "will need to have a DUA in place from their institution".
- https://vivli.org/ourmember/lilly/ (28ae29ea2f7485b6.html): "Data requestors should use the Vivli Data request form to
  request Lilly data package(s). ... data are provided in a secure research environment". Conditions: "Data will not be
  provided to requestors to construct an AI-ML model that will serve as the foundation for a commercial product."
  Statistician "with a degree in statistics or a related discipline should be part of the research team".
  Listing scope: studies in a US FDA approval submission "on or after 1999" etc. Raw + analysis-ready datasets.
- https://vivli.org/ourmember/gsk/ (8e4a6be23cea0978.html): "Further research must therefore study the medicine or
  disease that was researched in the original studies." "Research teams must be appropriately qualified and should
  include a biostatistician to perform analyses." AI clause: "Data will not be provided to the requesters to construct
  an AI-ML model that will serve as the foundation for a commercial product or where the codes, scripts, parameters,
  final model, resulting software are not made accessible to the wider community via an open-source platform like
  GitHub, regardless of publication." Raw dataset; analysis-ready "for studies that were completed in or after 2007".
- https://clinicalstudydatarequest.com/Study-Sponsors/Study-Sponsors-GSK.aspx (f40b58bbdcca292c.html): "GSK studies
  listed on CSDR platform span the period from December 2000 to December 2022. Starting in 2023, all new data requests
  are directed to the Vivli platform (www.vivli.org) for further assessment and data sharing."  => SETTLED for GSK, on
  CSDR's own page and GSK's own document.
- GSK document (address redirected to https://www.gsk-studyregister.com/gsk-patient-level-data-sharing-july2025.pdf;
  97ce45a4e0ce8310.pdf), dated July 2025: same sentence; "Access to GSK data is provided only for a period of 12
  months."; DSA "includes requirements to publish results of the analysis in a scientific journal or pre-print option
  and open-source release of any software or models."
- Next: CSDR news + Lilly's CSDR page (does Lilly still route there?), Vivli environment cost page, Vivli DUA text
  (who signs), then YODA, EngageZone.

#### Step 8: Lilly at CSDR, MSD EngageZone, Vivli environment (read 7 Dec 2026; pages/yoda_msd/)
- https://clinicalstudydatarequest.com/Study-Sponsors/Study-Sponsors-Lilly.aspx (06dbafeda41f613f.html): "Lilly is no
  longer accepting data sharing requests via this Clinical Study Data Request consortium. Please refer to Lilly Clinical
  Study Data Sharing for details on how to make a data access request via an alternative platform."  => SETTLED: Lilly
  is on Vivli (its Vivli member page, step 7), not CSDR. (The rest of that CSDR page shows Boehringer text: template.)
- https://engagezone.msd.com (269cb9b23ee176fd.html): "EngageZone was retired and replaced at the end of 2024. If you
  were an EngageZone user, please contact your MSD Representative for more information." Links remain to "View our
  procedure on access to Clinical Trial Data" and "Access the DataSharing Application".
- the procedure PDF at engagezone.msd.com/wp-content/uploads/sites/518/2024/11/ProcedureAccessClinicalTrialData.pdf
  -> 404 (search-result address, stale). Second source: MSD's Vivli member page, below.
- https://vivli.org/ourmember/merck-sharp-dohme-llc-rahway-nj-usa/ (c89dcfc2794bd78f.html): "external data requestors
  must submit a Data Sharing Request proposal via the External Data Sharing Application with their research proposal";
  "If the request is approved and a Data Sharing Agreement (DSA) signed, MSD will upload the anonymized data into the
  Vivli platform for use by researchers in the secure Vivli research environment."; "controls are in place to prevent
  the download of anonymized data"; proposal: "Background and rationale", "Objectives of the research", "Scientific
  Hypothesis", "Statistical analysis plan", "Publication plan", "Curricula Vitae of all researchers including the
  biostatistician"; "Only qualified researchers with appropriate competencies ..."; "The research team must include a
  trained biostatistician."; review by "an internal MSD review committee", ESRB if questions; "Funding requests are not
  supported". Contact address on the page is a role mailbox (not copied into requests).
- https://vivli.org/resources/vivli-secure-research-environment/ (b7c555b79b89f812.html): "Computer Charge (for 2025)":
  Standard "No charge, 365 days / $12/day after 365 days", 2 CPU, "Office 365, Jupyter Notebook, Python, STATA and R";
  Premium "No charge, 90 days / $25/day after 90 days" with SAS; GPU-enabled small "$50/day"; "Users may bring in their
  own data, tools, algorithms, and statistical software ... upon request"; "does not support Docker".
- Next: YODA pages (saved already), then report.

#### Step 9: YODA (read 7 Dec 2026; pages/yoda_msd/; addresses from a web search or linked from YODA's DUA page)
- https://yoda.yale.edu/request/ (aa9c43d0557384f6.html): requirements list: key personnel "Names, degrees, and SCOPUS
  IDs (if available)", funding source, "Conflict of Interest form for the PI and Key Personnel", "Data Use Agreement
  Training", "Research Proposal (PDF Template)", "redacted full CSRs or IPD", certification "will not be used in pursuit
  of litigation or for commercial interests".
- https://yoda.yale.edu/request/data-request-review-process/ (d15f4a519c613e5a.html): "The YODA Project estimates that a
  decision to grant or deny data access will be made within 30 days of receipt of the complete data request."; "The
  goal is to provide access to data within 30 days of the YODA Project's receipt of the researcher's signed Data Use
  Agreement."; "The YODA Project will publicly post all data requests and associated registration materials, including
  Research Proposals".
- Data Release Procedures, "Last Updated January 2025" (c14bc1a9ce4780a4.pdf; work/y_release.txt): "The Principal
  Investigator must be affiliated with an academic institution, research or healthcare organization, or government
  agency that will be required to certify by signing the Data Use Agreement that the organization assumes full
  responsibility for the research on behalf of the Principal Investigator ... and that Human Research Protection
  Trainings have been completed."; proposal = "project title, scientific abstract, brief project background and
  statement of project significance, specific aims, research methods, narrative summary, project timeline, dissemination
  plan, and bibliography"; "For requests approved to access participant-level data sets, all work on the data must take
  place within the secure platform. ... analytical tools, such as Stata, R, RStudio, Notepad, and OpenOffice. If
  needed, researchers are able to upload additional data sets". No rank requirement for the PI found in the document
  (searched: student, trainee, faculty).
- Janssen DUA, January 2024 (YODA-Project-Janssen-DUA-January-2024.pdf; work/y_jdua.txt): "Yale will provide access to
  the Data ... at no cost to Data User."; "Data User shall not export the Data to any data platform other than the
  secure data platform"; "A maximum of three researchers will be granted access to the data platform per approved
  research proposal."; "This Agreement will remain in effect for one (1) year from the Effective Date. At the discretion
  of Yale, this agreement may be eligible for renewal for additional one-year periods for on-going projects"; signature
  blocks "YALE UNIVERSITY" and "DATA USER'S INSTITUTION".
- Dashboard "Metrics as of July 1, 2026" (0396b1df6913d2b2.pdf): complete request submission to data access "Median:
  80", "IQR: 50.5-126", "Range: 9-714" days (n=531); submission to decision median 25; approval to fully executed DUA
  median 35 (IQR 16-72.5); executed DUA to access median 4.

#### Step 10: Vivli DUA and worksheet, other psychiatry sponsors (read 7 Dec 2026; pages/vivli2/)
- Vivli DUA v. 1.4 (April 2025) (vivli.org/Vivli-Data-Use-Agreement -> .../2025_03_27_Vivli-Data-Use-Agreement-v1.4_web-1.pdf;
  b4a3ecfeb3aafd22.pdf): "WHEREAS, Recipient is an institution that desires access"; term "three (3) years ... shall
  automatically renew for successive one (1) year periods" (this is the institution's master agreement; data access per
  request is 1 year per the How-To guide).
- DocuSign instructions 2023 (3b78d23047dfc3e6.pdf): "The Institution Official is the authorized signatory for the
  institution. Where Institution Official signature is required, the Vivli team will send the DUA to the institution
  official on the requestor's behalf".
- DRF Worksheet 4.1 (vivli.org/drf-worksheet -> .../2026/10/2026_10_31-DRF-Worksheet-4.1.docx; 67b320c00ce3af28.txt is the
  docx; text work/v_drf.txt): Lead Researcher qualifications: "Enter information about your highest/most relevant
  degree, e.g. PhD, Master's"; "(If the degree is in progress, enter the current year and make a note in the Education
  box above)"; "Please list only one organization (full name) under which you will carry out the research and which
  will sign the Data Use Agreement."; statistician without a statistics degree: state that they "acted as the
  statistician on peer-reviewed publications". No rank requirement for the lead researcher found.
- Member pages read: Lundbeck (trials for products approved "after January 1st, 2014"), Otsuka ("filed ... on or after
  January 1, 2014"; "analysis-ready data sets"), Pfizer, AbbVie (incl. "legacy Allergan products Phase II-IV ...
  completed after 2008"), Takeda, AstraZeneca ("reserves the right to decline requests for data where proposed research
  will involve Artificial Intelligence (AI) solutions deemed High or Very High risk level ...").
- Next: write the report.
- Report sections 1-2 written.
- Report sections 3-7 written.
- Report sections 8-11 written. Test 2 record (0d9e8533) summary and row 9.162 read for section 8.

#### Step 11: finished (7 Dec 2026)
Unresolved, carried in report section 10: SOP 4a unread (permission denial on the content service); permission group
of the five collections; Federal Register notice 2026-11045 (refusal); no study listings read; MSD procedure document
404; EMBARC arms.

## 2. The check's log (Fable 5.2, 7 December 2026)

### Progress log: verification of pass G2 (7 December 2026)

Report: G2_participant_level_access.verify.md. Model: Fable 5.2 (claude-fable-5-2).

#### Step 0
- Read G2 report and progress log in full. Next: check every quotation against the saved pages under pages/ and work/.

#### Step 1: quotations (no network)
- Re-extracted text of all 56 saved pages myself (verify_G2/scripts/extract.py -> verify_G2/txt/; pdftotext, bs4, docx unzip), not using G2's work/*.txt.
- verify_G2/scripts/quotes.py: 149 quoted fragments from the report checked after whitespace/quote-mark normalisation: 145 exact.
  4 misses: (a) "Requires IRB Approval: Yes / No" - form has "Yes No" tick boxes, slash added (trivial);
  (b) GSK CSDR sentence - exact, extraction spacing around the link only; (c) Lundbeck "January 1st" - exact, superscript spacing only;
  (d) "Raw dataset. This is the data collected for each patient in the clinical study" attributed to "Lilly, GSK pages" - NOT on GSK's Vivli page; to check.
- Next: sha256 of saved files, non-quoted numbers (collection counts, dictionary element counts, YODA metrics, term numbers).

#### Step 2: numbers and non-quoted claims against saved pages (no network)
- sha256 of every saved file matches its .json record (55 of 55).
- Collection pages: subjects shared 4,266 / 1,460 / 816 / 336 / 4,551 and 439 / 3,501 / 429 / 128 all confirmed; every structure count in the
  section 3.4 table confirmed (HRSD 4041, QIDS 4039, IDS 3890, Level Exit 4041, Side Effects 3671, PRISE 3672, Clinic Visit 3680; PANSS 1450,
  Calgary 1451, CGI-S 1452, Treatment Variables 1460, Phase Discontinuation 1460, Neurocog 1434, AE 1451; CO-MED 665/665/665/665/633/665;
  EMBARC 332/336/334/335/287; STEP-BD 3931/3927/3732/4107/66). "Permission Group:" empty on all, as G2 says. EMBARC page says
  "Blinded Clinical Trial: Yes" and has no data-use-limitation line (G2: "where shown" - fine).
- Dictionary JSON: 264 / 85 / 50 / 33 / 392 elements confirmed; 17 HRS item columns, 16 QIDS, 10 MADRS, 11 YMRS, 30 PANSS rating columns confirmed.
  NOTE: madrs01 and ymrs01 carry "stepbd certification code", "step pathway", "days since randomization" columns.
- DUC (my own pdftotext): 12 pages, 18 terms, sections 1-9, three signing-official attestations, term numbers cited (1, 3, 5, 9, 11, 15, 17) all correct.
  Not mentioned by G2: section 4 second tick box (deletion of previously accessed datasets); section 9 "Genomic Data User Code of Conduct";
  section 3 last sentence (statement "must demonstrate adherence to the consent-based data use limitations"); term 2 (use limited to the purpose in the statement).
- Tutorial April 2024: page numbers cited (2, 4, 9, 10) correct. p. 5 and p. 9: Other Recipients without accounts get them created
  ("If any of your collaborating personnel did not have NDA accounts, these will be created upon approval") -> G2 step 3 "each create an account" is not required of the owner.
- YODA metrics: 80 / 50.5-126 / 9-714 (n=531); 25; 35 (16-72.5); 4 confirmed. (35 is "Approval Decision to Fully Executed DUA", n=535.)
- GSK Vivli page wording is "This is the dataset collected for each patient"; Lilly's is "This is the data collected" -> G2's single quotation is Lilly's wording only.
- CSDR news newest dated item "March 16, 2020"; "(c) 2026" present. MSD ESRB / steering committee paraphrase matches.
- Test 3 record cross-checks: 17 of 24 constructs reached (so 7 not), 37 mirtazapine trials, nine comparators, 18 J&J trials, NCT00296517 bupropion SR GSK, Hieronymus 2016 data from Lundbeck/GSK/Pfizer: all as G2 says.
- Row 9.131 wording as G2 says.
- Next (network): banner now; second route for SOP 4a and the permission group; anything on students at Vivli/YODA; NIH rule on AI tools and controlled-access data.

#### Step 3: network rechecks (7 December 2026, 15:53-15:56 UTC; saved under verify_G2/pages/)
- Re-read with experiments/read_public_page.py (verify_G2/pages/a/): nda.nih.gov/landing_page.html -> banner still present, same sentence, same Office Hours notice;
  CSDR Lilly page -> same sentence; engagezone.msd.com -> same notice (same sha256 269cb9b2... as G2's copy); YODA review-process page -> "within 30 days" sentence present;
  vivli.org/resources/faqs/ -> identical bytes (sha256 f5d6051b...) to G2's copy.
- PERMISSION GROUP FOUND (G2 left it "not established"). NDA Study pages are static HTML and print the permission group of each collection they use:
  - https://nda.nih.gov/study.html?id=608 (address from a web search) and id=1307: 2148 STAR*D -> "NDA-GRU", "Data Use Limitations: Limited to General Research Use."
  - id=1000: 2081 CATIE -> "NDA-GRU". id=1307: 2158 CO-MED -> "NDA-GRU"; 2199 EMBARC -> "NIMH Data Archive"; (2153 REVAMP -> "NIMH Data Archive").
  - id=437: 2147 STEP-BD -> "NDA-GRU". id=1336: 2199 EMBARC -> "NIMH Data Archive".
  Saved verify_G2/pages/b/a32476d32610944f.html (608), verify_G2/pages/c/ (1000, 1307, 1336, 437). Study ids 1000/1307/1336/437 were taken from links on G2's saved collection pages.
  => STAR*D, CATIE, CO-MED, STEP-BD share one permission group (one request); EMBARC sits in another (a second request). Whether either needs institutional sponsorship / IRB approval is still on the login-only dashboard.
- omb.report (G2's unread second source): 403 on both addresses -> refusal, respected. Second route: the official clearance site reginfo.gov.
  - https://www.reginfo.gov/public/do/PRAViewICR?ref_nbr=202606-0925-001 (verify_G2/pages/b/4699dd49f8b1b20c.html): OMB 0925-0667, "Revision of a currently approved collection",
    "Date Received in OIRA: 06/03/2026", "Conclusion Action: Approved without change", "Conclusion Date: 07/06/2026", expiration 07/31/2029; 60-day notice "91 FR 10621 03/04/2026",
    30-day notice "91 FR 33185 06/03/2026"; public comments: No.
  - 30-day notice PDF (DownloadDocument?objectID=169475601; verify_G2/pages/d/36f211dabb3c7d8d.pdf): Federal Register Vol. 91, No. 106, 3 June 2026, pp. 33185-33186. This is the notice G2 could not read at federalregister.gov.
  - Supporting Statement A, dated April 29, 2026 (objectID=169475101; verify_G2/pages/d/d4b2697889d74ca7.txt is a docx; text verify_G2/pages/ssa.txt), A.15:
    "For the DUC, NDA has updated the wording of the user attestations, updated data use terms and conditions, and updated formatting and hyperlinks." ...
    "New checkboxes are included to signal the specific awarenesses of the lead recipient and the signing official to new policies and standards. Also, new instructions are included for reporting Data Use Violations."
    Nothing in it about the banner, a review of the repository, review times, or trainees.
- Web search (NIH and generative AI): NOT-OD-25-081 (grants.nih.gov, released 28 March 2025) found; to read next.
- Next: read NOT-OD-25-081; one search each on students at Vivli and YODA; then write the report.

#### Step 4: remaining checks (7 December 2026)
- NOT-OD-25-081 (grants.nih.gov; address from a web search): the shell reader met a visitor check (refusal, respected for that route); read with the fetch tool,
  which returns text through a summarising step: release date March 28, 2025; sentence on "public generative AI tools ... via prompts or other user interfaces"
  violating "the provision on Non-Transferability, and by extension, the DUC" (given in segments; not confirmed character by character). Notice does not name the NIMH archive.
- Searches on students at Vivli and YODA: no provider statement found either way. A search summary gives "an average of 5.4 months" for Vivli; page not found (timeline is an image on vivli.org/resources/requestdata/). Unverified.
- STEP-BD page lists "RAD Randomization", "PAD Randomization", "REFD Randomization" documents; G2 names only the refractory pathway form.
- FR notice PDF: "[FR Doc. 2026-11045 Filed 6-2-26; 8:45 am]" confirmed; 950 access requests a year at 90/60 hours.
- Rows 9.162 ("published trial analyses that report effects per symptom item"; "In parallel") and 9.131, test 3 verdict sentence, test 2 record (0d9e8533) bipolar/unipolar row: as G2 cites them.
- G2 internal inconsistency: "six collection pages" (section 2) vs "ten" (section 10); eleven saved.

#### Step 5: report written
- G2_participant_level_access.verify.md complete (sections 1-9). Finished.

## 3. This step (Fable 5.2, 8 December 2026)

- Read the pass's report, the check's report in full, and both logs for refusals, denials and permission events (record section 12.2).
- Searched twelve key quotations again in the saved files (pdftotext and grep): all found.
- Built the record by anchored replacement on the pass's text (21 edits, each asserted to match once); the full step log is `treatment_data_g3_check_recheck_2026-12-08.progress.md` and its continuation in scratch.
