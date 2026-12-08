# Do enzyme pH optima track the pH of the compartment they sit in? (decision 9.135; Fable pass, 7 December 2026)

Status: a research record, written and verified on Fable (Fable 5.2, `claude-fable-5-2`) on 7 December 2026: a research
pass, an independent check of it by a second Fable pass the same day (verdict "holds with corrections"), and this
record, which applies every correction of the check in place (section 0.3) and adds every item the check lists as
missed where it belongs (section 0.4), each marked "(added by the check of 7 December 2026)". Nothing here is built or
ruled: `docs/open_decisions.md`, the code and the graph are not edited, and sections 6 and 7 are a reading and a list
of questions and options for the owner, not a decision. The repository was read at commit `f79c98c4` (worktree
`land-1204`). The first pass named `ebd7f8a2`, which is an ancestor of `f79c98c4`; row 9.135 of
`docs/open_decisions.md` is the same at both, and `docs/item37_rulings_draft_2026-11-13.md` and
`mechanistic_pathway_learning/models/linear_response_encoder.py` did not change between them (`git diff --stat`).
Working log: `ph_optimum_compartment_tracking_2026-12-07.progress.md` beside this file (part A the pass, part B the
check, part C the writing of this record).

**Added 8 December 2026: this record is dated, and row 9.135 has been ruled on since.** A second independent check of
this record ran on Fable on 8 December 2026 (`ph_optimum_compartment_tracking_2026-12-07.check.md` beside this file;
verdict "holds with corrections"); its corrections F1 to F9 are applied in place and listed in section 10, each
re-checked against its source by a further Fable pass the same day (log:
`ph_optimum_compartment_tracking_2026-12-07.fix.progress.md`). After this record was written, row 9.135 of
`docs/open_decisions.md` took the owner's rulings of 7 December 2026 (commits `6c70cdfa` and `65da9464`; read on
`origin/main` at `5a6cd996` on 8 December 2026). The row now holds, among its additions of 7 December 2026, in its
own words:

- "**Ruled 7 December 2026, the fallback for an enzyme with no measured human optimum, which replaces the
  compartment's resting pH as its centre** (the owner: "i don't like the idea of using the resting pH of the
  compartment as the optimum. that implies multiple optimal pH if the enzyme is in multiple compartments"): first, the
  same protein measured in another species. Failing that, an optimum and a width learned per protein and shared across
  every compartment the protein acts in (the owner: "i prefer different species option as first fallback with jointly
  learned optimum and width across all compartments where that isn't available", and "i meant per protein")."
- "**Curation is per protein, not per EC number** (the owner, 7 December 2026: "curate per protein")".
- "**The learned optimum starts at the mean resting pH of the compartments the protein appears in** (the owner, 7
  December 2026: "starting value: mean pH across compartments in which it appears")."
- "**Those compartments are the protein's sourced localisation, and Human-GEM's placements of its reactions only where
  no source localises it** (the owner, 7 December 2026, asking "what about taking compartments from sourced
  localization?", then "sourced localization is fine", and "3 yes" to the fallback)."
- "**The width's start and bounds wait for the curation pass** (the owner, 7 December 2026: "4 wait for the curation
  pass")".

(Added 8 December 2026, finding R6 of the recheck: these five passages are not all that the row took on 7 December 2026.
It also records that the owner "doubts that the sharing pins the pair ("even i'm skeptical of it"), and on 7 December
2026 approved two label-blind controls on planted worlds: an output Jacobian and mirror check, and planted recovery with
a null world", and its status cell lists as open "the learned width's start and bounds (after the curation pass),
whether the weight is rescaled to 1 at rest, whether the deviation term is made live". The row is to be read whole in
`docs/open_decisions.md`; this record does not stand in for it.)

Sections 0.1, 0.2 (point 6), 6 and 7 describe the row and the choice as they stood at `f79c98c4`. They are kept as
written, as history, and are to be read against the row above; the notes dated 8 December 2026 beside them repeat the
row and rule nothing.

Saved pages: at the time of writing they are in the session's scratch directory and not in the repository:
`ph_optimum_1207/pages/` (the pass: saved quotations, the whole text of Persi et al. 2018, Consensus result lists),
`ph_optimum_1207/pages_verify_A/` (the check: connector full texts, Europe PMC XML copies, Consensus result lists, the
Crossref record of Gado et al. 2025, and Persi et al. Fig. 1 under `fig/`) and `ph_optimum_1207/pages_record_A/` (this
record: the Europe PMC and OpenAlex records behind the bibliography entries). Pages read with
`experiments/read_public_page.py` have their address, time and SHA-256 in a `.json` file beside them; the full texts
from the PubMed connector and the Consensus result lists are saved without one, and the PubMed abstracts were read in
the connector and have no saved copy. For `talley2010ph` only the pass's own file of quotations is saved
(`pages/talley_alexov_2010_PMC2911520_quotes.txt`); the connector's full text was read by the pass, by the check of 7
December and again by the check of 8 December 2026, and is not on disk (added 8 December 2026, correction F9). The pages
of 8 December 2026 are in `fable_queue_1208/S5_work/pages_A/` (the check) and `fable_queue_1208/S5-A_fix_pages/` (the
pass that applied its corrections), in the same scratch directory. No source refused the reader on 7 December 2026.
(Added 8 December 2026: PMC's article pages for PMC2911520 and PMC2295207 answered the reader with a check that the
visitor is human; that is a refusal and was respected. Section 9, items 5 and 10.) Europe PMC's full-text XML answered
HTTP 500 or timed out for six articles during the check (transient, not refusals; section 9). No page text addressed to
an AI assistant was found. **No number here was measured on a graph build**; the one number that comes from the
repository (section 4.3) is the repository's own statement, read at `f79c98c4`, and could not be audited.

Article records and abstracts are according to PubMed, read through the PubMed connector; the DOI of every work is
linked in section 8. How each source was read is marked beside it: **FT** = full text (PubMed connector's full-text
tool, PMC copy, unless another route is named); **AB** = abstract only (PubMed record); **CX** = text as served by
Consensus search and not confirmed against PubMed or the publisher. Every quotation is word for word as the check
confirmed it against the copy named; where the check could not confirm a quotation, that is said beside it.
Bibliography keys are those of `docs/references.bib`; none of the 30 works was in the bibliography at `f79c98c4`, and
their entries are in `ph_optimum_compartment_tracking_2026-12-07.bib` beside this file, to be added in the commit that
lands this record. (Added 8 December 2026, correction F7: twelve of the 30 keys are also in the bibliography drafts of
the other two pH-optimum records of this date, ten in `ph_optimum_isozymes_and_brenda_2026-12-07.bib` and seven in
`ph_optimum_predictors_2026-12-07.bib`; `luzia2022ph` is also in the draft of the identifiability record, and
`simcikova2019identification` in the draft of the curation record of 8 December 2026. One entry per key is to be kept
when the drafts are merged; section 10, F7.)

(Added 8 December 2026 after the corrections of section 10, finding R1 of the recheck: the `.bib` beside this record has
been rewritten twice since those corrections were applied at 07:02 UTC, both times by a pass working on a sibling record
and not by a pass on this one. At 07:16 UTC the pass that applied the corrections of
`ph_optimum_isozymes_and_brenda_2026-12-07.md` rewrote ten entries (`butor1995colocalization`, `chan2009evidence`,
`gado2025machine`, `jenkins2009roles`, `loell2018marginal`, `schissel1998secretory`, `talley2010ph`,
`yoon2021selective`, `yoon2022cathepsin`, `zaretckii2024approaching`) so that each is one entry, identical in every
draft that holds its key, in the form of commit `8ad304c` (journal names with capitals, braces in titles), a full stop
now after each initial where an entry gives initials (that is a property of these entries and not of the commit's form:
the entries the commit added write given names in full, "Gustafsson, Sofia"; corrected 8 December 2026, finding S4 of
the second recheck), with the drafts' notes merged; Butor's `volume = {108 ( Pt 6)}` is now `volume = {108}` with
`number = {Pt 6}`. At 08:05 UTC the second correcting pass on `ph_optimum_predictors_2026-12-07.md` changed the `note`
of `gado2025machine` in the three drafts that hold it. Apart from the notes and Butor's volume, each changed field
differs from the entry of 7 December only in braces, full stops and capitals, so the facts of the fields are unchanged.
As compared field by field at 08:06 UTC (the file then 46,800 bytes, SHA-256 beginning `c8cf1656`): the ten are
identical to the isozymes draft's, and the five of them that the predictors draft holds are identical there;
`golyshina2006ph` and `qiu2026response` differ from the predictors draft's in the `note` only, `luzia2022ph` from the
identifiability draft's in the `note` only, and `simcikova2019identification` from the curation draft's in how the
author's name is typed and in the `note`. So for ten of the twelve shared keys the merge to one entry per key has been
done in the drafts, in the form of commit `8ad304c` and not in the form the check's F7 proposed, and the statements in
section 10, row F7, "all ten different in form" and "The `.bib` beside this record is not changed", describe the files
as they stood at 07:02 UTC. The isozymes record describes the settled entries in its section 7.2 and says in its section
7.3 that "These corrections and the settled bibliography entries have had no independent check"; the comparison here is
of the drafts with each other and is not that check. The sibling passes had not finished when this was written, so the
comparison is dated to the minute and is to be run again when the drafts are merged.)

(Added 8 December 2026, finding S1 of the second recheck: the last sentence but one above was already out of date when
it was written at 08:06 UTC. The recheck of the isozymes record, `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`,
section 2, "The settled bibliography entries (B7)", written at 07:57 UTC, is that check. It reports "According to
PubMed (connector, read by this pass on 8 December 2026), title, journal, year, volume, issue, pages, DOI, PMC id and
authors of the ten PubMed works are as the entries give them" (nine of those ten are in this `.bib`: the ten settled
entries here less `gado2025machine`); for `gado2025machine`, "the saved Crossref and OpenAlex records agree with the
entry"; and "Every abstract quotation is in the saved Europe PMC record of its work under `fix_step/` and in the PubMed
abstract read today". The isozymes record's section 7.3, item 6, now carries a dated addition to its sentence: "true
when written. The recheck of the same day, `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`, is that check". What
that check does not cover: it read PubMed afresh but Europe PMC as saved records; the full-text statements the notes
carry from the sibling drafts are marked there "not re-read on 8 December 2026", of which it found Talley's and Chan's
in this record's saved quotation files and "did not re-open the others"; and the `note` of `gado2025machine` as changed
at 08:05 UTC came after it. That note's additions were checked by the recheck of the predictors record
(`ph_optimum_predictors_2026-12-07.recheck.md`, written 08:18 UTC, bullet "B3, m5"), which found each on its saved file
and the entry "identical by SHA-256 in the three drafts that hold it". The comparison of drafts was run again at 08:21
UTC, finding S3: the isozymes draft had been rewritten once more at 08:15 UTC (61,601 bytes), the `.bib` beside this
record had not (46,800 bytes, SHA-256 beginning `c8cf1656`, written 08:05 UTC), and every statement of the paragraph
above still held, the ten entries identical to the isozymes draft's.)

## 0. Summary

### 0.1 What the repository holds

Row 9.135 of `docs/open_decisions.md` at `f79c98c4`: the encoder centres each enzyme's pH-activity curve on the resting
pH of the compartment it sits in; the row was ruled on 6 December 2026 that this centring is a defect to repair, that
an enzyme with a sourced pH-activity curve takes its own optimum and width, and that an enzyme with none keeps its
compartment's resting pH as the centre (the ruling of 6 December 2026, replaced on 7 December 2026; see the Status
paragraph's addition of 8 December 2026). The question put to the pass concerns that last clause: for an enzyme with no
measured optimum, whether the evidence supports taking **one optimum per protein, from the compartment where it mainly
works**. The pass's brief quoted an objection of the owner's to a per-compartment optimum, "that implies multiple
optimal pH if the enzyme is in multiple compartments"; that sentence is not in the repository at `f79c98c4`
(`git grep`), and is given here as the report quoted it. (Added 8 December 2026: it is in row 9.135 on `main` since
commit `6c70cdfa`, in the owner's words as the Status paragraph quotes them; the report's quotation is the second
sentence of it.)

### 0.2 Findings

1. **No source found measures, enzyme by enzyme, how far a measured activity optimum sits from the pH of the enzyme's
   compartment and reports a correlation or an error.** The evidence that optima "track" compartment pH is of three
   weaker kinds: a correlation of compartment *averages* of a *predicted stability* optimum (8 points, R^2 0.84;
   `chan2009evidence`); one sentence and one box plot on *activity* optima per compartment, without a coefficient
   (`persi2018systems`), whose boxes the check read by eye (section 2.3); and well-documented single cases (lysosomal
   hydrolases).
2. **The paper the session recalled, Talley and Alexov 2010 (`talley2010ph`), exists and is peer reviewed, but it
   does not show that activity optima track compartment pH.** It correlates the activity optimum with the *stability*
   optimum (310 proteins) and states that its attempt to analyse subcellular location "failed".
3. **The relation is real at the level of compartment groups and coarse**: acid compartments (lysosome, Golgi) against
   near-neutral ones. Inside the near-neutral group the evidence does not show that an individual enzyme's optimum
   follows its compartment. On the one figure that shows it (Persi et al. Fig. 1c, read by eye), the medians of
   nucleus, endoplasmic reticulum, extracellular space, cytosol and mitochondrion all lie between 7.4 and 7.6, with
   only the peroxisome (7.9) a little apart, and the mitochondrial median lies *below* the matrix pH marked while the
   cytosolic and nuclear medians lie *above* theirs. Two sourced human enzymes have an in vitro optimum 1.2 to 1.5
   units above 7.2 (PRMT7; and glucokinase, whose compartment nothing read for this record states), with caveats on
   each (section 4.1; corrected 8 December 2026, F2). The repository's own count (15 of 31 non-lysosomal
   classes at 0.5 units or more) agrees in direction, but its derivation is not recorded anywhere either pass could
   find, so it cannot be audited (section 4.3).
