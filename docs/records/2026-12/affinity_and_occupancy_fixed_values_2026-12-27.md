# Affinity and occupancy: what stands in place of a learned value (Fable pass for decision 9.191)

Class: record. Recorded 27 December 2026. Append only.

> **STOPPED AT A MODEL FALLBACK, NOT FINISHED.** The pass ran on Fable 5.2 through the repository reads, the GtoPdb
> refusal and the block (c) computation, and then the session's model changed to Opus 5 mid-pass. Under `CLAUDE.md`,
> "Models", a research step whose model falls back from Fable "is stopped and reported, not finished on the fallback
> model", so **no recommendation for any of the three blocks was written, and none should be read into what follows**.
> What is below the line was gathered or computed ON FABLE and is on disk; the only text written after the fallback is
> this banner and the stop entries in the progress log, which state facts about the pass rather than about the
> physiology. A restarted Fable pass reads this file, the progress log and the saved files first and continues from
> the last logged step. The session may wish to rename this file to say so, as it did for
> `docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27.written_after_fallback_to_opus48.md`.

**Filing note.** This is a Fable pass (Fable 5.2) for decision 9.191, started 27 December 2026 on the repository at
`3eb2d8f4`. The owner, asked whether each block the session placed under the ruling stays at its start value,
answered "Put each to a fable pass please". This pass takes three blocks, all about affinity and occupancy, and asks
of each: if the value is no longer learned from the labels, what does the physiology lose, and what stands in its
place (a sourced point value, a sourced range propagated through the calculation, or keeping it learned). The blocks
are (a) amendment item 37g's affinities other than HTR1A, (b) D2's headroom of 8.1 with bounds 3.8 and 11.5, and (c)
amendment item 37h's per-pair offset. **Status: IN PROGRESS; this line is replaced when the pass finishes.** The
progress log is `affinity_and_occupancy_fixed_values_2026-12-27.progress.md` beside this file. Nothing here is ruled;
each recommendation is the owner's to take one by one.

Every claim below is a quotation from a source with its address, saved copy and SHA-256, a reading of the repository
with path:line and a short quotation, a computation with its inputs shown, or marked "needs further sourcing".

## What was gathered on Fable before the stop

Everything in this section was read or computed on Fable 5.2 on 27 December 2026. It is inputs for a restarted Fable
pass, not findings: no block has a recommendation, and nothing here is appraised.

### Repository readings (path:line, exact quotations)

- `docs/open_decisions.md:301` (row 9.191) places under the ruling "amendment item 37g's clamped affinities, 37h's
  learned occupancy share" and leaves "the rest of the exception list" open; it names HTR1A as one of the three
  blocks it could not place, "whose clamp item 37g widened to 0.2 to 9 nM 'to span the dispute'".
- `docs/open_decisions.md:280` (row 9.170): "A parameter outside the set stays at the value it starts from, its
  sourced value where one is sourced", and the owner's ground, "the no-learned-per-edge rule is about params that
  would apply to almost all edges."
- `docs/preregistration.md:3255` on (item 37g): the affinities are "learned from the first build, inside their
  clamps, and no two-build screen is run", "each initialised at the midpoint of its range, which makes the midpoint a
  starting point and not a claim"; and for (b), "a headroom of 8.1 with bounds 3.8 and 11.5 from the pooled human
  depletion studies, the lower bound soft because the depletion behind it was incomplete", with the owner's
  justification quoted there, "make the D2 bound soft since it's depletion was incomplete", and the item's own reason
  for the asymmetry, "since incomplete depletion biases a measured occupancy downwards and so weakens the floor it
  implies and not the ceiling."
- `docs/preregistration.md:3294` on (item 37h): "a pair with no sourced value starts at the median of the sourced
  pairs of its class in log space, with a per-pair offset shrunk toward the class value and a soft clamp to the
  class's sourced range whose strength is set by the evidence prior", class being "the GtoPdb family of the protein,
  pinned release, crossed with the pair's mode of action", with the k = 3 back-off and "never below mode"; and "The
  fallback is not used for receptor ligands at all".
- `docs/item37_rulings_draft_2026-11-13.md:584-586`: "of the 431 receptor proteins in v5, 83 have a sourced or thin
  affinity and **45 of those carry a GtoPdb range** (35 class A and 9 class C GPCRs and one Cys-loop receptor; 32 are
  drug targets)". At `:577` the draft states why a midpoint is a construction: "GtoPdb gives no median for the
  receptors that matter (D1-D5, 5-HT1A, 5-HT1B, 5-HT2A, M1-M4 carry ranges only), so a midpoint there is the
  session's construction and is recorded as such under the modelling rule." At `:605-607` the counting note: "20
  parameters is 0.005 per cent of the nominal 405,908 [...] the reason to prefer a fixed value is that a free
  parameter can absorb error from elsewhere in the model and hide it, which the bounds limit but do not prevent."
  At `:698-708` the D2 passage, and at `:951-963` the AMPT incompleteness and the softening of the floor.
- `docs/records/2026-11/item37g_pass_check_2026-11-28.md` (the Fable check of 28 November 2026, which re-derived the
  ranges from the release file): "182 agonist pKi/pKd ranges on 104 targets", "**169 of the 182 ranges rest on GtoPdb
  alone.** The rows say so and name what to try; nothing was tried for them, by the pass or here", "13 pairs have
  ChEMBL, a second curation of overlapping papers, not an independent measurement". On D2: row 380 "D2 occupancy 11%,
  headroom 8.1 | **holds** | Verbatim in the abstract; (1-0.11)/0.11 = 8.09. Full text still not held"; rows 381 and
  382 hold the 3.8 and 11.5 arithmetic with the note "That Laruelle 1997 sets the 21% remains an inference" and
  "Attribution remains an inference"; and under second sources, "D2 occupancy: one source in the strict sense (the
  meta-analysis); the primary abstracts are its probable inputs." Also, for (a)'s dispersion question, the check's
  HTR1A correction: "Human recombinant [3H]8-OH-DPAT binding is 18 values [...] 0.62-9.5 nM, median 1.55; one inside
  GtoPdb's 0.2-0.794 nM".

