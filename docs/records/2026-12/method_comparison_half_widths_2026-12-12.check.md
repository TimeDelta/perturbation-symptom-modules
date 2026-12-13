# Independent check of substance: `method_comparison_half_widths_2026-12-12.md` (pass P25), 12 December 2026

Check on Fable 5.2 (`claude-fable-5-2`). It tries to refute each conclusion of the record; it edits nothing but this
report and its log (`method_comparison_half_widths_2026-12-12.check.progress.md`). The mechanical check (existence,
word-for-word quotation, references) is the Opus round's and is not repeated here. No graph is measured; nothing here
is a measurement on a graph.

**What was re-read.** Row 9.154 and item 36's addition of 27 October 2026 and item 37e's uniform-method rule, in the
worktree; the bib notes the record leans on; the saved Europe PMC abstracts of eleven works; Loryan et al. 2013's
Table 6 in the saved XML; the passages of Loryan et al. 2022 in the saved full text; saved Consensus searches 8 and 13.
**What was read new** (PubMed connector; according to PubMed): the full text of Metsu et al. 2020
([DOI](https://doi.org/10.1038/s41598-020-69102-y), PMC7378073), and the abstracts of Fricker, Verheugen and Miles
1999 ([DOI](https://doi.org/10.1111/j.1469-7793.1999.0791s.x)), Kochansky et al. 2008
([DOI](https://doi.org/10.1021/mp800004s)) and Curran et al. 2011 ([DOI](https://doi.org/10.1124/dmd.110.036988)).
Excerpts are saved in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P25_check_pages/pubmed_connector_reads_2026-12-12.txt`
(SHA-256 `75661728cc17d33416d71e30eaf53826d2a8e6b3eb9899c14edf5dfc3f336995`). The closed full texts (Kazmi, Fridén,
Liu, Enlo-Scott, Abduljalil) were not re-read; they are not reachable here, as the record says.

**Overall.** The record's main conclusion survives: no study read meets the row's conditions for the values the graph
holds, and the leaning (A with D, C for the plasma term) is not overturned by anything found. Its arithmetic is right
(0.29, 0.63, 0.77, 0.40, 0.35, 0.69 recomputed), its quotations mean what they are cited for with the exceptions below,
and measured, inferred and open are mostly kept apart. Five things are wrong or unsupported as written and should be
corrected before the record is filed or its options are put to the owner.

## Blocking

**B1. Option B assigns the within-company figure to the wrong kind of error.** Option B offers "0.29 (within-company)
if `[R 9]` groups by laboratory". Row 9.154 fits the offset to "a bias shared by everything one method or one
laboratory measured" and says random error "one shared parameter cannot represent". A within-company coefficient of
variation is scatter between repeat determinations inside one laboratory: the random kind. The spread of the
per-laboratory shared bias is the between-laboratory component, which is the cross-company figure less the
within-company one (at most about 0.56 in natural-log units if the two add in variance, sqrt(0.63^2 - 0.29^2); an
inference of this check, and 0.29 is itself an upper statement, see N3). So grouping by laboratory would call for the
larger figure, not the smaller, and the 0.29 belongs to no offset under the row. The option as worded would hand the
owner a half-width about half the size the source supports for that grouping. The same holds for the table's and
section 3.2's "within one laboratory" slice standard deviations (Loryan et al. 2013, Table 6): they are replicate
scatter and the record should say they are the kind the row excludes, not list them as a candidate figure.

**B2. "No sourced figure at all for compounds above 1 percent unbound" is contradicted by the record's own sources,
and section 4's split by the 1 percent line rests on them the wrong way round.** The cephalosporin study the record
cites for its one Bland-Altman pair (PMID 39661123) gives in the same abstract a median total concentration of 108.6
mg/L and a median unbound concentration by dialysis of 14.5 mg/L: about 13 percent unbound. Its +43.3 percent bias and
limits of agreement of -21 to 108 percent are therefore a dialysis-against-ultrafiltration figure with a spread (the
limits imply an SD of the relative difference of about 33 percent, (108 + 21) / (2 x 1.96); inference) for a compound
far above 1 percent unbound. Dimitrijevic et al. 2023's abstract covers polar substances with a high unbound fraction,
and Enlo-Scott et al. 2026's set is "26 small molecules with diverse physicochemical properties". So the verdict line
of 3.1, the "In one sentence" of section 2 and Option B's "lent to compounds above it, which no source read supports"
should say what is true: no multi-compound standard deviation or interval was read for any part of the range, and the
single-compound figures that exist are above 1 percent. Section 4 then cites the +43 percent bias and the
two-compound temperature effect as evidence of compound-dependence "at the highly bound end" and infers that the
rule's second branch fits below 1 percent while "the first may hold above it". The evidence it cites for
compound-dependence is from above the line (the cephalosporin on the abstract's own numbers; the two anticonvulsants
and the penicillin are commonly given as roughly 90 to 95 percent bound, which no source read here states and which
needs a source before it is written). The inference that the common-transform branch may hold above 1 percent has no
support in what was read and one piece of evidence against it; it should be withdrawn or reversed.

**B3. The temperature paragraph leaves out the one dialysis-at-ambient measurement that was at hand, and it changes
the paragraph.** Metsu et al. 2020 is open access (the saved Europe PMC record says so, PMC7378073) and the record read
its abstract only. Its Table 1 is the row's own example measured: equilibrium dialysis at 25 °C gave 1.56 percent
unbound against 0.64 percent at 37 °C (n = 5 each, CV 5.0 and 6.6 percent), 2.4-fold higher at ambient temperature,
for a compound under 1 percent unbound; ultrafiltration gave 0.88 against 0.61 percent. That is the opposite direction
to PMID 40924145, where ultrafiltration at 37 °C read higher than at 20 °C. So the record's sentence that the row's
example "is supported in direction by the two-anticonvulsant study" is not right as written: the direction itself
differs between compounds and methods, and for dialysis at ambient temperature the one measurement read goes the other
way. This strengthens the record's conclusion that no temperature factor can be applied across compounds, and it bears
on ruling C9's unconfirmed "at ambient temperature" reading: the sign of that error cannot be assumed. The same full
text gives ultrafiltration against dialysis for that compound as accuracy 121.5 percent and precision 27.2 percent
(SD over mean of the ratio, inter-day), a second single-compound figure of the usable kind. The paragraph and section
5's lists should carry these, marked full text.

**B4. Section 3.9 and the table say "None found" for the resting potential; a method comparison with a mean and a
standard deviation exists, and the pass's own saved searches hold two method comparisons the record does not
mention.** Fricker, Verheugen and Miles 1999 (PMID 10358119, J Physiol, PMC2269376, abstract read by this check):
resting potential from cell-attached potassium-current reversal was "13 +/- 6 mV more hyperpolarized than those
measured in whole-cell recordings from the same neurones (n = 8)". Saved search 8 (`consensus_08_ljp_rmp.txt`) holds
Vazetdinova et al. 2022 (DOI 10.3389/fnmol.2022.979479, marked full text available): concomitant cell-attached and
whole-cell recordings, resting potential "typically attenuated ... by ~10-20% relative to WC values". Saved search 13
holds Kyrozis and Reichling 1995 (gramicidin perforated patch against whole cell, for chloride). The record describes
those searches as returning "method chapters ... and sensor papers, none comparing methods with a spread". The
record's second ground for 3.9 stands on its own (the code's value is a model paper's parameter with no recorded
method, so there is no error source for a study to bound), and the verdict for the build need not change; but the
verdict word should be "candidates exist; criterion (b) fails", not "none found", and the three works belong in the
record. The same caution applies to "no between-laboratory figure exists" in the table's Kp,uu,brain row: what the
pass can say is "none found in the sources tried".

**B5. Loryan et al. 2022 is cited for something it does not say.** The table's Kp,uu,brain row reads "The 2022
industry survey says the variability is not understood", and 3.3's verdict reads "no between-laboratory figure exists
in the sources read, and the field's own survey says so". In the saved full text the quoted sentence follows directly
on "Some companies (21%) developed acceptance criteria regarding inter-individual variability in K_p,uu,brain_
determined across three rats. In this context, several companies have outlined that a better understanding of where
the variability comes from ... is a key question". It is about animal-to-animal variability inside one company's
assessment. It does not say that no between-laboratory figure exists, and it does not speak of methods or
laboratories. The quotation may stay as what it is (companies name the sources of variability as an open question);
the two attributions should go. The survey's other sentence ("accounted as brain penetrant considering experimental
variability (42)") points at its reference 42, which the pass did not follow and which is a source to try.

## Non-blocking

**N1. Criterion (b) is the pass's reading, not "the row's own words".** Section 1's heading says the three conditions
come from the row. (a) and (c) do. (b), that a value of unrecorded method "has no known error source" and so cannot
take a borrowed half-width, is an interpretation, and it decides most verdicts ("(b) fails for every one of them").
What counts as one source is `[R 9]`, the owner's. The row's own words allow another reading, "a method across
laboratories" being one of the four groupings it lists. The record should mark (b) as inference and say that its
verdicts for the plasma term depend on it.

**N2. "(b) fails for every one" is stated flatly on an unopened source.** Section 5 admits the original Lombardo
compilation's reference column was not opened and that the label rows "rarely name a method" is the inventory's
impression. The table should carry the same hedge: the transcriptions hold no method; whether the sources do is not
checked. Opening the compilation's supplementary table is a route the pass could name under Option C, since it could
make (b) answerable for 125 values.

**N3. What the Kazmi figures are.** "CV < 30%" is an upper statement, so 0.29 is a ceiling for the within-company
scatter, not "about 0.29". "Average CV about 70%" is a mean over twenty compounds of a coefficient of variation that
includes the within-company scatter and one outlying company (the bib note: one company at 60 percent within 3-fold).
The lognormal conversion is marked as inference; these two qualifications should sit beside it.

**N4. Material already in the bib that bears on Option B is not used.** (i) The Kazmi note quotes "binding
measurements for highly bound compounds do not necessarily show greater variability" (p. 10), and
`riccardi2015challenging` quotes "no systematic bias in low or high f[u] precision" over more than 2000 compounds.
Both bear on whether a figure from under 1 percent unbound may be lent above it, the point on which the record says no
source supports lending; they are weak support for it, not none, and item 36's own "hard end of the range" wording
pulls the other way, so the record should set them side by side. (ii) The Kazmi note's by-method figure against the
three-method consensus, "100% within 3-fold; 90% within 2.1-fold; r2 >= 0.947", is the nearest thing to a
method-against-method coverage figure from a full text this project has read, and 3.1 omits it. (iii)
`di2017proteinbinding` is held and not listed under "What the repository already holds".

**N5. A systematic error of the row's own method was not searched: pH drift in equilibrium dialysis.** Kochansky et
al. 2008 (PMID 18345638, abstract): 55 compounds, human plasma, dialysis under air (final pH about 8.7) against 10
percent CO2 (pH 7.4); the ratio of the unbound fraction was 2.0 or more for 40 percent of the 55 and below 0.9 for
one; the abstract calls the effect compound-specific. Curran et al. 2011 (PMID 21098647, abstract): significant
differences at under 0.32 pH unit. This is a multi-compound figure across a diverse set, for a shared condition of the
kind the row describes, and like the device effect it is compound-specific, so it supports the record's reading (the
second branch of the uniform-method rule) and should be in 3.1. Both are abstracts; the first is a coverage count, not
a standard deviation.

**N6. The uniform-method rule is applied beyond its wording without saying so.** CLAUDE.md and item 37e speak of a
quantity compared "between populations" and of "a false difference between two nodes". Section 4 applies the rule to
values compared across compounds. The reasoning carries over, but it is an extension the owner has not ruled, and
Option D ("what the uniform-method rule's second branch already asks") presents it as settled. It should be put as a
question. The rule's preparation clause (HEK cells over oocytes, the other values recorded beside the rows) is the
nearer analogue of homogenate against slice and is not considered.

**N7. Option D does not say which method is the more physiological one, and the first modelling rule asks.** Fridén
et al. 2011's abstract concludes that the slice method "is therefore more reliable than the homogenate method"
because it keeps the cellular structures, and Loryan et al. 2022 calls microdialysis the reference standard. Under
"the version closest to physiology is used", recording the method on each row is half of the proposal; the other
half is that where a compound has both, the slice-based or microdialysis value is the one used, and a homogenate-only
value is marked as such. Section 4's "Nothing above trades physiology for a numerical convenience" is true but skips
this. Relatedly, 3.2 does not apply its own criterion (a): the homogenate unbound fraction and the slice unbound
volume are different quantities by design (the slice one includes uptake into cells and acidic compartments), so
their 4.5-fold disagreement is in part a real difference and not a method error. That is a stronger ground for "no
borrowed half-width" than the one the record gives.

**N8. Small points in 3.2 and 3.3.** The rat minimum of "3 percent" in Table 6 is the starred value, which the
table's footnote gives as taken from Fridén et al. 2011, not measured in that table's experiments; without it the rat
range is 4 to 28 percent. The number of replicates behind each standard deviation is not stated, as the record says.
Liu et al. 2009 compares the homogenate-based unbound brain concentration with the microdialysis one in the same
animals, which at a common plasma concentration is the method ratio of Kp,uu,brain itself, so "(a) holds in part"
understates it for that study; the species (rat) and the nine compounds remain the limits.

**N9. Clearance.** "What varies between two clinical studies ... is mostly who was studied and how many" is marked as
inference in section 5 and is consistent with the abstract's remark on small sample size, but the abstract does not
apportion it. Nothing rests on it beyond the verdict "candidate, unread".

**N10. Sources that should have been tried, beyond B4 and N5.** The PubMed connector was used for three searches, two
of them malformed; the per-quantity search was in effect one index (Consensus), so "not found after two sources" in
section 8 overstates the second. Worth trying before "none found" is filed for each: reference 42 of Loryan et al.
2022; the held entries `summerfield2008prediction`, `summerfield2016uptake`, `kalvass2007unbound` and `wan2007pooled`
for unbound brain fractions of shared compounds measured in different laboratories (a between-laboratory comparison
could be assembled only from their full texts, so this is a note for Option C); the supplementary table of Lombardo
et al. 2018 (N2); and for compartment pH, the review found and not read (Freeman, Grinstein and Orlowski 2022).

**N11. Rules checked and met.** No gene is placed on any edge or reaction, so the no-analogy rule has nothing to
bite on. The record says that borrowed half-widths add learned parameters and why, as the rule of 9 December 2026
asks. No licence is asserted; none was verified, and the record says that is an Opus step. No preprint is relied on;
the excluded Fagerholm 2022 preprint is named as excluded; Fagerholm et al. 2021 is cited with its conflict. Neher
1992 is marked as of undetermined review and nothing rests on it. The ScienceDirect refusal was respected and no cache
or mirror was used. The Consensus full-text tool was not used on closed works. Abstract-only readings are marked. The
history figure (2.96-fold, 26 October 2026) is framed as history from the v4 tables and not used. The owner's wording
rule is kept in the record's own prose.

## What stands after the corrections

- The verdict per quantity stands for the plasma unbound fraction (candidates, none meeting all conditions), brain
  binding and Kp,uu,brain (candidates; compound-dependent), total Kp,brain, clearance and volume, half-life and
  fraction excreted, blood-to-plasma ratio, therapeutic concentration, affinities, pH and expression.
- The resting-potential verdict changes in wording only (B4).
- Options A, C and D stand; D needs N6 and N7 said. Option B needs B1 and B2 corrected before the owner reads it; as
  corrected it is weaker than the record makes it (the figure for a per-laboratory offset is the larger one, and the
  temperature and pH evidence says the shared errors of dialysis are compound-specific in size and, for temperature,
  in sign).
