# Clearing-enzyme answers: butorphanol/SULT2A1 (QJ1, QJ2), QB1, disulfiram (QG1), and the two-brand-name source test (Q3)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
This pass was asked to answer four questions the clearing-enzyme sweeps of 23-24 December 2026 left for the owner
(sweeps index `clearing_enzyme_coverage_resume_2026-12-23_sweeps_index.md`). It is the owner's to rule; this record
only recommends.

## Status: the model fell back from Fable before the answers were written

Steps 0 to 2 ran on **Fable 5.2** (`claude-fable-5-2`), as the system prompt stated: the predecessors' records and
the saved Europe PMC copies were read and the source sentences confirmed. A system notice then changed the model to
**Opus 4.8** (`claude-opus-4-8`). CLAUDE.md "Models" stops a research step whose model falls back from Fable, and
turning what a source says into a recommended answer is research. So **the recommended answer to each of the four is
left unwritten** and is owed to a fresh Fable pass. What is below is the source material read on Fable and the shape
of each question; nothing here is a claim, a row or a ruling. A safety classifier also stopped one reply mid-way (it
was rendering the disulfiram abstract sentences); the content was not reproduced and the findings were taken from the
saved copies. No source was read on Opus; the disulfiram sentences were confirmed against the saved files on Fable
before the switch.

## What a `clears` edge represents (needed for QG1, read on Fable)

`mechanistic_pathway_learning/graph/drug_entry_nodes.py`: a clearing enzyme gives one edge, relation `clears`, sign
**-1**, from the enzyme's node to the medication's node. It is "the carrier's edge with another relation name: more
enzyme, less medication". So an edge asserts that raising the named enzyme lowers the level of **that node** (the
parent medication's node), and lowering the enzyme raises it. The edge carries no metabolite node; the graph as built
has no node for a downstream metabolite of these medications (section 9 of the 8 December record, options (a)/(b) for
clobazam and tetrabenazine, turn on whether the graph "can hold the metabolite"; it does not at present).

## Q1 - butorphanol and SULT2A1 (QJ1, QJ2)

Source (read on Fable, confirmed against the sweep-J record, which read Kurogi et al. 2014 PMID 24832963 /
PMC4459640 through the PubMed connector full-text tool): "SULT2A1 is primarily responsible for the sulfation of
butorphanol"; of eleven recombinant human SULTs only SULT2A1 (0.76 nmol/min/mg) and weakly SULT1E1 (0.03) were above
the detection limit; activity present in human **liver cytosol** (1.3 pmol/min/mg), not detected in lung, kidney or
small intestine; **no fractional share of in vivo clearance is stated**; the paper's CYP/UGT statements are about
opioids as a class and name no gene for butorphanol. No agency names sulfation for butorphanol; the principal
oxidative routes (hydroxylation, N-dealkylation) have no enzyme named by any source read.

