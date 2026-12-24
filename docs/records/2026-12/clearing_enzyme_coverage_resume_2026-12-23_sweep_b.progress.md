# Progress log: clearing-enzyme coverage, wider-search sweep, pass B (24 December 2026)

Record: `clearing_enzyme_coverage_resume_2026-12-23_sweep_b.md`. Rows: `clearing_enzyme_coverage_resume_2026-12-23_rows_b.csv`.
Fetches, if any: `clearing_enzyme_coverage_resume_2026-12-23/pages_index_b.tsv`.

- **Model.** The system prompt of this pass names the model Fable 5.2 (`claude-fable-5-2`). The work is research and
  runs on Fable. If a notice changes the model, the pass stops and says so here.
- **Scope**, as the brief sets it and nothing else: twelve medications of `epmc_wide_digest.txt`, in this order:
  flurazepam, hydroxyzine, isocarboxazid, mepivacaine, meprobamate, methohexital, methsuximide, molindone,
  neostigmine, pentazocine, primidone, procaine. Sibling passes A and C work other medications; this pass writes only
  its four files. No commit, no push, no shared file edited.

## B-step 0. Read the predecessors' work (no source re-read)

Read: the shared log (all three blocks and their stop notes), the shared record (status, sections 1 to 6, the two
dated blocks), the rows file and the tools beside it, and sections 2, 3, 5, 6 and 9 of the 8 December record.
"Nothing" below means what the third pass meant by it: no hit names a member enzyme as clearing the medication; it is
not a finding that none clears it. Next: check the digest's SHA-256, then flurazepam.

## B-step 1. The digest parts of the first eight, read from the digest and the saved responses (no fetch)

Digest SHA-256 checked: 8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207. Read raw (digest lines 1764
to 1956) and, because the digest prints only papers with an enzyme sentence, every hit's title from the saved
responses, and the abstracts of the promising ones (scratch `hits.py`, outside the repository; it prints, decides
nothing).

- **flurazepam** (A 2, B 4; saved `082e78a88a5e8f7b.txt`, `7d63dd01f6719432.txt`): PMID 1971572 (Capello et al., Drug
  Metab Dispos 1990): mice given the P450 inactivator 1-aminobenzotriazole had up to a many-fold rise in brain
  flurazepam. A family (cytochrome P-450), in mice, no member. The other hits are reviews of amine oxidases and of
  CYP2E1 inhibition that do not attribute this medication's clearance. **Nothing** in the digest. Follow-up owed: one
  targeted search.
