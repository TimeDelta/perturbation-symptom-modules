# The mouse and zebrafish source rulings of 25 and 26 December 2026

Status: the detail behind the rulings recorded in rows 9.93, 9.94, 9.121 and 9.190 on 26 December 2026. Row 9.93
stood at 16,049 of its 19,000 characters with seven rulings to record, so under the standing rule of 21 December
2026 the row carries the rulings and their words and this record carries the grounds. The owner's words are quoted;
everything else is this session's.

The rulings reached this session relayed through another of the owner's Claude sessions, and the owner confirmed
them in this one, in his words: "Yes, they're mine as written", given twice, for the eight quotes of rows 9.93,
9.94, 9.121 and the zebrafish source, and then for the three further rulings of 9.93 below.

## 1. Row 9.93, the three mouse sources beyond IMPC: seven rulings, and the row closes

Four were ruled on 26 December 2026:

- **IMPC takes the descendant rule, as MGI does.** His word: "Apply it".
- **MGI's untyped alleles are read, keyed to the gene.** His words: "Read them". This registers what the build
  already does: `experiments/build_mouse_source_reports.py` carries `--exclude-untyped-alleles` as a flag that is
  off unless named, and line 75 sets `include_untyped_alleles` to its negation, so untyped alleles are already read
  by default. Nothing is owed as a build.
- **The unlabelled symptoms' cells are left out of the calibration fit.** His words: "Leave them out".
- **The mouse sources run as the `--label-likelihood weighted` arm, rather than amending the registered loss.** His
  words: "Run it as the arm".

Three were ruled before that batch:

- **The bar stays at 20, and the two rows' wording is aligned** (25 December 2026). His words: "Keep 20, align the
  wording". The wording really did differ, and the difference is visible in the log: 9.93 read "the bar of 20
  positive and 20 negative cells for a species fit", 9.94 "the bar of 20 per species". Checked on 26 December 2026.
- **The penalty stays at 10, with its sensitivity reported** (26 December 2026). His words: "Keep 10, report
  sensitivity".
- **MP:0002169, "no abnormal phenotype detected", stays out as an absence** (26 December 2026), so the built default
  is unchanged and the genotypes stay in their own table. This too registers what the build does:
  `--count-no-abnormal-phenotype-as-absence` is a flag that is off unless named, and
  `mechanistic_pathway_learning/evidence/mgi_mouse_phenotypes.py` already describes the term as a statement about
  the whole genotype on whatever was examined. Nothing is owed as a build.

## 2. Row 9.94, species beyond mouse: three rulings as built, and the row closes

**The species priority stays nearest-to-human, the pan-neuronal fly RNAi allowance stays, and the weak classes stay
off**, all three as built. His words: "All three as built".

The row's fourth item was not a ruling but RGD's licence, which is settled separately and on its own evidence: RGD's
data are CC BY 4.0 in RGD's own words, read on 26 December 2026 in the RGD database paper (Vedi et al. 2023,
doi:10.1093/genetics/iyad042, page 11) from the copy the owner supplied, and recorded in `docs/data_sources.md` and
in section 11.2 of `docs/label_source_review.md`. Until that day the row rested on Bioregistry alone.

## 3. Row 9.121, the sweep for lost or misfiled compounds: two rulings, and the row stays open

**C1's salt and ester forms are merged, and aspirin and diflunisal are left out.** His words: "All three".

**There is no ruling on lisuride, and none is written.** Lisuride was the third item of the batch his "All three"
answered, and the recommendation was withdrawn after he had answered it, so his answer covers two items and not
three. A later session that reads "All three" against a batch of three should not take the third as settled.

## 4. Row 9.190, the Thyme 2018 zebrafish screen as a new source

**All four assay-to-symptom mappings are kept, with the three weak ones behind a filter, and that filter is off by
default.** His words: "I think keep all the mappings but have a separate filter in case I find more sources in the
future", and, asked whether the filter is on or off by default, "Off by default". The filter matches the weak
classes 9.94 already carries.

The four mappings: prepulse inhibition to psychosis; position in the well, as edge preference, to anxiety; movement
frequency by day against night, to psychomotor retardation, hyperactivity and the sleep-side symptoms; and tap
habituation to cognitive impairment. All four symptom ids exist in the project's symptom configs, checked on
26 December 2026.

