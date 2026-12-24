# Progress log: clearing-enzyme coverage resume, sweep L (droperidol only)

Started 24 December 2026 UTC. Model named by the system prompt: Fable 5.2 (claude-fable-5-2). Research may proceed.
Scope: droperidol, the one medication left unread after sweeps A to K. Files: this log, `_sweep_l.md`, `_rows_l.csv`,
`pages_index_l.tsv`. No shared or sibling file is edited; nothing is committed or pushed.

## Steps
1. Log opened. Next: read the main record's status blocks, sweep K's record and rows for the form, then droperidol's
   digest parts (digest lines 1672 and 1676; saved responses 4b8da5bf2b81a279.txt and c543ffcb8cc4c19d.txt).
2. Read the main record's closing blocks, sweep K's record, rows and index (form). Digest SHA-256 checked:
   `8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207`, matches. The 8 December record: US label read and
   silent ("label silent", `proposed_clears_rows.csv` line 123); first sweep gave "a case report".
3. Digest part A (`4b8da5bf2b81a279.txt`, 1 hit): PMID 9681092 (Michalets et al. 1998, Ann Pharmacother, a case
   report). Its P450 sentences concern fluoxetine inhibiting CYP2D6 and raising tricyclic concentrations
   (cyclobenzaprine); droperidol enters only as a QT-prolonging agent given before surgery. It names no enzyme that
   clears droperidol. Part B (`c543ffcb8cc4c19d.txt`, 2 hits): PMID 3306269 (a 1987 review of theophylline poisoning;
   droperidol is an antiemetic there, the P-450 sentence is about theophylline) and PMID 11217540 (Gury et al. 2000,
   a review of QT and antipsychotics; speaks of inhibitors of "the hepatic metabolism of the antipsychotic agent" in
   general, no enzyme named for droperidol). **Digest result: nothing names a clearing enzyme.**
   Next: targeted Europe PMC searches (metabolism, microsomes, CYP names) at one request a second.
4. Two targeted Europe PMC searches (one a second, both 200; driver `/tmp/sweep_l/q.py` wraps the shared `fetch.py`
   with its index pointed at `pages_index_l.tsv`). (a) title "droperidol" + metabolism words: 13 hits, saved
   `bcf81edada0c0717.txt`. One is on its metabolism: **PMID 24590313** (Fang et al. 2015, Eur J Drug Metab
   Pharmacokinet, DOI 10.1007/s13318-014-0185-x): an "NADPH-supplemented phase I incubation system" gave five
   metabolites (one hydrogenated, three oxidative, one N-dealkylated). The abstract names **no enzyme** and not the
   species of the incubation system; so it shows NADPH-dependent phase I metabolism and supports no gene row. The
   rest are anaesthesia, haemodynamics, brain monoamines. (b) abstract "droperidol" + CYP names / human liver
   microsomes / recombinant: 3 hits, saved `036d7d8ede0414a8.txt`: PMID 34825186 (haloperidol analogues against a
   mycobacterial acetyltransferase), PMID 9681092 (the case report again), PMID 10926350 (a cisapride interaction
   review; droperidol only in a list of QT-prolonging agents to avoid). None names a clearing enzyme.
   Next: one or two wider searches (pharmacogenetic, "metabolized by", poor metabolizers), then the agency route.
