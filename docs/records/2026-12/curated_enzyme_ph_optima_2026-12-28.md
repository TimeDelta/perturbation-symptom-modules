# A curated per-protein pH-optimum table for the enzymes of the graph: first pass, with its measured error rate (decisions 9.135, 9.191)

Class: record. Recorded 28 December 2026. Append only.

Filing note. This is a Fable pass (Fable 5.2, checked at the start and at each logged step; no fallback) started on
the owner's request of 28 December 2026: "can you please start the curation pass for this? i don't think it can be
determined how reliable the fit even is until we have a reliably curated data set". It rules nothing. It wrote three
files and edited no other: this record, its progress log `curated_enzyme_ph_optima_2026-12-28.progress.md`, and the
draft table `configs/curated_enzyme_ph_optima_draft.csv`. Nothing was committed or pushed.

**What kind of claim each sentence is.** "Measured here" means computed on 28 December 2026 from the saved files of
section 9, **on database files and Human-GEM v2.1.1's `genes.tsv`, not on a built graph release** (the release on
disk, `data/releases/v0.5` of 15 December 2026, was read only to compare the universe, section 1). A quotation from a
paper carries its PMID and how it was read: **FT** full text, **AB** abstract only, **CP** passages returned by the
Consensus full-text tool (not the version of record; see section 9), **PM** the PubMed connector's full-text tool.
Saved pages are under `data/raw/public_pages/curated_enzyme_ph_optima_2026-12-28_pages/`, scratch scripts and tables
under `data/raw/curated_enzyme_ph_optima_2026-12-28_work/`; neither is in git, and this container was fresh, so
every source of the 27 December record was fetched again.

Sections were written as the work went, so 7 precedes 5; section 0 was written last, and section 11 is an
addendum whose counts supersede those of sections 3 and 5 where they differ.

## 0. The answer in one place

**Is a reliably curated set reachable from what the routes hold? Partly, and smaller than 700.**

1. **The 438 "added" proteins are mostly not values.** On Human-GEM v2.1.1 the count is 439 EpHod-only proteins
   (701 candidates in all, 24.5% of 2,863). BRENDA's own commentary, read for every one, marks 356 of the 439 (81%)
   as assay conditions only, and **143 of the 152 at exactly 7.4 or 7.5 (94%)**. In the seeded sample 0 of 20 of
   those at 7.4/7.5 were optima of the human protein (Wilson 95% interval 0 to 16%) and 2 of 20 of the rest (3 to
   30%). About 30 of the 439 are optima; about 400 are not.
2. **UniProt's comments are good for enzymes and not for transporters.** 12 of 13 resolved enzyme rows were
   confirmed (67 to 99%); 0 of 4 resolved transporter rows (each was the edge of the tested range). One enzyme row
   was an assay condition misread as an optimum (DCXR).
3. **BRENDA's non-assay rows are a second route of unknown quality**: 4 of 7 resolved rows were optima (25 to 84%),
   13 of 20 could not be resolved without the paper.
4. **The table** (`configs/curated_enzyme_ph_optima_draft.csv`, 2,492 rows, 911 proteins) carries every claim with
   its source, quoted comment or commentary, PMID where known, kind and verdict. **326 proteins (11% of the
   universe) have a usable optimum claim; 38 have one confirmed by a second paper or by the primary text.** That is
   the honest size of the curated set today: not 25%, and closer to the 9% the project started with.
5. **For judging the fit:** the 27 December replication test ran on a set that is about nine-tenths assay buffer
   and should be recorded as uninformative. The set to judge it on is the **207 human UniProt enzyme proteins**
   (section 6), after their papers are read, since their residual error (about 1 in 13, interval up to 1 in 3) is
   as large as the effect in question.
6. **BRENDA was reachable after all** through its public table pages, so the commentary discriminator did not wait
   on the owner. What the owner's archive would add is a pin and the range field (section 7).

Section 10 gives the weakest point (the assay verdicts rest on BRENDA's commentary, checked in few primary texts)
and the check that would overturn it. Section 11 is the addendum with the final counts.

## 1. The universe and the candidate set, recomputed on Human-GEM v2.1.1

**The universe, fixed for the whole pass: the 2,863 distinct UniProt accessions in the `geneUniProtID` column of
Human-GEM v2.1.1's `genes.tsv`** (2,870 genes; four genes carry two accessions; SHA-256
`3d56ce634b26f7d327702e0bee2b309533e9e4b75435b9d2b063af8238ccf0e4`, equal to the pin of
`scripts/fetch_raw_sources.sh:143`). It is Human-GEM's gene list and not the graph's protein nodes, for a stated
reason: the pH optimum of 9.135 belongs to enzymes of the metabolic layer, and the graph release on disk (`v0.5`,
created 15 December 2026, commit `80274838`) holds 12,718 protein nodes of which 2,860 are `in_metabolic_layer`;
2,851 of the 2,863 accessions match a protein node's `uniprot_entry`. So the two differ by about a dozen proteins,
and every count below is on the 2,863. The 27 December counts were on v2.0.1 (2,839 proteins); the differences below
are that change of pin and nothing else, since EpHod's table and the OED download are byte-identical to 27 December
(section 9) and UniProt is the same release, 2026_04.

Measured here (`build_candidates.py`):

| | v2.1.1, 28 December | v2.0.1, 27 December |
|---|---|---|
| Proteins in the universe | 2,863 | 2,839 |
| With a UniProt pH-dependence comment | 262 (265 comment blocks) | 262 |
| ... an optimum parsed by script | 251 | 248 |
| With a row in EpHod's table | 512 | 511 |
| Both | 73 | 73 |
| **Either (the candidate set)** | **701 (24.5%)** | 700 (25%) |
| EpHod only | 439 | 438 |
| ... at exactly 7.4 or 7.5 | 152 (66 + 86) | 152 |
| With any row in the Open Enzyme Database (assay pH of kinetic constants, not optima) | 349; 171 of them outside the 701 | 349 |

Evidence tags on the 265 UniProt comment blocks: experimental (ECO:0000269) on 253, curator inference (ECO:0000305)
on 4, none on 8; 256 blocks name at least one PMID. All 512 EpHod rows of the universe are labelled `Homo sapiens`.

**The distribution of values at 0.1 resolution** (value:count; EpHod values rounded to 0.1):

- EpHod-only, 439 proteins: 4.2:1 4.5:2 5.0:2 5.6:2 5.7:1 6.0:9 6.1:1 6.2:1 6.3:2 6.4:1 6.5:20 6.7:3 6.8:11 6.9:2
  **7.0:27** 7.1:5 **7.2:25** 7.3:8 **7.4:83 7.5:105** 7.6:16 7.7:11 7.8:29 7.9:7 8.0:28 8.1:2 8.2:9 8.3:3 8.5:4 8.6:2
  8.7:1 8.8:1 8.9:2 9.0:10 9.1:1 9.4:1 9.5:1.
- EpHod, protein also has a UniProt comment, 73: 4.5:1 5.0:2 5.2:1 5.3:1 5.5:1 6.2:2 6.5:1 6.7:2 7.0:7 7.1:1 7.2:8
  7.3:1 7.4:11 7.5:10 7.6:2 7.7:2 7.8:3 8.0:3 8.1:1 8.2:3 8.5:4 8.6:2 9.0:2 9.2:1 10.0:1.
- UniProt, first parsed optimum (midpoint of a range), 251: 3.2:1 3.8:1 4.0:3 4.2:3 4.4:1 4.5:2 4.6:1 4.8:5 5.0:6
  5.2:2 5.3:3 5.5:7 5.6:2 5.8:3 6.0:7 6.2:5 6.3:1 6.4:1 6.5:16 6.6:4 6.7:3 6.8:4 6.9:2 7.0:25 7.2:6 7.3:1 7.4:8
  7.5:23 7.7:2 7.8:8 7.9:1 8.0:33 8.1:4 8.2:10 8.5:17 8.6:2 8.8:7 9.0:8 9.3:1 9.4:1 9.5:4 9.6:1 9.8:2 10.0:3 10.4:1.

Three things the histogram shows before any source is read:

1. **The 7.4/7.5 signature is larger than "152".** 106 of the 439 EpHod-only values carry more than one decimal
   (P21673 is 7.47): EpHod's value is an average over several BRENDA rows, so a mean of 7.4, 7.5 and 7.5 is not
   "exactly 7.4 or 7.5". At 0.1 resolution **188 of 439 (43%) sit at 7.4 or 7.5**, against 31 of 251 (12%) of UniProt's
   optima. Exact counts: 7.0: 26; 7.2: 17; 7.4: 66; 7.5: 86; 8.0: 28.
2. **7.2 shows the same pattern, 7.0 does not clearly.** EpHod-only has 25 values at 7.2 (17 exact) against UniProt's
   6; at 7.0 it has 27 against UniProt's 25, and at 8.0 28 against 33. 7.0 and 8.0 are whole numbers a pH-activity
   profile measured at whole units returns, so they cannot be screened by value alone.
3. **EpHod-only has almost no acid tail**: 6 values below 6.0 of 439 (1.4%), against 40 of 251 (16%) in UniProt.

## 2. The machine routes, what each one is, and the rule that attaches to it

| Route | What a row of it is | Independence | State on 28 December |
|---|---|---|---|
| **UniProtKB pH-dependence comment** (release 2026_04) | a curator's sentence, usually "Optimum pH is X", with evidence PMIDs | one source with the paper it cites | 262 proteins, 265 comment blocks, all in the table with the verbatim sentence, the PMIDs and the evidence code |
| **EpHod `pHopt_data.csv`** (Zenodo 14252615; BRENDA rows its authors retrieved on 25 May 2022) | one number per accession, **the mean of every BRENDA pH Optimum row that named the accession, assay rows included** (measured here, section 3) | **not independent of BRENDA: it is BRENDA re-served** | 512 proteins; SHA-256 identical to 27 December (`6c2ce7f6...fa75a3e9`) |
| **BRENDA release 2026.1, public pH Optimum table pages** (`www.brenda-enzymes.org/all_enzymes.php?ecno=<EC>&table=pH_Optimum`) | one row per (value, organism, accession list, commentary, literature id); the commentary says "assay at" where the value is an assay pH | one source with the paper it cites; the same evidence as EpHod | read page by page under the site's robots file, see below |
| **Open Enzyme Database 1.0.0** | the assay pH of each kinetic constant; **not an optimum route at all** | built from BRENDA and SABIO-RK | 349 proteins; kept in its own column, `oed_kinetic_assay_ph_wildtype` |
| **SABIO-RK** | kinetic entries with assay conditions | - | **refused**: `sabiork.h-its.org/robots.txt` answers "User-Agent: *", "Disallow: /"; the reader refused the REST address. Not routed around. The pacing rule for a documented API lifts a crawl delay, not a disallowed path |
| **UniProt comment of another vertebrate with the same gene symbol** | the orthologue step of row 9.135, listed only | not a human value | 253 comment blocks, each on its own row with `organism_is_human` False and verdict `unverified` |

**BRENDA: what was and was not done.** The release download behind the licence checkbox was not requested and
nothing was done to get past it. What was read is the public website, the route the 8 December pass used for 35 EC
numbers (`ph_optimum_curation_9135_2026-12-08.md`, section 8: "which its robots file allows"). The robots file read
on 28 December says, for every reader, "Crawl-delay: 2" and "Disallow: /taxonomy2"; the table and literature pages
are outside the disallowed path, each page states "Release 2026.1 (March 2026)", and requests were spaced 3 to 6
seconds apart through `experiments/read_public_page.py`. Every page carries the site's CC BY 4.0 footer as the 8
December record quotes it; the licence cell is not mine to write. **This changes what the owner has to supply:
section 7.**

