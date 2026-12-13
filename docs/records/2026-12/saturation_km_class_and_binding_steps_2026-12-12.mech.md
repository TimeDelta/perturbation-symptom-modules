# Mechanical check, round 1, of `saturation_km_class_and_binding_steps_2026-12-12.md` (pass SAT-C)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)). What was checked: (a) each cited work exists; (b) each quotation is word for word in the saved source it is
cited from, or in a second rendering of it; (c) each line, section, table, file, symbol and decision reference points
where it says. **Whether a source supports what it is cited for was not judged**; that is the substance check, on
Fable. The record, its progress log and the three scripts beside it were not edited, and nothing was committed. Only
this file and its progress log (`saturation_km_class_and_binding_steps_2026-12-12.mech.progress.md`) were written in
the repository. Source text was not printed to the transcript: quotations were compared by script and are reported
by number and record line only.

Checked: the record as it stood at 18:25 UTC on 12 December 2026 (489 lines, 52,783 bytes), its progress log (29
steps), and the three scripts with their outputs (`_collectri_mutual_repression`, `_derivation_checks`, `_e_error`).
Tools and outputs are in the scratchpad
(`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/satc_mech_tools/`):
`extract_quotes.py` and `quotes.json` (49 quoted fragments), `build_texts.py` and `texts/`, `check_quotes.py`,
`diag2.py`, `meta.py`, `check_sidecars.py`, and the three reruns (`collectri_rerun.txt`, `e_error_rerun.txt`,
`deriv_rerun.txt`). Pages fetched by this check, through `experiments/read_public_page.py` of this worktree, are in
`satc_mech_pages/` beside it, each with its sidecar:

| File | Address | Time (UTC) |
|---|---|---|
| `bf1366bf5673b5f8.txt` | Europe PMC search, core records for 28 PMIDs | 18:50:15 |
| `76f09053c187af89.txt` | Europe PMC search, four DOIs and titles | 18:51:02 |
| `f21cf7b7c56a46e5.txt` | Europe PMC full text, PMC13499265 (Veitia and Birchler 2026) | 18:58:57 |
| `485de2e856e0d4f9.txt` | OpenAlex, work W1496978645 (Purich and Fromm 1971) | 18:59:40 |
| `872c781ff3f9f1e6.txt` | NCBI BioC, PMC2754216 (Bennett et al. 2009) | 19:01:12 |

Europe PMC's full-text service answered HTTP 500 for PMC2754216 at about 18:58 and at 19:00:48. That is transient
by the standing rule, not a refusal; the address stays on the retry list, and the BioC rendering stood in as the
second rendering. The PubMed connector's identifier converter was called three times. It returns identifiers only.

## 1. Summary

**Blocking (2).**

- **B1. Lines 214 and 322 assign ATP and NAD+ to `cofactor_edges.py` and `cosubstrate_of`. The code does
  not.** Line 214's row reads "`cosubstrate_of` carrier metabolite -> reaction (`cofactor_edges.py`) | a currency
  pair member (ATP, NAD+) supplying a reaction". It concludes "the sources find these sites saturated (3.4), so e is
  small". Line 322 says of ATP and NAD+: "the build treats them as currency pairs with no depletion edge
  (`cofactor_edges.py`)". `mechanistic_pathway_learning/graph/cofactor_edges.py` says the opposite (docstring lines
  6-8): "carriers are not currency". Its carrier list (`DEFAULT_CARRIER_METABOLITE_NAMES`, lines 48-62) holds the
  biopterins, quinones, cytochromes, thioredoxins, ferredoxins, ascorbate, lipoamide, ACP, B6 and the folate carriers.
  Its recurring-pair clause skips currency metabolites (lines 124-129, `if not is_currency[...]`). ATP and NAD+ are
  currency metabolites of `tag_currency_metabolites.py`, whose name list is at lines 50-51 and whose docstring (lines
  3-8) says they are "removed from path-based features and message passing". So in the code a `cosubstrate_of` edge
  carries a biopterin, a quinone, B6, a folate and the like, not ATP or NAD+. Fix: cite `tag_currency_metabolites.py`
  for ATP and NAD+ at line 322. Give the `cosubstrate_of` row of line 214 the code's carriers. Whether the
  saturation reading of section 3.4 then still applies to that row is for the substance check.
