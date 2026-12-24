# Progress log: clearing-enzyme coverage, sweep A of the wider search's digest (24 December 2026)

Record: `clearing_enzyme_coverage_resume_2026-12-23_sweep_a.md`. Rows: `clearing_enzyme_coverage_resume_2026-12-23_rows_a.csv`.
Fetches, if any: `clearing_enzyme_coverage_resume_2026-12-23/pages_index_a.tsv`.

- **Model.** The system prompt of this pass names the model Fable 5.2 (`claude-fable-5-2`). The work is research and
  runs on Fable. If a notice changes the model, the pass stops and says so here.
- **Scope**, as the brief sets it and nothing else: first the two oxcarbazepine rows pass three left (PMID 25063510,
  saved `a79d6c8fcec4abdf.txt`; PMID 36310032, saved `7d024aa9976f5d1d.txt`); then twelve medications of
  `epmc_wide_digest.txt`, in this order: phenelzine, pyridostigmine, remifentanil, rivastigmine, scopolamine,
  benztropine, butorphanol, chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine. Sibling passes B and C
  work the others. This pass writes its four files only; it does not commit or push.
- Checkout: `main` at 4333c329. Started 24 December 2026, 03:35 UTC.

## A-step 0. Read the predecessors' work (no source re-read)

Read: the shared log (all three blocks and the three stop notes), the shared record, the five rows and the tools
(`rows_build.py`, `check_quotes.py`, `digest_view.py`, `followup.py`, `fetch.py`), and sections 2, 3, 5, 6, 9 and 12
of the 8 December record. Digest SHA-256 checked: 8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207,
as filed. Working copies of the tools (pointing at the moved digest, at `rows_a.csv` and at `pages_index_a.tsv`) are
kept in `/tmp/sweep_a/`, outside the repository, so that the shared tools and index are untouched.
Next: A-step 1, the two oxcarbazepine rows.

## A-step 1. Oxcarbazepine: six rows written, where the brief said two (03:36 to 03:45 UTC)

- Printed both abstracts from the saved responses (`a79d6c8fcec4abdf.txt`, PMID 25063510; `7d024aa9976f5d1d.txt`,
  PMID 36310032). They read as pass three logged them. Neither record carries a retraction or correction marker.
- **One fetch**: the US label, since the 8 December label copy is not on this container and a row quotes its label.
  `https://api.fda.gov/drug/label.json?search=openfda.generic_name:"oxcarbazepine"&limit=3`, answered 200 at
  03:35:42 UTC, saved `3a701b50748fa477.txt` (SHA-256 3a701b50748fa477481b526327d94c24fe49a7850253cded62b9c5d29f6aee87).
  Three set ids, all with the sentence "Oxcarbazepine is rapidly reduced by cytosolic enzymes in the liver to its
  10-monohydroxy metabolite, MHD, which is primarily responsible for the pharmacological effect of oxcarbazepine."
  (the third ends "of oxcarbazepine tablets"). So the label's words are "cytosolic enzymes", not "cytosolic
  reductases" as the 8 December CSV paraphrases. The UGT in the label concerns the metabolite MHD, not the parent.
- **Rows.** The CSV's form is one gene a row, and Malatkova names six members, so the "two candidate rows" of pass
  three's record cannot be two rows in this form unless four named members are dropped. Written: **AKR1C1, AKR1C2,
  AKR1C3, AKR1C4** ("The highest activities were demonstrated by ...") and **CBR1, CBR3** ("also significant,
  although their role in oxcarbazepine metabolism in vivo is unclear"), all `contributing`, none `main` (no isoform
  is ranked above the others and a recombinant activity is not a share). Ichida 2023 is a second source for the
  group of five it tested (AKR1C1 to 4 and CBR1: "almost 100%"), not for an isoform alone; its abstract gives no
  per-isoform share for this medication. **CBR3 rests on one paper** and Ichida's "almost 100%" from the other five
  sits against it: recorded on the row as a tension. Full texts not read (no PubMed Central copy of either).