**What is not settled, and must not be recorded as though it were.** The four mappings are the proposing session's
own judgement, put to the owner as such. **They were not curated from Thyme et al. 2018**, and nothing here records
them as sourced. Under the owner's rule of 25 October 2026 turning what a source says into a curated claim is
research and runs on Fable, so that pass is owed before any mapping is called sourced. The screen's licence is
likewise unverified here: it has not been read in this session, and verifying it runs on Opus under the rule of
8 December 2026.

**The build is owed and is not done:** a crosswalk, a loader and a licence notice naming Thyme et al. 2018, since
attribution is a condition of a CC BY licence if that is what the screen carries. Only the ruling is recorded now.

## 5. Added 26 December 2026: the screen's data licence is verified, and section 4's "unverified" is withdrawn

Section 4 said the screen's licence "is likewise unverified here". That was true of this container and false of the
project, and a reader could not tell the two apart. The licence is settled, and this session has now read it
first-hand, so the sentence is withdrawn and the provenance recorded in its place.

**Read in this session on 26 December 2026.** DataCite's record for the deposit's DOI, 10.5281/zenodo.2522485,
gives a `rightsList` of "Creative Commons Attribution 4.0 International", `rightsUri`
`https://creativecommons.org/licenses/by/4.0/legalcode`, `rightsIdentifier` `cc-by-4.0` under the SPDX scheme, and
a second entry "Open Access". The record is titled "Phenotypic landscape of schizophrenia-associated genes defines
candidates and their shared functions - behavior data", publisher Zenodo, 2018. Read with
`experiments/read_public_page.py` at `api.datacite.org/dois/10.5281/zenodo.2522485`, saved as
`data/raw/public_pages/b4cf5e4643e6f62e.txt`, sha256
`b4cf5e4643e6f62e9e43484325f2d5e6216a2195e56a2c19a6359a088b19b416`.

**Two reads of the same value by others, recorded as provenance and not as this session's.** The owner opened the
Zenodo record himself and read its Rights panel as "Creative Commons Attribution 4.0 International" with the CC BY
badge. Another of his sessions read the same `rightsList` at DataCite. All three readings agree, so there is no
disagreement to record under the rule for a second source.

**What the licence covers, which is narrower than the screen.** The deposit holds per-metric p-values with the
mean, variance and N for the control and mutant metrics; the raw behavioural and imaging data are stated to be
available on request only. So CC BY 4.0 covers the deposited summaries, and the raw data are not in hand.

**The code is under a different grant and must not be conflated with the data.** The analysis code at
`github.com/sthyme/ZFSchizophrenia` is reported to be MIT. **This session did not verify that**: GitHub access for
that repository is not enabled here, and it was not read another way. It is recorded because the distinction
matters and was nearly lost once already, with RGD, whose data are CC BY 4.0 while its software is GPL v3.

**What is still owed is unchanged.** The four assay-to-symptom mappings remain the proposing session's own
judgement, recorded as not sourced, and a Fable pass owes that curation before any of them is called sourced.

## 6. Added 27 December 2026: the descendant rule as built, and the double-count it uncovered

Section 1's ruling ("Apply it") was built on 27 December 2026. The grounds are kept here rather than in row 9.93,
the row being within 600 characters of the log's ceiling.

**What was built.** The four MP helpers moved from `evidence/mgi_mouse_phenotypes.py` to a new
`evidence/mp_ontology.py`. IMPC could not import them where they were: MGI imports `CrosswalkRow`,
`VALIDITY_RUBRIC` and `VALIDITY_READ_BY_DEFAULT` from `impc_knockout_phenotypes`, so a reverse import is a cycle.
MGI and IMPC now import from the new module and MGI re-exports the old names, which is how
`cross_species_reports.py` still reaches the walk for RGD-rat without being changed. All three run one
implementation. `build_reports` gained `children` and `exclusions`; with both left out a crosswalk term reaches
itself and nothing below it, so the default is what every run before this date did, and the 22 existing tests of the
two mouse files passed untouched. `scripts/rebuild_data_layer.sh` passes `--mp-obo` on the v5 stage only; the
v4-era coarse stage stays on exact terms, since giving it the rule would change a table the slice-era tests read.
MGI's exclusions file needs no IMPC counterpart: every `ancestor_in_crosswalk` it names is in the fine crosswalk
IMPC reads, which a test asserts. The excluded terms themselves are descendants and so are in no crosswalk row.