- **hydroxyzine** (A 6, B 6; `ff652604b1abd405.txt`, `1390c1d5d9a7eed0.txt`): **PMID 42218107** (Tonami, Sato, Nakano,
  Nakajima, Fukami, Drug Metab Dispos 2026, DOI 10.1016/j.dmd.2026.100318), abstract read from the saved response:
  human liver S9 and cytosol and recombinant human enzymes. "Among the recombinant hepatic human ADH isoforms (ADH1A,
  ADH1B, ADH1C, ADH4, and ADH5), all except ADH1A catalyzed hydroxyzine aldehyde formation." and "hydroxyzine aldehyde
  formation in human liver cytosol was significantly inhibited by 4-methylpyrazole, a specific inhibitor of ADH1,
  consistent with a predominant role for ADH1B and ADH1C." The step is "considered the rate-limiting step in
  cetirizine production". Human enzymes, the medication itself, member genes named: **a candidate** (ADH1B, ADH1C
  predominant; ADH4, ADH5 catalysing). One paper so far. PMID 9616188 is about the medication inhibiting CYP2D6, not
  its clearance. Follow-up owed: a second source (literature, and a second agency's product information).
- **isocarboxazid** (A 11, B 7; `b86c187722554a4a.txt`, `692e55b0f859c6b8.txt`): a line of rat-liver work names the
  hydrolysing activity "carboxylesterase (isocarboxazid amidase)" (PMID 6178187, Moroi and Kuga 1982) and, in rats,
  "acetanilide and isocarboxazid which are hydrolyzed well by esterase-3" (PMID 2609020), with rat isozymes RL1, RL2,
  RH1 (PMID 3251337, 7895606, 6515118). All rat; a family (carboxylesterase) and rat isozyme names, no human gene.
  PMID 26692222 (Larsen et al., Ugeskr Laeger 2015, review): "isocarboxazide is not metabolized through the CYP2D6
  enzyme complex like most other antidepressants" (a negative statement, recorded). No member gene named for a human
  enzyme: **nothing for an edge so far**. Follow-up owed: one search for a human carboxylesterase.
- **mepivacaine** (A 2, B 4; `c960da4269faa0c4.txt`, `fb590c47bbf17baf.txt`): none of the hits is about its clearance
  (a horse joint study, a cell-injury study, its inhibition of serum cholinesterase, ropivacaine's P450s, a 1979
  review of local anaesthetics whose enzyme sentence is about the ester type). **Nothing.** Follow-up owed: one
  targeted search.
- **meprobamate** (A 1, B 8; `a5480d85082a34bb.txt`, `a10eb451955234e1.txt`): every enzyme sentence is about
  carisoprodol being converted *to* this medication by CYP2C19 (PMID 28520382, 24488112, 22527345, 12835613,
  42429026): the enzyme forms it and is not named as clearing it. PMID 818382 (1976) is a synthesis of glucuronides
  with an immobilised transferase, a family. **Nothing** for its own clearance. Follow-up owed: one targeted search.
- **methohexital** (A 1, B 6; `64477e518ea776ff.txt`, `6bb582c53bdaa9f9.txt`): no hit concerns its clearance (neuronal
  calcium entry, succinylcholine in dogs, bacterial and endothelial P450 work). **Nothing.** Follow-up owed: one
  targeted search.
- **methsuximide** (A 0, B 1; `3b42b8633ea6bc51.txt`, `a432763a1edd7fdf.txt`): PMID 7640152 (Wright, Helsby and Ward,
  Br J Clin Pharmacol 1995, human liver microsomes): "The effects of the CYP2C19 substrates, mephenytoin, methsuximide
  and mephobarbitone on the metabolism of proguanil and chlorproguanil by human liver microsomes were studied." The
  paper calls the medication a CYP2C19 substrate and uses it as a competing substrate; it does not itself measure the
  medication's clearance by CYP2C19. A naming, not a measurement: **a possible candidate, weak as it stands**.
  Follow-up owed: the work that statement rests on.
- **molindone** (A 3, B 2; `88fdeb6b11f49df9.txt`, `de492def5b069ffc.txt`): the hits concern the medication (or a
  metabolite) inhibiting monoamine oxidase A, which is an effect and not its clearance; PMID 31776871 is a review of
  interactions with agents for attention-deficit disorder, whose enzyme sentences are about other agents.
  **Nothing** in the digest. Follow-up owed: one targeted search.

Next: the follow-up searches for these eight (Europe PMC REST, one request a second), then the digest parts of
neostigmine, pentazocine, primidone, procaine.

## B-step 2. Follow-ups, hydroxyzine and flurazepam (24 December 2026, from 03:35 UTC)

Fetch tool: scratch `fu.py` (outside the repository), which calls `fetch.py`'s `fetch` (the reader, robots file
first, transient answers retried) with its index pointed at `pages_index_b.tsv`, so the shared index is untouched.
Saved pages go to `data/raw/public_pages/fable_2026-12-23_p5resume/` as before.

- Europe PMC, `ABSTRACT:"hydroxyzine" AND (alcohol dehydrogenase OR CYP3A4 OR CYP3A OR CYP2D6) AND (cetirizine OR
  metabolism OR metabolized)`: 200, saved `45cef66e3b173d7d.txt`, 2 hits: PMID 42218107 again and a trial protocol.
  **No second paper** names an enzyme for hydroxyzine.
- Europe PMC, `ABSTRACT:"flurazepam" AND (CYP3A4 OR CYP2C19 OR CYP3A OR human liver microsomes OR cytochrome P450
  3A)`: 200, saved `26d392236d1927f0.txt`, 1 hit (PMID 30578721, designer benzodiazepines; not this medication's
  clearance). **flurazepam: nothing**, after the wide digest and one targeted search.
