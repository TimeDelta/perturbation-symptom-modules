# Is the EC number or the protein the right key for a curated pH optimum? Isozymes across compartments, how BRENDA attaches pH optima to proteins, and orthologue substitution (decision 9.135; Fable pass, 7 December 2026)

Status: a research record, written and verified on Fable (Fable 5.2, `claude-fable-5-2`) on 7 December 2026: a research
pass, its check by a second Fable pass the same day (verdict "Holds with corrections"), and this record, in which every
correction of the check is applied in place (section 0.3) and every item the check lists as missed is added where it
belongs, marked "(added by the check of 7 December 2026)" (section 0.4). Nothing here is built or ruled:
`docs/open_decisions.md`, the code and the data layer are not edited, and sections 4 and 6 are findings, options and
questions for the owner, not a decision. The repository was read at commit `f79c98c4` (`origin/main`, worktree
`land-1204`); the pass's report named `ebd7f8a2`, the check found the worktree at `f79c98c4`, and the files measured are
the same at both (every count reproduced in the check). Working log:
`ph_optimum_isozymes_and_brenda_2026-12-07.progress.md` beside this file (the pass's log, the check's log and the log of
the step that wrote this record). The step times in the pass's log (to "16:35 UTC") are not clock times: the reader's
records show its pages requested from 14:40 to 14:51 UTC, and the report was last written at 15:08 UTC.

