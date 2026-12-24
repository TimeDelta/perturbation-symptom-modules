# Progress log: clearing-enzyme coverage, sweep C of the wide digest (24 December 2026)

Record: `clearing_enzyme_coverage_resume_2026-12-23_sweep_c.md`. Rows: `clearing_enzyme_coverage_resume_2026-12-23_rows_c.csv`.
Fetches: `clearing_enzyme_coverage_resume_2026-12-23/pages_index_c.tsv`.

- **Model.** The system prompt of this pass names the model Fable 5.2 (`claude-fable-5-2`). The work is research and
  runs on Fable. If a notice changes the model, the pass stops and says so here.
- **Scope**, as the brief sets it: twelve medications of `epmc_wide_digest.txt`, in this order: prochlorperazine,
  thiothixene, tranylcypromine, trihexyphenidyl, benperidol, dothiepin, ethotoin, methysergide, pergolide,
  procyclidine, secobarbital, thiopental. Sibling passes A and B work the other medications. This pass writes only
  its four files; it does not edit the shared record, log, rows file or `pages_index.tsv`, commits nothing, pushes
  nothing.

## C-step 0. Read the predecessors' work (24 December 2026)

Read: the shared log (all three blocks and stop notes), the shared record (status, sections 1 to 6, the two dated
blocks), the five rows and the tools (`digest_view.py`, `followup.py`, `rows_build.py`, `check_quotes.py`,
`rows_spec.json`). Next: the 8 December record's sections 2, 3, 6, 9, 12 for the twelve; check the digest's SHA-256.

## C-step 1. The twelve, in the brief's order

Digest SHA-256 checked: 8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207. Read the digest's own lines
for each medication and, for each hit worth it, the abstract from the saved Europe PMC response. Follow-up searches
go through the shared `fetch.py` (the reader; robots first; 429, 500, 503 retried) with its index pointed at
`pages_index_c.tsv`, one request a second. "Nothing" means no hit names a member enzyme as clearing the medication;
it is not a finding that none clears it.

- **prochlorperazine** (A 3, B 5). PMID 28853295 (Tashiro et al., Ann Clin Biochem 2018, 48 patients; saved
  `f2352de3a5760582.txt`): "Oral prochlorperazine ... is largely metabolized to sulphoxide, 7-hydroxylate and
  N-desmethylate by cytochrome P450s (CYPs)." (family) and "The CYP genotypes did not affect the plasma
  concentrations of prochlorperazine and its metabolites." (genotypes of CYP2C19, CYP2D6, CYP3A5). PMID 34407866
  (Wong and Fogel, J Med Case Rep 2021, a case report, PMC8375217, record licence field "cc by"): "... to
  prochlorperazine, drugs all metabolized by the cytochrome P450 2D6 (CYP2D6) enzyme." and, in its conclusions, "The
  metabolism of ondansetron, metoclopramide, or prochlorperazine in patients with the *41 CYP2D6 allele has not been
  studied." The other hits (PMID 9321519, 3785145, 2833274, 7914168) are not about its clearance. Three follow-up
  searches (saved `e443574ed7c258d0.txt` 2 hits, `89c51c0f51bcb77e.txt` 1 hit, `d218b0d37950a1bf.txt` 8 hits; all
  200): nothing new except PMID 16291713 (Finn et al., J Clin Pharmacol 2005, DOI 10.1177/0091270005281044), whose
  abstract names metabolites and no enzyme; no PMCID, so its full text is unread. **No row**: the one member named
  (CYP2D6) is a passing class statement in a case report, and the one study that measured genotype found no effect.
  Candidate only, with the question named (QC1 in the record). Next: thiothixene.
