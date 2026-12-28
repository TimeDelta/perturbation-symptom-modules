# The primary papers behind the human UniProt enzyme pH comments: what each value is a value of (decisions 9.135, 9.191)

Class: record. Recorded 28 December 2026. **All 194 proteins have a row; 87 of the 196 rows are unresolved (section 3). Nothing here is a ruling.**

Filing note. This is a Fable pass (Fable 5.2, checked at the start; no fallback) started on the owner's choice of
28 December 2026, "Read the 207 enzyme papers on Fable". It rules nothing. It wrote three files and edited no other:
this record, its progress log `curated_enzyme_ph_optima_primary_reads_2026-12-28.progress.md`, and the ledger
`configs/curated_enzyme_ph_optima_primary_checks_draft.csv`. Nothing was committed or pushed. Scratch scripts and
tables are under `data/raw/curated_enzyme_ph_optima_primary_reads_2026-12-28_work/`, saved pages under
`data/raw/public_pages/curated_enzyme_ph_optima_primary_reads_2026-12-28_pages/`; neither is in git.

**What kind of claim each sentence is.** Every outcome is a reading of a paper's text, not a measurement on a graph;
no graph release was read. A quotation carries its PMID and how it was read: **FT** open full text from Europe PMC's
`fullTextXML` service (saved byte for byte); **PM** the PubMed connector's full-text tool (PubMed Central's copy;
the tool's answer is not saved byte for byte, so the quotation is the tool's rendering); **CP** passages returned by
the Consensus full-text tool (not the version of record); **AB** abstract only (the Europe PMC record, saved).

## 1. The set, and how it was derived

`derive_set.py` (work directory) filters `configs/curated_enzyme_ph_optima_draft.csv` (as committed at `cf12b054`)
to rows with `source_route == uniprot_comment`, `organism_is_human == True`, a non-empty `ec_number`, a non-empty
`value_ph`, and verdict `curated` or `single_source`. **It gives 209 rows over 207 proteins, the count the 28 December
record states.** The list is `set_207.csv` in the work directory.

**One correction to the brief this pass was given, and it matters for the error rate.** The brief says stratum C of
the 28 December sample is "20 of these 207 proteins". It is not: **13 of the 20 are in the set.** Six of the 20 are
transporters with no EC number (SLC44A2, SLC22A16, SLC47A1, SLCO1B1, SLC46A1, SLC29A2), and the seventh, **DCXR
(Q7Z4W1), is the one enzyme the sample found wrong, and it is outside the set because the 28 December pass gave its
row the verdict `contradicted`** after reading it. UROS (P10746) was downgraded the same way by a mechanical check.
So the 207 is the population *after* two known-bad rows were removed, and the 13 carried rows contain no error by
construction: 12 optima and 1 unresolved (NADK). The carried rows therefore cannot be pooled with this pass's rows
as if both were draws from the 207; the unbiased figure for the sample is the 28 December record's 12 of 13 resolved
enzyme rows, which counts DCXR. This pass's own rows (194 proteins to read, in accession order) are a census in
progress and not a sample; section 3 reports them separately.

## 2. The carried stratum-C rows (not re-read)

Thirteen rows are carried from `sample_ledger.csv` of the 28 December pass, marked `read_by = carried` in the ledger,
read on 28 December 2026 by that pass: NADK (unresolved, text closed), CTSL, PRPS2 (paper 7.4, comment 7.5), GNS,
AOC1, POLN, NTAN1, HSD17B14, PLA2G2F, ALG13, ISYNA1, ACER3, PLA2G2E (12 `optimum_human`). Their evidence levels are
that pass's: FT 2, CP 3, PM 1, AB 4, and BR 2 (CTSL and GNS, confirmed by a BRENDA row from a different paper, which
is agreement between two databases and not a reading of the measurement). The sample's outcome "unresolved" is
mapped to `unresolved_closed` for NADK (abstract silent, text closed).

## 3. Outcomes so far (the set is read through: every one of the 194 proteins has a row)

All 194 proteins this pass had to read have a row in `configs/curated_enzyme_ph_optima_primary_checks_draft.csv`, in accession order; two proteins have two pH comments and so two rows (ACOX1 Q15067, ACSL5 Q9ULC5), which makes 196 rows of mine beside the 13 carried ones. "Read" does not mean "full text read": for 81 rows the only text reached was an abstract that says nothing about pH. Counts are by row, taken from the ledger by script; the intervals are Wilson 95% intervals computed in a recorded run (`run_vaevy9630zg0zbkfjntjqz27yf`).

| Outcome | My rows (of 196) | of which read as full text (FT) | Consensus passages (CP) | abstract only (AB) | Carried stratum-C rows (of 13) |
|---|---|---|---|---|---|
| `optimum_human` | 105 | 21 | 37 | 47 | 12 |
| `optimum_other_species` | 1 | 0 | 1 | 0 | 0 |
| `assay_condition` | 0 | 0 | 0 | 0 | 0 |
| `edge_of_tested_range` | 1 | 0 | 0 | 1 | 0 |
| `different_value` | 2 | 0 | 1 | 1 | 0 |
| `unresolved_silent` | 6 | 3 | 3 | 0 | 0 |
| `unresolved_closed` | 81 | 1 | 0 | 80 | 1 |

A row is put under FT when any of its papers was read in full, under CP when the best text was Consensus passages, else AB. Three of the FT rows were read from PubMed Central OAI-PMH author-manuscript records, the rest from Europe PMC `fullTextXML`.

