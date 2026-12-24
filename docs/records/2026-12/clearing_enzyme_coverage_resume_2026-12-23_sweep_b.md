# Clearing-enzyme coverage, wider-search sweep, pass B: twelve medications (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
It is one of three sibling sweeps of `epmc_wide_digest.txt` begun on 24 December 2026, continuing the three passes of
`clearing_enzyme_coverage_resume_2026-12-23.md`, which stopped in turn when the model fell back from Fable. Its log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_b.progress.md`, written from the first step; its rows are
`clearing_enzyme_coverage_resume_2026-12-23_rows_b.csv` (six rows, MD5 `7666d0c5018dddf98c7643ed788a6c6b`), in the
column order of the shared rows file, for the session to merge; its fetches are
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_b.tsv` (52 lines). The shared record, log, rows file and page
index are untouched, as are all committed documents. Nothing is committed or pushed.

## Status: the twelve were finished on Fable; the model then fell back

B-steps 0 to 11 ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated and the log records. A system
notice then changed the session's model to **Opus 5** (`claude-opus-5`), after the last reading, the six rows and the
fetch record were written. Only the log's stop note and this record were written after the switch, and this record
transcribes what the Fable steps read without judging anything further. A safety classifier also stopped one reply
during the pass (log, the note before B-step 11); its content was not reproduced and no finding was lost.

**Scope, finished**: the twelve medications of the brief, in its order - flurazepam, hydroxyzine, isocarboxazid,
mepivacaine, meprobamate, methohexital, methsuximide, molindone, neostigmine, pentazocine, primidone, procaine. Each
medication's part of `epmc_wide_digest.txt` (SHA-256 `8bede9669...4387207`, checked) was read, and where the digest
prints only papers carrying an enzyme sentence, every hit's title was read from the saved Europe PMC responses and the
promising abstracts with it. Eight follow-up Europe PMC searches were made, one request a second, every one answered
200, and for hydroxyzine the Health Canada and EMA routes were taken as well.

## 1. What each of the twelve gave

"Nothing" means: no source read names a member enzyme as clearing the medication. It is **not** a finding that none
does; the sources tried are named for each.