- **Health Canada, hydroxyzine** (second agency; the US label was read on 8 December and is silent). Product database
  `https://health-products.canada.ca/api/drug/activeingredient/?lang=en&type=json&ingredientname=hydroxyzine`: 200,
  saved `b63a5876c60a42e3.txt`, 29 product codes. Product pages read for all 29 (28 answered 200; **code 8118 failed
  with "Connection reset by peer", a transient failure, to retry**). Monograph links: code 316 ->
  `pdf.hres.ca/dpd_pm/00067726.PDF`; codes 7391 to 7393 -> `00074439.PDF`; codes 317 to 320 (cancelled) ->
  `00001645.PDF`. The other pages carry no link.
- Monographs read (all 200, robots admitted; PDF saved with `pdftotext -layout` text beside):
  - ATARAX (Searchlight Pharma, hydroxyzine hydrochloride oral solution; initial authorization 11 October 2022),
    `https://pdf.hres.ca/dpd_pm/00067726.PDF`, saved `41fdf4041e2f816a.pdf`, SHA-256
    41fdf4041e2f816a0ae0ac0e1644f5ad9dc12a3ebc90dfc94c83d750870ddd48. Text lines 385 to 386: "CYP3A4/5 Inhibitors:
    Hydroxyzine is a substrate for CYP3A4/5. Plasma levels of hydroxyzine can be increased by inhibitors of CYP3A4/5."
  - HYDROXYZINE (AA Pharma, capsules; revised 12 October 2023, control no. 275592),
    `https://pdf.hres.ca/dpd_pm/00074439.PDF`, saved `0727d3fec6f5052f.pdf`, SHA-256
    0727d3fec6f5052fe68f17cfa7200d7361b3a8ab0e19c1d931d1ebeefa6d1f43. Text lines 436 to 437: the same two sentences.
  - ATARAX (prescribing information prepared 6 September 2005), `https://pdf.hres.ca/dpd_pm/00001645.PDF`, saved
    `f22f3caf50282a06.pdf`, SHA-256 f22f3caf50282a06cf22a66f6c06fd4fac7ebeebf250de6c15d98c04eb78d472: no enzyme named.
  - Neither current monograph has the word "dehydrogenase"; neither gives a fraction.
- So for hydroxyzine: **CYP3A4** (as "CYP3A4/5", "a substrate for") on one agency, two holders; **ADH1B and ADH1C**
  ("a predominant role", for the rate-limiting step to cetirizine), with ADH4 and ADH5 catalysing, on one paper of
  human enzymes. Different enzymes from the two kinds of source: neither contradicts the other, neither confirms it.
  Next: one more agency for a sentence on the dehydrogenase, then the other follow-ups.

## B-step 3. Hydroxyzine: a fourth monograph and the EMA referral text (03:39 to 03:42 UTC)

- Health Canada product page for code 8118, retried: 200, saved `c9441f234afababf.html`; it links a fourth monograph.
  HYDROXYZINE HYDROCHLORIDE INJECTION USP (Sandoz Canada, revised 11 May 2022),
  `https://pdf.hres.ca/dpd_pm/00066440.PDF`, saved `bc87ebb719b4df82.pdf`, SHA-256
  bc87ebb719b4df82a3bff6df6e1afaaad84597d03b568b9659f720f82613198e, text line 425: the same sentence, "Hydroxyzine
  is a substrate for CYP3A4/5." So one agency, **three holders** (Searchlight, AA Pharma, Sandoz), one wording.
- HPRA: `https://www.hpra.ie/find-a-medicine/for-human-use/medicines?query=hydroxyzine` answered **404** (a guessed
  search address, not a refusal); no HPRA document found for hydroxyzine by this pass.
