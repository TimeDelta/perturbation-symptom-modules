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
