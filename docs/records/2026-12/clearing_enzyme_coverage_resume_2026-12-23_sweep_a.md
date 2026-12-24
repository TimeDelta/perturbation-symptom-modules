# Clearing-enzyme coverage, sweep A of the wider search's digest (24 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
It continues the resumed pass of 23 December 2026 (`clearing_enzyme_coverage_resume_2026-12-23.md`), reading twelve
of the 36 medications of `epmc_wide_digest.txt` that no pass had read, after writing the oxcarbazepine rows pass three
left. Sibling passes B and C read the other medications at the same time. Its log is
`clearing_enzyme_coverage_resume_2026-12-23_sweep_a.progress.md`, its rows
`clearing_enzyme_coverage_resume_2026-12-23_rows_a.csv`, its fetches
`clearing_enzyme_coverage_resume_2026-12-23/pages_index_a.tsv`. No shared file was edited.

**Model.** Fable 5.2 (`claude-fable-5-2`), as the pass's system prompt names it.

**Reading rule.** "Nothing" below means that no hit names a member enzyme as clearing the medication; it is not a
finding that none clears it. Papers were read as their Europe PMC abstracts only. Saved copies are in
`data/raw/public_pages/fable_2026-12-23_p5resume/` (out of git), named by the first 16 characters of the SHA-256.

## 0. Oxcarbazepine: six rows from two human in-vitro papers and the US label

The US label (openFDA, read 24 December 2026, saved `3a701b50748fa477.txt`; set id
03bec567-a9c3-4d82-9679-fec5324d0df6, effective 20241118) says: "Oxcarbazepine is rapidly reduced by cytosolic
enzymes in the liver to its 10-monohydroxy metabolite, MHD, which is primarily responsible for the pharmacological
effect of oxcarbazepine." An activity, no member.

- **PMID 25063510** (Malatkova, Havlikova and Wsol, *Chemico-Biological Interactions* 2014, DOI
  10.1016/j.cbi.2014.07.005; saved `a79d6c8fcec4abdf.txt`), human liver subcellular fractions and recombinant
  enzymes: "Of the eight tested enzymes, six reductases were identified to contribute to the reduction of
  oxcarbazepine. The highest activities were demonstrated by AKR1C1, AKR1C2, AKR1C3, and AKR1C4. The contribution of
  CBR1 and CBR3 to the reduction of oxcarbazepine was also significant, although their role in oxcarbazepine
  metabolism in vivo is unclear."
- **PMID 36310032** (Ichida et al., *Drug Metabolism and Disposition* 2023, DOI 10.1124/dmd.122.001037; saved
  `7d024aa9976f5d1d.txt`), recombinant AKR1C1, AKR1C2, AKR1C3, AKR1C4, CBR1 and HSD11B1 scaled to human liver: "The
  reductase activities for acetohexamide, doxorubicin, haloperidol, loxoprofen, naloxone, oxcarbazepine, and
  pentoxifylline were predominantly catalyzed by cytosolic isoforms, and the sum of the contributions of individual
  cytosolic reductases was almost 100%."

**Rows written (six, all `contributing`, each a candidate edge):** AKR1C1, AKR1C2, AKR1C3, AKR1C4, CBR1, CBR3.
The brief asked for two rows, after pass three's "two candidate rows"; the rows file takes one gene a row and the
paper names six members, so six were written and the choice among them is left to the session or the owner.

- None is `main`: the four AKR1C isoforms are given together as the highest activities, none ranked.
- Ichida is a second source for the group of five it tested, not for any isoform alone; its abstract gives no
  per-isoform share for this medication. The full texts were not read (neither has a PubMed Central copy).
- **CBR3 rests on one paper**, and Ichida's "almost 100%" from the other five isoforms sits against a large part for
  it. Recorded on the row, not settled.
- CBR1 and CBR3 could be read as `minor` rather than `contributing` ("also significant", in-vivo role "unclear").

## 1. phenelzine — no row; the family (monoamine oxidase) stands, with a human fraction for the route

