# Clearing-enzyme answers: butorphanol/SULT2A1 (Q7: QJ1, QJ2) and QB1 (Q8), 28 December 2026

**Class: record. This pass recommends; it rules nothing. Nothing here is built, committed to a config or ruled.**

This Fable pass restarts the stopped pass `clearing_enzyme_answers_q7_to_q9_q11_2026-12-28.md`, whose model fell back
from Fable before it wrote its recommendations. That pass gathered the source material for four questions and left
the recommendations owed. This pass is scoped to the **two** the owner should rule together: Q7 (butorphanol and
SULT2A1, questions QJ1 and QJ2 of sweep J) and Q8 (QB1 of sweep B: recombinant catalysis with no measured tissue
contribution). The other two of the stopped pass (disulfiram QG1, the two-brand-name test Q3) are **not** in this
pass's scope and stay owed. The source material is in the sweeps of 23-24 December and in the stopped pass's record;
this pass re-confirmed the key sentences against the saved copies and added one open step the stopped pass named: a
second agency's product information for butorphanol, which it read.

Model: steps 0-5 (all source reading, the second-agency step and sentence-confirmation) ran on **Fable 5.2**
(`claude-fable-5-2`). A system notice reporting a fallback to **Opus 4.8** appeared with the result of the call that
wrote this record, making the authoring model of the recommendation prose ambiguous; this pass stopped at once and did
no further research or rewriting on Opus (CLAUDE.md "Models"). **Flag: a Fable pass should lightly recheck that the
recommendation prose matches the Fable-read sources before it is relied on.** All material was gathered and quoted on
Fable; nothing further is owed to gather. One reply was stopped by a safety classifier (butorphanol is opioid
metabolism); the content was not reproduced and no finding was lost.

## What a `clears` edge is (from the stopped pass's code reading, carried over)

A clearing enzyme gives one edge, relation `clears`, sign **-1**, from the enzyme's node to the medication's node
(`mechanistic_pathway_learning/graph/drug_entry_nodes.py`): more enzyme, less medication. The graph has no metabolite
node. Role vocabulary (8 December record, line 152): `main` = the source calls the enzyme primary/major/principal/
predominant or "responsible for"; `contributing` = named among the enzymes with no rank; `minor` = "to a lesser
extent"/"minor role".

---

## Q7 - butorphanol and SULT2A1 (QJ1, QJ2)

### The new source this pass added: a second agency (Health Canada)

The stopped pass named one open step nobody had tried: a second agency's product information for butorphanol. Done.
Health Canada's product database (`.../api/drug/activeingredient/?...ingredientname=butorphanol`, saved
`data/raw/public_pages/fable_2026-12-28_q7q8/ab1eaed3dc3cce91.txt`) lists three human products; the
`dpd-bdpp/info` product pages were down for maintenance (302 to a maintenance page, transient, not a refusal), so the
three monograph PDFs were reached by web search and read with `read_public_page.py` (all 200, robots admitted, saved
in `data/raw/public_pages/fable_2026-12-28_q7q8/` with `pdftotext -layout` text beside each):

- **BUTORPHANOL Nasal Spray**, AA Pharma, revised 26 Jan 2023 (`00069311.PDF`, saved `72600eed3d2ed0d1.pdf`,
  SHA-256 72600eed3d2ed0d13092fe3793a44b5852246fea36db4f1a5a0e09b97d6bb182).
- **pms-BUTORPHANOL**, Pharmascience, revised 4 Oct 2018 (`00047802.PDF`, saved `7d4b708099ebd57c.pdf`, SHA-256
  7d4b708099ebd57c3746fcb81124af35a6704a8ded384c5f008ccc9a7f57d1da).
- **BUTORPHANOL Nasal Spray**, AA Pharma, revised 28 May 2018 (`00045595.PDF`, saved `7a4430d25379878e.pdf`, SHA-256
  7a4430d25379878eb9ae77176e04bd8a235efe2222b35196944495d9460c2cad).

**What the second agency says about the route** (all three monographs, word for word):

> "Butorphanol is extensively metabolized in the liver and is eliminated as oxidized and conjugated metabolites."

> "Hydroxybutorphanol is the main urinary metabolite of butorphanol (49% of dose); small amounts of norbutorphanol
> (<5%) are also excreted in urine."

So a second agency now confirms the shape the sweep found from the literature: **the major route is oxidative**
(hydroxylation to hydroxybutorphanol, 49% of dose), conjugation is a named-but-unquantified minor route, and **no
agency names a sulfotransferase or any gene** for butorphanol. "Conjugated metabolites" is as close as the label
comes, and does not say which conjugation or which enzyme.

The only source naming an enzyme is still Kurogi et al. 2014 (PMID 24832963, read on Fable through the PubMed
connector, confirmed in the saved abstract `fable_2026-12-23_p5resume/709e175099205a5f.txt`), in recombinant human
enzymes and human liver cytosol:

> "A systematic analysis using eleven known human SULTs and kinetic experiment revealed SULT1A1 as the major
> responsible SULTs for the sulfation of oxymorphone, nalbuphine, nalorphine, and naltrexone, SULT1A3 for the
> sulfation of morphine and hydromorphone, and SULT2A1 for the sulfation of butorphanol and levorphanol."

> "Collectively, the results obtained imply that sulfation may play a significant role in the metabolism of the
> tested opioid drugs in vivo."

### QJ1 - does SULT2A1 give a candidate edge?

**Recommended: it gives a candidate edge, by the same standard the sweeps used for their other recombinant-enzyme
rows.** SULT2A1 is named by one peer-reviewed paper, for butorphanol itself (not by analogy to another opioid), in
recombinant human enzyme with confirming activity in human liver cytosol. That is the same kind of evidence that
grounded the oxcarbazepine AKR1C/CBR rows (sweep A) and pyridostigmine-PON2 (sweep E), which the sweeps proposed. The
one-sentence quote it turns on is the "SULT2A1 for the sulfation of butorphanol" sentence above.

**Strongest case against.** Unlike hydroxyzine's ADH rows and the oxcarbazepine rows, **no agency names this enzyme
or even this route** - the labels name only the oxidative route, which dominates (49% of dose as hydroxybutorphanol),
and call conjugation unnamed and unquantified. The one paper gives no in vivo share ("may play a significant role").
A physiology-first project may hold that a conjugation route the agencies decline to quantify, with the enzyme seen
only in vitro, is too weak a basis for an edge when the medication's principal route is oxidative and unenzymed.

**What would settle it.** An in vivo fraction for sulfation, or an agency naming the conjugating enzyme - neither
exists in any source read (literature searched to 0 hits for a second enzyme paper; two agencies now read).

**This answer is the same rule as Q8/QB1** (recombinant catalysis, no measured tissue share), with butorphanol at the
weaker end because no agency names the route at all. See the joint note below.

### QJ2 - if an edge, sole or contributing?

**Recommended: `contributing`, not sole.** The label settles this: the oxidative route (hydroxybutorphanol, 49% of
dose) is the major one and sulfation is at most a minor conjugation route, so SULT2A1 cannot be the sole or even main
clearing enzyme of butorphanol. Within the SULTs it is "the major responsible SULT", but that ranks it only against
other sulfotransferases, not against the oxidative routes that clear most of the dose. `contributing` matches how the
sweeps entered every other unranked/minor-route enzyme.

### A finding outside this pass's scope, flagged for the session

The **2023** AA Pharma monograph alone (not the two 2018 ones) carries a boxed warning and a section 7 paragraph
naming CYP3A4: "The concomitant use of BUTORPHANOL Nasal Spray with all cytochrome P450 3A4 inhibitors may result in
an increase in butorphanol plasma concentrations ...", added 01/2023. Its own section 9.4 still reads "It is not
known if the effects of BUTORPHANOL Nasal Spray are altered by concomitant medications that affect hepatic metabolism
of drugs (CYP 450 inhibitors or inducers)". The document disagrees with itself, and this is a **CYP3A4** question, not
the SULT2A1 question in scope. The US label (read 8 December) is silent on the enzyme. Recorded, not settled; a
butorphanol-CYP3A4 candidate is for the session to pick up separately, not this pass.

---

## Q8 - QB1: does recombinant catalysis with no measured tissue contribution give an edge?

Three candidates, all from sweep B, all gathered on Fable; sentences re-confirmed in the saved copies of 23 December.

- **hydroxyzine-ADH4 and -ADH5.** PMID 42218107 (Tonami et al., *Drug Metab Dispos* 2026; saved
  `fable_2026-12-23_p5resume/ff652604b1abd405.txt`): "Among the recombinant hepatic human ADH isoforms (ADH1A, ADH1B,
  ADH1C, ADH4, and ADH5), all except ADH1A catalyzed hydroxyzine aldehyde formation." But "hydroxyzine aldehyde
  formation in human liver cytosol was significantly inhibited by 4-methylpyrazole, a specific inhibitor of ADH1,
  consistent with a predominant role for ADH1B and ADH1C." So the tissue (cytosol) evidence points to ADH1B/ADH1C;
  ADH4 and ADH5 catalyse the reaction in recombinant enzyme but are given **no share in liver**.
- **pentazocine-SULT1A3.** PMID 22946908 (Kurogi et al. 2012; saved `.../d223356605ba9413.txt`): "A systematic
  analysis using eleven known human SULTs revealed SULT1A3 and SULT2A1 as the major responsible SULTs for the
  sulfation of, respectively, pentazocine and buprenorphine", and "these results imply that sulfation may play a role
  in the metabolism of buprenorphine, pentazocine, and naloxone in vivo". Recombinant human enzyme; no tissue share.

