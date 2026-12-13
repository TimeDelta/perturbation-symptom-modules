# Verification of pass G2 (participant-level data and what reaching it takes)

Written 7 December 2026 on Fable 5.2 (`claude-fable-5-2`). Scratch report, not a repository document. Checked:
`G2_participant_level_access.md` and its progress log, in this directory. Repository read-only at worktree `land-1204`
(HEAD `12b44b32` when read; the brief names `f79c98c4`). Progress log: `G2_participant_level_access.verify.progress.md`.
My own extractions, scripts and newly saved pages are under `verify_G2/` in this directory. Following CLAUDE.md, this
report says "compound", "medication" or "treatment".

## 1. Verdict

**G2's report is accurate in what it quotes and counts, and its main practical conclusion holds: the NIMH obstacle is
the role of lead recipient, not the owner's access, and the first step is a faculty lead recipient at the owner's own
institution.** Of 149 quoted fragments checked against the saved provider pages, 145 are word for word and the other
four differ by a slash, a superscript space, a link space and one word. Every subject count, element count and metric
re-derived from the saved pages matches.

Five things need correcting or adding before the report is relied on:

1. **The permission groups can be read without an account, and there are two, not one.** G2 lists the permission group
   as "not established". The archive's public Study pages print it: STAR\*D, CATIE, CO-MED and STEP-BD are in "NDA-GRU";
   EMBARC is in "NIMH Data Archive". So EMBARC needs a second request and a second signed certification (section 5.1).
2. **NIH has a stated position on generative AI tools and controlled-access data, which G2 did not find**, and which
   bears directly on how this project would work with the files (section 7.1). G2 raised the cloud-session question as
   one for the signing official; it is more settled than that.
3. **The opening claim is stronger than the evidence.** "None of the five routes is closed to a graduate student's
   project" is established for the archive (as an Other Recipient) only. For Vivli and YODA the finding is that no rank
   rule is stated on the pages read; for MSD it is unknown; Clinical Study Data Request's terms were not read
   (section 6).
4. **The Federal Register notice G2 could not read is readable through the government's own clearance site**
   (reginfo.gov), with the supporting statement that says what changed in the July 2026 certification (section 5.2).
5. **Several compound-to-route assignments in G2's section 8 rest on general knowledge and two look doubtful by the
   sponsors' own listing rules** (vortioxetine under Lundbeck's date rule; asenapine under MSD). G2 flags the class of
   problem but the table reads as fact (section 6).

Nothing found reverses a conclusion. The lead-time estimates are G2's own and are marked as such.

## 2. What was checked, and how

- **Quotations.** I re-extracted the text of all 56 saved files myself (`verify_G2/scripts/extract.py`: pdftotext for
  PDFs, an HTML parser for pages, unzipping for the one Word file) without using G2's `work/*.txt`, and searched for each
  of 149 quoted fragments after normalising white space and quotation marks (`verify_G2/scripts/quotes.py`).
- **Saved files.** The SHA-256 of each saved file matches the record beside it (55 of 55 records).
- **Numbers.** Collection subject counts, shared-structure counts, data dictionary element and item counts, YODA
  metrics, term and section numbers of the certification, and tutorial page numbers were recounted from the saved
  files.
- **Live pages.** Five provider pages were read again on 7 December 2026 (15:53 UTC) with
  `experiments/read_public_page.py`: the archive's landing page, Clinical Study Data Request's Lilly page, EngageZone,
  YODA's review-process page, Vivli's FAQ. All five carry the sentences G2 quotes; two are byte-identical to G2's copies.
- **Gaps G2 left.** I tried second routes for the permission group, the Federal Register notice and the review time.
- **Cross-references to the repository.** G2's statements about row 9.131, row 9.162, the test 3 record and the test 2
  record (commit `0d9e8533`) were checked against those texts.

## 3. Quotations

145 of 149 fragments are exact. The four that are not:

| G2's text | Source text | Weight |
|---|---|---|
| "Requires IRB Approval: Yes / No" (section 3.3) | "Requires IRB Approval: Yes No" (two tick boxes; no slash) | trivial |
| "Raw dataset. This is the data collected for each patient in the clinical study", attributed to "Lilly, GSK pages" (section 4.2) | Lilly's page has exactly this. GSK's Vivli page reads "Raw dataset . This is the dataset collected for each patient in the clinical study." | one word; the quotation is Lilly's only |
| GSK sentence on Clinical Study Data Request's page | exact; the page has spaces around the linked address | none |
| Lundbeck "after January 1st, 2014" | exact; the page sets "st" as a superscript | none |

Paraphrases checked and found faithful: term 15 of the certification ("to publicly summarize the Recipient's research
use of data along with the Recipient's name and organizational/institutional affiliation"); the three attestations of
the signing official; MSD's review chain (internal committee, External Scientific Review Board, steering committee);
Vivli's one-time addition of studies; Lilly's listing rule ("on or after 1999").

## 4. Numbers

All confirmed against the saved files:

- **Collections** (subjects shared): STAR\*D 4,266; CATIE 1,460; CO-MED 816; EMBARC 336; STEP-BD 4,551; TADS 439; CALM
  3,501; TORDIA 429; RUPP anxiety 128.
- **Shared structures:** every count in G2's section 3.4 table (for example Hamilton 4041, Quick Inventory 4039,
  Inventory of Depressive Symptomatology 3890 for STAR\*D; PANSS interview 1450 for CATIE; 665 for CO-MED's scales;
  332/336/334/335/287 for EMBARC; 3931/3927/3732/4107/66 for STEP-BD).
- **Data dictionary:** 264, 85, 50, 33 and 392 elements; 17 Hamilton item columns, 16 Quick Inventory items, 10
  Montgomery-Asberg items, 11 Young Mania items, 30 PANSS ratings.
- **Certification:** 12 pages, 18 terms, sections 1 to 9; the term numbers G2 cites (1, 3, 5, 9, 11, 15, 17) are right.
- **Tutorial (April 2024):** the pages G2 cites (2, 4, 9, 10) are right.
- **YODA metrics (as of 1 July 2026):** 80 days median, 50.5 to 126, range 9 to 714, n=531; 25; 35 (16 to 72.5); 4.
- **Test 3 record:** 17 of 24 constructs reached, so 7 not; 37 mirtazapine trials; nine comparators; 18 Johnson &
  Johnson trials. As G2 says.

One count is inconsistent inside G2's report: section 2 says "six collection pages", section 10 says "ten"; eleven
collection pages are saved (2148 and ten under `pages/collections/`).

## 5. Access conditions against the providers' own pages

Each condition in G2's sections 3 to 6 was traced to its page. They stand as written, with these additions.

### 5.1 Permission groups (G2: "not established")

The archive's Study pages are served as plain HTML and list, for each collection a study used, its permission group.
Read 7 December 2026 with `experiments/read_public_page.py`; saved under `verify_G2/pages/b/` and `verify_G2/pages/c/`.

| Collection | Permission group as printed | Read on |
|---|---|---|
| 2148 STAR\*D | "NDA-GRU", "Data Use Limitations: Limited to General Research Use." | `https://nda.nih.gov/study.html?id=608` (address from a web search); also `?id=1307` |
| 2081 CATIE | "NDA-GRU" | `https://nda.nih.gov/study.html?id=1000` |
| 2158 CO-MED | "NDA-GRU" | `https://nda.nih.gov/study.html?id=1307` |
| 2147 STEP-BD | "NDA-GRU" | `https://nda.nih.gov/study.html?id=437` |
| 2199 EMBARC | "NIMH Data Archive" | `https://nda.nih.gov/study.html?id=1307` and `?id=1336` |

The study ids other than 608 were taken from links on G2's saved collection pages. Consequences for G2's report:

- Section 1 item 7, section 10 (second bullet) and step 3 of section 9 should say that one request covers STAR\*D,
  CATIE, CO-MED and STEP-BD, and that EMBARC is a separate request with its own certification and signatures. The
  certification says "Access to shared record-level data in NDA is provisioned at the level of a Permission Group."