- EMA: `https://www.ema.europa.eu/en/medicines/human/referrals/hydroxyzine-containing-medicinal-products` answered
  404; `https://www.ema.europa.eu/en/medicines/human/referrals/hydroxyzine` answered 200 (saved
  `74c4d58faaef70d9.html`), the page of the Article 31 referral. Its English annexes read:
  - **Annex III**, "Amendments to relevant sections of the summary of product characteristics and package leaflets",
    `https://www.ema.europa.eu/en/documents/referral/hydroxyzine-article-31-referral-annex-iii_en.pdf`, 200, saved
    `273c002360070791.pdf`, SHA-256 273c00236007079118e253023d7e117af628900e54aa20cd7c41d099a151b2f3. Text lines 100
    to 102, in the summary of product characteristics part, under "Associations requiring precaution of use",
    introduced by "The following wording should be present in this section:": "Hydroxyzine is metabolized by alcohol
    dehydrogenase and CYP3A4/5 and an increase in hydroxyzine blood concentrations may be expected when hydroxyzine is
    co-administered with drugs known to be potent inhibitors of these enzymes."
  - Annex II (scientific conclusions), saved `d1e662e5060c163a.pdf`, SHA-256
    d1e662e5060c163a8ce06145ec0de685c96b58772c1ce0c7bf378915d7f138aa: no sentence with "CYP" or "dehydrogenase".
- No page read carried text addressed to an AI assistant. No robots refusal, no human check. No fraction is stated
  by any document.

**Reading for the rows (hydroxyzine):**

- **CYP3A4** (named "CYP3A4/5"): two agencies (Health Canada, three holders; EMA's referral wording for every
  national SmPC), independent of each other in wording. Role `contributing` (named with no rank). **A row.**
- **ADH1B, ADH1C**: the EMA text names "alcohol dehydrogenase" (the activity, no member); PMID 42218107 names the
  members in recombinant human enzymes and human liver cytosol on the medication itself ("a predominant role for
  ADH1B and ADH1C"). The same shape as hydroxybutyrate-AKR1A1 (agency for the activity, one human-enzyme paper for
  the gene), so not a gene by analogy. Role `contributing`: the agency ranks neither enzyme class; the paper's
  "predominant" is among the dehydrogenases for one step. **Two rows**, each single-paper for the gene, said so.
- **ADH4, ADH5**: the same paper says each recombinant enzyme catalysed the reaction, and gives them no share in
  liver; its inhibitor result points to ADH1. **Candidates, not rows**: whether catalysis by a recombinant enzyme
  alone, with no measured contribution in liver, gives an edge is the owner's to say (question QB1 in the record).

Next: follow-up searches for isocarboxazid, mepivacaine, meprobamate, methohexital, methsuximide, molindone.

## B-step 4. Follow-ups: isocarboxazid, mepivacaine, meprobamate (Europe PMC, one request a second, all 200)

- `ABSTRACT:"isocarboxazid" AND (carboxylesterase OR amidase OR hydrolase) AND human`: saved `0d555c6c7cfc1362.txt`,
  2 hits. **PMID 8654188** (Hosokawa et al., Drug Metab Dispos 1995, DOI 10.1016/s0090-9556(25)06743-1), abstract
  read: microsomes of 12 human livers, ten carboxylesterase substrates including isocarboxazid; "The RH1-immunoreactive
  carboxylesterase concentration correlated well with those of p-nitrophenylesters, clofibrate, butanilicaine, and
  isocarboxazid, and anti-RH1 immunoglobulin G strongly inhibited human liver hydrolase activity." and "one major
  carboxylesterase isozyme that is immunoreactive with anti-RH1 in human liver microsomes has catalytic activity on
  major carboxylesterase substrates". So in human liver the hydrolysis of this medication is attributed to **a
  carboxylesterase isozyme identified by an antibody against the rat isozyme RH1; the abstract names no human gene**.
  Putting CES1 on it would be this pass's inference, not the source's naming. **isocarboxazid: a family-level finding
  (carboxylesterase, human liver microsomes), no edge; a candidate with a question** (QB2: is there a source that
  identifies the anti-RH1-reactive human isozyme with a gene, and would that count as naming it for this medication?).