The committed subset `data/brenda/brenda_2026_1_human_regulation_subset.json.gz` was checked as asked: it holds
`protein`, `inhibitor`, `ki_value`, `activating_compound`, `cofactor`, `metals_ions`, `ic50_value` and `reference`
blocks for 1,806 EC numbers and **no pH field**; its references carry PMIDs under per-EC local numbers, not the
literature ids the pH tables show, so it cannot even map a pH row to its paper.

**OED and the non-commercial question, put to the session.** Two sentences were met and they do not agree in scope:
the provider's API description says "The Open Enzyme Database dataset is licensed under the Creative Commons
Attribution 4.0 International License (CC BY 4.0). This means you are free to share and adapt the material for any
purpose, even commercially" (`68cd4ef0c0ba4735.txt`), while the 27 December record read the paper's own licence as
CC BY-NC 4.0 and SABIO-RK, one of OED's two sources, as "Non-Commercial Purpose only". **Would an NC term bar
committing values derived from it?** The repository's releases are already non-commercial ("CC BY-NC-SA ... because
SIDER-derived rows are included", `data/releases/v0.5/MANIFEST.json`), so an NC term would not by itself bar a
committed derived column; a share-alike or no-derivatives term, or SABIO-RK's "internal ... research" wording, could.
That is for the session to settle on Opus. Until then the OED-derived values sit in one column that can be deleted
without touching any verdict: **no verdict and no value_kind in the table depends on OED.**

## 3. The assay-pH screen over the whole candidate set

**The screen did not need a sample: BRENDA says which of its own rows are assay pH, and EpHod dropped that
commentary.** BRENDA's pH Optimum table carries a commentary cell per row, and for most human rows it reads "assay
at" (variants met: "activity assay", "kinetic assay", "assay conditions for several enzyme forms ...", "tRNA
aminoacylation assay", "inhibition assay", "assay pH"; every commentary containing "assay" is counted as an assay
row). EpHod's table has no such column. Measured here on the 524 EC numbers of the candidates' proteins (382 from
EpHod's rows, 142 more from the UniProt-commented proteins; 505 have at least one row, 24 pages hold none; every
request answered, none refused), `census.py`:

- BRENDA rows in those tables: 14,363; for *Homo sapiens* 2,511, of which 58% are assay rows.
- Human rows that name an accession of the universe: 1,243. **980 (79%) are assay rows; 263 are not.** 457 of the
  1,243 list more than one accession.
- **EpHod's number is the plain mean of those rows, assay rows included**: for 462 of the 501 EpHod proteins that
  still have accession rows in release 2026.1, EpHod's value equals the mean of all the protein's current BRENDA rows
  to within 0.05 pH (490 to within 0.25; the rest reflect rows added or changed since May 2022).

**The 512 EpHod candidates, by what BRENDA 2026.1 says about the rows behind them:**

| | every row an assay row | assay and non-assay rows | no assay row | no accession row found | total |
|---|---|---|---|---|---|
| EpHod-only, exactly 7.4 or 7.5 | **143 (94%)** | 2 | 6 | 1 | 152 |
| EpHod-only, any other value | **208 (72%)** | 28 | 41 | 10 | 287 |
| Also has a UniProt comment | 40 | 17 | 16 | 0 | 73 |
| **All EpHod candidates** | **391 (76%)** | 47 | 63 | 11 | 512 |

By exact value among the 439 EpHod-only proteins (assay-only / mixed / non-assay only / none): 7.0: 20 / 0 / 5 / 1 of
26; **7.2: 15 / 2 / 0 / 0 of 17**; 7.4: 64 / 1 / 1 / 0 of 66; 7.5: 79 / 1 / 5 / 1 of 86; 8.0: 24 / 0 / 3 / 1 of 28. At
0.1 resolution, 176 of the 188 values at 7.4 or 7.5 are assay-only. **So the pattern is not confined to 7.4 and 7.5:
it holds at 7.0, 7.2 and 8.0 and for 72% of every other EpHod-only value.** The 27 December estimate, "about a third
of those probably an assay pH", was low by more than half: by BRENDA's own commentary it is 80% of the 439 (351).

The same split in BRENDA's rows themselves (human rows naming a universe accession; non-assay / assay): exactly 7.0:
21 / 65; exactly 7.2: 0 / 39; exactly 7.4: 13 / 312; exactly 7.5: 20 / 223; exactly 8.0: 22 / 94. The 263 non-assay
rows spread from 4.0 to 11 with their largest counts at 8.0 (29), 8.5 (25), 7.0 (24), 9.0 (21) and 7.5 (21): once
the assay rows are out, the spike at 7.4 is gone (13 rows) and the distribution resembles UniProt's.

**What resolved each of the 152 at exactly 7.4 or 7.5:**

| Resolved by | Proteins | Outcome |
|---|---|---|
| BRENDA's own commentary: every row behind the value is an assay row | 143 | assay pH; `value_kind` `assay_ph`, EpHod row `contradicted` |
| ... of which also checked in the primary text (sample, section 4) | ACY3 by full text; AGPAT1 by a passage search that found no pH-optimum passage | assay pH confirmed for ACY3, not contradicted for AGPAT1 |
| BRENDA has a non-assay row beside assay rows (HAO1 Q9UJM8: "7.5 -"; SPHK2 Q9NRA0: "7.4 -" on a two-accession row) | 2 | not resolved: the non-assay rows are uncommented and at the assay value; `assay_ph_suspect` |
| BRENDA has only non-assay rows (GMDS O60547 "7.5 -"; SMPD2 O60906 "7.4 N-SMase", two accessions; INPP4A Q96PE3 "7 - 8 -"; NAMPT P43490 "7.5 for both, NMN synthesis and ATP hydrolysis activity"; EBP Q15125 "7.5 -"; ADPGK Q9BRR6 "7.5 -") | 6 | not resolved by a second source; five stay `assay_ph_suspect`, INPP4A's range row is `single_source` |
| No accession row in release 2026.1 | 1 | not resolved; `assay_ph_suspect` |
| A UniProt sentence saying "Optimum pH is" | 0 | by construction: these 152 have no UniProt comment |
| A second database's independent row | 0 | none of the 152 has a non-BRENDA route |

So **143 of 152 are resolved, all as assay pH, and none as an optimum**; 9 remain suspects. Counts for 7.0 and 7.2
are in the table above; the same rule was applied to them and to every other value.

**The screen also cuts the other way, into UniProt.** A UniProt sentence "Optimum pH is X" was treated by the brief
as a resolution in itself. It is not always: for DCXR (Q7Z4W1) UniProt reads "Optimum pH is 7.0" from the paper
BRENDA reads as "7 | assay at" (the same PMID, 11882650), and the paper's own sentence is that the reductase
activities "decreased by increasing the pH from 5.8 to 9.0 and exhibited about 40% of their maximum at pH 7.0"
(section 4). The mechanical version of that check, a BRENDA assay row from the same paper at the same value as a
UniProt optimum, is reported in section 5.

**How far the two label sources agree, split by this screen** (the 71 proteins with a parsed UniProt optimum and an
EpHod value; 27 December gave 0.664 RMSE on 68 for v2.0.1): EpHod against UniProt, RMSE 0.72 overall; **0.78 where
every BRENDA row is an assay row (n = 39, six more than 1.0 apart), 0.34 where none is (n = 16, none more than 1.0
apart)**. Directly: the mean of a protein's non-assay BRENDA rows against UniProt, RMSE 0.36 and mean absolute
difference 0.21 (n = 32); the mean of its assay rows against UniProt, RMSE 0.90 (n = 55). **The 0.58 RMSE "floor
between the two label sources" of the 27 December record (its section 6.3) is therefore mostly the assay-pH rows; the
disagreement between two curations of real optima is nearer 0.35.** Many of those pairs are the same paper curated
twice, so 0.35 is a figure for curation, not for measurement.

## 4. The reliability sample: what fraction of each route's values are optima of the human protein

**Design.** Seed 20261228. Three strata fixed and drawn **before** any BRENDA row or paper was read for them
(`draw_sample.py`; `random.Random(seed + k).sample` over the accession-sorted stratum, k = 0, 1, 2), 20 proteins each:
A, the 152 EpHod-only proteins at exactly 7.4 or 7.5; B, the 287 other EpHod-only proteins; C, the 251 proteins
whose UniProt comment a script parsed to an optimum. A fourth stratum was drawn **after** the census, because the
census showed it is where the usable BRENDA values are (`draw_sample_d.py`, seed + 3): D, the 71 proteins with a
non-assay, single-accession, numeric BRENDA row and no UniProt comment, 20 proteins, one row each. Three proteins of
D were already in B (CA1, QTRT1, CTSF). 77 distinct proteins in all. The drawn accessions are in the progress log
(step 6) and the per-protein outcomes, with the sentence that decided each, are on the rows of the draft table
(`note` begins "SAMPLE CHECK" or "ROW CHECK").

**How each was checked, and the limit of it.** For every sampled value the primary reference was identified (the
UniProt comment's PMIDs; for BRENDA rows the literature page of the row) and read as far as it could be reached:
open full text at Europe PMC (FT), passages of a CC BY article through the Consensus tool where the publisher's site
refused the reader (CP; all are *J Biol Chem* papers), one author manuscript through the PubMed tool (PM), otherwise
the abstract (AB). **An abstract rarely states a pH optimum**, and most of the older enzymology is closed, so
"unresolved" below means the text could not be reached, not that the value is wrong. Two further evidence levels
are not a reading of the primary and are named as such: BC, BRENDA's commentary alone (which is how an assay row is
known to be one), and BR, a BRENDA row from a different paper than the one UniProt cites.

**Results** (Wilson 95% intervals; `reliability.py` on the two ledgers):

| Stratum (population) | Optimum of the human protein | Assay pH | Other not-an-optimum | Unresolved | Optimum, of all 20 | Optimum, of those resolved |
|---|---|---|---|---|---|---|
| **A** EpHod-only at exactly 7.4/7.5 (152) | 0 | 20 | 0 | 0 | **0% (0% to 16%)** | 0 of 20: 0% (0% to 16%) |
| **B** EpHod-only elsewhere (287) | 2 | 16 | 1 | 1 | **10% (3% to 30%)** | 2 of 19: 11% (3% to 31%) |
| **C** UniProt comment (251) | 12 | 1 | 4 | 3 | **60% (39% to 78%)** | 12 of 17: 71% (47% to 87%) |
| ... C, proteins with an EC number (14 drawn) | 12 | 1 | 0 | 1 | 86% (60% to 96%) | **12 of 13: 92% (67% to 99%)** |
| ... C, proteins with no EC number, all transporters (6 drawn) | 0 | 0 | 4 | 2 | 0% | 0 of 4: 0% (0% to 49%) |
| **D** BRENDA non-assay single-accession row, no UniProt comment (71) | 4 | 0 | 3 | 13 | 20% (8% to 42%) | 4 of 7: 57% (25% to 84%) |

How the 60 of A, B and C were resolved: by reading the primary (FT, CP, PM or AB) 2 of 20 in A, 6 of 20 in B, 15 of
20 in C; by a BRENDA row from a different paper (BR) 2 in C; by BRENDA's commentary alone (BC) 18 in A and 13 in B.
**So the A and B figures rest mainly on BRENDA's "assay at" flag, which is BRENDA's curator saying the value is not
an optimum.** Where that flag was checked in the paper it held every time, though the check is thin: 2 full texts
(ACY3, 7.5, "50 mM Na-phosphate buffer, pH 7.5", six pH sentences, all buffers; SOD3, "7.4 - 9", fourteen pH
sentences, none on an optimum) and 3 passage searches that found no pH-optimum passage (AGPAT1, SRR, DUT). No
flagged row turned out to be an optimum. No sampled value was a stability optimum, and none was another species'
value entered for the human protein, with one probable exception in D (HACL1, below).