**The rules I applied, which are mine and not the owner's.** (1) A paper and UniProt differing by at most 0.25 pH (on the midpoint, for a range) is `optimum_human` with the paper's value recorded and the difference noted; more than 0.25 is `different_value`. (2) A row whose abstract or passage states an optimum of the human protein in words but whose number I did not see is `optimum_human` with "NUMBER NOT SEEN" in the row; there are 9 such rows by that marker (LYPLA1, POLB, GSTA1, ALAD, SAT1, PLA2G5, DHDDS, PLA2G10, CRLS1 and ACSL5's second comment carry it or its like; FAAH and FAAH2 rest on "near-maximal at 9.0" wording), so the strict count of optima with the number seen is 96. (3) Abstract silent and text closed is `unresolved_closed`; text or passages read without settling is `unresolved_silent`. (4) A UniProt range that contains the one measured peak I read stays `optimum_human` with a flag even where the table's midpoint is far from the peak (HPSE). None of these is a ruling; a different threshold moves rows between classes, and the rows say which.

### 3.1 The error rate of the set as far as read

- **Among the rows I could resolve (109 of 196), 105 are optima of the human protein and 4 are not: 4/109 = 3.7% (Wilson 95% 1.4% to 9.1%).** The four: FPGT (a pig enzyme), PPT1 (the edge of a two-point comparison), ENPP6 and GBA2 (a different value in the paper). On the strict count, leaving out the 9 rows whose number I did not see, it is 4/100 = 4.0% (1.6% to 9.8%).
- **No row came out `assay_condition`.** Not one of the values I could trace to a text was an assay pH copied into the optimum field. Several unresolved rows have that look (section 4.3), and none could be shown to be one.
- **87 of 196 rows (44%, 38% to 51%) are unresolved**, 81 because the text is closed and the abstract silent, 6 because what I read did not settle it. So the statement the set supports is: 105/196 = 54% (47% to 60%) confirmed as optima of the human protein, 96/196 = 49% (42% to 56%) with the number seen, 4/196 = 2.0% shown not to be, and 44% unknown.
- **The carried stratum-C rows, kept separate: 12 of 13 `optimum_human`, 1 `unresolved_closed`**, read on 28 December by the earlier pass, and containing no error by construction, since the two stratum-C proteins that pass found wrong were removed from the 207 before I started (section 1). They are not added to my counts.
- The two populations are not exchangeable. The resolved rows are the ones whose papers are open or whose abstracts mention pH, and a paper that measured a pH profile is likelier to say so in its abstract than one whose assay pH a curator later copied. So 3.7% is the error rate of the resolved rows and is probably an underestimate for the unresolved ones; I have no measurement of by how much, and I do not extrapolate it.

### 3.2 What this implies for judging the 27 December fit

The 27 December fit's gain of about 0.13 pH was said to be inseparable from label error at about 1 in 13 (7.7%). What I read bears on that in three ways, none of which settles it.

1. **Gross label error among the resolved rows is lower than 1 in 13, but the interval does not exclude it**: 3.7% with an upper bound of 9.1%, against 7.7%. On the whole set the error is between 2% (if every unresolved row is right) and 46% (if none is); the reading does not narrow that further.
2. **The larger problem I met is not wrong labels but what the label is a label of.** Many confirmed optima are plateaus two to four units wide whose midpoint the table carries as a point (AASDHPPT 6-10, PLA2G2D 6-10, NMRK1 6.5-9.0, ASAH2 7.5-9.5, ABHD6/ABHD12 7.2-9.1 with no upper bound, POLK censored at its lower bound); others are substrate- or direction-specific (HSD17B2 9-9.5 one way and 5.5-6 the other, NEU2, LHPP, PLA2G4C, BDH2), and papers disagree by half a unit to a unit on one human protein (ASAH2 7.5 against 7.5-9.5, MTMR6 7.0 against a published 6.5, GK 7.5 against 7.7, HPSE peak 4.2 against a midpoint of 5.0, HYAL1 4.2 against 3.8). A gain of 0.13 pH is smaller than this spread in the labels that are right.
3. **Species transfer is not safe at this resolution**: in one paper with one method the human and mouse NTPDase2 optima are 6.0 and 8.0 (ENTPD2, read in full text).

So, as far as the set has been read: the label noise that matters for a 0.13 pH effect is the width and method-dependence of true optima at least as much as the rate of outright wrong rows, and neither is yet small enough to separate the fit's gain from it. That is what I read, not a ruling on the fit.

## 4. The rows that are not plain optima, and the patterns

### 4.1 Shown not to be an optimum of the human protein (4 rows)

| Accession | Gene | UniProt | What the paper has | How read |
|---|---|---|---|---|
| O14772 | FPGT | 6.8-7.8 | `optimum_other_species`: about 6.8 to 7.8 (Sus scrofa (enzyme purified from pig kidney), as far as the passages show) | CP, PMID 9804772 |
| P50897 | PPT1 | 7.4 | `edge_of_tested_range`: two-point comparison, 7.4 against 4.0; another substrate 'with optimal activity at pH 4.0' (PPT1; species of the enzyme not named in the abstract) | AB, PMID 10658183 |
| Q6UWR7 | ENPP6 | 8.5-7.5 | `different_value`: 8.5-9.5 (data not shown) (NPP6; the passage does not say whether the human or the mouse recombinant protein was used (the artificial-substrate assays used mouse mNPP6-ex)) | CP, PMID 15788404 |
| Q9HCG7 | GBA2 | 5.0 | `different_value`: 5.0-6.4 (a range; UniProt gives its lower bound) (Homo sapiens (enzyme purified from liver microsomes)) | AB, PMID 9111029 |

GBA2 rests on an abstract alone and may be right for its named substrate; ENPP6's species was unclear in the passage. FPGT's comment carries a curator-inference tag, which is how UniProt marks a value moved from another species.

### 4.2 Read and not settled (6 rows, `unresolved_silent`)

| Accession | Gene | UniProt | What was read |
|---|---|---|---|
| P00918 | CA2 | 6.0-8.0 | no single optimum stated: kcat/Km maximal at high pH; proton-transfer rate bell-shaped |
| P16278 | GLB1 | 4.5-5.5 | 4.5-5.5 is the pH range of highest residual activity after 40 min at 48 °C, assayed at pH 4.5 (a stability experiment); activity optimum attributed to an earlier report |
| P49189 | ALDH9A1 | 9.4 | a later paper calls 7.5 'the known optimal pH' from earlier studies; 9.4 with propionaldehyde not found |
| Q12794 | HYAL1 | 3.8 | a listed paper restates 4.2 (range 4.0-4.3) from earlier work; 3.8 not found |
| Q9BUT1 | BDH2 | 7.5-9.0 | 7.5 and 9.0 are the two buffers of the 2006 paper's kinetic table for (R)-3-hydroxybutyrate; 6.5-7.0 with 4-oxo-L-proline is confirmed in the 2022 paper |
| Q9BZQ4 | NMNAT2 | 6.0-9.0 | UniProt gives a range of three units (6.0-9.0), which the table turns into a midpoint of 7.5; a range that wide reads as a range of activity, not an optimum, but no sentence was found to say which. None of the three abst |

### 4.3 Unresolved rows that carry a warning sign (all `unresolved_closed` unless said)

- **Cited paper is about something else.** PKM (P14618): the cited optimum is of T3 binding, not catalysis. UROD (P06132) and HMBS (P08397) both cite the UROS paper (PMID 18004775), which reads like a coupled-assay pH or a mis-citation. CTPS1 (P17812) cites the paper on CTPS2.
- **A range parsed into a midpoint that nobody measured.** LPCAT1 (Q8NF37; "5.5 and 7.5" became 6.5), GPLD1 (activity range 4.0-8.5), DDO (8.3-12.5), NMNAT2 (6.0-9.0, `unresolved_silent`).
- **Two-point wording**: CD38, PNPLA4.
- **Assay-pH look, unproven**: SPHK1 7.4 (three BRENDA "assay at 7.4" rows from other papers), SMPD3 7.5 (no paper named; the same entry's Vmax is "at pH 7.5"), CTPS2 8.1, BDH2's 7.5-9.0 (the two buffers of the paper's kinetic table; `unresolved_silent`).
- **One measurement under two proteins**: ACSM1/ACSM2B, KMT5B/KMT5C, PCCA/PCCB, ABHD6/ABHD12, UROD/HMBS, CTPS1/CTPS2. These are not independent labels for a fit.
- **Species not stated where read**: DSE (Q9UL01; the number 5.6 is confirmed, the fibroblasts' species is not), GDPD2 (recorded `optimum_human`, species of the construct not seen).
- **Rows the 28 December table marks `curated` that I could not confirm**: HMBS, PKM, MAN1B1, PADI4, and the carried GALC/LGMN as that pass left them. I did not edit that record; this is the note the brief asked for.

### 4.4 The other direction

Values that BRENDA flags as "assay at" from other papers, or that sit at 7.0, 7.4 or 7.5, are in several cases measured maxima of a pH series in the primary paper: AKR1D1 6.0, MGAT5 6.5, PHOSPHO1 6.7, LDHC 7.5, NAAA 4.5, MTMR6 7.0 (series 5.5 to 9.0), PPT2 7.0 (a curve, with the authors doubting it for the natural substrate), GDPD2 7.4 ("maximal at pH 7.4" with a figure). The assay-pH signature is a reason to read a row, not a finding about it.

## 5. Refusals, transient failures, licences recorded

**Refusals (respected, nothing read through a cache or mirror).** `febs.onlinelibrary.wiley.com` answered 403 to the reader (the MANBA paper). `europepmc.org/abstract/MED/...` is disallowed by the site's robots file; the REST service was used instead. `www.jbc.org` and `zenodo.org/api` stayed refused from 28 December and were not asked again. The Consensus tool answered "blocked" for doi 10.1074/jbc.m110.178566 (PMID 20739275, CTPS1 and CTPS2).

**Transient failures and sources that held nothing.** Europe PMC `fullTextXML` answered 500 for every PMCID that is not in its open-access subset, after retries (two tries, 4 s apart, once the first long backoff stalled the bulk fetch); these are recorded in `works.jsonl` as `ft_status` 500 and are failures of the source, not findings. PubMed Central OAI-PMH answered 400 for most PMCIDs asked (no XML record; `oai_index.jsonl` has every request, 12 saved files in `pmc_oai/`). The PubMed connector's full-text tool returned empty text for all three PMCIDs tried (PMC2788279, PMC1351102, PMC1137864); its output carries a legal notice asking for attribution with DOI links, which is the tool's instruction to its caller and is reported here, not a page's text. Crossref answered 429 repeatedly and was retried until every entry arrived. Consensus returned "no text found" for the DOIs of PMIDs 9614142 (POLB), 8262987 (CA2), 8300559 (PLA2G5), 7204383 (LIPA), 2760042 (GPLD1), 9153254 (LTC4S) and 2071588 (ALDH9A1).

**A route this pass found: PubMed Central OAI-PMH.** `https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:<id>&metadataPrefix=pmc` was admitted by the reader's robots check and serves NIH author manuscripts as XML. The records carry the sentence "This file is available for text mining. It may also be used consistent with the principles of fair use under the copyright law." I record it and verify nothing; whether this route is one the owner's rules admit, and that sentence, are for the session to confirm on Opus.

**The Consensus route and its licence entries.** Consensus passages were used only for articles whose Crossref record holds a version-of-record entry `http://creativecommons.org/licenses/by/4.0/` with a start date already past; every entry, its start date and record address is in `crossref/index.jsonl` (60 lines) and against each passage in `consensus_passages.md`. I verified none of them. Non-commercial licences and the Elsevier user licence were not taken as opening the route. **Two exceptions, where I read before the entry was in hand**: IMPA2 (10.1074/jbc.m604474200) and FPGT (10.1074/jbc.273.46.30165) were read on Europe PMC's "cc by" field alone; their Crossref entries arrived afterwards (vor CC BY 4.0 from 2020-09-21 and 2020-09-30) and both rows say so. **The SRR entry owed from 28 December** (10.1074/jbc.m109.050062) was 429 through most of the run and arrived at 18:13 UTC: vor `http://creativecommons.org/licenses/by/4.0/` from 2020-09-24, saved as `crossref/1a73a2e6062009c6.txt`. **A stray lookup**: I guessed a DOI for the TREX2 paper wrongly (10.1074/jbc.m100422200, an unrelated article) and its Crossref record is saved in `crossref/`; nothing was read from it and the right DOI is 10.1074/jbc.m100623200.

Licence fields met and recorded, none verified: Europe PMC's `license` field per work (in `works.jsonl`: cc by, cc by-nc, cc by-nc-sa, cc by-nc-nd, or none), the Crossref entries above, and the PMC OAI sentence above.

**Text addressed to an AI assistant.** None met on any page. No passage read tried to steer a reader.

**The 28 December record.** Its brief and summary speak of 20 stratum-C proteins in the 207; 13 are (section 1). Nothing else in it was found wrong by this pass, and I did not edit it.

## 6. Works read

What was held for each work behind a row of mine. Records are Europe PMC core records (title, abstract, licence field) under `epmc/` in the pages directory `data/raw/public_pages/curated_enzyme_ph_optima_primary_reads_2026-12-28_pages/`; "passages" are quoted in `consensus_passages.md` in the work directory `data/raw/curated_enzyme_ph_optima_primary_reads_2026-12-28_work/`. Nothing was added to `docs/references.bib`.

| PMID | DOI | Journal, year | Held | Saved copy | Row(s) |
|---|---|---|---|---|---|
| 31548418 | 10.1073/pnas.1908770116 | Proc Natl Acad Sci U S A 2019 | full text (Europe PMC fullTextXML PMC6789909) | epmc/e2cabae02ad50add.txt | ACOD1 |
| 30552791 | 10.1111/febs.14731 | FEBS J 2019 | abstract only | epmc/160f95bda3e6423d.txt | MANBA |
| 17015445 | 10.1074/jbc.m606646200 | J Biol Chem 2006 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-4) and abstract | consensus_passages.md; epmc/af4ba235aa51504e.txt | FAAH, FAAH2 |
| 8910458 | 10.1074/jbc.271.45.28348 | J Biol Chem 1996 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-7) and abstract | consensus_passages.md; epmc/b266da6c15901097.txt | MAN2B1 |
| 19236960 | 10.1016/j.bbapap.2009.02.004 | Biochim Biophys Acta 2009 | abstract only | epmc/775880abf7f23c37.txt | ACACB |
| 10987144 |  | Mol Cells 2000 | abstract only | epmc/73aeb8043f62151f.txt | PDXK |
| 12846830 | 10.1046/j.1432-1033.2003.03674.x | Eur J Biochem 2003 | abstract only | epmc/212432846850fa5e.txt | ENPP3 |
| 17068342 | 10.1074/jbc.m604474200 | J Biol Chem 2007 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-21) and abstract | consensus_passages.md; epmc/28dcd163bbc1c04b.txt | IMPA1, IMPA2 |
| 8110188 | 10.1042/bj2970517 | Biochem J 1994 | abstract only | epmc/faae1d09a914c2b2.txt | CDIPT |
| 9804772 | 10.1074/jbc.273.46.30165 | J Biol Chem 1998 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-30) and abstract | consensus_passages.md; epmc/bc89e0478e2662e8.txt | FPGT |
| 10672018 | 10.1046/j.1432-1327.2000.01104.x | Eur J Biochem 2000 | abstract only | epmc/100443cac37c3488.txt | KMO |
| 9188469 | 10.1074/jbc.272.25.15745 | J Biol Chem 1997 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-10) and abstract | consensus_passages.md; epmc/1a6d15ffbbef3301.txt | PLA2G10 |
| 18356321 | 10.1093/jn/138.4.685 | J Nutr 2008 | abstract only | epmc/dc805a14e852f01c.txt | MGAM |
| 25279699 | 10.7554/elife.03941 | Elife 2014 | full text (Europe PMC fullTextXML PMC4227050) | epmc/d45323398ff93a30.txt | B4GAT1 |
| 25478983 | 10.1021/bi500594x | Biochemistry 2014 | abstract only | epmc/4fcd08fd843467f8.txt | UGDH |
| 14529283 | 10.1021/bi035137r | Biochemistry 2003 | abstract only | epmc/25443b14740a0329.txt | ENTPD6 |
| 15698960 | 10.1016/j.bbapap.2004.11.017 | Biochim Biophys Acta 2005 | abstract only | epmc/89301b4773c35e13.txt | ENTPD5 |
| 19439193 | 10.1016/j.bbalip.2009.05.001 | Biochim Biophys Acta 2009 | abstract only | epmc/5fb3113108031b36.txt | LYPLA1 |
| 15537833 | 10.1124/dmd.104.002006 | Drug Metab Dispos 2005 | abstract only | epmc/b46369dd44272cc9.txt | CBR3 |
| 18493841 | 10.1007/s11010-008-9794-5 | Mol Cell Biochem 2008 | abstract only | epmc/1fbafc6995443889.txt | CBR3 |
| 28222028 | 10.1515/hmbci-2016-0053 | Horm Mol Biol Clin Investig 2017 | full text (PMC OAI-PMH author manuscript) | pmc_oai/2ad159a2ac03307f.txt (PubMed Central OAI-PMH record  | SULT1C4 |
| 18171027 | 10.1021/bi701659n | Biochemistry 2008 | abstract only | epmc/3991de3034b6f0e5.txt | DDAH1 |
| 19663506 | 10.1021/bi9007098 | Biochemistry 2009 | abstract only | epmc/5eb990251113c178.txt | DDAH1 |
| 12429023 | 10.1042/bj20021140 | Biochem J 2003 | abstract only | epmc/a5eb8a4636a5a99c.txt | NUDT14 |
| 34788624 | 10.1016/j.celrep.2021.110004 | Cell Rep 2021 | abstract only | epmc/347d42489ef40374.txt | NUDT3 |
| 9822604 | 10.1093/emboj/17.22.6599 | EMBO J 1998 | abstract only | epmc/a8d09e502151868b.txt | NUDT3 |
| 35646544 | 10.1016/j.apsb.2021.12.002 | Acta Pharm Sin B 2022 | full text (Europe PMC fullTextXML PMC9136605) | epmc/b7d56ae8cf9d3f0a.txt | LDHA, LDHB, LDHC |
| 17175089 | 10.1016/j.biochi.2006.11.005 | Biochimie 2007 | abstract only | epmc/a0ca18ecd966d7bd.txt | ALDH1A1 |
| 26902786 | 10.5582/bst.2015.01150 | Biosci Trends 2016 | abstract only | epmc/d9042fde42bdedeb.txt | GOT2 |
| 15667203 | 10.1021/bi0480279 | Biochemistry 2005 | abstract only | epmc/db3d5a28f4701758.txt | CA2 |
| 17330962 | 10.1021/bi602620k | Biochemistry 2007 | abstract only | epmc/be2212880f50e46b.txt | CA2 |
| 18942852 | 10.1021/bi801473w | Biochemistry 2008 | abstract only | epmc/d60307cfe638fd45.txt | CA2 |
| 8262987 | 10.1016/s0021-9258(19)74269-0 | J Biol Chem 1993 | abstract only | epmc/338859671aed02ab.txt | CA2 |
| 9398308 | 10.1021/bi971296x | Biochemistry 1997 | abstract only | epmc/97c114c38247c58e.txt | CA2 |
| 24211208 | 10.1016/j.bbrc.2013.10.145 | Biochem Biophys Res Commun 2013 | abstract only | epmc/ddb5a74900c6a799.txt | GBA |
| 6765947 | 10.1016/s0021-9258(19)86263-4 | J Biol Chem 1980 | abstract only | epmc/eeed35f3a1d0fdcc.txt | PCCA, PCCB |
| 18004775 | 10.1002/prot.21755 | Proteins 2008 | abstract only | epmc/e64804af82a0aaca.txt | HMBS, UROD |
| 9614142 | 10.1074/jbc.273.24.15263 | J Biol Chem 1998 | abstract only | epmc/d6987e0e0ea38650.txt | POLB |
| 4346630 | 10.1016/0003-9861(72)90427-4 | Arch Biochem Biophys 1972 | abstract only | epmc/c8625f050a5873a3.txt | HEXA, HEXB |
| 11329289 | 10.1021/bi002018s | Biochemistry 2001 | abstract only | epmc/a076f0a161c83011.txt | HEXB |
| 30761759 | 10.1111/febs.14782 | FEBS J 2019 | abstract only | epmc/7939882e5e9e652e.txt | FH |
| 11152686 | 10.1074/jbc.m009146200 | J Biol Chem 2001 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-1) and abstract | consensus_passages.md; epmc/562a85d16114e0e9.txt | GSTA1 |
| 8546710 | 10.1042/bj3130057 | Biochem J 1996 | abstract only | epmc/66e7287058dbea51.txt | DBH |
| 6090300 | 10.1515/bchm2.1984.365.1.651 | Hoppe Seylers Z Physiol Chem 1984 | abstract only | epmc/1ae7f247bdc255de.txt | ACP2 |
| 2775236 | 10.1042/bj2610601 | Biochem J 1989 | abstract only | epmc/9633e3cc9cfc8c32.txt | ACP5 |
| 11032836 | 10.1074/jbc.m007663200 | J Biol Chem 2001 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-11) and abstract | consensus_passages.md; epmc/5f9970e3b6bfc4a8.txt | ALAD |
| 15996096 | 10.1021/bi0474923 | Biochemistry 2005 | abstract only | epmc/19d075f8659135b9.txt | PKM |
| 1854723 | 10.1021/bi00243a010 | Biochemistry 1991 | abstract only | epmc/29a4fbb229353b4f.txt | PKM |
| 8268218 | 10.1016/0167-4781(93)90003-v | Biochim Biophys Acta 1993 | abstract only | epmc/41618df41973f5d2.txt | ACYP2 |
| 29326945 | 10.3389/fmolb.2017.00088 | Front Mol Biosci 2017 | full text (Europe PMC fullTextXML PMC5737116) | epmc/e6a48b599bda220a.txt | DAO |
| 4402695 | 10.1016/0006-291x(72)90238-0 | Biochem Biophys Res Commun 1972 | abstract only | epmc/da2ff8ff7a43bd0e.txt | AKR1B1 |
| 19224915 | 10.1074/jbc.m809457200 | J Biol Chem 2009 | Consensus passages (Crossref vor CC BY 4.0 from 2020-8-26) and abstract | consensus_passages.md; epmc/298a5026ceef7a16.txt | ARSA |
| 8334154 | 10.1016/0005-2760(93)90085-n | Biochim Biophys Acta 1993 | abstract only | epmc/274b81f99c4bfa3a.txt | ALOX15 |
| 17401110 | 10.1194/jlr.m600486-jlr200 | J Lipid Res 2007 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-16) and abstract | consensus_passages.md; epmc/e7f0bad88d123370.txt | PNLIP, PNLIPRP2 |
| 24737316 | 10.1074/jbc.m113.529529 | J Biol Chem 2014 | Consensus passages (Crossref vor CC BY 4.0 from 2020-8-29) and abstract | consensus_passages.md; epmc/1d345531d08cb30c.txt | GLB1 |
| 20739275 | 10.1074/jbc.m110.178566 | J Biol Chem 2010 | abstract only | epmc/3bc4fb2b97c1c9a2.txt | CTPS1, CTPS2 |
| 8319693 | 10.1111/j.1432-1033.1993.tb17988.x | Eur J Biochem 1993 | abstract only | epmc/fc55b4bc722500ac.txt | ALOX12 |
| 10960483 | 10.1074/jbc.m006693200 | J Biol Chem 2000 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-1) and abstract | consensus_passages.md; epmc/ed4e2a5c1882a72f.txt | AGXT |
| 17516632 | 10.1021/bi700256z | Biochemistry 2007 | abstract only | epmc/6f1c1a84b11d73b9.txt | SAT1 |
| 9490062 | 10.1046/j.1432-1327.1998.2510863.x | Eur J Biochem 1998 | abstract only | epmc/dadb9243a265c020.txt | CES1 |
| 1755855 | 10.1016/0006-291x(91)91253-9 | Biochem Biophys Res Commun 1991 | abstract only | epmc/57bee14c344c5b74.txt | ADH6 |
| 16690024 | 10.1016/j.bbrc.2006.04.096 | Biochem Biophys Res Commun 2006 | abstract only | epmc/cabe3aefedba9a7b.txt | CD38 |
| 2500984 | 10.1016/0300-9084(89)90006-0 | Biochimie 1989 | abstract only | epmc/b157fb63a7a4fe10.txt | GCH1 |
| 37021775 | 10.1042/bsr20222258 | Biosci Rep 2023 | full text (Europe PMC fullTextXML PMC10130975) | epmc/3e5ea75ae4e9888c.txt | GK |
| 10212249 | 10.1074/jbc.274.18.12675 | J Biol Chem 1999 | abstract only | epmc/30e53b890a1aaca1.txt | CTH |
| 7742312 | 10.1021/bi00018a011 | Biochemistry 1995 | abstract only | epmc/e3a8be20cf2ba60f.txt | GCK |
| 8112342 | 10.1111/j.1432-1033.1994.tb18572.x | Eur J Biochem 1994 | abstract only | epmc/4798ae258a68c94a.txt | LIPA |
| 15955102 | 10.1111/j.0022-202x.2005.23761.x | J Invest Dermatol 2005 | abstract only | epmc/22e8b8f7a9a8c365.txt | PNPLA4 |
| 1737758 | 10.1016/s0021-9258(19)50690-1 | J Biol Chem 1992 | abstract only | epmc/06edf6868a63aa57.txt | ALDH3A1 |
| 8099587 | 10.1016/s0021-9258(18)31480-7 | J Biol Chem 1993 | abstract only | epmc/10fec6f9dd07ab8c.txt | HSD17B2 |
| 8300559 | 10.1016/s0021-9258(17)41952-1 | J Biol Chem 1994 | abstract only | epmc/c60beaef6f8bba60.txt | PLA2G5 |
| 7757881 | 10.1016/1357-2725(94)00057-3 | Int J Biochem Cell Biol 1995 | abstract only | epmc/1e4d3fe7a8519605.txt | ME1 |
| 19014349 | 10.1042/bj20081597 | Biochem J 2009 | abstract only | epmc/93102b1b03295d43.txt | PTDSS1, PTDSS2 |
| 30914451 | 10.1042/bsr20190558 | Biosci Rep 2019 | full text (Europe PMC fullTextXML PMC6487263) | epmc/84ced01ccb0a68e2.txt | ALDH9A1 |
| 2925663 | 10.1016/s0021-9258(18)83802-9 | J Biol Chem 1989 | abstract only | epmc/1518e1564324d12e.txt | ALDH9A1 |
| 2071588 | 10.1016/s0021-9258(18)98796-x | J Biol Chem 1991 | abstract only | epmc/7d5730fecaa997e4.txt | ALDH9A1 |
| 8645224 | 10.1042/bj3160317 | Biochem J 1996 | abstract only | epmc/44f298f7f9138363.txt | ALDH9A1 |
| 10702312 | 10.1074/jbc.275.10.7390 | J Biol Chem 2000 | abstract only | epmc/4bb785516522ec5b.txt | ALDH9A1 |
| 7567999 | 10.1073/pnas.92.19.8695 | Proc Natl Acad Sci U S A 1995 | abstract only | epmc/3a6354966b8605ee.txt | FASN |
| 8529670 | 10.1111/j.1432-1033.1995.066_c.x | Eur J Biochem 1995 | abstract only | epmc/43e2681eb1c60b68.txt | ENTPD1 |
| 10658183 | 10.1002/(sici)1097-4547(20000101)59:1<32::aid-jnr5>3.0.co;2-a | J Neurosci Res 2000 | abstract only | epmc/e25e610d5525c0c0.txt | PPT1 |
| 657528 | 10.1016/0009-8981(78)90311-x | Clin Chim Acta 1978 | abstract only | epmc/e4edee12d1f87972.txt | TPMT |
| 9133646 | 10.1016/s0304-4165(96)00126-2 | Biochim Biophys Acta 1997 | abstract only | epmc/cea9029e15049147.txt | ALDH3A2 |
| 7720070 | 10.1016/0092-8674(95)90367-4 | Cell 1995 | abstract only | epmc/1a12865dff0fa112.txt | ARSL |
| 21255593 | 10.1016/j.steroids.2011.01.003 | Steroids 2011 | full text (PMC OAI-PMH author manuscript) | pmc_oai/5284bf9a268f839d.txt (PubMed Central OAI-PMH record  | AKR1D1 |
| 3965621 | 10.1111/j.1471-4159.1985.tb05443.x | J Neurochem 1985 | abstract only | epmc/306abcb4d40ee008.txt | PGD |
| 19615464 | 10.1016/j.bbalip.2009.07.001 | Biochim Biophys Acta 2009 | abstract only | epmc/3193f1fd03e0f245.txt | PLAAT2, PLAAT3 |
| 11341842 | 10.1021/bi010191y | Biochemistry 2001 | abstract only | epmc/169caccfec411637.txt | ATP12A |
| 8399327 | 10.1016/0005-2760(93)90175-9 | Biochim Biophys Acta 1993 | abstract only | epmc/d8107fa8ad5a5ae1.txt | GALC |
| 1731614 | 10.1016/0003-9861(92)90019-s | Arch Biochem Biophys 1992 | abstract only | epmc/5e476daf8478fd2a.txt | GYS2 |
| 6246102 | 10.1016/s0021-9258(19)70780-7 | J Biol Chem 1980 | abstract only | epmc/770132cfa9974a24.txt | ADK |
| 10978616 | 10.1016/s0379-0738(00)00280-2 | Forensic Sci Int 2000 | abstract only | epmc/0b0458a6a37c2882.txt | NPEPPS |
| 11511179 | 10.1021/tx010052h | Chem Res Toxicol 2001 | abstract only | epmc/9b3057c19217026d.txt | GSTO1 |
| 17226937 | 10.1021/tx600305y | Chem Res Toxicol 2007 | abstract only | epmc/e7c4a301219dddd5.txt | GSTO1 |
| 2760042 | 10.1016/s0021-9258(18)80065-5 | J Biol Chem 1989 | abstract only | epmc/2c964a0f38954a27.txt | GPLD1 |
| 18793752 | 10.1016/j.bbalip.2008.08.004 | Biochim Biophys Acta 2008 | abstract only | epmc/17685c55b18bbf61.txt | NAAA |
| 8662720 | 10.1074/jbc.271.22.13077 | J Biol Chem 1996 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-16) and abstract | consensus_passages.md; epmc/6aa1a0217b880829.txt | FPGS |
| 26842593 | 10.1124/dmd.115.068395 | Drug Metab Dispos 2016 | abstract only | epmc/1f55b5507007b249.txt | AOX1 |
| 9675028 | 10.1006/abbi.1998.0724 | Arch Biochem Biophys 1998 | abstract only | epmc/3422d51d48e45498.txt | CYP4F3 |
| 10434065 | 10.1016/s0304-4165(99)00088-4 | Biochim Biophys Acta 1999 | abstract only | epmc/c9c096c688f68f89.txt | ACSM1, ACSM2B |
| 10395745 | 10.1006/abbi.1999.1252 | Arch Biochem Biophys 1999 | abstract only | epmc/19d5ffc7fbc763ce.txt | MGAT5 |
| 7805847 | 10.1016/0014-5793(94)01279-2 | FEBS Lett 1994 | abstract only | epmc/c39203b2c26643a2.txt | BST1 |
| 9405391 | 10.1074/jbc.272.51.31992 | J Biol Chem 1997 | abstract only | epmc/7d525acaa92ed47b.txt | FUT7 |
| 12084718 | 10.1074/jbc.m203821200 | J Biol Chem 2002 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-22) and abstract | consensus_passages.md; epmc/37400bcee927714c.txt | HYAL1 |
| 3091600 | 10.1016/s0021-9258(18)67242-4 | J Biol Chem 1986 | abstract only | epmc/b5e3f29254e7be1a.txt | MTAP |
| 12815059 | 10.1074/jbc.m301936200 | J Biol Chem 2003 | abstract only | epmc/e3560565e5ad9480.txt | ASAH1 |
| 18175805 | 10.1074/jbc.m708705200 | J Biol Chem 2008 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-17) and abstract | consensus_passages.md; epmc/a8c139a39f58a5e3.txt | ENPP2 |
| 17603022 | 10.1016/j.bbrc.2007.06.059 | Biochem Biophys Res Commun 2007 | abstract only | epmc/af2662d347f6edf3.txt | ACOX1 |
| 11985583 | 10.1046/j.1432-1033.2002.02854.x | Eur J Biochem 2002 | abstract only | epmc/302935bcf334b4de.txt | KYNU |
| 19805286 | 10.1073/pnas.0908301106 | Proc Natl Acad Sci U S A 2009 | abstract only | epmc/be7f109292ddafe8.txt | CA9 |
| 9153254 | 10.1074/jbc.272.21.13923 | J Biol Chem 1997 | abstract only | epmc/4373fb1b6b59bd1e.txt | LTC4S |
| 19889881 | 10.1093/glycob/cwp174 | Glycobiology 2010 | abstract only | epmc/d5c680a502eaaddb.txt | HYAL4 |
| 25692488 | 10.1371/journal.pone.0118680 | PLoS One 2015 | full text (Europe PMC fullTextXML PMC4334965) | epmc/ab138196531f5a24.txt | ADPRM |
| 4688871 | 10.1182/blood.v41.4.559.559 | Blood 1973 | abstract only | epmc/ba49f9aef7362092.txt | TKFC |
| 29447909 | 10.1016/j.bbalip.2018.02.002 | Biochim Biophys Acta Mol Cell Biol Lipids 2018 | abstract only | epmc/2b6f301b438def07.txt | PLA2G4E |
| 19846580 | 10.1093/glycob/cwp158 | Glycobiology 2010 | abstract only | epmc/8888c648f62eaf90.txt | MGAT5B |
| 24396869 | 10.1016/j.febslet.2013.10.020 | FEBS Lett 2013 | abstract only | epmc/bb18d7fa96390603.txt | KMT5B, KMT5C |
| 20089856 | 10.1074/jbc.m109.069203 | J Biol Chem 2010 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-3) and abstract | consensus_passages.md; epmc/056d160a5d50166f.txt | ACER2 |
| 15788404 | 10.1074/jbc.m413438200 | J Biol Chem 2005 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-30) and abstract | consensus_passages.md; epmc/89225c847c99507c.txt | ENPP6 |
| 28842490 | 10.1074/jbc.m117.806034 | J Biol Chem 2017 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-10) and abstract | consensus_passages.md; epmc/2e9a84434355dd7a.txt | DHDDS |
| 16435184 | 10.1007/s10545-005-0114-x | J Inherit Metab Dis 2005 | abstract only | epmc/0084e7b873e5dc44.txt | ADHFE1 |
| 16464866 | 10.1074/jbc.m512970200 | J Biol Chem 2006 | abstract only | epmc/43e93df8b4eccdf5.txt | PLPP6 |
| 22969151 | 10.1194/jlr.m030411 | J Lipid Res 2012 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-2) and abstract | consensus_passages.md; epmc/3f2fae56a9dd73b1.txt | ABHD12, ABHD6 |
| 20855895 | 10.1074/jbc.m110.158626 | J Biol Chem 2010 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-14) and abstract | consensus_passages.md; epmc/947e5ca7c6dd4fde.txt | CPA6 |
| 19000905 | 10.1016/j.bbrc.2008.11.003 | Biochem Biophys Res Commun 2008 | abstract only | epmc/9d3df70e1465f7fb.txt | CBR4 |
| 18620547 | 10.1042/bsr20080085 | Biosci Rep 2008 | full text (PMC OAI-PMH author manuscript) | pmc_oai/5367c568eb399952.txt (PubMed Central OAI-PMH record  | AADAT |
| 29724779 | 10.1194/jlr.m084012 | J Lipid Res 2018 | full text (Europe PMC fullTextXML PMC6027918) | epmc/e37c99cab98d48a0.txt | PLA2G15 |
| 14610053 | 10.1083/jcb.200305129 | J Cell Biol 2003 | full text (Europe PMC fullTextXML PMC2173631) | epmc/9708457b99450014.txt | DAGLA, DAGLB |
| 18156367 | 10.1073/pnas.0709737104 | Proc Natl Acad Sci U S A 2008 | abstract only | epmc/1b8f0835379dd0d1.txt | LPCAT1 |
| 21951714 | 10.1111/j.1742-4658.2011.08368.x | FEBS J 2011 | abstract only | epmc/e13244ed78136f81.txt | FLAD1 |
| 31351152 | 10.1016/j.ijbiomac.2019.07.138 | Int J Biol Macromol 2019 | abstract only | epmc/3e480d826e50bf34.txt | FLAD1 |
| 12121577 | 10.1186/1471-2091-3-20 | BMC Biochem 2002 | full text (Europe PMC fullTextXML PMC117780) | epmc/938d5dc7f3b75bbe.txt | NUDT10, NUDT11 |
| 11956206 | 10.1074/jbc.m201535200 | J Biol Chem 2002 | abstract only | epmc/e7d4dd8d26aeee6b.txt | CERK |
| 15175005 | 10.1042/bj20040511 | Biochem J 2004 | abstract only | epmc/5d09d832a81c0266.txt | PHOSPHO1 |
| 17713573 | 10.1038/sj.jid.5701025 | J Invest Dermatol 2008 | abstract only | epmc/3a4922dacf3f9d39.txt | ACER1 |
| 24425863 | 10.1074/jbc.m113.520536 | J Biol Chem 2014 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-19) and abstract | consensus_passages.md; epmc/b7fa8384e281847d.txt | PXYLP1 |
| 27149221 | 10.1021/acs.biochem.5b01285 | Biochemistry 2016 | full text (Europe PMC fullTextXML PMC4878814) | epmc/017d69f65c533572.txt | HEXD |
| 12234496 | 10.1016/s0003-9861(02)00420-4 | Arch Biochem Biophys 2002 | abstract only | epmc/f1b569df84caf948.txt | CANT1 |
| 14962670 | 10.1016/j.ygeno.2003.08.019 | Genomics 2004 | abstract only | epmc/19b925df5e169061.txt | NEU4 |
| 11709191 | 10.1016/s1534-5807(01)00070-3 | Dev Cell 2001 | abstract only | epmc/cf738c5f9de0a935.txt | POMGNT1 |
| 11742540 | 10.1042/0264-6021:3610153 | Biochem J 2002 | abstract only | epmc/a9366d474d37aa7d.txt | POMGNT1 |
| 9115228 | 10.1074/jbc.272.18.11744 | J Biol Chem 1997 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-23) and abstract | consensus_passages.md; epmc/67def433f04cb91e.txt | RDH5 |
| 17032652 | 10.1074/jbc.m600353200 | J Biol Chem 2006 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-29) and abstract | consensus_passages.md; epmc/b42a9cb0e73e90e3.txt | PNPLA2 |
| 15274629 | 10.1021/bi049639w | Biochemistry 2004 | abstract only | epmc/87719e91333d2677.txt | MARS2 |
| 12473676 | 10.1074/jbc.m209764200 | J Biol Chem 2003 | abstract only | epmc/d3c1210ea42d4844.txt | CNDP1 |
| 11333265 | 10.1074/jbc.m101558200 | J Biol Chem 2001 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-2) and abstract | consensus_passages.md; epmc/282481b3c3b56516.txt | GAL3ST4 |
| 25747990 | 10.1248/bpb.b14-00690 | Biol Pharm Bull 2015 | abstract only | epmc/1f2af45a258db6de.txt | DDO |
| 9020182 | 10.1074/jbc.272.7.4549 | J Biol Chem 1997 | abstract only | epmc/0646c06646d54296.txt | NEU1 |
| 23776206 | 10.1073/pnas.1300686110 | Proc Natl Acad Sci U S A 2013 | abstract only | epmc/8f5b296f73456c50.txt | LGMN |
| 12917011 | 10.1042/bj20030877 | Biochem J 2003 | abstract only | epmc/4b75665d84483379.txt | HSD17B10 |
| 11279105 | 10.1074/jbc.m100623200 | J Biol Chem 2001 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-26) and abstract | consensus_passages.md; epmc/428b631019479955.txt | TREX2 |
| 12790796 | 10.1042/bj20030441 | Biochem J 2003 | abstract only | epmc/097ca0971fcef958.txt | NUDT12 |
| 36543883 | 10.1038/s41598-022-26655-4 | Sci Rep 2022 | full text (Europe PMC fullTextXML PMC9772407) | epmc/73b7120017185c74.txt | AGMAT |
| 16380372 | 10.1074/jbc.m511346200 | J Biol Chem 2006 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-4) and abstract | consensus_passages.md; epmc/af83f65e59dc194f.txt | BDH2 |
| 35150746 | 10.1016/j.jbc.2022.101708 | J Biol Chem 2022 | full text (Europe PMC fullTextXML PMC8914325) | epmc/5e95480ad869f6b7.txt | BDH2 |
| 8967393 | 10.1152/ajpheart.1996.270.4.h1493 | Am J Physiol 1996 | abstract only | epmc/3c0b2812cfea8f2f.txt | NT5C1A |
| 17202134 | 10.1074/jbc.m610922200 | J Biol Chem 2007 | abstract only | epmc/1a5d3613c8cc8a81.txt | IDI2 |
| 11278832 | 10.1074/jbc.m011084200 | J Biol Chem 2001 | abstract only | epmc/148bd9f450316225.txt | ITPA |
| 11815627 | 10.1074/jbc.m200581200 | J Biol Chem 2002 | abstract only | epmc/8434e4bce74d8238.txt | ACE2 |
| 12359228 | 10.1016/s0006-291x(02)02285-4 | Biochem Biophys Res Commun 2002 | abstract only | epmc/67e7666b0aea2440.txt | NMNAT2 |
| 16118205 | 10.1074/jbc.m508660200 | J Biol Chem 2005 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-29) and abstract | consensus_passages.md; epmc/28a2e0368cf86445.txt | NMNAT2 |
| 17402747 | 10.1021/bi6023379 | Biochemistry 2007 | abstract only | epmc/34f5e0d50b1a0024.txt | NMNAT2 |
| 12801912 | 10.1093/jb/mvg078 | J Biochem 2003 | abstract only | epmc/fe5e085c472fc067.txt | LHPP |
| 11784319 | 10.1046/j.0014-2956.2001.02641.x | Eur J Biochem 2002 | abstract only | epmc/e31672b9f4da603c.txt | GBA3 |
| 17595169 | 10.1074/jbc.m700832200 | J Biol Chem 2007 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-21) and abstract | consensus_passages.md; epmc/0a1847e653760923.txt | GBA3 |
| 20728381 | 10.1016/j.bcmd.2010.07.009 | Blood Cells Mol Dis 2011 | abstract only | epmc/7439d4e7b39276ab.txt | GBA3 |
| 11029462 | 10.1074/jbc.m005666200 | J Biol Chem 2001 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-21) and abstract | consensus_passages.md; epmc/1f152aaa755a1fad.txt | GAL3ST2 |
| 15970797 | 10.1097/01.fpc.0000165725.81559.e3 | Pharmacogenet Genomics 2005 | abstract only | epmc/35f650b7b310cd7f.txt | GSTO2 |
| 32917725 | 10.1074/jbc.ra120.015278 | J Biol Chem 2020 | Consensus passages (Crossref vor CC BY 4.0 from 2020-12-26) and abstract | consensus_passages.md; epmc/66a98bd6eec034dc.txt | GDPD2 |
| 9111029 | 10.1074/jbc.272.17.11261 | J Biol Chem 1997 | abstract only | epmc/52dcabc04b50e156.txt | GBA2 |
| 10744668 | 10.1074/jbc.275.14.9937 | J Biol Chem 2000 | abstract only | epmc/c2cf4e042a671c43.txt | PNPLA8 |
| 10781606 | 10.1074/jbc.m002522200 | J Biol Chem 2000 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-5) and abstract | consensus_passages.md; epmc/d61344e1fa56ba02.txt | ASAH2 |
| 16229686 | 10.1042/bj20050682 | Biochem J 2006 | abstract only | epmc/90f2f0b456bc8dac.txt | ASAH2 |
| 17475390 | 10.1016/j.biochi.2007.03.009 | Biochimie 2007 | abstract only | epmc/5c3f14c60340bb3e.txt | ASAH2 |
| 12815048 | 10.1074/jbc.m305459200 | J Biol Chem 2003 | Consensus passages (Crossref vor CC BY 4.0 from 2020-9-27) and abstract | consensus_passages.md; epmc/5d457c1fccc4084b.txt | AASDHPPT |
| 12141946 | 10.1042/bj20020720 | Biochem J 2002 | abstract only | epmc/30929e73487067f5.txt | SMOX |
| 12398765 | 10.1042/bj20021587 | Biochem J 2002 | abstract only | epmc/6fade1de0fb6ee17.txt | SMOX |
| 18422650 | 10.1111/j.1742-4658.2008.06419.x | FEBS J 2008 | abstract only | epmc/67753096b7f823ea.txt | SMOX |
| 8809081 | 10.1006/abbi.1996.0409 | Arch Biochem Biophys 1996 | abstract only | epmc/233431b63cfa1435.txt | NMRK1 |
| 17914902 | 10.1371/journal.pbio.0050263 | PLoS Biol 2007 | full text (Europe PMC fullTextXML PMC1994991) | epmc/593cd5ef24be220f.txt | NMRK1 |
| 16517606 | 10.1074/jbc.m511306200 | J Biol Chem 2006 | abstract only | epmc/1fb0613528d2b2a3.txt | SMPD4 |
| 14741383 | 10.1016/s0014-5793(03)01523-0 | FEBS Lett 2004 | abstract only | epmc/96c4554440d84990.txt | SMPD3 |
| 10947957 | 10.1042/bj3500429 | Biochem J 2000 | abstract only | epmc/4e2155992856f9fe.txt | SPHK1 |
| 15926889 | 10.1042/bj20050683 | Biochem J 2005 | abstract only | epmc/29fabbc9b9b742d5.txt | ADA2 |
| 29976570 | 10.1042/bcj20180222 | Biochem J 2018 | abstract only | epmc/aa7539d63424ca57.txt | UPB1 |
| 11024016 | 10.1074/jbc.m004413200 | J Biol Chem 2001 | abstract only | epmc/b7d36e7c9b713c17.txt | POLK |
| 18186520 | 10.1002/humu.20685 | Hum Mutat 2008 | abstract only | epmc/cd1073beac3dec69.txt | SHPK |
| 7649182 | 10.1111/j.1432-1033.1995.tb20766.x | Eur J Biochem 1995 | abstract only | epmc/fe07d97c7357bb58.txt | AMACR |
| 16678169 | 10.1016/j.febslet.2006.04.054 | FEBS Lett 2006 | abstract only | epmc/afff22a4ca6788c1.txt | CRLS1 |
| 10521544 | 10.1093/glycob/9.10.1073 | Glycobiology 1999 | abstract only | epmc/72cbb0fc775188b5.txt | MAN1B1 |
| 7092807 | 10.1042/bj2010489 | Biochem J 1982 | abstract only | epmc/6d5ea99e473fecc5.txt | DSE |
| 17681178 | 10.1053/j.gastro.2007.06.005 | Gastroenterology 2007 | abstract only | epmc/ff43ccbc54e23c21.txt | ACSL5 |
| 15629448 | 10.1016/j.bbrc.2004.11.152 | Biochem Biophys Res Commun 2005 | abstract only | epmc/c7ed254d7da8de1c.txt | PADI4 |
| 9341199 | 10.1074/jbc.272.43.27456 | J Biol Chem 1997 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-14) and abstract | consensus_passages.md; epmc/47485e88c6299adc.txt | PPT2 |
| 10455175 | 10.1074/jbc.274.35.24973 | J Biol Chem 1999 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-7) and abstract | consensus_passages.md; epmc/4aec5d6444711a84.txt | PLA2G2D |
| 19501189 | 10.1016/j.bbalip.2009.05.008 | Biochim Biophys Acta 2009 | abstract only | epmc/4bdd05dc7d7b1df2.txt | PLA2G4C |
| 10405317 | 10.1006/bbrc.1999.0973 | Biochem Biophys Res Commun 1999 | abstract only | epmc/c192c8f0703b0a73.txt | NEU3 |
| 11298736 | 10.1046/j.1432-1327.2001.02069.x | Eur J Biochem 2001 | abstract only | epmc/e7ac75df3a0746bd.txt | NEU3 |
| 19038970 | 10.1074/jbc.m804292200 | J Biol Chem 2009 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-4) and abstract | consensus_passages.md; epmc/9b2da10c9b346326.txt | MTMR6 |
| 10446189 | 10.1074/jbc.274.34.24153 | J Biol Chem 1999 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-7) and abstract | consensus_passages.md; epmc/fbd3d97418148915.txt | HPSE |
| 10764835 | 10.1093/glycob/10.5.467 | Glycobiology 2000 | abstract only | epmc/0130282eb8efdf10.txt | HPSE |
| 12713442 | 10.1042/bj20030318 | Biochem J 2003 | abstract only | epmc/c02ac0b37b3ebaeb.txt | HPSE |
| 15848168 | 10.1016/j.febslet.2005.03.030 | FEBS Lett 2005 | abstract only | epmc/92ad62b441a4d9d4.txt | HPSE |
| 16115860 | 10.1074/jbc.m508930200 | J Biol Chem 2005 | Consensus passages (Crossref vor CC BY 4.0 from 2020-10-2) and abstract | consensus_passages.md; epmc/edadae4fd010a1b0.txt | MAN2B2 |
| 19722277 | 10.1002/pro.235 | Protein Sci 2009 | abstract only | epmc/b49b135feb8271d8.txt | MAN2B2 |
| 14613940 | 10.1074/jbc.m308381200 | J Biol Chem 2004 | abstract only | epmc/3b7f9a55f9f1b56b.txt | NEU2 |
| 18404504 | 10.1007/s11302-005-6217-x | Purinergic Signal 2005 | full text (Europe PMC fullTextXML PMC2096530) | epmc/14c50048c4817d04.txt | ENTPD2 |
| 36851825 | 10.1002/pro.4609 | Protein Sci 2023 | full text (Europe PMC fullTextXML PMC10031235) | epmc/d2736a3116791ca3.txt | PSAT1 |
| 18650437 | 10.1074/jbc.m804064200 | J Biol Chem 2008 | Consensus passages (Crossref vor CC BY 4.0 from 2020-12-22) and abstract | consensus_passages.md; epmc/639115e1042bb71e.txt | NFS1 |