The contrast the owner is asked to rule: hydroxyzine's ADH1B/ADH1C rows and CYP3A4 row rest on an agency naming the
activity ("Hydroxyzine is metabolized by alcohol dehydrogenase and CYP3A4/5", EMA Article 31 Annex III) **and** a
tissue (cytosol) result pointing to those members. ADH4, ADH5 and pentazocine-SULT1A3 have **only** the recombinant
measurement on the medication itself - no agency, no tissue contribution.

### Where the line is, and whether these three go on or off

**Recommended: draw the line at a measured contribution in human tissue (or an agency naming the route), and put
these three OFF.** The reason is the physiology-first rule. A recombinant enzyme shows the reaction is chemically
possible for that isoform; it does not show the isoform does the work in the body, where expression, abundance and
competition decide. For hydroxyzine the project has that bridge for ADH1B/ADH1C (the cytosol inhibitor result and the
agency sentence) and not for ADH4/ADH5; the very same paper's tissue experiment points away from ADH4/ADH5 toward
ADH1. For pentazocine-SULT1A3 there is no tissue result at all and the paper claims only "may play a role". Entering
ADH4, ADH5 and SULT1A3 would assert in the graph that raising each lowers the medication, which no tissue measurement
supports.

**The one-sentence quote the recommendation turns on** (that the measured tissue result points elsewhere): "hydroxyzine
aldehyde formation in human liver cytosol was significantly inhibited by 4-methylpyrazole, a specific inhibitor of
ADH1, consistent with a predominant role for ADH1B and ADH1C."

**Strongest case against.** A recombinant human enzyme acting on the medication itself is a direct measurement, not an
analogy, so it clears the no-gene-by-analogy rule; the sweeps did enter other recombinant-only rows (oxcarbazepine
CBR1/CBR3, pyridostigmine-PON2). A consistent rule could admit any recombinant-human-enzyme result on the medication
and mark it `contributing` with the in-vitro basis on the row. The cost of that rule is many weakly-grounded edges;
the cost of the recommended rule is leaving out an enzyme that may truly contribute. This is exactly the threshold
only the owner can set.

**What would settle it per candidate:** a reaction-phenotyping or tissue-fraction result giving ADH4/ADH5 or SULT1A3
a share, or an agency naming the route.

### Note on the rule the repository has not settled

QB1 and QJ1 turn on **one unsettled rule**: *does catalysis by a recombinant human enzyme on the medication, with no
measured tissue contribution and (for butorphanol) no agency naming the route, give a `clears` edge?* The repository
has admitted recombinant-only evidence in some rows (oxcarbazepine, pyridostigmine) and withheld it here, so the rule
is not yet uniform. The choice is the owner's. This pass recommends the physiology-first reading (require a tissue
contribution or an agency route; keep SULT2A1 for butorphanol as the exception to weigh, since there the SULT is at
least the only route an enzyme is named for at all).

## Recommendation, in brief (the owner rules)

- **Q7 / QJ1:** SULT2A1 gives a candidate edge, weakly - one in-vitro paper, no agency naming the route.
- **Q7 / QJ2:** if drawn, role `contributing` (the label makes oxidation the major route; sulfation is minor).
- **Q8 / QB1:** draw the line at a measured tissue contribution (or an agency naming the route); on that line
  hydroxyzine-ADH4, hydroxyzine-ADH5 and pentazocine-SULT1A3 are **off**.
- **The two should be ruled together**: QJ1 and QB1 are the same unsettled recombinant-evidence rule. If the owner
  admits recombinant-only edges, butorphanol-SULT2A1, hydroxyzine-ADH4/ADH5 and pentazocine-SULT1A3 all go on
  (`contributing`); if not, all stay off. Butorphanol-SULT2A1 is the one case to weigh separately, because it is the
  only enzyme named for any route of butorphanol.

## What stays owed (outside this pass's scope)

- Disulfiram (QG1) and the two-brand-name source test (Q3): still owed a Fable pass (the stopped pass gathered the
  material).
- The butorphanol-CYP3A4 finding (2023 AA Pharma monograph vs its own section 9.4, and the silent US label): for the
  session, a new candidate, not this pass's.

## Model record

Steps 0-5 on Fable 5.2 (`claude-fable-5-2`). Health Canada monographs and the product database read on Fable with
`read_public_page.py`; QB1 abstracts confirmed against the saved copies of 23 December. One reply stopped by a safety
classifier; content not reproduced, no finding lost. No row, config, commit or push was made. Files: this record and
its `.progress.md`; new saved pages under `data/raw/public_pages/fable_2026-12-28_q7q8/` (git-ignored).