**What the not-an-optimum cases were**, since they say what to distrust:

- **Assay pH entered as an optimum, in UniProt too.** DCXR (Q7Z4W1): UniProt "Optimum pH is 7.0" (PMID 11882650).
  The paper (CP): "These activities decreased by increasing the pH from 5.8 to 9.0 and exhibited about 40% of their
  maximum at pH 7.0", with kinetics measured "in 0.1 M potassium phosphate buffer, pH 7.0"; BRENDA reads the same
  paper as "7 | assay at".
- **The edge of the tested range entered as an optimum: every transporter resolved (4 of 4).** SLC44A2 "Optimum pH
  is 8.5" (FT, PMC8081925): transport "was reduced when extracellular pH was lowered from 7 to 5.5 and stimulated
  when pH was increased to 8.5", with buffers from 5.5 to 8.5. SLC22A16 "8.5" (CP): "The rate of CT2-specific
  transport gradually increased as the pH was increased from 5.5 to 8.5." SLC29A2 "5.5" (AB): "quite efficient at an
  acidic pH of 5.5 ... the uptake activity decreased with increasing pH". SLCO1B1 "6.5" (AB): "a low extracellular pH
  stimulated transport activity". These are monotone dependences on *extracellular* pH; the number is the last pH
  tried. In D, FMO3's "8.4" is the same thing for an enzyme: a comparison of 8.4 with 7.4 in liver microsomes (AB).
- **A crystallisation buffer.** QTRT1 (Q9BXR0), BRENDA "7.8 | -" (FT, PMC6165067): the paper's only pH values are
  purification buffers and the "crystallization condition (100 mM Tris pH 7.8, 200 mM KBr, 200 mM KSCN". **An
  uncommented BRENDA row is therefore not safely an optimum**; 166 of the 263 non-assay rows are uncommented.
- **A review's general sentence attached to every organism.** TPI1 (P60174), BRENDA "8 | optimum is near pH 8.0",
  from a 2010 review, on the rows of at least seven organisms including the human one.
- **Probably the rat enzyme.** HACL1 (Q9UJ83), BRENDA "7.5 - 8 | in Tris buffer" for both rat and human from one
  paper whose abstract says "The cleavage enzyme was purified from the matrix protein fraction of rat liver
  peroxisomes". Counted unresolved, since the text was not reached.

**And what the confirmed optima looked like.** Of the 12 in C: read in the text or passages 6 (HSD17B14, PRPS2,
PLA2G2E, POLN, ALG13, NTAN1), in the abstract 4 (ACER3, ISYNA1, PLA2G2F, and AOC1 indirectly from the two pKa
values of its kcat profile), by a second paper's BRENDA row 2 (CTSL, GNS). One confirmed value is off by 0.1: PRPS2,
where the paper says "PRSII was most active at pH 7.4" and UniProt's 7.5 comes from a sentence about phosphate
("Optimum activity at pH 7.5 was obtained at a Pi concentration of 40-50 mM"). Several are ranges or plateaus
(PLA2G2E "within pH 7-9"; NTAN1 "between pH 6.0-7.5", 6.0 being the lowest pH tried), one was "data not shown"
(POLN), and GNS's 4.8 is one substrate's value among 3.9 to 5.7.

**Unresolved in C:** NADK (UniProt 7.5 and BRENDA 7.8 from the *same* paper, PMID 11594753, which was not reached),
and two transporters (SLC47A1, SLC46A1).

**Scaled to the candidate set**, as rough arithmetic and no more: A contributes 0 of 152 (upper bound 24); B about
11% of 287, some 30 proteins (9 to 89); so of the 439 EpHod-only "values", **about 30 are optima of the human
protein and about 400 are not**. The census of section 3 agrees from the other side: 77 of the 439 have any
non-assay BRENDA row, and by stratum D only about half of such rows that could be checked were optima.

## 7. BRENDA: what the public pages already gave, what the release would still add, and the one thing the owner must supply

The brief expected BRENDA's own `ph_optimum` records, "with their commentary and literature references", to be out
of reach without the owner. **They were not: the public table pages carry the value, the organism, the accession
list, the commentary and the literature id of every row, for release 2026.1, and the site's robots file admits
them.** So the single best discriminator between an optimum and an assay pH is already applied to every candidate
(section 3), and this pass is not waiting on the archive for it.

Parser check, since everything in section 3 rests on it: on the 567 table pages saved by about 15:47 UTC, each of the 2,480
collapsed groups ("N entries") has exactly N sub-rows in the saved HTML (11,359 rows), so no hidden row is lost.

**What the release archive (the JSON behind the licence checkbox the owner ticked on 14 October 2026) would still
add:**

1. **A pin.** One file with one SHA-256 in place of several hundred saved pages (640 table pages and 264 literature pages by the time section 9 was written), so that the table can be regenerated
   by a committed extractor (the regulation extractor `experiments/extract_brenda_enzyme_regulation.py` is the
   pattern). The saved pages are in `data/raw/`, outside git; a new container loses them, as this one had lost the
   27 December files.
2. **The reference list with PMIDs in the same file**, so that "is this the same paper UniProt cites" is a join
   and not one literature page per row. This pass read 264 literature pages for it and has not covered the
   assay rows.
3. **`ph_range`**, the field the width of 9.135 needs; not read here (the public `table=pH_Range` pages exist and
   the 8 December pass read 35 of them).
4. **A completeness check** of the page route against the file, row for row.

**What it would not add:** an accession where BRENDA's protein entry has none (1,268 of the 2,511 human rows read
name no accession; the JSON's protein entries are the same entries), and a statement of how an uncommented row was
obtained (166 of the 263 non-assay rows).

**The one thing the owner must supply is therefore not the discriminator but the pin, and beyond it the papers.**
In order of what it unblocks:

- **The BRENDA 2026.1 JSON archive again** (the file already downloaded on 14 October 2026), placed under
  `data/raw/brenda/`. With it the BRENDA rows of the draft table become reproducible from a pinned file. Without
  it, the session needs to rule whether rows read from saved public pages, each with its page hash and read time on
  the row, are acceptable provenance for a committed table. I would accept them for a draft and want the pin before
  anything is built from them.
- **Full texts the reader cannot reach.** Of the 77 sampled proteins, 17 stayed unresolved and about 30 more rest on
  BRENDA's commentary alone, almost all because the paper is closed or is a PMC author manuscript that Europe PMC's
  full-text service answered 500 for all day. No database settles those; only the papers do. A list of the PMIDs is
  in section 8.

## 5. What the draft table holds

`configs/curated_enzyme_ph_optima_draft.csv`, as built at 15:54 UTC on the 524 candidate EC pages (section 11 gives
the figures after the remaining EC pages were read): **2,273 rows, one per protein per source claim, for 848
proteins** (744 with at least one row about the human protein; 104 with only a row from another vertebrate's entry
of the same gene symbol).

| Route (`source_route`) | Rows | `optimum` | `assay_ph` | `unclear` | What a row is |
|---|---|---|---|---|---|
| `uniprot_comment` | 265 | 251 | 1 | 13 | one pH-dependence comment of the human entry, the comment quoted whole, with the PMID of its evidence tag |
| `brenda_2026.1_ph_optimum_page` | 1,243 | 257 | 980 | 6 | one row of BRENDA's pH Optimum table that names the accession, with its commentary quoted and its literature id |
| `ephod_table_from_brenda_2022` | 512 | 63 | 391 | 58 | EpHod's one number for the protein; kept so the screen's verdict on it is on the row, never as a value |
| `uniprot_comment_other_vertebrate_same_gene_symbol` | 253 | 242 | 0 | 11 | listed for whoever curates next; `organism_is_human` False, verdict `unverified`, **not used anywhere** (no value by analogy; a same-symbol entry is not a verified orthologue) |

**How to read `verdict`, which is about the row's claim and not about the protein:**

- `curated` (65 rows: 34 UniProt, 31 BRENDA): a second, different paper agrees within 0.5 pH (a BRENDA non-assay
  row from another PMID against a UniProt comment, or the reverse), or the sample of section 4 read the primary
  text and confirmed it. 38 proteins have a `curated` row whose `value_kind` is `optimum`.
- `single_source` (1,341 rows): one source. **On a BRENDA row whose `value_kind` is `assay_ph` (most of them) this
  means "BRENDA's commentary says this is an assay pH, and nothing else was read"; such a row is not an optimum and
  a reader must filter on `value_kind == optimum` first.** On an `optimum` row it means one paper, as one database
  read it. UniProt and BRENDA citing the same PMID count as one source, and the row's note says so (20 UniProt
  rows).
- `assay_ph_suspect` (65 rows): the value is offered as an optimum but sits where an assay pH would, or another
  route marks the same paper's same value as an assay pH (UniProt's UROS 8.2, which BRENDA reads from PMID 18004775
  as "8.2, assay at").
- `contradicted` (448 rows): 438 are EpHod numbers that BRENDA's own rows show to be, or to average in, assay pH
  values; 5 are BRENDA rows and 5 UniProt rows the sample read against the paper (DCXR and the four transporters of
  section 4).
- `unverified` (354 rows): the 253 other-vertebrate rows, and human rows where the claim cannot be tied to one
  protein (a BRENDA row listing several accessions, an EpHod number with no accession row behind it).