4. **One optimum per protein is itself an approximation.** Sourced shifts of the apparent optimum of one protein with
   the substrate are 1.2 units (human cathepsin B) and 1.7 units (porcine pancreatic alpha-amylase); further shifts
   with substrate concentration, buffer and assay artefacts are documented. In every source the first pass read, the
   optimum is treated as a property of the enzyme with its substrate and assay conditions, and no source it read
   reports an optimum that belongs to the location as such. This is a statement about what was read, not that no such
   effect exists: the check found two leads the other way, neither a measurement inside a cell (section 5.5).
5. **A protein that sits in two compartments has been measured once in what was found** (`lu2008dual`; added by the
   check of 7 December 2026): mouse NADP-isocitrate dehydrogenase, cytosolic and peroxisomal, has one broad pH profile
   and not two optima, while its one-compartment isozymes have optima that correspond to their compartments. One
   enzyme family; a single study is not a rule.
6. **For the choice put to the pass**: "one optimum per protein" is supported. "From the compartment where it mainly
   works" is not supported by anything found, and the one measured case points to a broad profile between the two
   compartments. Compartment pH as the centre is supported in direction for acid compartments, and not supported
   among near-neutral ones. As a prior it gets the acid-versus-neutral split right; its error for a typical enzyme is
   smaller than the "about one pH unit" the first pass gave, which describes the tails (section 6.2). Peer-reviewed
   alternatives to a compartment-derived value exist (section 6.3). (Added 8 December 2026: the owner ruled on this
   choice on 7 December 2026; the row is quoted in the Status paragraph and each question of section 7 is marked
   against it.)

### 0.3 The check's corrections and where each is applied

The check's report (`A_compartment_tracking.verify.md`, section 3; its log is part B of the working log) made fourteen
corrections. Each is applied in place:

| | Correction | Applied in |
|---|---|---|
| C1 | "one unread box plot" and "how wide is not stated" are replaced by the check's readings of Persi et al. Fig. 1b and 1c, marked as read by eye | section 0.2, points 1 and 3; section 2.3; section 6.2; section 9 |
| C2 | "an error of about a unit" overstates the typical case and fits the tails; the figure understates scatter | section 0.2, point 6; section 6.2, "Precision" |
| C3 | "the one published genome-scale human model with pH" claimed a uniqueness no search established; it reads "the one found" | section 6.1 |
| C4 | The Persi et al. sentence given "in full" dropped the reference markers "[7],[31]" | section 2.3 |
| C5 | The Ross, Ely and Archer 1951 quotation was not continuous in the source as served; the journal reference and PMID are given; every Ross quotation rests on the Consensus rendering alone | section 4.1; section 5.2 |
| C6 | Alkaline phosphatase is a weaker counter-case than presented: the same paper reports optima nearer neutral at lower substrate concentration; the two sections point at each other | section 4.1; section 5.2 |
| C7 | PRMT7: the text gives the optimum as 8.4, the abstract 8.5; the paper's own title and its temperature and ionic-strength findings make the in vitro profile weak evidence about the working enzyme | section 4.1 |
| C8 | Glucokinase "(cytosolic in the main)" was a localisation stated with no source; it is removed | section 4.1 |
| C9 | Golyshina et al. 2006: the abstract's wording of which enzymes, and the authors' own reading of the anomaly | section 4.2 |
| C10 | "9.3% of proteins more than 1 unit between activity and stability optima" was loose, and compared unlike things | section 2.1; section 4.3 |
| C11 | Cathepsin B "differ by about a unit" rests on three pH points; the profiles were run at non-saturating substrate | section 5.2 |
| C12 | Butor et al. 1995 is rat liver and macrophages | section 3 |
| C13 | Jenkins, Canals and Hannun 2009 had no journal or DOI; Tabas 1999 and McDonald and Tipton 2022 were listed as sources though no claim cites them; Gado et al. 2025 is confirmed on Crossref | section 5.1; section 8 |
| C14 | The repository state read: the worktree's HEAD is `f79c98c4`, with `ebd7f8a2` an ancestor | the Status paragraph |

### 0.4 What the check found missing and where each is added