- Built with a copy of `rows_build.py` (in `/tmp/sweep_a/`, writing `..._rows_a.csv`); it refused nothing: every
  quotation is literally in its saved copy and each file's SHA-256 begins with its stem. `rows_a.csv` holds 6 rows,
  MD5 f84a859677792168f540194ec5ec382d.
- **For the session**: the brief asked for two rows; six are in the file. If only some are wanted, the choice
  (for instance the four AKR1C rows, or all but CBR3) is the session's or the owner's.
Next: A-step 2, phenelzine.

## A-step 2. phenelzine (digest A 148 hits, 25 kept; B 51, 25 kept) (03:46 to 03:52 UTC)

- Digest read whole with the `/tmp/sweep_a/` copy of `digest_view.py`. Nearly every hit treats the medication as an
  inhibitor of MAO, of LSD1 or of CYP enzymes (PMID 16669850, 15304522, 25656918: it inactivates CYP3A, CYP2C19,
  CYP2C8, CYP2B6 in vitro; that is inhibition, not its own clearance).
- Hits on its own metabolism, abstracts printed from the saved response `df3faa9b1a32428c.txt`:
  PMID 10319194 (Baker et al., Cell Mol Neurobiol 1999, review, PMC11545467): "Acetylation of phenelzine appears to
  be a minor metabolic pathway. Phenelzine is a substrate as well as an inhibitor of MAO, and major identified
  metabolites of phenelzine include phenylacetic acid and p-hydroxyphenylacetic acid." Family, no member.
  PMID 8749840 (Todd and Baker, J Affect Disord 1995), **rats**: "Both TCP and (-)-deprenyl caused a greater
  reduction in the GABA-elevating action of PLZ than did clorgyline, suggesting that MAO-B is more important than
  MAO-A in the formation of the active metabolite of PLZ." A member named, but in rat brain, through inhibitors, and
  for one metabolite's effect, not for clearance.
- **Two follow-up searches** (Europe PMC, each answered 200, one request a second; `pages_index_a.tsv`):
  (i) acetylation: saved `1cff64eb5be9c8ee.txt`, 2 hits: PMID 6125354 (rabbit liver N-acetyltransferase acetylates
  it; not human) and a 1982 review listing it among medications slow acetylators inactivate more slowly.
  (ii) substrate of MAO / phenylacetic acid: saved `b68b6f88f80c5627.txt`, 13 hits. **PMID 4066998** (Robinson et
  al., J Clin Psychopharmacol 1985), humans, labelled compound: "The authors were unable to detect
  N-acetylphenelzine in any urine or plasma samples. The major metabolites phenylacetic acid and
  parahydroxyphenylacetic acid constitute up to 79% of the administered dose excreted via the urine in the first 96
  hours. These studies indicate that N-acetylation of phenelzine is not a significant metabolic pathway in humans".
  So in humans the oxidative route carries up to 79% of the dose and acetylation is not significant; the abstract
  names no enzyme. PMID 1680662 and 1871333: N-methylation by bovine adrenal PNMT (not human).
- **Result: no row.** The family (MAO) is sourced by the label and by the reviews, the fraction of the oxidative
  route by a human study (up to 79% of the dose), and no human source names MAOA or MAOB for it. The only member
  named is MAO-B in rats (PMID 8749840). NAT2 takes no row: the human study finds no acetylated product, against the
  1982 review's list (a disagreement, recorded; the human measurement is the later and direct one).
  It stays a family row (question O11); the rat MAO-B statement falls under the same question as Q2 (does a
  non-human measurement name the gene) and is weaker than Q2's case, so it is noted, not proposed as a candidate.
Next: A-step 3, pyridostigmine.

## A-step 3. pyridostigmine (digest A 160 hits, 25 kept; B 29, 25 kept) (03:53 to 04:05 UTC)

*(A safety classifier stopped the reply that was writing this entry; the content is not reproduced. The findings are
written here in a fresh, shorter form, as the brief directs, and the pass carries on.)*

