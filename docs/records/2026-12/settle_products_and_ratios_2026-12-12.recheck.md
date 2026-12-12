# Recheck of `settle_products_and_ratios_2026-12-12.md` after its fix (pass SETTLE-PRODUCTS)

> **What this is.** A recheck, on 12 December 2026, of the record as corrected by the fix pass (865 lines; fix log
> `settle_products_and_ratios_2026-12-12.fix.progress.md`) against the six blocking findings of its two checks
> (`settle_products_and_ratios_2026-12-12.mech.md`, B1 and B2; `settle_products_and_ratios_2026-12-12.check.md`, B1 to
> B4). For each finding: whether the record now meets it, or whether the fix log's answer holds.
>
> **Model.** Fable 5.2 (`claude-fable-5-2`), named by the system prompt, checked before any work. No model change and no
> classifier stop occurred.
>
> **It edits nothing** but this file and its log, `settle_products_and_ratios_2026-12-12.recheck.progress.md`. It rules
> nothing. Licences are not verified here.
>
> **A wording note.** "Compound" stands for the word the owner asked not to be used; file names keep it.

## 1. Result

Five of the six findings are met. One is met except for a residue: the condition the fix put on the narrowing for
complexes (substance B3, third problem) is still wider than the law allows, in two places and in the head note.

| No. | Finding | Result |
| --- | --- | --- |
| 1 | mechanical B1, row 10 | met |
| 2 | mechanical B2, rows 1 and 5 | met |
| 3 | substance B1, Hackett et al. | met |
| 4 | substance B2, Park et al. and K1 | met |
| 5 | substance B3, complexes | met in its labels, sources and the excess-member case; **one residue still blocking** (section 3) |
| 6 | substance B4, modulators | met; the fix log's answer on the owed source holds |

## 2. By finding

### Finding 1 (mechanical B1). Met.

Row 10's bullet (lines 431 to 434) now names what section 4.2 holds: Jones et al. 1998 for the transporter's loss and
Fritze et al. 2017 for extracellular serotonin under reuptake inhibition. For monoamine oxidase A it says section 4
holds "only an occupancy at a clinical dose (Sacher et al. 2011), with no size for the monoamines' rise", and that the
degree of inhibition needed before function changes "is given by no source read (section 9)". This agrees with section
4.2's table and with section 9's bullet on Green et al. 1977. Re-read: Sacher's saved abstract (`653a51b7e1a6d2c8.txt`)
gives 74 per cent occupancy and no threshold.

### Finding 2 (mechanical B2). Met.

Row 1 (lines 186 to 190) now says Thiele and Palsson 2010 and Robinson et al. 2020 "were read as abstracts, which say
nothing on gene rules, and are not relied on (section 8); their full texts were not read". Row 5 (lines 482 to 484)
says the same of Schwanhäusser et al. 2011. Both point to section 8, whose "Read and not relied on" list (lines 816 to
818) holds all three. Re-read: the three saved abstracts (`c51cfb098bc3566c.txt`, `9c4f699cbc30775a.txt`,
`a6bdb2e9838cae20.txt`); the first two say nothing on gene rules, as the line now states. No sentence of the record
still says these records were not read.

### Finding 3 (substance B1, Hackett et al. 2016). Met.

- Row 1's bullet is relabelled "Assumed in a flux study, and adequate for about half of its reactions; not an
  independent measurement of the form."
- Section 1's table, row 1, says the yeast study "assumes the same law ... is not a second source for the form".
- Section 1, "How firm this is", and section 8, "Independence", say rows 1 and 2's product form rests on one source,
  Liebermeister and Klipp 2006.
- The words "two independent sources" for rows 1 and 2 remain only in the head note, as the statement withdrawn.

