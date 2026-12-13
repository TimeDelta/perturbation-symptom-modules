# Check of substance: the three corrections rows for row 9.151 (pass R9151-ROWS)

**Written 12 December 2026 on Fable 5.2 (`claude-fable-5-2`).** An independent check of
`item21_9151_corrections_rows_2026-12-12.md`, its rows file and its progress log. It tries to refute each conclusion.
It edits nothing but this file and its log (`item21_9151_corrections_rows_2026-12-12.check.progress.md`); no commit.
Existence of the works, word-for-word quotation and the dry run are the mechanical round's (Opus) and are not repeated
here, except where a re-reading was needed to judge what a source supports.

**Which model the measurements here are from.** Human-GEM v2.1.1, the held copy at
`data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/Human-GEM.yml`, read 12 December 2026. No graph was
built; nothing here is a statement about a built graph.

**What was re-read.** Through the PubMed connector on 12 December 2026, the abstracts of all eleven papers the record
cites, and of 29 further records found by four searches of my own (listed in the log). The saved UniProt rows, the
saved Kempson 2014 full text and the pinned yml were re-opened. According to PubMed, every sentence the record quotes
from an abstract is in that abstract. The connector's answers were not saved as files, so each sentence quoted below
from a paper the record did not cite is owed a word-for-word check by the mechanical round.

## Verdict

The three equations are what the owner accepted on 8 December 2026 (Nos. 14, 15 and 16), the measured, inferred and
chosen parts of row 1 are kept apart with care, and no gene is put anywhere by analogy. I found nothing that makes any
of the three corrected equations wrong. Two things are blocking for the record and the row texts as written, neither
for the equations:

1. The pinned model holds a second SLC6A12 reaction for betaine and SLC6A12 in a second reaction for GABA, at another
   ratio, and the record does not say so (B1).
2. The record's account of which second sources exist for betaine is wrong, because its search was restricted to
   coupling-ratio terms; the two-source rule for row 3 can be met by measurement where the record says it cannot (B2).

## Blocking findings

### B1. The model keeps a second statement of the same carrier at another ratio; the record's picture of what the rows deliver is incomplete

The accepted answers read "the step is carried at 3 Na+ : 2 Cl- : 1 GABA" and "at 3 Na+ : 2 Cl- : 1 betaine" (answers
to Nos. 15 and 16, section 2). The record's section 4 says "v2.1.1 already writes 3 Na+ : 2 Cl- : 1 for both, which is
the ratio the owner accepted. v2.0.1's 1:1:1 twins MAR09604 and MAR09603 are among the removals the owner ruled kept
removed, and need no row", and the notes of rows 2 and 3 name only those removed twins and Reactome 352029 as the other
statements of the step.

Read from the pinned v2.1.1 yml on 12 December 2026:

| reaction | equation | lower bound | gene rule | rxnFrom |
|---|---|---|---|---|
| MAR08889, "transport of betaine (cytosol to extracellular)" | `betaine[e] + 2 Na+[e] -> betaine[c] + 2 Na+[c]` | 0 | ENSG00000111181 (SLC6A12) alone | HMRdatabase |
| MAR04691, "transport of 4-aminobutyrate (cytosol to extracellular)" | `GABA[e] + 2 Na+[e] -> GABA[c] + 2 Na+[c]` | 0 | ENSG00000010379 or ENSG00000111181 or ENSG00000132164 or ENSG00000157103 (SLC6A13, SLC6A12, SLC6A11, SLC6A1) | HMRdatabase |

Neither has a row on the branch's table. The earlier records name them once each, as reactions that upstream's pull
request 1177 merges into MAR09873 and MAR09613 (the transmitter record, line 1759; the answer to No. 12, section 5);
1177 is in no release and the pin is v2.1.1 as tagged, so both are in the model the rows are applied to.