- **QJ1 - does it give a candidate edge?** The rule in question: whether a conjugation enzyme named only in vitro
  (recombinant + liver cytosol), with no stated in vivo share and with the principal routes unenzymed, gives a
  candidate `clears` edge. This is the same unsettled rule as QB1 (below): recombinant-enzyme catalysis on the
  medication itself, with no measured tissue contribution. Precedent to weigh (owner's to apply): the hydroxyzine
  rows of sweep B were written where an **agency** named the activity; here no agency names sulfation at all.
- **QJ2 - if yes, sole or contributing?** Turns on whether "primarily responsible ... among the SULTs tested" is read
  as sole (SULT2A1 the only SULT, liver the only tissue) or contributing (sulfation one route among several oxidative
  routes, which the paper ranks against nothing). The sweep-J pass's own lean was "contributing"; it wrote no row.
- **RECOMMENDED ANSWER: OWED.** Not written - the model fell back from Fable. A Fable pass should state the
  recommendation and the one-sentence quote it turns on, the strongest case against, and what would settle it (the
  obvious open step: a second agency's product information for butorphanol - Health Canada, EMA or UK eMC - none
  tried before the fallback).

## Q2 - QB1: recombinant catalysis with no measured tissue contribution

Candidates (read on Fable, from the sweep-B record): **hydroxyzine-ADH4 and -ADH5** (PMID 42218107 reports both
catalysing the reaction, while the liver-cytosol inhibitor result points to ADH1), and **pentazocine-SULT1A3** (PMID
22946908: "the major responsible SULT" among eleven recombinant enzymes; "may play a role ... in vivo"). The line the
owner is asked to draw: the hydroxyzine ADH1B/ADH1C rows have an agency naming the activity ("metabolized by alcohol
dehydrogenase and CYP3A4/5", EMA Article 31 Annex III); ADH4, ADH5 and pentazocine-SULT1A3 have only the recombinant
measurement on the medication itself, no agency and no tissue contribution. Physiology-first (CLAUDE.md) prefers a
tissue measurement; the recombinant result is still a measurement of the human enzyme on the medication, not an
analogy.

- **RECOMMENDED ANSWER: OWED** (model fell back). QJ1 and QB1 are the same rule and should be ruled together.

## Q3 - QG1: disulfiram, where every enzyme named acts on a metabolite

Source sentences confirmed on Fable against the saved copies (`9f627f7a82d565ac.txt`, `b9f49de765789f39.txt`):

- **PMID 1646921** (Nagendra 1991): glutathione reductase does **not** reduce the parent; the reduction of disulfiram
  to diethyldithiocarbamate (DDC) came from glutathione the reductase system produced. So the parent's **first step
  is non-enzymatic**; no edge for GSR.
- **PMID 8392551** (Glauser 1993): human liver microsomal thiol methyltransferase (no gene named) and cytosolic
  thiopurine methyltransferase (**TPMT**) S-methylate **DDC** (a metabolite); TPMT activity correlated with the
  activity across 20 livers.
- **PMID 9756035** (Madan 1998): on the methyl ester **DDTC-Me** (a metabolite), **CYP3A4/5** the major contributors
  to sulfoxidation; **CYP1A2, CYP2B6, CYP2E1, CYP3A4/5** to thiono-oxidation.
- **PMID 10443982** (Pike 1999): **MeDDC** (a metabolite) metabolised "primarily by CYP450 in human liver microsomes
  ... with a 10% contribution from FMO"; recombinant **FMO3** an efficient catalyst.
- **PMID 11159801** (Pike 2001): human renal microsomes and recombinant **FMO1** on **MeDDC**; FMO inhibition cut
  sulfine formation 75-89%, CYP inhibition had no effect.

Every one of these enzymes acts on a metabolite (DDC, DDTC-Me or MeDDC), not on disulfiram; the parent's own first
step is non-enzymatic. **What the graph would say if such an edge were drawn** (read on Fable): a `clears` edge is
sign -1 from the enzyme to the **parent medication's node** (above). An enzyme two steps downstream (e.g. CYP3A4 on
DDTC-Me) does not lower the parent disulfiram; raising it would speed disposal of a metabolite, not of the parent. So
an edge from a metabolite-acting enzyme to the parent node would make the graph assert something **false about the
parent** - that more of that enzyme lowers disulfiram itself - unless the graph is read as "clearance of the
medication's chemical lineage as a whole" rather than of the parent node. This is the open question of section 9 of
the 8 December record (clobazam, tetrabenazine: the edge is true of the active metabolite; options (a) keep it on the
medication node, (b) draw it "active metabolite" only if the graph can hold a metabolite node, which it cannot now).

- The sourced genes, **if** the owner rules that a metabolite-acting enzyme gives a parent edge: CYP3A4, CYP3A5,
  CYP1A2, CYP2B6, CYP2E1, FMO3, FMO1, TPMT. The microsomal thiol methyltransferase takes **no gene** (no source names
  one; no gene by analogy).
- **RECOMMENDED ANSWER: OWED** (model fell back). The reading above (what a metabolite edge would make the graph say)
  is factual code-reading done on Fable; the recommendation of yes/no and which option is a research claim and is not
  written here.

## Q4 - Q3: one holder's two brand names, one source or two

The rule (CLAUDE.md, manual curation): "Two renderings of one document are one source (DailyMed and openFDA serving
the same SPL; a mirror of a paper)." Each curated row takes a second **independent** source where possible; a
disagreement is recorded, not settled silently. The three pairs (read on Fable, from the resume record and sweep_l):

- **Manerix / Aurorix (moclobemide)**: one holder's product under two national brand names; Health Canada MANERIX,
  HPRA Manerix and Medsafe Aurorix carry the interaction sentence. TEVA-MOCLOBEMIDE is a **second holder's**
  monograph with the same sentence.
- **LECTOPAM / Lexotan (bromazepam)**: both Roche products (one holder, two names); Teva-Bromazepam is a second
  holder. The sweep recorded one disagreement **inside** the Lexotan document to carry beside the row.
- **droperidol**: Medsafe data sheet and UK SmPC (eMC), "two agencies and two holders, but the interaction sentence is
  identical in both, so they share a" common origin (sweep_l). (Note: the eMC's terms separately bar using the site
  to populate a database - sweep_l flagged the droperidol rows as resting partly on a closed source; that is question
  O4 / the eMC question, distinct from this independence test.)

The test the owner is asked to set, to apply to any future pair: by what criterion two documents count as one source
vs two. Candidate criteria the material suggests (owner's to choose): (i) **same holder** -> one source regardless of
brand name or agency (two brand names of one marketing-authorisation holder are two renderings of that holder's one
dossier); (ii) **identical wording** -> one source even across holders (a sentence word-for-word identical across
documents is one text reproduced, whoever holds it), with independence claimed only where the wording differs; (iii)
**same agency** -> one source. The material shows these diverge: Manerix/Aurorix are one holder (fails (i) as two
sources) but TEVA is a second holder with identical wording (test (ii) would still call it one source; test (i) would
call it a second).

- **RECOMMENDED ANSWER AND RECOMMENDED TEST: OWED** (model fell back). A Fable pass should recommend one of the
  criteria above (or another), with the strongest case against it and how to apply it to these three pairs.

## What is owed

- A fresh **Fable** pass to write the four recommended answers (QJ1/QJ2, QB1, QG1, Q3), each in the shape the brief
  asks: recommendation, the one-or-two sentences of source text it turns on, the strongest case against, and what
  would settle it. All source material is gathered here; no further reading is required to recommend, except the one
  open second-agency step for butorphanol named under Q1.
- This record and its log are the pass's only files; no row, config, commit or push was made.