**Counts of proteins a reader can actually take a value for** (human rows, `value_kind == optimum`, verdict
`curated` or `single_source`, EpHod excluded): **301 proteins**: 207 from UniProt alone, 40 from both UniProt and
a BRENDA non-assay row, 54 from a BRENDA non-assay row alone (52 of them with no UniProt comment at all; 33 of their
67 rows are uncommented, which section 4's stratum D found to be the weakest kind of row).

**Columns that are mostly empty and why.** `temperature_c`, `substrate` and `assay_buffer` are filled only where
the quoted comment or commentary states them; I did not read 1,500 papers for them. `range_low` and `range_high`
are the source's own range for the optimum (UniProt "6.5-7.5"), not a pH-activity width; no width was curated.
`oed_kinetic_assay_ph_wildtype` is the Open Enzyme Database's assay pH for the protein's wild-type kinetic
constants, in its own column so it can be dropped whole (the 27 December record left OED's licence question open;
it is an assay pH by construction and was never used as an optimum or as a second source).

**Not merged:** the 29 proteins of the 8 December tranche
(`docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md` and its `_rows.csv`) are not copied into this
table. Their rows were curated by reading papers and stand on their own record; the session can join them by
accession.

## 6. What the measured error rate implies for judging the sequence fit of 27 December (section 6.2 of that record)

1. **The fit's "does not replicate" test was run mostly on assay pH values.** Section 6.5 of the 27 December
   record scored the fit on EpHod-only human proteins. Of those 439 values, 351 (80%) come only from BRENDA rows
   that BRENDA itself marks as assay conditions, and in the sample 0 of 20 at 7.4/7.5 and 2 of 20 elsewhere were
   optima of the human protein. A test set that is about nine-tenths assay buffer cannot show a gain and cannot
   show the absence of one. **The 6.5 result should be recorded as uninformative, not as a failed replication**,
   and the same holds for the EpHod-only row of 6.6 and for 6.4's reading of the EpHod comparison.
2. **The "0.58 floor" between sources is mostly the same artefact.** Where a protein has a UniProt optimum and an
   EpHod value, the two differ by RMSE 0.72 overall, 0.78 where the EpHod value is assay rows only (n=39) and 0.34
   where it is non-assay rows only (n=16); BRENDA's non-assay rows against UniProt give RMSE 0.36, mean absolute
   difference 0.21 (n=32). So two curated readings of the literature agree to about 0.35 pH, not 0.58, and that
   includes pairs that read the same paper. Measured here, on the files of section 9.
3. **The human UniProt test set is not clean either, in a specific and removable way.** 46 of the 262 commented
   proteins have no EC number; the 43 with a parsed value are SLC/SLCO transporters, and all four that the sample
   resolved were the edge of the tested pH range, not an optimum. They sit unevenly in the bands the 27 December
   record's section 12 compares (8 of 40 below pH 6, 14 of 94 at 8 and above). For enzymes, 12 of 13 resolved rows
   were confirmed (Wilson 67-99%), 12 of 14 drawn (60-96%).
4. **Independence from the fit's training labels.** The fit was trained on UniProt comments of non-human proteins.
   Every human row is therefore a different protein, so the human UniProt rows are independent at the protein
   level but **not at the route level**: same curators, same reading habits, and orthologues of training proteins.
   The only part of this table independent of the route is the BRENDA non-assay rows of proteins with no UniProt
   comment (52 proteins), and that is the least reliable part (stratum D: 4 of 7 resolved rows were optima, Wilson
   25-84%; 13 of 20 unresolved). It is a second method, to be reported beside the first and never pooled with it
   (the uniform-method rule).
5. **The uniform subset I would judge the fit on:** human UniProt-comment rows of proteins with an EC number, value
   parsed, verdict `curated` or `single_source`: **207 proteins (209 rows)**, 34 of them with a second paper or a
   primary-text confirmation. Report the 52 BRENDA-only proteins separately as method-dependent.
6. **Even that subset cannot yet separate a 0.13 pH gain.** With about 1 row in 13 wrong (and the interval reaching
   1 in 3) and wrong rows off by 1 to 2 pH units (DCXR: 7.0 stated, about 40% of maximum there), label error in the
   test set is of the size of the mean-absolute-error difference the 27 December record was trying to read. **So
   the owner's judgement stands as measured: the fit cannot be judged on what was on disk, and it can be judged on
   the 207 only after their papers are read**, which is a bounded job (section 8).
7. **Training on EpHod's labels would import the same problem.** On the pages read, 45% of BRENDA's non-human rows
   that carry an accession are assay rows (n=2,831), against 78% of the human ones (n=997). Any use of EpHod or
   BRENDA rows as labels has to drop the rows whose commentary contains "assay" first.

The fit's predictions were not on this container (a fresh one), so nothing was rescored here; items 1 and 5 say
what to rescore.

## 8. What is unresolved, and what I would curate next

**In order of what each step buys for purpose (2):**

1. **Read the primary paper for each of the 207 UniProt enzyme rows** (one PMID each on 256 of the 265 comments),
   recording the sentence, the tested range, the substrate and the buffer, and marking each row optimum, assay pH
   or edge of range. The sample took about 5 minutes a row where the text was open. This is the set the fit is
   judged on; nothing else moves purpose (2) as much.
2. **Decide the transporters as a class, not row by row**: whether a transport pH dependence is an "optimum" in
   9.135's sense at all. That is the owner's decision; the table marks the 46 proteins with no EC number.
3. **Read the papers behind the 52 BRENDA-only proteins**, starting with the 34 rows that carry a commentary.
4. **Papers the reader could not reach**, where a full text from the owner would settle a sampled row. Stratum C:
   SLC47A1 (PMIDs 16330770, 17509534, 21128598), SLC46A1 (17129779, 17475902), NADK (11594753; UniProt reads 7.5
   and BRENDA 7.8 from this one paper). Stratum B: IDO2 (24875753). Stratum D: PEPD (33045291), B4GALT5 (9435216),
   PTS (8216273), HMGCL (17692550), ENPP7 (12885774), IDO1 (18274832), DHPS (28819816), THTPA (16000236), TDO2
   (25702628), CBS (18776696), HACL1 (10468558), AKR1B10 (19464995); CA1's row has no PMID.
5. **The 31 sampled assay rows that rest on BRENDA's commentary alone** (18 in A, 13 in B). Their literature
   pages were not fetched (the literature-page job covered the non-assay rows and the rows overlapping a UniProt
   optimum), so most carry BRENDA's literature id and no PMID yet: A: UBE2R2, PTGIS (19187034), PAPSS2, DGAT2,
   APIP (24367089), ASRGL1 (19839645), FAH, GGT1, SULT1A2, HSD17B3, MOGAT3, UGT2B10, BCAT2, UBE2C, THOP1, NSDHL,
   CDC34, ALG2; B: CA1, CDO1 (25261132), TGM2, UGT1A1, TREX1, UCK1, CEL, BBOX1, DHFR, AWAT2, SDS (16580895), KAT2A,
   SULT1E1. Reading five of them in full text is the check of section 10.

**Not done in this pass, plainly:**

- No pH-activity **width** and no `pH_Range` page was read.
- `temperature_c`, `substrate`, `assay_buffer` are filled only from the quoted comment or commentary.
- The other-vertebrate rows were listed and not verified as orthologues; none is used.
- The reliability of the **non-human** labels the fit was trained on was not measured.
- SABIO-RK was not read (its robots file disallows every path for every reader; recorded, not routed around).
- BRENDA rows were read from public pages, not from a pinned release file (section 7).
- Human rows of BRENDA that name no accession (1,268 of the 2,511 human rows on the candidate pages) are not in the
  table: nothing ties them to one protein, and attaching them by EC number would be a value by analogy.

## 9. Sources, saved copies, refusals and the works read

All saved copies are under `data/raw/public_pages/curated_enzyme_ph_optima_2026-12-28_pages/` (76 MB, not in git),
each with its address, read time and SHA-256 in the sidecar or index beside it.

| Source | What was read | Saved copy, SHA-256 | Licence sentence met (recorded, not verified here; verification is the session's Opus step) |
|---|---|---|---|
| Human-GEM v2.1.1 `model/genes.tsv` | the universe: 2,863 distinct accessions | `data/raw/Human-GEM/model/genes.tsv`, `3d56ce63...ccf0e4`, equal to the repository's pin | not read here; `docs/data_sources.md` holds the row |
| UniProtKB, release 2026_04, REST stream | every pH-dependence comment, all organisms; the reviewed human proteome's fields | `c0eb45aac008f2ff.txt` (`c0eb45aa...3d5d4b`), `f2e33535db14639c.txt` (`f2e33535...a1c5dc`) | not read here; row in `docs/data_sources.md` |
| EpHod `pHopt_data.csv`, Zenodo record 14252615 | 512 universe proteins | `6c2ce7f68e28e413.txt`, SHA-256 `6c2ce7f6...75a3e9`, identical to the 27 December copy | the record page (`a5403cfc408d2065.html`): "Rights License Creative Commons Attribution 4.0 International" |
| BRENDA release 2026.1, public pages | 640 pH Optimum table pages by this section (`brenda/`), 264 literature pages (`brenda_lit/`) | one file per page, indexed in the work directory's `brenda_index.jsonl` and `brenda_lit_index.jsonl` | every page's footer: "Use of this online version of BRENDA is free under the CC BY 4.0 license. See terms of use for full details. Release 2026.1 (March 2026)" |
| Open Enzyme Database 1.0.0 | assay pH of kinetic constants, 349 universe proteins | `5cfc32cbffceb25b.txt` and `68cd4ef0c0ba4735.txt`, identical to the 27 December copies | the open question of the 27 December record (the API description names CC BY 4.0, the paper CC BY-NC, and SABIO-RK, one of its sources, is non-commercial) stands; hence the separate column |
| Europe PMC REST | records and abstracts for 58 works, full text XML for the open-access ones (`epmc/`) | one file per request | each work's licence as Europe PMC records it is in the works table |
| Crossref REST | licence entries for the works read through the Consensus tool (`crossref/`) | one file per DOI | below |

**Refusals, respected:** `zenodo.org/api/records/14252615` (robots; the record's HTML page was read instead);
`sabiork.h-its.org` (robots: "User-Agent: *" then "Disallow: /"; its robots file also carries a line of ASCII art,
"Read my shiny robot txt!", which asks nothing); `www.jbc.org` full-text pages (robots). **BRENDA admitted the
pages**: its robots file reads "User-agent: *", "Crawl-delay: 2", "Disallow: /taxonomy2"; requests were spaced 3 to
6 seconds and none was refused. The release download behind the licence checkbox was not approached.

**Transient failures, retried and not counted as refusals:** Europe PMC's `fullTextXML` answered 500 on every try
for PMC2519682, PMC2849756, PMC3085321 and PMC4589871 (author manuscripts, which that service does not serve);
`api.crossref.org` answered 429 many times and was retried at 45-second spacing.

**No page carried text addressed to an AI assistant or a phrase meant to steer a reader** (pattern scan of every
saved BRENDA page, and the pages read by eye).

**Crossref licence entries recorded** (each a version-of-record entry naming
`http://creativecommons.org/licenses/by/4.0/`, start dates between 27 September and 1 November 2020, saved under
`crossref/`): 10.1016/s0021-9258(18)82187-1, 10.1074/jbc.m110703200, 10.1074/jbc.275.8.5785,
10.1074/jbc.273.8.4478, 10.1074/jbc.m102818200, 10.1074/jbc.m706230200, 10.1074/jbc.273.7.4096,
10.1074/jbc.m305437200, 10.1074/jbc.274.12.8175, 10.1074/jbc.273.48.32000. **Still unanswered when this section
was written** (429): 10.1074/jbc.m203883200 (SLC22A16), 10.1074/jbc.m604317200 (POLN), 10.1074/jbc.m109.050062
(SRR); section 11 says whether they arrived. **A flag for the session:** for several of these the Consensus tool
was used after `www.jbc.org` refused and after Europe PMC's record showed "cc by", but before the Crossref entry
was in hand. Every entry that has since arrived confirms CC BY 4.0; the three above are owed, and until they
arrive the passages read for SLC22A16, POLN and SRR rest on Europe PMC's licence field.

**Two limits on how texts were held.** The Consensus tool returns passages, not the version of record, and a
"no optimum passage found" from it (AGPAT1, SRR, DUT) is weak evidence. The PubMed connector's full-text tool was
used for NTAN1 (according to PubMed; https://doi.org/10.1021/bi101832w) and returned nothing for HACL1
(https://doi.org/10.1073/pnas.96.18.10039); its text is not saved byte for byte.

**Works read** (PMID, DOI, what was held: FT full text, AB abstract, CP Consensus passages, PM PubMed tool; the
saved Europe PMC record; the licence as Europe PMC records it). No entry was added to `docs/references.bib`; the
session builds them on Opus.

| PMID | Work | DOI | Held | Saved record (Europe PMC), SHA-256 prefix | Licence as Europe PMC records it |
|---|---|---|---|---|---|
| 1463457 | Robertson DA, Freeman C, Morris CP, Hopwood JJ. A cDNA clone for human glucosamine-6-sulphatase reveals differences between arylsulphatases and non-arylsulpha Biochem J 1992;288 ( Pt 2):539-544 | 10.1042/bj2880539 | AB | `epmc/b2313e60d1c4d069.txt` b2313e60d1c4 | none recorded |
| 8216273 | Ashida A, Hatakeyama K, Kagamiyama H. cDNA cloning, expression in Escherichia coli and purification of human 6-pyruvoyl-tetrahydropterin synthase. Biochem Biophys Res Commun 1993;195:1386-1393 | 10.1006/bbrc.1993.2197 | AB | `epmc/17e3c31260aac484.txt` 17e3c31260aa | none recorded |
| 8387514 | Nosal JM, Switzer RL, Becker MA. Overexpression, purification, and characterization of recombinant human 5-phosphoribosyl-1-pyrophosphate synth J Biol Chem 1993;268:10168-10175 | 10.1016/s0021-9258(18)82187-1 | CP | `epmc/761b928bd329bb28.txt` 761b928bd329 | cc by |
| 9435216 | Sato T, Furukawa K, Bakker H, Van den Eijnden DH, Van Die I. Molecular cloning of a human cDNA encoding beta-1,4-galactosyltransferase with 37% identity to mammalian UDP-G Proc Natl Acad Sci U S A 1998;95:472-477 | 10.1073/pnas.95.2.472 | AB | `epmc/45097a9a9f334895.txt` 45097a9a9f33 | none recorded |
| 9461603 | Aguado B, Campbell RD. Characterization of a human lysophosphatidic acid acyltransferase that is encoded by a gene located in the cla J Biol Chem 1998;273:4096-4105 | 10.1074/jbc.273.7.4096 | CP (passage search, no pH passage returned) | `epmc/b02d18723b9d547a.txt` b02d18723b9d | cc by |
| 9468501 | Ménard R, Carmona E, Takebe S, Dufour E, Plouffe C, Mason P, Mort JS. Autocatalytic processing of recombinant human procathepsin L. Contribution of both intermolecular and unimolec J Biol Chem 1998;273:4478-4484 | 10.1074/jbc.273.8.4478 | AB | `epmc/3f0041c9704cee94.txt` 3f0041c9704c | cc by |
| 9822672 | Wang B, Shi GP, Yao PM, Li Z, Chapman HA, Brömme D. Human cathepsin F. Molecular cloning, functional expression, tissue localization, and enzymatic characterizati J Biol Chem 1998;273:32000-32008 | 10.1074/jbc.273.48.32000 | AB | `epmc/1fcecde3988d655c.txt` 1fcecde3988d | cc by |
| 10075721 | Yuan G, Bin JC, McKay DJ, Snyder FF. Cloning and characterization of human guanine deaminase. Purification and partial amino acid sequence of the m J Biol Chem 1999;274:8175-8180 | 10.1074/jbc.274.12.8175 | CP | `epmc/fc49e864111f99cc.txt` fc49e864111f | cc by |
| 10468558 | Foulon V, Antonenkov VD, Croes K, Waelkens E, Mannaerts GP, Van Veldho Purification, molecular cloning, and expression of 2-hydroxyphytanoyl-CoA lyase, a peroxisomal thiamine pyroph Proc Natl Acad Sci U S A 1999;96:10039-10044 | 10.1073/pnas.96.18.10039 | AB | `epmc/cf96edc2bd5eb4f7.txt` cf96edc2bd5e | none recorded |
| 10681567 | Suzuki N, Ishizaki J, Yokota Y, Higashino K, Ono T, Ikeda M, Fujii N,  Structures, enzymatic properties, and expression of novel human and mouse secretory phospholipase A(2)s. J Biol Chem 2000;275:5785-5793 | 10.1074/jbc.275.8.5785 | CP | `epmc/16878542e6354b75.txt` 16878542e635 | cc by |
| 10716919 | Felbor U, Dreier L, Bryant RA, Ploegh HL, Olsen BR, Mothes W. Secreted cathepsin L generates endostatin from collagen XVIII. EMBO J 2000;19:1187-1194 | 10.1093/emboj/19.6.1187 | AB | `epmc/3feef0ab0d3a7238.txt` 3feef0ab0d3a | none recorded |
| 11112443 | Valentin E, Singer AG, Ghomashchi F, Lazdunski M, Gelb MH, Lambeau G. Cloning and recombinant expression of human group IIF-secreted phospholipase A(2). Biochem Biophys Res Commun 2000;279:223-228 | 10.1006/bbrc.2000.3908 | AB | `epmc/738ce23e96ca4fd8.txt` 738ce23e96ca | none recorded |
| 11356846 | Mao C, Xu R, Szulc ZM, Bielawska A, Galadari SH, Obeid LM. Cloning and characterization of a novel human alkaline ceramidase. A mammalian enzyme that hydrolyzes phytocer J Biol Chem 2001;276:26577-26588 | 10.1074/jbc.m102818200 | AB | `epmc/e4b5219fa4b78e70.txt` e4b5219fa4b7 | cc by |
| 11594753 | Lerner F, Niere M, Ludwig A, Ziegler M. Structural and functional characterization of human NAD kinase. Biochem Biophys Res Commun 2001;288:69-74 | 10.1006/bbrc.2001.5735 | AB | `epmc/19a06e31c9b60a26.txt` 19a06e31c9b6 | none recorded |
| 11882650 | Nakagawa J, Ishikura S, Asami J, Isaji T, Usami N, Hara A, Sakurai T,  Molecular characterization of mammalian dicarbonyl/L-xylulose reductase and its localization in kidney. J Biol Chem 2002;277:17883-17891 | 10.1074/jbc.m110703200 | CP | `epmc/2f0fd7ef6ba3098e.txt` 2f0fd7ef6ba3 | cc by |
| 12072962 | Elmore BO, Bollinger JA, Dooley DM. Human kidney diamine oxidase: heterologous expression, purification, and characterization. J Biol Inorg Chem 2002;7:565-579 | 10.1007/s00775-001-0331-1 | AB | `epmc/ace5157bb2bab5f8.txt` ace5157bb2ba | none recorded |
| 12089149 | Enomoto A, Wempe MF, Tsuchida H, Shin HJ, Cha SH, Anzai N, Goto A, Sak Molecular identification of a novel carnitine transporter specific to human testis. Insights into the mechanis J Biol Chem 2002;277:36262-36271 | 10.1074/jbc.m203883200 | CP | `epmc/8d5d332116849263.txt` 8d5d33211684 | cc by |
| 12885774 | Duan RD, Bergman T, Xu N, Wu J, Cheng Y, Duan J, Nelander S, Palmberg  Identification of human intestinal alkaline sphingomyelinase as a novel ecto-enzyme related to the nucleotide  J Biol Chem 2003;278:38528-38536 | 10.1074/jbc.m305437200 | CP (passage search, no pH passage returned) | `epmc/377cb4ad22a0efc1.txt` 377cb4ad22a0 | cc by |
| 15024000 | Ju S, Shaltiel G, Shamir A, Agam G, Greenberg ML. Human 1-D-myo-inositol-3-phosphate synthase is functional in yeast. J Biol Chem 2004;279:21759-21765 | 10.1074/jbc.m312078200 | AB | `epmc/27fbb4f6dc49ac97.txt` 27fbb4f6dc49 | cc by |
| 15099520 | Goulet B, Baruch A, Moon NS, Poirier M, Sansregret LL, Erickson A, Bog A cathepsin L isoform that is devoid of a signal peptide localizes to the nucleus in S phase and processes the Mol Cell 2004;14:207-219 | 10.1016/s1097-2765(04)00209-6 | AB | `epmc/149e1e2017f8e7a4.txt` 149e1e2017f8 | none recorded |
| 15905141 | Chikh K, Flourie F, Arab K, Steghens JP. Kinetic measurement by LC/MS of gamma-glutamylcysteine ligase activity. J Chromatogr B Analyt Technol Biomed Life Sci 2005;827:32-38 | 10.1016/j.jchromb.2004.04.040 | AB | `epmc/c0c5d9fe2679912e.txt` c0c5d9fe2679 | none recorded |
| 16000236 | Szyniarowski P, Lakaye B, Czerniecki J, Makarchikov AF, Wins P, Margin Pig tissues express a catalytically inefficient 25-kDa thiamine triphosphatase: insight in the catalytic mecha Biochim Biophys Acta 2005;1725:93-102 | 10.1016/j.bbagen.2005.05.026 | AB | `epmc/c6e9d81252edc509.txt` c6e9d81252ed | none recorded |
| 16330770 | Otsuka M, Matsumoto T, Morimoto R, Arioka S, Omote H, Moriyama Y. A human transporter protein that mediates the final excretion step for toxic organic cations. Proc Natl Acad Sci U S A 2005;102:17923-17928 | 10.1073/pnas.0506483102 | AB | `epmc/5c7a9683d4d3c7c0.txt` 5c7a9683d4d3 | none recorded |
| 16580895 | Ogawa H, Gomi T, Nishizawa M, Hayakawa Y, Endo S, Hayashi K, Ochiai H, Enzymatic and biochemical properties of a novel human serine dehydratase isoform. Biochim Biophys Acta 2006;1764:961-971 | 10.1016/j.bbapap.2006.02.010 | AB | `epmc/0f4127bdbc9384f1.txt` 0f4127bdbc93 | none recorded |
| 16787914 | Takata K, Shimizu T, Iwai S, Wood RD. Human DNA polymerase N (POLN) is a low fidelity enzyme capable of error-free bypass of 5S-thymine glycol. J Biol Chem 2006;281:23445-23455 | 10.1074/jbc.m604317200 | CP | `epmc/bc9fe3bf357e9140.txt` bc9fe3bf357e | cc by |
| 17067289 | Lukacik P, Keller B, Bunkoczi G, Kavanagh KL, Lee WH, Adamski J, Opper Structural and biochemical characterization of human orphan DHRS10 reveals a novel cytosolic enzyme with stero Biochem J 2007;402:419-427 | 10.1042/bj20061319 | AB | `epmc/0703bab3ee34010d.txt` 0703bab3ee34 | none recorded |
| 17129779 | Qiu A, Jansen M, Sakaris A, Min SH, Chattopadhyay S, Tsai E, Sandoval  Identification of an intestinal folate transporter and the molecular basis for hereditary folate malabsorption Cell 2006;127:917-928 | 10.1016/j.cell.2006.09.041 | AB | `epmc/1f493fde9cadfacf.txt` 1f493fde9cad | none recorded |
| 17475902 | Nakai Y, Inoue K, Abe N, Hatakeyama M, Ohta KY, Otagiri M, Hayashi Y,  Functional characterization of human proton-coupled folate transporter/heme carrier protein 1 heterologously e J Pharmacol Exp Ther 2007;322:469-476 | 10.1124/jpet.107.122606 | AB | `epmc/5a6e02236bae2f25.txt` 5a6e02236bae | none recorded |
| 17509534 | Tanihara Y, Masuda S, Sato T, Katsura T, Ogawa O, Inui K. Substrate specificity of MATE1 and MATE2-K, human multidrug and toxin extrusions/H(+)-organic cation antiporte Biochem Pharmacol 2007;74:359-371 | 10.1016/j.bcp.2007.04.010 | AB | `epmc/8ada99aeeb906b07.txt` 8ada99aeeb90 | none recorded |
| 17692550 | Pié J, López-Viñas E, Puisac B, Menao S, Pié A, Casale C, Ramos FJ, He Molecular genetics of HMG-CoA lyase deficiency. Mol Genet Metab 2007;92:198-209 | 10.1016/j.ymgme.2007.06.020 | AB | `epmc/560aacb1a73158b2.txt` 560aacb1a731 | none recorded |
| 17848562 | Tóth J, Varga B, Kovács M, Málnási-Csizmadia A, Vértessy BG. Kinetic mechanism of human dUTPase, an essential nucleotide pyrophosphatase enzyme. J Biol Chem 2007;282:33572-33582 | 10.1074/jbc.m706230200 | CP (passage search, no pH passage returned) | `epmc/9524daf66983240d.txt` 9524daf66983 | cc by |
| 18274832 | Austin CJ, Astelbauer F, Kosim-Satyaputra P, Ball HJ, Willows RD, Jami Mouse and human indoleamine 2,3-dioxygenase display some distinct biochemical and structural properties. Amino Acids 2009;36:99-106 | 10.1007/s00726-008-0037-6 | AB | `epmc/149e07184a25b499.txt` 149e07184a25 | none recorded |
| 18562523 | Bosch BJ, Bartelink W, Rottier PJ. Cathepsin L functionally cleaves the severe acute respiratory syndrome coronavirus class I fusion protein upst J Virol 2008;82:8887-8890 | 10.1128/jvi.00415-08 | AB | `epmc/9d0cd8b901192210.txt` 9d0cd8b90119 | none recorded |
| 18776696 | Ozaki S, Inada A, Sada K. Modulation of cystathionine beta-synthase activity by the Arg-51 and Arg-224 mutations. Biosci Biotechnol Biochem 2008;72:2318-2323 | 10.1271/bbb.80231 | AB | `epmc/60a65b845e4fca7e.txt` 60a65b845e4f | none recorded |
| 19129463 | Leuthold S, Hagenbuch B, Mohebbi N, Wagner CA, Meier PJ, Stieger B. Mechanisms of pH-gradient driven transport mediated by organic anion polypeptide transporters. Am J Physiol Cell Physiol 2009;296:C570-82 | 10.1152/ajpcell.00436.2008 | AB | `epmc/732a8aa77d24ab69.txt` 732a8aa77d24 | none recorded |
| 19187034 | Yeh HC, Gerfen GJ, Wang JS, Tsai AL, Wang LH. Characterization of the peroxidase mechanism upon reaction of prostacyclin synthase with peracetic acid. Ident Biochemistry 2009;48:917-928 | 10.1021/bi801382v | AB | `epmc/d92609709411ac67.txt` d92609709411 | none recorded |
| 19464995 | Endo S, Matsunaga T, Mamiya H, Ohta C, Soda M, Kitade Y, Tajima K, Zha Kinetic studies of AKR1B10, human aldose reductase-like protein: endogenous substrates and inhibition by stero Arch Biochem Biophys 2009;487:1-9 | 10.1016/j.abb.2009.05.009 | AB | `epmc/c30ea78e1d49c2b2.txt` c30ea78e1d49 | none recorded |
| 19839645 | Cantor JR, Stone EM, Chantranupong L, Georgiou G. The human asparaginase-like protein 1 hASRGL1 is an Ntn hydrolase with beta-aspartyl peptidase activity. Biochemistry 2009;48:11026-11031 | 10.1021/bi901397h | AB | `epmc/bc578aec99d425cc.txt` bc578aec99d4 | none recorded |
| 20106978 | Smith MA, Mack V, Ebneth A, Moraes I, Felicetti B, Wood M, Schonfeld D The structure of mammalian serine racemase: evidence for conformational changes upon inhibitor binding. J Biol Chem 2010;285:12873-12881 | 10.1074/jbc.m109.050062 | CP (passage search, no pH passage returned) | `epmc/e4e2f7fe9193e101.txt` e4e2f7fe9193 | cc by |
| 20694739 | Wierenga RK, Kapetaniou EG, Venkatesan R. Triosephosphate isomerase: a highly evolved biocatalyst. Cell Mol Life Sci 2010;67:3961-3982 | 10.1007/s00018-010-0473-9 | AB | `epmc/d71dca05e3eb84b8.txt` d71dca05e3eb | none recorded |
| 21128598 | Winter TN, Elmquist WF, Fairbanks CA. OCT2 and MATE1 provide bidirectional agmatine transport. Mol Pharm 2011;8:133-142 | 10.1021/mp100180a | AB | `epmc/415716ada583aa6a.txt` 415716ada583 | none recorded |
| 21375249 | Cantor JR, Stone EM, Georgiou G. Expression and biochemical characterization of the human enzyme N-terminal asparagine amidohydrolase. Biochemistry 2011;50:3025-3033 | 10.1021/bi101832w | PM (PubMed full-text tool) | `epmc/0e4eea77c73ee058.txt` 0e4eea77c73e | none recorded |
| 21450520 | Isoyama-Tanaka J, Dohi K, Misaki R, Fujiyama K. Improved expression and characterization of recombinant human Golgi α1,2-mannosidase I isoforms (IA2 and IC) b J Biosci Bioeng 2011;112:14-19 | 10.1016/j.jbiosc.2011.02.013 | AB | `epmc/e7f8619367d69dc1.txt` e7f8619367d6 | none recorded |
| 24367089 | Kang W, Hong SH, Lee HM, Kim NY, Lim YC, Le le TM, Lim B, Kim HC, Kim  Structural and biochemical basis for the inhibition of cell death by APIP, a methionine salvage enzyme. Proc Natl Acad Sci U S A 2014;111:E54-61 | 10.1073/pnas.1308768111 | AB | `epmc/9c9ff57744840739.txt` 9c9ff5774484 | none recorded |
| 24875753 | Pantouris G, Serys M, Yuasa HJ, Ball HJ, Mowat CG. Human indoleamine 2,3-dioxygenase-2 has substrate specificity and inhibition characteristics distinct from tho Amino Acids 2014;46:2155-2163 | 10.1007/s00726-014-1766-3 | AB | `epmc/1ff3b70bc56f6405.txt` 1ff3b70bc56f | none recorded |
| 25261132 | Arjune S, Schwarz G, Belaidi AA. Involvement of the Cys-Tyr cofactor on iron binding in the active site of human cysteine dioxygenase. Amino Acids 2015;47:55-63 | 10.1007/s00726-014-1843-7 | AB | `epmc/10a786d6c8762496.txt` 10a786d6c876 | none recorded |
| 25702628 | Yuasa HJ, Ball HJ. Efficient tryptophan-catabolizing activity is consistently conserved through evolution of TDO enzymes, but not J Exp Zool B Mol Dev Evol 2015;324:128-140 | 10.1002/jez.b.22608 | AB | `epmc/50afe2f4b709bb56.txt` 50afe2f4b709 | none recorded |
| 26912083 | Shrestha P, Yun JH, Kim WT, Kim TY, Lee W. Cloning, Purification, and Characterization of Recombinant Human Extracellular Superoxide Dismutase in SF9 Ins Mol Cells 2016;39:242-249 | 10.14348/molcells.2016.2271 | FT, PMC4794606 `epmc/ddf34a1742b4e759.txt` | `epmc/b57d264c790eeb36.txt` b57d264c790e | cc by-nc-sa |
| 28272331 | Ginguay A, Cynober L, Curis E, Nicolis I. Ornithine Aminotransferase, an Important Glutamate-Metabolizing Enzyme at the Crossroads of Multiple Metabolic Biology (Basel) 2017;6:E18 | 10.3390/biology6010018 | FT, PMC5372011 `epmc/4b5a00f2ec8d31db.txt` | `epmc/a735afa57b66ab39.txt` a735afa57b66 | cc by |
| 28819816 | Park MH, Mandal A, Mandal S, Wolff EC. A new non-radioactive deoxyhypusine synthase assay adaptable to high throughput screening. Amino Acids 2017;49:1793-1804 | 10.1007/s00726-017-2477-3 | AB | `epmc/2134f84cbee36a5f.txt` 2134f84cbee3 | none recorded |
| 29290764 | Tsirulnikov K, Duarte S, Ray A, Datta N, Zarrinpar A, Hwang L, Faull K Aminoacylase 3 Is a New Potential Marker and Therapeutic Target in Hepatocellular Carcinoma. J Cancer 2018;9:1-12 | 10.7150/jca.21747 | FT, PMC5743706 `epmc/87a493d9d0c2852f.txt` | `epmc/c36f2bc221764a7a.txt` c36f2bc22176 | cc by-nc |
| 30149595 | Johannsson S, Neumann P, Ficner R. Crystal Structure of the Human tRNA Guanine Transglycosylase Catalytic Subunit QTRT1. Biomolecules 2018;8:E81 | 10.3390/biom8030081 | FT, PMC6165067 `epmc/4fd60f7edc671266.txt` | `epmc/61d95ddb63057f9d.txt` 61d95ddb6305 | cc by |
| 33045291 | Wilk P, Wątor E, Weiss MS. Prolidase - A protein with many faces. Biochimie 2021;183:3-12 | 10.1016/j.biochi.2020.09.017 | AB | `epmc/7a7ddb4e97771b36.txt` 7a7ddb4e9777 | none recorded |
| 33789160 | Taylor A, Grapentine S, Ichhpuniani J, Bakovic M. Choline transporter-like proteins 1 and 2 are newly identified plasma membrane and mitochondrial ethanolamine  J Biol Chem 2021;296:100604 | 10.1016/j.jbc.2021.100604 | FT, PMC8081925 `epmc/2367a22912718f58.txt` | `epmc/242aa368b2bbf317.txt` 242aa368b2bb | cc by |
| 34352706 | Taniguchi-Takizawa T, Kato N, Shimizu M, Kume T, Yamazaki H. Different substrate elimination rates of model drugs pH-dependently mediated by flavin-containing monooxygenas Drug Metab Pharmacokinet 2021;40:100412 | 10.1016/j.dmpk.2021.100412 | AB | `epmc/90b21372ed1aba94.txt` 90b21372ed1a | none recorded |
| 36200043 | Wang CD, Xu S, Chen S, Chen ZH, Dean N, Wang N, Gao XD. An <i>in vitro</i> assay for enzymatic studies on human ALG13/14 heterodimeric UDP-<i>N</i>-acetylglucosamine  Front Cell Dev Biol 2022;10:1008078 | 10.3389/fcell.2022.1008078 | FT, PMC9527342 `epmc/38158f299226437b.txt` | `epmc/66421c1cbae621b7.txt` 66421c1cbae6 | cc by |
| 38944119 | Witecka A, Kazak V, Kwiatkowski S, Kiersztan A, Jagielski AK, Kozminsk Hydroxysteroid 17-β dehydrogenase 14 (HSD17B14) is an L-fucose dehydrogenase, the initial enzyme of the L-fuco J Biol Chem 2024;300:107501 | 10.1016/j.jbc.2024.107501 | FT, PMC11293516 `epmc/5166569b1cd4c393.txt` | `epmc/061c0f6ca20095c6.txt` 061c0f6ca200 | cc by |
| 40367900 | Matake I, Yasujima T, Matsuo H, Toyoda Y, Kawamura Y, Takada T, Inoue  Functional characteristics of equilibrative nucleoside transporter 2 (ENT2/SLC29A2) for the transport of urate Drug Metab Pharmacokinet 2025;62:101048 | 10.1016/j.dmpk.2024.101048 | AB | `epmc/69b553d5595fafbe.txt` 69b553d5595f | none recorded |

## 10. The weakest point, and the check that would overturn it

**The weakest point is that the screen's verdict on the EpHod-only values rests on BRENDA's own "assay at"
commentary, which I checked against a primary text for very few rows.** Of the 36 sampled rows called assay pH in
strata A and B, 31 rest on the commentary alone, two were confirmed in full text (ACY3, SOD3) and three by a
passage search that found no optimum (AGPAT1, SRR, DUT). If BRENDA's curators sometimes write "assay at" for a
value the paper also reports as the optimum, the 0 of 20 and 2 of 20 are too low. Against that: where a paper was
readable the flag held; the flag is the curators' explicit statement, not an inference; and the pile-up at exactly
7.4 and 7.5 is what assay buffers predict and not what optima predict (12% of UniProt's values at 0.1 resolution
against 43%).

**The check that would overturn it:** read the primary full text of the 31 commentary-only rows of section 8, item
5 (or a fresh seeded draw of 20 assay-flagged rows). If more than about a quarter turn out to state an optimum at
the flagged value, the EpHod-only set is not "mostly not values" and items 1 and 2 of section 6 weaken.

Second, smaller: stratum D is mostly unresolved (13 of 20), so the reliability of BRENDA's non-assay rows is known
only to a factor of three; and stratum C's 12 confirmations include five by abstract and two by a BRENDA row from a
different paper, which is agreement between sources and not a reading of the measurement.

## 11. Addendum, 16:56 UTC: every EC number of the universe read, and the table as it stands

Sections 1 to 5 were written on the 524 EC pages of the candidates. The pH Optimum table pages of the remaining 692
EC numbers of the universe were then read (finished 16:51 UTC; **1,216 pages, every one answered 200, none
refused**; 1,112 hold rows), 43 more literature pages were read for the new non-assay rows (307 in all), and the
parse, the census and the table were rerun. Measured here, on BRENDA release 2026.1's public pages and Human-GEM
v2.1.1, not on a built graph.

**What changed, and what did not:**

- BRENDA rows read: 23,793, of which 3,663 human (54% with an assay commentary) and **1,465 human rows naming a
  universe accession: 1,137 assay rows (78%), 325 non-assay**, for 655 proteins; 185 proteins have a non-assay
  row. Three joined rows are not of Homo sapiens and are marked.
- **The screen's result on the exact 7.4 and 7.5 values is unchanged: 143 of 152 assay-only, 2 mixed, 6 non-assay
  only, 1 with no accession row.** The other 287 EpHod-only values moved a little because some proteins' second EC
  pages were now read: 213 assay-only, 28 mixed, 42 non-assay only, 4 with no row (section 3 has 208, 28, 41, 10).
  Over all 439: 356 assay-only (81%).
- **49 new candidates** that neither UniProt nor EpHod had: proteins with a BRENDA non-assay row for the human
  protein. They are in the table as `single_source` (or `unverified` where the row lists several accessions) and
  are of the kind stratum D found weakest.
- Exact-value rows, non-assay against assay: 7.0, 23 against 70; 7.2, 0 against 43; 7.4, 13 against 360; 7.5, 25
  against 242; 8.0, 27 against 114.

**The table now:** 2,492 rows, 911 proteins (816 with a row about the human protein, 95 with only an
other-vertebrate row); SHA-256 `c97e4471517b8a974f6bffacf1cf6fd0a5f727d5e620dcaa561303a456cf52c8`.

| Route | Rows | `optimum` | `assay_ph` | `unclear` | curated | single_source | assay_ph_suspect | contradicted | unverified |
|---|---|---|---|---|---|---|---|---|---|
| `uniprot_comment` | 265 | 251 | 1 | 13 | 34 | 225 | 1 | 5 | 0 |
| `brenda_2026.1_ph_optimum_page` | 1,462 | 318 | 1,137 | 7 | 32 | 1,270 | 53 | 5 | 102 |
| `ephod_table_from_brenda_2022` | 512 | 64 | 396 | 52 | 0 | 39 | 17 | 443 | 13 |
| `uniprot_comment_other_vertebrate_same_gene_symbol` | 253 | 242 | 0 | 11 | 0 | 0 | 0 | 0 | 253 |

Proteins with a usable claim (human row, `value_kind == optimum`, verdict `curated` or `single_source`, EpHod
excluded): **326**: 207 from UniProt alone, 40 from both, 79 from a BRENDA non-assay row alone (77 with no UniProt
comment; 47 of their 101 rows uncommented). 38 proteins have a `curated` optimum row. The uniform subset of section
6 is unchanged: 207 proteins, 209 rows. These figures replace section 5's where they differ; section 6's "52
BRENDA-only proteins" is now 77.

**Crossref:** the entries for 10.1074/jbc.m203883200 and 10.1074/jbc.m604317200 arrived (version of record, CC BY
4.0, from 15 October and 30 September 2020). **10.1074/jbc.m109.050062 (SRR) was still answering 429 at 16:57 and
is owed**; the passages read for SRR rest on Europe PMC's licence field until it is fetched.

**The check of section 10, tried on what was reachable:** the five commentary-only sampled rows that carry a PMID
(PTGIS 19187034, APIP 24367089, ASRGL1 19839645, CDO1 25261132, SDS 16580895) have no open full text at Europe PMC
and no pH sentence in the abstract, so none could be read; the check is still to do and needs the papers.

Saved pages at the end: 1,216 table pages and 307 literature pages of BRENDA (108 MB in all, outside git).


## 12. Checked on Opus, 28 December 2026 (this session, after the hand-back)

A hand-back is a report and not a verified fact, so the counts a ruling would rest on were recomputed here from the
pass's own files and the two provenance claims were checked directly. Runs: `run_g48w8d9aem0mfn2h6r3qbk6yvx`,
`run_rjw1h73whyt6wq01cmvk9fx76s`, `run_c0b8negwvc1qvqxdcmsqg7brwe`, `run_ge1h9m39wyxq08s9r9rfpb6m24`,
`run_73apk1qywwam3qks088xgjheb4`, `run_8cqkj2ra5fvv4rs7y6hq97hb8p`.

**The table's counts reproduce exactly.** From `configs/curated_enzyme_ph_optima_draft.csv` as committed: 2,492 rows
over 911 accessions; the four route counts (1,462 BRENDA page, 512 EpHod, 265 UniProt comment, 253 other vertebrate),
the kind crosstab of section 5, the five verdict counts (66, 1,534, 71, 453, 368) and, under the filter the record
states, **326 proteins with a usable optimum claim** (250 rows from UniProt, 161 from BRENDA pages).

**The candidate set reproduces exactly.** From the work tables: 701 candidates, 262 UniProt comments, 512 EpHod, 73
both, 439 EpHod-only, and 152 of those at exactly 7.4 or 7.5.

**The assay screen reproduces under the pass's rule, and the rule itself was checked.** A BRENDA row counts as an
assay condition when its commentary contains "assay" anywhere (`census.py:14`, `build_table.py:12`). Under a narrower
"assay at" the screen gives 135 of the 152 assay-only instead of 143, and 333 of the 439 instead of 356. The 341 rows
that separate the two rules were read: their commentaries are "activity assay" (154), "assay conditions for several
enzyme forms with different substrates" (9), "kinetic assay", "enzyme assay", "assay pH", "aminoacylation assay" and
the like - assay annotations, not statements of an optimum - so the looser rule is the right one and the figures stand
as written. **The headline moves about five points with the choice of rule**, which is why the rule is named here:
81% and 94% are on the looser one.

**The robots question, read here rather than taken from the report.** `www.brenda-enzymes.org/robots.txt`, read 28
December 2026: four named groups (`feed`, `Bytespider`, `meta-externalagent`, `SemrushBot`) carry "Disallow: /", then
"User-agent: *" carries "Crawl-delay: 2" and "Disallow: /taxonomy2" and nothing else. No group names ClaudeBot,
anthropic-ai or Claude-Web, and `/all_enzymes.php` is not disallowed, so the 1,216 pages were admitted to this reader
under the standing rule and **no exception of `CLAUDE.md` was needed or taken**.

**Pacing, measured from the saved records rather than asserted.** 1,217 saved BRENDA records over 1,216 distinct
addresses (one fetched twice), every one HTTP 200; the gaps between requests have median 6.0 s and maximum 361 s, and
**6 pairs fall under the 2-second crawl delay** (0 or 1 s apart, all in one burst between 15:08 and 15:10 UTC). The
run as a whole kept three times the delay; those six are recorded rather than smoothed over.

**The two licence sentences, confirmed in the saved copies** (verifying a licence is an Opus step since 8 December
2026, so this is where it is done):

- BRENDA, in the footer of the saved page `brenda/000b945759ab4812.html`
  (`https://www.brenda-enzymes.org/all_enzymes.php?ecno=3.1.4.44&table=pH_Optimum`, read 15:45:49 UTC, sha256 first 16
  `000b945759ab4812`): "Use of this online version of BRENDA is free under the CC BY 4.0 license. See terms of use for
  full details. Release 2026.1 (March 2026)". This agrees with the row verified on 14 October 2026 in
  `docs/data_sources.md`, which quotes `brenda-enzymes.org/copy.php`, so the values this table carries from the pages
  are redistributed with attribution.
- EpHod's deposit, on the saved Zenodo record page (sha256 first 16 `a5403cfc408d2065`): "Creative Commons
  Attribution 4.0 International".
- OED's question is **not** settled here and is left to the owner's ruling: its API description says CC BY 4.0 and its
  paper's XML says CC BY-NC 4.0. Its values stay in the single column `oed_kinetic_assay_ph_wildtype` and nothing
  rests on them, so the column can be dropped whole if the NC term holds.

**What was not checked here.** The reliability sample's verdicts each rest on a paper's text, and judging whether a
quoted sentence supports its outcome is a Fable step; the ledger's 60 rows reproduce as counts (stratum A 0 of 20,
B 2 of 20, C 12 of 20 with 4 at the edge of a tested range), but no primary text was re-read. The pass's own weakest
point, section 10, is unaffected by anything above.

## 13. Dated addition, 28 December 2026: 13 rows this record's counts do not hold

The pass on the plateau question (`docs/records/2026-12/ph_plateau_question_2026-12-28.md`, section 5.7) found that
`parse_brenda.py` in this pass's work directory truncates BRENDA's preliminary "B" EC numbers, so the `pH_Optimum`
pages of 2.3.1.B43 (10 rows) and 2.3.1.B46 (3 rows) were never parsed. **So the 23,793 rows this record counts are 13
short**, and whether any of the 13 names a universe accession is unexamined. The parser is scratch under `data/raw/`
and not repository code. Nothing else in this record is affected: the screen's verdicts rest on rows that were read,
and 13 rows over two EC numbers cannot move a count of 356 in 439.

## 14. Dated addition, 29 December 2026: how each centre is derived, asked by the owner

The owner, 29 December 2026, on whether the bell's two constants come from a common separation around the sourced
optimum: "i lean towards A (common separation) but only if the derived optima are well derived". That turns on how
the centre itself is got, which this record's counts do not break down, so it is broken down here, on Opus, from this
table as committed (runs `run_5q568kwfaky0mvvrpz505v58y7`, `run_v6nj6dqdv0eztjhz3gdbwey2f8`).

**The 326 proteins with a usable optimum claim**, under section 11's filter (human row, `value_kind == optimum`,
verdict `curated` or `single_source`, EpHod excluded), carry 411 such rows. Where two routes answer, the UniProt
comment is the one a centre would come from, and on that basis:

| How the centre is derived | Proteins |
|---|---|
| A single pH stated as the optimum, no range | 215 |
| **The midpoint of a stated range**, which is not itself a measured maximum | 111 |
| of those, range 0.5 wide or less | 29 |
| of those, range wider than 2.0 | 23 (widest 4.2) |
| Route: UniProt pH-dependence comment | 247 |
| Route: BRENDA 2026.1 `pH_Optimum` page, non-assay row | 79 |
| Confirmed by a second source somewhere in its rows (`curated`) | 38 |

**What the primary papers said, for the 207 whose paper was read on 28 December** (`configs/
curated_enzyme_ph_optima_primary_checks_draft.csv`): 117 gave the human optimum, 82 were closed, 6 were silent on pH,
2 gave a different value, 1 gave another species' and 1 put the value at the edge of the tested range. **119 of the
326 have had no primary read at all** - the 79 BRENDA-only proteins and 40 others.

So, in the terms the owner's condition sets: of 326 centres, **117 are confirmed against the paper behind them, 111
are the midpoint of a range rather than a measured maximum, 119 rest on a database sentence no one has checked
against its source, and 2 are known to disagree with it.** The three groups overlap; the first and the last are from
the read ledger, the second from this table's own range columns.

**One defect found while counting.** ENPP6 (Q6UWR7) carries the UniProt sentence "Optimum pH is 8.5-7.5.", written
with its ends the wrong way round in UniProt itself, so the row's `range_low` is 8.5 and its `range_high` 7.5. The
midpoint, 8.0, is unaffected, which is why it passed unnoticed; an assignment taken from a range's edges would read
this row backwards. It is left as the source states it and flagged here; both draft tables were then checked for the same
shape, and it is the only row of either that runs backwards.

## 15. Dated addition, 29 December 2026: four rows corrected against their primary reads, and section 14's reading of ENPP6

Written by the session on Fable 5.2 (no fallback) after a review of the build of decision 9.200.

**What was wrong.** The bar of decision 9.200 (`graph/enzyme_ph_optima.py`) reads this table's verdicts. The primary
reads of 28 December (`configs/curated_enzyme_ph_optima_primary_checks_draft.csv`) were never carried back onto the
rows they judged, so four rows whose papers say something else still read `single_source`, and all four gave a centre
to the build of 29 December. Section 14 counted them ("2 gave a different value, 1 gave another species' and 1 put the
value at the edge of the tested range") and did not say that they would still pass.

**Section 14's paragraph on ENPP6 is wrong and is corrected here.** It read UniProt's "Optimum pH is 8.5-7.5." as a
range written with its ends the wrong way round and concluded "The midpoint, 8.0, is unaffected". The paper the
comment cites (PMID 15788404) says "Like other members of the NPP family, the optimal pH range was pH 8.5-9.5 (data not
shown).", as the read ledger records and as BRENDA's row from the same paper has it ("pH Optimum: 8.5 - 9.5"). So the
comment's lower figure is a slip for 9.5, the midpoint is 9.0 and not 8.0, and the centre built from that row was one
pH unit low.

| Protein | The row | What the primary read found | Change to the row | Centre before, after |
|---|---|---|---|---|
| ENPP6 (Q6UWR7) | UniProt comment, 8.5-7.5 | `different_value`: 8.5 to 9.5 | verdict `contradicted` | 8.0, then 9.0 from BRENDA's row of the same paper |
| GBA2 (Q9HCG7) | UniProt comment, 5.0 | `different_value`: "a pH optimum between 5.0 and 6.4" (abstract of PMID 9111029) | verdict `contradicted` | 5.0, then 5.8 from BRENDA's row of another paper (PMID 26603294) |
| FPGT (O14772) | UniProt comment, 6.8 to 7.8 | `optimum_other_species`: the enzyme purified from pig kidney | organism Sus scrofa, `organism_is_human` False | 7.3, then none |
| PPT1 (P50897) | UniProt comment, 7.4 | `edge_of_tested_range`: 7.4 against 4.0, two points, and "optimal activity at pH 4.0" for another substrate | verdict `contradicted` | 7.4, then none |

Each row's note now quotes its read and gives the date of the change; nothing else in the table moved. The weak
points the ledger states stand and are on the notes: the ENPP6 passage does not say whether the human or the mouse
recombinant protein was used, GBA2 and PPT1 were read from the abstract alone, and the FPGT passage does not itself
name the species. GBA2's new centre rests on one BRENDA row citing a review, which passes the bar as the owner set it
and lies inside the range of the paper UniProt cites. FPGT's row is now an other-species value, which is what the
first fallback of decision 9.135 takes once that tier is built.

**The counts after the correction**, on release v0.5 (run `run_rck7wq292v7j74tnpsm4y6zq7t`, 29 December 2026): 324
proteins with a usable optimum claim under section 11's filter (326 before), 284 of them passing the bar (286), all 284
in the graph; 2,053 reactions carry a pair, as before, since two peroxisomal reactions that PPT1 had kept from
agreeing now carry one and two reactions lose theirs; 1,920 with one sourced catalyst and 133 whose catalysts agree,
both as before; 423 whose catalysts disagree (425); 1,311 weighed. Six reaction nodes changed: MAR09805 (ENPP6) from
a centre of 8.0 to 9.0, MAR12050 (GBA2) from 5.0 to 5.8, MAR04401 (FPGT) and MAR09499 (whose rule names PPT1 and one
other gene) from a pair to none, and MAR00709 and MAR03015 (whose rule names PPT1 among nine genes) from none to a
centre of 7.0.

**The six `unresolved_silent` reads are left as they are.** There the paper read did not hold the value, which is not
the same as holding another: GLB1 (the 4.5 to 5.5 is from a stability experiment in the paper read, and the activity
optimum is attributed to an earlier report), ALDH9A1 (9.4 with propionaldehyde not found; a later paper calls 7.5 the
known optimum), HYAL1 (3.8 against a listed paper's 4.2), CA2, BDH2 and NMNAT2 (ranges too wide to pass the bar in any
case). GLB1, ALDH9A1 and HYAL1 still carry a centre.

**One thing found while measuring, not changed.** A protein's centre is the first qualifying row of its best route,
and rows of one route are not compared with each other. On the corrected table 20 of the 284 have more than one
qualifying row in the route taken (17 from BRENDA, 3 from UniProt); 18 differ by more than 0.1 pH units, 13 by more
than 0.5 and 9 by more than 1.0: MDH1 and MDH2 (2.5 apart, centre taken 6.5), PON1 (2.5, 8.0), MPST (2.3, 8.2), SRD5A2
(2.0, 5.25), TPP1 (2.0, 3.0), BLVRA (2.0, 6.7), ACSL5 (1.5, 8.0) and CTSD (1.5, 3.5) (run
`run_qpw48tk3zdyr60hr2y2bs2797r`). Why the rows of one protein differ was not read.
Whether such a protein carries a pair is put to the owner as decision 9.205.

## 16. Dated addition, 29 December 2026: decision 9.205 ruled and built, and section 15's count of 18 corrected to 17

**The ruling.** On the card "Decide whether a protein whose own pH optimum rows disagree carries a pair" the owner
chose "No pair, then read the 18 on Fable". Built the same day: `proteins_whose_own_rows_disagree` in
`mechanistic_pathway_learning/graph/enzyme_ph_optima.py` compares the rows of the route a centre is taken from, at the
0.1 pH units catalysts of one reaction are compared at, and such a protein carries no centre until the read assigns
each row to the reaction it was measured on.

**The count is 17 of 19, not 18 of 20.** Section 15's measurement compared every row of the route taken, among them
rows whose own range is wider than the 1.0 bar and so cannot give a centre. That added one protein, SLC7A2: its rows
are a stated 7.5 and the range 7.0 to 8.5 (midpoint 7.75), both from PMID 9174363, and the range contains the stated
value. It does not disagree with itself and keeps its centre of 7.5. The same rows widened SRD5A2's spread, which is
1.65 between the rows that pass the bar and was given as 2.0. The other protein of the 20 with no disagreement is
NAA10, whose two rows both state 8.0; SIAE's two (8.45 and 8.5) are inside the tolerance.

**Measured on release v0.5 after the build** (`data/releases/v0.5/graph_full/nodes.parquet`, 29 December 2026, run
`run_bgbbam37yrmtg3fr4cgzgz4p9y`): 267 proteins carry a centre (284 pass the range bar); 1,768 reactions carry a pair
(1,635 with one sourced catalyst, 133 whose catalysts agree), 295 having lost one and 10 having gained one because
their remaining sourced catalysts no longer disagree; 413 have catalysts that disagree; 1,028 are weighed and 740
span compartments (690 of them cytosol and extracellular space).

**The 17, with what the table itself says of each row.** The commentary is BRENDA's or UniProt's own, as the table
holds it in `verbatim_sentence`; none of it has been checked against the paper yet, which is the read 9.205 owes.

| protein | rows that pass the bar (pH; the database's commentary; PMID) | what the commentary alone suggests |
|---|---|---|
| MDH1 | 6.5, "NAD+ reduction"; 9.0, "NADH oxidation"; both 25606689 | one row for each direction of the reaction |
| MDH2 | 6.5, "NAD+ reduction"; 9.0, "NADH oxidation"; both 25606688 | one row for each direction of the reaction |
| PON1 | 8.0, no commentary, 15098021; 10.5, "paraoxonase activity of recombinant PON1-hFc or PON1", 27838376; 10.5, 26932546 | different substrates, or an uncommented row that is not an optimum |
| MPST | 8.2, no commentary, 23698001; 10.5, no commentary, 25336638 | nothing: both rows are uncommented |
| TPP1 | 3.0, "endopeptidase", 29378960; 4.75, "hydrolysis of Ala-Ala-Phe-7-amido-4-methylcoumarin", 11054422; 5.0, "N-terminal tripeptidyl exopeptidase", 29378960 | two activities of one enzyme |
| BLVRA | 6.7, "with cofactor NADH"; 8.7, "with cofactor NADPH"; both 20934804 | one row for each cofactor |
| SRD5A2 | 5.25, "SRD5alpha2 has a sharp pH-optimum"; 6.9, "SRD5alpha3"; both 19686747 | the second row is another protein's, entered on this accession |
| CTSD | 3.5, "optimum of reaction with nucleic acid substrates", 37826948; 5.0, no commentary, 33713388 | different substrates |
| ACSL5 | 8.0, "Optimum pH is 7.5-8.5."; 9.5, "Optimum pH is 9.5."; both 17681178 (UniProt) | nothing: UniProt's sentences carry no qualifier in the table |
| ALDH2 | 8.5 and 9.5, no commentary, both 18621017 | nothing |
| FMO1 | 8.5, "FMO1 and FMO3", 18948378; 8.5, "most active at pH 8.5 with NADPH as cofactor", 32156684; 9.5, "FMO2.1", 18948378 | the third row is another protein's, entered on this accession |
| CP | 5.7, "pH-optimum in phosphate buffer"; 6.5, "pH-optimum in acetate buffer (0.2 M)"; both 5925868 | one row for each assay buffer |
| GMPR2 | 7.1 and 7.8, "enzyme shows 2 maxima", both 12009299 | one profile with two maxima |
| ACOX1 | 8.0, "Optimum pH is 7.5-8.5."; 8.5, "Optimum pH is 8.5."; both 17603022 (UniProt) | nothing: no qualifier in the table |
| CHSY3 | 5.8, "reaction with chondroitin sulfate C11 and UDP-glucuronic acid"; 6.2, "reaction with chondroitin sulfate C10 and UDP-GalNAc"; both 12907687 | one row for each of two transfer reactions |
| ARG1 | 9.25 (9.0 to 9.5), no commentary, 21945700; 9.5, 18957279 | two papers that agree to within the first one's range |
| LRAT | 9.0, "about", 15147196; 9.2, no commentary, 24613493 | two papers 0.2 apart |

The last column is a reading of the database's words and not a finding. Two things it shows that the read must settle
before any row is used: BRENDA enters rows for SRD5A3 and for FMO2 on the accessions of SRD5A2 and FMO1, so a row of
this route is not always about the protein it is filed under; and ARG1 and LRAT fail the 0.1 tolerance on values two
papers give 0.25 and 0.2 apart, which is a question about the tolerance between papers and not about two reactions.