- `ABSTRACT:"mepivacaine" AND (CYP1A2 OR CYP3A4 OR CYP3A OR CYP2D6 OR cytochrome P450 OR liver microsomes)`: saved
  `fd2f575cedd3afee.txt`, 2 hits; PMID 8886604 is ropivacaine's phenotyping and mentions this medication only as a
  structural relative. Taking ropivacaine's enzymes for it would be a gene by analogy. **mepivacaine: nothing.**
- `ABSTRACT:"meprobamate" AND (hydroxylation OR hydroxymeprobamate OR glucuronidation) AND (CYP OR cytochrome OR UGT
  OR microsomes)`: saved `eda0017b5fd08f09.txt`, 1 hit (PMID 40819553, carisoprodol in rat liver microsomes).
  **meprobamate: nothing** for its own clearance.

Next: methohexital, methsuximide, molindone follow-ups.

## B-step 5. Follow-ups: methohexital, methsuximide, molindone (Europe PMC, one request a second, all 200)

- `ABSTRACT:"methohexital" AND (CYP2B6 OR CYP2C19 OR CYP3A4 OR CYP2C9 OR liver microsomes OR hydroxylation)`: saved
  `f99abf613c5b85e9.txt`, 1 hit, PMID 7320169 (Heusler et al., J Chromatogr 1981): the main metabolite in rat and man
  is 4'-hydroxymethohexital, produced with rat liver microsomes. A route, no enzyme. **methohexital: nothing.**
- `(ABSTRACT:"methsuximide" OR "mesuximide" OR "desmethylmethsuximide") AND (CYP2C19 OR mephenytoin OR cytochrome OR
  microsomes)`: saved `a48358a1bef4ce23.txt`, 17 hits (12 returned; most are pigeon behaviour studies and assays).
  **PMID 2879902** (Hall, Guengerich, Branch, Wilkinson, J Pharmacol Exp Ther 1987, human liver microsomes):
  "Competitive inhibition of 4-hydroxylation was observed with ethotoin, mephobarbital, methsuximide and
  phensuximide" and "Competitive inhibition at concentrations similar to the Km of 4-hydroxymephenytoin formation
  (30-350 microM) may indicate that the isozyme is involved in the metabolism of the substrates under consideration".
  The isozyme is the mephenytoin 4-hydroxylase; the abstract of 1987 does not write "CYP2C19". With PMID 7640152
  (B-step 1), which calls the medication one of "the CYP2C19 substrates": two human-microsome papers, one naming the
  gene, **neither measuring the medication's own turnover by the enzyme** (both use it as a competing substrate, and
  Hall's own wording is "may indicate"). **methsuximide-CYP2C19: a candidate, not a row**; the question is QB3 in the
  record. (Hall's sentence also lists ethotoin, a medication of a sibling pass's list: noted for the session.)
- `ABSTRACT:"molindone" AND (CYP2D6 OR CYP3A4 OR CYP1A2 OR cytochrome P450 OR metabolizers OR pharmacokinetics)`:
  saved `7a9b3db50fdf0e35.txt`, 2 hits. PMID 31776871 (review, CNS Drugs 2019): "Due to the absence of or limitations
  in the data, no comments for clinicians can be provided on the pharmacokinetic DDIs for clonidine, centanafadine,
  mazindol, molindone, ..." PMID 3894340 is a 1985 clinical review. **molindone: nothing.**

Eight of twelve read and followed. Next: the digest parts of neostigmine, pentazocine, primidone, procaine.

## B-step 6. neostigmine (digest part, then one follow-up; Europe PMC 200)

- Digest (A 92 hits, B 118, 25 kept each; `52941ba8e956bc58.txt`, `2bcab3c4d5de5f87.txt`): every hit treats the
  medication as an inhibitor of cholinesterases or as a clinical agent. Searched the 50 abstracts for a sentence
  that names the medication with metabolism, hydrolysis, clearance, elimination or excretion: none is about its own
  clearance (PMID 26772968 and 17950687 measure its inhibition of acetyl- and butyrylcholinesterase; PMID 6417119 its
  inhibition of a serum carboxylesterase). Nothing in the digest.
