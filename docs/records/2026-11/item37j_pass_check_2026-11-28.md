# Independent check of the item 37j `[P 14]` sourcing pass (pass of 27 November 2026; check of 28 November 2026, Fable)

Status: a record of the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026 for
amendment item 37j ([P 14]). Nothing in it is ruled; its questions are the owner's. The pass's and the check's saved
pages, the checked values table (`values.checked.csv`) and the check's progress log and working files are in
`data/raw/public_pages/fable_passes_2026-11-27/item37j/`, the check's own files in its `check_2026-11-28/` folder,
which git does not track; the relative paths below are relative to that folder (`../` is the pass's). The text is the
check's `check.md` as it wrote it, apart from the model's version name and the corrections marked "(corrected on
commit)". An independent quote check of 28 November 2026
(`data/raw/public_pages/fable_2026-11-28/quote_check_item37j_check.md`, with its progress log beside it) compared the
check's 69 quotations, the 194 row quotations it affirmed and its 6 bibliography entries with the saved copies. Each
is in the cited copy and section, no mismatch changes a value, the central finding (all 65 "ChEMBL deposit" pKa rows
cite Settimo et al. 2014 in their saved PubChem records) reproduces word for word, and every bibliography field agrees
with the PubMed transcription and the saved Europe PMC records. It found small faults, those in this text corrected on
commit: notation rewritten inside quotation marks in rows 24, 25 and 27-28; the pass's label shortened without an
ellipsis (section 1); the second-source wording given for all 122 pKa rows where 73 carry it (section 4); a
publisher-page 403 given for Pike 1983 that the log records for Mazoit 1999 (section 5); figures of the report's table
put in quotation marks as its words (section 3, items 6 and 9); and row 195's copies understated (six saved pages hold
the abstract). In the bibliography file, whose header is not carried into `docs/references.bib`: the header says
`man2019unbound` is reused with an addition to its note proposed here, but no addition is proposed and none was made,
and it names the check's pages for a record that is in the pass's; the capitalisation of two titles is left. Rows 28
and 44 of `values.checked.csv` still carry paths that commit 12b05b0 moved to `docs/generated/`. Not verifiable from
the saved copies: the refusals and errors of row 38, section 5 and the progress log, the PubMed connector's outputs
beyond the transcription, and which work behind a Lombardo 2018 value supplied the fu, which the table does not state.
The quote check reports the PubMed connector's notice as text addressed to an AI assistant, reported and not acted on.

Checked: `../report.md`, `../report.progress.md`, `../values.csv` (194 rows) and the saved copies under `../pages/`.
Written here: this file, `values.checked.csv` (the 194 rows with corrections applied and two added columns,
`check_verdict` and `check_change`), `bib_entries.bib` (six entries), `progress.md`, `scripts/` (the matching and
correction scripts) and `pages/` (every page this check read). Nothing of the pass and nothing in the repository was
edited. No measurement on a graph is involved; the drug list is the 222 drugs of
`configs/drug_administration_routes_v4.csv` (build v4), as the pass says, and v5 is not on this machine.
Literature quoted below was retrieved from PubMed and Europe PMC; DOIs are given with each paper.

## 1. Verdict in one paragraph