- **B2. Short answer 4 (lines 36-43) contradicts the section it cites (4.2) on three relations.** Item 4 puts
  `product_opposes` under "No binding at all" and `g_alpha_regulates_effector` under "Several steps in series". It
  also puts "the redox pool relations" under "No binding at all". The table of section 4.2 classes
  `product_opposes` as **one** (line 233: "where the enzyme binds its product: the reverse Km"),
  `g_alpha_regulates_effector` as **one** binding step in principle (line 225), and `redox_capacity` as **one**
  (line 238). The Readings (lines 242-244) count `redox_capacity` and `product_opposes` among the binding steps, and
  so does owner question 5 (i) (lines 408-409). The same Readings say note (3) of 9.81 holds "with five additions".
  But the table classes two further relations as one step that note (3) does not name: `sequesters` (line 219) and
  `g_alpha_regulates_effector`. Item 4 also leaves out `oxidatively_modifies` (none, line 221) and protein-protein
  `binds` (one, two-sided, line 222). It lists the ligand edge into an activation node as one step, where line 217
  makes the ligand-gated channel case "series". Fix: make item 4 follow the table, or the table follow item 4, and
  recount the additions to note (3).

**Non-blocking (10).**

- **N1. Line 235, `driving_force` "pool or potential -> pore reaction": the code runs the other way.**
  `reactome_import.py` adds `driving_force` from an ion pool to the membrane potential node (`add_edge(pool,
  MEMBRANE_POTENTIAL_NODE, "driving_force", ...)`, lines 535 and 542). It also adds one from a conductive pore
  reaction to the membrane potential node (line 830). The edge into a pore reaction is `voltage_gates` (line 871),
  which line 236 gives correctly. Fix the direction. The class "none" is the substance check's.
- **N2. Line 3, "part (c) of the plan in decision 9.167": row 9.167 holds no lettered parts.** Its **Owed** list names
  one engineering task and three Fable passes. The third is "whether a class median predicts Km well enough to stand
  in, and which edges are single binding steps", which is this pass. The lettering seems to be the queue's. (The
  sibling record SAT-B says "part (b)" the same way.) Suggest "the third Fable pass owed under 9.167 (1)", or name
  the queue that letters them.
- **N3. Line 389, "Two are named in rows above as unread in full text: Schneider et al. 2013 (PMC3894357) and Lagrange
  et al. 2018 (PMC6138284)": Lagrange is named in no row above.** Line 389 is its first mention, and the only other
  is line 423. Schneider is named at line 265. Fix: name only Schneider there, or say where Lagrange would have been
  used.
- **N4. Q46, line 421, "near the floor" stands in quotation marks but is not the question's wording.** The
  settle-point record (line 743) and its check (line 714) read "near their floor". Fix the word, or drop the
  quotation marks.
- **N5. Lines 11 and 337: two paths do not resolve in this worktree.** `data/processed` does not exist, here or in
  the main checkout (`/home/user/perturbation-symptom-modules/data/`). It is absent, not empty, though the
  conclusion, no v5 graph on this machine, holds. `data/raw/omnipath/collectri_interactions.tsv` is not in this
  worktree, which has no `data/raw`. It is in the main checkout. Its SHA-256 there is the record's 17047c17..., and
  it equals the CollecTRI input of `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md` (line 37). The
  script's saved output already prints the absolute path. Suggest saying the path is the main checkout's.