**Added 8 December 2026: this record is dated, and it has had a second check.** It was written against `f79c98c4`,
before the owner's rulings of 7 December 2026 reached row 9.135 of `docs/open_decisions.md`. On `origin/main` at
`5a6cd996` (read 8 December 2026; the row's emphasis is dropped in these quotations) the row says: "Curation is per
protein, not per EC number (the owner, 7 December 2026: "curate per protein"), which replaces the 6 December sentence
above that the optima are curated per EC number"; "Ruled 7 December 2026, the fallback for an enzyme with no measured
human optimum, which replaces the compartment's resting pH as its centre (the owner: "i don't like the idea of using
the resting pH of the compartment as the optimum. that implies multiple optimal pH if the enzyme is in multiple
compartments"): first, the same protein measured in another species. Failing that, an optimum and a width learned per
protein and shared across every compartment the protein acts in (the owner: "i prefer different species option as
first fallback with jointly learned optimum and width across all compartments where that isn't available", and "i
meant per protein")"; "The learned optimum starts at the mean resting pH of the compartments the protein appears in
(the owner, 7 December 2026: "starting value: mean pH across compartments in which it appears")"; "Those compartments
are the protein's sourced localisation, and Human-GEM's placements of its reactions only where no source localises it
(the owner, 7 December 2026, asking "what about taking compartments from sourced localization?", then "sourced
localization is fine", and "3 yes" to the fallback)"; "Each localisation is checked against a second independent
source, as every hand-curated value is"; and "The width's start and bounds wait for the curation pass (the owner, 7
December 2026: "4 wait for the curation pass")". Sections 0.1, 0.2 (point 4), 1.3, 4.3 and 4.5 describe the row as it
stood at `f79c98c4` and are left as history; the notes dated 8 December 2026 in them repeat the row and rule nothing.
The second check (`ph_optimum_isozymes_and_brenda_2026-12-07.check.md`, verdict "Holds with corrections", findings B1
to B10) and what was corrected after it are in section 7; pages read on 8 December 2026 by the step that applied the
corrections are beside this file in `ph_optimum_isozymes_and_brenda_2026-12-07_pages/fix_step/`.

Saved pages, at the time of writing in the session's scratch directory
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/` and to be
moved with this record by the session that lands it: `ph_optimum_1207/pages/` (the pass; each page named by the first
16 hex digits of its SHA-256, with the reader's record of address, time and SHA-256 beside it),
`ph_optimum_1207/work/` (the UniProt flat files and the pass's scripts), `ph_optimum_1207/pages_verify_B/` (the check:
two Crossref records, the UniProt entry Q6UWV6 and three full texts from the PubMed connector as `fulltext_*.json`),
and `records_1207/bib_pages_B/` and `records_1207/bib_pages_B_openalex/` (the Europe PMC and OpenAlex records read for
the bibliography entries). Abstracts read in the PubMed connector, and abstracts and excerpts returned by a Consensus
search, have no saved copy: their quotations are held in the working log only. No source refused the reader: every
failure met was transient (connection resets, HTTP 500, timeouts), and each is listed in section 5. No page read
carried text addressed to an AI assistant. (Added 8 December 2026: that is true of 7 December. On 8 December
`www.sciencedirect.com` refused the journal's guide for authors and the article page of Brown et al. 1970, HTTP 403
each, and the publisher's page of Kornhuber et al. answered HTTP 202 without the article; section 6, items 9 and 10.
The article page of Brown et al. 1970 was first requested on 8 December 2026, by the recheck; section 7.5. No page
read on 8 December carried text addressed to an AI assistant.)

How to read the source notes. "Abstract" means only the abstract was read, in the PubMed connector unless the note
says Europe PMC or Consensus; "full text" names where it was read; "excerpt (Consensus)" means sentences of the full
text as a Consensus search returned them, not the whole paper. Abstracts and bibliographic details marked "PubMed" are
according to PubMed. UniProt entries were read as flat files from `rest.uniprot.org` on 7 December 2026. Every UniProt
optimum below is a curator's reading of the paper it cites, so UniProt and that paper are one line of evidence, not
two; where the paper's own abstract or text was read it is quoted, and where it was not the row says so. Every
quotation is word for word as the check confirmed it, or, for the quotations the check added, as the check recorded it;
where a quotation could not be re-opened by the check or by this step, the text says so beside it. Bibliography keys
are those of `docs/references.bib`; none of the 42 works cited was held there at `f79c98c4`, and the 42 new entries are
in `ph_optimum_isozymes_and_brenda_2026-12-07.bib` beside this file, to be added in the commit that lands this record.
(Added 8 December 2026, correction B7: eleven of the 42 keys are also in the bibliography drafts of the other two
pH-optimum records of this date, ten in `ph_optimum_compartment_tracking_2026-12-07.bib` and six in
`ph_optimum_predictors_2026-12-07.bib`; since 8 December 2026 each of the eleven is one settled entry, identical in
every draft that holds it, and one entry per key is kept at landing; section 7.)
No number here was measured on a graph build: the measurements are on two files, named with their dates where they are
used (sections 2.1 and 1.5).

## 0. Summary

### 0.1 The question

Decision 9.135 was ruled on 6 December 2026: an enzyme with a sourced pH-activity curve takes its own optimum and
width, and an enzyme with none keeps its compartment's resting pH as the centre (added 8 December 2026: that second
clause was replaced by the owner's ruling of 7 December 2026, quoted under Status; the sentence is the row as it stood
at `f79c98c4`). That needs a table of sourced optima.
This pass asked what the table's key should be (the EC number or the protein), given that isozymes sharing an EC number
can sit in different compartments; how BRENDA, the likeliest bulk source, attaches a pH optimum to a protein; and
whether an orthologue's measured optimum can stand in for a missing human one.

### 0.2 Findings

1. **The EC number is the wrong key; the protein (UniProt accession) is the right one, and a row is needed per
   (protein, reaction or substrate, direction).** In three human families (sphingomyelinases EC 3.1.4.12, ceramidases
   EC 3.5.1.23, sialidases EC 3.2.1.18) proteins sharing one EC number have optima about 2.5 to 5 pH units apart and
   sit in
   different compartments, each on at least two readings. A fourth family (alpha-glucosidases EC 3.2.1.20) is an
   example only in a weak sense. (Sections 1 and 4.1.)
2. **BRENDA attaches a pH optimum to (EC number, organism, protein entry), and the protein entry often has no
   accession.** Its own documentation says that where no optimum is reported "the pH of the assay is given instead".
   Published counts (all organisms): 11,174 of 49,227 optimum entries reached a UniProt sequence, and 978 of a test
   sample of 1,971 were "assay at" rows. BRENDA can feed a curated table but cannot be joined to it mechanically.
   (Section 2.)
3. **A protein key removes the "multiple optima" contradiction for an enzyme with a sourced curve, but "one protein,
   one curve, in every compartment" is an approximation and not a measured fact.** For SMPD1 and for cathepsin B the
   same protein shows different apparent pH behaviour by substrate, reaction or form. (Section 4.2.)
4. **The compartment's resting pH carries information about optima on average and is unreliable for an individual
   enzyme**, by one to three units in sourced cases in the cytosol, the endoplasmic reticulum and the lysosome. None of
   the four alternatives to that fallback is shown to be accurate. (Section 4.3. Added 8 December 2026: "that
   fallback" is the one ruled on 6 December 2026; the ruling of 7 December 2026 quoted under Status replaced it.)
5. **A Human-GEM "or" rule has to be resolved per compartment before any optimum is looked up**: the model file read
   copies one rule over every isozyme onto the reaction node of each compartment. (Sections 1.5 and 4.4.)
6. **Orthologue substitution is used for other kinetic constants; no source describes it for pH optima, and no
   systematic comparison of human and rodent optima was found by either pass.** Six single-enzyme comparisons split:
   three agree, two differ, one agrees roughly. (Section 3.)

### 0.3 The check's corrections and where each is applied

The check (`B_isozymes_and_brenda.verify.md`; its progress log is part B of the working log) re-opened the saved
BRENDA pages, the 17 UniProt flat files, the BRENDA subset counts, the Human-GEM rules, 26 abstracts and five full
texts, found every quotation it could re-open word for word and every count reproduced, and made eight corrections.
Each is applied in place:

| | Correction | Applied in |
|---|---|---|
| C1 | The alpha-glucosidase family is weaker than stated: Fujimoto 1976 calls both forms acidic, its pH 6 form is not assigned to a gene and may as well be GANAB; what stands is GAA about 4.5, MGAM 7 on UniProt alone, GANC no measured optimum | section 1.4 (heading, table, closing paragraph); section 4.1; section 0.2, point 1; section 6, points 1 and 2 |
| C2 | ASAH2 does not show that the optimum moves with the substrate; the line is removed and the point rests on other sources | section 1.2 (closing list); section 4.4, item 4 |
| C3 | The SMPD2 row omitted contrary evidence on its location and its activity; four proteins have an optimum read somewhere, SMPD2 none and a disputed role | section 1.1 (heading, table, the paragraph under it); section 4.4, item 1; section 6, point 1 |
| C4 | Hofmann 2000's abstract does not establish the species of the enzyme whose "neutral pH optimum" it reports | section 1.1 (table); section 6, point 2 |
| C5 | Gabriško 2020 was quoted selectively: the same abstract reports GANC in the nucleoplasm and cytoplasm from Human Protein Atlas data | section 1.4 (table); section 6, point 1 |
| C6 | "One protein, one curve, in every compartment" is an approximation, and SMPD1 shows why; Kornhuber 2015 is the independent second source for SMPD1's optimum | section 1.1 (table and the two bullets); section 4.2 |
| C7 | Section 4.3 was one-sided: population-level evidence points the other way, and the balanced statement is that the compartment's pH is informative on average and unreliable for an individual enzyme | section 4.3; section 1.3 (closing paragraph); section 0.2, point 4 |
| C8 | Small points: "near neutral" for the endoplasmic reticulum carried no source; the pass's log times are not clock times; the commit; Lecaille et al. is the February 2020 issue | section 1.2 (closing list); the Status paragraph; section 3.2 (table) and section 5 |

### 0.4 The items the check lists as missed and where each is added

| | Item | Added in |
|---|---|---|
| M1 | Published counts of how BRENDA's optima link to proteins and how many are assay pH (Gado 2025; Zaretckii 2024) | section 2.1; section 2.2; section 4.4, item 5; section 6, point 5 |
| M2 | SMPD2: Tomiuk 2000 and Sawai 1999 | section 1.1 |
| M3 | SMPD1: Jenkins 2009's text and Kornhuber 2015 | section 1.1; section 4.2 |
| M4 | One protein in several compartments with a different optimum per activity: cathepsin B | section 1.6; section 4.2; section 4.4, item 4 |
| M5 | Lysosomal enzymes whose optima are neutral to alkaline (Butor 1995) | section 1.6; section 4.3 |
| M6 | An orthologue reading for GAA with substrate and salt dependence (Palmer 1971) | section 1.4; section 3.2; section 4.4, item 4 |
| M7 | ENPP7's UniProt entry | section 1.1 (table); section 1.5 |
| M8 | A localisation that depends on the complex (NEU1; Milner 1997) | section 1.3; section 4.4, item 3 |
| M9 | What neither pass found | section 3.4; section 6, points 3, 4 and 5 |

The check's assessment of the conclusion (its section 4) is carried into sections 4.1 to 4.4, each sentence marked.

### 0.5 What the step that wrote this record re-opened, and two observations of its own

Building the bibliography entries, this step read the PubMed record of every work PubMed holds (40 of the 42; the
other two take Crossref confirmed against OpenAlex) and the Europe PMC record of each, and compared the two by script:
PubMed id, year, volume, pages, title, first author and number of authors agree for all 40, the differences being of
naming only (they are in the working log, part C). A script searched every quotation that a bibliography note takes
from an abstract in the Europe PMC record's abstract, and found each one word for word; that covers the abstract
quotations of sections 1 to 4, including those the check added from Tomiuk 2000, Sawai 1999, Talley and Alexov 2010,
Chan and Warwicker 2009, Yoon 2022, Yoon 2021, Butor 1995 and Palmer 1971. The quotations from the three full texts
the check saved (Coant 2017, Zaretckii 2024, Escoffier 2026) were searched in those copies and found, three of them
with markup the passes had not carried (reference marker, tilde, quotation marks), now given as the copy has them. A
second script searched every quotation in this record in the pass's report, the check, their logs and the saved
copies, so that none was altered in transcription. This step did not re-open: the BRENDA pages, the UniProt files, the
measured counts, the full texts of Zhou 2016 and Roig-Zamboni 2017, or the sentences read only as Consensus excerpts
(named in section 6, point 9). Two observations are this step's own and are marked where they are used: PubMed's
subject headings for Butor 1995 name rats and no humans (section 1.6), and bioRxiv lists no published version of the
excluded preprint (section 1.4).

## 2. How BRENDA records a pH optimum (placed first, because it frames the rest)

The section numbers are the pass's, kept so that the check's references to them still resolve; section 2 comes before
section 1 as it did in the pass's report.

### 2.1 The field is attached to an EC number and an organism, and to a protein accession only where BRENDA has one

- BRENDA's field documentation (`brenda-enzymes.info/datafields.php`, read 7 December 2026, saved
  `pages/baf4dabef1eff262.html`): "pH Optimum The pH optimum is the value of maximal activity, given with one decimal
  place. The commentary gives, if available, information on specific assay conditions, or if this value is valid for
  isozymes, wild-type or mutant enzymes. If the enzyme has a second optimum, this will be mentioned here. **If the
  optimal pH is not mentioned in the literature, the pH of the assay is given instead.**" (emphasis the pass's).
- The schema of the JSON download (`brenda-enzymes.info/schemas/docs/1.1.0/brenda.schema.html`, saved
  `pages/612b9a4e45d228fd.html`): `ph_optimum` is "The pH where the enzymes activity is at its maximum", an array of
  numeric datasets; `ph_range` is "pH range in which the enzyme is active"; each dataset points at entries of the EC
  entry's `proteins` object, "Protein/gene accessions associated with the data field", whose accession `source` is one
  of "uniprot" or "genbank".
- What that looks like in the release the repository holds (measured by the pass on
  `data/brenda/brenda_2026_1_human_regulation_subset.json.gz`, BRENDA release 2026.1, on 7 December 2026, and
  recomputed by the check on the same file at `f79c98c4`): a record carries `value`, `comment`, `proteins` (ids into
  the EC entry's protein list) and `references`. A protein entry carries `organism`, `references`, and `accessions`
  only sometimes. Of the 5,041 protein entries in the subset (4,998 with the organism "Homo sapiens" exactly; the
  other 43 carry strings such as "no activity in Homo sapiens"), 3,408 carry an accession and 1,633 do not; among the
  4,998, 3,407 and 1,591. 1,586 of the 1,806 EC entries hold an accession-less "Homo sapiens" entry (1,615 if the
  other strings are counted); 618 EC entries hold more than one distinct human accession (619 likewise). (Corrected 8
  December 2026, B2: the record had given 3,408, 1,633, 1,615 and 619 as counts of "Homo sapiens" entries, and they are
  counts over all 5,041; recomputed on the same file on 8 December 2026 by the check of this record and again by the
  step that applied its corrections.) Of the regulation records that name a protein entry of the subset, 84,060 name
  only accession-less ones and 65,066 name at least one with an accession (recomputed on 8 December 2026 by the check
  of this record and by the step that applied its corrections: both reproduce, 1,364 of the 65,066 naming both kinds
  of entry). These counts are for the six regulation fields the subset keeps, not for `ph_optimum`,
  which the subset does not hold (section 2.3); they show the linkage pattern, and neither pass measured the share for
  pH optima on BRENDA's own files.
- **Published counts for the pH optimum field itself, all organisms and not human only (added by the check of 7
  December 2026).** `gado2025machine` (Nat Mach Intell; excerpt (Consensus); peer-reviewed journal article, not in
  PubMed): "Enzyme optimum pH data were retrieved from BRENDA for 49,227 entries on May 25, 2022. Protein sequences
  could be downloaded from UniProt for 11,174 of these entries. Multiple pHopt entries for the same sequence were
  replaced with the average value, if the range was less than 1.0 pH unit, or else the sequence was discarded"; and
  "those entries in the testing set that were annotated as "assay at" in BRENDA were removed to form a smaller "clean"
  testing set of 993 sequences" out of 1,971. So about 23 per cent of entries reach a sequence (the check's division),
  about half of a random sample of those are "assay at" rows (978 of 1,971, the check's subtraction), and some
  sequences carry entries a full unit or more apart. `zaretckii2024approaching` (full text, PubMed connector,
  PMC11421216, saved `pages_verify_B/fulltext__pmcid_PMC11421216_pmid_391971.json`): BRENDA holds "the protein name,
  EC number,[30] organism information, and, in rare cases, the UniProt accession identifier" (the "[30]" is the
  paper's reference marker, which the check's quotation left out; found in the saved copy by this step). The Gado
  sentences were read
  only as a Consensus excerpt and were not re-opened by this step.
- So BRENDA's unit is (EC number, organism, protein entry), where the protein entry is often "Homo sapiens, no
  accession" pooled over many papers. For EC 3.1.4.12 the subset lists one accession-less human entry citing 96
  references beside entries for O60906 (SMPD2), Q9NY59 (SMPD3), Q9NXE4 (SMPD4), P17405 (SMPD1), Q6UWV6 (ENPP7, the
  alkaline sphingomyelinase), Q92484 and others. A pH optimum attached to the accession-less entry can be assigned to
  an isozyme only by reading its comment or its paper.

### 2.2 A "pH Optimum" row is sometimes an assay pH, and BRENDA says so only in the comment

Three BRENDA literature-summary pages for human EC 3.1.4.12 (addresses from a web search; each page states "Release
2026.1 (March 2026)"; read 7 December 2026):

| BRENDA page | pH Optimum row as displayed | What it is |
|---|---|---|
| `literature.php?r=682983` (Bock et al. 2007), saved `pages/2e03a0377abb32b0.html` | "3.1.4.12 \| 7.4 \| - \| assay at \| Homo sapiens" | an assay pH |
| `literature.php?r=682246` (Duan et al. 2006), saved `pages/c2e0edf037128840.html` | "3.1.4.12 \| 9 \| - \| alkaline sphingomyelinase assay at \| Homo sapiens" | an assay pH, isozyme named only in the comment |
| `literature.php?r=692009` (Andersson et al. 2008), saved `pages/cd8c60b0903323f0.html` | "3.1.4.12 \| 9 \| - \| - \| Homo sapiens", with pH Range "7 \| 10 \| the activity of Alk-SMase expressed from the yeast has a similar pH dependency, being low at acid pH, increasing after 7 and optimal at 9.0" | a measured optimum; the isozyme is named only in the pH Range comment |

None of the three rows shows a UniProt accession on the page. One EC number, one organism, and rows at 7.4 and 9 (a
web-search summary of further BRENDA pages also reported a row at 5 "assay at"; neither pass read that page).
Averaging "human EC 3.1.4.12" rows would produce a number that belongs to no enzyme. The three papers named in the
table are BRENDA's references as its pages name them; they were not read and are not cited here as sources.

The published counts of section 2.1 put a size on this: in one random sample of BRENDA optimum entries that reach a
sequence, about half were "assay at" rows (added by the check of 7 December 2026).

**Consequence for the registered width.** The learned width's bounds come from "71 BRENDA rows over 25 EC numbers"
(`docs/item37_rulings_draft_2026-11-13.md`, line 1866; the same words are in row 9.135 of `docs/open_decisions.md`).
The draft line does not say which BRENDA field the 71 rows came from or whether "assay at" rows were filtered out;
neither pass traced it further, and it should be checked before more is taken from these fields. The check adds that
the counts of section 2.1 strengthen this warning (added by the check of 7 December 2026).

### 2.3 Licence

The repository's row (`docs/data_sources.md`, the BRENDA release 2026.1 row; rows 18 and 127 as the check read them)
records the licence as "CC BY 4.0, verified at the page the shipped README points to", quoting "The usage of the BRENDA
data is licensed under Creative Commons Attribution License CC BY 4.0", and the earlier assessment row quotes
`download.php`: "All copyrightable parts of BRENDA are licensed under Creative Commons Attribution License 4.0 (CC BY
4.0)". Both sentences cover the whole of BRENDA's data, so the `ph_optimum` and `ph_range` fields fall under the
licence the owner accepted on 14 October 2026; the three pages read on 7 December 2026 repeat it in their footer ("Use
of this online version of BRENDA is free under the CC BY 4.0 license"). The check read the rows and agrees with this
reading. What the row does **not** cover is the data on disk: the row's "what is taken" column names six regulation
fields, and the committed subset holds only those (its keys are `id`, `recommended_name`, `protein`, `reference` and
the six fields; no `ph_optimum`). Taking pH optima therefore needs the full release 2026.1 the owner supplied (not in
the worktree read; the pass did not look for it elsewhere and did not download BRENDA), a new derived table, and an
addition to the row saying so. That is an engineering and record step, not a new licence question.

## 1. Human isozymes that share an EC number, sit in different compartments and have different pH optima

The sphingomyelinase example the question started from holds, and three more families were checked. In every table,
"UniProt" is the entry's `SUBCELLULAR LOCATION` and `BIOPHYSICOCHEMICAL PROPERTIES: pH dependence` comments, quoted; the
EC number is the one in the entry's catalytic-activity lines. Where UniProt carries no pH comment the cell says so.

### 1.1 Sphingomyelin phosphodiesterase, EC 3.1.4.12 (holds; five human proteins carry the EC number; four have an optimum read somewhere, from about 5 to 9; SMPD2 has none and a disputed role)

| Protein | UniProt | Compartment (UniProt) | pH optimum, source 1 | pH optimum, source 2 |
|---|---|---|---|---|
| SMPD1, acid sphingomyelinase | P17405 | "Lysosome"; "Lipid droplet"; "Secreted" | UniProt: no pH comment. `zhou2016human` (full text, Europe PMC PMC5062611, saved `pages/5f3b0a577f65c89a.txt`): "its in vitro activity pH optimum is around 5 (ref. 11)" (a statement citing earlier work, not their own measurement) | `kornhuber2015secretory` (review; excerpt (Consensus)): "Given the optimal reaction rate of the enzyme in an acidic range of pH 5.0-5.5 (Spence et al., 1989; Mühle et al., 2013), activity in the neutral pH of blood or CSF of 7.4 appears counterintuitive." The independent second source for the optimum, 5.0 to 5.5 against Zhou's "around 5" (added by the check of 7 December 2026; the sentence is not in the abstract and was not re-opened by this step). Also `schissel1998secretory` (abstract): the secreted product of the same gene "has a sharp acid pH optimum using a standard in vitro SM-micelle assay" |
| SMPD2, neutral sphingomyelinase 1 | O60906 | "Cell membrane" (by similarity to mouse O70572). **Disagreement recorded, not settled** (added by the check of 7 December 2026): `tomiuk2000characterization` (abstract), on the enzyme overexpressed in HEK293 cells and in murine tissues: "Cell fractionation combined with immunoprecipitation studies localized the nSMase1 protein predominantly in the microsomal fraction. The enzyme colocalized with marker proteins of the endoplasmic reticulum and the Golgi apparatus ... Anti-nSMase1 antibodies did not affect the nSMase activity in the plasma membrane fraction" | UniProt: no pH comment | none read with a number: `tomiuk1998cloned` (abstract) names it a "neutral sphingomyelinase" without a value. **Whether it carries EC 3.1.4.12 flux in cells is disputed** (added by the check of 7 December 2026): `sawai1999function` (abstract): "The metabolism of ceramide and SM was not apparently affected in overexpressing cells ... These results suggest that the protein acts as lyso-PAF-PLC rather than lyso-PC-PLC or N-SMase in cells." **No optimum; one qualitative source; role disputed.** |
| SMPD3, neutral sphingomyelinase 2 | Q9NY59 | "Golgi apparatus membrane"; "Cell membrane" | UniProt: "Optimum pH is 7.5." (no reference attached to the comment, and no evidence code) | `hofmann2000cloning` (abstract): "The sphingomyelinase activity of nSMase2 has a neutral pH optimum, depends on Mg(2+) ions"; "colocalizes with a Golgi marker". The sentence is about "a second mammalian nSMase"; the abstract does not say which species' enzyme was assayed (the record's subject headings list humans, mice and rats), and the full text could not be read by either pass. **The species is not established from the abstract, so this is not shown to be a second source for the human enzyme.** |
| SMPD4, neutral sphingomyelinase 3 | Q9NXE4 | "Endoplasmic reticulum membrane"; "Golgi apparatus membrane"; "Nucleus envelope" | UniProt: "Optimum pH is 7.0." (PubMed 16517606) | `krut2006novel` (abstract): "is Mg2+-dependent and shows optimal activity at pH 7". Same paper as UniProt's reference, so one line of evidence read twice. |
| ENPP7, alkaline sphingomyelinase | Q6UWV6 (read by the check on 7 December 2026, saved `pages_verify_B/d013e6863f190f69.txt`; added by the check of 7 December 2026): EC 3.1.4.12 | "Cell membrane ... Localized at the surface of the microvillar membrane in small intestine enterocytes" | UniProt: no pH comment. BRENDA release 2026.1, `literature.php?r=692009` (its reference Andersson et al. 2008): pH Optimum "9", pH Range comment "low at acid pH, increasing after 7 and optimal at 9.0" | BRENDA, `literature.php?r=682246` (its reference Duan et al. 2006): "9 ... alkaline sphingomyelinase assay at", an assay pH and not an independent optimum. **The alkaline optimum rests on BRENDA alone; one source; thin.** |

So of the five proteins UniProt gives EC 3.1.4.12, four have an optimum read somewhere (SMPD1, SMPD3, SMPD4, ENPP7),
from about 5 to 9, and SMPD2 has none, with its localisation disagreeing between UniProt (by similarity) and the
measured human and mouse enzyme and its role as a sphingomyelinase in cells disputed.

Two further facts from the same family bear directly on the owner's objection to an enzyme having "multiple optimal
pH":

- **SMPD1 is one protein in two compartments, and its measured optimum is acid in both.** UniProt places it in the
  lysosome and, secreted, outside the cell ("This increase of the secreted form seems to be due to exocytosis of the
  lysosomal form"). `schissel1998secretory` measured the secreted enzyme with "a sharp acid pH optimum". It does not
  acquire a neutral optimum by being outside the cell. Centring it on each compartment's resting pH would give it an
  acid optimum in one place and a near-neutral one in the other, which is the "multiple optimal pH" the owner objects
  to, and it contradicts the measurement.
- **A single curve does not describe its activity in both places, because the acid requirement acts through substrate
  binding and the two forms differ after translation.** Same abstract of `schissel1998secretory`: the secreted enzyme
  "can hydrolyze and aggregate native plasma LDL at pH 5.5 but not at pH 7.4", yet LDL "extracted from human
  atherosclerotic lesions ... is hydrolyzed by S-SMase at pH 7.4 10-fold more than same donor plasma LDL". Two reviews
  (added by the check of 7 December 2026): `jenkins2009roles` (full text through the PubMed connector, PMC3488588,
  where the check of 8 December 2026 found both sentences, one after the other, in the copy the check of the
  compartment-tracking record had saved; the subscripts are written "K_m_" and "V_max_" there and the first sentence
  is followed by the reference marker "[65]"; on 7 December the pass had only the abstract and the check a Consensus
  excerpt; corrected 8 December 2026, B3): "Callahan et al. first reported that the requirement for acid pH for proper
  function actually involved mediating substrate binding (Km), not catalytic velocity (Vmax)"; "While L-SMase seems
  well suited to operate at the low pH of the endolysosomal compartment, S-SMase is proposed to participate in SM
  hydrolysis at the neutral pH of the extracellular milieu". `kornhuber2015secretory` (abstract): "the expression of a
  single gene, SMPD1, results in two forms of the enzyme that differ in several characteristics" (zinc requirement,
  glycosylation, half-life); and (excerpt (Consensus)), after the sentence quoted in the table: "Indeed, the ability
  of S-ASM to hydrolyze SM in a neutral milieu remains controversial". So even a per-protein optimum is a property of
  a protein with a given substrate presentation and form: the apparent profile depends on the substrate and its
  concentration. Kornhuber's excerpt was not re-opened by the step that wrote this record, and could not be on 8
  December 2026 (section 6, item 9).

### 1.2 Ceramidase, EC 3.5.1.23 (holds; five human proteins, optima from about 4.5 to 9.5)

| Protein | UniProt | Compartment (UniProt) | pH optimum, source 1 (UniProt) | pH optimum, source 2 |
|---|---|---|---|---|
| ASAH1, acid ceramidase | Q13510 | "Lysosome"; "Secreted" ("Secretion is extremely low") | "Optimum pH is 3.8-5.0 for the hydrolysis of N-dodecanoylsphing-4-enine ... Optimum pH is 5.5-6.5 for the synthesis of N-dodecanoylsphing-4-enine" (PubMed 12815059, 7744740) | `he2003purification` (abstract): "had an acidic pH optimum (4.5)". One of UniProt's two references (the other, `bernardo1995purification`, has no pH number in its abstract). Independently, `coant2017ceramidases` (full text, PubMed connector, PMC5330250): "AC has an optimal pH of 4.5" and, for the reverse reaction, "the optimal pH for this reaction is higher than the forward reaction at 6 instead of 4.5". |
| ASAH2, neutral ceramidase | Q9NR71 | "Cell membrane"; "Golgi apparatus membrane"; "Mitochondrion" with the note "The localization to the mitochondrion could not be confirmed (PubMed:15845354)"; "Secreted, extracellular exosome" | "Optimum pH is 7.5-9.5 for N-hexadecanoylsphing-4-enine (PubMed:10781606). Optimum pH is 7.5 for D-erythro-C12-NBD-ceramide (PubMed:16229686). Optimum pH is 7.5 for N-octanoylsphing-4-enine (PubMed:17475390)." | `elbawab2000molecular` (abstract): "catalyzes the hydrolysis of ceramide in the neutral alkaline range" |
| ACER1, alkaline ceramidase 1 | Q8TDN7 | "Endoplasmic reticulum membrane" | "Optimum pH is 8.0." (PubMed 17713573) | `coant2017ceramidases` (full text): "They identified the optimal pH being around 8.", citing the same Sun et al. 2008 as UniProt, so a second reading of one measurement |
| ACER2, alkaline ceramidase 2 | Q5QJU3 | "Golgi apparatus membrane" | "Optimum pH is 7.5-9.0." (PubMed 20089856) | number not confirmed by a second reading (`coant2017ceramidases` gives none; the paper's full text could not be fetched, Europe PMC answering HTTP 500) |
| ACER3, alkaline ceramidase 3 | Q9NUN7 | "Endoplasmic reticulum membrane"; "Golgi apparatus membrane" | "Optimum pH is 9.5." (PubMed 11356846) | number not confirmed by a second reading |

Independent of the numbers, the family as a whole: `coant2017ceramidases` (review; abstract and full text through the
PubMed connector, PMC5330250, the check's copy saved `pages_verify_B/fulltext__pmcid_PMC5330250_pmid_2777129.json`):
each of the five is described "with an Enzyme Commission number of 3.5.1.23"; "There are currently five known CDases
genes which are distinguished by the pH required for optimal activity (acid, neutral, and alkaline)"; its Table 1
gives the cellular localisation as Lysosome, PM, ER, Golgi and ER/Golgi (the check could not re-open the table, which
the connector's text does not carry; the abstract states the same localisations); and from the abstract: "five human
ceramidases encoded by five different genes have been identified ... These ceramidases are classified according to
their optimal pH for catalytic activity. AC, which is localized to the lysosomal compartment ... Neutral ceramidase,
which is localized to the plasma membrane ... ACER1 which can be found in the endoplasmic reticulum ... ACER2,
localized to the Golgi complex ... ACER3, also localized to the endoplasmic reticulum and the Golgi complex". A second
review, `parveen2019role` (abstract), gives the same five genes and adds "the subcellular localization of ASAH2
remains controversial".

Review status of `coant2017ceramidases`: *Advances in Biological Regulation* publishes invited reviews, and neither the
pass nor the check (one search) found the journal's review policy, so its peer review is not determined. By the
standing rule for such a work it is not cited alone: each use above is also backed by UniProt or by
`he2003purification`.

**Disagreement recorded, not settled:** `elbawab2000molecular` called ASAH2 "a mitochondrial enzyme"; UniProt says that
localisation "could not be confirmed"; `coant2017ceramidases` puts it at the plasma membrane; `parveen2019role` calls
it controversial. A localisation table would carry ASAH2 with that note.

Two things this family shows beyond "isozymes differ":

- **The optimum is not always the compartment's resting pH.** ACER1 and ACER3 sit in the endoplasmic reticulum with
  optima of 8.0 and 9.5 by UniProt's reading. The repository's own table gives the endoplasmic reticulum a resting pH
  of 7.2 (`mechanistic_pathway_learning/graph/compartment_resting_ph.py`, `RESTING_PH_BY_COMPARTMENT`, at `f79c98c4`);
  `loell2018marginal` (excerpt (Consensus), as the check read it) tabulates ER 7.2, Golgi 6.4, lysosome 4.7,
  mitochondrion 8.0 and cytosol 7.2 from an earlier compilation. The fallback "centre on the compartment" would be
  wrong for these two enzymes by about one to two pH units, in the direction of over-stating their activity at rest.
  How often this happens is taken up in section 4.3.
- **One protein, two optima for the two directions of one reaction** (ASAH1: 3.8-5.0 for hydrolysis, 5.5-6.5 for
  synthesis). A reversible Human-GEM reaction node has one weight.

The pass also read ASAH2's row as showing that the optimum moves with the substrate. It does not: UniProt gives a
range of 7.5 to 9.5 for one substrate that contains the single value, 7.5, given for the other two, which is
compatible with one optimum near 7.5 and a flat top. Substrate dependence is supported by other sources (SMPD1 on
modified lipoprotein, section 1.1; NEU2, section 1.3; cathepsin B, section 1.6; rabbit acid alpha-glucosidase,
section 1.4), so the general point stands without ASAH2.

### 1.3 Sialidase (neuraminidase), EC 3.2.1.18 (holds; NEU2 is the clearest sourced case of an optimum far from its compartment's pH)

| Protein | UniProt | Compartment (UniProt) | pH optimum, source 1 (UniProt) | pH optimum, source 2 |
|---|---|---|---|---|
| NEU1 | Q99519 | "Lysosome lumen"; "Lysosome membrane"; "Cell membrane". **A localisation that depends on the complex** (added by the check of 7 December 2026): `milner1997identification` (abstract): "immunofluorescence staining of COS7 cells expressing recombinant G9 shows localization of this sialidase exclusively to the endoplasmic reticulum" | "Optimum pH is 4.6." (PubMed 9020182) | `milner1997identification` (abstract): "shows optimal activity at pH 4.6". Same paper as UniProt's reference; the 4.6 was measured on the enzyme expressed in insect cells without its partners (added by the check of 7 December 2026). |
| NEU2 | Q9Y3R4 | "Cytoplasm, cytosol" | "Optimum pH is 5.6." (PubMed 14613940) | `tringali2004properties` (abstract): "The optimal pH was 5.6"; "HsNEU2 worked at pH 7.0 with an efficiency (compared with that at pH 5.6) ranging from 4% (on GD1a) to 64% (on alpha(1)-acid glycoprotein)". Same paper as UniProt's reference. |
| NEU3 | Q9UQ49 | "Cell membrane"; "Membrane, caveola"; "Early endosome membrane"; "Recycling endosome membrane"; "Lysosome membrane" | "Optimum pH is 4.5-6.5." (PubMed 10405317, 11298736) | number not confirmed by a second reading (neither abstract states it) |
| NEU4 | Q8WWR8 | isoform 1 "Cell membrane", "Endoplasmic reticulum membrane", "Mitochondrion membrane"; isoform 2 "Mitochondrion inner membrane", "Lysosome lumen" | "Optimum pH is 3.2." (PubMed 14962670) | `monti2004molecular` (abstract): activity "in the acidic range of pH", no number. The value 3.2 rests on UniProt's reading. |

The four compartments named by a review: `monti2010sialidases` (abstract): "the lysosomal (NEU1), the cytosolic
(NEU2), and plasma membrane- and intracellular-associated sialidases (NEU3 and NEU4)". This is a book-series review
whose peer review could not be determined from the record, so by the standing rule it is not relied on alone;
UniProt's location comments, each with its own primary references, say the same.

**NEU2 is a direct, sourced counter-example to the fallback of decision 9.135 for an individual enzyme** (the fallback
as ruled on 6 December 2026; added 8 December 2026: replaced by the ruling of 7 December 2026 quoted under Status). It
is a cytosolic enzyme, in a near-neutral compartment (7.2 in the repository's table), whose measured optimum is 5.6
and which keeps 4 to 64 per cent of its activity at pH 7.0 depending on the substrate. An enzyme with no sourced curve
that was like NEU2 would be given full activity at rest by the fallback, when the measured enzyme works well below its
maximum there. It is one enzyme; it shows the fallback's assumption can fail by well over one pH unit, and does not
show how often it does. The population-level evidence, which points the other way on average, is in section 4.3.

### 1.4 Alpha-glucosidase, EC 3.2.1.20 (an example only in the weak sense: GAA about 4.5 on one abstract and an orthologue, MGAM 7 on UniProt alone, GANC with no measured optimum)

| Protein | UniProt | Compartment | pH optimum, source 1 | pH optimum, source 2 |
|---|---|---|---|---|
| GAA, lysosomal acid alpha-glucosidase | P10253 | UniProt: "Lysosome"; "Lysosome membrane" | UniProt: no pH comment. `fujimoto1976two` (abstract), in cultured amniotic fluid cells with 4-methylumbelliferyl-alpha-D-glucopyranoside: "two major forms of alpha-glucosidase with somewhat overlapping acidic pH optima; one with pH optimum at 4.5 is deficient in Pompe's disease (type II glycogenosis), while one with pH optimum at 6.0 is not affected in this disease" | no second measured optimum for the human enzyme. An orthologue reading agrees (added by the check of 7 December 2026): `palmer1971substrate` (abstract), rabbit muscle acid alpha-glucosidase: "The pH optimum at 2mm-Na(+) was 4.5 (maltose) and 5.1 (glycogen) ... At 200mm-Na(+), the pH optimum was 4.8". It is not a second human source, and it shows the optimum moving by 0.6 units with the substrate within one enzyme. `roigzamboni2017structure` (full text, Europe PMC PMC5653652, saved `pages/1b2d257a4afa73e5.txt`) assays the recombinant human enzyme in "100 mM Na-acetate pH 4.0", an assay pH. **One human source for the optimum; thin.** |
| GANC, neutral alpha-glucosidase C | Q8TET4 | UniProt: no location comment extracted. `gabrisko2020silico` (abstract): "Its subcellular localization and its physiological function have not been reported in scientific literature yet", and, further on in the same abstract, from Human Protein Atlas data the author did not generate: "Unlike GANAB, GANC seems to be expressed in the nucleoplasm and in the cytoplasm where it colocalizes with actin filaments" | UniProt: no pH comment. `gabrisko2020silico` (abstract): "able to release the terminal glucose from maltotriose and glycogen at neutral pH" | **No measured optimum.** The pH 6.0 form of `fujimoto1976two` is called acidic by that abstract and is not assigned to a gene; equating it with GANC was the pass's inference, and it may as well be GANAB, which UniProt puts under another EC number (below). |
| MGAM, maltase-glucoamylase | O43451 | UniProt: "Apical cell membrane ... Brush border" (an enzyme of the intestinal brush border, outside the cell) | UniProt: "Optimum pH is 7. Has substantial activity at acidic pH." (PubMed 18356321) | number not confirmed by a second reading (that paper's abstract has no pH statement). **UniProt's reading only.** |

GANAB does not belong here: UniProt gives GANAB (Q14697) EC 3.2.1.207, not 3.2.1.20. The full text of the GANC cloning
paper (`hirschhorn2002computer`) could not be read by either pass: the PubMed connector returned "PMC sent no full
text" and Europe PMC's full-text service timed out.

What stands for EC 3.2.1.20: GAA about 4.5 (one 1976 abstract; a rabbit orthologue agrees), MGAM 7 (UniProt's reading
only), GANC no measured optimum, only the word "neutral". The check searched for a second human number for GAA and
found none (added by the check of 7 December 2026): the abstracts of Beratis et al. 1978 (PMID 34626) and 1980 (PMID
6770674) mention the pH optimum without a value, and a 2023 preprint that compares optima (Martiniuk et al., bioRxiv,
doi 10.1101/2023.12.27.573457, version 1, posted 28 December 2023) is older than 18 months, and bioRxiv's record lists
no published version (read through the bioRxiv connector by the step that wrote this record, 7 December 2026), so under
the standing rule it is excluded and nothing is asserted from it. Those three works are named here as searched
and are not cited as sources, so they have no bibliography entry.

### 1.5 What Human-GEM does with these genes (measured)

Read by the pass from `data/raw/Human-GEM/model/Human-GEM.yml` in the owner's checkout (model `version: 2.0.1`, `date:
"2026-03-26"`, that checkout at `e7dfc488`), on 7 December 2026, and recomputed by the check on the same file the same
day. This is the model file on disk, not a statement about which model version the current graph release was built
from.

| Reaction | Compartment | Gene rule (symbols substituted for Ensembl ids) |
|---|---|---|
| MAR00795 | cytosol | SMPD3 or SMPD2 or SMPD4 or SMPD1 or ENPP7 |
| MAR00797 | lysosome | SMPD3 or SMPD2 or SMPD4 or SMPD1 or ENPP7 |
| MAR00825 | cytosol | NEU2 or NEU3 or NEU4 or NEU1 |
| MAR00826 | lysosome | NEU2 or NEU3 or NEU4 or NEU1 |
| MAR00716 | cytosol | ACER3 or ASAH1 or ACER1 or ACER2 or ASAH2 |
| MAR00733 | Golgi | ASAH1 or ACER1 or ACER2 or ASAH2 |
| MAR03989 | extracellular | GAA or GANC or MGAM |
| MAR08589 | lysosome | GAA |
| MAR08587 | cytosol | GANC or MGAM |
| MAR12066 | cytosol | NEU2 |
| MAR12070 | extracellular | NEU3 |

So the model often copies one "or" rule over every isozyme of the EC number onto the reaction node of each
compartment: the lysosomal sphingomyelinase node names the neutral and alkaline enzymes, and the cytosolic one names
the lysosomal enzyme. 82 reactions name at least one of the 17 genes above. The gene rule alone therefore does not say
which isozyme works in which compartment. ENPP7's UniProt entry confirms that the cytosolic and lysosomal
sphingomyelinase nodes name an enzyme of the intestinal cell surface (added by the check of 7 December 2026). NEU1's
"and" rules in the same file are "CTSA and GALNS and GLB1 and NEU1", on 26 reactions, in the lysosome (the check's
recomputation).

### 1.6 One protein, several compartments, a different optimum per activity; and lysosomal enzymes with neutral optima (added by the check of 7 December 2026)

Neither case is a metabolic isozyme family, and both bear on the owner's objection.

- **Cathepsin B.** `yoon2022cathepsin` (abstract): "Cathepsin B is a lysosomal protease that participates in protein
  degradation. However, cathepsin B is also active under neutral pH conditions of the cytosol, nuclei, and
  extracellular locations. The dipeptidyl carboxypeptidase (DPCP) activity of cathepsin B, assayed with the
  Abz-GIVR↓AK(Dnp)-OH substrate, has been reported to display an acidic pH optimum. In contrast, the endopeptidase
  activity, monitored with Z-RR-↓AMC, has a neutral pH optimum." `yoon2021selective` (abstract): "Cathepsin B is active
  at both the neutral pH 7.2 of the cytosol and the acidic pH 4.6 within lysosomes." One enzyme, and a protease, not a
  metabolic enzyme; it shows that "optimum" is a property of protein and reaction together, and it cuts against a
  naive protein key as well as against the compartment key.
- **Two lysosomal enzymes with optima in the neutral to alkaline range.** `butor1995colocalization` (abstract): "a
  sialic acid-specific 9-O-acetyl-esterase and a glycosyl-N-asparaginase ... both have pH optima in the neutral to
  alkaline range. By immunoelectron microscopy, these enzymes co-localize in lysosomes with several conventional acid
  hydrolases ... the function of the enzymes with neutral pH optima must depend either upon their minimal residual
  activity at acidic pH, or upon the possibility that lysosomes are not always strongly acidic." Two more
  counter-examples to "optimum = compartment pH", in the lysosome, where the assumption is usually thought safest, and
  a reminder that the compartment's own pH is not one number. It fits the rodent glycosylasparaginase of
  `tollersrud1992comparison` (a broad maximum between pH 7 and 8; section 3.2). Observation of the step that wrote
  this record, not the check's: the PubMed record's subject headings for this paper are "Animals", "Liver",
  "Macrophages" and "Rats", with no "Humans", so the record does not show these to be the human enzymes, and
  `tollersrud1992comparison` reports the human glycosylasparaginase's maximum between 5.5 and 6. For a human enzyme the
  example is therefore an orthologue's.

## 3. Can an orthologue's measured optimum stand in for a missing human value?

### 3.1 Is the practice used?

For kinetic constants in genome-scale models, yes; neither pass found a source that describes it for pH optima
specifically.

- `escoffier2026wildkcat` (Bioinformatics; read by the pass as excerpts returned by a Consensus search and by the check
  as full text through the PubMed connector, PMC13450424, saved
  `pages_verify_B/fulltext__pmcid_PMC13450424_pmid_424354.json`): "genome-wide modelling approaches typically adopt
  ‘fuzzy matching’ strategies to recover k_cat_ values from homologous enzymes or related organisms"; "The GECKO 3.0
  method ... refines this with a phylogenetic matching step: if no exact organism match, the method prioritises the
  k_cat_ measurements from the phylogenetically closest organism"; and the caution, "These approaches increase coverage
  but can assign imprecise values when exact matches are lacking." (Quotation marks and the `k_cat_` subscript markup
  are those of the saved copy, where this step found the three
  sentences.) Their own tool was applied to Human-GEM. This is
  about turnover numbers; carrying it over to pH optima is an analogy, not something the paper says.
- UniProt propagates some annotations from orthologues and marks them: SMPD2's location is "Cell membrane
  {ECO:0000250|UniProtKB:O70572}", by similarity to the mouse protein. It did not do so for pH: of the 12
  pH-dependence comments read in this pass, 11 carry the experimental code ECO:0000269 with a paper and one (SMPD3's)
  carries no code; none is "by similarity". Twelve entries is a small sample of one curated database's habit, no more.
- BRENDA files every organism's measurement under the same EC number, so an orthologue's row is easy to reach there;
  section 2 applies to it unchanged (accession often missing, "assay at" rows).

### 3.2 How well do orthologue optima agree?

No systematic comparison was found by either pass (section 3.4). Six direct comparisons were found by unsystematic
search, five by the pass and one by the check; each is one enzyme, read as an abstract, and they split:

| Enzyme | Species compared | What the abstract says | Agree? |
|---|---|---|---|
| Cathepsin K | human, rat (88% identity) | `lecaille2020rat` (BBA Proteins Proteom 1868:140318, the February 2020 issue; online 15 November 2019, which is why the pass dated it 2019): "The pH activity profile of both enzymes displayed a similar bell-shaped curve (optimal pH: 6.4)" | yes |
| L-asparaginase (liver cytoplasmic fraction) | calf, guinea-pig, mouse, rat | `brown1970asparaginase` (abstract as returned by Consensus; not in PubMed, and the check confirmed the paper's existence in Crossref but could not re-read the abstract): "pH optima for each species were identical with a relatively broad range of 7.5-8.6" | yes |
| Acid alpha-glucosidase (lysosomal) | human (`fujimoto1976two`: 4.5), rabbit muscle | `palmer1971substrate`: "The pH optimum at 2mm-Na(+) was 4.5 (maltose) and 5.1 (glycogen) ... At 200mm-Na(+), the pH optimum was 4.8" (added by the check of 7 December 2026; two papers, different substrates and assays, not one study comparing the species) | yes, on maltose; the optimum moves by 0.6 units with the substrate |
| Glycosylasparaginase (lysosomal) | human, pig, cow, rat, mouse, chicken | `tollersrud1992comparison`: "The pH maximum was between 5.5 and 6 except for the rat and mouse enzymes which had a broad maximum between pH 7 and 8" | no: rodent against human differs by more than one unit |
| Flavin-containing monooxygenase 5 | human, mouse | `motika2012ph`: "mFMO5 lost almost all functional activity at pH 6, while hFMO5 maintained almost normal enzyme activity"; the difference maps to "positions 227 and 228" | no: the profile's width differs |
| Activation-induced cytidine deaminase | human, bony fish | `ghorbani2022optimal`: "AID's optimal pH was 7.3"; "AID from bony fish exhibited more basic optimal pH (pH 7.5-8.1)" | roughly, within 0.2 to 0.8 units, across a much larger evolutionary distance |

Six cases found by search cannot give a rate, and published comparisons are likelier to report a difference than a
match. What they do support: a rodent value is usually the nearest available stand-in but is not safe to assume
equal, and of the two lysosomal enzymes in the set one agrees between rabbit and human and the other is the case
where mouse and rat differ most from human. Two residues can be enough to move a profile (the FMO5 case; and, between
paralogues of one species, `tabata2026key`, abstract: chicken "Chia2 exhibits maximal activity at pH 2.0, whereas
Chia3 peaks at pH 5.0", with two residues identified as "key contributors").

### 3.3 Indirect evidence from sequence-based predictors (how much a protein's relatives say about its optimum)

- `zaretckii2024approaching` (ACS Synth Biol; full text, PubMed connector, PMC11421216): nearest-neighbour and
  boosted models on language-model embeddings reach "the mean absolute error of ∼0.7" pH units, against "∼0.9" for "a
  naive model that predicts 7.3 pH (the median value) for any protein sequence", because "5586 (56%) out of 10 031"
  sequences fall into the 6.0 to 8.0 pH range; the error grows "from 0.7 to 1.4" for enzymes whose optimum is far from
  the median. (The four quoted fragments are as the check found them in the full text; the pass had them from a
  Consensus excerpt with plain tildes and "10031".) The check also read there that the model was trained on BRENDA
  optima "for ∼10,000 (version March 2023) proteins with the UniProt identifiers" (noted in the check's log; found in
  the saved copy by this step).
- `sinharoy2026predicting` (J Chem Inf Model; abstract): a structure-based model with "a root-mean-square error (RMSE)
  of 0.588 pH units", against 0.879 for the sequence-based EpHod (`gado2025machine`; the pass read its abstract through
  Consensus, the check its Crossref record and a Consensus excerpt; its own error figures were not read by either).
- These are trained mostly on BRENDA-type optima across all organisms, so they inherit section 2's caveats, and none
  of them is a test of human orthologue pairs. They say that relatives carry real but modest information: an error of
  0.6 to 0.9 units in the centre. For scale, with the model's weight `w = exp(-((pH - centre)/width)^2)`, a centre that
  is off by 0.7 units changes the weight at the true optimum from 1 to exp(-(0.7/1.5)^2) = 0.80 at the seeded width
  of 1.5, and to exp(-1) = 0.37 at the lower bound of 0.7 (the pass's arithmetic, recomputed by the check: right).

### 3.4 What neither pass found

No paper that takes a set of human enzymes with measured optima and compares each with its mouse or rat
orthologue's. Tried by the pass: PubMed (queries on optimum pH prediction and on orthologue comparison, several
returning nothing because PubMed requires every term) and Consensus (three searches). Tried by the check: one further
Consensus search, which returned predictor papers only (added by the check of 7 December 2026). The claim "orthologue
optima usually agree" is therefore not sourced, and neither is its opposite.

## 4. What the evidence supports: key the curation by protein, and resolve isozymes per compartment

This section is a reading for the owner, with options and questions; nothing in it is ruled.

### 4.1 The EC number is the wrong key

An EC number names a reaction. In three human families checked here the proteins sharing one EC number have optima
spread over about 2.5 to 5 pH units and sit in different compartments: EC 3.1.4.12 (about 5 to 5.5 for SMPD1, 7 to 7.5
for SMPD3 and SMPD4, 9 for the alkaline enzyme ENPP7; SMPD2 has no measured optimum and a disputed role), EC 3.5.1.23
(4.5 for ASAH1, 7.5 to 9.5 for ASAH2, 8 to 9.5 for ACER1 to ACER3), EC 3.2.1.18 (3.2 to 5.6 across NEU1 to NEU4). The
fourth family, EC 3.2.1.20, is an example only in the weak sense: GAA about 4.5 on one 1976 abstract with a rabbit
orthologue agreeing, MGAM 7 on UniProt's reading alone and outside the cell, and GANC with no measured optimum; the
pass's "6 to 7 for the neutral forms" does not stand, because its 6 came from a form the source calls acidic and does
not assign to a gene. BRENDA itself, though organised by EC number, attaches each value to a protein entry, and its
own field documentation says a value may be valid only "for isozymes". A curated optimum should be keyed by the gene
product (UniProt accession).

How firm this is: the sphingomyelinase, ceramidase and sialidase families each have at least two proteins whose
optimum could be read in two places (though several "second" readings are the same paper UniProt cites). Three
families hold on two readings; the fourth is thin. The families are examples that the EC key fails; they are not a
count of how many of the graph's EC numbers have this problem, which neither pass measured.

The check's assessment: "Protein rather than EC number: stands, more firmly", on the sources cited and because BRENDA's
own linkage to proteins is published as rare and about half of sampled optimum entries are assay pH (section 2.1)
(added by the check of 7 December 2026).

### 4.2 A protein key answers the owner's objection for an enzyme with a sourced curve, as an approximation

With a protein key, one protein has one sourced optimum in every compartment it occupies, and the compartment
contributes only the pH at which the curve is read. That removes the "multiple optimal pH" the owner objects to. SMPD1
is the worked case: lysosomal and secreted, with an acid optimum measured on the secreted form too (5.0 to 5.5 by
`kornhuber2015secretory`, "around 5" by `zhou2016human`, "a sharp acid pH optimum" on the secreted enzyme by
`schissel1998secretory`).

"One protein, one curve, in every compartment" is nevertheless an approximation and not a measured fact, and SMPD1
shows why (section 1.1): the acid requirement acts through substrate binding (`jenkins2009roles`), so the apparent
profile depends on the substrate and its concentration; the lysosomal and secreted forms differ after translation
(`kornhuber2015secretory`); the secreted enzyme hydrolyses modified lipoprotein at pH 7.4 though not native
lipoprotein (`schissel1998secretory`); and "the ability of S-ASM to hydrolyze SM in a neutral milieu remains
controversial" (`kornhuber2015secretory`). Cathepsin B is a second case: one protein, an acidic optimum for one
activity and a neutral optimum for another (`yoon2022cathepsin`; section 1.6) (added by the check of 7 December 2026).

What this supports: the measured optimum of the gene product is acid wherever it is, so the protein key does remove
the contradiction. What it does not support: that a single curve describes the protein's activity in every place. The
curated row is therefore (protein, reaction or substrate, direction), as item 4 of section 4.4 proposes.

### 4.3 The fallback: the compartment's resting pH is informative on average and unreliable for an individual enzyme

The protein key does not by itself fix the fallback for an enzyme with no sourced curve. Two kinds of evidence bear on
"resting pH of the compartment" as an estimate of an unmeasured optimum, and they point in different directions.

**Individual enzymes: sourced cases where it is wrong by one to three units.** In the cytosol, NEU2 with an optimum of
5.6; in the endoplasmic reticulum, ACER1 and ACER3 with optima of about 8 and 9.5; NEU4, assigned to the endoplasmic
reticulum and mitochondria, with an optimum reported as 3.2; in the lysosome, a sialic acid 9-O-acetyl-esterase and a
glycosyl-N-asparaginase with optima in the neutral to alkaline range (`butor1995colocalization`; the last two added by
the check of 7 December 2026; the record does not show them to be the human enzymes, section 1.6). These are
counter-examples, not a rate.

**Populations: evidence that compartment pH carries information on average (added by the check of 7 December 2026).**

- `talley2010ph` (Proteins; abstract; the pass's log listed it and its report did not use it): "Biological
  macromolecules evolved to perform their function in specific cellular environment (subcellular compartments or
  tissues); therefore, they should be adapted to the biophysical characteristics of the corresponding environment, one
  of them being the characteristic pH"; the measured result is that "the pH-optimum of activity (the pH of maximal
  activity) is correlated with the pH-optimum of stability (the pH of maximal stability) on a set of 310 proteins". The
  abstract asserts adaptation to compartment pH as a premise; it does not report a test of activity optimum against
  compartment pH.
- `chan2009evidence` (BMC Biol; abstract): "the predicted pH at which a protein is most stable, averaged over a
  location, gives a significantly better correlation with subcellular pH than does isoelectric point. This observation
  relates to the cumulative properties of proteins, since maximal stability for individual proteins follows the
  bimodal isoelectric point distribution." This is predicted stability, not measured activity, and holds for location
  averages, explicitly not for individual proteins.
- `ghorbani2022optimal`, cited in section 3.2 for another purpose, states the adaptation in its own abstract: "The
  APOBEC3 (A3) sub-branch mutates viral pathogens in the cytosol and acidic endosomal compartments. Accordingly, AID
  functions optimally near-neutral pH, while most A3s are acid-adapted (optimal pH 5.5-6.5)."

The balanced statement is the check's: the compartment's pH carries information about optima on average, and is
unreliable for an individual enzyme. That still argues against using it as an enzyme's centre without a flag; it is
not "evidence against" it as an estimate, which is how the pass had put it. None of the population-level sources
measures activity optima against compartment pH for a set of enzymes, so how often the fallback is wrong, and by how
much, remains unmeasured.

**Options for an enzyme with no sourced curve, with what was found for each.** Choosing among these is the owner's
decision and belongs with the other parts of this research; none of them is established as accurate by what either
pass read.

- **Keep the compartment's resting pH as the centre** (what decision 9.135 ruled on 6 December 2026 for an enzyme with
  no sourced optimum; added 8 December 2026: replaced by the ruling of 7 December 2026, under which the row says "The
  learned optimum starts at the mean resting pH of the compartments the protein appears in", so that a resting pH
  enters only a starting value; listed here by the step that wrote this record so that the pass's four alternatives
  are read against it): informative on average, wrong by one to three units in the sourced cases above. A flag on the
  rows that use it is the addition the check's balanced statement points to.
- **An orthologue's measured optimum, recorded with its species** (added 8 December 2026: the row at `5a6cd996` makes
  "the same protein measured in another species" the first fallback, ruled 7 December 2026; what follows is the
  evidence as this record found it and is not a comment on the ruling): the nearest thing to a measurement, used for
  other kinetic constants in genome-scale models, shown here to agree in three of six cases found, roughly in a
  fourth, and to differ by more than a unit in one.
- **A predicted optimum from a peer-reviewed predictor**: errors of 0.6 to 0.9 units, better than assuming neutrality
  only by about 0.2 units on average (`zaretckii2024approaching`).
- **One optimum per protein set from the protein's principal compartment**: this removes the "multiple optima"
  contradiction but keeps the assumption that the counter-examples above contradict.
- **No pH modulation for an enzyme with no sourced curve**: makes no false claim about where its optimum lies, at the
  cost of treating it as insensitive, which is also a claim.

### 4.4 What changes for a Human-GEM reaction whose gene rule names several isozymes

1. **The rule has to be resolved per compartment before any optimum is looked up.** In the model file read (version
   2.0.1), the cytosolic and lysosomal sphingomyelinase nodes carry the identical rule "SMPD3 or SMPD2 or SMPD4 or
   SMPD1 or ENPP7", and the same holds for the sialidases and ceramidases (section 1.5). Taking "the isozymes in the
   rule" would put the lysosomal acid enzyme on the cytosolic node. Each node should keep only the isozymes whose
   sourced localisation includes that node's compartment, with the localisation recorded per protein from two sources
   and disagreements kept (added 8 December 2026: row 9.135 at `5a6cd996` now says "Each localisation is checked
   against a second independent source, as every hand-curated value is", for the compartments a learned optimum's
   starting value is averaged over; the row does not speak of resolving a gene rule per node). ASAH2 is one such
   disagreement, and SMPD2 is another (added by the check of 7 December 2026).
2. **Where more than one isozyme remains, the node's pH weight is a combination of their curves, not a curve at the
   mean of their optima.** An "or" rule means alternative enzymes each carrying part of the flux, so the reaction's
   rate at a given pH is the sum of the isozymes' rates. Two enzymes with optima at 4.5 and 8 do not make an enzyme
   with an optimum at 6.25; they make a node that is active at both ends. The physiological weights of that sum are
   each isozyme's share of catalytic capacity in the cell type (abundance times turnover), which the pass did not
   check the project can supply; equal weights would be a numerical choice needing the stated justification the
   standing rule asks for.
3. **An "and" rule (subunits of one complex) takes the optimum measured for the complex**, keyed to the catalytic
   subunit. NEU1's lysosomal reactions in the model have the form "CTSA and GALNS and GLB1 and NEU1" (26 reactions).
   For such a rule the complex decides the compartment as well as the optimum: recombinant NEU1 expressed alone
   localised "exclusively to the endoplasmic reticulum" while UniProt places it in the lysosome, and its 4.6 was
   measured on the enzyme expressed in insect cells without its partners (`milner1997identification`) (added by the
   check of 7 December 2026).
4. **The table needs more columns than "protein, optimum".** From what was read: the substrate or reaction the value
   was measured on (SMPD1 on modified lipoprotein at pH 7.4; NEU2's 4 to 64 per cent of its activity at pH 7.0 by
   substrate; cathepsin B's two activities; rabbit acid alpha-glucosidase at 4.5 on maltose and 5.1 on glycogen); the
   direction (ASAH1: 4.5 for hydrolysis, about 6 for synthesis), which matters for a reversible node; whether the
   value is a measured optimum or an assay pH (BRENDA's "assay at"); the species the measurement was made on; and the
   sources. (The pass's ASAH2 example is removed from this item, as correction C2 requires.)
5. **BRENDA can feed the table but cannot be joined to it mechanically.** Rows on accession-less "Homo sapiens"
   entries must be assigned to a protein by reading the comment or the paper, and "assay at" rows dropped; in the
   published counts of section 2.1 fewer than a quarter of optimum entries reached a sequence and about half of a
   sample of those were "assay at" rows (added by the check of 7 December 2026). That is hand curation, so each row
   takes two independent sources under the standing rule; UniProt's pH-dependence comment is a natural second source,
   with the caveat that UniProt and BRENDA often cite the same paper, which then counts as one measurement read twice.

The check's assessment: "Per-compartment resolution of "or" rules: stands", with the added caution that localisation
sources disagree for SMPD2 as well as ASAH2, and that a subunit's location can depend on its complex (NEU1) (added by
the check of 7 December 2026).

### 4.5 Questions for the owner

These follow from the findings and are put as questions; none is answered here. Marked on 8 December 2026 against
row 9.135 of `docs/open_decisions.md` on `origin/main` at `5a6cd996`: the questions are left as they were written on
7 December, and each mark in italics repeats the row and rules nothing.

1. Is the curated table keyed by protein (UniProt accession), with one row per (protein, reaction or substrate,
   direction), rather than by EC number?
   *Marked 8 December 2026. Ruled 7 December 2026 as to the key; the row: "Curation is per protein, not per EC number
   (the owner, 7 December 2026: "curate per protein")". The row does not say whether there is one row per protein or
   one per (protein, reaction or substrate, direction); that part is open.*
2. For an enzyme with no sourced curve, which of the options of section 4.3 is used, and is a row that uses the
   compartment's resting pH flagged as such?
   *Marked 8 December 2026. Ruled 7 December 2026; the row: "the fallback for an enzyme with no measured human
   optimum, which replaces the compartment's resting pH as its centre ...: first, the same protein measured in
   another species. Failing that, an optimum and a width learned per protein and shared across every compartment the
   protein acts in", and "The learned optimum starts at the mean resting pH of the compartments the protein appears
   in". The row says nothing of a flag.*
3. May an orthologue's measured optimum stand in for a missing human one, recorded with its species, and if so from
   which species?
   *Marked 8 December 2026. Ruled 7 December 2026 as to the first half; the row: "first, the same protein measured in
   another species" (the owner: "i prefer different species option as first fallback"). Which species, and whether
   the species is recorded on the row, are not in the row; that part is open.*
4. For a reaction node on which more than one isozyme remains after the rule is resolved per compartment, how are the
   isozymes' curves weighted (item 2 of section 4.4)?
   *Marked 8 December 2026. Not in the row; open.*
5. Is the full BRENDA release 2026.1 to be read for its `ph_optimum` and `ph_range` fields (section 2.3), and are the
   71 rows behind the registered width bounds to be traced for "assay at" rows first (section 2.2)?
   *Marked 8 December 2026. Not in the row; open. The row names what is owed before the build ("the curation pass on
   Fable (measured optima, localisations and pH-curve widths per protein)") and says "The width's start and bounds
   wait for the curation pass"; it does not name the BRENDA release or the tracing of the 71 rows, and it still
   carries "the tenth to ninetieth percentile of 71 BRENDA rows over 25 EC numbers".*

## 5. Sources, how each was read, and what failed

Bibliographic details and abstracts marked "PubMed" are according to PubMed, retrieved through the PubMed connector;
those marked "Europe PMC" came from Europe PMC's REST search read with `experiments/read_public_page.py`; those marked
"Consensus" are abstracts or excerpts returned by a Consensus search, which the tool does not save. All are journal
articles unless noted. No preprint is cited (one was found and excluded, section 1.4). The column "Read by" says which
pass read the work as described; the check re-read every abstract it lists in its table (26 PubMed records) and found
each quotation word for word.

| Key | Work | Link | Read as | Read by |
|---|---|---|---|---|
| `schissel1998secretory` | Schissel et al. 1998, J Biol Chem 273:2738 | https://doi.org/10.1074/jbc.273.5.2738 | abstract (PubMed) | pass, check |
| `hofmann2000cloning` | Hofmann et al. 2000, PNAS 97:5895 | https://doi.org/10.1073/pnas.97.11.5895 | abstract (PubMed); full text not obtained by either pass (PubMed connector "PMC sent no full text"; Europe PMC HTTP 500) | pass, check |
| `tomiuk1998cloned` | Tomiuk et al. 1998, PNAS 95:3638 | https://doi.org/10.1073/pnas.95.7.3638 | abstract (Europe PMC; PubMed in the check); full text not obtained by either pass | pass, check |
| `tomiuk2000characterization` | Tomiuk, Zumbansen and Stoffel 2000, J Biol Chem 275:5710 | https://doi.org/10.1074/jbc.275.8.5710 | abstract (PubMed) | check |
| `sawai1999function` | Sawai et al. 1999, J Biol Chem 274:38131 | https://doi.org/10.1074/jbc.274.53.38131 | abstract (PubMed) | check |
| `krut2006novel` | Krut et al. 2006, J Biol Chem 281:13784 | https://doi.org/10.1074/jbc.M511306200 | abstract (Europe PMC; PubMed in the check) | pass, check |
| `zhou2016human` | Zhou et al. 2016, Nat Commun 7:13082 | https://doi.org/10.1038/ncomms13082 | full text (Europe PMC, PMC5062611, saved `pages/5f3b0a577f65c89a.txt`) | pass, check |
| `gorelik2016crystal` | Gorelik et al. 2016, Nat Commun 7:12196 | https://doi.org/10.1038/ncomms12196 | full text (Europe PMC, PMC4961792); assays at pH 5, no optimum stated; not used for a value | pass |
| `jenkins2009roles` | Jenkins, Canals and Hannun 2009, Cell Signal 21:836 (review) | https://doi.org/10.1016/j.cellsig.2009.01.026 | abstract (PubMed) in the pass, whose full-text requests failed three times (timeout, HTTP 500); excerpt (Consensus), not the whole paper, in the check of 7 December; full text (PubMed connector, PMC3488588, the copy saved `ph_optimum_1207/pages_verify_A/PMC3488588_connector_fulltext.txt` by the check of the compartment-tracking record), in which the check of 8 December 2026 and the step that applied its corrections found both sentences (B3) | pass, check, check of 8 December |
| `kornhuber2015secretory` | Kornhuber et al. 2015, Biol Chem 396:707 (review) | https://doi.org/10.1515/hsz-2015-0109 | abstract and excerpt (Consensus) | check |
| `coant2017ceramidases` | Coant et al. 2017, Adv Biol Regul 63:122 (review; peer review not determined, not cited alone) | https://doi.org/10.1016/j.jbior.2016.10.002 | abstract (PubMed) and full text (PubMed connector, PMC5330250; the check's copy saved `pages_verify_B/fulltext__pmcid_PMC5330250_pmid_2777129.json`); Table 1 not in the connector's text | pass, check |
| `parveen2019role` | Parveen et al. 2019, Cells 8:1573 (review) | https://doi.org/10.3390/cells8121573 | abstract (PubMed) | pass, check |
| `bernardo1995purification` | Bernardo et al. 1995, J Biol Chem 270:11098 | https://doi.org/10.1074/jbc.270.19.11098 | abstract (PubMed); no pH number in it | pass, check |
| `he2003purification` | He et al. 2003, J Biol Chem 278:32978 | https://doi.org/10.1074/jbc.M301936200 | abstract (Europe PMC; PubMed in the check) | pass, check |
| `elbawab2000molecular` | El Bawab et al. 2000, J Biol Chem 275:21508 | https://doi.org/10.1074/jbc.M002522200 | abstract (PubMed) | pass, check |
| `milner1997identification` | Milner et al. 1997, J Biol Chem 272:4549 | https://doi.org/10.1074/jbc.272.7.4549 | abstract (Europe PMC; PubMed in the check) | pass, check |
| `tringali2004properties` | Tringali et al. 2004, J Biol Chem 279:3169 | https://doi.org/10.1074/jbc.M308381200 | abstract (Europe PMC; PubMed in the check) | pass, check |
| `monti2004molecular` | Monti et al. 2004, Genomics 83:445 | https://doi.org/10.1016/j.ygeno.2003.08.019 | abstract (Europe PMC; PubMed in the check) | pass, check |
| `monti2010sialidases` | Monti et al. 2010, Adv Carbohydr Chem Biochem 64:403 (book-series review; peer review not determined, not relied on alone) | https://doi.org/10.1016/S0065-2318(10)64007-3 | abstract (PubMed) | pass, check |
| `fujimoto1976two` | Fujimoto et al. 1976, Clin Chim Acta 68:177 | https://doi.org/10.1016/0009-8981(76)90417-4 | abstract (Europe PMC; PubMed in the check) | pass, check |
| `palmer1971substrate` | Palmer 1971, Biochem J 124:701 | https://doi.org/10.1042/bj1240701 | abstract (Consensus) | check |
| `roigzamboni2017structure` | Roig-Zamboni et al. 2017, Nat Commun 8:1111 | https://doi.org/10.1038/s41467-017-01263-3 | full text (Europe PMC, PMC5653652, saved `pages/1b2d257a4afa73e5.txt`) | pass, check |
| `gabrisko2020silico` | Gabriško 2020, Gene 726:144192 | https://doi.org/10.1016/j.gene.2019.144192 | abstract (Europe PMC; PubMed in the check) | pass, check |
| `hirschhorn2002computer` | Hirschhorn, Huie and Kasper 2002, PNAS 99:13642 | https://doi.org/10.1073/pnas.202383599 | abstract (PubMed); full text refused by neither route but obtained by neither | pass, check |
| `hauenstein2026brenda` | Hauenstein et al. 2026, Nucleic Acids Res 54:D527 (BRENDA in 2026) | https://doi.org/10.1093/nar/gkaf1113 | abstract (PubMed); background only | pass, check |
| `chang2021brenda` | Chang et al. 2021, Nucleic Acids Res 49:D498 (BRENDA in 2021) | https://doi.org/10.1093/nar/gkaa1025 | abstract (PubMed); background only | pass |
| `escoffier2026wildkcat` | Escoffier, Linster and Sauter 2026, Bioinformatics 42(8) | https://doi.org/10.1093/bioinformatics/btag510 | excerpts (Consensus) in the pass; full text (PubMed connector, PMC13450424, saved `pages_verify_B/fulltext__pmcid_PMC13450424_pmid_424354.json`) in the check; Europe PMC's full-text XML on 8 December 2026 (saved `fix_step/a17967ac10c9e9b4.txt`), for the licence sentence and the three quotations | pass, check, step of 8 December |
| `lecaille2020rat` | Lecaille et al. 2020, BBA Proteins Proteom 1868:140318 | https://doi.org/10.1016/j.bbapap.2019.140318 | abstract (Consensus; PubMed in the check) | pass, check |
| `brown1970asparaginase` | Brown, Chattopadhyay and Matthews 1970, Int J Biochem 1:357 | https://doi.org/10.1016/0020-711x(70)90080-7 | abstract (Consensus); not in PubMed; existence confirmed in Crossref by the check, abstract not re-read; on 8 December 2026 OpenAlex (the check) and Crossref (the step that applied its corrections) hold no abstract and Europe PMC holds no record (a search by DOI by that step, searches by title by the recheck and by the step after it), and the publisher's page refused the reader (HTTP 403; the paragraph of 8 December below) | pass |
| `tollersrud1992comparison` | Tollersrud and Aronson 1992, Biochem J 282:891 | https://doi.org/10.1042/bj2820891 | abstract (Consensus; PubMed in the check) | pass, check |
| `motika2012ph` | Motika et al. 2012, Biochem Pharmacol 83:962 | https://doi.org/10.1016/j.bcp.2012.01.006 | abstract (Consensus; PubMed in the check) | pass, check |
| `ghorbani2022optimal` | Ghorbani, King and Larijani 2022, Biochem J 479:39 | https://doi.org/10.1042/BCJ20210529 | abstract (Consensus; PubMed in the check) | pass, check |
| `tabata2026key` | Tabata et al. 2026, Molecules 31:999 | https://doi.org/10.3390/molecules31060999 | abstract (Consensus; PubMed in the check) | pass, check |
| `zaretckii2024approaching` | Zaretckii et al. 2024, ACS Synth Biol 13:3013 | https://doi.org/10.1021/acssynbio.4c00465 | abstract and excerpts (Consensus) in the pass; full text (PubMed connector, PMC11421216, saved `pages_verify_B/fulltext__pmcid_PMC11421216_pmid_391971.json`) in the check; Europe PMC's full-text XML on 8 December 2026 (saved `fix_step/69699124f63a983f.txt`), for the licence sentence and the quoted fragments | pass, check, step of 8 December |
| `sinharoy2026predicting` | SinhaRoy et al. 2026, J Chem Inf Model 66:9858 | https://doi.org/10.1021/acs.jcim.6c01482 | abstract (PubMed) | pass, check |
| `gado2025machine` | Gado et al. 2025, Nat Mach Intell 7:716 | https://doi.org/10.1038/s42256-025-01026-6 | abstract (Consensus) in the pass; Crossref record (saved `pages_verify_B/c23a0d9c2392f180.txt`) and excerpt (Consensus) in the check; not in PubMed | pass, check |
| `talley2010ph` | Talley and Alexov 2010, Proteins 78:2699 | https://doi.org/10.1002/prot.22786 | abstract (PubMed) | check |
| `chan2009evidence` | Chan and Warwicker 2009, BMC Biol 7:69 | https://doi.org/10.1186/1741-7007-7-69 | abstract (PubMed) | check |
| `loell2018marginal` | Loell and Nanda 2018, PNAS 115:11778 | https://doi.org/10.1073/pnas.1809098115 | excerpt (Consensus) | check |
| `yoon2022cathepsin` | Yoon, Hook and O'Donoghue 2022, Biochemistry 61:1904 | https://doi.org/10.1021/acs.biochem.2c00358 | abstract (Consensus) | check |
| `yoon2021selective` | Yoon et al. 2021, ACS Chem Biol 16:1628 | https://doi.org/10.1021/acschembio.1c00138 | abstract (Consensus) | check |
| `butor1995colocalization` | Butor et al. 1995, J Cell Sci 108:2213 | https://doi.org/10.1242/jcs.108.6.2213 | abstract (Consensus) | check |

Databases and pages, not in the bibliography:

| Source | Address | Read as |
|---|---|---|
| UniProtKB entries P17405, O60906, Q9NY59, Q9NXE4, Q13510, Q9NR71, Q8TDN7, Q5QJU3, Q9NUN7, Q99519, Q9Y3R4, Q9UQ49, Q8WWR8, P10253, Q14697, Q8TET4, O43451 | `https://rest.uniprot.org/uniprotkb/<accession>.txt` | flat files, 7 December 2026; saved copies and hashes in `work/uniprot_fetch2.jsonl` and `work/fulltext_batch1.txt`; re-parsed by the check |
| UniProtKB entry Q6UWV6 (ENPP7) | `https://rest.uniprot.org/uniprotkb/Q6UWV6.txt` | flat file, read by the check on its fourth try, saved `pages_verify_B/d013e6863f190f69.txt` |
| BRENDA field documentation, JSON schema, three literature-summary pages | https://brenda-enzymes.info/datafields.php ; https://brenda-enzymes.info/schemas/docs/1.1.0/brenda.schema.html ; https://www.brenda-enzymes.info/literature.php?r=682983 (and r=692009, r=682246) | pages, 7 December 2026, saved under `pages/`; re-read by the check from the saved copies |
| BRENDA release 2026.1, human regulation subset | `data/brenda/brenda_2026_1_human_regulation_subset.json.gz` in the repository | measured 7 December 2026 by the pass and recomputed by the check |
| Human-GEM model file, version 2.0.1, dated 2026-03-26 | `data/raw/Human-GEM/model/Human-GEM.yml` in the owner's checkout, that checkout at `e7dfc488` | measured 7 December 2026 by the pass and recomputed by the check |

The works UniProt and BRENDA cite and that were not themselves read (UniProt's PubMed ids 16229686, 17475390,
17713573, 20089856, 11356846, 10405317, 11298736, 18356321 and 15845354; BRENDA's Bock et al. 2007, Duan et al. 2006
and Andersson et al. 2008) are named as the databases name them and are not cited as sources of this record.

Failures, all transient and none a refusal. In the pass: `rest.uniprot.org` reset the connection on several first
requests (every entry was read on a retry); Europe PMC's `fullTextXML` service timed out or answered HTTP 500 for
PMC3488588, PMC129728, PMC18530, PMC5330250, PMC2838321 and PMC40179 across three batches;
`rest.uniprot.org/help/biophysicochemical_properties` closed the connection on the robots request, so UniProt's own
description of its pH-dependence comment was not read. In the check: the PubMed connector answered "PMC sent no full
text" for Hofmann 2000 (PMC18530) and Tomiuk 1998 (PMC19888) and Europe PMC's full-text service answered HTTP 500 for
both and timed out for Hirschhorn 2002 (PMC129728); `rest.uniprot.org` reset the connection three times before
Q6UWV6 was read and answered HTTP 500 or reset the connection on four tries of a count query. In the step that wrote
this record: Europe PMC's REST search timed out on 9 of 42 first requests for bibliographic records, and every one was
read on a
repeat of the same address. No robots rule and no check that the visitor is human was met by any of the three.

Added 8 December 2026, requests of that day (the check of this record, and the step that applied its corrections,
whose pages and reader's records are in `ph_optimum_isozymes_and_brenda_2026-12-07_pages/fix_step/`; and, added
after the recheck of the same day, the requests of the recheck and of the step that applied its findings, whose
pages and reader's output are in the session's scratch directory under `fable_queue_1208/S5-B_recheck_work/pages/`
and `fable_queue_1208/S5-B_fix2_work/`). Transient:
Europe PMC's `fullTextXML` for PMC6243250 (`loell2018marginal`) answered HTTP 500 seven times and timed out once
(HTTP 500 twice for the check; HTTP 500, HTTP 500 and a timeout for the step that applied its corrections; HTTP 500
at 07:53:42 UTC for the recheck; HTTP 500 at 08:10:38 and 08:12:42 UTC for the step after the recheck) and
was not read, and the PubMed connector answered "PMC sent no full text for PMC6243250" (to the check, to the step
and again to the recheck); Europe PMC's REST search by the DOI of Brown et al. 1970 timed out twice for the step
after the recheck (08:09:33 and 08:11:30 UTC) and was not read by it, the answer of the step before being held
(`fix_step/19d7050ecb25e4d8.txt`, hitCount 0); the same service timed out
once for PMC11421216 and was read on the repeat; Europe PMC's REST search timed out once for one bibliographic record
and was read on the repeat. Not served: `https://doi.org/10.1515/hsz-2015-0109` (`kornhuber2015secretory`) redirected
to `www.degruyterbrill.com` and answered HTTP 202 with no article, twice for the check, twice for the step that
applied its corrections, once for the recheck (07:54:48 UTC) and twice for the step after it (08:10:54 and 08:13:05
UTC); not pursued by another route. Refused, and respected: the guide for authors of *Advances in Biological
Regulation* at
`https://www.sciencedirect.com/journal/advances-in-biological-regulation/publish/guide-for-authors` and at
`https://www.elsevier.com/journals/advances-in-biological-regulation/2212-4926/guide-for-authors` (which redirects
to `www.sciencedirect.com`), HTTP 403 for the check and again for the step. Also refused, and respected (added
after the recheck, R1): the article page of Brown, Chattopadhyay and Matthews 1970 (`brown1970asparaginase`). The
recheck requested `https://doi.org/10.1016/0020-711x(70)90080-7` at 07:53:12 UTC on 8 December 2026, which led to
`https://linkinghub.elsevier.com/retrieve/pii/0020711X70900807` (HTTP 200, a 2,664-byte script redirect, saved in
scratch as `fable_queue_1208/S5-B_recheck_work/pages/855776d6014f42ce.html`), whose redirect field names
`https://www.sciencedirect.com/science/article/pii/0020711X70900807`; that address answered HTTP 403 to the recheck
at 07:53:24 UTC, the first request of this page in any step of this record, and HTTP 403 again at 08:09:29 UTC to
the step that applied the recheck's findings. No step requested it on 7 December 2026, and no other route to the
page was tried. No request went through the fetch tool, so no permission request is unanswered.

## 6. What stays unresolved

1. **SMPD2 and GANC have no measured optimum that either pass read**, only the word "neutral". SMPD2's localisation
   disagrees between UniProt (cell membrane, by similarity) and `tomiuk2000characterization` (microsomal fraction,
   endoplasmic reticulum and Golgi markers), and `sawai1999function` disputes that it acts as a sphingomyelinase in
   cells. GANC's localisation was "not ... reported in scientific literature" as of `gabrisko2020silico`, whose abstract
   also reports it in the nucleoplasm and cytoplasm from Human Protein Atlas data, which is consistent with Human-GEM's
   cytosolic placement on antibody-based evidence the author did not generate.
2. **Optima resting on UniProt's reading alone**, not confirmed against the paper: ACER2 (7.5-9.0), ACER3 (9.5), NEU3
   (4.5-6.5), NEU4 (3.2), MGAM (7), and SMPD3's 7.5, which carries no reference in UniProt and whose only other
   source, `hofmann2000cloning`, says "neutral" of an enzyme whose species its abstract does not establish. GAA's 4.5
   rests on one 1976 abstract for the human enzyme. ENPP7's 9 rests on BRENDA alone.
3. **Full texts not read by either pass** because Europe PMC's full-text service was failing and the PubMed connector
   had none: `hofmann2000cloning`, `tomiuk1998cloned`, `hirschhorn2002computer`; and, from the pass's list, Van Hove et
   al. 1996 and Sun et al. 2010, which the pass's report names without a reference. They are PMC40179 (PMID 8552676,
   Van Hove, Yang, Wu, Brady and Chen 1996, *Proc Natl Acad Sci U S A* 93:65, on recombinant human lysosomal acid
   alpha-glucosidase; its abstract says the secreted precursor "has a pH optimum similar to that of the mature form"
   and gives no value) and PMC2838321 (PMID 20089856, Sun et al. 2010, *J Biol Chem* 285:8995, on human alkaline
   ceramidase 2, the PubMed id UniProt cites for ACER2's optimum in section 1.2), the two articles whose full-text
   requests failed in section 5; confirmed on Europe PMC by the check of 8 December 2026 and in the two PubMed records
   by the step that applied its corrections (corrected 8 December 2026, B4; the record had said "presumably"). The
   mapping is not stated in the pass's report or its log, and neither work is cited here.
   `jenkins2009roles` was read only as an excerpt on 7 December; its two sentences have since been found in its full
   text (corrected 8 December 2026, B3; section 1.1). Each of the others should be retried.
4. **Orthologue agreement is unsourced as a general statement.** Six single-enzyme comparisons, three agreeing. No
   systematic comparison of measured optima between human enzymes and their rodent orthologues was found by either
   pass.
5. **How many of the graph's enzymes this touches was not measured**: how many Human-GEM reaction nodes have an "or"
   rule over proteins in different compartments; how many human UniProt entries carry a pH-dependence comment, which
   is the number that says how far a protein-keyed table can be filled from UniProt (the check's count query to
   UniProt's search service answered HTTP 500 or reset the connection on four tries; transient, to be retried); and
   what share of BRENDA's human `ph_optimum` rows carry an accession or are "assay at" rows. The last needs the full
   release 2026.1, which is not in the worktree; the published counts of section 2.1 are for all organisms and for
   BRENDA as of May 2022.
6. **Whether the 71 BRENDA rows behind the registered width bounds included "assay at" rows or single values** was
   not traced.
7. **The model version**: gene rules were read from Human-GEM 2.0.1 as checked out; the repository holds a prepared
   move to a later model version, and the rules should be re-read on whichever version the next graph is built from.
8. **Isozyme weights for a multi-isozyme node** (abundance times turnover per cell type): the pass did not check what
   the project's data can supply.
9. **Quotations held only as Consensus excerpts, with no saved copy, that the check added and nothing re-opened**:
   the two sentences of `kornhuber2015secretory` beginning "Given the optimal
   reaction rate" and "Indeed, the ability of S-ASM" (its abstract sentence was seen again in PubMed by this step);
   the Gado 2025 sentences of section 2.1; the table of compartment pH in `loell2018marginal`. Likewise the abstract of
   `brown1970asparaginase`, which the pass read through Consensus and the check could not re-read. Each needs the full
   text, or the abstract from the publisher, before a value is taken from it. (Corrected 8 December 2026, B3: the
   list began with both sentences of `jenkins2009roles`, which are now confirmed in its full text, section 1.1.)
   What was tried again on 8 December 2026, by the check of this record and by the step that applied its corrections,
   and stays unconfirmed (added 8 December 2026, B5):
   - `kornhuber2015secretory`, the two excerpt sentences: there is no PMC copy; the publisher's page
     (`https://doi.org/10.1515/hsz-2015-0109`, redirecting to `www.degruyterbrill.com`) answered HTTP 202 with no
     article, twice for the check and twice more for the step, and was not pursued by another route. (Added after
     the recheck: HTTP 202 again for the recheck at 07:54:48 UTC and twice for the step after it, at 08:10:54 and
     08:13:05 UTC; seven such answers on 8 December 2026.)
   - `loell2018marginal`, the table of compartment pH: Europe PMC's `fullTextXML` for PMC6243250 answered HTTP 500
     twice for the check and HTTP 500, HTTP 500 and a timeout for the step (transient, to be requested again), and
     the PubMed connector's full-text tool answered "PMC sent no full text for PMC6243250". (Added after the
     recheck: HTTP 500 again for the recheck at 07:53:42 UTC and for the step after it at 08:10:38 and 08:12:42
     UTC, eight failed requests on 8 December 2026 and none read; the connector gave the recheck the same answer.)
     The values this record uses are the repository's own table, so nothing rests on it.
   - `brown1970asparaginase`: OpenAlex and Crossref hold no abstract, Europe PMC holds no record (searches by DOI
     and by title), and the publisher's page (`https://www.sciencedirect.com/science/article/pii/0020711X70900807`,
     reached from the DOI through `linkinghub.elsevier.com`) refused the reader on 8 December 2026 (HTTP 403; the
     recheck of that day, the first request of this page in any step of this record; respected; HTTP 403 again
     that day for the step that applied the recheck's findings). One row of the table in section 3.2 rests on it.
     (Corrected 8 December 2026, R1: this bullet dated the refusal 7 December, when no step had requested the
     page; section 7.5.)
   - `gado2025machine`: the check and the corrections of `ph_optimum_predictors_2026-12-07.md` hold what is known of
     this article's text (read there as Consensus serves it, not confirmed against the typeset article); the
     sentences of section 2.1 were not re-opened for this record.
10. **Review status not determined**: `coant2017ceramidases` (*Advances in Biological Regulation*) and
   `monti2010sialidases` (a book series). Neither is cited alone here. The reviews `jenkins2009roles`,
   `kornhuber2015secretory` and `parveen2019role` are in journals whose peer review was taken as the journals' norm and
   not checked article by article. (Added 8 December 2026, B6: the guide for authors of *Advances in Biological
   Regulation* was requested on 8 December 2026 at `www.sciencedirect.com` and `www.elsevier.com` by the check, and
   again by the step that applied its corrections at
   `https://www.sciencedirect.com/journal/advances-in-biological-regulation/publish/guide-for-authors` and
   `https://www.elsevier.com/journals/advances-in-biological-regulation/2212-4926/guide-for-authors`, the second
   redirecting to `www.sciencedirect.com`; each answered HTTP 403, a refusal, respected. The status of both works
   stays undetermined. The check found no sentence of this record citing either alone.)
11. **The species of the two lysosomal enzymes of `butor1995colocalization`**: PubMed's subject headings name rats; the
   abstract does not say. An observation of the step that wrote this record, from the record and not from the paper.
   (Added 8 December 2026: the check read the abstract again on Europe PMC and it names no species; the paper's text
   was not read.)
12. **Licences of the full texts quoted** (added 8 December 2026, B8; section 2.3 covers BRENDA). Read on 8 December
   2026 by the check of this record and again, in the copies named, by the step that applied its corrections.
   `zhou2016human` and `gorelik2016crystal`: "This work is licensed under a Creative Commons Attribution 4.0
   International License." (the licence element of the Europe PMC XML saved as `pages/5f3b0a577f65c89a.txt` and
   `pages/67c3df90a4530612.txt`). `roigzamboni2017structure`: "Open Access This article is licensed under a Creative
   Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and
   reproduction in any medium or format" (XML saved as `pages/1b2d257a4afa73e5.txt`). `zaretckii2024approaching`:
   "Permits the broadest form of re-use including for commercial purposes, provided that author attribution and
   integrity are maintained (https://creativecommons.org/licenses/by/4.0/)." (the licence element of Europe PMC's
   XML of PMC11421216, read by the step on 8 December 2026, saved `fix_step/69699124f63a983f.txt`; copyright "© 2024
   The Authors. Published by American Chemical Society"; the check had it from PMC's record only).
   `escoffier2026wildkcat`: "This is an Open Access article distributed under the terms of the Creative Commons
   Attribution License (https://creativecommons.org/licenses/by/4.0/), which permits unrestricted reuse,
   distribution, and reproduction in any medium, provided the original work is properly cited." (the licence element
   of Europe PMC's XML of PMC13450424, read by the step on 8 December 2026, saved `fix_step/a17967ac10c9e9b4.txt`;
   copyright "© The Author(s) 2026. Published by Oxford University Press."; the check had named it unverified as
   prose). `coant2017ceramidases`: "Copyright © 2016 Elsevier Ltd. All rights reserved." (PubMed, as the check read
   it); the PMC copy is an author manuscript. `jenkins2009roles` and `kornhuber2015secretory`: no statement through
   PubMed or PMC; **unverified**. For `jenkins2009roles` the PMC page (read 8 December 2026 by the step that
   corrected the compartment-tracking record) reads "Author manuscript" and states no licence; for
   `kornhuber2015secretory` the publisher's page was not served (item 9), and the address for the owner to open is
   https://doi.org/10.1515/hsz-2015-0109 . UniProtKB: the repository's rows (`docs/data_sources.md`, lines 59 to 62
   as the check read them) record CC BY 4.0. Human-GEM: the repository's row (line 8). No full text of any article is
   kept in the repository by this record: the connector texts of Coant et al. and Jenkins et al. stay in the scratch
   directory and are not to be committed, and the two XML files the step saved under `fix_step/` are of articles
   whose licence sentences are quoted above.


## 7. Corrections after the check (8 December 2026)

Written on 8 December 2026 by the step that applied the corrections of the second check (Fable 5.2,
`claude-fable-5-2`; log `ph_optimum_isozymes_and_brenda_2026-12-07.fix.progress.md` beside this file). The check
(`ph_optimum_isozymes_and_brenda_2026-12-07.check.md`, verdict "Holds with corrections") lists ten points, B1 to B10.
Each was checked again against its source before any edit. All ten are real; eight call for an edit and are applied
in place, and B9 and B10 call for none. One part of B7, the form the check proposed for the shared bibliography
entries, was not followed, for the reason given in section 7.2 and in a line under the report. No finding of the
record changes, and nothing is ruled. The record, its bibliography draft and the three sibling drafts as they stood
before these edits are in the session's scratch directory (`fable_queue_1208/S5-B_round2_prefix/`).

### 7.1 The findings, what was re-read, and the correction

| | Finding | Re-read by this step | Correction, and where |
|---|---|---|---|
| B1 | The record reads row 9.135 as ruled on 6 December 2026 only; the owner's rulings of 7 December answer several of its questions | Row 9.135 on `origin/main` at `5a6cd996` after `git fetch`, read whole (saved in scratch as `fable_queue_1208/S5-B_row9135.txt`); row 9.165 also read, and it does not bear on this record, which nowhere mentions the held-out draw | A dated paragraph under Status quoting the row; dated notes beside the text of the time in sections 0.1, 0.2 (point 4), 1.3, 4.3 (the first two options) and 4.4 (item 1); a mark in italics under each of the five questions of section 4.5, each quoting the row. The text of 7 December is left as history and no question is answered again. The check's proposed mark for question 2 added that a flag "has nothing to mark"; that inference is not in the row and is not carried: the mark says only that the row says nothing of a flag |
| B2 | Four counts of section 2.1 are of every protein entry in the subset, not of entries whose organism is "Homo sapiens" | `data/brenda/brenda_2026_1_human_regulation_subset.json.gz` (BRENDA release 2026.1; last changed in `e2c503c2`), measured again on 8 December 2026 by this step's own script: 5,041 protein entries under six organism strings, 4,998 of them "Homo sapiens" exactly; 3,408 / 1,633 / 1,615 / 619 over all, 3,407 / 1,591 / 1,586 / 618 over the 4,998; 84,060 and 65,066 regulation records, 1,364 naming both kinds of entry | Section 2.1: the sentence is replaced by one giving both sets of counts, and the remark that the check had not named the last two counts is replaced by their recomputation |
| B3 | Jenkins, Canals and Hannun 2009 is no longer held only as a Consensus excerpt | The connector full text saved by the check of the compartment-tracking record (`ph_optimum_1207/pages_verify_A/PMC3488588_connector_fulltext.txt`): both sentences, one after the other, with "(K_m_)", "(V_max_)" and "[65]" | Section 1.1 (the bullet's source note and its last sentence), section 5 (the work's row), section 6 (items 3 and 9), and the work's bibliography entry |
| B4 | "presumably the works behind PMC40179 and PMC2838321" | The check's saved Europe PMC answer (`fable_queue_1208/S5_work/pages_B/212c01c581169abf.txt`) and, by this step, the PubMed records of PMID 8552676 and PMID 20089856 (PubMed connector, 8 December 2026) | Section 6, item 3: the two works are named with their identifiers, and "presumably" goes. Neither is cited as a source |
| B5 | What was tried again and stays unconfirmed | This step's own requests of 8 December 2026 (section 5, last paragraph): Kornhuber's page HTTP 202 twice more; Loell's XML HTTP 500 twice and a timeout, and the connector's "PMC sent no full text for PMC6243250"; for Brown et al. 1970, Crossref (no abstract) and Europe PMC (no record) | Section 6, item 9: four lines added; section 5: the row of `brown1970asparaginase` and a paragraph on the requests of 8 December |
| B6 | The review status of `coant2017ceramidases` and `monti2010sialidases` stays undetermined; the guide for authors was refused | One request at each of the two hosts through `experiments/read_public_page.py`: HTTP 403 at both (the second redirects to `www.sciencedirect.com`); refusals, respected | Section 6, item 10: the addresses and the outcome added. The check's log names the two hosts and not its exact addresses, so the addresses given are this step's |
| B7 | Eleven keys have entries of different form in this draft and in those of the two sibling records | The four drafts compared field by field by script; the PubMed record (connector) and the Europe PMC record of each of the ten PubMed works, and Crossref and OpenAlex for `gado2025machine`, all read on 8 December 2026 | Section 7.2; the Status sentence on the 42 entries. The page of `parveen2019role`, "E1573" on Europe PMC and 1573 in the entry, is a rendering and is left |
| B8 | Licences of the works quoted at length | The licence elements in the saved XML of PMC5062611, PMC4961792 and PMC5653652; and, read by this step on 8 December 2026 and saved under `fix_step/`, Europe PMC's XML of PMC13450424 (Escoffier et al.) and PMC11421216 (Zaretckii et al.), whose licence sentences the check had not read | Section 6, new item 12, with the two sentences the check lacked; so `escoffier2026wildkcat` is no longer "unverified as prose". `jenkins2009roles` and `kornhuber2015secretory` stay unverified, routes named there |
| B9 | The owner's checkout, named at `e7dfc488` in sections 1.5 and 5, was at `2961b5a5` on 8 December with the Human-GEM file unchanged | Not re-read by this step (the check's reading of the file's size and date is taken as it stands) | None, as the check says: `e7dfc488` is the commit as of 7 December 2026 |
| B10 | Section 0.5's comparison of PubMed with Europe PMC agrees for every author | For the ten shared works, this step's own comparison of 8 December 2026 agrees on every field | None |

Two further edits answer no numbered finding. The saved-pages paragraph said no source refused the reader, which is
true of 7 December and not of 8 December, and now says so. Item 11 of section 6 gains the check's observation that
the abstract of Butor et al. names no species. In reading the XML of Zaretckii et al. this step also found the four
quoted fragments of section 3.3, "from 0.7 to 1.4" among them, word for word.

### 7.2 The bibliography drafts: eleven shared keys settled into one entry each (B7)

For each key the PubMed record (PubMed connector) and the Europe PMC record (REST search, read with
`experiments/read_public_page.py`, saved under `fix_step/`) were read on 8 December 2026 and compared by script;
`gado2025machine`, which PubMed does not hold, takes Crossref confirmed against OpenAlex. **No draft held an error of
fact for any of the eleven**: title, journal, year, volume, issue, pages, DOI, PMCID and every author are the same in
PubMed and Europe PMC (PubMed alone shortens four page ends), and the drafts differed only in how they wrote them.

The form settled on is the one this draft already had, which is the form of the entries of commit `8ad304c` that the
standing rule on bibliography entries names: journal names with capitalised words, titles in sentence case with
braces round the capitals to be kept ("{pH}", "{B}"), a full stop after each initial, LaTeX accents. Measured on
`docs/references.bib` at `5a6cd996` (1,445 entries, 1,121 of them with a `pmid` field), by the script of the step
after the recheck (scratch `fable_queue_1208/S5-B_fix2_work/count_bib.py`; small words such as "of" and "the" are
skipped): among the 1,121, 867 journal names of two or more words have every word capitalised against 63 in
PubMed's lower case (the first word capitalised only), with 175 names of one word, 15 of mixed form and one entry
with no journal; all 38 titles with "pH" in the whole file write "{pH}" (37 of them among the 1,121); "Pt" is in
`number` in 32 entries and in `volume` in 6. The split of journal names depends on which small words a script
skips and how it classes one-word and mixed names: the recheck's script gave 859 against 47, so the ratio is
between about fourteen and eighteen to one. (Corrected 8 December 2026, R2: this sentence gave 1,155 entries with a
PubMed id, 847 against 46, and "Pt" in `volume` in 5, from a script that was not saved; 1,155 and 5 do not
reproduce.) The check proposed the other form (PubMed's own rendering, as the two sibling drafts had it);
what is taken from that proposal is the PMCID, which the settled entries carry wherever PubMed gives one, and the
merged notes. Where PubMed and Europe PMC print a field differently from the settled entry (a title with capitalised
words, a journal in lower case, "108 ( Pt 6)" as a volume, "Clauß" and "Künze"), the entry's note says so.

Each settled entry was written, identical, into every draft that holds its key; no entry of
`ph_optimum_identifiability_controls_2026-12-07.bib` is among the eleven, and that file is untouched. A dated comment
at the head of each of the three changed drafts says the same. Every other entry of the three files is as it was.

| Key | Drafts that hold it | What changed |
|---|---|---|
| `butor1995colocalization` | compartment tracking, this record, predictors | In the two sibling drafts: initials with full stops, "{pH}" in the title, journal "Journal of Cell Science", volume "108 ( Pt 6)" split into volume 108 and number "Pt 6". In all three: one merged note (the abstract's two sentences; the subject headings; the volume as the indexes print it) |
| `chan2009evidence` | compartment tracking, this record, predictors | In the two sibling drafts: "{pH}" in the title, journal "BMC Biology". In this draft: `pmcid` PMC2770037 added. Note merged: the full text was read for the compartment-tracking record and the abstract for the other two; the licence sentence (CC BY 2.0), read on 8 December 2026 in the saved XML, replaces "CC BY per Europe PMC's licence field (not read as prose)" |
| `gado2025machine` | compartment tracking, this record, predictors | In the two sibling drafts: "{pH}" in the title; no other field differed. Note merged: what each record held (the predictors record the full text as Consensus serves it; the other two an abstract and excerpts), with this record's two quoted sentences |
| `jenkins2009roles` | compartment tracking, this record | In the sibling draft: initials with full stops, journal "Cellular Signalling". In this draft: `pmcid` PMC3488588 added. Note merged, and corrected for B3: this draft's note said the two sentences were "not confirmed against the paper"; they are now recorded as found in the saved full text, written with the connector's subscript markup |
| `loell2018marginal` | compartment tracking, this record | In this draft: `pmcid` PMC6243250 added; no other field differed. Note merged: abstract only; the full-text requests of 8 December 2026; the table of compartment pH held only as a Consensus excerpt and not confirmed |
| `schissel1998secretory` | compartment tracking, this record | In the sibling draft: initials with full stops, "{pH}" and "{I}mplications" in the title, journal "The Journal of Biological Chemistry". Note merged (the four abstract quotations; the sibling's body sentence held only through Consensus) |
| `sinharoy2026predicting` | this record, predictors | In the sibling draft: authors with LaTeX accents ("Clau{\ss}", "K{\"u}nze"), title in sentence case with "{pH}", journal "Journal of Chemical Information and Modeling". In this draft: `pmcid` PMC13508779 added. Note merged: the predictors record's full-text note, with this record's abstract sentence |
| `talley2010ph` | compartment tracking, this record, predictors | In the two sibling drafts: "{pH}" in the title. In this draft: `pmcid` PMC2911520 added. Note merged: full text for the two sibling records, abstract for this one |
| `yoon2021selective` | compartment tracking, this record | In the sibling draft: initials with full stops, title in sentence case with "{pH}" and "{B}", journal "ACS Chemical Biology". In this draft: `pmcid` PMC9104225 added. Note merged; a doubled full stop after the quotation removed |
| `yoon2022cathepsin` | compartment tracking, this record | In the sibling draft: initials with full stops, title in sentence case with "{B}" and "{pH}". In this draft: `pmcid` PMC9454093 added. Note merged: full text for the sibling record, abstract for this one; the licence sentence (CC BY 4.0), read on 8 December 2026 in the saved XML, replaces "CC BY per Europe PMC's licence field (not read as prose)" |
| `zaretckii2024approaching` | compartment tracking, this record, predictors | In the two sibling drafts: title in sentence case with "{pH}", journal "ACS Synthetic Biology". In this draft: `pmcid` PMC11421216 added, and "56%" written "56\%". Note merged: full text for the predictors record (Europe PMC XML) and for this record's check (PubMed connector), abstract for the compartment-tracking record; the licence sentence (CC BY 4.0) read on 8 December 2026 replaces "cc by (not read as prose)"; the quoted fragments are written with the source's "∼" as found in the XML that day |

Not among the eleven, and left as they are: `golyshina2006ph` and `qiu2026response` (compartment tracking and
predictors) and `luzia2022ph` (compartment tracking and identifiability) are shared and differ in the note only, so
the commit that lands them still has two notes to merge for each. In the merged notes, a statement carried from a
sibling draft about a full text this step did not open is marked "not re-read on 8 December 2026". Two sentences
elsewhere are now dated by this work and are not this step's to edit: the Status paragraph of
`ph_optimum_predictors_2026-12-07.md` says that for `sinharoy2026predicting` "the entry kept at merging is the one in
this draft", and the settled entry keeps that draft's note and PMCID in this draft's field form; and section 10 (F7)
of `ph_optimum_compartment_tracking_2026-12-07.md` says its draft is unchanged and differs in form from this one,
which was true when it was written, earlier on 8 December 2026.

### 7.3 What stays unconfirmed after the check and this step

1. The Consensus-only sentences of `kornhuber2015secretory`, `gado2025machine` (for this record) and
   `loell2018marginal`, and the abstract of `brown1970asparaginase` (section 6, item 9).
2. The full texts of `hofmann2000cloning`, `tomiuk1998cloned` and `hirschhorn2002computer`, and of Van Hove et al.
   1996 and Sun et al. 2010, were not requested again on 8 December 2026 by the check or by this step.
3. The optima resting on UniProt's reading alone (section 6, item 2), and the species of the two enzymes of
   `butor1995colocalization` (item 11).
4. The review status of `coant2017ceramidases` and `monti2010sialidases` (item 10), and the licences of
   `jenkins2009roles` and `kornhuber2015secretory` (item 12).
5. Seven of the eleven Human-GEM rules of section 1.5, the 82 reactions and the 26 "and" rules were recomputed by
   the check of 7 December and by neither the check of 8 December nor this step; the 17 UniProt flat files were not
   parsed again.
6. These corrections and the settled bibliography entries have had no independent check. (Added 8 December 2026:
   true when written. The recheck of the same day, `ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`, is
   that check; its findings R1 to R6 and what was done about each are in section 7.5. The edits of section 7.5
   have themselves had no independent check.)

### 7.4 Questions for the owner that the check raises (carried here unanswered)

1. Do the marks under the questions of section 4.5 read row 9.135 as the owner means it? Above all question 1: the
   row says "curate per protein", and this record proposes one row per (protein, reaction or substrate, direction).
   Is that finer key wanted?
2. The first fallback, "the same protein measured in another species": from which species, is the species recorded
   on the row, and is a value for the EC class or for a paralogue ever admitted? The six comparisons of section 3.2
   split three to two with one rough, and the two lysosomal cases disagree with each other.

### 7.5 After the recheck (round 2, 8 December 2026)

Written on 8 December 2026 by the step that applied the findings of the recheck
(`ph_optimum_isozymes_and_brenda_2026-12-07.recheck.md`, round 1, verdict "Fix": one blocking finding, R1, and five
minor, R2 to R6), on Fable 5.2 (`claude-fable-5-2`); its log is the part headed "Round 2" of
`ph_optimum_isozymes_and_brenda_2026-12-07.fix.progress.md`. Each finding was checked again before any edit. All six
are right; none is disputed, so no line is added under the recheck report. No finding of the record changes and
nothing is ruled. The record and its companion files as they stood before these edits are in the session's scratch
directory, `fable_queue_1208/S5-B_round2_prefix/round2/` (the copies taken before the first corrections, which the
folder already held, are kept beside them). This step's pages, reader's output and scripts are in scratch under
`fable_queue_1208/S5-B_fix2_work/`.

| | Finding | Re-read by this step | Correction, and where |
|---|---|---|---|
| R1 (blocking) | Section 6, item 9, said of `brown1970asparaginase` that "the publisher's host refused the reader on 7 December (HTTP 403)"; no step had requested the page that day, and the record says elsewhere that nothing refused the reader on 7 December | A search of the five logs of this record and of the session's log for the DOI, the article's identifier at the publisher and the publisher's hosts: before the recheck, no request of the article page by any step. The recheck's saved reader record of the DOI request (07:53:12 UTC) and the saved `linkinghub.elsevier.com` page, whose redirect field names `https://www.sciencedirect.com/science/article/pii/0020711X70900807`. This step's own request of that address with `experiments/read_public_page.py` at 08:09:29 UTC on 8 December 2026: HTTP 403, "the site answered with a refusal or a check that the visitor is human (HTTP 403)". A refusal, respected: not requested again and not sought by another route | Section 6, item 9, the Brown bullet: the sentence replaced as the recheck proposed, with this step's second refusal and a dated note of what the bullet said before. Section 5: the request added under "Refused, and respected" in the paragraph of 8 December, and to the row of `brown1970asparaginase`. The saved-pages paragraph near the top: the page named among the refusals of 8 December. The note of `brown1970asparaginase` in the bibliography draft: one sentence added. Section 7.1 (row B5) and 7.3 (item 1) are unchanged, as the recheck says. The first fix step's log line "the publisher's refusal of 7 December" is a log and stays as written; it is wrong in the same way, and so is the summary that step returned |
| R2 (minor) | Three counts of section 7.2 on `docs/references.bib` do not reproduce (1,155 entries with a PubMed id; 847 against 46; "Pt" in `volume` in 5), and their script was not saved | `docs/references.bib` at `5a6cd996`, which is `origin/main` after `git fetch` (compared byte for byte), counted on 8 December 2026 with a script that is saved (scratch `fable_queue_1208/S5-B_fix2_work/count_bib.py`): 1,445 entries; 1,121 with a `pmid` field (1,164 contain the string); 38 titles with "pH", all "{pH}"; "Pt" in `number` in 32 and in `volume` in 6, the sixth "113 Pt 21"; journal names among the 1,121: 867 capitalised, 63 in PubMed's lower case, 175 of one word, 15 mixed, one entry with none | Section 7.2: the sentence replaced with these counts, the recheck's 859 against 47 beside them and the reason the split differs between scripts. A dated line under the check report corrects the same counts in the first line the fix step added there. The reason for keeping this draft's form is unchanged |
| R3 (minor) | Section 5's row of `brown1970asparaginase` read as if Europe PMC held the record | The fix step's saved answer to the search by DOI (`fix_step/19d7050ecb25e4d8.txt`: hitCount 0); the recheck's saved search by title (scratch `S5-B_recheck_work/pages/2c8d401f9f9616e1.txt`: hitCount 0); this step's own search by title word, year and journal at 08:12:35 UTC (scratch `S5-B_fix2_work/pages/5b5dfc7f7006d3dc.txt`: hitCount 0). This step's two repeats of the search by DOI timed out (transient, not read) | The row now says OpenAlex and Crossref hold no abstract and Europe PMC holds no record |
| R4 (minor) | The recheck's repeat requests can be added | The recheck's log; and this step's own repeats: Europe PMC's `fullTextXML` for PMC6243250, HTTP 500 at 08:10:38 and 08:12:42 UTC (transient, not read); `https://doi.org/10.1515/hsz-2015-0109`, HTTP 202 with 2,019 bytes and no article at 08:10:54 and 08:13:05 UTC | Section 5 (the paragraph of 8 December) and section 6, item 9 (the bullets of `kornhuber2015secretory` and `loell2018marginal`): the requests of the recheck and of this step added with their times. Both stay unconfirmed |
| R5 (minor) | Section 7.3, item 6, "no independent check", was true when written | The recheck report | A dated clause added to the item, pointing to the recheck and to this section |
| R6 (minor, for the session) | The folder `ph_optimum_isozymes_and_brenda_2026-12-07_pages/fix_step/` holds ten Europe PMC records that carry abstracts of works whose licence is not verified as open | The folder: 33 files, ten of them Europe PMC core records with an abstract. Europe PMC's licence field in those ten reads "cc by" for `chan2009evidence`, `yoon2022cathepsin`, `sinharoy2026predicting`, `zaretckii2024approaching` and `schissel1998secretory`, "cc by-nc-nd" for `yoon2021selective`, and is empty for `butor1995colocalization`, `loell2018marginal`, `talley2010ph` and `jenkins2009roles`. A field is not a licence sentence; the sentences read as prose are those of section 6, item 12 | None in the record. Item 12 already says that the only full texts saved under `fix_step/` are the two XML files of articles whose CC BY 4.0 sentences it quotes, and that stays true; it does not speak of the ten records with abstracts, which this row now names. Whether the folder is committed and registered, with or without the ten records, is the session's decision |

What stays unconfirmed is as section 7.3 lists it, with two additions of fact: the publisher's page of Brown et al.
1970 refused the reader twice on 8 December 2026, so of the routes tried (PubMed, Europe PMC, Crossref, OpenAlex and
the publisher's page) none gives the abstract to the reader, and it stays unconfirmed until a copy of the article
is read; and the table of compartment pH of `loell2018marginal` has now failed eight
requests on 8 December 2026, all transient, and is to be requested again on a later day. The two questions of section
7.4 are carried unanswered, and this step raises no new one.