| | Missed item (check's section) | Added in |
|---|---|---|
| M1 | Persi et al. Fig. 1b and 1c read as an image, the rest of the legend, and the Discussion's limit on isoforms (2.1) | section 2.3 |
| M2 | A protein in two compartments, measured: Lu, Minard and McAlister-Henn 2008 (2.2) | section 5.4; section 6 |
| M3 | Contrary cases on isozymes tracking their compartments: Irie et al. 1970, González-Villaseñor and Powers 1986, Rogers, Shah and Goodwin 1966 (2.3) | section 4.4 |
| M4 | Leads against "no optimum belongs to the location as such": the Rogers et al. excerpt on beta-glucuronidase, Bolivar and Nidetzky 2019 (2.4) | section 5.5 |
| M5 | A second source for the acid sphingomyelinase mechanism: Jenkins, Canals and Hannun 2009, read in full (2.5) | section 5.1 |
| M6 | What the evidence supports after the check, including a pooled centre for the non-acid compartments as an option (5) | section 6; section 7 |
| M7 | From the check's log (part B, steps 2 and 4), not in its report: Talley and Alexov averaged the optimum over substrates; two further details of Persi et al.'s figure and validation | section 5.3; section 2.3 |

### 0.5 What was found while this record was written

Three things were read on 7 December 2026 while the bibliography entries were built (working log, part C). They are
marked where they appear and were not seen by the check:

- González-Villaseñor and Powers 1986 has a PubMed abstract, which holds the check's quotation and qualifies it
  (section 4.4).
- Bolivar and Nidetzky 2019 has a PubMed abstract, whose first two sentences are the check's quotation, word for word
  (section 5.5). Irie et al. 1970 has no abstract on PubMed, so its quotation stays unconfirmed (section 4.4).
- The first pass's path `models/linear_response_encoder.py` is
  `mechanistic_pathway_learning/models/linear_response_encoder.py` in the repository (section 4.3).

## 1. The question

Decision 9.135 concerns the centre of an enzyme's pH-activity curve. For an enzyme with no measured optimum the choice
examined is: one optimum per protein, taken from the compartment where the protein mainly works. Three things were
asked of the literature: whether measured activity optima track compartment pH at all and how closely; whether one
optimum per protein is itself sound; and what, if anything, says which compartment governs a protein with several.

## 2. Proteome-scale analyses of pH optimum against compartment pH

### 2.1 Talley and Alexov 2010 (the recalled candidate): exists, peer reviewed, and tests something else

`talley2010ph`. Talley K, Alexov E. On the pH-optimum of activity and stability of proteins. *Proteins*
2010;78(12):2699-706. PMID 20589630, PMC2911520. **FT** (read by the pass and again by the check; eleven quotations
matched by reading). PubMed type "Journal Article"; *Proteins* is a refereed journal.

- Data: BRENDA. "This resulted in 4242 hits over the entire pH interval (0.0–14.0)", purged by hand to "380
  proteins"; "The entries that have both pH of optimal activity and stability are 310."
- What is correlated: activity optimum against **stability** optimum, not against compartment pH. On interval
  midpoints "The resulting correlation coefficient, R, is about 0.54, indicating some kind of correlation, but a
  weak one"; with a best-fit treatment of the reported intervals "correlation coefficient R=0.83 and a slope of the
  fitting line of 0.77"; comparing intervals, "at cut-off of 1 pH, these cases are 9.3% of the entire set". The 9.3%
  is of the gap between the reported **intervals**, counted as zero when they overlap, so it is a lower bound on the
  share of proteins whose two optima differ by more than a unit (correction C10).
- On compartments, the paper says in terms that it could not test them: "Our attempts to investigate the
  distribution of either pH-optima, of activity or stability, with respect to the subcellular localization failed.
  This is because the vast majority of the proteins in our dataset with available experimental data are
  extracellular proteins. Proteins from other cellular compartments are very scarce in our data set, and thus did
  not allow for the statistical study of the corresponding pH-optima".
- The link to compartment pH is offered as an explanation, not a result: "Such a scenario could be achieved if the
  pH-optimum of activity is similar to the characteristic pH of the subcellular compartment".

**Supports**: activity and stability optima of a protein tend to coincide (moderately to strongly, depending on how
intervals are treated). **Does not support**: any quantitative statement that activity optima track compartment pH.
Citing it for that would be a misreading.

### 2.2 Chan and Warwicker 2009, and Chan, Lovrić and Warwicker 2006: compartment averages of a predicted stability optimum

`chan2009evidence`. Chan P, Warwicker J. Evidence for the adaptation of protein pH-dependence to subcellular pH. *BMC
Biol* 2009;7:69. PMID 19849832, PMC2770037. **FT** (the pass through the connector; the check through an independently
fetched Europe PMC XML copy, eight quotations matched by script). Peer-reviewed research article.

- Size and source: UniProtKB/Swiss-Prot 55.5 crossed with the PDB; "Structure-based predictions of pH-dependent
  properties were made for the remaining 2,021 protein chains". Eight compartments with these pH values: "nucleus
  7.7; vacuole 5.3; cytoplasm 7.3; lysosome 4.8; mitochondrion 7.5; endoplasmic reticulum 7.1; peroxisome 8.2; Golgi
  6.6."
- Quantity: the **predicted** pH of maximal folding **stability** (a Debye-Hückel calculation), not a measured
  activity optimum. The method's own error against experiment: "The calculated root mean square deviation between
  calculated and experimental pH stability optima is 0.78 for the dataset of 19 enzymes".
- Result: "The pH of maximal folded state stability, averaged over proteins for each subcellular location, is
  plotted against subcellular pH, R^2 = 0.84" (eight points); isoelectric point gives R^2 0.44.
- The authors' own limits, which bear directly on 9.135:
  - individual proteins do not follow it: "the bimodal distribution of individual protein pH [ΔG_FU(min)] values
    means that generally each protein is not most stable at the pH of its surroundings i.e. the observed correlation
    relates to a sum over proteins in a particular environment", and "it is only the average that gives the
    correlation, rather than the stability maxima for individual proteins";
  - the fit is worst where the pH is most distinctive: "the fit between these properties and actual subcellular pH
    values falls away for the acidic vacuolar and lysosomal compartments";
  - proteins in more than one compartment were removed: "A further 534 were annotated with more than one subcellular
    location and were also excluded" (as were 1,048 extracellular chains).

`chan2006subcellular`. Chan P, Lovrić J, Warwicker J. *Proteomics* 2006;6(12):3494-501. PMID 16705750. **AB** (no PMC
copy). The earlier, smaller version: "The average pH of maximal stability generally follows organelle pH."

**Supports**: averaged over a compartment's proteins, a computed stability property rises with compartment pH.
**Does not support**: that a given protein's optimum, of stability or of activity, equals its compartment's pH; the
authors deny the first explicitly. Says nothing about proteins in several compartments, by construction.

### 2.3 Persi et al. 2018: the one analysis of measured activity optima per compartment found

`persi2018systems`. Persi E, et al. Systems analysis of intracellular pH vulnerabilities for cancer therapy. *Nat
Commun* 2018;9:2997. PMID 30065243, PMC6068141. **FT** (saved whole, `pages/persi_2018_PMC6068141_fulltext.txt`; the
check matched eight quotations against that saved copy, Europe PMC's XML having timed out). Peer reviewed.

- Data: BRENDA, all taxa. "Experimental points of 100% activity were mainly obtained from the 'pH Optimum' field in
  BRENDA"; "When more than one record was available, we extracted the median value." Gaps were filled from
  homologues ("exploiting the fact that pH-activity profiles of enzymes belonging to the same EC category are highly
  similar between close homologs") and by regression. Coverage of the human model Recon1: "the critical points of
  enzyme activity for 1444 of the 1905 metabolic genes (76%)".
- The statement on compartments, with the reference markers the first pass dropped (correction C4): "Importantly, the
  predicted pH optima of enzymes were concordant with the measured pHi of the cellular compartments in which they
  reside[7],[31] (Fig. 1c), where lysosomal and Golgi apparatus enzymes have relatively acidic pH optima (pHi < 7),
  while mitochondrial and peroxisomal enzymes have relatively alkaline pH optima (pHi > 7.2)."
- **No correlation coefficient with compartment pH, no per-compartment medians and no error are given in the text.**
  The evidence is a box plot (Fig. 1c, "Distributions of the pH optima of metabolic enzymes in each cellular
  compartment ... Red dots depict the measured physiological pHi range of the compartment").
- Two design facts that bear on 9.135: the model carries **one pH profile per enzyme**, obtained from the enzyme's
  own or its homologues' measurements, not from the compartment; and "Cellular organelles were assumed to be well
  buffered, and thus constraint modeling was only applied to cytosolic metabolic enzymes". An enzyme with no profile
  was left unconstrained: "Metabolic enzymes without a predicted profile were conservatively given a constant
  activity of 100%".

**Fig. 1b and 1c, read as an image (added by the check of 7 December 2026).** Read from the publisher's figure file
(shell reader, `media.springernature.com`, whose robots file allowed it; saved `pages_verify_A/fig/persi_fig1.png`).

- Panel b prints the accuracy of the imputation, predicted against experimental optimal pH: "y = 0.777x + 1.648",
  "r = 0.759 (P = 1.48e-183)". A slope below one means predictions are pulled toward the middle. This is the headline
  number of the validation the first pass reported as "not read here".
- Panel c, the "Including experiments" boxes, **read by eye off the axis, to about plus or minus 0.1; these are the
  check's readings of a figure, not numbers the paper prints**: median and quartiles, against the red marks for the
  compartment's measured pH.

  | compartment | median optimum | quartiles | red mark (compartment pH) |
  |---|---|---|---|
  | lysosome | 5.1 | 4.6 to 5.5 | 4.7 |
  | Golgi | 6.9 | 6.5 to 7.05 | 6.0 to 6.7 |
  | nucleus | 7.5 | 7.4 to 7.8 | 7.2 |
  | endoplasmic reticulum | 7.4 | 7.2 to 7.5 | 7.2 |
  | extracellular | 7.4 | 7.25 to 7.55 | 7.0 to 7.4 |
  | cytosol | 7.45 | 7.2 to 7.75 (whiskers about 6.45 to 8.6) | 7.2 |
  | peroxisome | 7.9 | 7.5 to 8.25 | 7.0 to 8.2 |
  | mitochondrion | 7.6 | 7.3 to 8.0 | 8.0 |

- The legend continues: "“Including experiments” boxes correspond to the pH optima that were used in the subsequent
  GSMM modeling. As a validation, we include “Only predictions” boxplots, which are the result of the 10-fold
  cross-validation". So the figure does separate imputed from mixed values, and the two sets of boxes look alike. The
  legend also says "Box widths are proportional to the number of enzymes in each compartment" (from the check's log,
  item M7).
- The validation, in the text (from the check's log, item M7): "first with a standard 10-fold cross-validation, then
  by removing all human enzymes from the training sets, and finally by also removing EC information (Supplementary
  Figures 5–7)". The supplementary figures were not read.
- The Discussion names a limit: "our knowledge-driven, homology-based pipeline might be improved by distinguishing
  enzyme isoforms having very different pH-activity profiles".

What the figure shows, on the check's reading:

- **Near-neutral compartments do not separate.** Nucleus, endoplasmic reticulum, extracellular, cytosol and
  mitochondrion medians all lie between 7.4 and 7.6; only the peroxisome (7.9) stands a little apart. The
  mitochondrial median is about 0.4 **below** the matrix pH marked, while the cytosolic and nuclear medians are about
  0.25 to 0.3 **above** theirs. On this one figure, giving a mitochondrial enzyme the matrix pH and a cytosolic enzyme
  7.2 moves them apart by more than their measured-or-imputed optima differ.
- **The spread within a compartment.** Interquartile widths are 0.3 to 0.9 units; for the cytosol half of the enzymes
  lie within about 0.25 to 0.3 of the median and the whiskers reach about 1.1 either side. The boxes pool imputed
  values (regression slope 0.777) and medians over BRENDA records from all taxa, both of which narrow a spread, so
  the true scatter is wider than drawn by an amount the figure cannot give.
- **The caution stands**: this is one study, one figure, no coefficient against compartment pH, read by eye.

**Supports**: for human metabolic enzymes, measured-or-imputed activity optima differ between compartment groups in
the expected direction (acid for lysosome and Golgi; on the check's reading of the figure the peroxisome a little
alkaline, and the mitochondrion not distinguishable from the other near-neutral compartments, whatever the text's
"relatively alkaline"). **Does not support**: a strength for that relation. "Concordant" is the authors' word for a
figure; it is one study and it mixes measured with homologue-imputed values.

### 2.4 Related work that is about charge, not optima, and one dissent

- `brett2006does`. Brett CL, Donowitz M, Rao R. *FEBS Lett* 2006;580(3):717-9. PMID 16413548. **AB.** Yeast, computed
  isoelectric points: "the distribution of computed isoelectric points in the yeast proteome matches experimentally
  derived organellar pH estimates". About pI, not optima.
- `loell2018marginal`. Loell K, Nanda V. *PNAS* 2018;115(46):11778-11783. PMID 30385634. **AB** (the pass read it
  through Consensus; the check found its three quotations word for word in the PubMed abstract). The
  pI-to-compartment-pH relation "can be fully described by a neutral evolution process"; "The pI distributions of
  subcellular proteomes are likely not a direct result of functional adaptations to pH". A reported
  weak-or-no-adaptation reading, for pI. It concedes the point at issue here in passing: "enzyme active site general
  acid/base residue pKs are likely evolved to match environmental pH", as a supposition, without data.
- `garciamoreno2009adaptations`. García-Moreno B. *J Biol* 2009;8(11):98. PMID 20017887, PMC2804283. **FT** (three
  quotations matched by the check). A commissioned minireview on Chan and Warwicker, typed "Journal Article; Review"
  on PubMed; whether it was refereed is not stated where it was read, so its peer review is **undetermined and it is
  not relied on alone** here (each point below also rests on `chan2009evidence` or `talley2010ph`). It says: "in
  practice the only correlations that have been found with intra-cellular pH are with electrostatic properties
  calculated with physical models, averaged over many different types of proteins in a given subcellular
  compartment", and of the adaptation of active-site residues, "this essential adaptation to subcellular pH cannot
  yet be examined quantitatively". **Recorded disagreement**: it also says "the pH optimum of enzymatic reactions
  is, in general, not correlated with the pH of maximum stability", which Talley and Alexov's measurement a year
  later (R 0.54 to 0.83) contradicts. The measured result is the better-sourced of the two; the disagreement is left
  standing.
- `gado2025machine`. Gado JE, et al. Machine learning prediction of enzyme optimum pH. *Nat Mach Intell*
  2025;7(5):716-729, published 29 April 2025. **CX** (abstract and a Methods excerpt). A predictor of optimum pH from
  sequence trained, per the excerpt, on 9,855 BRENDA enzymes. Nothing in what was read relates optima to
  compartments. PubMed does not hold the record and Europe PMC returns none for its DOI; the check confirmed that it
  exists on Crossref, and OpenAlex agrees (working log, part C). Its numbers match the Consensus excerpt and were
  **not confirmed against the publisher**; its full text was not read.

## 3. The clearest case: lysosomal hydrolases, and its edges

- The textbook statement is repeated in the primary literature read: "Terminal degradation of the N-linked
  oligosaccharides of glycoproteins takes place in lysosomes, and involves several hydrolases, many of which are
  known to have acidic pH optima" (`butor1995colocalization`, **AB**, PMID 7673341; rat liver and macrophages); and
  Persi et al. find "lysosomal and Golgi apparatus enzymes have relatively acidic pH optima" (**FT**), with a
  lysosomal median near 5.1 against a marked compartment pH of 4.7 and a Golgi median near 6.9 against 6.0 to 6.7 on
  the check's reading of Fig. 1c, so Golgi enzymes sit nearer neutral than their compartment on that figure.
- A measured human example: cathepsin B with its standard substrate is "cleaved ... with highest efficiency at pH
  5.4, with ≥50% of maximal activity observed at pH 4.6 to pH 5.8" (`yoon2022cathepsin`, **FT**, PMID 35981509),
  against a lysosomal pH the authors take as 4.6.
- Stability follows too for two human lysosomal glycosidases: "Both GCase and alpha-Gal A are more stable at
  lysosomal pH" (`lieberman2009effects`, *Biochemistry* 2009;48(22):4816-27, PMID 19374450, **AB**, confirmed in the
  PubMed abstract by the check).

Edges of even this case:

- **Not every lysosomal enzyme has an acid optimum.** `butor1995colocalization` (Butor, Griffiths, Aronson and Varki,
  *J Cell Sci* 1995;108:2213-9, **AB**; **rat** liver and macrophages, per the record's MeSH terms, not human;
  correction C12): "a sialic acid-specific 9-O-acetyl-esterase and a glycosyl-N-asparaginase ... both have pH optima
  in the neutral to alkaline range. By immunoelectron microscopy, these enzymes co-localize in lysosomes with several
  conventional acid hydrolases", and "Factors modifying the pH/activity profiles of these enzymes could not be found
  in lysosomal extracts." Their reading: such enzymes work "upon their minimal residual activity at acidic pH, or
  upon the possibility that lysosomes are not always strongly acidic."
- **The compartment's pH is not one number.** `bright2016endolysosomes` (Bright, Davis and Luzio, *Curr Biol*
  2016;26(17):2233-45, PMID 27498570, **AB**, confirmed in the PubMed abstract by the check): "the terminal endocytic
  compartment is composed of acid-hydrolase-active, acidic endolysosomes and acid hydrolase-inactive, non-acidic,
  terminal storage lysosomes".
- **The proteome-scale fit of the stability property is poorest here** (Chan and Warwicker, section 2.2).

So the lysosomal case supports the direction strongly and a match to within a unit loosely: cathepsin B's optimum
with its standard substrate is 0.8 above the lysosomal pH its authors use.

## 4. Counter-cases: optima away from the compartment's pH

### 4.1 Human enzymes of near-neutral compartments

Each of these is an optimum measured in vitro; what each shows is that a measured optimum can sit far from 7.2, which
is not the same as showing that the working enzyme's does.

- **PRMT7** (protein arginine methyltransferase 7). `lowe2022human`, Lowe and Clarke, *J Biol Chem*
  2022;298(9):102290, PMID 35868559, PMC9418908. **FT** (read in full by the check; the pass had read the abstract
  and excerpts through Consensus). "PRMT7 is most active at an alkaline pH of 8.5 but shows little activity at the
  physiological intracellular pH of about 7.2" (abstract); "The activity of PRMT7 at pH 7.2 was found to be less
  than 5% of its optimal activity at pH 8.4." (text; the text gives the optimum as 8.4, the abstract as 8.5). In the
  same paper PRMT1 "is most active at a pH of about 7.7, while PRMT5 activity is not dependent on pH in the range of
  6.5 to 8.5": three enzymes of one family, three behaviours. The authors name the assumption 9.135 is about: "For
  intracellular cytosolic mammalian enzymes, the assumption is usually made that activity will be at or near optimum
  levels at the physiological pH of about 7.2". They also cite PRDM9, "the activity at pH 7.2 is only about 15% of
  the optimal activity at pH 8.5" (their reference 32, not read here).
  **What weakens the case (correction C7)**: the paper's own title says the enzymes "can be optimally active under
  nonphysiological conditions". The same recombinant GST-tagged PRMT7 on a peptide substrate has its temperature
  optimum at 15 °C and "less than 10% activity" at intracellular ionic strength. An in vitro profile that far from
  cell conditions is weak evidence about the enzyme's optimum in the cell.
- **Glucokinase.** `simcikova2019identification`, Šimčíková and Heneberg, *Sci Rep* 2019;9:11422, PMID 31388064,
  **AB**: "The pH optimum of human glucokinase is at pH 8.5-8.7." The first pass called the enzyme "cytosolic in the
  main" with no source; that localisation is removed here (correction C8), and the case is a counter-case only so far
  as the enzyme's compartment is near neutral, which nothing read for this record states.
- **Alkaline phosphatase.** `ross1951alkaline`, Ross, Ely and Archer, *J Biol Chem* 1951;192(2):561-8, PMID 14907648.
  **CX only**: PubMed holds no abstract, so every quotation from this paper rests on the text as Consensus serves it and
  is **not confirmed**. The species and tissue of the enzyme are not stated in what was read (the PubMed record's only
  subject terms are "Alkaline Phosphatase" and "Phosphoric Monoester Hydrolases"); the paper is listed here for the
  mismatch it states, not as a human case (added 8 December 2026, F3). As served: "High pH values have been found
  necessary for optimum activity of alkaline phosphatase in vitro. The pH values in the living cell structures, on the
  other hand, are near neutrality". (Its active site faces the extracellular side; the mismatch with a near-neutral
  milieu is the point.) **The case is weaker than that sentence alone suggests (correction C6)**: the same paper reports
  that at lower substrate concentrations the optima "were found to be nearer neutral pH values" (section 5.2), so the
  mismatch is partly an artefact of the substrate concentration of the assay.

### 4.2 Other organisms, for the generality of the claim

- `golyshina2006ph`. Golyshina et al., *Environ Microbiol* 2006;8(3):416-25, PMID 16478448, **AB** (confirmed in the
  PubMed abstract by the check). In an acidophilic archaeon, "several intracellular or cell-bound enzymes, a
  carboxylesterase and three alpha-glucosidases" "had pH optima much lower than the mean intracellular pH of 5.6",
  which the authors name "This 'pH optimum anomaly'". The authors do not read the anomaly as enzymes ignoring their
  surroundings: they read it as suggesting "yet-undetected cellular compartmentalization providing cytoplasmic pH
  patchiness" (correction C9). Four enzymes of one organism; not a general rule, and less contrary than the anomaly
  alone looks.
- `luzia2022ph`. Luzia et al., *FEBS J* 2022;289(19):6021-6037, PMID 35429225, **AB** (confirmed in the PubMed
  abstract by the check), yeast: "glycolytic enzymes exhibit differential pH dependencies, and optima" within one
  pathway in one compartment.

### 4.3 The repository's own count

`docs/item37_rulings_draft_2026-11-13.md` line 1835 and row 9.135 of `docs/open_decisions.md` state that "15 of 31
non-lysosomal enzyme classes sit 0.5 or more away from" the compartment's resting pH (the row's wording: "15 of 31
non-lysosomal enzyme classes have a sourced optimum 0.5 pH units or more away from it"). The surrounding text and the
comment at lines 313 to 324 of `mechanistic_pathway_learning/models/linear_response_encoder.py` (the first pass gave
the path without its package directory) say a Fable pass of 20 November 2026 "read 71 BRENDA pH-range rows over 25 EC
numbers" for the *width*. **Neither pass found a record of how the 15-of-31 was counted**: which 31 classes, which
optimum for each (one row, a median, which organism), which compartment each was assigned to, and which resting pH it
was compared with. `git grep` for the phrase finds only those two places; the check found it entered in commit
`fac771ef` (20 November 2026), with no list of the classes. The count is therefore reported here as the repository's
statement, read at `f79c98c4`, and not as a verified figure; it is not a measurement on a graph build. (Added 8
December 2026, F8: the line numbers above are those of `f79c98c4`. At `5a6cd996` the sentence is at line 1839 of the
rulings draft, and the encoder file's comment begins at line 409 with its sentence on the 71 rows at line 413. The
phrase "15 of 31" is still only in those two documents there, and the comment now also describes the rulings of 6 and
7 December 2026 as not yet built.)

How it sits beside the literature (correction C10 removes the first pass's comparison with Talley and Alexov's 9.3%,
which is a statement about activity against stability, not about activity against compartment pH): against Persi et
al.'s Fig. 1c it is plausible in size, the cytosolic quartiles lying about 0.25 to 0.3 from the median and the median
itself about 0.25 above 7.2. That is a consistency remark and not a verification. The in vitro cases of section 4.1
are 1.2 to 1.5 units from 7.2.

What a 0.5-unit or 1-unit offset costs under the model's own curve (arithmetic on w = exp(-((pH - centre)/width)^2)
with the seeded width 1.5; a derivation, not a source; recomputed by the check): an offset of 0.5 gives
exp(-0.111) = 0.895; of 1.0, 0.641; of 1.3 (PRMT7 in vitro), 0.472; of 2.6 (a lysosomal optimum of 4.6 read at pH
7.2), 0.050. With cathepsin B's measured half-width (50% activity 0.6 to 0.8 units from the optimum, so a width near
0.7 to 1.0) the same offsets cost more.

