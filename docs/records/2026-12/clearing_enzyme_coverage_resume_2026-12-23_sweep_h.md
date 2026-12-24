# Clearing-enzyme coverage, sweep H of the wide digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
Sweep H of the resumed pass of `clearing_enzyme_coverage_2026-12-08.md`: a sibling pass reading
`epmc_wide_digest.txt` (SHA-256 `8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207`, checked). Its scope
was two medications of the digest, in this order: scopolamine, benztropine. The working log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_h.progress.md`, written from the first step; the rows file is
`clearing_enzyme_coverage_resume_2026-12-23_rows_h.csv` (no rows); the pages index is
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_h.tsv`. Sweep H wrote only its own four files, edited no
shared or sibling file, committed nothing and pushed nothing.

## Status

Run on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated; no fallback notice was received up to the last
step. Both medications were read. Every request went through the pass's own wrapper around the shared `fetch.py` (robots file first, one
request a second, 429/500/503 retried after a wait, no cache or mirror), with the index pointed at
`pages_index_h.tsv`. Saved copies are in `data/raw/public_pages/fable_2026-12-23_p5resume/`. No text addressed to an
AI assistant was met, no robots refusal or human check was met, and no permission request was made or timed out.
No reply was stopped by a classifier. Abstracts only were read; no full text.

## 1. scopolamine: a candidate, not a row, waiting on owner question QH1

**Digest.** Parts A (`4a503ffe54da7bbd.txt`, 214 hits, 25 kept) and B (`c39efaa4cb36f0b6.txt`, 100 hits, 25 kept) hold
nothing on its clearance: every hit uses it as the amnesia-inducing agent of an animal model, and the enzyme words
(acetylcholinesterase, butyrylcholinesterase, MAO-A/B) are read-outs or the targets of the compound under test.

**Follow-up (Europe PMC).**

- Renner, Oertel and Kirch 2005, Ther Drug Monit, PMID 16175141, DOI 10.1097/01.ftd.0000168293.48226.57, a **review**
  (saved `a1a2cdfeb4831332.txt`, SHA-256 `a1a2cdfeb48313329a11c07b5693d5e8ad3fcc4f858541b0b9bc47c2ba15f93b`). Abstract:
  "Scopolamine has been shown to undergo an oxidative demethylation during incubation with CYP3A (cytochrome P-450
  subfamily)." and "To inhibit the CYP3A located in the intestinal mucosa, components of grapefruit juice are very
  suitable." It also says "the glucuronide conjugation of scopolamine could be the relevant pathway in healthy
  volunteers" (urinary recovery rising "from 3% to approximately 30% of the drug dose" after beta-glucuronidase and
  sulfatase) and, of the whole picture, "However, scopolamine metabolism in man has not been verified stringently."
- Ebert, Oertel and Kirch 2000, Int J Clin Pharmacol Ther, PMID 11097144, DOI 10.5414/cpp38523, randomized crossover
  in 14 healthy subjects (saved `2138c598d45f8919.txt`, SHA-256
  `2138c598d45f8919f0568e658eb602440188bbd4d306db82b6511e881d0eddbc`): "pretreatment with grapefruit juice led to a 30%
  increase in systemic bioavailability of scopolamine (p = 0.005)" and "elimination was not significantly affected".
  **Its abstract names no enzyme**; the CYP3A reading of it is the review's, by the same group.
- No primary paper for the CYP3A incubation was found (searches saved `5f9b02bbf8ad81f5.txt`, `50a1babed69d7ee6.txt`,
  `560867d41168bf99.txt`). Neither record carries a retraction notice.

**US label (openFDA).** Scopolamine transdermal system, Mylan (set id `163accb7-45e6-4d97-844d-72b606677008`,
effective 20250708) and Ingenus (set id `2a6f9aaf-a70a-481f-a82b-1dcaaadc185b`, effective 20260909), address
`https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22scopolamine%22+AND+openfda.route:%22TRANSDERMAL%22&limit=3`,
saved `4eed79de5075cb02.txt`, SHA-256 `4eed79de5075cb025fcbbbf167fb6aca11e57038bb5022ef6df85ffa8354789c`. Word for word:
"Scopolamine is metabolized and conjugated with less than 5% of the total dose appearing unchanged in the urine."
"The enzymes responsible for metabolizing scopolamine are unknown." The label's CYP sentences are on induction and
inhibition by the medication, not on its clearance.