5. Two wider Europe PMC searches (both 200). (c) abstract "droperidol" + pharmacogenetic / poor metabolizers /
   polymorphism / cytochrome: 6 hits, saved `67806dc264e7735f.txt`; none on its clearance (a gene-expression screen, a
   case report, leukocyte function, and the three already seen). (d) abstract "droperidol" + "metabolized by" /
   "substrate of" / hepatic metabolism / biotransformation / N-dealkylation: 8 hits, saved `f251c61a2eb5b73e.txt`;
   none names an enzyme (PMID 7781635, 1995, speaks only of "fentanyl and droperidol metabolism in the liver").
   **Literature result after the digest and four searches: no abstract names an enzyme that clears droperidol.**
   Next: second agency (Health Canada monographs, decision 9.34's route), then others if it is silent.
6. Health Canada DPD ingredient lookup for droperidol (`health-products.canada.ca/api/drug/activeingredient/`): first
   request timed out (04:10:06Z, not a refusal), the repeat answered 200 with an HTML page titled "Maintenance"
   (saved `15b3cc8f8c5cf07b.html`), not the product list. **Transient, not a refusal and not a finding**; to be
   repeated later in this pass. Meanwhile: Medsafe (New Zealand) data sheet and other agencies.
7. **FINDING (agency, names two genes).** Medsafe New Zealand data sheet, Droleptan 2.5 mg in 1 mL Injection
   (`https://www.medsafe.govt.nz/profs/datasheet/d/Droleptaninj.pdf`, 200, saved `74e3ea485a75f90e.pdf`, text by
   `pdftotext -layout` beside it, SHA-256 `74e3ea485a75f90ed67dfeabae259f1c9679ad73c5222fe85a3b16498d2f367f`; date of
   revision of the text 28 August 2023). Section 4.4: "Substances inhibiting the activity of cytochrome P450
   iso-enzymes (CYP) CYP1A2, CYP3A4 or both could decrease the rate at which Droperidol is metabolised and prolong its
   pharmacological action." Section 4.5: "Concomitant use of Droleptan with CYP1A2 inhibitors and/or CYP3A4 inhibitors
   could decrease the rate of Droleptan metabolism and prolong its pharmacological action." Section 4.2: "Since
   Droleptan is metabolised extensively in the liver". Section 5.2: "Only 1% of the agent is excreted unchanged in
   urine". No fraction per enzyme and no rank between the two; wording is "could". Section 4.5 also says
   "Theoretically" that inducers "as well as smoking and alcohol consumption ... may enhance the metabolic breakdown
   of neuroleptic agents" - a class statement, no gene.
   Next: a second independent source (another holder's product information: UK/Ireland Xomolix, Australia), and
   Health Canada again.
8. **FINDING (second agency, second holder, names three genes).** UK eMC summary of product characteristics,
   Droperidol 2.5mg/ml Solution for Injection (Panpharma, PL 44124/0001, date of revision of the text 08/10/2024).
   Reached by `https://www.medicines.org.uk/emc/search?q=droperidol`, which redirected (302, 302) to
   `https://www.medicines.org.uk/emc/product/7310/smpc`; 200, saved `6d0f5cb5f8ce4f9a.html`, SHA-256
   `6d0f5cb5f8ce4f9a9565f9339882670f4655476f05b3708c0b2c5aa1df6ab6ee`. No human check was shown; the page text was
   served. Section 5.2: "Droperidol is extensively metabolised in the liver, and undergoes oxidation, dealkylation,
   demethylation and hydroxylation by cytochrome P450 isoenzymes 1A2 and 3A4, and to a lesser extent by 2C 19."
   Sections 4.4/4.5: "Substances inhibiting the activity of cytochrome P450 iso-enzymes (CYP) CYP1A2, CYP3A4 or both
   could decrease the rate at which droperidol is metabolised and prolong its pharmacological action."
   The 4.4/4.5 sentence is word for word Medsafe's (Droleptan, AFT Pharmaceuticals), so the two documents share a
   parent text: two agencies and two holders, but **not two independent pieces of evidence**. CYP2C19 is in the UK
   text only (a difference to record beside the rows, not a contradiction).
   HPRA search address answered 404 (the address was a guess, not a finding about HPRA).
   Health Canada DPD lookup repeated: 200 with the list this time (saved `b5f8fb7a2dc3a900.txt`): five product codes
   4827, 4828, 18611, 9436, 51884. Next: their product pages for a monograph; the canonical eMC address read directly.
9. The canonical eMC address `https://www.medicines.org.uk/emc/product/7310/smpc` read directly (robots file read
   first, 200, saved `82174a6169185edb.html`, SHA-256
   `82174a6169185edb561d0ad8ea0652e9a221dc2eab86a2618540fc82c00e6a8f`; the page is dynamic, so its hash differs from
   step 8's copy). Both quoted sentences are literally in its text (5.2 sentence once, the 4.4/4.5 sentence twice).
   5.2 also: "The metabolites are devoid of neuroleptic activity." and "Elimination occurs mainly through metabolism".
10. Health Canada product pages for the five codes (4827 after one connection reset on the robots request, repeated,
   200): INNOVAR, INAPSINE (Janssen), INNOVAR-VET, DROPERIDOL INJECTION (Novopharm), DROPERIDOL INJECTION USP (Sandoz
   Canada); all cancelled post market; one links a monograph. **Sandoz Canada product monograph**, date of revision
   July 19, 2010, control no. 135839 (`https://pdf.hres.ca/dpd_pm/00011054.PDF`, 200, saved `1b034005f80ec2b0.pdf`,
   SHA-256 `1b034005f80ec2b04185be98569eac815ae1c59e50fb5f9f907f7bae2f26f77a`): **silent on the enzyme** - no CYP, P450
   or isoenzyme word anywhere in its text; it says only that liver and kidneys are important in metabolism and
   excretion. So Health Canada neither supports nor contradicts the rows.
   Judgement: three rows. CYP1A2 and CYP3A4 `contributing` (two agencies, two holders, one shared sentence; no
   fraction, no rank between them); CYP2C19 `minor` (UK text only, "to a lesser extent"). No primary study found, so
   no row is literature-backed; said on each row. Next: write `_rows_l.csv` by script with literal-quote checks, then
   the record.
11. Rows written by `/tmp/sweep_l/rows.py` (refuses a quotation not literally in its saved copy; all passed):
   `_rows_l.csv`, three rows (CYP1A2 contributing, CYP3A4 contributing, CYP2C19 minor and single-source), MD5
   `de1df1f14ff7f456df886955143d4c03`, header equal to the shared file's. `pages_index_l.tsv` holds 18 lines (15 read
   200; one 404; two transient failures repeated and answered).
12. Record written: `_sweep_l.md`. **Pass finished on Fable 5.2; no fallback, no classifier stop, no refusal, no
   permission request.** Owed: a primary source; eMC's terms in `docs/data_sources.md` (Opus); the Opus quote
   recheck; HPRA/Australia unread. Nothing committed or pushed.