Digest: 148 and 51 hits, 25 kept of each, all read. Almost all concern the medication as an inhibitor. On its own
clearance: a review (PMID 10319194, Baker et al. 1999) says "Phenelzine is a substrate as well as an inhibitor of
MAO, and major identified metabolites of phenelzine include phenylacetic acid and p-hydroxyphenylacetic acid", and
that acetylation "appears to be a minor metabolic pathway". A follow-up search found the human study behind that:
PMID 4066998 (Robinson et al., *J Clin Psychopharmacol* 1985; saved `b68b6f88f80c5627.txt`), with a stable-isotope
labelled compound: "The major metabolites phenylacetic acid and parahydroxyphenylacetic acid constitute up to 79% of
the administered dose excreted via the urine in the first 96 hours" and "N-acetylation of phenelzine is not a
significant metabolic pathway in humans".

- **No member is named for humans.** The one member-level statement is in rats, through selective inhibitors, about
  the metabolite behind one brain effect: "MAO-B is more important than MAO-A in the formation of the active
  metabolite of PLZ" (PMID 8749840, Todd and Baker 1995). It is not a measurement of clearance and not human, so no
  MAOB row is proposed; it would fall under the question Q2 already asks (a gene named by a non-human measurement).
- **NAT2 takes no row.** A 1982 review (PMID 7100864) lists the medication among those slow acetylators inactivate
  more slowly and a rabbit enzyme acetylates it (PMID 6125354); the human study above found no acetylated product.
  Recorded as a disagreement, the human measurement being the direct one.
- For a later family-level row: the oxidative route's share, "up to 79% of the administered dose", is a stated
  fraction with a human source.

## 2. pyridostigmine — a PON2 row determined on Fable, not written

*Written on Fable: the reading. The row itself was not built before the model fell back (see "Status" below).*

- **PMID 34714861** (Parween et al., *PLoS One* 2021, DOI 10.1371/journal.pone.0258879, PMC8555796; saved
  `487427006e02a271.txt`), human PON2 expressed recombinantly with catalytic-site and polymorphic-site mutants:
  "subsequent AChE activity showed that esterase activity of PON2 is responsible for the hydrolysis of DHC and PB"
  and "our data suggested that the esterase activity of PON2 was mainly responsible for the hydrolysis of AChEI, DHC,
  and PB". PB is pyridostigmine bromide. A human enzyme and a member gene, named for this medication itself.
- **PMID 18274958** (Abu-Qare and Abou-Donia, *Xenobiotica* 2008): "PB and permethrin are metabolized by both human
  plasma and liver microsomal enzymes" — families only.
- **Recorded beside it, not settled**: two human studies of renal handling (follow-up search, saved
  `c46402ae0c56ac57.txt`) put much of the clearance on the kidney — "Its renal clearance averaged 6.65 ml/min per kg
  (350% of the creatinine clearance) in all subjects, 74% being due to net tubular secretion" (PMID 8310710) — so an
  enzymatic row for this medication should carry a role no higher than `contributing`.
- The determined row: **pyridostigmine-PON2, `contributing`, one paper**, a candidate edge, with the limits above.
  No second paper names a member; the searches tried are in the log.

## Status: the pass stopped when the model fell back from Fable (24 December 2026)

A-steps 0 to 3 ran on Fable 5.2 (`claude-fable-5-2`); a system notice then changed the model to Opus 5
(`claude-opus-5`), so the pass stopped by CLAUDE.md "Models", as its three predecessors did. Only this status block
and the log's stop note were written afterwards; no source was judged and no row written or changed.

- **Read, of the brief's twelve**: phenelzine and pyridostigmine, after oxcarbazepine's rows (the brief's separate
  first piece). **Unread**: remifentanil, rivastigmine, scopolamine, benztropine, butorphanol, chlordiazepoxide,
  disulfiram, droperidol, dyclonine, fluphenazine.
- **Rows in `..._rows_a.csv`**: the six oxcarbazepine rows, MD5 f84a859677792168f540194ec5ec382d. The
  pyridostigmine-PON2 row is determined and logged but not written; a later Fable pass can write it from the saved
  copies the log names, with no refetching.
- **A safety classifier stopped one reply** during the pyridostigmine step; its content was not reproduced and the
  findings were rewritten more briefly into the log.
- Fetches: three, all answered 200 at one request a second, indexed in
  `clearing_enzyme_coverage_resume_2026-12-23/pages_index_a.tsv`. No robots refusal and no human check was met, and
  no page carried text addressed to an AI assistant.