| Medication | Result | What it rests on |
|---|---|---|
| flurazepam | nothing | digest (6 hits; a mouse study with a P450 inactivator, family only) + one targeted search (1 hit) |
| **hydroxyzine** | **three rows**: CYP3A4, ADH1B, ADH1C | four Health Canada monographs, EMA's Article 31 referral Annex III, PMID 42218107 |
| isocarboxazid | candidate, question QB2 | rat carboxylesterase line; PMID 8654188, human liver microsomes, attributes the hydrolysis to an anti-RH1-reactive isozyme and names no human gene |
| mepivacaine | nothing | digest (6 hits) + one targeted search (2 hits; ropivacaine's phenotyping, which would be analogy) |
| meprobamate | nothing | digest (9 hits, all on the enzyme that *forms* it from carisoprodol) + one targeted search (1 hit) |
| methohexital | nothing | digest (7 hits) + one targeted search (1 hit; a route, no enzyme) |
| methsuximide | candidate, question QB3 | PMID 7640152 and PMID 2879902, human liver microsomes, both using it as a competing substrate of the mephenytoin 4-hydroxylase |
| molindone | nothing | digest (5 hits, on its inhibition of monoamine oxidase A) + one targeted search (2 hits; a 2019 review says the data are absent) |
| **neostigmine** | **one row**: BCHE | PMID 13939168 (human plasma, the enzyme in its title), PMID 7389256 (the size); 50 digest abstracts gave nothing |
| pentazocine | candidate, question QB1 | PMID 22946908, recombinant human sulfotransferases: SULT1A3 for one conjugation; one targeted search found no oxidative phenotyping |
| primidone | nothing | digest (28 hits, all on it as an inducer) + one targeted search (7 hits; lists and "potentially") |
| **procaine** | **two rows**: BCHE, CES2 | nine independent human-enzyme papers, four for the plasma enzyme and five for the tissue enzyme |

## 2. The six rows, and what each says

Each row's `curation_note` carries every sentence it rests on with that document's address, saved copy and SHA-256,
composed by script from the pass's reading, which refuses a quotation that is not literally in the saved copy and a
record whose publication types include a retraction. The log's B-step 10 lists them; in short:

- **hydroxyzine-CYP3A4** (`contributing`, no fraction). Two agencies. Health Canada's monographs of ATARAX
  (Searchlight), HYDROXYZINE (AA Pharma) and the Sandoz injection all read "Hydroxyzine is a substrate for CYP3A4/5.",
  counted as one agency source in three holders' documents; EMA's referral Annex III, which amends every national
  summary of product characteristics, reads "Hydroxyzine is metabolized by alcohol dehydrogenase and CYP3A4/5 ...".
  The US label read on 8 December 2026 is silent. No paper names a P450 for it.
- **hydroxyzine-ADH1B** and **-ADH1C** (`contributing`). The agency names the activity and no member; PMID 42218107
  (Tonami et al., *Drug Metab Dispos* 2026) names the members in recombinant human enzymes and human liver cytosol on
  the medication itself ("a predominant role for ADH1B and ADH1C"), the same shape as the shared record's
  hydroxybutyrate-AKR1A1 row, so the gene is not chosen by analogy. **Single paper for the gene**, said on the rows.
- **neostigmine-BCHE** (`contributing`). PMID 13939168 (1962), human plasma in vitro, the enzyme in the title; its
  inhibitor is dyflos, which is not specific to one esterase, so the row is **single-source** and says so.
  PMID 7389256 gives about 50% of the dose unchanged and 15% as the hydrolysis product, naming no enzyme.
- **procaine-BCHE** and **procaine-CES2** (both `contributing`). Four and five independent human papers. **No source
  read ranks the two against each other or states a fraction**, which is recorded on both rows rather than settled.

`BCHE` for "plasma cholinesterase" and "pseudocholinesterase" is the convention of section 5 of the 8 December record;
each row marks that reading as the pass's.

## 3. Questions this pass raises (new; QB to keep them apart from the shared record's Q1 to Q3 and O1 to O12)

- **QB1. Does catalysis by a recombinant human enzyme, with no measured contribution in tissue, give an edge?**
  Three candidates turn on it: hydroxyzine-ADH4 and -ADH5 (PMID 42218107 reports both catalysing the reaction, while
  its liver-cytosol inhibitor result points to ADH1) and pentazocine-SULT1A3 (PMID 22946908 calls it "the major
  responsible SULT" among eleven recombinant enzymes, and says only that sulfation "may play a role ... in vivo").
  The pass wrote no row for any of the three. Under the physiology-first rule a measurement in the tissue would be
  preferred; the recombinant result is a measurement of the human enzyme on the medication itself.
- **QB2. isocarboxazid: may an isozyme identified by an antibody be written as a gene?** PMID 8654188 attributes the
  hydrolysis in 12 human livers to "one major carboxylesterase isozyme that is immunoreactive with anti-RH1", an
  antibody raised against a rat isozyme. Writing CES1 there would be the pass's inference, so the pass left it as a
  family-level finding. The question for the owner is whether a source identifying that isozyme with a human gene
  would count as naming it for this medication.
- **QB3. methsuximide: is "one of the CYP2C19 substrates" a naming?** Two human-microsome papers call it a substrate
  of the enzyme (PMID 7640152) or of the mephenytoin 4-hydroxylase (PMID 2879902) while using it as a *competing*
  substrate; neither measures its own turnover, and PMID 2879902 says the inhibition "may indicate that the isozyme is
  involved in the metabolism of the substrates under consideration". The pass wrote no row.

## 4. Noted for the session, outside this pass's twelve

PMID 2879902's sentence also lists **ethotoin** and mephobarbital as competitive inhibitors of the same human
4-hydroxylase. Ethotoin is one of the twelve medications of the shared record's section 1, where no document names an
enzyme for it. The same QB3 question would decide it; this pass read no further into it, ethotoin not being in its
scope.

## 5. Sources and how they were read

Every page was read with `experiments/read_public_page.py` through a scratch wrapper of
`clearing_enzyme_coverage_resume_2026-12-23/fetch.py` (robots file first; a human check reported as a refusal; 429,
500, 503 and timeouts retried on the same address after a wait, never a cache or a mirror), with its index pointed at
`pages_index_b.tsv` so the shared index stays as the earlier passes left it. Saved copies are in
`data/raw/public_pages/fable_2026-12-23_p5resume/`, named by the first 16 characters of the SHA-256, and stay out of
git as every third-party page does. Of 52 requests, 48 answered 200; one HTTP 429 (EMA) and one connection reset
(Health Canada) answered 200 on the retry; two were 404 at addresses this pass guessed (an HPRA search path, one EMA
path that the site serves elsewhere). **No robots refusal and no human check was met, and no permission request was
made or timed out.** No page carried text addressed to an AI assistant. No licence verdict is written here and no
bibliography entry is drafted: both run on Opus, by CLAUDE.md. No record used is marked a retracted publication; the
row builder checks the publication types of every Europe PMC record it writes from.

## 6. Model record

| Steps | Model | What it did |
|---|---|---|
| B-steps 0 to 11 (24 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | Read the predecessors' work; read all twelve digest parts and the saved responses behind them; made eight follow-up Europe PMC searches and the Health Canada and EMA routes for hydroxyzine; checked every quotation against its saved copy; built the six rows |
| After B-step 11 | Opus 5 (`claude-opus-5`), after a system notice changed the model | The log's stop note and this record, which transcribes what Fable read. No source judged, no row written or changed, no claim made |