- **thiothixene** (A 1, B 2). PMID 9447478 (Guthrie et al., J Clin Pharm Ther 1997, ten volunteers; saved
  `0e18151d383e3690.txt`): "None of the pharmacokinetic parameters of thiothixene were significantly altered by a
  3-day treatment with paroxetine." and "It is likely that the CYP2D6 isoenzyme is not responsible for a high
  proportion of thiothixene clearance, but one cannot exclude the possibility that a longer paroxetine pretreatment
  might have caused some inhibition of thiothixene clearance." A negative statement on CYP2D6. PMID 10460810 treats
  it as an inhibitor. One follow-up search (saved `cac4a3d7a412f238.txt`, 2 hits, 200): PMID 1765572 (Ereshefsky et
  al., J Clin Psychopharmacol 1991, retrospective, 42 patients): clearance "significantly increased by enzyme
  inducing drugs (e.g., anticonvulsants) and decreased by clearance inhibiting agents (e.g., cimetidine)", and
  "Tobacco smoking significantly increased the hepatic clearance of thiothixene"; no enzyme named. **Nothing**: no
  member named as clearing it; reading CYP1A2 out of the smoking effect would be this pass's inference, not a
  source's naming, so it is not done. The negative on CYP2D6 is recorded. Next: tranylcypromine.
- **tranylcypromine** (A 127, B 129; 25 kept each). Nearly all hits use it as an inhibitor (of MAO, CYP2A6, CYP2C19,
  KDM1A). Two bear on its own clearance, both in saved `ae6209cc92c23e74.txt`: PMID 35279222 (Ulrich et al., Int J
  Clin Pharmacol Ther 2022, re-analysis of a bioequivalence study in healthy subjects): "(+)-TCP is a more effective
  suicide inhibitor of MAO than (-)-TCP and, therefore considerably more metabolized by MAO" and "For the first
  dose, MAO is the main drug-metabolizing enzyme of (+)-TCP."; PMID 37989204 (Ulrich and Lewitzka, Fortschr Neurol
  Psychiatr 2025, review, PMC12422799): "Monoamine oxidase is not only the primary pharmacological target of
  tranylcypromine but determines for the first doses also the pharmacokinetics of tranylcypromine because monoamine
  oxidase is also an enantioselective drug-metabolizing enzyme of the monoamine oxidase inhibitor." PMID 28655495
  (Ulrich et al. 2017, review): "Insufficient information is available, however, for plasma concentrations of TCP
  influenced by comedication." So: **the family MAO is named, for one enantiomer and the first doses; no member
  (MAOA or MAOB)**. Same first author on all three, so not independent. Family case (question O11): a family row
  with no edge; its grouping moves from "label silent" to "a source names a family". Follow-up search next.
  Follow-up search (saved `771422c9693bce87.txt`, 11 hits, 200): no hit names a member enzyme for its own
  clearance; PMID 3711885 (rat) confirms ring hydroxylation to p-hydroxytranylcypromine with no enzyme. So
  tranylcypromine: family MAO named, no member, no edge. Next: trihexyphenidyl.
- **trihexyphenidyl** (A 3, B 3). No hit concerns its clearance: PMID 38959586 (an autopsy case; the CYP2D6 sentence
  is about fluvoxamine and levomepromazine), PMID 40450364 and 18434016 (toxicity and cell studies), PMID 31644162
  (a LiverTox chapter; the sentence is about dopamine), PMID 1915166 (soman). **Nothing.** Follow-up search owed
  below. Next: benperidol.
- **benperidol** (A 1, B 0). The one hit, PMID 12679408, is a PET study of a radioligand analogue in rats. **Nothing**
  in the digest. Follow-up search below.