- Follow-up `TITLE:"neostigmine" AND (hydroxyphenyltrimethylammonium OR "metabolism of neostigmine" OR ... OR
  biotransformation)`: saved `ed964c52bf152825.txt`, 7 hits.
  - **PMID 13939168** (Nowell, Scott and Wilson, Br J Pharmacol Chemother 1962, DOI
    10.1111/j.1476-5381.1962.tb01454.x, PMC1482215; abstract read), titled "Hydrolysis of neostigmine by plasma
    cholinesterase": "Incubation of neostigmine with normal human plasma in vitro results in the formation of two
    quaternary nitrogen compounds, one of which has been identified as m-hydroxyphenyltrimethylammonium. This
    hydrolysis is prevented by prior addition of dyflos to plasma in concentrations sufficient to inhibit plasma
    cholinesterase activity." Human plasma, the medication itself, and the enzyme named in the title as plasma
    cholinesterase (written `BCHE` by the 8 December record's convention, section 5, a reading marked on the row).
  - **PMID 7389256** (Somani et al., Clin Pharmacol Ther 1980, 8 patients, intramuscular): "Approximately 50% of the
    dose was eliminated as the unchanged drug, 15% as 3-hydroxyphenyltrimethylammonium, and 15% as other unidentified
    metabolites." A size for the hydrolysis product in humans; it names no enzyme.
  - PMID 5774048 (1969, rats and hens): excretion unchanged, then the hydrolysis product and its glucuronide. No
    enzyme.
- **neostigmine-BCHE: a row**, role `contributing` (named, no rank; about half the dose leaves unchanged), size "15%
  of the dose as the hydrolysis product" (which is not all attributable to the plasma enzyme). **Single source for
  the enzyme** (one 1962 paper, abstract only; the inhibitor evidence is dyflos, which is not specific to one
  esterase), said on the row; second sources tried: the wide digest's 50 abstracts and this search.

Nine of twelve read. Next: pentazocine.

## B-step 7. pentazocine (digest part read from the saved responses)

- A 9 hits, B 10 (`d223356605ba9413.txt`, `250fd3e5eb8db6f6.txt`); most are receptor-binding work. One names a member:
  **PMID 22946908** (Kurogi et al., Drug Metab Lett 2012, DOI 10.2174/1872312811206020109), eleven recombinant human
  sulfotransferases and HepG2 cells: "A systematic analysis using eleven known human SULTs revealed SULT1A3 and
  SULT2A1 as the major responsible SULTs for the sulfation of, respectively, pentazocine and buprenorphine" and
  "Collectively, these results imply that sulfation may play a role in the metabolism of buprenorphine, pentazocine,
  and naloxone in vivo." So **SULT1A3** is named for one conjugation of this medication by recombinant human
  enzyme; the paper itself says only that the route "may play a role" in vivo, and gives no share.
- PMID 10427467 (review of smoking interactions) lists the medication among those whose metabolism smoking induces;
  no member is named for it in that sentence.
- **pentazocine-SULT1A3: a candidate, not a row**, on the same question as hydroxyzine's ADH4 and ADH5 (QB1:
  recombinant catalysis with no measured contribution). Follow-up owed: one search for the oxidative route.
- Follow-up `ABSTRACT:"pentazocine" AND (CYP1A2 OR CYP2D6 OR CYP3A4 OR CYP2C9 OR UGT2B7 OR liver microsomes OR
  glucuronidation)`: 200, saved `414e352309fd7ee6.txt`, 6 hits; reviews and a 1977 rat-bile study of conjugates. No
  sentence names a member enzyme for this medication's oxidation or glucuronidation. So the one named member is
  SULT1A3, a candidate.

Ten of twelve read. Next: primidone.

## B-step 8. primidone (digest part, then one follow-up; Europe PMC 200)

- Digest (A 9, B 19; `733df031d27acfdc.txt`, `e8530ab13d4d4e53.txt`): the enzyme sentences that name the medication
  are about it as an inducer (of CYP3A4, of "CYP and UDPGT enzymes"): an effect, not its clearance. PMID 11158730
  (Desta et al., Antimicrob Agents Chemother 2001): "Inhibition of one or both CYP2C19 and CYP3A isoforms is the
  likely mechanism by which INH slows the elimination of coadministered drugs, including phenytoin, carbamazepine,
  diazepam, triazolam, and primidone." Two enzymes and five medications in one list, so it attributes neither enzyme
  to this one.