### 4.4 Contrary cases on isozymes tracking their compartments (added by the check of 7 December 2026)

The group-level claim would predict that compartment-specific isozymes differ in optimum. Lu et al. 2008 (section 5.4)
finds that for its one-compartment isozymes. Three older papers found by the check do not. They are **leads**; the
check read each only as Consensus serves it and confirmed none on PubMed beyond the Rogers record. Recorded as
disagreement with Lu et al. 2008, not settled.

- `irie1970distribution`. Irie et al., *J Biochem* 1970;67(1):47-58, PMID 5416893. **CX only, not confirmed**: PubMed
  holds no abstract (found while this record was written). Rat liver cytosolic and two mitochondrial inorganic
  pyrophosphatase isoenzymes, as served: "All three PP1ases which were partially purified had pH optima at 8".
- `gonzalezvillasenor1986multilocus`. González-Villaseñor and Powers, *J Biol Chem* 1986;261(25):11471-7,
  PMID 3745152. The check read it as Consensus serves it: fish cytoplasmic and mitochondrial NADP-isocitrate
  dehydrogenase isozymes, "Vfmax and KmISOCm ... were pH-independent". **AB, found while this record was written**:
  the PubMed abstract holds that sentence in full, "Whereas Vfmax and KmISOCm (where ISOC is isocitrate) were
  pH-independent, the Km for NADP was pH-dependent for both isozymes", adds that the cytoplasmic isozyme "had smaller
  KmNADP values between pH 7.0 and pH 8.0 than the mitochondrial form", and concludes that the two isozymes "have
  unique physiological and metabolic functions that are adapted to the tissues and cellular compartments in which
  they are expressed". So the maximal velocity does not separate the two isozymes by pH, while the affinity for the
  coenzyme does depend on pH and differs between them; the abstract is less contrary than the fragment alone. The
  check did not see this.
- `rogers1966mevalonate`. Rogers, Shah and Goodwin, *Biochem J* 1966;100(2):14C-17C, PMID 5968528 (record confirmed
  on PubMed by the check; no abstract). A short communication whose review status is not stated, so its peer review is
  **undetermined and it is not relied on alone**. **CX only**; Consensus files the excerpt under another paper's
  title. As served: "Commonly, however, pH optima of isoenzymes differ very little".

## 5. Is one optimum per protein itself an approximation?

Yes, by sourced amounts of one to two pH units in the worst documented cases.

### 5.1 Substrate identity

- Human cathepsin B (`yoon2022cathepsin`, **FT**, six quotations matched by the check against two copies;
  recombinant enzyme, 40 µM substrate, room temperature): optimum 5.4 with Abz-GIVRAK(Dnp)-OH; "cleavage of Z-RR-AMC
  was highest at pH 6.2 and displayed ≥50% of maximal activity at pH 5.0 to pH 7.4"; "For the Abz-GIERAK(Dnp)-OH
  substrate ... optimal activity was observed at pH 5.0"; one substrate "demonstrated no detectable DPCP activity
  above pH 6.2" and another none "below pH 4.6". Range of the optimum across substrates: 5.0 to 6.2. The authors'
  conclusion: "the pH-dependent cleavage of peptide substrates by cathepsin B under acidic to neutral pH conditions
  is based on the sequence of the substrate". (A figure legend in the paper gives 6.2 for a substrate the text places
  at 4.5 to 5.5; the legend value is not used here.) `yoon2021selective`, Yoon et al., *ACS Chem Biol*
  2021;16(9):1628-1643, PMID 34416110, **AB**: "Cathepsin B is active at both the neutral pH 7.2 of the cytosol and
  the acidic pH 4.6 within lysosomes."
- Porcine pancreatic alpha-amylase (`ishikawa1990substrate`, *Biochemistry* 1990;29(30):7119-23, PMID 2223766,
  **AB**): "the optimum pH for the substrates is 6.9. The optimum pH, however, shifted to 5.2 for the hydrolytic
  reaction of low molecular weight oligosaccharide substrates". The follow-up (`ishikawa1991ph`, *Arch Biochem
  Biophys* 1991;289(1):124-9, PMID 1898059, **AB**) adds "These results were independent of either buffer systems or
  substrate concentration." A 1.7-unit shift, with artificial small substrates.
- Acid sphingomyelinase, a protein that works in more than one place (`schissel1998secretory`, Schissel et al.,
  *J Biol Chem* 1998;273(5):2738-46, PMID 9446580; the three sentences that follow are **AB**, confirmed in the PubMed
  abstract by the check): the secreted form "has a sharp acid pH optimum using a standard in vitro SM-micelle
  assay", it "can hydrolyze and aggregate native plasma LDL at pH 5.5 but not at pH 7.4", yet modified LDL "is
  hydrolyzed readily by S-SMase at pH 7.4". Mechanism, from a body sentence of the same paper read **CX only and not
  confirmed** (no PMC copy): "only the affinity for SM in detergent micelles (i.e., Km) is highly sensitive to
  changes in pH, whereas the maximal velocity (Vmax) for SM hydrolysis is pH-independent."
  **A second source for that mechanism (added by the check of 7 December 2026)**: `jenkins2009roles`, Jenkins, Canals
  and Hannun, *Cell Signal* 2009;21(6):836-46, PMID 19385042, PMC3488588, a review, **FT** (read in full by the
  check), states it independently: "Callahan et al. first reported that the requirement for acid pH for proper
  function actually involved mediating substrate binding (K_m_), not catalytic velocity (V_max_)" (the underscores
  are the connector's subscript markup). So for that enzyme the "optimum" is largely a property of substrate binding,
  and shrinks as substrate saturates. The reviewers' wording is that the enzyme then works away from its optimum,
  not that it has a second one: "the capacity of S-SMase to function outside its pH optimum" (same review, **FT**).

### 5.2 Substrate concentration