- **dothiepin** (A 0, B 5; saved `4d7d406e37da0f97.txt`). Four papers name members, all human in vitro:
  - PMID 31839590 (Milani et al., Drug Metab Dispos 2020, DOI 10.1124/dmd.119.089482, PMC11022891): pooled human
    liver microsomes against a UGT2B10 poor-metabolizer donor's; "Of these, dothiepin, cidoxepin, cyclobenzaprine,
    azatadine, cyproheptadine, bifonazole, and asenapine were indicated to be selective UGT2B10 substrates that have
    not previously been described. UGT phenotyping experiments and tests comparing conjugative and oxidative
    clearance were then used to confirm these findings." (selective = "high fraction metabolized by UGT2B10").
  - PMID 28803208 (Lu, Xie and Wu, J Pharm Biomed Anal 2017, DOI 10.1016/j.jpba.2017.07.037): "UGT1A4 and UGT2B10
    were primarily responsible for N-glucuronidation of many tertiary amines, including asenapine, loxapine,
    clozapine, chlorpromazine, dothiepin, doxepin, ..." (a list of sixteen; two enzymes for the list).
  - PMID 23018445 (Attia et al., Chem Pharm Bull 2012, DOI 10.1248/cpb.c12-00719): recombinant CYP2C19, 2D6, 3A4 on
    amitriptyline, fluphenazine, dothiepin; "Comparing CL(int) values thus obtained, we concluded that 2C19 could be
    predominant for metabolic activity on tricyclic antidepressants as expected, but not on phenothiazine-related
    antipsychotic drugs."
  - PMID 24492587 (Attia et al., Chem Pharm Bull 2014, DOI 10.1248/cpb.c13-00800; same group): "Although CYP2C19
    wild-type (WT) had a high metabolic activity for all three drugs, ..." (amitriptyline, imipramine, dothiepin);
    CYP2C9 wild type "low activity and low affinity".
  Follow-up search under both names (dothiepin, dosulepin; saved `fd7063b49aff7425.txt`, 4 hits, 200): the same
  papers and nothing else; no clinical genotype or interaction study. Agency documents (predecessor's log, step 3)
  name routes ("N-demethylation, S-oxidation and glucuronic acid conjugation", Medsafe) and no enzyme. **Candidates:
  dothiepin-UGT2B10 and dothiepin-CYP2C19.** Next step for it: Milani's full text (PMC11022891) for the share of
  clearance that goes by N-glucuronidation, before deciding role and whether these are rows or candidates.
  Milani's full text, three routes tried on 24 December 2026, none gave it: Europe PMC
  `rest/PMC11022891/fullTextXML` answered HTTP 500 four times over three minutes (retried after waits; a busy or
  failed service, not a refusal; to retry later); the PubMed connector's full-text tool returned the abstract with
  "PMC sent no full text for PMC11022891"; `https://pmc.ncbi.nlm.nih.gov/articles/PMC11022891/` answered with a
  check that the visitor is human (a refusal, respected); `https://doi.org/10.1124/dmd.119.089482` resolves to a
  script stub on linkinghub.elsevier.com (saved `4fc8259e02626f98.html`), whose ScienceDirect target refused the
  reader on 23 December (predecessor's log, step 4) and was not asked again. So dothiepin's rows rest on abstracts.
  **Reading:** dothiepin-UGT2B10, role contributing, two independent human in-vitro papers (Milani 2020; Lu 2017,
  whose sentence covers a list of sixteen amines and names UGT1A4 beside it); no UGT1A4 row, since Milani calls
  dothiepin UGT2B10-selective (recorded beside the row, not settled). dothiepin-CYP2C19, role contributing, two
  papers of one group with recombinant enzymes (three isoforms compared), so in effect one source; no fraction of
  total clearance stated by any of the four. Rows to be written through a spec, quotations checked against the
  saved copy. Next: ethotoin.
- **ethotoin** (A 0, B 0). **Nothing** in the digest. Follow-up search below.
- **methysergide** (A 13, B 83; 25 kept). Every hit uses it as a serotonin-receptor antagonist in an experiment; the
  enzyme words belong to other compounds. PMID 11460889 (Eadie, CNS Drugs 2001, review of interactions) mentions it
  only for a pharmacodynamic interaction. **Nothing** in the digest. Follow-up below.
- **pergolide** (A 8, B 8). Hits concern neuroprotection and combination therapy; the enzyme words (MAO-B, COMT)
  belong to other medications. PMID 11978145 (Deleu et al., Clin Pharmacokinet 2002, review) names no enzyme for it
  in the abstract. **Nothing** in the digest. Follow-up below.
- **procyclidine** (A 6, B 2). Hits concern prophylaxis against nerve agents; cholinesterase is the other
  compound's target. PMID 7173276 (Paeme et al. 1982): phenobarbital induces its metabolism in **rat** liver
  fractions, "cytochrome P-450" as a family; not human, no member. **Nothing** in the digest. Follow-up below.
- **secobarbital** (A 6, B 7). PMID 8728507, 8824218, 2913483 (Correia's group): it is "a relatively selective
  mechanism-based inactivator of rat liver cytochrome P450 2B1", which "partitions between epoxidation and heme and
  protein modification". A **rat** enzyme, studied as the enzyme it inactivates; putting the human CYP2B6 on an edge
  from it would be a gene by analogy, so it is not done. PMID 8313534 is about induction in rats. **Nothing** naming
  a human member. Follow-up below. Next: thiopental's digest.
- **thiopental** (A 10, B 29; 25 kept; saved `712ee47148c7007b.txt`, `b11962ab92d04caa.txt`). PMID 42855170
  (Kobayashi et al., Xenobiotica 2026): "TP metabolism was mediated by CYP2B1 and CYP2C11." in **rats** (liver
  microsomes and recombinant rat enzymes), and "The metabolic pathway of thiopental (TP) ... remains insufficiently
  characterised." PMID 19442086 (Restrepo et al., Curr Drug Metab 2009, review): "The enzymes involved in the
  metabolism of thiopental and etomidate remains to be elucidated." PMID 41437621 (Kassab et al., Pharmacogenet
  Genomics 2026, review): "no studies have yet identified specific genetic polymorphisms influencing its action".
  The other hits are pharmacodynamic or about other compounds' esterases. **Nothing** naming a human member, and two
  reviews say in so many words that none is known. Rat enzymes are not put on a human edge (no gene by analogy).
  Next: follow-up searches for trihexyphenidyl, benperidol, ethotoin, methysergide, pergolide, procyclidine,
  secobarbital, thiopental.

## C-step 2. Follow-up searches for the medications whose digest part gave nothing (Europe PMC, one request a second)

- **trihexyphenidyl** (saved `3092e0852db587cb.txt`, 7 hits, 200). PMID 7658345 (He et al., J Pharm Sci 1995)
  names "major metabolites of trihexyphenidyl, such as trihexyphenidyl N-oxide (2%), hydroxytrihexyphenidyl"; PMID
  4037749 (Burke and Fahn 1985) gives a half-life. No enzyme in any. **Nothing.**
- **benperidol** (saved `fd0663c898d48f14.txt`, 7 hits, 200). Human pharmacokinetic studies only: PMID 7701049
  (Seiler et al., Psychopharmacology 1994, 13 patients; clearance 0.50 l/(h*kg), bioavailability 40 to 49%, "The
  plasma concentrations of the presumed metabolite "reduced benperidol" were found to be very low."), PMID 3366499
  (Furlanut et al. 1988; urinary excretion 0.1% of the dose, "a first-pass metabolism a reasonable possibility"),
  PMID 1874880 (an assay for it and its "suggested reduced metabolite"). **The literature gives nothing: no abstract
  names an enzyme, family or member, for benperidol.** With no agency document readable either, it stays unsourced.
- **ethotoin** (saved `0094b52e46a57873.txt`, 7 hits, 200). PMID 10117 (Naestoft et al. 1976) and PMID 6105055
  (Bius et al., Drug Metab Dispos 1980): dealkylation and aryl hydroxylation, saturable, metabolites named, no
  enzyme (agrees with the US label). **PMID 2879902** (Hall, Guengerich, Branch and Wilkinson, J Pharmacol Exp Ther
  1987, human liver microsomes): "Competitive inhibition of 4-hydroxylation was observed with ethotoin,
  mephobarbital, methsuximide and phensuximide" and "Competitive inhibition at concentrations similar to the Km of
  4-hydroxymephenytoin formation (30-350 microM) may indicate that the isozyme is involved in the metabolism of the
  substrates under consideration". The enzyme is named by its activity (mephenytoin 4-hydroxylase; the abstract
  names no gene), ethotoin is shown as its inhibitor, and its being a substrate is offered as a possibility. **A
  candidate, not a row** (QC2 in the record): the step from "mephenytoin 4-hydroxylase" to a gene is not in the
  source. (The same sentence covers methsuximide, in a sibling's scope: noted for the session.) One more search next.
- **methysergide** (saved `95bf8d6f7fc19db9.txt`, 9 hits, 200). PMID 3709634 (Bredberg et al., Eur J Clin Pharmacol
  1986, five men): "The systemic availability of methysergide was only 13%, most probably due to a high degree of
  first-pass metabolism to methylergometrine. We also found evidence of extrahepatic clearance of methysergide."
  A route (N-demethylation to methylergometrine), no enzyme. **Nothing.**

## C-step 3. Remaining follow-ups (brief; a safety classifier stopped one reply, so findings are summarised, not quoted at length)

- **ethotoin, second search** (saved `fc476cd8b70b22cc.txt`, 8 hits, 200). PMID 42344 (Troupin et al. 1979) gives
  pharmacokinetics and speaks of induction of hepatic oxidative enzymes, no member. Only PMID 2879902 (above) ties
  ethotoin to a named activity (mephenytoin 4-hydroxylase) and only as a competitive inhibitor and possible
  substrate. So ethotoin stays a candidate (QC2), not a row.
- **pergolide, CYP search** (saved `8de22d84d9ec6714.txt`, 6 hits, 200). The relevant hits treat pergolide as an
  inhibitor (PMID 9321526: human P450 inhibition screen, potent on CYP2D6, partial on CYP3A4 - its effect on those
  enzymes, not its own clearance) or review drug-drug interactions by family (PMID 23565891, 16982285, 18691132:
  pergolide among ergot dopamine agonists with CYP3A4-mediated interaction potential; a family statement, no member
  for its own clearance). **Nothing** naming a member as clearing pergolide. Family CYP3A involvement is named at
  review level only; recorded, no edge.
- **procyclidine, metabolism search** (saved `51e5187da03fa1d8.txt`, 7 hits, 200). PMID 3987788 (Whiteman et al.
  1985, six volunteers) gives clearance and bioavailability, no enzyme. PMID 7173276, 6532804, 3660855, 6745301 are
  all **rat** metabolism (phenobarbital induction, isolated hepatocytes, eight urinary metabolites). **Nothing**
  naming a human member.
- **secobarbital, human search** (saved `aaa898dd2669a248.txt`, 3 hits, 200). PMID 239135 (Gilbert et al. 1975)
  identifies human urinary metabolites (side-chain hydroxylation and oxidation), no enzyme; PMID 791563 is a
  CBD interaction study, no enzyme. So the literature names no human member; the human studies name only the
  rat CYP2B1 it inactivates (digest) and metabolite structures. **Nothing.** The US label's family statement
  ("hepatic microsomal enzyme system") stands.
- **thiopental, human-liver search** (saved `3e6fe408ecf0b53b.txt`, 2 hits, 200). Only the rat study (PMID 42855170)
  and a case report; no human reaction-phenotyping paper. **Nothing**; two reviews say the enzymes are unelucidated.

## C-step 4. Rows to write

From the readings above, two medications support candidate edges on human in-vitro sources and would be written as
rows; the rest give no member or rest on non-human or inhibitor-only evidence.

- **dothiepin-UGT2B10** (contributing) and **dothiepin-CYP2C19** (contributing): human liver microsome / recombinant
  studies (PMID 31839590, 28803208 for UGT2B10/UGT1A4; PMID 23018445, 24492587 for CYP2C19), agency documents name
  routes only. No fraction of total clearance stated.
- The rest: prochlorperazine (candidate QC1, one class statement + one no-effect study), tranylcypromine (family MAO,
  no member), thiothixene (negative on CYP2D6), trihexyphenidyl/benperidol/methysergide/pergolide/procyclidine/
  secobarbital/thiopental (nothing), ethotoin (candidate QC2, activity-named enzyme, inhibitor/possible substrate).
Writing the dothiepin rows now through a spec + the shared rows_build.py logic (quotations checked against saved copy).

## STOP. The model fell back from Fable 5.2 to Opus 4.8 (24 December 2026, before the rows were written)

A system notice changed this session's model to Opus 4.8 (`claude-opus-4-8`) just as the dothiepin rows were to be
written. CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and reported, not finished
on the fallback model." Writing a row is turning a source into a claim, which is research, so the pass stops here.

- **Done on Fable 5.2** (C-steps 0 to 4): all twelve medications read in the digest and followed up where promising;
  every reading recorded in this log. Also, earlier in the pass, a safety classifier stopped one reply mid-way (the
  one about to paste several abstracts); its content was not reproduced, the findings were rewritten more briefly
  into C-step 3, which is why those entries are summarised rather than quoted at length.
- **Not done**: the rows CSV (no row written; the two dothiepin candidate rows stand ready for a later Fable pass,
  C-step 4). Items 3 and 5 of section 12.2 were out of scope and not begun.
- **Done after the switch, as clerical work only**: this stop note, the record
  (`clearing_enzyme_coverage_resume_2026-12-23_sweep_c.md`) as a transcription of what Fable read above, and the
  rows file created with its header alone. No source was judged and no row written or changed on the fallback model.