- Still not established, as G2 says: whether either group requires institutional sponsorship or review-board approval.
  Those two fields are filled per group on the dashboard, which needs an account.
- Caveat: a Study page was created when its study was shared; I take the group shown to be the current one because the
  same label appears on five pages, but the dashboard is the authority.

### 5.2 The Federal Register notice and what changed in July 2026 (G2: "not read")

G2 met a visitor check at federalregister.gov and named omb.report as an unread second source. omb.report answered 403
to the reader on 7 December 2026, which is a refusal and was respected. The government's clearance site holds the same
package and was readable:

- `https://www.reginfo.gov/public/do/PRAViewICR?ref_nbr=202606-0925-001` (saved
  `verify_G2/pages/b/4699dd49f8b1b20c.html`): control number 0925-0667; "Revision of a currently approved collection";
  "Date Received in OIRA: 06/03/2026"; "Approved without change"; "Conclusion Date: 07/06/2026"; expiration
  07/31/2029; 60-day notice "91 FR 10621 03/04/2026"; 30-day notice "91 FR 33185 06/03/2026"; public comments: No.
- The 30-day notice itself (saved `verify_G2/pages/d/36f211dabb3c7d8d.pdf`): Federal Register vol. 91, no. 106, 3 June
  2026, pages 33185 to 33186, "[FR Doc. 2026-11045 Filed 6-2-26; 8:45 am]". G2's document number is right. It states
  950 access requests a year at 90 minutes each.
- Supporting Statement A, dated April 29, 2026 (saved `verify_G2/pages/d/d4b2697889d74ca7.txt`, a Word file; text in
  `verify_G2/pages/ssa.txt`), section A.15:

  > "For the DUC, NDA has updated the wording of the user attestations, updated data use terms and conditions, and
  > updated formatting and hyperlinks."
  >
  > "New checkboxes are included to signal the specific awarenesses of the lead recipient and the signing official to
  > new policies and standards. Also, new instructions are included for reporting Data Use Violations."

  It says nothing about the banner, about a review of the repository, about review times, or about trainees. So the
  July 2026 form is a revision of attestations and terms, and the clearance record gives no sign of what the banner's
  "potential modification" would be.

### 5.3 Review time

The sentence "This process can take up to 10 business days" is also in the archive's September 2021 tutorial (G2's
saved `pages/05372ad7d6e100bd.pdf`), so it was the archive's statement from 2021 to 2024. It is still not confirmed on
the current procedure page, which I did not reach either: a web search found only a 2020 archived copy, and G2's denied
request to the content service was not repeated.

### 5.4 The banner

Present and unchanged at 15:53 UTC on 7 December 2026 on the landing page. One wording point: G2 says it is on "every
archive page read"; it is on every rendered page (the landing page and the collection and study pages). The script
shell at `/nda/access-data-info` and the dictionary service's JSON carry no text of that kind.

## 6. Corrections to G2's report