- **N6. Identifiers that exist and are not given, and fields marked "from memory" that are now confirmed** (Europe
  PMC's MEDLINE records; for the four DOIs the PubMed converter found no PMID, and Europe PMC did):
  - Arriza et al. 1994: PMID 7521911, PMC6577102.
  - Verdoorn 1994: PMID 8145733; Mol Pharmacol 45(3):475-480 (confirmed). The DOI the record gives is on this record.
  - Kapoor et al. 1989: PMID 2723662; J Neurochem 53(1):37-44 (confirmed).
  - Purich and Fromm 1971: PMID 5578903; J Biol Chem 246(11):3456-3463 (confirmed). Europe PMC holds no abstract
    for it.
  - Schneider et al.: J Biol Chem 289(3):1815-1824 (confirmed), e-published 2013-12-04.
  - Domingo et al. 2026: PMID 41532405, PMC12803512, eLife 13:RP100555, first published 2026-01-14. Europe PMC
    lists its DOI as 10.7554/elife.100555. The record's 10.7554/elife.100555.3 is the version-3 DOI, which neither
    index lists as such.
  - Veitia and Birchler 2026: PMID 42631548, PMC13499265, FASEB J 40(16):e72232.
  - Blazey et al. 2025: PMID 40590838, PMC12213540, J Cereb Blood Flow Metab 45(12):2342-2359.

  Line 473 says "PubMed's abstract exists for all but the two 2026 papers and may for those". Europe PMC's MEDLINE
  records hold abstracts for both 2026 papers. Purich and Fromm 1971 is the work without one.
- **N7. Year conventions differ between the text and section 8.** The text cites Keramidas and Harrison **2009** (line
  272) and Schneider et al. **2013** (lines 265, 388, 423), the online years. Section 8 gives 2010 and 2014, the
  years of the issue. For Mortensen et al. 2012, Europe PMC's journal year is **2011** (`dateOfPublication` "2011
  Jan"), with e-publication on 2012-01-20, volume 6. The bibliography step should take one convention from PubMed's
  record.
- **N8. Four quotations differ from their source in typography only; no word differs.** Q6 (line 66, Kroll) and Q34
  (line 271, Mortensen) have a hyphen where the source has a dash. Q12 (line 69, Park) writes a subscript in
  underscore notation ("K_m"). Q8 (line 67, ENKIE) matches only with the source's subscript tags rendered as spaces
  ("K M", "k cat" for subscripted K and k). Q9 against the BioC rendering differs in the same notation. Suggest
  writing the subscripts one way throughout (for example "KM", "kcat"), or leaving them as they are.
- **N9. Provenance of three saved files is thinner than line 431 says** ("each with address, time and SHA-256"). The
  Sulzer connector output `PMC4850498_PMC2094104_pubmed_tool.json` has no sidecar (its SHA-256 is now
  93a9a42f4e4fcc64...). The Bennett excerpt and the excerpts file name their source and time inline, without a
  SHA-256. The excerpts file's headers say "Saved ~18:25 UTC" and "Added ~18:35 UTC", yet the file was last modified
  at 18:17 UTC. Its SHA-256 is now f5ecb3c720bd5b0f.... The step-18 hash the record gives (7b8ff9b6..., line 433)
  cannot be checked now. Suggest a sidecar for the Sulzer file and the current hash of the excerpts file.
- **N10. Progress log only: step 4 says v0.4 "holds 8 relation types only", and step 20 and the record (line 14) say
  three.** Both are right about different things. `data/releases/v0.4/graph/relation_types.json` lists 8 types,
  while `edges.parquet` holds 94,786 edges of 3 types (product_of 36,051, substrate_of 34,791, catalyzed_by 23,944),
  all of sign +1. The record's sentence is correct.

## 2. (a) Cited works

All 27 works of section 8 exist. Every identifier the record gives resolves to the work it names, in the PubMed
converter (20 PMIDs; PMCIDs and DOIs where the converter holds them) and in Europe PMC's core records. Authors,
journal, year, volume and pages agree with the record, with the exceptions in N6 and N7.

| Work (record line) | PMID | PMCID | DOI | Result |
|---|---|---|---|---|
| Kroll et al. 2021 (439) | 34665809 | PMC8525774 | 10.1371/journal.pbio.3001402 | agrees |
| Gollub et al. 2024, ENKIE (440) | 39495107 | PMC11588206 | 10.1093/bioinformatics/btae652 | agrees; 40(11):btae652 |
| Dourado et al. 2021 (441) | 34699521 | PMC8547704 | 10.1371/journal.pbio.3001416 | agrees |
| Park et al. 2016 (442) | 27159581 | PMC4912430 | 10.1038/nchembio.2077 | agrees; 12(7):482-489 |
| Bennett et al. 2009 (443) | 19561621 | PMC2754216 | 10.1038/nchembio.186 | agrees; 5(8):593-599 |
| Mortensen, Patel, Smart 2012 (444) | 22319471 | PMC3262152 | 10.3389/fncel.2012.00001 | agrees; year, N7 |
| Keramidas, Harrison 2010 (445) | 20038526 | PMC2806416 | 10.1085/jgp.200910317 | agrees; 135(1):59-75 |
| Buchwald 2019 (446) | 31244653 | PMC6580154 | 10.3389/fphar.2019.00605 | agrees |
| Sulzer, Cragg, Rice 2016 (447) | 27141430 | PMC4850498 | 10.1016/j.baga.2016.02.001 | agrees; 6(3):123-148 |
| Bar-Even et al. 2011 (453) | 21506553 | none | 10.1021/bi2002289 | agrees; 50(21):4402-4410 |
| Borger, Liebermeister, Klipp 2006 (454) | 17503358 | none | none | agrees; 17(1):80-87 |
| Huang, Ferrell 1996 (455) | 8816754 | PMC38339 | 10.1073/pnas.93.19.10078 | agrees |
| Goldbeter, Koshland 1981 (456) | 6947258 | PMC349147 | 10.1073/pnas.78.11.6840 | agrees |
| Black, Leff 1983 (457) | 6141562 | none | 10.1098/rspb.1983.0093 | agrees |
| Estrada et al. 2016 (458) | 27368104 | PMC4930556 | 10.1016/j.cell.2016.06.012 | agrees |
| Hoppe et al. 2016 (459) | 27411635 | none | 10.1038/nature18320 | agrees |
| Wu et al. 2001 (460) | 11716947 | none | 10.1016/s0165-0270(01)00459-9 | agrees; authors agree |
| Herman, Jahr 2007 (461) | 17804634 | PMC2670936 | 10.1523/JNEUROSCI.3009-07.2007 | agrees |
| Arriza et al. 1994 (462) | 7521911 (not given) | PMC6577102 (not given) | 10.1523/jneurosci.14-09-05559.1994 | agrees; N6 |
| Schneider et al. 2014 (463) | 24307171 | PMC3894357 | 10.1074/jbc.M113.517177 | agrees; fields confirmed, N6 |
| Levy, Warr, Attwell 1998 (464) | 9822723 | PMC6793325 | 10.1523/JNEUROSCI.18-23-09620.1998 | agrees |
| Verdoorn 1994 (465) | 8145733 (not given) | none | 10.1016/s0026-895x(25)10020-5 | agrees; fields confirmed, N6 |
| Domingo et al. 2026 (466) | 41532405 (not given) | PMC12803512 | see N6 | exists; DOI form, N6 |
| Veitia, Birchler 2026 (467) | 42631548 (not given) | PMC13499265 | 10.1096/fj.202603153r | agrees |
| Blazey et al. 2025 (468) | 40590838 (not given) | PMC12213540 | 10.1177/0271678x251329714 | agrees |
| Kapoor et al. 1989 (469) | 2723662 (not given) | none | 10.1111/j.1471-4159.1989.tb07292.x | agrees; fields confirmed, N6 |
| Purich, Fromm 1971 (470) | 5578903 (not given) | none | 10.1016/s0021-9258(18)62152-0 | agrees; fields confirmed, N6 |

Works cited by identifier outside section 8 (lines 388-391), all of which exist under the names the record gives:

- Simpson IA, Carruthers A, Vannucci SJ 2007, PMC2094104: PMID 17579656, J Cereb Blood Flow Metab 27(11):1766-91.
- Ferrell JE, Ha SH, Trends Biochem Sci 2014. PMC4214216 is PMID 25240485 (39:496-503), PMC4435807 is PMID 25440716
  (39:556-569) and PMC4254632 is PMID 25456048 (39:612-618).
- Lagrange AH, Hu N, Macdonald RL 2018, PMC6138284: PMID 30019335, J Physiol 596(18):4475-95. Europe PMC's MEDLINE
  record lists no PMCID, but the PubMed converter gives PMC6138284.

BioNumbers BNID 111413 (line 453) resolves: the saved page's address is `bionumber.aspx?id=111413`, and the page names
Bar-Even, PMID 21506553 or its DOI, and p. 4403.

## 3. (b) Quotations

There are 49 double-quoted fragments. Of these, 44 quote a source, two quote the repository (Q45, Q46), one quotes
the record itself (Q49), and two are labels (Q30 "MM", line 207; Q47 "Excerpts file", line 432). The comparison
normalises whitespace and splits a quotation at "..." into segments, which must appear in order. "Typographic" means
a match only after a dash, subscript-notation or spacing normalisation (N8). All 44 source quotations are in their
saved source.

| Q | Line | Saved source | Result | Second rendering |
|---|---|---|---|---|
| 1 | 64 | BioNumbers page `967d89ae...html` | exact | none: the version of record is not open (record section 6, item 2) |
| 2, 3, 4 | 64 | excerpts file, Bar-Even abstract | exact | Europe PMC MEDLINE abstract: exact |
| 5 | 65 | excerpts file, Borger abstract | exact (2 segments) | Europe PMC abstract: exact |
| 6 | 66 | Kroll `65a1dbc2...txt` | typographic (dash) | not needed |
| 7 | 66 | Kroll | exact | not needed |
| 8 | 67 | ENKIE `cc6053a1...txt` | typographic (subscripts as spaces; 2 segments) | not needed |
| 9 | 68 | Bennett excerpt file | exact | BioC (this check): typographic (subscript notation) |
| 10, 11 | 68 | Bennett excerpt file | exact | BioC: exact |
| 12 | 69 | Park connector output `7f2f178e...json` | typographic (underscore notation) | not needed |
| 13-16 | 69 | Park | exact | not needed |
| 17-19 | 70 | Dourado `d24cb34e...txt` | exact (Q17 in 2 segments) | not needed |
| 20, 22 | 145, 149 | Park | exact | not needed |
| 21, 23 | 146, 157 | Dourado | exact | not needed |
| 24, 25 | 192-193 | Buchwald `dbcf1c95...txt` | exact | not needed |
| 26 | 198 | excerpts file, Goldbeter abstract | exact | Europe PMC abstract: exact |
| 27, 28 | 199 | excerpts file, Huang abstract | exact | Europe PMC abstract: exact |
| 29 | 203 | excerpts file, Estrada abstract | exact | Europe PMC abstract: exact |
| 31 | 248-249 | excerpts file, Domingo (Consensus) | exact | Europe PMC MEDLINE abstract: exact |
| 32 | 249-250 | excerpts file, Veitia (Consensus excerpt) | exact (2 segments) | Europe PMC full text PMC13499265 (this check): exact |
| 33 | 268 | excerpts file, Wu abstract | exact | Europe PMC abstract: exact |
| 34 | 271 | Mortensen `17587f3f...txt` | typographic (dash) | not needed |
| 35 | 272 | Keramidas `50ee5f39...txt` | exact | excerpts file and Europe PMC abstract: exact (record says it is from the abstract) |
| 36 | 274 | Sulzer connector output | exact | excerpts file: exact |
| 37, 38 | 319 | excerpts file, Herman abstract | exact | Europe PMC abstract: exact |
| 39 | 321 | excerpts file, Blazey (Consensus) | exact | Europe PMC abstract: exact |
| 40, 41 | 321 | excerpts file, Purich (Consensus) | exact | OpenAlex abstract (this check): exact; Europe PMC holds none |
| 42 | 323 | Bennett excerpt file | exact | BioC: exact |
| 43, 44 | 347-348 | excerpts file, Hoppe abstract | exact | Europe PMC abstract: exact |
| 45 | 403 | row 9.167, `docs/open_decisions.md` line 277 | exact | - |
| 46 | 421 | settle-point record line 743 | **not word for word** ("near their floor"), N4 | - |
| 48 | 453 | excerpts file, Bar-Even abstract | exact | Europe PMC abstract: exact |
| 49 | 474 | the record's own phrase (lines 463, 465, 469, 470) | exact | - |

The Bennett excerpt file was also checked whole against the BioC rendering, since the pass saved it by hand from an
inline tool result. Of its 7 passages, 5 match: 1 exact and 4 after subscript notation is normalised. The other 2
differ only by modifier-symbol characters (superscript markers), at 2 and 4 places. So the excerpt is word for word
apart from markup.

The five Consensus quotations (Q31, Q32, Q39, Q40, Q41) were each found in a second rendering, as CLAUDE.md's
Consensus line asks. Purich's is OpenAlex's copy of the abstract, an index's rendering. Whether OpenAlex and
Consensus draw on one upstream copy was not determined.

## 4. (c) References

Resolved as stated:

- **Decision rows.** `docs/open_decisions.md` holds 9.167 (line 277), 9.81 (line 201), 9.76 (line 196) and 9.168
  (line 278).
  - 9.81's addition of 6 November 2026 has notes (1)-(4). Note (2) gives f(x) = e x / (1 + (1 - e) x) with e = K /
    (K + S0), the largest slope as "1/e^2 times the slope at rest", and the contraction bound (lines 10, 131-133 of
    the record). Note (3) gives the binding-step list (`substrate_of`, `cofactor_of`, metabolite `activates` and
    `inhibits`, transport reactions) and names `regulates_transcription_of` among relations with no binding constant
    that stay linear (lines 242-246, 412). Note (4) names calcium as "the likeliest case" (line 293).
  - 9.167 leaves the class of the median open, says "Where S0 is not sourced, the edge stays linear", and holds the
    phrase "a value for a group" (lines 151, 170, 395, 403). On "part (c)", see N2.
  - 9.76 drops a factor that every expression source places nowhere (line 341).
  - 9.168 covers "minimum or product for a complex", the limiting-member question (line 230).
  - Item 29 of `docs/preregistration.md` (line 2474) makes target occupancy a model input (line 218).
- **Settle-point record.** `docs/records/2026-12/settle_point_as_decided_2026-12-08.md` lines 741-743 are its
  question 17 (line 4). R16's second state (-1, 1.9) is at its line 376 and at line 489 of its check (line 351).
  `clearing_enzyme_coverage_2026-12-08.md` exists in `docs/records/2026-12/` (line 325).
- **Code.**
  - `mechanistic_pathway_learning/graph/*.py` and `mechanistic_pathway_learning/models/linear_response_encoder.py`
    exist. The encoder's relation constants are at lines 125-163, as the progress log says.
  - Every relation name in section 4.2 exists in the code. `catalyzes_reverse_transport` appears only in
    `tests/test_reactome_import.py` (lines 417-435). `reactome_import.py` takes it through the parameter
    `catalysis_relation` (line 250, default `catalyzed_by`), as line 229 says.
  - Edge directions agree with the code for `substrate_of`, `cofactor_of` (metabolite -> gene), the ligand edge into
    `RCPT_` nodes (`neurotransmission_regulation.py`), `regulates_release` (activation node -> reaction),
    `sequesters` (carrier -> cargo), `clears` (enzyme -> cargo), `oxidatively_modifies` (oxidant -> gene),
    `produces_oxidant` (gene -> oxidant), `changes_redox_pool` (reaction -> pool), `redox_capacity` (pool ->
    reaction), `couples_*` (receptor -> G alpha), `g_alpha_regulates_effector` (G alpha -> adenylyl cyclase),
    `encodes` (gene -> protein), `changes_ion_pool`, `changes_membrane_potential` and `voltage_gates`. The exception
    is `driving_force` (N1). For `cofactor_edges.py`, see B1.
  - `interaction_sign` and `expand_complex` are in `graph/build_physiology_graph.py` (lines 239-251). The CollecTRI
    script applies the sign rule of `build_transcription_layer` (line 469 onward: a 0 sign becomes +1).
- **Data.** `data/releases/v0.4/graph` holds three relation types and no negative edge (line 14; N10). For
  `data/processed` and the CollecTRI path, see N5.
- **Scripts beside the record.** All three, rerun read-only with output to the scratchpad, reproduce their saved
  `.txt` exactly (the CollecTRI output apart from the input's path):
  - Table 3.3 matches `_e_error.txt` to the rounding shown, in all 20 cells.
  - "About 7%" and "about 25%" (line 127) are its 0.075 and 0.249 at sigma 0.89.
  - "Checked to 6e-16" (line 189) is D1's 5.57e-16.
  - The fold errors 3.4, 6.5, 7.8, 10.0 and 14.8 match section 3.2.
  - The CollecTRI counts (47,640; 8,003; 914; 65) match line 338. All 18 pairs named in section 5.2 are among the
    65 listed.
- **Saved pages (section 8).** All nine pages with sidecars hash to their sidecar's SHA-256 and to their file name.
  Each sidecar's address is the identifier section 8 gives:
  - Kroll PMC8525774, ENKIE PMC11588206 (text and `supplementaryFiles`), Dourado PMC8547704, Mortensen PMC3262152,
    Keramidas PMC2806416 and Buchwald PMC6580154, all from Europe PMC.
  - BioNumbers id 111413.
  - Park, the connector's `get_full_text_article` for PMC4912430.

  The ENKIE archive `743e7ea0...` holds one figure (jpg and gif) and a nested zip with one LaTeX `.aux` file, as
  lines 371-372 say. ENKIE's text cites Table S1 four times. For the files without a sidecar, see N9. The
  Simpson rendering `SAT-C_text/PMC2094104.plain.txt` is empty, as line 390 says.
- **Internal pointers.** Every "section n" and "n.m" pointer in sections 2-7 leads to the section named, and the
  D1-D3 labels match `_derivation_checks.txt`. The exceptions are short answer 4 (B2) and line 389 (N3).
  - The 9 + 18 count of line 16 matches section 8's two tables.
  - The Europe PMC tally of lines 385-388 matches the progress log: 18 requested, 12 not served, of which 10 on two
    or more tries and 2 on one try. Park, Bennett and Sulzer were then read by the connector.

## 5. Not checked

- Whether any source supports the sentence citing it, and every number the record attributes to a source without
  quoting it (for example the Kroll and ENKIE statistics, the EC50s and the Km values of section 4.3). These are for
  the substance check on Fable.
- The derivations' algebra beyond the scripts' numerical checks, which reproduce. Licences and bibliography entries
  are owed separately (Opus) and were not part of this round.