209 works: 19 held as full text, 37 as Consensus passages with the abstract, 153 as abstract only or not fetched. The table is generated from the ledger and `works.jsonl`; where a row and this table disagree on how a work was read, the row is right.

## 7. The weakest point in this work, and the check that would overturn it

**The weakest point is that most of what I call "read" is an abstract or two retrieved passages, not the paper.** Of 105 `optimum_human` rows, 21 rest on full text, 37 on Consensus passages (a rendering that is not the version of record, returned by a query, with garbled symbols) and 47 on an abstract sentence. An abstract that says "pH optimum of 8.0" does not show the range tested, the buffer, the substrate, the temperature, or whether the protein assayed was the human one in every case; a passage search that returns nothing is weak evidence of absence (the six `unresolved_silent` rows lean on that). And the 81 `unresolved_closed` rows are the part of the set where assay-pH copying would hide, because a paper with no pH profile has no reason to mention pH in its abstract. So the headline 4/109 is an error rate among the rows easiest to confirm, and my outcome classes rest on thresholds of my own (0.25 pH; a contained peak counts as an optimum).

**The check that would overturn it**: full-text reading of a random sample of the 81 closed rows (the owner's library access or PDFs; 20 rows would bound the rate to roughly plus or minus 20 points) together with a full-text recheck of a random 20 of the 84 abstract-or-passage `optimum_human` rows. If the closed rows show assay conditions at a rate well above 4%, or the recheck finds abstract-level optima that are two-point comparisons or another species' enzyme, the figures in section 3.1 do not describe the set. A second, cheaper check: the word-for-word check of every quotation against its saved copy (an Opus step) has not been run on this ledger; the Consensus quotations in particular have no second rendering for most rows.

Not done by this pass: assay temperature and substrate were filled only where the sentence read gave them; isoform assignment for activities purified before cloning (ENPP2, NMRK1, AMACR, GBA2, DSE) rests on UniProt; no licence was verified; no quotation was machine-checked against its saved copy.


## 8. Checked on Opus, 28 December 2026 (this session, after the hand-back)

Runs: `run_5j1jx6a68m5jcgvnvhnvaaqcfy`, `run_vm5nvat2htwg2c4y96fhp8mapw`, `run_9z1dhq9m4psvmffcwzfbv054th`,
`run_4ghw5kjqxhpbyxf1sm1286r9b8`, `run_ar7248mkwe0fd4f1x5cn7fkr05`, `run_h4s56jshry5tfysv0v7psgggwc`,
`run_vvnjcteajxjeq533jfdfv2pwr6`.

**The ledger's counts reproduce.** 209 rows over 207 accessions; 117 `optimum_human` (105 this pass, 12 carried), 82
`unresolved_closed`, 6 `unresolved_silent`, 2 `different_value`, 1 `optimum_other_species`, 1
`edge_of_tested_range`. By how it was read: 22 rows FT, 40 CP, 134 AB and the rest mixed or BR, so **"read" means an
abstract for two rows in three**, which is the limit section 7 names.

**Each quotation was checked word for word against the saved copies**, which is the mechanical step the rule of 8
December 2026 puts on Opus. 139 rows carry a quotation; the result is now a column of the ledger,
`quotation_check`, so the state of each row travels with it:

| Result | Rows | What it means |
|---|---|---|
| `verbatim_in_saved_copy` | 119 | the sentence is in the saved copy, character for character after markup is stripped |
| `present_but_markup_differs` | 8 | the sentence is there and the quotation drops the source's markup: `MnCl<sub>2</sub>` written MnCl2, "figure 4 b" written 4B, the degree sign lost (B4GAT1, SULT1C4, AADAT, PLA2G15, HEXD, DAGLA, and NUDT10 and NUDT11, which share one sentence) |
| `partly_present_fragments_joined` | 5 | two parts of the source joined into one quotation with no ellipsis, or the quotation stops where the copy runs on (ACOD1, ALAD, GK, DHDDS, AGMAT); the parts are each in the copy |
| `rendered_from_brenda_table_cells` | 2 | CTSL and GNS quote BRENDA table cells rather than a sentence; the cells are in `brenda_ph_optimum_rows.csv` (CTSL value 5.5 at lit 753545; GNS "4.2 - 6" with "depending on substrate structure, overview") |
| `not_found_in_a_saved_copy` | 5 | **PRPS2, POLN, PLA2G2E (Consensus passages not saved), NTAN1 (the PubMed connector's text, which is not saved byte for byte) and AKR1D1 (the saved author manuscript words the passage differently)** |

So five rows, all of them `optimum_human`, rest on a quotation that cannot be checked against anything on this
machine. They are not shown to be wrong; their provenance is unverifiable as it stands, and the check that fixes it
is re-reading those five texts and saving them. A quotation whose markup differs is not a defect of substance, but
the two joined fragments should carry an ellipsis if they are ever quoted onward.

**The PubMed Central OAI-PMH route, which the pass asked the session to confirm.** `pmc.ncbi.nlm.nih.gov/robots.txt`,
read here on 28 December 2026, is "User-agent: *", "Crawl-delay: 1", then `Allow: /$`, `/about/`, `/articles/`,
`/sitemap/`, `/tools/`, `/pub/`, **`/api/`**, `/tagging-guidelines/`, then "Disallow: /". The OAI endpoint sits under
`/api/`, so **the route is admitted to every reader by the site's own file** and needs no exception of `CLAUDE.md`;
12 requests were made, well inside a one-second delay. The sentence the records carry - "This file is available for
text mining. It may also be used consistent with the principles of fair use under the copyright law." - **is a
text-mining notice and not an open licence**: it does not let another host serve the text, so it would not open the
Consensus route for these articles, and nothing of those manuscripts travels beyond the sentences quoted in this
record. The three rows read that way (SULT1C4, AKR1D1, AADAT) are marked in the ledger. The reading itself is of a
file the provider serves to any reader at a path it admits, which is what the project's reader is for.

**The Crossref entry owed from 28 December arrived**: `10.1074/jbc.m109.050062` (SRR), version of record CC BY 4.0
from 24 September 2020, saved as `crossref/1a73a2e6062009c6.txt`. Under the rule of 8 December 2026 the entry alone
verifies that work's licence. The two rows read before their entry was in hand (IMPA2, FPGT) have entries now, both
version-of-record CC BY 4.0, and both rows say what the order was.

**Not checked here**: whether each quotation supports the outcome its row records, which is a Fable step; the nine
"NUMBER NOT SEEN" rows; and the outcome thresholds of section 3, which are the pass's own and are stated there.