1. **Section 1 item 7, section 9 step 3, section 10:** permission groups, as section 5.1 above.
2. **Section 1 item 1:** "none of the five routes is closed to a graduate student's project" should read: the archive
   lets a student work on the data as an Other Recipient but not lead; Vivli's and YODA's pages state no rank rule (an
   absence on the pages read, which G2's body says correctly); MSD's position is unknown; Clinical Study Data Request's
   terms were not read. On the last three, the institution signs the agreement, and whether the owner's institution
   lets a student be the named investigator on a data use agreement is its own rule, which no provider page answers.
3. **Section 1 item 7 and section 10:** the Federal Register notice and the clearance package are readable at
   reginfo.gov (section 5.2 above).
4. **Section 2:** "six collection pages" should be eleven.
5. **Section 3.3:** "Requires IRB Approval: Yes / No" has no slash in the form.
6. **Section 4.2, item-level row:** the raw-dataset sentence as quoted is Lilly's; GSK's says "dataset".
7. **Section 9 step 3:** the owner need not create an account first. The tutorial (p. 5): the lead recipient "can
   create a new user to add if they do not yet have an NDA account"; (p. 9): "If any of your collaborating personnel
   did not have NDA accounts, these will be created upon approval." Creating one early does no harm.
8. **Section 8, STAR\*D row:** "item scores at each visit" is not supported by anything G2 read. The collection page
   gives counts of subjects per structure, not the assessment schedule. From general knowledge of the trial (not
   verified in this pass), the Hamilton scale was rated by telephone at entry to and exit from each level and the
   Quick Inventory at clinic visits; the collection does list an "IVR Form" (4041) and "Research Outcomes Assessors"
   (1857) beside "Clinic Visit" (3680). Which scale is available at which time point should be read from the
   collection's supporting documents before the patient test is designed around it.
9. **Section 8, company rows:** two assignments conflict with the sponsors' pages as G2 itself quotes them.
   Lundbeck lists trials "for products and indications approved in the United States and/or the European Union after
   January 1st, 2014"; vortioxetine's first approvals were, from general knowledge, in 2013, so by that rule it is an
   enquiry and not a listed study. MSD's page excepts products "co-developed with a partner or obtained from an external
   partner", and asenapine's rights have, from general knowledge, changed hands; G2's section 6 says only that the
   legacy trials are "the first thing to ask MSD", while section 8 lists both under MSD without the mark. Both rows
   should carry "unconfirmed" in the table itself.

## 7. What G2 missed

### 7.1 NIH's position on generative AI tools and controlled-access data

G2's section 3.3 leaves "whether a cloud coding session may hold the downloaded files" to the signing official. NIH
has addressed the nearer question. Notice NOT-OD-25-081, "Protecting Human Genomic Data when Developing Generative
Artificial Intelligence Tools and Applications", released March 28, 2025
(`https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-081.html`, address from a web search, read 7 December 2026
with the fetch tool; the shell reader met a visitor check on the same address and was not used further). The fetch
tool returns text through a summarising step and gave the sentence in segments, so the following is its rendering and
should be confirmed on the page by a reader with a browser before it is quoted in a record:

> "The GDS Policy and the Genomic Data User Code of Conduct state that sharing controlled-access data" [...] "with
> public generative AI tools (e.g., third party tools) via prompts or other user interfaces" [...] "is in violation of
> the provision on Non-Transferability, and by extension, the DUC."

How this reaches the archive, on the certification G2 saved: its term 1 is titled "Non-transferability of Agreement"
and has the recipient agree "not to distribute controlled-access data to any entity or individual not identified in the
request"; its section 9 has the lead recipient and signing official certify that they "will abide by the Data Use Terms
and Conditions defined in this DUC and the Genomic Data User Code of Conduct"; its section 4 speaks of "NIH
controlled-access data under the GDS Policy". The notice does not name the archive, and its title is about genomic
data; whether NIH applies it to the archive's clinical ratings is for the archive's Help Desk or the signing official
to say. The safe working assumption is the stricter one.

What follows for the project, as this verification's inference:

- Record-level files from the archive do not go into an assistant's session, a prompt, or a cloud coding environment
  that is not one of the institution's attested systems.
- That does not block the work. The structure definitions are public (G2 section 3.4), so the analysis code can be
  written and tested now against synthetic tables with the real column names (`hrsd01`, `qids01`, `panss01`,
  `madrs01`, `ymrs01`), then run by a listed recipient on the institution's system, with only aggregate results
  brought back. The existing harness for tests 2 and 3 is already built on synthetic inputs in the same way.
- The same shape applies inside Vivli's and YODA's environments, where no assistant is available: code is brought in
  (Vivli: "upon request"; YODA lists Stata and R, not Python) and aggregates are exported on request.

### 7.2 Smaller omissions

- **Certification, section 4:** a second tick box for the lead recipient, attesting that "all previously accessed NDA
  datasets with the exception of datasets from active DARs were deleted". Not a burden for a first request, but it is
  one of the things the faculty member signs.
- **Certification, section 3:** for controlled-access data the statement "must demonstrate adherence to the
  consent-based data use limitations described in the NDA Permissions Dashboard". For the four "NDA-GRU" collections the
  limitation shown is "Limited to General Research Use.", which a study of treatment differentiation fits.
- **Certification, term 1:** "If the Lead Recipient changes institutions, a new DAR can be submitted by the Lead
  Recipient's institution or a new Lead Recipient can submit a new DAR." A lead recipient who moves ends the access.
- **STEP-BD has more randomized pathways than the one G2 names.** Its page lists supporting documents "RAD
  Randomization", "PAD Randomization" and "REFD Randomization"; G2's table mentions only the refractory-depression exit
  form (66 subjects). The `madrs01` and `ymrs01` definitions carry "step pathway" and "days since randomization"
  columns. For the bipolar-depression distinction of the test 2 record this is the more relevant material.
- **EMBARC is marked "Blinded Clinical Trial: Yes"** on its page, and its description gives "three treatment
  conditions (n=225 each)" against 336 subjects shared. G2 says the published design differs and should be checked;
  the size gap is a second reason.
- **Vivli's time to access, in numbers.** G2 gives Vivli's "a few months". A web search summary attributes to a Vivli
  page "an average of 5.4 months" from submission to data access; I did not find the page (Vivli's request page shows
  the timeline as an image), so this is a search summary and not a reading. Clinical Study Data Request's news page,
  which G2 saved, reports the time from request form to access falling "from 200 days in 2018 to 139 days in 2019".
- **The brief's sweep for other archive collections** (adult anxiety and psychosis trials with item ratings across
  arms) was not made, as G2 says in its section 10. I did not make it either.
