<!-- A record: corrected by a dated addition, not by an edit. -->

# Progress log: applying the blocking findings of the checks to `settle_loops_reversal_and_sign_2026-12-12.md`

Pass FIX-SETTLE-LOOPS, 12 December 2026. Research, run on Fable 5.2 (`claude-fable-5-2`). It applies the one blocking
finding of the mechanical check (`.mech.md`, B1) and the four of the substance check (`.check.md`, B1 to B4) to the
record, as dated additions (the record's header rule). It edits only the record; no commit is made.

## Step 1 (start)

Read: the record (878 lines, at `cef1675e`), `.check.md`, the summary of `.mech.md`. Model named in the system prompt:
Fable 5.2. Next: verify the BRENDA row and read `brenda_enzyme_regulation.py` for where its edges land.

## Step 2. The BRENDA row (mechanical B1)

Read: `configs/brenda_metabolite_enzyme_regulation.csv` at the working tree, at `551e61aa` and at `origin/main`
(`7b93828f`). Line 3972 is `MAM03101,P07101,inhibits,-1.0,3,1.14.16.2,3,...,L-tyrosine` in all three; line 3754 is
L-phenylalanine `inhibits` P07101; 15 rows on P07101 in all, 11 of them `inhibits`. The finding holds. Read
`mechanistic_pathway_learning/graph/brenda_enzyme_regulation.py` (docstring and loader): rows become
metabolite-to-enzyme edges, one per pair, from the cytosolic copy of the metabolite, "at sign alone"; the table's
columns hold no constant. Decision 9.167 (row read): the constant K "(Km, Ka or Ki)" is BRENDA's, by an extraction
written since 21 November 2026 that waits on the owner's copy of the release. So what is missing is the constant, and
the edge lands on the enzyme's protein node, not on the reaction nodes `MAR06728` and `MAR08537`. Next: re-read the
GABA transporter sources.

## Step 3. Sources re-read in the pass's saved copies (substance B1, B3, B4)

Pass folder `.../scratchpad/fable_queue_1212/SETTLE-LOOPS_pages/`.

- Savtchenko et al. 2015, full text `1f8c1b8867f70933.txt`: both sentences of the check's B1 are there, word for
  word ("astroglial release of GABA through GAT-3 has been suggested", with reference marks 18, 19, 20; "GABA
  transporters in neurons and astrocytes operate close to their equilibrium potential and therefore can reverse with
  depolarization").
- Wu, Wang and Richerson 2001, abstract `5cd5fff40c285407.txt`: "GAT-1" does not occur (0 matches). Present: "The leak
  current increased slowly over 4 d of treatment with 100 microm vigabatrin", "In untreated cells, carrier-mediated
  GABA efflux did not occur spontaneously but was induced by an increase in [K(+)]\(o) from 3 to as little as 6 mm",
  and that blocking glutamic acid decarboxylase "decreased the leak current that was induced by vigabatrin by 47%".
- Novak and Tyson 2008, full text `pubmed_fulltext_PMC2796343_novak_tyson_2008.json.txt`: "Estimating the time delay
  for transcription and translation to be about 20 min, we predict that, in order for the negative feedback loop to
  oscillate, the time scale for protein degradation must be < 10 min and the time scale for protein synthesis must be
  even shorter"; and, of their Figure 2f, the turnover rates of nuclear mRNA and cytoplasmic protein "must be properly
  balanced". The first is a prediction of their model at "modest" nonlinearity (p = 2, Kd/Km = 10), not a measurement.
- Fornasiero et al. 2018 `9706a1ae55a0e3c1.txt`: "a median lifetime of 8.12 days and an average of 10.7 days", of
  "the proteome". Schwanhausser et al. 2011, abstract `4a1372a314e7efd5.txt`: no numbers; full text still not read.
- Park et al. 2016, full text `pubmed_fulltext_PMC4912430_park_2016.json.txt`: the 0.3 kJ/mol and "roughly 10 to 9"
  figures follow "According to a standard textbook" and are followed by "Indeed, the actual situation in cells is
  different from the current textbook description. The free energy drop over this six reaction sequence is not 1.7
  kJ/mol but instead at least 6-fold higher (11.4 – 24.2 kJ/mol) (Fig. 4b), with only the triose phosphate isomerase
  step having a drop less than 2 kJ/mol in all organisms". The check's B4 (3) holds. No fraction of reactions near or
  far from equilibrium is given.
- The check's tests: `.../scratchpad/CHECK-SETTLE-LOOPS/scope_checks_output.txt` read (T1 527 and 166; T2 unstable past
  edge weight 2; T3; T4 189 of 20,000, 177 changed by rates).

Next: the three abstracts the check read through the PubMed connector, read again.

## Step 4. Abstracts read through the PubMed connector (substance B1)

According to PubMed: Heja et al. 2009 (PMID 19777062, https://doi.org/10.1371/journal.pone.0007153), Heja et al. 2012
(PMID 22420899, https://doi.org/10.1186/1741-7007-10-26), Kersante et al. 2013 (PMID 23381899,
https://doi.org/10.1113/jphysiol.2012.246298). The sentences used are saved in the scratchpad,
`.../scratchpad/FIX-SETTLE-LOOPS/pubmed_abstracts_fix_pass.md` (SHA-256 `3ae85beaf239...`). They agree with what the
check quoted. Heja 2009 names no subtype; Heja 2012 names "GAT-2 or GAT-3"; Kersante shows GAT-3 uptake under
K(+)-evoked activity. Also read in Savtchenko's full text: SKF89976A is called "the GAT-1 inhibitor" (so the check's
"which no source read states" is slightly too strong: one source read does call the antagonist GAT-1's, and the
record now says the identification rests on two sources put together); and its sentence that transporters are near
equilibrium at baseline cites the first laboratory's review, which the record's table now says. Gene rules read on
the pinned v2.1.1 `Human-GEM.yml` and `genes.tsv` of the held copy: `MAR04691` SLC6A13 or SLC6A12 or SLC6A11 or
SLC6A1; `MAR09613` SLC6A13 or SLC6A11 or SLC6A1.

## Step 5. Tests and a derivation

- The check's `scope_checks.py` run again; output identical to `scope_checks_output.txt`.
- B4 (2): the size argument written out (y = (s - rho p)/(1 - rho) - 1 for mass action; with the substrate gone the
  depth below -1 is rho p/(1 - rho); for a saturable one-site step the reverse flux is larger by
  (1 + a + b)/(1 + p b)). Script and output: `.../scratchpad/FIX-SETTLE-LOOPS/back_flux_bound.py`,
  `back_flux_bound_output.txt`. It is in the scratchpad and not in the record's folder, because this pass was told
  to edit only the record; a session that wants it kept moves it beside `derivation_checks.py`.

## Step 6. The record edited: additions only (354 lines added, none removed or changed)

Applied by `.../scratchpad/FIX-SETTLE-LOOPS/apply.py` from `blocks.py`, each block placed after a uniquely matched
line; the script asserted that every original line survives in order. One row of the new table in 4.3 (c) was
corrected afterwards by a uniquely anchored replacement (GAT-3 uptake: two conditions, not both "evoked activity").
Each introduced quotation (27 fragments) was checked to be word for word in a saved copy or repository file.

| Finding | Fixed in the record | Where |
| --- | --- | --- |
| mechanical B1 (BRENDA tyrosine row) | yes | additions to 5.4, 5.6, section 0 (Q5 cell), S4 in 6.4, question 9 in 6.5. Says the row exists (line 3972), that it lands on the enzyme's protein node and not on the reaction, that the constant is missing (9.167's extraction), and records the phenylalanine row against Fernstrom's sentence as a disagreement not settled. |
| substance B1 (GAT-3; Wu 2001) | yes | additions to 4.3 (c), V1 and V2 in 6.3, question 3 in 6.5, section 0 (Q6 cell), section 8 (works 31 to 33). A table of which carrier each source names for which step; the 4-day and untreated-cell conditions; question 3 restated, "On SLC6A1 alone, as the sources name?" withdrawn. |
| substance B2 (loops share nodes; R1; direction) | yes | additions to 3.1, 3.5, section 0 (Q21 cells), R1, R2 and R6 in 6.2, question 5, section 7 item 7. R1 restated as the spectrum of D (J - I) on strongly connected components at equal and sourced rate sets. |
| substance B3 ("thousands"; R3) | yes | additions to 3.2, 3.5, R3 and R4 in 6.2, question 5. The figure withdrawn for loop proteins; Novak and Tyson's sentence quoted and marked a model prediction; the 27 ratio marked as two systems. |
| substance B4 (reversal) | yes | additions to 4.2 (four items, with the size derivation and table), 4.3 (e), 4.4, V3 and V4 in 6.3, question 2, section 0 (Q6 cell). |

## Answered here and not fixed in the record

- **B3, "No half-life was sourced for any protein of the oscillators".** Not sourced by this pass either. The task
  was to apply the findings; sourcing half-lives of PER, CRY, IkB and Mdm2, and reading Schwanhausser's full text,
  is a new literature step. The record now says both are owed and not settled.
- **B4 (1), pool changes under gene loss.** Likewise not sourced; recorded as not settled.
- **B2, T2 and T4 as physiology.** The record reports them as test values of the model's wiring and does not claim
  the v5 graph has such weights; whether the real two-substrate kinetics would be unstable was not examined.
- **The twenty non-blocking findings** were outside this pass, except two the additions touch in passing: rho at
  -25 kJ/mol (0.00006) and the solver remark's scope.
- **Section 1's "30 works"** is left as written; the addition in section 8 gives the new count (33, 27 abstracts).

## Citations and quotations

No citation or quotation of the original text was changed. Added: three works (31 to 33) and quotations from works
4, 5, 6, 15 and 18 and from the three new abstracts. Not done here: bib entries, licences, and the Opus recheck of
the new quotations. No commit was made. No reply was stopped by a classifier and the model did not change.

Finished, 12 December 2026.