Re-read in the check's saved copy (`hackett2016_pubmed_connector_PMC5414049.json`): every sentence the row quotes is
there word for word ("For all reactions, we applied a reversible Michaelis-Menten rate law that assumes random-order
enzyme mechanism and competitive binding of substrates and products"; "an extended form of the convenience kinetics
rate law"; "for 56 reactions"; "For 50% of the reactions, Michaelis-Menten kinetics explained much of the physiological
flux variation"). The source's equation 8 sums enzyme concentration times catalytic constant over isoenzymes, as the
row says.

### Finding 4 (substance B2, Park et al. 2016 and K1). Met.

- Row 2's bullet (lines 226 to 239) carries the four qualifications of the full text and the culture conditions.
- A new bullet (lines 240 to 253) keeps K1 as a conditional derivation (fixed input, one irreversible saturable
  consumer) and says in bold that it does not follow from Park et al. that a 50 per cent loss of a pool's only consumer
  has no steady state.
- The conflict with the record's reading of Kacser and Burns is stated (that reading needs e above 0.5), and the
  reconciliation is marked "an inference, not a sourced statement".
- The condition is repeated where the claim had been made without it: section 2 (lines 144 to 147), row 10 (lines 428
  to 430), section 4.2 (lines 626 to 632) and section 5, "Sized" (lines 701 to 704).

Re-read in the check's saved copy (`park2016_pubmed_connector_PMC4912430.json`): the five quoted sentences are present,
adjacent, and in the order the record gives. The directions are right: a concentration above the constant is a
saturation above one half and an elasticity e below 0.5; a saturation term can double only from below one half.

### Finding 5 (substance B3, complexes). Met, with one residue (section 3).

What is met:

- Row 7's form line says the minimum "is inferred from that law under tight binding; no source read measures the
  amount of a complex when its members change together". Section 1's table, row 7, section 5, section 8
  ("Independence") and section 9 agree. "Three independent measurements" remains only in the head note, as withdrawn.
- What McShane et al. and Ishikawa et al. measure is stated (the degradation of unpartnered subunits, for a subset),
  with the full text's 10 against 33 per cent and "other rules".
- Ishikawa's abstract sentence and the Rbg1–Tma46 result are quoted, and the reading that rest was not a tie is given.
- McShane against Taggart and Li is recorded as a disagreement, and the earlier joining of the two is withdrawn in the
  text.
- The excess-member case is derived in row 7 and added to "Sized". Recomputed here from K3's law at K = 0.001: rest
  A = 2, B = 1 gives 0.99900; A = 1, B = 1 gives 0.96887; change -0.0302. The record's -0.030 holds.
- "Not settled" (row 7 and section 7) now lists which members are held in excess at rest.

Re-read: the saved abstracts of McShane, Ishikawa, and Taggart and Li, and Ishikawa's full text in the check's saved
copy (`pages/7d55bbf2af67e605.txt.plain`). Every quotation in row 7 is there word for word. The tagged member is Rbg1
(Rbg1-TAP), which fits the reading kept as the check's inference.

The fix log's two answers under this finding hold: the remark that the fall of the tagged complex "tests no law" is
marked in the record as the check's inference; and the -0.030 value is written out with its arithmetic, with a
statement that it is not in the checks script.

### Finding 6 (substance B4, modulators). Met; the log's answer holds.

- Section 1 (table row 5 and the paragraph "For departure A1") and section 5 ("Where the draft table's product is not
  the only candidate") now give the conditional: a modulator of affinity acts on the ligand's constant; a modulator of
  efficacy multiplies the output; which a given modulator is, is per compound and not sourced. "Is not a factor on the
  output" remains only in the head note, as withdrawn; "physiological default" is gone.
- Row 5 says what was read is one abstract of a review of G protein-coupled receptors, quotes "altered binding and/or
  signaling properties", and calls the formula "the pass's own derivation".
- Row 5 says the 70 rows marked as positive allosteric modulators in `configs/curated_drug_targets.csv` all sit on
  GABA-A subunit genes, with no source read for that channel class. Recounted here in the worktree's file: 95 rows, 70
  so marked, on 14 GABR genes, 5 each.
- The source for the channel class is listed as owed in section 6 (options 4 and 7), section 7 and section 9.

On the log's answer that the channel-class source is "recorded as owed, not found": it holds. The finding asks that
such a source be listed among the works owed, and it is. The record does not claim K4 or the product for those rows.

## 3. Still blocking

**R1 (residue of substance B3, third problem). The narrowing's new condition holds for a fall of one member, not for
"any change".**

- Section 4.3 (lines 662 to 663): "A complete loss of one member of a complex, or any change of one member from a rest
  where every member is limiting. One member moves; minimum and product agree (K3)."
- Section 5, "Narrowed" (lines 695 to 696): "a complex with one member lost completely, or with one member changed from
  a rest where every member is limiting: minimum, product and sum of that one edge agree".
- The head note (line 26): "they agree only for a complete loss or a tie at rest".

From a tie, a rise of one member separates the forms as far as a fall of an excess member does. Computed here with
K3's law at K = 0.001, rest A = B = 1, A doubled: the complex changes by +0.031; the minimum gives 0; the product gives
+1; a unit-slope sum of that edge gives +1. K3's own table tests only falls from the tie ("A halved", "both halved",
"A halved, B doubled"), so it does not support "any change". Row 7's own sentence is correct as it stands ("a single
member's loss does not tell the minimum and the product apart").

This is the same kind of statement the check called false, in the list of places where the departure is said to be
small. Rises of one member occur in the study's setting wherever a regulator raises one subunit's expression.

**Fix.** In 4.3 and section 5, "any fall of one member from a rest where every member is limiting" (or "one member
lowered"), with a clause that a rise of one member from a tie gives about no change under the minimum and the full
fraction under the product (+0.03 against +1 in the example above). In the head note, "for a complete loss, or a fall
from a tie at rest". The value +0.031 is not in the checks script; say so, as the record does for -0.030.

## 4. Not blocking, seen while rechecking

- **N1. "29 needed one" (line 176).** The source says "We additionally identified 29 reactions for which
  physiologically-relevant regulation was supported". "Needed" is a little stronger than "was supported". Suggested:
  "for 29 a regulator was supported".
- **N2. The class of a pool's clearing consumer (lines 238 to 239, 703 to 704).** Park et al.'s sentence is about
  "degradative enzymes (e.g. of nucleotide catabolism)". That a pool's clearing consumer in this graph (a transporter,
  an oxidase) belongs to that class is the substance check's reading, which the record states without marking it as an
  inference. The record's conclusion (K1's condition is not shown for such consumers) does not depend on it.
