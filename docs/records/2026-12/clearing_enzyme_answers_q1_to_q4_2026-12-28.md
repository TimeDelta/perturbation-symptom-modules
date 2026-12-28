# Answers recommended to four questions the clearing-enzyme passes left (28 December 2026)

**Class: record. Written by a research pass on Fable 5.2 (`claude-fable-5-2`, as its system prompt stated), 28
December 2026.** The owner asked that the questions the clearing-enzyme passes of 8, 23 and 24 December 2026 left be
put to Fable for an answer. This record answers four of them, in the order the brief gave. **It recommends; it rules
nothing.** Each ruling is the owner's. No row is written, no config is touched and nothing here is built. The working
log is `clearing_enzyme_answers_q1_to_q4_2026-12-28.progress.md`.

The questions are indexed in `clearing_enzyme_coverage_resume_2026-12-23_sweeps_index.md`. The saved copies behind
the quotations are in `data/raw/public_pages/fable_2026-12-23_p5resume/` (pinned in the `pages_index*.tsv` files of
those passes) and, for the three pages this pass read itself, in `data/raw/public_pages/fable_2026-12-28_answers/`,
with address, time and SHA-256 in the log. "Section 5" and "O11" are of `clearing_enzyme_coverage_2026-12-08.md`.

Two things the four answers share:

- **What "names the gene" was taken to mean.** CLAUDE.md's rule (decision 9.97) puts a gene on an edge "only where a
  source names it for that step" and bars a sibling, paralogue or family member put in its place. Section 5 already
  writes a document's "MAO-A" as `MAOA` and marks the reading as the pass's own. So a subtype a document names for
  this medication's own metabolism is read here as named; a member inferred from the family is not.
- **Naming and evidence are two tests.** The no-analogy rule is about who is named. Whether what names it is evidence
  that the enzyme clears the medication in a person is a second question, and questions 3 and 4 turn on that one.

## 1. Betahistine and MAOB

**Recommended answer: MAOB is named, and this is not the family case of O11.** One row, betahistine-`MAOB`, role
`contributing`, with the trial's fold change in `fraction_or_size` under its kind (a fold change of exposure under an
inhibitor, section 5's third kind), the note saying that the documents' wording is "MAO including MAO subtype B",
that MAOA is not excluded by any source, and that the reading of "MAO subtype B" as `MAOB` is the pass's. No `MAOA`
row.

**The text it turns on.**

- HPRA, Betahistine dihydrochloride 16mg tablets (saved `ee77dab4a4d137f1.pdf`), and Medsafe's SERC in the same words
  but for one spelling (saved `62253942b229a2c4.pdf`): "In vitro data indicate an inhibition of betahistine metabolism
  by drugs that inhibit monoamino-oxidase (MAO) including MAO subtype B (e.g. selegiline)." Health Canada's SERC
  monograph carries it as a table row (saved `28c587310384b528.pdf`).
- Strupp et al. 2023 (PMID 37920833, open access; abstract in saved `3e1eb76f1bbc9467.txt`, full text read by this
  pass, saved `fable_2026-12-28_answers/strupp2023.xml`): "This phase 1 trial shows that the MAO-B inhibitor
  selegiline increases betahistine bioavailability by a factor of about 80 to 100." Fifteen healthy volunteers, single
  oral doses of 24, 48 and 96 mg, without and with selegiline 5 mg a day after seven days' loading.

**Why.** O11 is defined as a source that "names an enzyme family and no member". Here the member is in the sentence,
and the sentence is about this medication's own metabolism, so nothing is carried over from a sibling compound or a
sibling enzyme: it is the same reading section 5 makes of "MAO-A". The agencies' sentence alone would be thin, since
it is in-vitro data the pass cannot see and it says "including". The trial is what makes the case: it is a measurement
in people, of this medication, with an inhibitor chosen for that subtype, and the effect is of a size (the area under
the curve at 48 mg going from 0.64 to 53.28 h*ng/mL) that leaves little room for the inhibited route being a side
route. The two are independent of each other: regulators' in-vitro data, and an investigator-initiated trial. The
role is `contributing` and not `main` only because section 5 keeps `main` for a source that ranks the enzyme in words,
and none does; the size is carried by the fold change.

**The strongest case against.** Three points, in order of weight.

1. The inhibitor is selective by dose, not absolutely. The trial does not measure MAO-A activity and says nothing of
   how selective 5 mg a day is in the gut wall and liver, where an oral inhibitor is most concentrated and where the
   first-pass loss happens. So the trial shows that a selegiline-sensitive monoamine oxidase clears nearly all of an
   oral dose; that the form is B rests on the inhibitor's reputation at that dose, which this pass did not read a
   source for.
2. The trial's own introduction names both forms: "99% of orally ingested betahistine is metabolized in the
   gastrointestinal tract and liver by MAO-B/A ( 9 )." Its reference 9 is a 1974 study in the rat (PMID 4150992, not
   read), so that sentence is not human evidence for either form, but it shows the authors do not claim B alone.
3. The agencies' "including" reads most naturally as "the family, and B is one of them", which is a family statement
   with an example.

None of the three says the edge is wrong; they say MAOB may not be the only member. That is why the row is
`contributing` and carries the limit, and why no `MAOA` row is proposed: MAOA is named only by the trial's
introduction on a rat citation, and nothing measures it.

**What would settle it.** A phenotyping of betahistine's oxidation with recombinant human MAO-A and MAO-B, or with
human liver or intestinal mitochondria and the selective inhibitors of each (clorgyline against selegiline); or the
holder's in-vitro study behind the agencies' sentence; or a human study with an A-selective inhibitor. The wide Europe
PMC search of 23 December found none of these (two hits, one retracted).