- **Clinical Study Data Request's own terms** (who may request, review, environment) were asked for in the brief and
  not read, on the ground that GSK and Lilly have left. Other sponsors of psychiatric trials still on that platform
  were not surveyed. This stays open.

## 8. Whether each conclusion follows

| G2's conclusion | Follows? |
|---|---|
| The archive bars a graduate student as lead recipient and admits one as an Other Recipient | Yes. Both sentences are in the July 2026 certification (sections 8 and 7), and the tutorial says access "is granted to all personnel listed on the DUC". The signing official also attests "that all other recipients are associated with the sponsoring institution", which a student of that institution satisfies. |
| The archive is free, allows download, lasts a year, and is the fastest route | Yes for free, download and one year. "Fastest" rests on a 2021 to 2024 statement of the review time and on G2's estimate of the institution's own steps; reasonable, not confirmed on the current procedure page. |
| GSK and Lilly now route through Vivli | Yes, on Clinical Study Data Request's own pages and GSK's July 2025 document. |
| EngageZone is retired; MSD requests go through MSD's application into Vivli's environment | Yes, on EngageZone's notice and MSD's Vivli member page. Whether the legacy mirtazapine trials remain obtainable is unknown, as G2 says. |
| Vivli and YODA state no rank requirement | Yes as a statement about the pages read. It is not a statement that a student-led request is accepted. |
| Item-level data are held | For the archive: yes by structure definition, with G2's own caveat that filled columns are seen only after access. For the companies: inferred from published analyses and the description of a raw dataset; no study listing was read, as G2 says. |
| Tests 2 and 3 as registered do not need participant-level data | Yes; row 9.162 words test 3 as "published trial analyses that report effects per symptom item" and places the patient test "In parallel". |
| The banner means a request made sooner is exposed to fewer changes | G2 marks this as an inference. The clearance record of July 2026 shows no pending change, which neither supports nor contradicts it. |
| "About three to eight weeks" for the archive route | An estimate, marked as one. With EMBARC it is two requests, which can run side by side. |

## 9. Not done by this verification

- The archive's current standard operating procedure 4a and the permissions dashboard were not read (script-rendered
  and login-only).
- NOT-OD-25-081 was read only through the fetch tool's rendering; its wording above is not confirmed character by
  character.
- No study listing on Vivli, YODA or MSD's application was read, so no compound is confirmed as requestable.
- The assessment schedule of STAR\*D and the sponsorship history of vortioxetine and asenapine are stated from general
  knowledge and marked so.
- No provider was contacted, no account was created, and nothing of the owner's went into a request.