- Calf-intestinal alkaline phosphatase (`fernley1965kinetic`, Fernley and Walker, *Biochem J* 1965;97(1):95-103,
  PMID 16749130, **AB**): the fitted relation "accounts satisfactorily for the well-known effect of varying
  substrate concentration on optimum pH and velocity". `ross1951alkaline` (**CX only, not confirmed**; correction
  C5): "As the concentrations of the substrates were lowered, the pH optima for alkaline phosphatase activity were
  found to be nearer neutral pH values", and, with the reference markers that sit inside the sentence as served, "The
  pH optimum for alkaline phosphatase activity has been shown to vary with the substrate concentration (4, 5), the
  type of substrate (6), and the buffer employed (7, 8)." The size of the shift is in the full texts, which were not
  read. This is the same paper as the alkaline phosphatase counter-case of section 4.1, which it weakens.
- The same follows from cathepsin B's constants (`yoon2022cathepsin`, Table 1, **FT**, numbers confirmed by the
  check): for one substrate kcat is 4.2, 7.4 and 2.3 per s and kcat/Km is 280, 150 and 15 per s per mM at pH 4.6, 5.5
  and 7.2. So kcat is highest at 5.5 and kcat/Km at 4.6: the optimum at saturating substrate and the optimum at low
  substrate differ, by about a unit **on three pH points only** (correction C11). The pH profiles themselves were run
  at 40 µM substrate against Km values of 15 to 156 µM, so the profile optimum of 5.4 is not at saturation either.

### 5.3 Ionic strength, assay artefacts and curation

- `lowe2022human` (**FT**; the two sentences are in the abstract): "decreased activity at physiological salt
  conditions for PRMT1, PRMT5, and PRMT7. We demonstrate that the loss of activity is due to the increasing ionic
  strength." This is an effect on activity; no shift of the optimum with ionic strength was found quantified in what
  was read. **Thin.**
- `simcikova2019identification` (**AB**): "previously reported optimum of mammalian glucokinase was incorrect,
  affected by the ATP-induced pH shifts."
- Curated values carry errors of their own. `talley2010ph` (**FT**) on BRENDA: "Frequently the database would
  report multiple entries with contradictory results", and "In many cases the data reported sometimes just reflected
  at what pH the experiment was done at." The same paper collapsed substrate dependence into one number (added by the
  check of 7 December 2026, from its log, item M7; in the pass's saved quotations): "In the cases where there were
  multiple substrates for the proteins to bind with, we took the average of the pH of optimum activity."
  `gado2025machine` (**CX, not confirmed against the publisher**) discarded a sequence when its several BRENDA optima
  spanned 1.0 unit or more. `qiu2026response` (Qiu and Yang, *Brief Bioinform* 2026;27(5), PMID 42806278; a published
  response, typed "letter" by Europe PMC, peer review **undetermined, not relied on alone**: the point also rests on
  `talley2010ph`; **AB**, confirmed in the PubMed abstract by the check) traced six questioned entries and "confirmed
  substantial discrepancies for several".

### 5.4 A protein in two compartments, measured (added by the check of 7 December 2026)

`lu2008dual`. Lu Q, Minard KI, McAlister-Henn L. Dual compartmental localization and function of mammalian
NADP+-specific isocitrate dehydrogenase in yeast. *Arch Biochem Biophys* 2008;472(1):17-25. PMID 18275837,
PMC2295207. Peer-reviewed journal article. **AB**, word for word on PubMed; the body **CX only and not confirmed
against the publisher** (the connector returned no full text for this PMC copy and Europe PMC timed out;
requested again on 8 December 2026 with the same result, section 9, item 5).

- Abstract: "Analyses of purified IDP isozymes from yeast and from mouse suggest a general correspondence of pH
  optima for catalysis and pI values with pH values reported for resident cellular compartments. However, mouse
  IDP2, which partitions between cytosolic and peroxisomal compartments in mammalian cells, exhibits a broad pH
  optimum and an intermediate pI value."
- Body, as served by Consensus: the mouse enzyme has ">80% of the optimal Vmax value observed from pH 6.5 to pH
  9.0", and "mamIDP2, which functions in both compartments, exhibits little dependence on pH and would be expected to
  be equally active under both conditions"; the one-compartment isozymes "have pH optima for catalysis and pI values
  in accordance with the pH value in each cellular compartment".

**Supports**: (a) the objection quoted in section 0.1, directly: the protein that works in two compartments has one
pH profile, not two; (b) "one optimum per protein". **Adds something the rule examined does not have**: that one
profile is broad and sits between the two compartments, not at the "main" one. **Limits**: one enzyme family, five
purified enzymes, yeast and mouse; a single study is not a rule. It is the only measured case found, and it points
away from "main compartment" and toward "broad".

### 5.5 Can the surroundings move an apparent optimum without a change of substrate? (added by the check of 7 December 2026)

Two leads say they can. Neither was read by the check beyond what Consensus serves, and neither is a measurement
inside a cell.

- `rogers1966mevalonate` (**CX only**; peer review undetermined, not relied on alone): for rat-liver β-glucuronidase
  in two fractions (optimum 4.7 and 5.2), "the difference in optima can be attributed to combination of the
  microsomal enzyme with ribonucleic acids (de Duve ... 1955)". A 0.5-unit shift of one enzyme by what it is bound
  to. A secondary citation; the 1955 paper was not read and has no bibliography entry.
- `bolivar2019microenvironment`. Bolivar and Nidetzky, *Molecules* 2019;24(19):3460, PMID 31554193, a review. The
  check read it as Consensus serves it; **AB, found while this record was written**: the quotation is the first two
  sentences of the PubMed abstract, word for word. "The liquid milieu in which enzymes operate when they are
  immobilized in solid materials can be quite different from the milieu in bulk solution. Important differences are
  in the substrate and product concentration but also in pH and ionic strength." This is about industrial carriers;
  its bearing on a membrane-bound enzyme in a cell is an analogy, not a finding.

These do not overturn section 5.6. They mean its conclusion reads "no source read", and is not to be restated as "no
such effect exists".

### 5.6 What this does and does not show

It shows that "the optimum of protein X" is a summary over substrates and conditions, good to roughly a unit in the
documented bad cases, and that the natural substrate at its natural concentration is the relevant condition (Talley
and Alexov: "the pH-optimum of activity should be taken with respect to the natural substrate/ligand/reaction"). It
does **not** show that the optimum depends on where the protein is. In each multi-location case the first pass read
(cathepsin B, acid sphingomyelinase) the difference between locations is traced to the substrate met there, and the
one measured dual-compartment protein (section 5.4) has a single broad profile. A graph whose reaction nodes for one
protein in several compartments carry the same substrates therefore has, on this evidence, no reason to give them
different optima. The two leads of section 5.5 are the only things found that point the other way.

## 6. What the evidence supports for the choice

The choice examined: an enzyme with no measured optimum takes **one optimum per protein, from the compartment where it
mainly works**. This section is a reading for the owner to check, with the check's reading (item M6) merged in.

(Added 8 December 2026: the owner ruled on this choice on 7 December 2026, after this section was written. The row's
fallback is neither "the compartment where it mainly works" nor a compartment value: it is the same protein measured
in another species, and failing that an optimum and a width learned per protein, the optimum starting at the mean
resting pH of the compartments of the protein's sourced localisation ("and Human-GEM's placements of its reactions
only where no source localises it"; clause added 8 December 2026, finding R4 of the recheck). The row is quoted in the
Status paragraph. This
section is kept as the reading of the evidence on 7 December; it is evidence under that ruling, not a competing
answer.)

### 6.1 Supported

- **One optimum per protein rather than one per compartment-copy.** Every source the first pass read treats the
  optimum as a property of the enzyme with its substrate. Persi et al., the one published genome-scale human model
  with pH **found** (correction C3; no search established that it is the only one), carries one profile per enzyme.
  There is now one direct measurement as well (`lu2008dual`, section 5.4). The objection quoted in section 0.1
  matches the enzymology found.
- **Compartment pH as a coarse prior for the acid compartments, in direction.** Lysosomal and Golgi enzymes have acid
  optima as a group: on the check's reading of Persi et al. Fig. 1c, a lysosomal median near 5.1 against 4.7, and a
  Golgi median near 6.9 against 6.0 to 6.7, so Golgi enzymes sit nearer neutral than their compartment on that
  figure. Setting a lysosomal enzyme's missing optimum near lysosomal pH, not at 7.2, is supported in direction.

### 6.2 Not supported, or thin

- **Precision.** No source gives the error of "optimum = home compartment's pH" for individual enzymes. What exists
  says the relation holds for compartment averages and "generally" not for individual proteins (Chan and Warwicker,
  for stability). The first pass concluded that the fallback should be recorded "as a prior with an error of about a
  unit"; that overstates the typical case and fits the tails (correction C2). On Persi et al. Fig. 1c, read by eye,
  interquartile widths are 0.3 to 0.9 units, and for the cytosol half of the enzymes lie within about 0.25 to 0.3 of
  the median with whiskers about 1.1 either side. The caveat runs the other way too: the boxes pool imputed values
  and medians over records from all taxa, both of which narrow a spread, so the true scatter is wider than drawn by
  an amount the figure cannot give. The documented single-enzyme offsets are 0.8 unit (cathepsin B against lysosomal
  4.6) and 1.2 to 1.5 (PRMT7 and glucokinase against 7.2, in vitro, with the caveats of section 4.1). Whatever
  spread is stated, the fallback is a prior and not a sourced value.
- **Distinctions among near-neutral compartments: not supported, and on Persi's figure slightly contradicted.** The
  resting pH values of cytosol, nucleus, endoplasmic reticulum, mitochondrion and peroxisome differ by about 1 unit
  at most in the values Chan and Warwicker use, and on Persi et al. Fig. 1c the medians do not follow the compartment
  values (mitochondrion below its mark, cytosol and nucleus above theirs). For an enzyme shared between, say, cytosol
  and mitochondrion, no evidence read says which of the two values is nearer its optimum; the choice of "main"
  compartment there is not decidable from this literature, and it matters little under a width of 1.5.
- **"Mainly works": not supported, and the one measured case points elsewhere.** No source read gives a rule for
  which compartment a multi-compartment protein's optimum follows. Chan and Warwicker removed 534 such chains. The
  two cases the first pass read (cathepsin B, acid sphingomyelinase) both have an acid optimum matching the
  lysosome, the compartment the literature treats as their home, and work elsewhere below optimum. The one protein
  measured for this question (`lu2008dual`) has a broad profile spanning both compartments' pH, not an optimum at
  either. Three cases do not make a rule, and they do not agree.
- **Strength of the activity-to-compartment relation overall.** One sentence and one box plot (Persi et al.), the
  box plot read by eye by the check; no coefficient against compartment pH.

### 6.3 Alternatives that the literature offers for an enzyme with no measured optimum

Stated so the decision can weigh them; neither pass evaluated their accuracy beyond what is said.

