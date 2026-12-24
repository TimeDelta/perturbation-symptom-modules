# Clearing-enzyme coverage, sweep J of the wide digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
Sweep J of the resumed pass of `clearing_enzyme_coverage_2026-12-08.md`: a sibling pass reading
`epmc_wide_digest.txt` (item 6 (d) of that record's section 12.2). Its scope was two medications of the digest, in
this order: butorphanol, droperidol. The working log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_j.progress.md`, written from the first step; the rows file is
`clearing_enzyme_coverage_resume_2026-12-23_rows_j.csv` (the shared header and no rows); the pages index is
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_j.tsv`. Sweep J wrote only its own four files, edited no
shared or sibling file, committed nothing and pushed nothing.

## Status: one of two read, then the model fell back from Fable

J-steps 0 to 5 ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated. Immediately after the
butorphanol retraction check was logged, a system notice changed the model to **Opus 5** (`claude-opus-5`); CLAUDE.md,
"Models", stops a research step whose model falls back from Fable. So **droperidol was not read** and remains owed
(digest parts at lines 1672 and 1676, saved `4b8da5bf2b81a279.txt` and `c543ffcb8cc4c19d.txt`; the 8 December record
has its US label silent on the enzyme and its earlier narrow hit "a case report"). The butorphanol row was **not
written**, since judging it is research: what is below is what the sources say, not a row.

The digest's SHA-256 was checked and matches (`8bede966...7207`). Every Europe PMC request went through a wrapper
kept outside the repository around the shared `fetch.py` (robots file first, one request a second, 429/500/503
retried after a wait, no cache or mirror), with the index pointed at `pages_index_j.tsv` so that no shared file was
written. Five search requests were answered 200. One full-text request (Europe PMC `fullTextXML` for PMC4459640)
answered **HTTP 500 four times** and was retried on the same address only, never a cache or mirror; the same service
answers 500 for another pass's PMC11022891, so this looks like how it answers for an article outside its open-access
subset rather than a passing fault. No robots refusal, no human check, no permission request, and no page outside
Europe PMC was read. No text addressed to an AI assistant was met. No safety classifier stopped a reply.

## 1. butorphanol: one enzyme named, SULT2A1, in vitro; no P450 or UGT named anywhere

**The digest.** Part A (`db1448273daed664.txt`, 11 hits) holds nothing about its clearance: rat Leydig-cell steroid
enzymes it inhibits (PMID 38258745), lactate dehydrogenase as an assay readout (five papers), a mouse lethality
interaction with a monoamine oxidase inhibitor (PMID 1855717). Part B (`709e175099205a5f.txt`, 2 hits) holds the one
promising hit, Kurogi et al. 2014.

**Four follow-up searches** (Europe PMC REST, all 200): title plus P450/UGT/microsome terms (`6b1e3d2a9ca52d0f.txt`)
**0 hits**; abstract plus hydroxybutorphanol/norbutorphanol plus enzyme terms (`324c3bc6de471082.txt`) **0 hits**;
abstract plus CYP3A4/CYP2D6/CYP3A/UGT2B7/cytochrome P450/human liver microsomes (`96762c85fd2aa638.txt`) **0 hits**;
abstract plus SULT2A1/sulfotransferase/sulfation/glucuronide (`0f04748e58825b5a.txt`) 5 hits, of which only Kurogi
names an enzyme (PMID 8735680, Shyu et al. 1996, gives the urinary metabolites - hydroxybutorphanol, norbutorphanol
and their glucuronides - and names no enzyme; the other three are veterinary or analytical). **So no paper in Europe
PMC's abstracts names a P450 or a UGT for butorphanol**, and the hydroxylation and N-dealkylation that make its
principal metabolites have no enzyme named by any source this pass read. Its US label was read on 8 December 2026 and
is silent on the enzyme, and the earlier narrow sweep returned no hit.

**Kurogi et al. 2014** (PMID 24832963, PMC4459640, DOI 10.1016/j.ejps.2014.05.003, Eur J Pharm Sci; full text read
through the PubMed connector's full-text tool, a route CLAUDE.md permits, after Europe PMC answered 500). According to
PubMed, this paper ([DOI](https://doi.org/10.1016/j.ejps.2014.05.003)) reports, for butorphanol:

- "SULT2A1 is primarily responsible for the sulfation of butorphanol", and in the conclusion "the major responsible
  SULTs being ... SULT2A1 for butorphanol and levorphanol".
- Of eleven purified recombinant human SULTs at 50 uM substrate, only **SULT2A1** (0.76 +/- 0.02 nmol/min/mg) and,
  weakly, **SULT1E1** (0.03 +/- 0.01) sulfated butorphanol; SULT1A1, SULT1A2, SULT1A3, SULT1C4 and the other five gave
  "ND", below the ~0.01 nmol/min/mg detection limit (Table 2).
- Kinetics: Km 38.95 +/- 1.21 uM, Vmax 1.04 +/- 0.01 nmol/min/mg, Vmax/Km 0.027 (Table 3); the authors note
  butorphanol has the highest affinity among the eleven opioids tested for its relevant SULT.
- Human tissue: butorphanol-sulfating activity in **liver cytosol** (1.3 +/- 0.1 pmol/min/mg) and **not detected** in
  lung, kidney or small intestine (Table 1). HepG2 cells released the sulfated derivative from 1 uM up.
- **No fractional contribution in vivo is stated.** The paper says only that "sulfation may play a significant role in
  the metabolism of the tested opioid drugs in vivo", and compares SULT Km values with published UGT2B7 Km values for
  other opioids. Its introduction's statements about CYPs and UGTs are about opioids as a class and name no gene for
  butorphanol, so they are not used (CLAUDE.md: no gene by analogy).
- Peer reviewed, and neither the Europe PMC core record nor the connector shows a retraction or correction.

**What this leaves.** One source only, in vitro, for one conjugation route; the enzymes of the principal oxidative
routes are unknown. Second sources tried and failed: the four searches above, the digest's 13 hits, the US label
(silent). A second agency's document was not tried - the model fell back first; that is the obvious next step.

**Candidate, with the owner's question named.** Writing a SULT2A1 row for butorphanol would need two rulings the pass
cannot make for the owner:
- **QJ1.** Does a **conjugation enzyme named only in vitro, with no stated share of in vivo clearance**, give a
  candidate clearing edge, when the medication's principal metabolites come from oxidative routes whose enzyme no
  source names? The hydroxyzine-ADH1B row of sweep B set a precedent for a single paper naming a member on the
  medication itself, but there an agency named the activity; here no agency names sulfation for butorphanol at all.
- **QJ2.** If it does, is the role **sole** (SULT2A1 is the only SULT above the detection limit, bar SULT1E1's 0.03,
  and the liver is the only tissue with activity) or **contributing** (sulfation is one route among several, and the
  paper ranks it against nothing)? The pass's own reading is "contributing", but it does not write the row.

## 2. droperidol: not begun

The model fell back from Fable before its step. Nothing was read for it, nothing is claimed, and it stays owed with
its digest parts unread.

## 3. What is owed

- **droperidol**: the whole step (digest parts `4b8da5bf2b81a279.txt` and `c543ffcb8cc4c19d.txt`, lines 1672 and 1676,
  then follow-up searches and a second agency if a hit names an enzyme).
- **butorphanol**: a second agency's product information (Health Canada by the route of decision 9.34, or the EMA or
  UK eMC), and the owner's answers to QJ1 and QJ2 before any row is written.