**The defect an adversarial review of the change found.** Where one crosswalk row lists both a term and an ancestor
of that term, the walk reaches the term twice and appended the row twice, so the same report was written twice under
one `report_id` - which decision 7 of `docs/evidence_reports_spec.md` pins as unique - and the positive was counted
twice. The fine crosswalk's anxiety rows are that shape: MP:0001363 with its child MP:0002797, and MP:0001364 with
MP:0020870, so every thigmotaxis annotation was affected. It is finding 19 of the 28 November 2026 review, measured
there at 2,075 MGI-literature rows over 1,999 ids and 121 RGD-rat rows over 118. The defect predates this work and
belonged to the walk, not to IMPC.

**The ruling on where to fix it.** Landing IMPC's walk on top of it would have carried a known, filed defect to a
fourth source, so the fix went in at the root. Asked whether to keep it there or confine it to IMPC, the owner
answered "Keep the root fix" (27 December 2026). A row now contributes each term it reaches once, and a term reached
both as itself and through an ancestor is recorded as itself, the crosswalk listing it directly being the truer
provenance.

**What this changes in the built tables, and what is not known.** The next rebuild will write fewer MGI-literature
and RGD-rat rows than the tables built before 27 December 2026, including release v0.5. That is the over-count going
away, not evidence lost: the rows removed are duplicates of rows that remain, under report_ids that were never meant
to repeat. The size of the change is **not measured**. No builder was run end to end for this work, the container
holding no `data/processed` and no `data/raw`, so the counts above are the review's, taken on the pinned files when
finding 19 was written, and are not a measurement of today's graph.

## 7. Added 27 December 2026, later: the effect measured, which section 6 said was not known

Section 6 said the effect on the built tables was not measured, the container holding no raw inputs. The owner
pointed out that this is the container where those directories are filled. `data/raw` was in fact present with HGNC
and the saved pages; `mp.obo` and the two IMPC release files were not, and `data/processed` did not exist. The three
were fetched from the addresses `scripts/fetch_raw_sources.sh` pins (`mp.obo` verified against its pinned SHA-256,
`93bacc7a...`; the IMPC files from the EBI FTP host under the owner's exception of 22 October 2026), and the build
was run against the v0.5 release graph instead of `data/processed/graph_full`. Section 6's "not measured" is
therefore withdrawn, and what follows replaces it. **The measurement is on the v0.5 release graph and IMPC release
24.0, taken 27 December 2026**, and is not a measurement of a full v5 rebuild.

**The descendant rule on IMPC, fine crosswalk.** Positives 1,275 to 1,393, so **118 more**; negatives 21,461 to
21,400, so 61 fewer, those being candidate negatives now set aside because the gene does carry a hit for the symptom
through a descendant (blocked negatives 1,108 to 1,169); report rows 22,736 to 22,793, a net 57; human genes with
reports 5,457 to 5,458. Every new row falls on hyperactivity/induces.

**All of it comes from one term.** Of the 10 terms the walk newly reaches that the crosswalk does not list, IMPC
release 24.0 asserts only MP:0002574, increased vertical activity. The other nine, among them the five aggression
subtypes, polyphagia and impaired spatial working memory, are asserted for no gene in this release, so the rule's
reach is wider than its present effect. **Row 9.93's figure of 204 is exactly right**: MP:0002574 carries 204
assertion rows over 178 mouse genes in release 24.0, and the 118 report rows are what survives mapping to a
one-to-one human orthologue that is a gene node of the v0.5 graph. The row's 204 and these 118 are different
quantities, not a disagreement. The eight exclusions are unreachable, as intended.

**What the double-count fix prevented here, which was not hypothetical.** IMPC asserts both thigmotaxis terms
heavily: MP:0002797 in 124 assertion rows and MP:0020870 in 617. Running the walk with the logic exactly as it stood
before the fix gives 1,608 positives against the fixed 1,393, so **the fix prevents 215 duplicate rows on IMPC
alone**, every one of them from those two terms, which the anxiety rows list beside their parents. Had the walk
landed without the fix, those 215 would have gone into the table under report_ids that repeat. Both builds as they
now stand hold unique report_ids: 22,736 of 22,736 and 22,793 of 22,793.

**Still not measured.** MGI-literature and RGD-rat, the two sources whose counts the fix also changes. Their raw
inputs were not fetched, so the 2,075-over-1,999 and 121-over-118 figures of finding 19 remain the review's, taken
on the pinned files, and this session has not reproduced them.