What follows. With rows 2 and 3 built, the pinned model states betaine uptake by SLC6A12 twice, at 3 Na+ : 2 Cl- and
at 2 Na+ with no chloride, and GABA uptake by SLC6A12 twice, at 3 Na+ : 2 Cl- and at 2 Na+ with no chloride. That is
the fault the answer to No. 15 argued against in its own words ("One carrier with one binding cycle does not take one
chloride with GABA and two with betaine"; "the false difference the uniform-method rule warns against"), now inside
Human-GEM itself and not only between Human-GEM and Reactome. It is the same kind of doubled statement as No. 17, for
the same gene, and it is in none of the record's lists: not in section 7 ("Open and not settled"), not in the rows'
"OPEN" clauses, not in the questions of section 9. Section 7 names MAR04691 only as a GAT1 to GAT3 reaction and does
not say its rule holds SLC6A12.

What is not affected: the two rows' equations and direction (both twins are already one-way inward, so the direction
rows make the pair consistent on direction), and the dry run's "changes no other reaction".

Asked of the record: a paragraph in section 4 or 7 giving the two reactions as above; a clause on rows 2 and 3 naming
MAR04691 and MAR08889 as further statements of the step for the same gene, not settled by the row; and a question to
the owner (whether SLC6A12 is taken off MAR04691's rule and MAR08889 is removed, kept, or left as pinned until
upstream's merge is in a release). Each is its own decision, and taking SLC6A12 off a rule is a `reaction_gene_rule`
row that needs its own two sources. No source read here says SLC6A12 carries either substrate with two sodium and no
chloride; I did not look for one.

### B2. "No measurement on BGT1 beyond these two" is not true of betaine transport; the search behind it was a coupling-ratio search

The record, section 4, betaine: "One measurement of betaine transport (Matskevitch 1999, dog) ... second sources tried:
the PubMed search of section 6.1 (no measurement on BGT1 beyond these two), Kempson 2014 (no ratio)." Row 3,
`source_1`: "The one measurement of betaine transport by BGT1 read; there is none on the human protein". The search of
section 6.1 required one of "stoichiometry", "coupling ratio" or "charge flux", so it could only find papers that
report a ratio. My search without that restriction (67 records; the first 40 listed, 14 abstracts read) and one for
the cloning papers found, according to PubMed:

- López-Corcuera et al. 1992, J Biol Chem 267:17491, PMID 1517200 (no DOI in the record), abstract; the mouse
  orthologue, there named GAT2, in oocytes, the Nelson laboratory: "GAT2 transports betaine with a Km of about 200
  microM". A measurement of betaine transport by the carrier in a second species and a second laboratory.
- Forlani et al. 2001, Biochim Biophys Acta 1538:172, PMID 11336788
  ([DOI](https://doi.org/10.1016/s0167-4889(00)00144-0)), abstract; the dog transporter in oocytes, a third
  laboratory: "a transport-associated current, seen upon addition of betaine or GABA"; "The transport-associated
  current is strictly dependent on the presence of Na(+)."
- Moeckel et al. 1997, Am J Physiol 272:F100, PMID 9039055
  ([DOI](https://doi.org/10.1152/ajprenal.1997.272.1.F100)), abstract; rat medullary tubules, native tissue: "The
  removal of Na+ and Cl- reduced betaine uptake in the outer medullary tubules by 86% and 82%, respectively." The
  carrier is identified there by function and by mRNA, not isolated.
- Völkl and Lang 2001, Pflugers Arch 442:136, PMID 11374061 ([DOI](https://doi.org/10.1007/s004240000503)), abstract
  (a correction to the article is noted in PubMed, unread); mouse perfused proximal tubule: the betaine-induced
  depolarization "was virtually abolished in the absence of extracellular Na+ and blunted in the absence of
  extracellular Cl-"; and, of BGT-1, "Cl- may be transported together with Na+ and organic substrate but it is not an
  obligatory substrate". The last sentence is the authors' summary of earlier work and belongs with the chloride
  disagreement the rows record.
- On the human protein, for GABA: Borden et al. 1995, J Neurochem 64:977, PMID 7861179
  ([DOI](https://doi.org/10.1046/j.1471-4159.1995.64030977.x)), abstract, a second human clone in mammalian cells:
  "The osmolyte betaine is approximately 25-fold weaker than GABA, displaying an IC50 of approximately 1 mM"; and
  Ruiz-Tachiquín et al. 2002, J Neurosci Res 69:125, PMID 12111824 ([DOI](https://doi.org/10.1002/jnr.10258)),
  abstract, human astrocytoma cells: "The uptake of [(3)H]GABA was dependent on both extracellular Na(+) and Cl(-)
  ions". Neither abstract gives a ratio.

What this changes and what it does not.

- For row 3's *transport and inward direction*, the two-source rule ("Manual curation takes more than one source where
  possible") can be met by measurements on betaine itself in two or three laboratories and two or three species,
  without the inference from GABA. The record says it cannot. That part of section 4 and of row 3's `source_1` and
  `source_2` is to be rewritten once those abstracts are read by the pass; I read abstracts only, and the rows should
  not cite them on this check's word.
- For the *ratio*, the record's narrower statement survives as far as I read: none of the abstracts above gives a
  ratio, so Matskevitch 1999 remains the one ratio measured with betaine and Rasola 1995 the one ratio reported on the
  human protein. The sentences should say "coupling ratio" where they now say "measurement".
- "There is none on the human protein" (row 3) and "The only measurement read on the human protein" (row 2, section
  4) should be bounded the same way. The first is stated as a fact about the literature and rests on a search that
  could not have found one. On betaine transport by the human protein I found only inhibition (Rasola 1995, Borden
  1995), which is not transport, so the statement may well be true; it is not shown.
- The 8 December answer's sentence "A PubMed search for further measurements of BGT1's coupling found none" is about
  coupling and stands; the record's widening of it does not.

## Non-blocking findings

### N1. Section 6.1: "driven inward more strongly, not less" does not follow from the answer's own numbers

On the figures the answer used (sodium and chloride each 12-fold, -65 mV; at 37 °C the factor per charge is
exp(65/26.7) = 11.4): 3:2:1 with net charge +1 gives 12³ × 12² × 11.4 ≈ 2.8 × 10⁶; 3:1:1 with net charge +2 gives
12³ × 12 × 11.4² ≈ 2.7 × 10⁶. About equal. Dropping a chloride loses the chloride ratio and gains one voltage factor,
so "more strongly" holds only where the chloride ratio is below about 11. The conclusion the sentence serves, that the
direction does not depend on the chloride count, holds either way (both above 10⁵). The clause should read "about as
strongly".

### N2. The chloride figure in the arithmetic is a neuronal one, and BGT1 is not mainly a neuronal carrier

The arithmetic is flagged as the answer's own and not a source, which is right. Its 12-fold chloride gradient is the
figure for a mature neuron. The answer to No. 15 itself places the protein in liver, kidney and leptomeninges, where
cytosolic chloride is higher; no value was sourced for those cells. With a ratio of 3 the 3:2:1 gradient is about
1.8 × 10⁵, and with no chloride gradient at all about 2 × 10⁴, so "inward in a living cell" survives. The rows' "about
12^6" is to be read as an upper figure for one cell type, and would be better stated as a range or dropped in favour of
N3's source.

### N3. A source the record read speaks to the direction, and the record does not quote it

The record says "No source read measured that reverse transport is absent" and rests the one-way arrow on uptake
having been what was measured, on two curated readings and on the arithmetic. According to PubMed, Eskandari, Willford
and Anderson 2017 (PMID 28828607, [DOI](https://doi.org/10.1007/978-3-319-55769-4_5)), abstract, which the record
cites for the chloride count, also says: "we propose that the GABA transporters mediate GABA uptake under most
physiological conditions. Transporter-mediated GABA release likely takes place under pathophysiological or extreme
physiological conditions." And Willford et al. 2015 (PMID 25824654,
[DOI](https://doi.org/10.1007/s00232-015-9797-6)), abstract: "Voltage-clamped GAT1-expressing oocytes were internally
loaded with GABA, and the reversal potential (V rev) of the transporter-mediated current was recorded".

Both ways this bears on the rows. It is a source-level statement for inward as the physiological direction of the
family, which the rows lack. It is also a statement, with a measurement on GAT1, that the family's carriers do run
backward under set conditions; nothing was measured on BGT1. So the one-way arrow is a choice of the physiological
direction over the thermodynamically complete form, and for a model of perturbed states that choice is worth one
sentence of justification on the rows, in the terms of CLAUDE.md's first modelling rule. The grounds are there: UniProt
and Reactome write it so, and the model's other statements of these carriers (MAR09613, MAR04691, MAR08889) are all
one-way inward, so the rows make the family uniform. The review is of undetermined peer review, so it is cited beside
the journal paper, as the record already does.

Two smaller points on the same evidence. UniProt's direction on the GABA line carries
"Evidence={ECO:0000305|PubMed:7589472}", a curator's inference from Rasola 1995, and on the betaine line
ECO:0000250, by similarity; the record gives the evidence of the reaction lines and not of the direction. And on betaine
leaving cells: according to PubMed, in rat liver cells swelling releases betaine (Weik et al. 1998, PMID 9462659,
[DOI](https://doi.org/10.1002/hep.510270235)), and in stellate cells the efflux is "4,
4'-diisothiocyanatostilbene-2,2'-disulphonic acid-sensitive" (Peters-Regehr et al. 1999, PMID 9862864,
[DOI](https://doi.org/10.1002/hep.510290111)), which points to an anion pathway and not to the carrier in reverse.
Abstracts only; a lead for row 3's direction, not a finding.

### N4. How Rasola 1995 obtained its ratio is not in the abstract, and the rows call it a measurement

The abstract says "Functional studies reveal ... a coupling to Na+ and Cl- with a stoichiometry 3 Na+:2 Cl-:1 GABA"
and nothing on method. Whether the ratio comes from flux ratios, from currents, or from the shape of ion-activation
curves is not known from what was read. The record is open that the full text is unread and lists it as owed. Two
consequences it does not draw:

- "The only measurement read on the human protein; what it measured is uptake" (row 2) should say that the method of
  the ratio is not stated in the abstract.
- The uniform-method rule. The model will hold BGT1 at 3 Na+ : 2 Cl- (a 1995 report, method unknown, human), GAT1 to
  GAT3 at 2 Na+ : 1 Cl- (MAR09613), and the same genes at 2 Na+ with no chloride (MAR04691, MAR08889), while the one
  laboratory that measured more than one family member by one method puts them all at 3:1:1. A difference in ratio
  between these nodes is, on what has been read, method-dependent and not to be read as physiology. The record's
  section 6.1 sees the tension and sends it to the owner; it should name the rule, since the rule tells the owner what
  the default is while the question is open.

I asked the publisher's page for Rasola 1995 through `experiments/read_public_page.py` on 12 December 2026
(15:56:40 UTC): the DOI redirects to `febs.onlinelibrary.wiley.com`, which answered HTTP 403, reported by the reader as
a refusal. Respected; nothing was read through a mirror. The 8 December answer says the publisher's page was "never
requested", so this is the first attempt on record. Routes left: the owner's library copy, or the owner opening
`https://doi.org/10.1016/0014-5793(95)01052-g`. Since question 1 of section 9 turns on this paper, the refusal belongs
in the record's reading notes.

### N5. Row 1, `source_1`: what Gomes 1999 shows for 5-HTP, stated a little more strongly than the abstract allows

- The record's heading for the two papers is "that 5-HTP is carried by the sodium-independent L-type system". In the
  abstract the sodium test is of L-DOPA uptake only ("Uptake of (250 microM) L-DOPA in the absence of sodium ..."). The
  row's cell quotes it exactly so, with "L-DOPA uptake without sodium". Sodium independence of 5-HTP uptake is the
  authors' conclusion by way of the shared carrier, and neither Gomes 1999 nor Neels 2008 measured it for 5-HTP. The
  row's closing clause "neither uses ATP or sodium to explain the uptake" is fair; the section heading should match it.
- Section 6.2 says the Km sentence "makes the first substrate source a direct one". The abstract's stated aim is "to
  define the type of inhibition produced by L-5-hydroxytryptophan", so read alone the sentence leaves open whether
  the 5-HTP value is of its own uptake. A paper of the same laboratory a year earlier settles the reading in the
  record's favour without being independent: according to PubMed, Gomes et al. 1998, Int J Biochem Cell Biol 30:243,
  PMID 9608678 ([DOI](https://doi.org/10.1016/s1357-2725(97)00115-5)), abstract, opossum kidney cells: "Vmax values
  ... for L-5-HTP uptake are identical in the absence (11.2) and the presence of 250 microM L-DOPA"; "L-DOPA and
  L-5-HTP share the same transporter(s)". It should be on the row as a source tried (same laboratory, another species
  and tissue, so not a third laboratory).
- "Two laboratories" holds: Porto and Groningen.
- A reason the row is right to rest on uptake and not on competition, worth one clause: for 5-HTP, binding to a
  carrier has been shown not to imply transport. According to PubMed, at the proton-coupled carrier PAT1 (SLC36A1)
  5-hydroxytryptophan is among "the nontransported inhibitors" (Anderson et al. 2010, PMID 19789362,
  [DOI](https://doi.org/10.1124/jpet.109.159822)) and evoked no current (Frølund et al. 2010, PMID 20880398,
  [DOI](https://doi.org/10.1111/j.1476-5381.2010.00888.x)). Abstracts only.

### N6. Row 1: the form, read against the modelling rules

- *No gene by analogy.* Kept. The pinned rule is empty and stays empty; the note says why. I found no source naming a
  gene for 5-HTP transport either: my search of 5-hydroxytryptophan with LAT1, SLC7A5, "L-type amino acid
  transporter" or "system L" returned three records, one of them Gomes 1999, the others not on 5-HTP transport. A lead
  that does not change this: according to PubMed, Sampedro-Núñez et al. 2020 (PMID 33066332,
  [DOI](https://doi.org/10.3390/cancers12102968)), abstract, "LAT-1 was stably silenced using specific shRNA in the
  human NET BON cell line", so the cells of Neels 2008 hold LAT1. That supports the record's stated inference about
  which carrier is in those cells; it does not name a gene for 5-HTP, and putting one on the reaction from it would be
  the analogy the rule forbids.
- *The form rests on the same analogy the gene is refused on.* The exchange stoichiometry is LAT1's and LAT2's, the
  written form is L-dopa's (MAR06859), and the record says in so many words that the form "rests on the inference that
  the carrier in those cells is LAT1". The owner's rule is about genes, the owner accepted the form, and the record
  asks for that reading to be confirmed (section 9, question 4). Nothing to correct; the question is the right one to
  ask, and it should be asked before the row is built and not after.
- *One carrier, two directions.* With the row built, the model writes this carrier one-way inward for L-dopa
  (MAR06859) and reversible for 5-HTP. The record states this as a choice. Under the reasoning the answer to No. 15
  used for BGT1 it is a difference between two nodes that no source measured, and it deserves its own line in question
  4, with the alternative of making the new row one-way as its pattern is. I do not say which is closer to physiology:
  Meier 2002's abstract supports both ways ("the efflux selectivity range resembles that of influx"), which speaks for
  the reversible arrow and against MAR06859's, not against the row.
- *Leucine as the partner.* A choice, stated as one. In a graph it puts an edge between 5-HTP and leucine that no
  source measured; the answer said so on 8 December ("one reaction with one named partner stands in for that").
  Nothing to add.
- *The unsupported ATP-driven form.* The ground given, that the vesicular monoamine transporters' UniProt rows do not
  name 5-HTP, shows absence from two curated rows and is fairly worded as "no source read supports". Context only: the
  pinned model holds the same shape for GABA with a vesicular gene (MAR07738, `3 GABA[c] + ATP + H2O -> 3 GABA[e] + ADP
  + H+ + Pi`, ENSG00000101438), so the pinned form is HMR's pattern for vesicular release, which fits the record's
  reading of where it came from.

### N7. Yamamoto and Newsholme 2000

Handled correctly: named, not counted, with the reason. The authors do write "5-hydroxytryptophan (5-HTP) uptake
(-29%, p < 0.01) into the synaptosomes", which the row quotes; that the quantity may be content and not transport is
the round-3 check's reading of the later sentences, and the row presents it as "may". No change asked.

### N8. Reading and source rules

- *Europe PMC, three HTTP 500 answers.* Treated as transient, listed to be asked again, nothing read through a mirror:
  as CLAUDE.md asks. I asked the connector for PMC125871 again during this check: "PMC sent no full text", as the
  record says.
- *Simmons-Willis 2002 has a PMC copy that was not requested* (section 11). The row's `source_2` rests on two
  abstracts, and this one was a request away through a permitted route. It would also show whether its leucine
  trans-stimulation is of LAT1, LAT2 or both, which is the one place a source speaks to leucine as a partner on this
  carrier. Owed with the other full texts; it could have been done in the pass.
- *Reactome's licence* is stated as unverified on both rows, and the 8 December answers file (its header table) gives
  the routes tried and the address for the owner. Reactome is used on the rows as a curated reading and not as a
  source the equations rest on. Consistent with "A licence is verified".
- *Licences and bibliography entries* for Babu 2003, Eskandari 2017 and Willford 2015 are handed to Opus, as the
  Models rules ask. If the record takes up B2 and N3 to N5, the same is owed for López-Corcuera 1992, Forlani 2001,
  Moeckel 1997, Völkl and Lang 2001, Borden 1995, Ruiz-Tachiquín 2002 and Gomes 1998.
- *Undetermined peer review.* Eskandari 2017 is cited beside Willford 2015 in section 6.1 and on row 2. On row 3 the
  note cites "Eskandari et al. 2017 ... measured on GAT1 and GAT3" without Willford 2015 beside it; the rule ("never
  cited alone") is met only through the cross-reference to row 2's note. Naming Willford 2015 on row 3 too would meet
  it on the row itself.

### N9. Section 8, the status cell

The arithmetic holds: the row is 18,992 characters in this worktree, each of the three fragments occurs once, and
with the three replacements and a 16-character date it is 18,992 again. One point of substance: replacement 3 adds
"Rasola 1995 in full" to the owed list. That is the pass's proposal of a new owed item and not a repetition of a
recorded ruling, so by the Pushing rule it is shown to the owner with the rest before it is written. If B1 is taken up,
the cell's "open" list gains the two twin reactions, and the row has 8 characters of room; the record should say where
that text would go.

### N10. Small points

- Row 2 cites the direction by RHEA:70732 in `source_2` and the reaction by RHEA:70731 in the note. Both are right
  (the second is Rhea's directional id for the first); a reader may take it for a slip, and "(RHEA:70731, direction
  RHEA:70732)" would prevent that.
- Section 6.1 on MAR09613: "Willford 2015 measured exactly those carriers". The abstract names GAT1 and GAT3;
  MAR09613's rule also holds SLC6A13 (GAT2), which the abstract does not say was measured. "Two of those three
  carriers."
- The 8 December answer's sentence that MAR09613 at 2 Na+ : 1 Cl- "reverses far more easily" is weakened by the same
  review; the record notes the bearing on MAR09613 and need not repeat it.

## What the check could not refute

- That each of the three corrected equations is the one the owner accepted, written correctly for the branch's reader.
- That no source read names a gene for 5-HTP on a plasma-membrane carrier.
- That 5-HTP uptake by a BCH-sensitive, L-type system was measured in two laboratories (Gomes 1999, with Gomes 1998
  behind its reading; Neels 2008).
- That the exchange mechanism of LAT1 and LAT2 was measured in two laboratories, neither with 5-HTP.
- That uptake and inward current are what was measured for BGT1 with GABA and with betaine, and that no abstract read
  reports BGT1 running in reverse.
- That the chloride count for BGT1 is disputed and that the rows do not depend on it.
- That Kempson 2014 gives no ratio (the saved full text holds none of "stoichiometry", "coupling", "electrogenic" or
  "efflux").

## Sources this check read that the record did not

All abstracts, through the PubMed connector, 12 December 2026; none saved as a file by this check. PMIDs 1517200,
11336788, 9039055, 11374061, 7861179, 12111824, 9608678, 19789362, 20880398, 33066332, 9462659, 9862864, quoted above;
and, read and not relied on, 8764991, 11070414, 15187410, 15467183, 11598501, 8872956, 7862636, 10027932, 24988527,
31776959, 12223209, 27694174, 24008184, 32501000, 19900542, 9211357, 1082812. One page request through
`experiments/read_public_page.py`: Rasola 1995 at its DOI, refused (HTTP 403 at `febs.onlinelibrary.wiley.com`).
No page read carried text addressed to an AI assistant. No permission request was made or left unanswered. This file
does not use the word CLAUDE.md asks replies and briefs to avoid.