### The GtoPdb refusal (block (a)'s direct route)

`https://www.guidetopharmacology.org/DATA/interactions.csv` now answers 302 to `/login.jsp`; the repository's reader
recorded `"read": false` with the reason quoted in the progress log, step 2. The REST API needs the owner's key. So
block (a) cannot re-derive the 45 ranges here; `data/raw/` is absent on this machine too. The second route
`CLAUDE.md` prescribes, the curators' own publications, was **not yet read when the model fell back**.

### The block (c) computation (its inputs and its outputs)

A computation, not a source. Inputs: the two tables the stopped 37h pass filed,
`docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27/pairs_summary.csv` (1,397 reconstructed pairs) and
`work/values_database.csv` (4,528 value rows from ChEMBL_37 and GtoPdb 2026.3.1), both gathered on Fable before that
pass's own fallback. Script and outputs:
`data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/scripts/class_median_miss.py`,
`class_median_miss.out.txt`, `class_median_miss_<quantity>_<leave>.csv`.

Method: keep human, subunit-specific, nM rows; take each pair's median p (= 9 - log10 nM) per quantity type; for each
such pair, form the class centre from the *other* pairs (leaving out either that pair alone or its whole compound),
at class = GtoPdb family x ChEMBL action type, backing off at fewer than k = 3 others to GtoPdb type x action and then
to action alone, never below; report the signed and absolute miss in log10 units. **Two departures from the
registration, both limits of this computation**: the registered mode is the "eight-value rule over the ChEMBL action
type and protein class", whose defining file is lost (`docs/drafts/v5_blockers_for_the_owner_2026-12-06.md:111`), so
the raw action type stands in; and the pair universe is the stopped pass's reconstruction, not the v5 list.

| quantity | leave out | n | median abs. miss (log10) | RMS | > 1 log | > 2 log | own value outside the class's range |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ki | the pair | 289 | 0.70 | 1.07 | 33% | 7% | 14% |
| Ki | the compound | 286 | 0.82 | 1.21 | 39% | 9% | 15% |
| IC50 | the pair | 211 | 0.76 | 1.14 | 38% | 9% | 18% |
| IC50 | the compound | 208 | 0.86 | 1.29 | 42% | 13% | 21% |
| EC50 | the pair | 78 | 0.71 | 1.27 | 37% | 12% | 28% |
| EC50 | the compound | 71 | 1.10 | 1.47 | 52% | 15% | 31% |

On the pairs where 37h's fallback is actually used (the non-receptor-ligand modes, since 37h excludes receptor
ligands), leaving the compound out: Ki n = 80, median 1.02, RMS 1.41, 54% over 1 log, 16% over 2; EC50 n = 14, median
1.82. Two reference quantities from the same tables: a single measurement against its own pair's median has median
absolute deviation 0.25 log10 (n = 3,417 rows in pairs with at least 3 measurements), and the within-pair spread
(max - min) has median 0.96 log10 (n = 409 pairs with at least 2).

**Not done, and owed to the restarted Fable pass:** the appraisal of these numbers against a published
assay-reproducibility floor (the rulings draft cites Kramer et al. 2012's 0.44 log bar at
`docs/item37_rulings_draft_2026-11-13.md:1005`, which was not read here), the primary sources for block (b)
(Caravaggio et al. 2020 and the Verhoeff cohorts, whose full texts the repository does not hold), the curators'
publications for block (a), the per-range dispersion of the 45 ranges, and all three recommendations.

## Entries owed in docs/references.bib

None. This pass read no literature source before the fallback; the works a restarted pass will need (Caravaggio et
al. 2020, Verhoeff et al. 2001/2002/2003, Kramer et al. 2012, Harding et al. 2024 for GtoPdb) are named in the
records cited above, and whether each already has an entry was not checked here.

---

# RESTART, 27 December 2026: this pass resumed on Fable and finished

**Read this first.** A new pass resumed this work on Fable 5.2 (claude-fable-5-2) on 27 December 2026, repository at
`ad1504aa`. **The STOPPED banner at the head of this file describes the first attempt only.** Everything above this
line is the first attempt's text, left as written. The recommendations below are this pass's; the first attempt made
none. The model was checked at the start and before each section was written and did not change. **State: FINISHED,
with the gaps listed in section R6**, the two that matter being that Caravaggio et al. 2020's full text was not
reached by any of four routes, and that the count of wide ranges among the 45 receptors could not be taken because
no table of them is on this machine and GtoPdb refused both of its routes. Written by this pass: this section, the
"RESTART" entries of the progress log, and files under
`data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/` (`pages/`, `scripts/restart_*.csv`), which stay
out of git. Nothing else was touched and nothing was committed.

**How claims are marked.** A repository reading carries path:line and a short exact quotation. A source carries its
identifier, its saved copy and SHA-256 (table in R7). A computation says so, names its Claude Science run and its
inputs, and was taken on no graph release: the tables behind block (c) are the stopped 37h pass's reconstruction of
the pair universe, not the v5 list. "Needs further sourcing" marks what nothing read here supports.

**One departure from the brief, for the session to tell the owner.** The brief asks for quotations. The harness
limits word-for-word reproduction from works a pass fetched itself, so sources fetched today are given as close
paraphrase with a locator and the saved copy, with one short quotation (R1). The saved copies hold the exact words;
the word-for-word check is an Opus step (`CLAUDE.md`, "Models", mechanical step 2). Two of block (b)'s full texts
were read through the fetch tool, which returns a small model's account of a page and not the page, and no copy of
either could be saved; they are marked where used. Abstracts and identifiers came through the PubMed connector:
according to PubMed, the articles are those cited below, each with its DOI.

## Summary: one recommendation per block