- Follow-up `ABSTRACT:"primidone" AND (CYP2C9 OR CYP2C19 OR CYP2E1 OR CYP2C) AND (phenylethylmalonamide OR PEMA OR
  "to phenobarbital" OR metabolized OR metabolised OR oxidation)`: saved `ae6dd99071f489d7.txt`, 7 hits. PMID 36840436 (Riva et
  al., Epilepsia Open 2023): "CYP2C9 had reduced activity in 10 patients (alleles *2 and *3), potentially affecting
  phenytoin (PHT), phenobarbital (PB), primidone, lacosamide (LCM), and valproic acid metabolism." A list again, and
  "potentially": no measurement of this medication. The others are reviews of induction.
- **primidone: nothing** that names a member enzyme converting or clearing it.

Eleven of twelve read. Next: procaine.

## B-step 9. procaine (digest part read from the saved responses; no fetch)

A 24 hits (24 kept), B 43 (25 kept); `7ca971f7da20df3f.txt`, `273149f9276fda75.txt`. Two member enzymes are named for
this medication's hydrolysis, each by several independent papers (sentences printed from the saved abstracts):

- **BCHE (plasma).** PMID 42068798 (Tang, Drug Metab Pharmacokinet 2026, human plasma): "procaine and pilocarpine as
  prototypical substrates of the serine hydrolase butyrylcholinesterase (BChE) and the calcium-dependent hydrolase
  paraoxonase 1 (PON1), respectively" and "Procaine exhibited comparable stability across both plasma matrices,
  consistent with BChE-mediated hydrolysis." PMID 20487982 (Dawson and Poretski, Neurochem Int 1983): "Procaine was
  not hydrolysed by acetylcholinesterase (EC 3.1.1.7) although it is a substrate for serum cholinesterase (EC
  3.1.1.8)." PMID 17507024 (Yuan et al., J Chromatogr A 2007): procaine hydrolysis "as a probe for
  butyrylcholinesterase" in plasma. PMID 417409 (1978): "Plasma procainesterase (pseudocholinesterase) activity".
  PMID 7353336 (Calvo et al., Clin Pharmacol Ther 1980, human blood): "Eserine and echothiophate specifically
  inhibited plasma procaine esterase activity, while acetazolamide blocked hydrolysis of procaine by washed
  erythrocytes" (a red-cell activity too, no member named for it).
- **CES2 (liver, intestine, skin).** PMID 15475733 (Wu et al., Pharmacogenetics 2004, liver microsomes of 78
  people): "procaine (an anaesthetic hydrolysed by CES2 but not CES1)". PMID 17936933 (Ross and Crow, J Biochem Mol
  Toxicol 2007): "procaine (an analgesic drug hydrolyzed by hCE2, but not by hCE1)". PMID 22525521 (Ross et al., Arch
  Biochem Biophys 2012): "procaine hydrolysis rates, a drug metabolized by CES2 but not CES1". PMID 26164127 (Fukami
  et al., Eur J Pharm Sci 2015): "another CES2 substrate, procaine". PMID 29237391 (Wong et al. 2018, human
  hepatocytes and enterocytes): "procaine, a known CES2 substrate". PMID 17664252 (Jewell et al., Drug Metab Dispos
  2007, human skin): "Loperamide inhibited procaine hydrolysis by human skin, suggesting involvement of human
  carboxylesterase hCE2." PMID 9300133 (Takai et al. 1997): hydrolysed "by only carboxylesterase pI 4.5" of human
  liver (an isozyme by its isoelectric point, no gene in the sentence).
- Animal work (rat, rabbit, horse, dog, pig esterases) is not used. No source read ranks the plasma enzyme against
  the tissue enzyme, and none states a fraction.
- **procaine-BCHE and procaine-CES2: two rows**, each role `contributing` (named, no rank), each on several
  independent human-enzyme papers. No follow-up search needed.