- **A homologue's or the EC class's measured optimum** (Persi et al.: profiles "of enzymes belonging to the same EC
  category are highly similar between close homologs"). Persi et al.'s own number for this imputation is r = 0.759
  with slope 0.777, predicted against experimental optima (Fig. 1b, read by the check); the further validation is in
  supplementary figures not read. This keeps the value a property of the enzyme and is closer to physiology than a
  compartment value where a homologue exists. Persi et al. name its limit: isoforms "having very different
  pH-activity profiles".
- **A sequence-based predictor** (`gado2025machine`; `zaretckii2024approaching`, Zaretckii et al., *ACS Synth Biol*
  2024;13(9):3013-3021, PMID 39197156, record confirmed on PubMed, nothing quoted from it and no claim resting on
  it). Their error sizes were not read; the training data share BRENDA's faults (section 5.3).
- **No constraint** for an enzyme with no profile (Persi et al.: "conservatively given a constant activity of
  100%"). That is the less physiological choice for acid compartments.
- **One pooled centre for every non-acid compartment (added by the check of 7 December 2026).** A single centre near
  7.4 to 7.5 for every non-acid compartment fits Persi et al. Fig. 1c at least as well as per-compartment resting
  values, and would also remove most of the multi-compartment problem, since a protein shared between two
  near-neutral compartments would get the same centre either way. This rests on one figure read by eye from one
  study that mixes measured and imputed values; it is an option for the decision to weigh, not a finding.

A compartment-derived value is then the last fallback, for an enzyme with no measurement, no measured homologue and
no trusted prediction, and on this evidence it is defensible mainly for separating acid-compartment enzymes from the
rest.

## 7. For the owner: questions and options

Nothing in this section is a ruling or a recommendation that has been acted on. Row 9.135 as ruled on 6 December 2026
is unchanged by this record.

(Added 8 December 2026, correction F1: the sentence above was true at `f79c98c4`. Since then the owner has ruled on
the row, on 7 December 2026. The questions below are kept as they were put on 7 December; beside each is a dated note
that sets it against row 9.135 as read on `origin/main` at `5a6cd996` on 8 December 2026. The notes quote the row and
say what it does not hold; they rule nothing and answer nothing again. Whether the notes on questions 1, 2 and 3 read
the row as the owner means it is the owner's to confirm (questions 7 and 8 below).)

1. **The centre for an enzyme with no sourced optimum that sits in more than one compartment.** Options the evidence
   lets one state: (a) the compartment where it mainly works, which nothing found supports as a rule and which needs a
   definition of "mainly"; (b) one pooled centre for all non-acid compartments, with acid compartments keeping their
   own, which rests on one figure read by eye; (c) a broad profile spanning the compartments it sits in, which is what
   the one measured case shows and rests on one enzyme family; (d) no pH constraint for such an enzyme, which is what
   Persi et al. did for an enzyme with no profile. Under "the version closest to physiology is used", which of these
   is closest is the owner's to say; the evidence separates them only weakly.
   *Ruled 7 December 2026 (note added 8 December 2026).* As this pass reads the row (a reading, put to the owner in
   question 7), it took none of options (a) to (d) as the fallback:
   "first, the same protein measured in another species. Failing that, an optimum and a width learned per protein and
   shared across every compartment the protein acts in", and "The learned optimum starts at the mean resting pH of
   the compartments the protein appears in" (the owner: "starting value: mean pH across compartments in which it
   appears"). The evidence under option (c) (`lu2008dual`, section 5.4) stays in this record as evidence; it is not a
   choice still open.
2. **Whether a homologue's or EC class's measured optimum comes before the compartment value** for an enzyme with no
   optimum of its own (section 6.3), and whether a sequence-based prediction is admitted at all, given that neither
   pass read the predictors' error sizes.
   *Ruled in part, 7 December 2026 (note added 8 December 2026).* The row puts first "the same protein measured in
   another species", and no compartment value follows it as a centre. The row does not name the measured optimum of a
   different protein (a paralogue, or the EC class), nor a sequence-based prediction; whether either is admitted is
   not in the row and stays the owner's (the predictors are the subject of `ph_optimum_predictors_2026-12-07.md`).
3. **Whether the near-neutral compartments keep separate centres.** On the one figure found they do not separate, and
   the mitochondrial median lies below the matrix pH. Keeping separate centres and pooling them are both open; the
   record does not choose.
   *Overtaken by the ruling of 7 December 2026 (note added 8 December 2026).* The fallback "replaces the
   compartment's resting pH as its centre", so on the row a compartment's resting pH is replaced as a centre, and it
   enters the fallback as the starting value of a learned optimum, which "starts at the mean resting pH of the
   compartments the protein appears in". Whether that mean pools the near-neutral compartments is not in the row.
4. **How the fallback's uncertainty is recorded.** "About a unit" fits the tails; the typical spread on the one figure
   is a few tenths, understated by an unknown amount. Whether to record a spread at all before it has been measured
   (question 5) is open.
   *Open (note added 8 December 2026).* The row holds "The width's start and bounds wait for the curation pass" (the
   owner: "4 wait for the curation pass") and lists "the learned width's start and bounds (after the curation pass)"
   as open. It says nothing of a recorded uncertainty for the fallback.
5. **Whether the enzyme-by-enzyme error of "optimum = compartment pH" is measured on the project's own graph.** It
   does not exist in the literature found. It could be computed from BRENDA optima and the project's compartment
   assignments; that would be a measurement on the current graph, to be reported with the graph and the date, not a
   literature finding.
   *Open; not in the row (note added 8 December 2026).* The question was put when the compartment's pH was the
   fallback centre; on the row it is replaced as a centre and enters the fallback as the starting value of a learned
   optimum. Whether the measurement is still wanted is question 8 below.
6. **Whether the "15 of 31 non-lysosomal enzyme classes" count is recounted with its classes, optima and compartments
   listed before it is cited again**, since its derivation is not recorded (section 4.3).
   *Open; not in the row (note added 8 December 2026).* Row 9.135 still carries "15 of 31 non-lysosomal enzyme
   classes have a sourced optimum 0.5 pH units or more away from it" at `5a6cd996`, and no other row holds a recount.

Questions the check of 8 December 2026 raises (added 8 December 2026; they are the check's, put here so that they
reach the owner with the record):

7. Do the notes above read row 9.135 as the owner means it, above all on questions 1, 2 and 3: that the row took none
   of options (a) to (d) of question 1 as the fallback (an optimum learned per protein and shared across its
   compartments not being option (c), a broad profile); that the row's first fallback is the same protein in another
   species only (not an EC class's or a paralogue's optimum); and that pooling the near-neutral compartments now
   bears on the starting value and not on a centre? (Question 1 named here on 8 December 2026, finding R6 of the
   recheck; "bears on the starting value and not on a centre" was "matters only for the starting value" until the
   second recheck, finding S2, "only" being the pass's word and not the row's.)
8. Questions 5 and 6 (measuring the error of "optimum = compartment pH" on the project's own graph; recounting "15 of
   31") are not in the row. Are they still wanted, now that the row's fallback "replaces the compartment's resting pH
   as its centre" and the learned optimum "starts at the mean resting pH of the compartments the protein appears in"?
   (Reworded 8 December 2026, finding R5 of the recheck: the question had "now that the compartment's pH is only a
   starting value", and "only" is not the row's word. The row also lists as open "whether the weight is rescaled to 1
   at rest".)

## 8. Sources, with how each was read

According to PubMed unless another index is named. Fields of each bibliography entry were read from the PubMed record
and compared with Europe PMC on 7 December 2026 (one work from Crossref compared with OpenAlex).

Read in full text:
- `talley2010ph`, PMID 20589630, [doi:10.1002/prot.22786](https://doi.org/10.1002/prot.22786)
- `chan2009evidence`, PMID 19849832, [doi:10.1186/1741-7007-7-69](https://doi.org/10.1186/1741-7007-7-69)
- `persi2018systems`, PMID 30065243, [doi:10.1038/s41467-018-05261-x](https://doi.org/10.1038/s41467-018-05261-x)
  (and Fig. 1 from the publisher's figure file; Supplementary Figures 1 to 7 not read)
- `garciamoreno2009adaptations`, PMID 20017887, [doi:10.1186/jbiol199](https://doi.org/10.1186/jbiol199) (peer review
  undetermined; never cited alone)
- `yoon2022cathepsin`, PMID 35981509, [doi:10.1021/acs.biochem.2c00358](https://doi.org/10.1021/acs.biochem.2c00358)
- `lowe2022human`, PMID 35868559, [doi:10.1016/j.jbc.2022.102290](https://doi.org/10.1016/j.jbc.2022.102290) (by the
  check)
- `jenkins2009roles`, PMID 19385042, [doi:10.1016/j.cellsig.2009.01.026](https://doi.org/10.1016/j.cellsig.2009.01.026)
  (by the check; a review)

Abstract only (PubMed record):
- `chan2006subcellular`, PMID 16705750, [doi:10.1002/pmic.200500534](https://doi.org/10.1002/pmic.200500534)
- `brett2006does`, PMID 16413548, [doi:10.1016/j.febslet.2005.12.103](https://doi.org/10.1016/j.febslet.2005.12.103)
- `loell2018marginal`, PMID 30385634, [doi:10.1073/pnas.1809098115](https://doi.org/10.1073/pnas.1809098115)
- `butor1995colocalization`, PMID 7673341, [doi:10.1242/jcs.108.6.2213](https://doi.org/10.1242/jcs.108.6.2213)
- `yoon2021selective`, PMID 34416110, [doi:10.1021/acschembio.1c00138](https://doi.org/10.1021/acschembio.1c00138)
- `lieberman2009effects`, PMID 19374450, [doi:10.1021/bi9002265](https://doi.org/10.1021/bi9002265)
- `bright2016endolysosomes`, PMID 27498570, [doi:10.1016/j.cub.2016.06.046](https://doi.org/10.1016/j.cub.2016.06.046)
- `simcikova2019identification`, PMID 31388064,
  [doi:10.1038/s41598-019-47883-1](https://doi.org/10.1038/s41598-019-47883-1)
- `golyshina2006ph`, PMID 16478448,
  [doi:10.1111/j.1462-2920.2005.00907.x](https://doi.org/10.1111/j.1462-2920.2005.00907.x)
- `luzia2022ph`, PMID 35429225, [doi:10.1111/febs.16459](https://doi.org/10.1111/febs.16459)
- `ishikawa1990substrate`, PMID 2223766, [doi:10.1021/bi00482a025](https://doi.org/10.1021/bi00482a025)
- `ishikawa1991ph`, PMID 1898059, [doi:10.1016/0003-9861(91)90451-n](https://doi.org/10.1016/0003-9861(91)90451-n)
- `fernley1965kinetic`, PMID 16749130, [doi:10.1042/bj0970095](https://doi.org/10.1042/bj0970095)
- `qiu2026response`, PMID 42806278, [doi:10.1093/bib/bbag537](https://doi.org/10.1093/bib/bbag537) (peer review
  undetermined; never cited alone)
- `zaretckii2024approaching`, PMID 39197156,
  [doi:10.1021/acssynbio.4c00465](https://doi.org/10.1021/acssynbio.4c00465) (nothing quoted)
- `gonzalezvillasenor1986multilocus`, PMID 3745152,
  [doi:10.1016/s0021-9258(18)67268-0](https://doi.org/10.1016/s0021-9258(18)67268-0) (the DOI as Europe PMC gives it;
  abstract read while this record was written)
- `bolivar2019microenvironment`, PMID 31554193,
  [doi:10.3390/molecules24193460](https://doi.org/10.3390/molecules24193460) (a review; abstract read while this
  record was written)

Abstract on PubMed, with body text read only as Consensus serves it and not confirmed:
- `schissel1998secretory`, PMID 9446580, [doi:10.1074/jbc.273.5.2738](https://doi.org/10.1074/jbc.273.5.2738) (one
  body sentence, corroborated by `jenkins2009roles`)
- `lu2008dual`, PMID 18275837, [doi:10.1016/j.abb.2008.01.025](https://doi.org/10.1016/j.abb.2008.01.025)

No abstract on PubMed; every quotation rests on the text as Consensus serves it and is not confirmed:
- `ross1951alkaline`, PMID 14907648,
  [doi:10.1016/s0021-9258(19)77778-3](https://doi.org/10.1016/s0021-9258(19)77778-3) (the DOI as Europe PMC gives it)
- `irie1970distribution`, PMID 5416893,
  [doi:10.1093/oxfordjournals.jbchem.a129233](https://doi.org/10.1093/oxfordjournals.jbchem.a129233)
- `rogers1966mevalonate`, PMID 5968528, [doi:10.1042/bj1000014c](https://doi.org/10.1042/bj1000014c) (peer review
  undetermined; never cited alone)

Not in PubMed; Crossref, compared with OpenAlex; read only as Consensus serves it:
- `gado2025machine`, [doi:10.1038/s42256-025-01026-6](https://doi.org/10.1038/s42256-025-01026-6)

Named in the first pass's source list and dropped here because no claim cites them (correction C13): Tabas 1999;
McDonald and Tipton 2022. Neither was opened by the check, and neither has a bibliography entry. Named inside a
quotation or as a secondary citation and not read: PRDM9 (reference 32 of `lowe2022human`); Callahan et al.
(reference 65 of `jenkins2009roles`); de Duve et al. 1955.

Peer review. All works above are journal articles in refereed journals except the three marked undetermined, which
are kept and never cited alone (CLAUDE.md, the rule of 2 December 2026); each claim here that cites one of them also
cites a source of known peer review, or is marked as a lead on which nothing rests. No preprint is relied on. Two
preprints appeared in the first pass's searches (Krishnan et al., Research Square, posted December 2025, not peer
reviewed; Winkler et al., bioRxiv 2021, older than 18 months) and neither is used or has a bibliography entry.

## 9. Gaps and what could not be confirmed

1. The derivation of the repository's "15 of 31 non-lysosomal enzyme classes" is not recorded where either pass could
   find it; the classes, optima and compartment assignments need to be recovered or recounted before the figure is
   cited again.
2. Persi et al. Fig. 1c was read by eye, to about plus or minus 0.1, by one pass; the numbers of the table in section
   2.3 are that pass's readings and were not read a second time. (Added 8 December 2026, F5: read a second time by eye
   by the check of this record, from `pages_verify_A/fig/persi_fig1_lower.png`, and a third time by the pass that
   applied its corrections; both agree with every value of the table to within 0.1. It is still a reading of a figure
   and not numbers the paper prints.) Supplementary Figures 1 to 7, which hold the further
   validation of the homologue imputation, were not read.
3. No enzyme-by-enzyme measure of |activity optimum - compartment pH| exists in what was found (section 7, question
   5).
4. Not confirmed against PubMed or the publisher, and resting on text as Consensus serves it: every quotation from
   `ross1951alkaline`, `irie1970distribution` and `rogers1966mevalonate`; the body sentence of
   `schissel1998secretory` on Km and Vmax (corroborated by `jenkins2009roles`); the body sentences of `lu2008dual`
   (its abstract is confirmed); the numbers of `gado2025machine`.
5. Europe PMC's full-text XML answered HTTP 500 or timed out during the check for PMC2911520, PMC6068141, PMC2804283,
   PMC9104225, PMC6684659 and PMC2295207 (transient, not refusals). The connector supplied all but PMC2295207
   (`lu2008dual`), which is to be requested again. (Added 8 December 2026, F4: requested again by the check, 05:05 to
   05:12 UTC, and by the pass that applied its corrections, 06:53 to 07:01 UTC, with the same result. The connector
   answers "PMC sent no full text for PMC2295207"; its abstract again holds the two sentences of section 5.4 word for
   word. Europe PMC's `fullTextXML` for PMC2295207 timed out twice and then answered HTTP 500 twice and 503 once, and
   for PMC2911520 answered HTTP 500 three times, timed out once and answered 503 once, while the same service served
   PMC6068141 and PMC9418908 in the same minutes: transient answers, not refusals, so both stay to be requested
   again. PMC's own page for PMC2295207 answered with a check that the visitor is human, a refusal, which was
   respected. The body sentences of `lu2008dual` stay as Consensus serves them.)
6. PMC copies exist and were not read for `loell2018marginal`, `lieberman2009effects`, `bright2016endolysosomes`,
   `luzia2022ph`, `yoon2021selective`, `simcikova2019identification`, `fernley1965kinetic`, `qiu2026response`,
   `zaretckii2024approaching`, `rogers1966mevalonate` and `bolivar2019microenvironment`; only their abstracts (or,
   for Rogers et al., a Consensus excerpt) are held.
7. The size of the substrate-concentration shift for alkaline phosphatase, and any quantified shift of an optimum
   with ionic strength, were not found in what was read.
8. No source gives a rule for which compartment governs the optimum of a protein with several locations; one measured
   case exists (section 5.4).
9. The compartment of human glucokinase is not stated by anything read for this record (section 4.1).
10. The licences of the works were not verified; no file of any of them is kept in the repository. Where a
    bibliography note names a licence it is Europe PMC's licence field, not the licence read as prose.
    **Replaced on 8 December 2026 (F6)** by what follows, read by the check of this record and each sentence found
    again in the saved copy by the pass that applied its corrections. No file of any work is kept in the repository;
    the record quotes sentences and, from Persi et al., reads one figure.
    - `chan2009evidence`: "This is an Open Access article distributed under the terms of the Creative Commons
      Attribution License (http://creativecommons.org/licenses/by/2.0), which permits unrestricted use,
      distribution, and reproduction in any medium, provided the original work is properly cited." (the article's
      licence element, Europe PMC XML of PMC2770037, `pages_verify_A/8e3fccf35b9dac57.txt`).
    - `persi2018systems`: "Open Access This article is licensed under a Creative Commons Attribution 4.0
      International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or
      format, as long as you give appropriate credit to the original author(s) and the source, provide a link to
      the Creative Commons license, and indicate if changes were made." (Europe PMC XML of PMC6068141,
      `S5_work/pages_A/836da6fa778d243f.txt`). The figure read is part of the article.
    - `yoon2022cathepsin`: "Permits the broadest form of re-use including for commercial purposes, provided that
      author attribution and integrity are maintained (https://creativecommons.org/licenses/by/4.0/)." (Europe PMC
      XML of PMC9454093, `pages_verify_A/4f705330b860b1da.txt`).
    - `lowe2022human`: "This is an open access article under the CC BY-NC-ND license
      (http://creativecommons.org/licenses/by-nc-nd/4.0/)." (Europe PMC XML of PMC9418908,
      `S5_work/pages_A/485c0d3b0a68f936.txt`). PubMed's copyright record reads "Copyright © 2022 The Authors.
      Published by Elsevier Inc. All rights reserved."; the two disagree, and the article's own statement is the one
      used. The disagreement is recorded, not settled.
    - `talley2010ph`: not an open licence. PubMed's record reads "Copyright 2010 Wiley-Liss, Inc."; Crossref's record
      of the DOI gives one licence entry for the version of record, "URL":
      "http://onlinelibrary.wiley.com/termsAndConditions#vor" (read 8 December 2026,
      `S5-A_fix_pages/8ea9181c0d5d184f.txt`), which is the publisher's terms and conditions; that terms page was not
      read. The PMC copy is an author manuscript; PMC's page for it answered with a check that the visitor is human
      (a refusal, respected), and Europe PMC's XML, where a licence element would be, has not been served (item 5).
    - `garciamoreno2009adaptations`: "Copyright ©2009 BioMed Central Ltd" and no licence element (Europe PMC XML of
      PMC2804283, `S5_work/pages_A/e450db165c16c2c2.txt`; PMC's record through the connector says the same).
    - `jenkins2009roles`: no licence stated. PMC's page for PMC3488588 (read 8 December 2026,
      `S5-A_fix_pages/396e293f355904a0.html`) reads "Author manuscript; available in PMC: 2012 Nov 4." and links PMC's
      copyright notice; the connector gives no copyright or licence statement. That saved page also holds this
      record's two quotations from the review word for word.
    - `lu2008dual`: **unverified.** Routes tried: PubMed's and PMC's records through the connector (no statement);
      PMC's page (a check that the visitor is human, respected); Europe PMC's XML (transient failures, item 5). For
      the owner to open: https://doi.org/10.1016/j.abb.2008.01.025 and
      https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/ .
    - The works held as abstracts were not checked as prose; Europe PMC's licence field, where a record has one, is
      in the saved Europe PMC records, `ph_optimum_1207/pages_record_A/7b4504d8643377db.txt`: 14 of the 29 records
      carry one (11 "cc by", 1 "cc by-nc", 2 "cc by-nc-nd") and 15 carry none (corrected 8 December 2026, finding R3
      of the recheck; the sentence had "for each is in the check's log"). A licence field of an index is not the
      article's own statement, and nothing in this record relies on one.
    Proposed, for the owner or the filing session to decide: the saved file of quotations from `talley2010ph` (no full
    text of it is saved), the saved full texts of `garciamoreno2009adaptations` and `jenkins2009roles` (for the latter
    the connector's text and the PMC page of 8 December 2026), and the Consensus result lists, carry no open licence
    that was read (wording corrected 8 December 2026, finding R2 of the recheck), so they would not be committed with
    this record, and item 11's "durable place" for them would be outside the repository.
11. The saved pages are in the session's scratch directory, which can be cleared; they need a durable place before
    this record lands, and the Status paragraph's paths need changing with them.

## 10. Corrections after the check (8 December 2026)

The check of this record (`ph_optimum_compartment_tracking_2026-12-07.check.md`, Fable, 8 December 2026; verdict
"holds with corrections") proposed nine corrections, F1 to F9. A further Fable pass (Fable 5.2, `claude-fable-5-2`)
re-checked each against its source on 8 December 2026 and applied all nine; none is disputed. Text of 7 December 2026
is kept where it was true as dated, with a dated addition beside it; a statement that was wrong when written is
corrected in place. The record as it stood before these corrections is saved in the session's scratch directory
(`fable_queue_1208/S5-A_round2_prefix/`; as it stood before the corrections of section 10.1, in the subfolder `fix2/`
there). Paths below that begin `pages_verify_A/` are under `ph_optimum_1207/`, and
those that begin `S5_work/` or `S5-A_fix_pages/` are under `fable_queue_1208/`, all in the session's scratch
directory.

| | Finding | What was re-read on 8 December 2026 | Change, and where |
|---|---|---|---|
| F1 | The record does not say what row 9.135 has ruled since `f79c98c4`; section 7 reads as open | Row 9.135 on `origin/main` at `5a6cd996`, whole; `git show` of `docs/open_decisions.md` at `f79c98c4`, `6c70cdfa^`, `6c70cdfa` and `65da9464` (the owner's sentence has 0, 0, 1 and 1 matches) | Dated addition to the Status paragraph quoting the row; dated additions in sections 0.1 and 0.2 (point 6), at the head of sections 6 and 7, and a dated note beside each of questions 1 to 6 of section 7. The text of 7 December is kept. The notes use the row's own words; where the check's proposed wording had "those compartments being its sourced localisation", the row's fuller sentence is quoted ("and Human-GEM's placements of its reactions only where no source localises it"). The check's two questions for the owner are added as questions 7 and 8 of section 7 |
| F2 | Section 0.2, point 3, said "Several sourced human enzymes"; section 4.1 holds two, one with no stated compartment | Section 4.1 of this record against its sources' quoted optima (8.4 to 8.5 and 8.5 to 8.7 against 7.2) | Corrected in place in section 0.2, point 3 |
| F3 | Section 4.1's heading covers Ross, Ely and Archer 1951, whose species is not stated | The PubMed record of PMID 14907648 (connector): no abstract; subject terms "Alkaline Phosphatase" and "Phosphoric Monoester Hydrolases" only | Sentence added to the bullet in section 4.1 |
| F4 | `lu2008dual` "is to be requested again" | Requested again: the connector's full-text tool for PMC2295207 ("PMC sent no full text for PMC2295207"; the abstract word for word); Europe PMC's `fullTextXML` three times (HTTP 500, 500, 503), with PMC6068141 served in the same minutes; PMC's page (a check that the visitor is human, respected) | Dated addition to section 9, item 5, and a clause in section 5.4. Still to be requested again |
| F5 | The table of section 2.3 had been read once | `pages_verify_A/fig/persi_fig1_lower.png`, read by eye by this pass: every value within 0.1 of the table; panel b's printed equation and coefficient as the record gives them | Dated addition to section 9, item 2 |
| F6 | "The licences of the works were not verified" | The four licence sentences found word for word in the saved Europe PMC XML of PMC2770037, PMC6068141, PMC9454093 and PMC9418908; the `<permissions>` element of PMC2804283; PubMed's copyright records through the connector. Beyond the check: Crossref's record of `talley2010ph` (its licence entry is the publisher's terms and conditions), PMC's page for `jenkins2009roles` (author manuscript, no licence stated), and PMC's pages for PMC2911520 and PMC2295207 (a check that the visitor is human, respected) | Section 9, item 10: the sentence of 7 December kept, followed by the replacement. `talley2010ph` is now "not an open licence" on Crossref's record where the check had "unverified beyond that"; `lu2008dual` is unverified, with the routes tried and the addresses for the owner. The check's sentence that the saved full texts "are not to be committed" is worded as a proposal |
| F7 | The same works have entries of different form in the drafts of the other records | The four drafts compared field by field by a script of this pass: ten keys shared with the isozymes draft, all ten different in form; seven with the predictors draft and one with the identifiability draft, the same in every field but `note`; and, not in the check, `simcikova2019identification` shared with the curation draft of 8 December, the same but for how the author's accents are typed and the `note` | Dated addition to the Status paragraph. The `.bib` beside this record is not changed: merging to one entry per key belongs to the step that adds them to `docs/references.bib`. (Added 8 December 2026, finding R1 of the recheck: "all ten different in form" and "is not changed" describe the files as they stood at 07:02 UTC. The `.bib` was rewritten at 07:16 UTC by the pass that corrected the isozymes record, which settled ten entries (`butor1995colocalization`, `chan2009evidence`, `gado2025machine`, `jenkins2009roles`, `loell2018marginal`, `schissel1998secretory`, `talley2010ph`, `yoon2021selective`, `yoon2022cathepsin`, `zaretckii2024approaching`) into one entry each, identical in every draft that holds the key, in the form of commit `8ad304c`, the facts of the fields unchanged; and at 08:05 UTC by the second correcting pass on the predictors record, which changed the `note` of `gado2025machine`. The counts of shared keys stand. The dated addition in the Status paragraph and section 10.1 give the comparison) |
| F8 | Line numbers are those of `f79c98c4` | `git show` of both files at `f79c98c4` (lines 1835 and 317) and at `5a6cd996` (lines 1839 and 413); `git grep` for "15 of 31" at `5a6cd996` (the rulings draft and row 9.135 only) | Dated addition at the end of the first paragraph of section 4.3 |
| F9 | "the copy named" for Talley and Alexov is a text of which no copy is saved | The scratch directory: only `pages/talley_alexov_2010_PMC2911520_quotes.txt` is there; this pass's requests for Europe PMC's XML of PMC2911520 were not served | Sentence added to the "Saved pages" paragraph |

Also added on 8 December 2026, not asked by a finding: the "Saved pages" paragraph names the two scratch folders of 8
December and the two refusals met that day. In the same paragraph "No source refused the reader." was changed in place
to "No source refused the reader on 7 December 2026."; with F2 that makes two changes in place of earlier wording, not
one (added 8 December 2026, finding R6 of the recheck).

What stays open after these corrections:

1. Europe PMC's full-text XML for PMC2295207 (`lu2008dual`) and PMC2911520 (`talley2010ph`) has answered only with
   timeouts and HTTP 500 or 503 on 7 and 8 December 2026; both are to be requested again. Until then the body
   sentences of `lu2008dual` rest on Consensus's rendering, and no copy of Talley and Alexov's full text is on disk.
2. The licence of `lu2008dual` is unverified; `jenkins2009roles` and `garciamoreno2009adaptations` state none where
   they were read; the publisher's terms page for `talley2010ph` was not read (section 9, item 10).
3. In section 7, questions 4, 5 and 6 are open and not ruled in row 9.135, question 2 is ruled in part, and
   questions 7 and 8 ask the owner whether the notes read the row as meant and whether 5 and 6 are still wanted.
4. The check's list "What stays unconfirmed" (its items 1 to 6) stands as written there.

### 10.1 Corrections after the recheck (8 December 2026)

The recheck of this record after the corrections above (`ph_optimum_compartment_tracking_2026-12-07.recheck.md`,
Fable, 8 December 2026; verdict "Fix") found one blocking point, R1, and five minor ones, R2 to R6. A further Fable
pass (Fable 5.2, `claude-fable-5-2`) re-checked each against its source on 8 December 2026 and applied all six; none
is disputed. The pass's log continues in `ph_optimum_compartment_tracking_2026-12-07.fix.progress.md`, its scripts
are in `fable_queue_1208/S5-A_fix2_work/`, and the record and its companion files as they stood before these
corrections are in `fable_queue_1208/S5-A_round2_prefix/fix2/`. This pass did not edit the `.bib`, the check or the
recheck.

| | Finding | What was re-read on 8 December 2026 | Change, and where |
|---|---|---|---|
| R1 (blocking) | The record's statements about its own `.bib` ("all ten different in form", "is not changed") are not true of the files since 07:16 UTC | The `.bib` as it stood at 06:53 UTC (31,926 bytes), at 07:16 UTC (45,333 bytes, the copy kept by the predictors record's correcting pass) and at 08:06 UTC (46,800 bytes), and the four sibling drafts, parsed and compared field by field by a script of this pass (`bibcmp.py`). 30 entries in each. 06:53 to 07:16: the ten entries the recheck names changed. 07:16 to 08:05, after the recheck: the `note` of `gado2025machine` changed. Apart from notes, every changed field equals the old one once braces, full stops and capitals are set aside, except Butor's volume and number. Shared keys: 10 with the isozymes draft (all identical), 7 with the predictors draft (5 identical, 2 differing in `note`), 12 in their union; `luzia2022ph` and `simcikova2019identification` as the recheck says. The isozymes record's sentence "have had no independent check" is in its section 7.3, item 6. (Added 8 December 2026, finding S1 of the second recheck: that sentence was already answered when this row was written; the isozymes record's recheck of 07:57 UTC is the check, and the sentence now carries a dated addition saying so. See section 10.2) | Dated paragraph after the F7 sentence of the Status paragraph; dated addition in the row F7 above. Wider than the recheck's proposed wording in one respect: it names the second rewrite, of 08:05 UTC, which the recheck could not have seen. The earlier sentences are kept, as true of 07:02 UTC |
| R2 | Section 9, item 10 spoke of "the saved full texts of `talley2010ph`, ..."; none is saved for that paper | The scratch folders: `ph_optimum_1207/pages/` holds only the file of quotations for it; `pages_verify_A/` holds no connector text of PMC2911520; `S5-A_fix_pages/396e293f355904a0.html` is the Jenkins PMC page | Corrected in place in the last paragraph of item 10 |
| R3 | "Europe PMC's licence field for each is in the check's log" is not so | `ph_optimum_1207/pages_record_A/7b4504d8643377db.txt`, parsed: 29 records, a `license` field on 14 (11 "cc by", 1 "cc by-nc", 2 "cc by-nc-nd"), none on 15 | Corrected in place in the last bullet of item 10 |
| R4 | The note at the head of section 6 dropped the Human-GEM clause | Row 9.135 on `origin/main` at `5a6cd996` (fetched; 5,173 bytes, the same bytes as the recheck's copy) | The clause added, in the row's words |
| R5 | "only" in "enters only the starting value", "a starting value only" and "is only a starting value" is the pass's word | The same row: "replaces the compartment's resting pH as its centre", "starts at the mean resting pH of the compartments the protein appears in", and, among the open items, "whether the weight is rescaled to 1 at rest"; "only a starting" and "starting value only" do not occur in it | The notes on questions 3 and 5 of section 7 reworded in place; question 8 reworded to quote the row, with a dated note of its earlier wording |
| R6 | (a) "The row now holds, in its own words" lists five passages only; (b) a second in-place change was not counted; (c) two lines broken mid-sentence; (d) the note on question 1 is a reading that question 7 did not name | (a) the row: "even i'm skeptical of it", the two label-blind controls, the open items of its status cell; (b) and (c) the record against its copy of 06:53 UTC; (d) section 7 | (a) "among its additions of 7 December 2026" and a dated paragraph after the five passages; (b) named in the line under the table above; (c) the "Saved pages" paragraph and the Ross bullet of section 4.1 rewrapped, every word kept; (d) the note on question 1 marked as a reading, and question 1 named in question 7 and at the head of section 7 |

What stays open after these corrections, beyond the four items above:

5. The bibliography drafts were still being rewritten by the passes on the sibling records when this section was
   written. The comparison of R1 is dated 08:06 UTC on 8 December 2026 and is to be run again when the drafts are
   merged into `docs/references.bib`; four shared keys (`golyshina2006ph`, `qiu2026response`, `luzia2022ph`,
   `simcikova2019identification`) still differ between drafts, in the `note` and, for the last, in how the author's
   name is typed. (Added 8 December 2026: run again at 08:21 UTC, with the same result; section 10.2.)
6. (Corrected 8 December 2026, finding S1 of the second recheck; this item said that the ten settled entries had had no
   check against PubMed or Europe PMC since they were rewritten and that the isozymes record said so of them, which
   was not true when it was written.) The ten settled entries were checked after their rewrite by the recheck of the
   isozymes record (its section 2, written 07:57 UTC on 8 December 2026): the fields of the nine that PubMed holds
   against PubMed through the connector, `gado2025machine` against the saved Crossref and OpenAlex records, and the
   abstract quotations of the notes against the saved Europe PMC records and the PubMed abstracts. The `note` of
   `gado2025machine` as changed at 08:05 UTC was checked by the recheck of the predictors record (08:18 UTC). Not
   re-read on 8 December 2026 by either: the full-text statements in the note of `yoon2022cathepsin`, which the
   isozymes recheck lists among those marked "not re-read on 8 December 2026" and "did not re-open" (of the others it
   lists, it found Talley's and Chan's in this record's saved quotation files, Gado's is the one the predictors
   recheck found in the saved manuscript, and SinhaRoy's entry is not in this `.bib`). This record's own passes
   compared drafts with each other only.
7. Question 7 of section 7 now also asks the owner about the note on question 1.

### 10.2 Corrections after the second recheck (8 December 2026)

The second recheck (`ph_optimum_compartment_tracking_2026-12-07.recheck.md`, round 2, Fable, 8 December 2026; verdict
"Fix") found one blocking point, S1, and three minor ones, S2 to S4. A further Fable pass (Fable 5.2,
`claude-fable-5-2`) re-checked each against its source on 8 December 2026 and applied all four; none is disputed. Its
log continues in `ph_optimum_compartment_tracking_2026-12-07.fix.progress.md`, its script and output are in
`fable_queue_1208/S5-A_fix3_work/`, and the record as it stood before these corrections is in
`fable_queue_1208/S5-A_round2_prefix/fix3/`. This pass did not edit the `.bib`, the check or the recheck, and requested
no page from the network.

| | Finding | What was re-read on 8 December 2026 | Change, and where |
|---|---|---|---|
| S1 (blocking) | The text added for R1 says the ten settled entries are unchecked and that the isozymes record says so; they had been checked at 07:57 UTC, before that text was written | `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`, section 2 (identity across drafts; fields against PubMed; `gado2025machine` against saved Crossref and OpenAlex records; abstract quotations against saved Europe PMC records; what it marks "not re-read"); the isozymes record, section 7.3, item 6, as of 08:16 UTC, with its dated addition; `ph_optimum_predictors_2026-12-07.recheck.md` (08:18 UTC), bullet "B3, m5", on the `note` of `gado2025machine` | A dated paragraph after the R1 paragraph of the Status paragraph; open item 6 of section 10.1 corrected in place, its earlier claim named; a dated note in row R1 of section 10.1. Wider than the recheck's proposed wording in two respects: it says the predictors recheck has since checked the note of `gado2025machine`, and it names the full-text statements of `yoon2022cathepsin`, which the isozymes recheck did not re-open |
| S2 | Question 7 kept "only" in "matters only for the starting value" | Row 9.135 on `origin/main` at `5a6cd996`: "only a starting" and "starting value only" occur 0 times; "whether the weight is rescaled to 1 at rest" once | Question 7 of section 7 reworded to "bears on the starting value and not on a centre", the earlier wording noted beside it |
| S3 | The comparison of drafts was dated 08:06 UTC and the isozymes draft was rewritten at 08:15 UTC | The comparison run again at 08:21 UTC with the same script (`bibcmp.py`): this `.bib` 46,800 bytes, SHA-256 `c8cf1656...`, 30 entries, unchanged since 08:05 UTC; isozymes draft 61,601 bytes, 10 shared keys, all identical; predictors draft 7 shared, 5 identical, 2 differing in `note`; `luzia2022ph` and `simcikova2019identification` as before | One sentence at the end of the dated paragraph for S1 in the Status paragraph; a note on open item 5 of section 10.1. No statement needed changing |
| S4 | "a full stop after each initial" was given as a mark of the form of commit `8ad304c` | `git show 8ad304c`: "Gustafsson, Sofia and Sehlin, Dag", "Frid{\'e}n, Markus"; this `.bib`: "Butor, C. and Griffiths, G." beside "Talley, Kemper and Alexov, Emil" | Corrected in place in the R1 paragraph of the Status paragraph |

What stays open after these corrections is as sections 10 and 10.1 list it, with item 6 of section 10.1 as now
corrected: the comparison of drafts is to be run once more when the drafts are merged into `docs/references.bib`, and
the four shared keys named in item 5 still differ between drafts.