**Second agency: none read.** Health Canada's product database lists scopolamine hydrobromide injections and
combination products whose pages (first 12 of 22) carry no monograph link, and under "hyoscine" only hyoscine
butylbromide, a different compound, which was not read. A guessed Medsafe address answered 200 with an HTML page titled "Page not found", which is
not the data sheet (saved `9a0d9658be160b18.html`); that is neither a refusal nor a finding of absence.

**Disagreement, recorded and not settled.** The label does not merely stay silent; it states the enzymes are unknown.
One review names the subfamily CYP3A. Sizes on record: +30% oral bioavailability under grapefruit juice (an
interaction size, not a fraction metabolised); under 5% (label) or 2.6% (review, oral) of the dose unchanged in urine.

**Why no row.** The enzyme is named by one source, a review, at subfamily level; no member gene and no UGT member is
named by any source read, so writing CYP3A4 would be the pass's reading and not a source's word.

**Owner question QH1.** Does a subfamily (CYP3A) named by one review, whose only clinical evidence is a grapefruit-juice
study by the same group with no enzyme in its abstract, against a US label saying the enzymes are unknown, give a
candidate edge; and if so, is it written CYP3A4 by the section 5 convention for "CYP3A4/5" of the 8 December record,
or left without a gene?

## 2. benztropine: nothing, no row, no candidate

**Digest.** Part A (`0ab8238a2430b9ca.txt`, 3 hits) and part B (`19223c51fd564306.txt`, 9 hits). The two papers with
member enzymes are on **analogues**, not on benztropine: Othman et al. 2007 (PMID 17003230; 4',4''-diCl BZT a substrate
of human CYP2D6 and 2C19) and Othman et al. 2008 (PMID 18425847; GA2-50, human CYP2D6, CYP2C19, CYP2E1). Putting those
genes on benztropine would be a gene by analogy, which CLAUDE.md forbids. Part B's enzyme sentences belong to other
medications.

**Follow-up (Europe PMC).** Two searches (saved `9a8580eff0823b0d.txt`, SHA-256
`9a8580eff0823b0d0540e3b8216f33a253f567912ba4b8312b779be4a4b6ca5f`, 16 hits; `dde7f031e1512e40.txt`, SHA-256
`dde7f031e1512e40e6de4461313eb3d6557277ff27242cd18ccb4ccd59ad914c`, 128 hits, first 12 read). The one paper on its own
metabolism is He, McKay and Midha 1995, Xenobiotica, PMID 8779226: metabolites in **rat** urine and bile (N-oxide,
N-desmethyl, 4'-hydroxy, glucuronides), no enzyme named, no human material. Nothing else joins the medication to an
enzyme. The US label was read on 8 December 2026 and is silent on the enzyme (that record's section 9).

**Second agency (Health Canada), also silent.** pdp-BENZTROPINE tablets, prescribing information (PENDOPHARM, revised
4 June 2020; `https://pdf.hres.ca/dpd_pm/00056705.PDF`, saved `9fffd7f26ca5d114.pdf`, SHA-256
`9fffd7f26ca5d114dbec89cca32fc2cf55d68760456cb3102b9bcc58c846eb9c`): "Benztropine is highly protein bounded (95%), has a
hepatic metabolism in animals, and is excreted primarily through the urine and bile unchanged." BENZTROPINE injection
(prepared 19 March 2024; `https://pdf.hres.ca/dpd_pm/00075055.PDF`, saved `0086910a95f81462.pdf`, SHA-256
`0086910a95f814628ee7f7d7aea5f19cedb37d8546e2d33d374a529e2fac3c6e`) has no metabolism sentence. Neither names an enzyme.

## 3. Still owed

- scopolamine: a second agency's document (Medsafe's data sheet by its real address, an EU national agency's SmPC,
  the ten Health Canada product pages not opened); the review's full text for
  the primary citation behind the CYP3A incubation; the owner's answer to QH1.
- benztropine: hits 13 to 128 of the second search were not read; a third agency, if the session wants more.