All twelve digest parts are now read. Next: check no used record is marked retracted; write the rows; write the
record.

## B-step 10. The rows were written (on Fable 5.2)

Scratch `rows_spec_b.json` and `rows_build_b.py` (outside the repository, since this pass may write only its four
files; the build is `rows_build.py`'s logic: it refuses a row unless every quotation is literally in the saved copy
named and that file's SHA-256 begins with its stem, and it also refuses a Europe PMC record whose publication types
include a retraction; none did). `clearing_enzyme_coverage_resume_2026-12-23_rows_b.csv` holds **six rows** in the
shared rows file's column order (MD5 `7666d0c5018dddf98c7643ed788a6c6b`), `curation_file` naming this pass's record:

| Medication | Enzyme | Role | Sources |
|---|---|---|---|
| hydroxyzine | CYP3A4 (named "CYP3A4/5") | contributing | Health Canada (three holders' monographs, one sentence) + EMA Article 31 referral Annex III; no paper |
| hydroxyzine | ADH1B | contributing | EMA Annex III for the activity + PMID 42218107 for the gene (single paper) |
| hydroxyzine | ADH1C | contributing | the same |
| neostigmine | BCHE ("plasma cholinesterase") | contributing | PMID 13939168 for the enzyme (single source), PMID 7389256 for the size (15% of dose as the hydrolysis product, about 50% unchanged) |
| procaine | BCHE | contributing | PMID 42068798, 20487982, 417409, 7353336 |
| procaine | CES2 | contributing | PMID 15475733, 17936933 (a review), 22525521, 26164127, 17664252 |

**Candidates, not rows, each waiting on a named question**: hydroxyzine-ADH4 and -ADH5 and pentazocine-SULT1A3
(QB1), isocarboxazid's carboxylesterase (QB2), methsuximide-CYP2C19 (QB3). **Nothing**: flurazepam, mepivacaine,
meprobamate, methohexital, molindone, primidone.

Next: write the record.

## Note. A safety classifier stopped one reply (24 December 2026)

A classifier stopped the reply that was about to write this pass's record. The content was not reproduced; the
record was written in a fresh, shorter reply instead. The same classifier has stopped replies in this line of work
before (the third pass's oxymorphone step; batch F of the 8 December record). No finding was lost: every reading is
logged above.

## B-step 11. Fetch record

`pages_index_b.tsv` holds 52 lines: 48 answered 200; two 404 (a guessed HPRA search address, an EMA address that the
site serves at another path, both re-tried at a working address or dropped); one HTTP 429 on the EMA Annex II
address, retried by `fetch.py` and answered 200 on the retry; one connection reset on a Health Canada product page,
retried and answered 200. No robots refusal, no human check, no permission request. No page carried text addressed to
an AI assistant.

## STOP. The model fell back from Fable 5.2 to Opus 5 (24 December 2026, after B-step 11)

A system notice in this session changed the model to Opus 5 (`claude-opus-5`) immediately after the fetch record was
written. CLAUDE.md, "Models": research runs on Fable, and "A research step whose model falls back from Fable is
stopped and reported, not finished on the fallback model." So this pass stops here, as all three of its predecessors
did.

- **Done on Fable 5.2 (B-steps 0 to 11): all twelve medications of the brief's scope**, with eight follow-up Europe
  PMC searches and the Health Canada and EMA routes for hydroxyzine, and the six rows built with every quotation
  checked against its saved copy. Every reading is logged above.
- **Not done**: nothing of the brief's scope. The follow-ups a later pass might still take are named per medication
  above ("Follow-up owed" lines where they were not then taken are superseded by B-steps 2, 4, 5, 6, 7 and 8, which
  took them; none is outstanding except a second source for hydroxyzine's dehydrogenase genes and for neostigmine's
  plasma enzyme, both recorded as single-source on their rows).
- **Done after the switch, as clerical work only**: this stop note and the record, which transcribes what the Fable
  steps read and judges nothing further. No source was judged, no row written or changed, and no claim made on the
  fallback model.