- **N3. A heading stronger than its text (line 626).** "A flux that does not change is the product at work" heads a
  bullet whose body now says the reading is the record's derivation, is not the abstract's words, and conflicts with
  Park et al. for most sites. The body is right; the heading could carry "on the record's reading".
- **N4. Section 5, "Confirmed" (lines 678 to 680).** "The owner's conclusion stands on physiology and not only on
  algebra" now rests, for rows 1 and 2, on one mechanism paper whose law is derived from an assumed mechanism, and for
  rows 5 and 7 on the pass's derivations. "How firm this is" in section 1 says so; the sentence in section 5 could
  point there.
- **N5.** The checks' own non-blocking findings (mechanical N1 to N8, substance N1 to N15) remain unapplied, as the
  head note and section 9 say.

## 5. What was re-read and recomputed

- Saved abstracts (scratchpad `fable_queue_1212/SETTLE-PRODUCTS_pages/pages/`): Hackett, Park, McShane, Ishikawa,
  Taggart and Li, Christopoulos and Kenakin, Schwanhäusser, Thiele and Palsson, Robinson, Sacher, Kacser and Burns,
  Jones, Fritze (the quoted sentences).
- The substance check's saved full texts (scratchpad `check_settle_products/`): Hackett et al. 2016 (PMC5414049), Park
  et al. 2016 (PMC4912430), Ishikawa et al. 2017 (PMC5266272), around each sentence the corrected record quotes.
- Recomputed: the excess-member case (-0.0302); a rise from a tie (+0.031, new); the count of modulator rows (70 of 70
  on GABR genes).
- Not done: no new source was sought; no licence verified; the checks script was not run or edited; the full texts the
  record lists as unread in section 9 remain unread.