| Block | Recommendation | What the physiology loses | Cost to the owner |
|---|---|---|---|
| (a) 37g's affinities other than HTR1A | **Fix each at the logarithmic midpoint of its range. Propagate the range only where it is one log wide or more; record the others as fixed within assay noise.** | For a narrow range, nothing measurable: the two ends are no further apart than two repeats of one assay. For a wide range, the choice between two receptor states, which the labels could not have identified either. | No parameters. A flag on each wide-range receptor, and a sensitivity reading for those. The number of flags is not known yet: it needs the range table, which needs the owner's GtoPdb key. Expect roughly a third of the 45, from agonist ranges of the same release. |
| (b) D2's headroom 8.1 (3.8 to 11.5) | **Fix at 8.1 and read the model at 3.8 and 11.5 as well. Record that the known bias runs one way, towards a headroom below 8.1.** | The fit's ability to settle where in the range D2 sits. That is the one affinity-like value the labels might have informed, since many medications act at D2. | Three readings of every D2-dependent result. One sentence in the write-up that 8.1 is a pooled figure and an upper-side estimate. A library copy of one paper. |
| (c) 37h's per-pair offset | **Remove the learned offset. Do not treat the class centre as a sourced value: keep it only as a declared placeholder with the measured class spread propagated, and send every such pair to sourcing.** | Nothing the labels could have supplied honestly: the offset was free over a range about 3.7 log wide on some 860 edges. What is lost by fixing at the centre is real and large, and is a property of the centre, not of the fixing. | No parameters, some 860 fewer in the reconstruction. Every result that hinges on a fallback pair is flagged as resting on an affinity unknown to within a factor of about 15 to 20. A sourcing list, mostly channel subunits. |

## R1. Block (a): amendment item 37g's affinities other than HTR1A

**What a GtoPdb range is, from the curators.** GtoPdb's data file and its REST API both refused the reader today
(first attempt, step 2: 302 to `/login.jsp`; this pass: HTTP 401 without a key), so the curators' publications were
read, as `CLAUDE.md` directs.

- Harmar et al. 2009, the paper for IUPHAR-DB, the database GtoPdb grew from (PMID 18948278, full text, Europe PMC):
  the figure the database aims to cite is a dissociation constant at the cloned human receptor in a transfected cell
  line, from a binding assay with a radiolabelled antagonist as tracer; where that is lacking it reports other
  species or other assay systems; and where more than one publication supplies a value, "a range of values is
  displayed together with multiple citations". So a range is the span across the cited papers. It is not an interval
  of confidence, it has no centre of its own, and its two ends may come from different assay systems.