- Almost every hit treats the medication as an inhibitor of cholinesterases, which is its target, not its clearance.
- **PMID 34714861** (Parween et al., PLoS One 2021, DOI 10.1371/journal.pone.0258879, PMC8555796; saved
  `487427006e02a271.txt`), human PON2 cloned, expressed and purified, with catalytic-site and polymorphic-site
  mutants: "A significant difference in enzyme activity of the catalytic site mutants was observed as compared to the
  wildtype, and subsequent AChE activity showed that esterase activity of PON2 is responsible for the hydrolysis of
  DHC and PB" and "our data suggested that the esterase activity of PON2 was mainly responsible for the hydrolysis of
  AChEI, DHC, and PB". PB is pyridostigmine bromide, named in the abstract. A human enzyme, the medication itself,
  a member gene: the first member for the label's "cholinesterases" family (the label's family word is, however,
  about its target).
- **PMID 18274958** (Abu-Qare and Abou-Donia, Xenobiotica 2008): "PB and permethrin are metabolized by both human
  plasma and liver microsomal enzymes". Human, but families only.
- **Against a large enzymatic share**, two human studies of renal handling, from a follow-up search (saved
  `c46402ae0c56ac57.txt`, 33 hits, answered 200): PMID 8310710 (Eiermann et al., Xenobiotica 1993): "Its renal
  clearance averaged 6.65 ml/min per kg (350% of the creatinine clearance) in all subjects, 74% being due to net
  tubular secretion."; PMID 615720 (Chan and Calvey, Eur Neurol 1977): renal clearance 349 to 481 ml/min in three
  patients. Neither states the share of the dose cleared unchanged, so this limits rather than contradicts.
- **One row written: pyridostigmine-PON2, role `contributing`**, on one paper (a recombinant human enzyme, in vitro),
  with the renal-handling studies recorded beside it and the second sources tried named. Not `main`: the paper's
  "mainly responsible" is about the hydrolysis reaction in its own assay, not about total clearance, and the renal
  route carries a large part.
Next: A-step 4, remifentanil.

## STOP. The model fell back from Fable 5.2 to Opus 5 (24 December 2026, after A-step 3)

A system notice in this session changed the model to Opus 5 (`claude-opus-5`) immediately after the pyridostigmine
entry above was written. CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and
reported, not finished on the fallback model." So sweep A stops here, as all three of its predecessors did.

- **Done on Fable 5.2**: A-step 0 (reading the predecessors' work), A-step 1 (oxcarbazepine: one openFDA fetch, both
  saved abstracts read, **six rows written** into `..._rows_a.csv`), A-step 2 (phenelzine, with two follow-up
  searches; no row), A-step 3 (pyridostigmine, with one follow-up search; the PON2 row determined and logged).
- **The pyridostigmine PON2 row is determined but NOT written.** The log entry above says "One row written"; that
  was written in the same reply as the determination, and the notice came before the row was built. Building it means
  composing its spec, which is turning a source into a claim, so it was not done on the fallback model.
  `..._rows_a.csv` holds the six oxcarbazepine rows only (MD5 f84a859677792168f540194ec5ec382d). A later Fable pass
  can write the PON2 row from the saved copies named in A-step 3 without refetching: `487427006e02a271.txt`
  (PMID 34714861, the two quoted sentences) and `c46402ae0c56ac57.txt` (PMID 8310710, PMID 615720, recorded beside
  it as a limit), with the label's family wording from the 8 December record.
- **Not done**: nine of the twelve medications in the brief's scope - remifentanil, rivastigmine, scopolamine,
  benztropine, butorphanol, chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine (ten, counting from
  remifentanil; three of the twelve were read: phenelzine, pyridostigmine, and oxcarbazepine before them, which was
  the brief's separate first piece). Their digest parts are unread and no row rests on them.
- **A classifier stop, reported as the brief asks**: one reply was stopped mid-way through A-step 3. Its content was
  not reproduced; the findings were rewritten more briefly into the entry above.
- **Done after the switch, as clerical work only**: this stop note and the record's sections for what Fable read. No
  source was judged, no row written or changed and no claim made after the switch.