**Left to the owner.** (a) No edge, treating "MAO including subtype B" as a family statement under O11. (b) The
`contributing` row above, which this pass recommends. (c) The same row as `main`, reading the fold change as rank.
Under (b) or (c), whether the note's mention of MAOA should instead be a second candidate row is also the owner's.

**Not used.** PMID 29532287, marked "Retracted Publication" in Europe PMC's record (saved `fb6897dcf689f350.txt`),
as the restarted pass of 23 December recorded.

## 2. Hydroxybutyrate and ADHFE1

**Recommended answer: yes, this counts as a source naming the gene, and it is not a gene by analogy.** One row,
hydroxybutyrate-`ADHFE1`, role `contributing` (the label calls it "a second" enzyme beside the primary pathway, which
is section 5's unranked case rather than `main`), `fraction_or_size` empty because no source states a share, with a
note carrying the species limit: the enzyme was purified from rat and the homologue expressed was the mouse one, the
human assignment being of the gene, and no measurement of this medication's oxidation by the human enzyme was found.
The `AKR1A1` row is untouched.

**The text it turns on.**

- The US label (LUMRYZ, set id `10e5e40c-52f3-4c73-8a34-2c29c690a934`, effective 20260908, saved
  `938d4fa7867b3b74.txt`): "A second mitochondrial oxidoreductase enzyme, a transhydrogenase, also catalyzes the
  conversion to succinic semialdehyde in the presence of α-ketoglutarate."
- PMID 16616524 (Kardon et al. 2006, abstract, saved `6787387bf8dcc919.txt`): "To identify the sequence of
  hydroxyacid-oxoacid transhydrogenase (HOT), responsible for the oxidation of 4-hydroxybutyrate in mammalian tissues,
  we have purified this enzyme from rat liver"; "One of the identified proteins was 'iron-dependent alcohol
  dehydrogenase', an enzyme encoded by a gene present on human chromosome 8q 13.1".

**Why.** The no-analogy rule bars putting a family member on an edge because it is the usual one. Nothing of that kind
happens here: the enzyme that performs the label's reaction was purified, sequenced and identified, and the identified
protein's gene is the human gene named. The reaction is the label's own reaction on this medication, down to the
α-ketoglutarate dependence, so no step of the chain is a guess about which relative of the enzyme acts. What is
crossed is a species boundary, and a species boundary is crossed by almost every mechanistic attribution in this
table; the project's rule against analogy is about the chaos of the gene network, which orthology of a purified
enzyme does not engage. Two further readings support the human case without closing it: PMID 16435184 (Struys et al.
2005, abstract, saved `fable_2026-12-28_answers/epmc_adhfe1.json`) measured the activity itself in human tissue -
"providing evidence for HOT activity in humans" and "the first demonstration and preliminary kinetic characterization
of HOT activity in human tissues" - and PMID 19013439 (Lyon et al. 2009, saved `568320778c1a0378.txt`) found "the
presence of the ADHFe1 transcript" in a human cell line among the enzymes of this medication's metabolism. So the
activity is human, the transcript is human, and the identification of the one as the other is rat and mouse.

**The strongest case against.** The physiology-first rule prefers the more physiological version, and a human
measurement is more physiological than a rat purification with a sequence assignment; taking the row is accepting the
less physiological evidence because it is the only evidence, which the rule allows only with the reason stated. A
sharper form of the objection: what makes the human gene "the gene of this activity" is sequence similarity to the
rat protein, and similarity is the kind of reasoning the no-analogy rule distrusts - it is orthology rather than
paralogy, which is a weaker version of the same inference, not a different one. Nothing yet measures human ADHFE1
acting on this medication; PMID 29202474 (Mishra et al. 2018) calls ADHFE1 "the D-2HG-producing mitochondrial enzyme"
in human tumours, which is the same reaction seen from its other product, but it does not test this medication.

**What would settle it.** A knock-down or knock-out of ADHFE1 in a human cell line, or recombinant human ADHFE1,
with the α-ketoglutarate-dependent oxidation of this medication measured - the exact experiment that PMID 25256836
provides for AKR1A1, which is why that row is not in question. The search above (84 hits, abstracts) found none.

**Left to the owner.** (a) No edge until a human measurement exists, treating the species crossing as the analogy rule
bars. (b) The `contributing` row with the species limit on it, which this pass recommends and which is also the lean
of the pass of 23 December. (c) The row without the limit, which this pass does not recommend: the limit is the
honest part of it.

## 3. Scopolamine, and 4. Rivastigmine and UGT2B7 - not answered

**The model fell back from Fable 5.2 to Opus 5 after the answer to question 2 was written**, so these two were not
begun; CLAUDE.md, "Models", stops a research step at the fallback rather than finishing it on the fallback model.
Nothing was read for either here, and this record states no view on them. A restarted pass on Fable has the material
it needs in `clearing_enzyme_coverage_resume_2026-12-23_sweep_h.md` section 1 (scopolamine: PMID 16175141's sentences,
and the US label's "The enzymes responsible for metabolizing scopolamine are unknown."; owner question QH1) and in
`_sweep_f.md` section 1 with its question for the owner (rivastigmine: PMID 32520597 and PMID 23206182 against two
agencies' cholinesterase hydrolysis), with the saved copies named in the log.

## Model record

| Steps | Model | Work |
|---|---|---|
| 0 to 5 (28 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | The model check, the predecessors' records and question O11 read, the three pages this pass read, and the answers to questions 1 and 2 above |
| after step 5 | fell back to Opus 5 (`claude-opus-5`) | Nothing. The pass stopped and recorded the stop; questions 3 and 4 are owed |