- Harding et al. 2018 (PMID 29149325, [doi](https://doi.org/10.1093/nar/gkx1121), full text): the curators report
  having replaced activity ranges with one value per reference and adapting older entries to that form. The ranges
  37g rests on are therefore the legacy form of the data.
- The release file agrees: the 28 November check found every one of the 182 ranges with an "empty median"
  (`docs/records/2026-11/item37g_pass_check_2026-11-28.md:46`), and in the GtoPdb table the repository does hold,
  none of the 77 rows with a range has a median (computation below).
- The curators' printed summary cannot stand in for the file. The Concise Guide to PHARMACOLOGY 2025/26, GPCR chapter
  (PMID 41461581, full text) prints no binding value for any endogenous agonist (my parse: 83 rows labelled
  "Endogenous", 7 with any value, none a binding range).

**The dispersion.** Computations, Claude Science runs `run_c1ezbq2cctg30cvhq05k1zmbbt` and
`run_pfmpvr55qqx3ctq3np838516ev`. **The 45 ranges themselves could not be measured**: the check's
`values.checked.csv` is in a folder absent from this machine and the 17 November receptor table was never committed
(`item37g_pass_check_2026-11-28.md:185`, "Needs graph v5 and the 17 November table; neither is here"). Three
stand-ins, each a different population:

| Population | Ranges | Median width (log10) | One log or more | Two logs or more |
|---|---|---|---|---|
| GtoPdb 2026.3.1, human pKi/pKd, AGONIST rows for medication-target pairs (`docs/records/2026-11/item37h_p10_p11_sourcing_2026-11-27/work/gtopdb_rows.csv`) | 26 | 0.65 | 42% (11) | 15% (4) |
| Same table, antagonist rows | 41 | 0.60 | 22% (9) | 0 |
| Concise Guide 2025/26, GPCR chapter, all pKi/pKd ranges (217 of 260 in antagonist rows) | 260 | 0.70 | 29% | 3% |
| Endogenous-agonist ranges the repository states in prose (`item37g_pass_check_2026-11-28.md:47, :75, :84, :176`) | 6 | 0.9 | 3 of 6 | 1 of 6 (GABA-B, 2.6) |

The six in the last row are HTR1A 0.60, HTR3A 0.40, RXFP4 0.02, HRH1 histamine 1.20, ADRA1A adrenaline 1.40
(back-solved by me from the two midpoints the check prints) and GABA-B 2.60. They are the ones the check happened to
name and are not a sample. A range rests on two references at the median in both tables, and widens with the number
of references (Concise Guide: 0.4 to 0.5 log at one or two references, 1.0 at four or more).

**Reading.** If the 45 behave like the 26 agonist ranges of the same release, about four in ten span an order of
magnitude and about one in seven spans two. That is an expectation from a neighbouring population, **not a count;
the count needs further sourcing.** Agonist ranges are wider than antagonist ranges in the same file, and the four
two-log agonist ranges sit at DRD2 and the alpha-2 receptors. The HTR1A pass gives the reason an agonist's range can
be two quantities and not one: binding against an agonist radioligand reports the G-protein-coupled state, and
binding against an antagonist tracer reports a mix of states
(`docs/records/2026-12/htr1a_affinity_dispute_2026-12-27.md:160-166`). Harmar 2009 names the antagonist tracer as the
curators' preferred assay and allows the other, so a wide agonist range can hold both.

**Is a midpoint a defensible fixed value?** It depends on the width, and the dividing line is the assay's own
reproducibility (section R3): one published pKi has a standard deviation of 0.54, so two honest repeats of one
quantity differ by a median of about 0.5 log (0.34 times root 2).

- **A range narrower than about one log is what two repeats of one measurement look like.** Its logarithmic midpoint
  is then the mean of the cited values, which is the ordinary estimate, and its ends differ from it by a factor of
  two or three at most. Fixed there, the affinity is "its sourced value" in 9.170's sense
  (`docs/open_decisions.md:280`). The draft's worry that "a midpoint there is the session's construction"
  (`docs/item37_rulings_draft_2026-11-13.md:577`) is right about the arithmetic and does not bite on the substance
  for these. What the physiology loses by not learning: a shift of at most half the range, inside assay noise.
- **A range of one log or more is probably two quantities.** The midpoint is then an estimate of neither, and fixing
  it silently settles a disagreement between sources. Here the spread has to be carried, as 37j asks. What the
  physiology loses by not learning: the fit's choice of state. But the labels see K only through the node's headroom,
  together with the ambient level and the edge gate, which 9.170 calls "parallel to first order"
  (`docs/open_decisions.md:301`), so a learned K would have taken up error from all three.
- **The midpoint is the logarithmic one.** 37g does not say which (`item37g_pass_check_2026-11-28.md:155`). In the
  held table the arithmetic midpoint exceeds the logarithmic by a median factor of 1.25 and by 7.1 at the widest: the
  arithmetic one is pulled to the low-affinity end. The HTR1A pass named the logarithmic one for the same reason.

**One caution the HTR1A record adds.** GtoPdb's HTR1A range holds one of the 18 human values a second curation holds
for the same assay (`item37g_pass_check_2026-11-28.md:84`). So a narrow range does not prove agreement in the
literature; it can be two papers that happen to agree. 169 of the 182 ranges have no second source
(`item37g_pass_check_2026-11-28.md:139`). A fixed midpoint therefore has a real uncertainty of at least the assay
floor, about a factor of 3.5 either way at one standard deviation, whatever its printed range.

**The depletion nulls.** With the affinities fixed, 37g's clamp from a depletion null has nothing to clamp. The HTR1A
pass found that such a null bounds the tracer-visible competing share times its occupancy and not K
(`htr1a_affinity_dispute_2026-12-27.md:25-28`). Nothing read here restores a null as a bound on any other receptor's
K. The 5-HT2A nulls are the same kind of experiment and were not examined by either pass.

**Recommendation (a).** Fix every one of the affinities at the logarithmic midpoint of its range. Where the range is
one log or more, record the receptor as carrying two candidate values and propagate: a sensitivity reading per such
receptor (the change in its node's headroom is exactly the width, since headroom is K over C), with a both-ends
reading of the model reserved for those that many kept medication pairs reach. Where it is narrower, fix and record
"within assay reproducibility". Three things the owner should know with it:

1. This is not the two-build screen the owner ruled against on 18 November
   (`docs/item37_rulings_draft_2026-11-13.md:615-618`). That was a gate for deciding whether to learn; this carries a
   sourced spread through, for the receptors where the spread is real.
2. Some of the 45 are not binding affinities. The check found the metabotropic glutamate ranges are functional
   potencies and that DRD4, DRD5 and CHRM5 carry one value and no range (`item37g_pass_check_2026-11-28.md:171-176`).
   A potency depends on receptor reserve and is method-dependent under the uniform-method rule; those rows need the
   method recorded, whatever is ruled.
3. Keeping them learned costs 45 parameters, which is small; the reason against is the owner's own in 9.170, and for
   the narrow ranges there is nothing for a learned value to find.

## R2. Block (b): D2's headroom of 8.1, bounds 3.8 to 11.5

**Caravaggio et al. 2020's full text was not reached** (PMID 30940535,
[doi](https://doi.org/10.1016/j.neuropharm.2019.03.034)): closed at the publisher, no open copy in OpenAlex's
record, blocked in the Consensus tool, not in PubMed Central. Its abstract, re-read, gives the range and the weighted
average the repository already quotes (`docs/references.bib:3690` on). So which studies it pooled is still not read
from the paper. What follows settles the question as far as the primaries allow.

**Is 8.1 a measurement or a pooled construction? A pooled construction, twice over.** No study measured 8.1 or 11%.

- 11% is a weighted average across studies, by the abstract's own words. A computation (run
  `run_3yd83061v87z29827nfq2tzqac`): taking the seven healthy-control cohorts whose abstracts state a rise in
  striatal binding under AMPT with a benzamide tracer, converting each to occupancy as 1 - 1/(1 + rise) and weighting
  by the number of subjects gives 11.4% (78 subjects), headroom 7.8. The cohorts and their occupancies: Laruelle 1997
  21.9% (n 9), Abi-Dargham 2000 8.3% (18), Verhoeff 2001 15.5% (6), Verhoeff 2002 11.4% (6), Verhoeff 2003 11.7% (6),
  Martinez 2009 10.0% (15), Kegeles 2010 9.1% (18, associative striatum). So a subject-weighted mean of study means
  reproduces the published 11%. That this is the paper's own set and method **needs further sourcing** (the full
  text).
- 8 and 21% are the lowest and highest single-study means, not an interval around the average. Both are SPECT
  studies with [123I]IBZM from one research lineage (Laruelle 1997; Abi-Dargham 2000); the five PET cohorts with
  [11C]raclopride lie between 9.1 and 15.5%, headroom 5.5 to 10.0.
- **The 21% is Laruelle's own figure.** The 28 November check held that attribution as "an inference"
  (`item37g_pass_check_2026-11-28.md:59`). Laruelle et al. 1997's full text (PMID 9272483,
  [doi](https://doi.org/10.1016/S0893-133X(97)00043-2); read through the fetch tool, no saved copy) reports an
  occupancy of 21 +/- 10% from a rise of 28 +/- 16% in nine subjects whose individual rises ran from 4 to 54%
  (pp. 168, 170). The 8% end is still an inference: Abi-Dargham 2000's full text could not be opened (Europe PMC
  answered 500 three times today, as on 27 and 28 November).
- Headroom itself is a second step: (1 - occupancy)/occupancy, the repository's arithmetic and not any paper's
  (`item37g_pass_check_2026-11-28.md:58`), which assumes response proportional to occupancy
  (`docs/item37_rulings_draft_2026-11-13.md:705-707`).

**The Verhoeff cohorts.** Verhoeff et al. 2001 (PMID 11425505,
[doi](https://doi.org/10.1016/S0893-133X(01)00231-7); full text through the fetch tool, no saved copy): six
completers of eight, 4,500 mg over 25 hours, rise 18.5 +/- 3.0%, plasma homovanillic acid down 71%. Verhoeff 2002
(PMID 11920160, [doi](https://doi.org/10.1038/sj.mp.4001062)) and 2003 (PMID 12479964,
[doi](https://doi.org/10.1016/s0091-3057(02)01028-6)), abstracts: six subjects each, 5,250 mg over 29 hours, with
identical metabolite falls, and the 2003 abstract calls its subjects a different cohort from an earlier six. Their
full texts were not reached, so whether 2002 and 2003 share subjects is unchanged from the check's "probably one
cohort" (`item37g_pass_check_2026-11-28.md:103-105`). It does not move the pooled figure: dropping 2003 leaves 11.4%.

**Does incomplete depletion make a fixed 8.1 safe or unsafe? Unsafe as a bare point, because the error is known to
run one way.**

- The primary authors say so. Laruelle 1997 states that its 21% assumes complete depletion, that the assumption may
  not hold because AMPT does not fully block synthesis, infers depletion of about 70 to 80% from the plasma
  metabolite, and gives a corrected occupancy of 29 +/- 13% (pp. 170-171). Verhoeff 2001 says its dose may not have
  produced optimum depletion and bases its dopamine estimate on partial depletion (p. 219).
- The effect depends on the dose within subjects. Boot et al. 2008 (PMID 18283451,
  [doi](https://doi.org/10.1007/s00259-008-0739-8), abstract): the same six subjects showed no change after 1,500 mg
  in 6 hours and a rise after 40 mg/kg over 25 hours.
- No study measured the fall of brain dopamine in humans. Every completeness figure is a plasma metabolite (61 to
  71%). Laruelle's rodent experiment measured receptor number and affinity, not dopamine. **The size of the bias
  needs further sourcing**; only its direction is sourced.
- Direction: residual dopamine still occupies receptors in the "depleted" scan, so measured occupancy is a floor,
  true occupancy is higher, and true headroom is lower than 8.1. 37g already says this of the bound, "incomplete
  depletion biases a measured occupancy downwards and so weakens the floor it implies and not the ceiling"
  (`docs/preregistration.md:3255` on); the same sentence applies to the centre. A point at 8.1 sits on the high side
  of the truth by an unknown amount.
- Size, as arithmetic only (mine): Laruelle's corrected 29% is a headroom of 2.45, below the registered floor of 3.8.
  Scaling the pooled 11% by a 70 to 80% depletion gives 13.8 to 15.7%, headroom 5.4 to 6.3. I do not recommend
  either as the fixed value: the correction rests on a plasma metabolite standing for brain dopamine, which no study
  read here tests.
- Against the downward correction, recorded: Cropley et al. 2008 (PMID 18361438,
  [doi](https://doi.org/10.1002/syn.20506), abstract) found no effect of AMPT on [18F]fallypride binding, so the
  measured occupancy depends on the tracer as well.

**Recommendation (b).** Fix D2's headroom at 8.1, the value its source gives, and propagate the range by reading the
model at 3.8 and at 11.5, three readings in all, as the HTR1A pass recommends for its receptor. Record on the row
that 8.1 is a subject-weighted average of study means and not a measurement, that 3.8 and 11.5 are single studies and
not an interval, and that the known bias points below 8.1. Whether the low reading should go to 2.45, Laruelle's own
corrected figure, is the owner's call; I leave it at 3.8 because the registered bound is 3.8 and the correction is
unverified. The case for keeping D2 learned is the strongest of the three blocks, since D2 is the one receptor with
a measured occupancy and many labelled medications reach it; the case against is 9.170's, that the value is parallel
to the gate, and the three readings answer the same question in the output without spending the parameter.
Separately, 9.118's exponent "learned inside D2's bounds of 0.11 to 0.21" (`docs/open_decisions.md:301`) uses these
same two numbers as if they bounded one quantity; they are a pooled mean and one study's mean.

## R3. Block (c): amendment item 37h's per-pair offset

**The published floor.**

- Kramer et al. 2012 (PMID 22643060, [doi](https://doi.org/10.1021/jm300131x), abstract only; full text closed):
  for independent public pKi measurements of one compound at one target, a mean error of 0.44, a standard deviation
  of 0.54 and a median error of 0.34, per measurement. The rulings draft's "0.44 assay floor"
  (`docs/item37_rulings_draft_2026-11-13.md:1005`) is therefore the MEAN unsigned error of ONE measurement. Two
  independent measurements differ by root 2 times these.
- Kalliokoski et al. 2013 (PMID 23613770, [doi](https://doi.org/10.1371/journal.pone.0061007), full text; the same
  group, so a second rendering and not an independent source): restates the pKi standard deviation as 0.54, gives
  0.47 with pairs over 2.5 log removed, and for pIC50 0.68 with mean 0.55 and median 0.43; within one laboratory 0.17
  to 0.22; and found that pairs differing by 2.5 log or more were mostly database errors (its Table 2).
- Landrum and Riniker 2024 (PMID 38394344, [doi](https://doi.org/10.1021/acs.jcim.4c00049), full text; independent
  authors, a later ChEMBL): comparing whole assays pairwise, 27 to 32% of duplicate Ki pairs differ by more than one
  log and about two thirds by more than 0.3 (its Table 1), with Ki no better than IC50. A rougher floor than
  Kramer's.

**The same floor, measured on the tables the misses were computed on** (computation, run
`run_h1304203ds4cpz4h13bsbbgddr`; one value per ChEMBL document, every between-document pair of one compound, target
and quantity, exact duplicates and unit-error pairs dropped, divided by root 2 as Kramer does): Ki median 0.27, mean
0.37, standard deviation 0.50, from 21,679 pairs in 214 systems; IC50 0.34, 0.47, 0.65; EC50 0.46, 0.62, 0.87. Raw
between-document differences exceed one log in 12% of Ki pairs. So these tables reproduce Kramer's floor to within
0.07 and sit well under Landrum's.

**What the misses mean against it** (computation, run `run_cq9d8kwvsnfbhz0gwa78035zvf`, output
`scripts/restart_class_miss_against_floor.csv`). The class centre is compared with a pair's own median, which is
itself noisy by the floor over the root of its number of documents. Removing that noise from the squared miss:

| Ki, what is left out | n | Median miss | RMS miss | Noise in the pair's own value (RMS) | Class error left (sd, log10) | Share of the miss that is assay noise |
|---|---|---|---|---|---|---|
| the pair | 289 | 0.70 | 1.07 | 0.37 | 1.01 | 12% |
| the compound | 286 | 0.82 | 1.21 | 0.38 | 1.15 | 10% |
| the compound, modes where the fallback is used | 80 | 1.02 | 1.41 | 0.41 | 1.35 | 8% |

IC50 leaves 1.0 to 1.2 and EC50 1.1 to 1.9. Dropping misses over 2.5 log, Kalliokoski's error threshold, leaves a Ki
median of 0.77 and RMS of 1.03 with the compound left out, so database errors do not carry the result.

**What the appraisal changed about the reading of the computed numbers.**

1. **The miss is not near the floor; about nine tenths of it is the class.** A median miss of 0.70 to 1.02 stands
   against a like-for-like median of 0.27 to 0.34, two and a half to three times. After the noise is removed the
   class centre is wrong by a standard deviation of 1.0 to 1.35 log10, a factor of 10 to 22, where the assay is
   uncertain by a factor of 3.5. This is a different finding from the 19 November pass's sibling-subtype centre,
   whose error of 0.16 to 0.52 was "near the 0.44 assay floor" (`docs/item37_rulings_draft_2026-11-13.md:1004-1005`):
   that centre was a sibling receptor of the same compound in aminergic families; this one is a class of other
   compounds.
2. **The first attempt's two reference quantities should not be used as the floor.** Its 0.25 (one measurement
   against its own pair median) counts the measurement inside its own median and repeats within one document, so it
   is too small. Its 0.96 (maximum minus minimum within a pair) grows with the number of measurements and is too
   large. The like-for-like figures are those above.
3. **The share over one log does not by itself separate class error from noise.** By Landrum's floor, two published
   Ki assays of the same pair disagree by more than a log about three times in ten, close to the 33% of the all-pairs
   table. The variance split on the same tables does separate them, and the fallback modes (54% over one log, 16%
   over two) are beyond either floor.
4. **The soft clamp is nearly no constraint.** 37h clamps the offset to "the class's sourced range"
   (`docs/preregistration.md:3294` on). In these tables that range has a median width of 3.75 log for Ki (quartiles
   2.2 to 4.3). A learned offset was free over almost four orders of magnitude.
5. **The test population is not the population the fallback is used on.** In the filed pair universe 861 pairs have
   no value and a mode where the fallback is used: 460 at ligand-gated channels, 326 at voltage-gated channels, 59
   with no GtoPdb type, 11 at transporters, 5 at enzymes (run `run_gbyf421nq49n51wp0ar6and3w4`). The 80 Ki pairs of
   the test are mostly transporters (42) and enzymes (18), with 14 and 6 for the two channel types. The channel
   figures are small and split: ligand-gated Ki median 1.02 (n 14), voltage-gated Ki 0.32 (n 6), voltage-gated IC50
   0.75 (n 28). And the 19 November pass found that for channel pairs the "siblings" are one value copied across
   subunits (`docs/item37_rulings_draft_2026-11-13.md:1005-1007`), so the channel classes may have fewer independent
   members than they show.

**What the physiology loses if the offset is not learned.** At the class centre a pair's affinity is wrong by a
factor of about 10 to 22 at one standard deviation. In occupancy terms (arithmetic): where the centre implies half
occupancy, an error of 1.2 log means the truth is 6% or 94%. So a fixed class centre is close to "unknown". But the
learned offset did not repair that. It was one free value per edge on some 860 edges, bounded by a clamp four orders
wide, sitting on an edge whose gate is also learned and is "parallel to first order". That is the kind 9.170 excludes
by name: "the no-learned-per-edge rule is about params that would apply to almost all edges"
(`docs/open_decisions.md:280`), and it is far past the owner's "a few dozen".

**Recommendation (c).** Remove the learned offset. Keep the class centre only as a declared placeholder, with the
class spread measured here propagated as its uncertainty (a standard deviation of 1.0 to 1.35 log10 for Ki, taken
per quantity type), and do not record it as the pair's sourced value. Put every such pair on the sourcing list, which
extends to all modes the ruling the owner already gave for receptor ligands, "no value for receptor ligands: send to
sourcing" (`docs/item37_rulings_draft_2026-11-13.md:999-1000`). The alternative that is cleaner still is to give
those pairs no affinity-derived occupancy at all, as receptor ligands get none, and let the kept edge gate carry the
edge; that changes what 37h builds and is the owner's to weigh. Not recommended: keeping the offset learned; and
fixing at the class centre with no spread, which would state an affinity for 860 edges that is right to within a
factor of ten about half the time.

Two limits stand from the first attempt and are not repaired: the registered eight-value mode rule's defining file is
lost (`docs/drafts/v5_blockers_for_the_owner_2026-12-06.md:111`), so the raw ChEMBL action type stood in for mode;
and the pair universe is a reconstruction. A re-run on the v5 list with the registered mode rule could move the
numbers. It is unlikely to move the finding, which is a factor of two to three over the floor in every cut.

## R4. How the three sit with the other passes of 9.191

- The HTR1A pass recommends fix at the logarithmic midpoint and read at both ends. Block (a) recommends the same
  rule for every receptor with a range of one log or more and the midpoint alone for the rest, so HTR1A stops being a
  special case: under GtoPdb's own 0.6-log range it would be a narrow one, and it is the second curation that makes
  it wide. That is an argument for checking the wide and the heavily used receptors against a second curation before
  the build, which the check listed as not attempted for 169 ranges.
- 9.191 records that with the parameters fixed "a constant fixed at the wrong end of its sourced range can be
  answered only by closing the edge". Block (c) is where that bites hardest: a fallback pair's constant is wrong by
  an order of magnitude as a rule, so its gate will be asked to do the work. The planted check the session proposed
  in that row is worth running on a fallback pair.

## R5. What would change these recommendations

- (a): the actual table of the 45 showing few wide ranges (then fix all, propagate none) or mostly wide ones (then
  the both-ends reading is the main cost); a second curation disagreeing with narrow ranges as it did for HTR1A.
- (b): Caravaggio's full text showing a different pooled set or a model-based correction for incomplete depletion;
  a human measure of brain dopamine under AMPT.
- (c): the v5 pair list with the registered mode rule giving channel classes whose centre is near the floor, as the
  six voltage-gated Ki pairs hint; then a class centre could be a fixed value for that class alone.

## R6. Gaps, refusals and what was tried

| Item | State | Routes tried |
|---|---|---|
| GtoPdb release file | **Refused** | `/DATA/interactions.csv`: 302 to the login (first attempt). REST API without a key: HTTP 401 (this pass); no key is set in this environment. Not routed around. |
| The 45 ranges, and their count by width | Not computed | No table on this machine; curators' Concise Guide prints none. Needs the owner's key or `values.checked.csv`. |
| Caravaggio et al. 2020, full text | **Not reached** | Consensus (blocked, not open); OpenAlex (closed, no repository copy); publisher's page through the fetch tool (failed at the site); PubMed (no PMC id). Needs a library copy. |
| Laruelle 1997, Verhoeff 2001, full texts | Read through the fetch tool only | nature.com's robots file answered 503 to the reader five times (transient by rule), so no copy is saved and no SHA-256 exists. To repeat; the word-for-word check waits on a saved copy. |
| Abi-Dargham 2000, Caravaggio 2014, full texts | Not reached | Europe PMC `fullTextXML` answered 500 (three times and twice); the PubMed connector returned no full text. Transient by rule, and the same answer as 27 and 28 November. |
| Verhoeff 2002, 2003, full texts | Not reached | Abstracts only; no open copy found. |
| Kramer et al. 2012, full text | Not reached | ACS, closed. Abstract read; Kalliokoski 2013 restates its figures. |
| Brain dopamine under AMPT in humans | No source found | One PubMed search (one unrelated hit); Laruelle's rodent work measured receptors, not dopamine. |
| Licences of Laruelle 1997 and Verhoeff 2001 | Not verified | Nothing of either is reproduced or saved. The pages' copyright lines, as the fetch tool reports them, name the American College of Neuropsychopharmacology and Elsevier. |

Two things for the session, neither a finding about physiology. `CLAUDE.md` still says GtoPdb's `/DATA/` downloads
"need no key", which both passes of today found untrue. And Harding et al. 2026, read today, describes those files as
openly downloadable, so the login is newer than the curators' latest paper.

No text addressed to an AI assistant was met in any page read. The PubMed connector's attribution notice (name
PubMed, link each DOI) is a term of the tool and was followed.

## R7. Sources read by this pass

Saved under `data/raw/public_pages/fable_passes_2026-12-27/affinity_occupancy/pages/` unless marked.

| Work | Identifier | Held | Saved copy | SHA-256 | Licence as read |
|---|---|---|---|---|---|
| Kramer et al. 2012 | PMID 22643060 | abstract | `pubmed_connector_metadata_7_pmids_2026-12-27.json` | fcb7b5ebd9b8ab9ee35a703f6a274acc5539b62077d4bda5fec1babd3da9dd0d | closed; not verified |
| Caravaggio et al. 2020; Laruelle 1997; Abi-Dargham 2000; Verhoeff 2001, 2002, 2003 | PMIDs 30940535, 9272483, 10884434, 11425505, 11920160, 12479964 | abstracts | same file | same | not verified |
| Kalliokoski et al. 2013 | PMID 23613770, PMC3628986 | full text | `613621947a6e53fd.txt` | 613621947a6e53fd9aa7da6c27e99d3c969fbb61edb4e3c0410c637a7ad35a95 | CC BY 4.0 (article's licence element) |
| Landrum and Riniker 2024 | PMID 38394344, PMC10934815 | full text | `dcce5b032aaa2f2e.txt` | dcce5b032aaa2f2e10351ced898261e5dcddda8923eb6aae7991087ce30eac3e | CC BY 4.0 (licence element) |
| Harmar et al. 2009 | PMID 18948278, PMC2686540 | full text | `d459380e09a1f9b9.txt` | d459380e09a1f9b9edc95081263852a4576cd4878483a1fc3d61c657e03e3784 | CC BY-NC 2.0 UK (licence element) |
| Harding et al. 2018 | PMID 29149325, PMC5753190 | full text | `3f81ba59087b2923.txt` | 3f81ba59087b292357b6d48b9a861b11fe82a24b0094b6c1f101c1db61561d52 | CC BY 4.0 (licence element) |
| Pawson et al. 2014 | PMID 24234439, PMC3965070 | full text | `cf8c68619553ba8f.txt` | cf8c68619553ba8f93fa53690575c07919db302bfb056882d4d9b6c3825d2b96 | CC BY 3.0 (licence element) |
| Harding et al. 2026 | PMID 41160876, PMC12807616 | full text | `7e986aa9a22f18a1.txt` | 7e986aa9a22f18a145b71c3a4024b36961bcbf86ed4b1e57924cd94b72307b91 | CC BY 4.0 (licence element) |
| Concise Guide 2025/26, GPCRs | PMID 41461581, PMC13242166 | full text | `aee34e1c4494b9e6.txt` | aee34e1c4494b9e676cde095f33523c64e4600e806ecf01b92ce2b3550b2289d | Creative Commons Attribution (licence paragraph) |
| Sharman et al. 2011, 2013 | PMC3013670, PMC3531077 | full text, searched | `abc1f9047e2e71e4.txt`, `8d91ec14a3074593.txt` | abc1f9047e2e71e459b483cdf180f21561681b701b96a3383d2f4fed1868d5a4; 8d91ec14a30745938b13fa464dd9621225a2ea01dc9b9ec030c480b218ba48c0 | CC BY-NC 2.5; CC BY-NC 3.0 |
| Martinez 2009; Kegeles 2010; Cropley 2008; Boot 2008 and eight others | PMIDs 19723785, 20194823, 18361438, 18283451 | abstracts | `pubmed_connector_metadata_12_ampt_pmids_2026-12-27.json` | f10b9e0c02156a92791d4c01722ba3e3e7c006f154491d223e1d15d35650b021 | not verified |
| OpenAlex record for Caravaggio 2020 | DOI above | record | `9ef3aac143dce8b8.txt` | 9ef3aac143dce8b8737f753911c7db7b098491b1df16d7c0775c3d7672487356 | n/a |
| Laruelle 1997; Verhoeff 2001 | nature.com articles 1395024 and 1395674 | full text through the fetch tool | **none** | none | not verified |
| Caravaggio et al. 2014 | PMID 24874713, PMC4200487 | PMC page through the fetch tool | **none** | none | not verified |

The licence cells are what this pass read while reading for content; verifying a licence is an Opus step
(`CLAUDE.md`, "Models").

## R8. Entries owed in docs/references.bib

Building an entry is an Opus step; this pass edited nothing there. Already present and reused: `kramer2012experimental`,
`kalliokoski2013comparability`, `landrum2024combining` (its note says abstract only; the full text was read today),
`caravaggio2019endogenousdopamine` (its year is 2019; PubMed gives February 2020, as the check found),
`laruelle1997d2occupancy` and `verhoeff2001amptd2` (notes say abstract only; full texts were read today through the
fetch tool, without a saved copy), `harmar2009iuphardb`, `harding2026iuphar`, `alexander2025conciseguidegpcr`. New:
Harding et al. 2018 (PMID 29149325), Martinez et al. 2009 (PMID 19723785), Kegeles et al. 2010 (PMID 20194823),
Cropley et al. 2008 (PMID 18361438), Boot et al. 2008 (PMID 18283451).

## R9. Corrections to the line references of the restart's section (27 December 2026, same pass)

This file is append-only, so the corrections are listed here and the text above is left as written. A check of every
path:line this pass cited, against the repository at `ad1504aa`, found these pointing at the wrong line. The
quotations themselves are word for word; only the addresses move. All are in
`docs/records/2026-11/item37g_pass_check_2026-11-28.md` unless another file is named.

| Cited above as | Correct line | What is there |
|---|---|---|
| `:139` (169 of the 182 ranges) | `:143` | "169 of the 182 ranges rest on GtoPdb alone" |
| `:185` (the 45 receptors' table) | `:188` | "Needs graph v5 and the 17 November table; neither is here" |
| `:171-176` (not binding affinities) | `:171-176` holds; the glutamate sentence is at `:175` | "ranges are pEC50 (functional potency), not binding" |
| `:59` (the 21% attribution) | `:60` | "That Laruelle 1997 sets the 21% remains an inference" |
| `:58` (the headroom arithmetic) | `:59` | "(1-0.11)/0.11 = 8.09" |
| `:103-105` (the Verhoeff cohorts) | `:106-109` | "So 2002 and 2003 are probably one cohort" |
| `htr1a_affinity_dispute_2026-12-27.md:160-166` (two states) | `:181-184` and `:202-203` | the antagonist-type radioligand labels more sites; "the affinity of the G-protein-coupled high-affinity state" |
| `htr1a_affinity_dispute_2026-12-27.md:25-28` (what a null bounds) | `:33-35` | "A null bounds the product" |
| `docs/item37_rulings_draft_2026-11-13.md:577` (no median) | `:574-575` | "GtoPdb gives no median for the receptors that matter" |
| `docs/item37_rulings_draft_2026-11-13.md:705-707` (proportional response) | `:707-708` | "response is proportional to occupancy, which a receptor reserve would break" |
| `docs/item37_rulings_draft_2026-11-13.md:1005-1007` (copied siblings) | `:1006-1007` | "one value copied across subunits" |
| `docs/preregistration.md:3255` on (37g) and `:3294` on (37h) | the items open there; the sentences are at `:3276` on and `:3308` | "learned from the first build, inside the[ir clamps]"; "class's sourced range" |

The brief and the first attempt cite the draft's "no median" sentence at line 577; at `ad1504aa` it is at 574-575.
Checked and holding as cited: `:46`, `:47`, `:75`, `:84`, `:155`, `:176` of the check; `:615-618`, `:999-1000`,
`:1004-1005` of the rulings draft; `docs/open_decisions.md:280` and `:301`;
`docs/drafts/v5_blockers_for_the_owner_2026-12-06.md:111` was carried from the first attempt and not re-read.