Every quotation in `values.csv` is in the saved copy it cites, verbatim, or (three rows without a saved copy) in the
abstract re-read here; every conversion from per cent bound to fraction unbound is right. **No value fails and none
is unverifiable.** What is wrong is around the values, mostly in the 122 machine-built pKa rows: (a) all 65 rows
called "ChEMBL deposit in PubChem (the record carries no primary reference in this heading)" (corrected on commit:
the check had dropped words of the pass's label without an ellipsis) do carry one in the saved PubChem record, the same
paper each time (Settimo et al. 2014), so they are one secondary compilation and not 65 unreferenced records; (b)
three pKa rows carry a wrong temperature and two a false "cosolvent" flag; (c) the "agreement" spans of five drugs
pooled numbers that are not pKa values; (d) "independent citing sources" is a count of citing handbooks, not of
independent measurements. Outside the pKa rows: two "second sources" are in fact the primary source of the value
the repository already holds (doxepin, maprotiline), one row says it has no saved page when it has three, and three
counts in the report do not reproduce. Four items the pass left open were closed by reading full texts or one more
source (section 5).

## 2. Verdict per row

Row numbers are line numbers of `values.csv` (header = line 1). The per-row verdict and the exact change are in
`values.checked.csv`; the table groups rows that share a verdict and its evidence.

| rows | what | verdict | evidence |
| --- | --- | --- | --- |
| 2-15 | fu from the US label, 14 drugs | **holds** | sentence found in the saved openFDA JSON under the set_id and effective date cited (script `scripts/match.py` and a per-set check); 1 - bound redone for each. Rows 4, 11, 14, 21 are a repackager's copy of the label (REMEDYREPACK, Bryant Ranch): same text, noted. |
| 16, 18 | carrier identity from the label (clomipramine albumin; zonisamide erythrocytes) | **holds** | verbatim in the saved label. |
| 17 | remifentanil, two-thirds of bound drug on AAG | **holds** | verbatim; Mylan's Ultiva label. |
| 19-23 | label fu for drugs that already had a Lombardo value | **holds** | verbatim; row 21 (citalopram 0.20): the 80% is for citalopram and its two demethylated metabolites together, noted. |
| 24 | propofol split in blood (Mazoit and Samii 1999) | **holds; completed** | no saved copy in the pass. Abstract re-read (Europe PMC, `pages/0b520aa82dfab41f.txt`) and full text read on PMC (`pages/1f4839923f49198c.html`): quotation verbatim. Temperature is **room temperature** ("Incubation was conducted at room temperature with a gentle agitation", Methods); pooled serum "HSA: 44.1 g l−1, α1-acid glycoprotein: 0.67 g l−1" (Results; corrected on commit from the check's "g l-1" and "alpha1"); the Discussion has "less than 2% binds to AAG" against the abstract's "less than 1.5%". The split is calculated from fitted parameters, not measured in whole blood. |
| 25 | propofol free fraction in blood 0.012 to 0.017 | **corrected** | value holds; temperature room temperature; the full text gives "1.2% at ... 2.80 μm (0.5 μg ml−1) to 1.7% at 89.8 μm (16 μg ml−1)" (corrected on commit: the check had rewritten the units inside the quotation marks) where the abstract says up to 179 µM (32 µg/ml): the paper disagrees with itself, recorded. |
| 26 | clozapine "hardly bound to HSA" (Zhou and Li 2004) | **holds** | no saved copy in the pass; abstract re-read, `pages/22c1a52b8136a25e.txt`, verbatim. Abstract only. |
| 27, 28 | clozapine AAG and fu 0.0165 / 0.0122 (Man 2019) | **holds; completed** | verbatim in the saved abstract; full text read (Europe PMC, CC BY-NC 4.0, `pages/be3de85f99161e94.txt`): "ultra-centrifugation took place at 2500 rpm (559×g) at 25 °C for 30 minutes" (the × corrected on commit from the check's "559x g") on Centrifree YM-30 filters, EDTA plasma, so **ultrafiltration at 25 °C**, which the row had as "not stated". Means recomputed from Table 1: 1.648% (n = 20), 1.225% (n = 6). The 0.055 it disagrees with is Schaber 1998 (equilibrium dialysis, serum, 15 patients, "clozapine 5.5%", `pages/d4d0a8be45e8a3ed.txt`, abstract), confirmed as Lombardo's reference in the refetched table. Factors 1.8 and 3.3 redone. |
| 29 | clozapine AAG (Beex-Oosterhuis 2025) | **holds** | verbatim; a 2025 journal article, not a preprint. |
| 30 | clozapine 31% (AAG) and 73% (bovine albumin) in isolation (Banis 2017) | **holds; completed** | verbatim; full text read (CC BY, `pages/b8ab5106d6590bc0.txt`): human AAG 15 µM, BSA 660 µM in PBS, "1 h at room temperature", "30.5% and 72.7%". Not a share, as the pass says. |
| 31 | amitriptyline AAG 49, lipoproteins 40, albumin 11 (Brinkschulte 1980) | **holds** | verbatim; 49 + 40 + 11 = 100. Abstract only. |
| 32 | nortriptyline AAG 31, lipoproteins 52, albumin about 17 | **holds** (the 17 is arithmetic, 100 - 31 - 52, with no quotation, as the row itself says) | verbatim for 31 and 52. |
| 33-35 | Pike and Skuterud 1982 (isolated percents; fu ranges at 37 °C) | **holds** | verbatim. Lombardo's values (0.07, 0.12, citing Nyberg and Martensson 1984) now compared: 0.07 inside 0.035-0.086; 0.12 just above 0.054-0.113. |
| 36, 37 | doxepin fu 0.204 and carriers (Virtanen 1982) | **holds**, with a correction to the report | verbatim. Lombardo's doxepin 0.2 cites this same paper, so the row is the primary of the value already held; the labels (80% and 76%, both found in `../pages/5282d5990e590813.txt`) are the second source. |
| 38 | Pike 1983, protein-deficient sera | **holds** | verbatim. Full text not readable: PMC's page answered with a check that the visitor is human (a refusal), Europe PMC's XML service 500. |
| 39, 40 | clomipramine and thioridazine AAG (Nyberg and Martensson 1984, 1982) | **holds** | verbatim; second-source sentences (Eap 1988, Abramson 1982) are in the saved pages. |
| 41 | phenothiazines (Verbeeck 1983) | **corrected** | verbatim. "trifluoperazine: none found" is closed: Miyoshi 1992 (PMID 1279650, the paper C7 and C12 already use) names trifluoperazine among the phenothiazines acting on the dicumarol-AGP complex (`pages/067a03e87769a95d.txt`), a second laboratory for AAG only. |
| 42 | hydroxyzine (Martinez-Gomez 2007) | **holds**, single source | verbatim; a PubMed query here returned only the same laboratory's two papers. |
| 43 | meperidine AAG and albumin (Julius 1989) | **holds** | verbatim; Nation 1981 and Verbeeck 1984 sentences in the saved page. |
| 44 | meperidine fu 0.367, parturients (Nation 1981) | **corrected** (citation completed: 29(4):472-479, doi 10.1038/clpt.1981.65) | verbatim; 1 - 0.633. Lombardo 0.42. |
| 45, 46 | dexmedetomidine, clonidine, lofexidine (Yamasaki 2024; Woolfork 2021) | **holds** | verbatim (the `<sup>` markup differs only). |
| 47, 48 | maprotiline fu 0.105 and carriers (Lynn 1981) | 47 **corrected**, 48 holds | verbatim. Lombardo's maprotiline 0.11 cites this same paper: single source, not "a value to compare". |
| 49-66 | EMA product information, 18 rows | **holds** | each sentence found in the saved PDF with pdftotext; arithmetic redone (tasimelteon 0.099-0.114, cariprazine 0.03-0.04, opicapone 0.001). Each is the sponsor's text; the pass already counts label plus EMA as one source. |
| 67-188 (122 rows) | pKa lines under PubChem "Dissociation Constants" | **value holds in all 122**; 65 **corrected** for source, 4 **corrected** for temperature or flag, 28 with agreement, source count or value field corrected, 25 unchanged | every quotation is a line of the saved page of the right CID (`scripts/pka.py`); 57 HSDB references match. Corrections in section 3. |
| 189, 190 | thioridazine in blood (Dinovo 1984) | 189 **holds as quoted but is not a plasma fu**; 190 holds | verbatim. 0.7% is of drug in whole blood; the plasma fraction is 0.7/41.7 = 0.017 (arithmetic). |
| 191 | flurazepam 0.172 (Miller 1988) | **holds**, single source | verbatim; abstract. |
| 192 | vigabatrin 1.0 (Rey 1992; Bachmann 1996) | **holds** | both sentences in the saved page; neither is a measurement, as the row says. |
| 193, 194 | disulfiram 0.039, albumin (Johansson 1990) | **holds**, single source | verbatim; 1 - 0.961. |
| 195 | AAG by displacement (Ferry 1986) | **corrected** (provenance) | the row says "no saved page"; the abstract is in `../pages/09935003e1ec1165.txt` and five more (`7eff867bd737fc27`, `c1942442085c3e29`, `d864aa50e24a7d50`, `ed8d587507dca65d`, `fb862339e98f2a57`; corrected on commit from "two more"), verbatim. |

Counts: 86 unchanged; 9 corrected in a value-bearing field (rows 25, 41, 44, 47, 69, 103, 143, 185, 195); 65 pKa rows
corrected for their source; 28 pKa rows with agreement, source count or the value field corrected; 4 completed from a
full text; 2 hold with a caveat (32, 189). Fails: 0. Unverifiable: 0.

## 3. Corrections

1. **The 65 ChEMBL pKa rows have a reference, and it is one paper.** In every saved PubChem record the ChEMBL line's
   `ExtendedReference` reads "Comparison of the accuracy of experimental and predicted pKa values of basic and acidic
   compounds. Pharm Res. 2014; 31(4):1082-95. DOI:10.1007/s11095-013-1232-z. PMID:24249037" (Settimo, Bellman,
   Knegtel), and its `Name` is "Basic pKa" or "Acidic pKa". The pass's builder (`../work/rows_pka.py`) kept neither.
   The abstract (PubMed and Europe PMC, `pages/50d48f8142d2a68e.txt`): "Four literature pKa datasets were checked
   for errors and pKa values assigned unambiguously to a single acidic and/or basic ionisation centre." So: peer
   reviewed, secondary, temperature and ionic strength not in the record, full text closed. The report's sentence
   "ChEMBL lines carry no primary reference in this heading" is wrong, and several lines for one drug (four for
   amitriptyline, chlorpromazine, desipramine, haloperidol) are one citing work.
2. **Temperature column.** Row 69 (alfentanil) "4 °C" is the tail of "mp 138.4 °C": not stated. Row 103 (clonidine)
   "20 °C" is the solubility's temperature: not stated. Row 143 (meperidine, Kaufmann 1975) is two values, 8.68 at
   20 °C and 8.50 at 30 °C (the row had 20 °C only); that pair is a measured slope of -0.018 per degree.
3. **Cosolvent flag.** Rows 69 and 185 (alfentanil, valproate) were flagged "Measured in a cosolvent" because the
   line lists solubilities in ethanol and methanol. Removed. Row 182 (trazodone, "50 percent ethanol") is right.
4. **Value field.** Rows 69, 103, 145, 156, 185 and others held the whole free-text line as the value; the constant
   is now parsed by hand (e.g. row 103 "pKa 8.2").
5. **Agreement spans.** "span 1.00 to 25.00" (clonidine), "1.00 to 20.00" (meperidine), "0.70 to 14.00" (caffeine),
   "1.00 to 12.67" (pentobarbital), "6.50 to 7.40" (alfentanil) pooled solubilities, pH values and different
   constants. Rewritten by hand for 19 drugs. The report's own list of disagreements (fentanyl, procaine, trazodone,
   amitriptyline, meperidine 7.7 to 8.7, retigabine, alfentanil) is right.
6. **"Two or more independent citing sources (17 drugs)".** The 17 is reproduced as a count of citing works, but
   caffeine's three lines are three different constants and retigabine's two are probably two groups, so 15 drugs
   have two citing works for one constant; and every citing work is a handbook or compilation (Merck Index,
   Remington, LOGKOW, Settimo), so independence of the underlying measurements is not shown. The report table's 69 drugs, 52 of them single-source,
   reproduce (corrected on commit: the check put its summary of the table's cells in quotation marks); 89 answered, 104 without the heading, 122 rows all reproduce.
7. **Second sources that are the same source.** Lombardo 2018's doxepin 0.2 cites Virtanen 1982 and its maprotiline
   0.11 cites Lynn 1981 (read in the refetched table, `../work/x/lombardo.xlsx`). Rows 36 and 47 are therefore the
   primary of the value the repository already takes from Lombardo. For doxepin the labels remain a second source;
   maprotiline is single source.
8. **Provenance.** Rows 24-26 had no saved copy (now saved here); row 195 has one though it says not.
9. **Counts in the report that do not reproduce.** (a) Section 3.1, "For 10 of the label values the EMA product
   information prints the same sponsor's figure": `values.csv` holds an EMA row for 7 of the 14 (cariprazine,
   esketamine, eslicarbazepine, ganaxolone, lurasidone, pregabalin, atogepant). (b) Section 4, carrier identity, of
   which one source 10 (the report's figure, not its words; corrected on commit): by the report's own table 12 drugs are single source (trifluoperazine, hydroxyzine,
   clonidine, lofexidine, daridorexant, cannabidiol, disulfiram, propofol, trazodone, amoxapine, bupropion,
   zonisamide); after this check 10 (trifluoperazine and propofol gained a second laboratory). (c) The table's 19 sourced, 17
   single, reproduces (the report's figures, not its words; corrected on commit). The carrier file check reproduces: none of the 20 drugs has a row in
   `configs/drug_plasma_carriers_v4.csv`; amitriptyline and chlorpromazine have "orosomucoid", nortriptyline none.

## 4. Peer review, second sources, and fit to the sub-item

**Peer review.** Every paper cited is a journal article indexed in PubMed; none is a preprint, so the 18-month rule
excludes nothing. Not peer-reviewed papers, by class: the US labels and EMA product information (manufacturer text
before a regulator, the evidence class ruling C21 gives an interview form); the handbooks HSDB cites, which ruling
I1 accepts by name (Merck Index, AHFS, Remington, LOGKOW). **Outside I1's named list and flagged for the owner:**
row 87, caffeine 14.0, cites a Sigma-Aldrich product page; row 141, melatonin, cites a doctoral thesis (Romsing,
Uppsala) and does not say whether its values are measured; rows 169 and 188 cite the Physicians' Desk Reference and
row 187 DailyMed, which are label text; rows 88, 129, 155 and 172 cite Lange's Handbook, the CRC Handbook and Ullmann's Encyclopedia, and row 96 the Hansch and Leo Medchem compilation, handbooks of the same kind as I1's but not named in it.
**Calculated, not measured** (the pass flags both): midazolam 5.5, oxazepam 1.55 and 10.9.

**Second sources (hand-curated rows).** The pass names its second source or the routes tried in every hand-built
row. After this check: fu, 17 of the 19 new values still rest on one source (labels and EMA text are one sponsor);
carrier identity, 10 drugs single source; share, all four usable shares single source (propofol's identity now has a
second laboratory, Altmayer 1995, but the 50/48 split does not). Of the 122 pKa rows, 73 say "no second source tried in
this pass beyond PubChem" and 49 give a count of "independent citing source(s) in this record set" (corrected on
commit: the check gave the first wording for all 122): true, and it means the rule's second source is still owed for the 54 drugs with one
citing work.

**Does each value answer 37j?** 37j asks for a measured human fu on the drug node, with the temperature recorded
(`[R 3]`); a carrier identity; a share by the rule's ranks; and a pKa "corrected to body temperature, a direct 37
degrees C measurement first ... at plasma ionic strength".
- Species: all human, except Banis 2017's albumin (bovine), which the pass already refuses as a share.
- fu: the label and EMA values state no temperature or method. Stated temperatures: 37 °C for Pike 1982,
  Virtanen 1982, Lynn 1981; **25 °C for Man 2019 and room temperature for Mazoit 1999** (both found here, both
  bearing on `[R 3]`). Three values are not the node's plasma fu: propofol (blood), thioridazine (blood; 0.017 in
  plasma by arithmetic), meperidine (parturients; the pass marks it history). Cariprazine's US range covers
  metabolites; citalopram's 0.20 likewise. Eslicarbazepine and oxybate are limits.
- Share: none of the four is a whole-plasma two-protein split of the kind C13 or C15 hold. Propofol and
  thioridazine are blood splits with red cells; amitriptyline and nortriptyline are calculated from isolated
  proteins (the lower weight) **and put 40 and 52 per cent on lipoproteins, a carrier 37j's sets do not name**. None
  is rescaled to AAG 0.75 g/L and albumin 42.5 g/L (C17), and for none is the fatty-acid state of the albumin known
  (C16). Mazoit's serum was albumin 44.1 g/L and AAG 0.67 g/L, so its rescaling inputs now exist.
- pKa: no line is a 37 °C measurement and none states ionic strength; 10 lines state a temperature (15 to 40 °C).
  The group-shift correction of section 16 therefore applies to every one. The ChEMBL lines cannot be assigned a
  temperature at all without Settimo's full text or its four source datasets.
- **Needed and not found by the pass:** fu for 40 drugs; a carrier for 16 heavily bound drugs; any share beyond the
  four; a pKa for the four drugs the rulings name (rasagiline, azidocillin, sulfamethoxydiazine, melphalan's amine)
  and for the 29 drugs with no CID; any 37 °C constant; and the reconciliation with the six lost reports of 18 and
  19 November.

**Source-rule observations.** The saved PubChem pages necessarily contain the DrugBank-deposited lines (63) and the
IUPAC table pointers (23), because the heading is served whole; the pass used neither and its builder skipped the
one HSDB line that cites DrugBank (alfentanil 7.5). Whether holding those lines in a saved page is "unread" under
I1 is the owner's to say. Each PubChem page's record states the robots answer and the ruling it was read under.

## 5. The pass's remaining items: closed here, and still open

Closed by this check:
1. **Mazoit and Samii 1999, temperature and method** (report 5.2): room temperature, 1 hour, co-binding with
   erythrocytes and dextran-coated charcoal, pooled serum composition given. [doi 10.1046/j.1365-2125.1999.00860.x](https://doi.org/10.1046/j.1365-2125.1999.00860.x)
2. **Man 2019, separation method and temperature**: ultrafiltration at 25 °C. [doi 10.1007/s40262-019-00744-6](https://doi.org/10.1007/s40262-019-00744-6)
3. **Banis 2017**: protein concentrations and room temperature; confirms it is not a share. [doi 10.3390/ph10030069](https://doi.org/10.3390/ph10030069)
4. **Second laboratories**: propofol's carriers (Altmayer 1995, PMID 8595056, no DOI) and trifluoperazine's AAG
   (Miyoshi 1992, [doi 10.1023/a:1015880327911](https://doi.org/10.1023/a:1015880327911)); the primary of clozapine's 0.055 (Schaber 1998,
   [doi 10.1046/j.1365-2125.1998.00822.x](https://doi.org/10.1046/j.1365-2125.1998.00822.x)); the reference behind the ChEMBL lines (Settimo 2014,
   [doi 10.1007/s11095-013-1232-z](https://doi.org/10.1007/s11095-013-1232-z)).

Still open, for a further pass:
- Pike 1983 (PMC1427992) sizes of the reductions: PMC refused (human check), Europe PMC XML 500 (corrected on commit:
  the check also listed a publisher-page 403, which its log records for Mazoit 1999, not for Pike). A library copy or the owner opening the PMC page is the route.
- Schaber 1998 full text (PMC1873700, free) for the dialysis temperature, which decides how much of clozapine's
  three-way disagreement is method.
- Settimo 2014 full text or supplement (closed) for the primary source and temperature of each ChEMBL line.
- Closed full texts as the pass lists them (Brinkschulte 1980, Nyberg 1982 and 1984, Verbeeck 1983, Virtanen 1982,
  Woolfork 2021, Yamasaki 2024, Julius 1989, Johansson 1990, Dinovo 1984, Miller 1988).
- A plasma fu for thioridazine from a direct measurement (one Europe PMC and one PubMed query here found none).
- Everything in report section 5 items 1, 4, 5, 6, 7 unchanged.

For the owner:
- Whether lipoproteins join a carrier set (amitriptyline 40, nortriptyline 52 per cent in Brinkschulte's estimate).
- Whether a blood split with red cells (propofol 50/48, thioridazine 59/41) enters as a "published split" and how
  the red-cell edge is confined to its compartment.
- Clozapine: 0.0165 (ultrafiltration, 25 °C), 0.03 (label), 0.055 (equilibrium dialysis); and clomipramine's
  carrier (label albumin against two laboratories' AAG). Not settled by the pass or here.
- Whether pKa lines citing a supplier page, a thesis, the PDR or DailyMed count under I1, and whether a
  compilation (Settimo via ChEMBL) counts as one source by itself or only by the datasets it compiled.
- `[R 3]` now has two more room-temperature fu measurements beside sertraline's (Man 2019, Mazoit 1999).
