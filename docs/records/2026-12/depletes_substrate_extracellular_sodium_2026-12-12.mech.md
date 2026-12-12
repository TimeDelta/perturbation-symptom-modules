Model self-report: claude-opus-5-5 (Opus 5.5)

# Mechanical check, round 1: `depletes_substrate_extracellular_sodium_2026-12-12.md` (12 December 2026)

Opus work under CLAUDE.md, "Models", item (3). Checked, and only checked: (a) each cited work exists; (b) each
quotation is word for word in the saved source it is cited from, or in a second rendering of it; (c) each line,
section, page, table or file reference points where it says. Whether a source supports what it is cited for is the
substance check, on Fable, and is not judged here. Nothing was edited but this report and its progress log
(`depletes_substrate_extracellular_sodium_2026-12-12.mech.progress.md`).

**Result: no blocking finding.** Every cited work exists, every quotation is in its source, and every reference points
where it says. Ten non-blocking findings are listed in section 4.

## 1. (a) The cited works exist

Each PMID was resolved through the PubMed connector (`convert_article_ids`, which also returned the PMCIDs) and through
Europe PMC REST (`EXT_ID:<pmid> AND SRC:MED`). Each DOI was then resolved directly in Europe PMC (`DOI:"..."`). Only the
metadata fields were printed. Pacing was 1.1 s, with backoff on 429, 500 and 503.

| Work (section 6 of the record) | PMID | DOI | PMCID | Metadata against the record |
|---|---|---|---|---|
| Dietzel, Heinemann, Hofmeier, Lux 1982 | 6279427 resolves | resolves to 6279427 | none (none claimed) | agrees (Exp Brain Res 46:73-84) |
| Dietzel and Heinemann 1986 | 3468867 resolves | resolves to 3468867 | none (none claimed) | agrees (Ann N Y Acad Sci 481:72-86) |
| Hansen and Zeuthen 1981 | 7348028 resolves | resolves to 7348028 | none (none claimed) | agrees (Acta Physiol Scand 113:437-445) |
| Somjen 2002 | 12061505 resolves | resolves to 12061505 | none (none claimed) | agrees (Neuroscientist 8:254-267) |
| Raimondo et al. 2015 | 26539081 resolves | resolves to 26539081 | PMC4612498 confirmed | agrees (Front Cell Neurosci 9:419); `raimondo2015ion` is at `docs/references.bib` line 3298 |
| Reiffurth et al. 2023 | 36893015 resolves | resolves to 36893015 | none (none claimed) | agrees; the record omits volume and pages (138:611-623) |
| Rasmussen et al. 2020 | 32413398 resolves | resolves to 32413398 | PMC7331944 confirmed | agrees (Prog Neurobiol 193:101802) |
| Attwell and Iles 1979 | 42066 resolves | resolves to 42066 | none (none claimed) | agrees; the record omits volume and pages (206:115-131) |
| Jaeger and Tveito 2026 | 42207852 resolves | resolves to 42207852 | PMC13235942 confirmed | agrees (PLoS Comput Biol 22:e1014341; indexed as "Jæger") |
| Hladky and Barrand 2016 | 27799072 resolves | resolves to 27799072 | PMC5508927 confirmed | agrees (Fluids Barriers CNS 13:19) |
| Smith and Rapoport 1986 | 3084708 resolves | resolves to 3084708 | none (none claimed) | agrees (J Neurochem 46:1732-1742) |
| Lyckenvik et al. 2025 | 40462862 resolves | resolves to 40462862 | PMC12129886 confirmed | agrees (Brain Commun 7:fcaf201) |
| Verbalis and Gullans 1991 | 1817731 resolves | resolves to 1817731 | none (none claimed) | agrees (Brain Res 567:274-282) |

The record also names these works.

- **Read and not relied on.** PMID 3518349 (Lux, Heinemann, Dietzel, Adv Neurol 1986;44:619-639; no DOI, as the record
  says), 6090607 (Heinemann and Dietzel 1984), 6254790 (Dietzel et al. 1980) and 2523337 (Dietzel et al. 1989). All exist.
- **Breslin et al. 2018**, named without an identifier. Europe PMC holds one work that fits the record's description:
  Breslin K, Wade JJ, Wong-Lin K, et al., PLoS Comput Biol 2018;14:e1006151, PMID 29775457, PMC5979043, doi
  10.1371/journal.pcbi.1006151. It exists. Finding N6 covers the missing identifier.
- **Cserr et al.**, cited through Hladky and Barrand. The citation marker in Hladky's XML (xref CR511) is Cserr HF,
  Cooper DN, Suri PK, Patlak CS, Am J Physiol 1981;240:F319-28, PMID 7223889. It exists. Findings N1 and N6 cover it.
- **Cited through the 7 November record.** Nicholson and Sykova 1998 (Trends Neurosci 21:207-215, PMID 9610885) and
  Duesterwald (Düsterwald) et al. 2018 (eLife 7:e39575, PMID 30260315, PMC6200395). Both exist.
- **Davson and Welch**, cited through Hladky. There is one matching entry in Hladky's reference list. It was not
  resolved further, because the record cites it only through the review.

## 2. (b) Quotations

**Method.** `extract_quotes.py` took every double-quoted string from the record. There were 63: 54 were compared and 9
were not, because they are the record's own proposed wording (l.262-263, l.263, l.362-363), a definition (l.84, l.323),
a notation note (l.357) or node labels (l.311, l.312). The node labels were checked against H in section 3, and the
owner's words at l.5-6 in section 3.

`check_quotes.py` compares with whitespace collapsed. For the XML and JSON copies it strips tags, joining inline tags
(sup, sub, italic, xref) without a space, and it splits a quotation at "..." into fragments that must occur in order.
L0 means an exact match. L1 means the only differences are typographic characters that the record writes in ASCII:
U+2013 and U+2212 as "-", U+00B1 as "+-", U+00D7 as "x", and superscript markup flattened. The script printed pass or
fail only and printed no source text.

The PubMed connector's abstracts were not fetched again, so that no abstract text would enter the transcript. Every
abstract quotation was compared with the saved Europe PMC record of the same abstract, which section 6 lists as a copy
read.

| Record line | Work | Copy compared | Result |
|---|---|---|---|
| 31 (code strings) | encoder | `linear_response_encoder.py` | pass (lines 1272, 1273) |
| 32-33 | preregistration 32c | `docs/preregistration.md` | pass L0 (2256-2257) |
| 33-35 | preregistration 32b | same | pass L0 (2240-2241) |
| 50-52 | encoder docstring | encoder | pass L0 (54-56) |
| 56-58 | encoder docstring | encoder | pass L0 (43-44) |
| 74-75, 75-76, 76-77 | 7 November record | `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md` | pass L0 (278, 280, 292-293) |
| 91 (first) | Dietzel 1982 | `24cdb34fb7b07153.txt` | pass L0 |
| 91 (second and third) | Dietzel and Heinemann 1986 | `0327f9f029d40878.txt` | pass L0 |
| 92 (first) | Raimondo 2015 | `b30c0c5932dbc705.txt` (XML) | pass L1 |
| 92 (second and fourth) | Raimondo 2015 | same | pass L0 |
| 92 (third) | Raimondo 2015 | same | pass, with note N3 (inner quotation marks) |
| 93 (three) | Reiffurth 2023 | `d39887c415688e0b.txt` | pass L0 (first); pass L1, "+-" for U+00B1 (second and third) |
| 94 (four) | Hansen and Zeuthen 1981 | `04e59b33cea64d15.txt` | pass L0 |
| 95 | Somjen 2002 | `d6e9fbac52d2bd8e.txt` | pass L0 |
| 99-100 | Hansen and Zeuthen 1981 | `04e59b33cea64d15.txt` | pass, with note N2 (initial capital) |
| 104, 201-202 (values) | Lyckenvik 2025, Table 1 | `4e23540de586963c.txt` (XML) | pass (section 3) |
| 112 | Dietzel and Heinemann 1986 | `0327f9f029d40878.txt` | pass L0 |
| 125-127, 127-128 | Attwell and Iles 1979 | `3fba5fe3b75549bc.txt` | pass L0 |
| 129, 130, 131-132 | Jaeger and Tveito 2026 | `855ba4e88a98a5a5.txt` (XML) | pass L0 |
| 134 | Raimondo 2015 | `b30c0c5932dbc705.txt` | pass L0 |
| 167, 167-168 | preregistration item 7 | `docs/preregistration.md` | pass L0 (1338) |
| 168-169 | preregistration item 40 | same | pass L0 (4012-4013) |
| 169-170 | preregistration item 40 | same | pass L0 (4024-4025); the bracket replaces exactly one word of the original, as the record says |
| 182 | 7 November record | as above | pass L0 (45) |
| 187-188 | Hladky and Barrand 2016 | `1948074646df0dd6.txt` (XML) | pass, with note N1 (citation marker omitted) |
| 189, 189-190, 191-192 | Hladky and Barrand 2016 | same | pass L1 (U+00D7, superscript exponents) |
| 190-191 | Hladky and Barrand 2016 (abstract) | same, and the abstract record `4417dd25271294a6.txt` | pass L1 (XML), pass L0 (abstract record) |
| 193, 194 | Smith and Rapoport 1986 | `2253a6b726b44774.txt` | pass L0 |
| 200-201, 202 | Lyckenvik 2025 | XML and abstract record `242baeef27c42461.txt` | pass L0 in both |
| 203-204, 205 | Lyckenvik 2025 | XML | pass L0 (not in the abstract record; the record cites the full text) |
| 205-207 | Verbalis and Gullans 1991 | `c5a67c638c700132.txt` | pass L0 |
| 209 | Hladky and Barrand 2016 | XML | pass L0 |
| 240-241 | CLAUDE.md, the owner's rule of 9 December 2026 | worktree `CLAUDE.md` | pass L0 (64-65) |
| 247-248 | encoder docstring | encoder | pass L0 (43-44) |
| 259-260 | Somjen 2002 | `d6e9fbac52d2bd8e.txt` | pass L0 |
| 264 | preregistration item 37a | `docs/preregistration.md` | pass L0 (2975) |
| 288 | CLAUDE.md, "Modelling" | worktree `CLAUDE.md` | pass L0 (30) |
| 342-343 | Lux, Heinemann, Dietzel 1986 | `858e7c99e636f48a.txt` | pass, with note N2 (initial capital) |

## 3. (c) References

**Repository** (worktree `fable-queue-1212`; HEAD confirmed as `7b93828f7744`)

| Record line | Reference | Finding |
|---|---|---|
| 7 | the progress log | exists |
| 26-27 | `expanded_adjacency_entries`, lines 1264-1275 | the depletion block is at 1264-1274, and line 1275 opens the next block; holds it |
| 33 | item 32c, lines 2256-2257 | item 32 at 2225 and 32c at 2249; the quotation is at 2256-2257. Correct |
| 35 | item 32b, line 2240 | 32b at 2235; the quotation starts at 2240. Correct |
| 38 | option (b) worktree, "its line 1054" | the worktree `agent-abd4b2171043eaba3` is at `2605bddaf`, and its depletion block opens at 1054. Correct |
| 44 | `configs/registered_rules.json`, `forward_cone` | `rules.normalisation.value` = `forward_cone`. Correct |
| 47 | 13,710 entries on the synthetic graph of the root-finder measurement | `graph.relations.depletes_substrate` = 13710 in the four `docs/generated/root_finder_measurement_*_2026-12-02.json` files. Correct (the file is not named; N7) |
| 50 | module docstring, lines 54-56 | correct |
| 56 | lines 43-45 | the quotation is at 43-44, and the sentence runs on to 45. Correct |
| 71 | `membrane_potential.clamped_pool_edge_weights`; decision 9.112 | the function is defined at `membrane_potential.py:254`; row 9.112 exists and concerns the extracellular pool weights. Correct |
| 74 | 7 November record, section 7 | section 7 runs from line 276 to 310 and holds all three quotations. Correct |
| 104 | Table 1 of Lyckenvik et al. 2025 | Table 1: the CSF Na+ row (row 10) and the Na+ row under the serum heading (row 16) hold the two values in the column headed for all participants, n = 42; the caption and foot name median and IQR. Correct |
| 117-118, 147, 156-161 | the build's E_Na +62.5 mV, V_rest -72.6 mV, Na+ leak 2.70 uA/cm2, [Na+]i 14 mM | `membrane_potential.py` lines 224, 63, 245 (2.702) and 51 (14.0). Correct |
| 158-160 | the 7 November record: Nicholson and Sykova's volume fraction 0.2; models give 0.03 to 0.9 | lines 204-205 and 305; line 258. Correct |
| 167-171 | items 7 and 40; decision 9.157 | item 7 at 1335; item 40 at 3994; row 9.157 names the root-finder from rest. Correct |
| 181 | S_Na = 0.0995, `membrane_potential.py:81-88` | the value is at line 88, and 81-87 is its comment. Correct |
| 182 | the 7 November record states the algebra | line 45. Correct |
| 264 | item 37a | 37a opens at 2854 and 37b at 2988; the quotation is at 2975. Correct |
| 316-317 | decision 9.113 for "Extracellular Ca2+ has no neuronal pool" | row 9.113 states that `reactome_import.py:145-147` adds no extracellular calcium pool; the code says so now at `reactome_import.py:182`. Correct (N8) |
| 346-347 | works cited through the 7 November record | Düsterwald 2018 at lines 17, 29 and 35; Nicholson and Syková at line 204. Correct |
| 5-6 | the owner's words of 8 December 2026 | `docs/records/2026-12/session_only_inventory_2026-12-09.md` line 165, under "Fable-queue instructions (8 December, 20:12 to 22:10)". Correct |

**Scratchpad** (outside git: N9)

| Record line | Reference | Finding |
|---|---|---|
| 15-18 | H = `<scratchpad>/nax_edge_challenge_1208/chk_H`, 36,896 nodes, 261,059 stored edges; commit `4c764622` | the graph exists; recounted read-only: 36,896 nodes and 261,059 edges; the commit exists. Correct |
| 40-43, 60-63, 287-303, 311-312 | counts on H that identify the graph | `NEURON_MAM02519e`: 338 `changes_ion_pool` in (321 of sign -1, 17 of +1), 1 `product_of` in, 28 `substrate_of` out (all of weight 1), 16 of the 28 with a `driving_force` edge into `VM_c`, `MAR_NAX_SODIUM` among the 28. D4 counts: K+ e 7 out, 18 + 10 in and 1 `inhibits`; Cl- e 0 out and 50 in; cytosolic Na+ 3, K+ 22, Ca2+ 11 and Cl- 0; stores r 3, m 2, i 2 and l 2; `MAM01442e` "chloride" 72; `MAM02144e` "Cl-" 10. All as stated |
| 67-69, 230-232 | `trace.md` T1, checked in `trace.check.md`; -2.08e-4 against -2.5e-6; 99 and 93 per cent; fixed points -1.3e-4 and +1.34e-2 at g = 0.9; the carrier mask | T1 at `trace.md` line 36; the sums at 78 and 84 (F at 84); the fixed points at 140-144 (-1.326e-04 and +1.341e-02); `trace.check.md` line 107 (93 and 99 per cent), line 128 (corrects T1 to three AMPA and one kainate, as the record has it), line 59 (the carrier mask changes nothing). Correct |
| 322-339 | the saved copies of section 6 | all 18 `.txt` copies exist, and each one's SHA-256 matches its file name and its `.json`. Each `.json` address is the Europe PMC record or full-text XML of the PMID or PMCID that section 6 assigns to the file. The five `*_text_derived.txt` files exist. Correct |

## 4. Non-blocking findings

- **N1. Record l.187-188 (Hladky and Barrand).** A five-character citation marker after "Cserr et al." is left out with
  no ellipsis. The rest of the quotation is contiguous in the source. The marker is xref CR511, Cserr et al. 1981, Am J
  Physiol 240:F319-28, PMID 7223889. The record says only "the primary paper (Cserr et al.) was not read", and could
  name it. For the substance check, not judged here: that paper's indexed title names radiolabelled polyethylene glycols
  and albumin, not Na+.
- **N2. Record l.99-100 (Hansen and Zeuthen) and l.342-343 (Lux et al.).** Each quotation begins a sentence of the
  source and is written with a lower-case initial. Otherwise they are exact.
- **N3. Record l.92 (Raimondo, "Without this volume contraction ...").** The source's inner double quotation marks are
  written as single marks inside the record's double-quoted quotation. Otherwise exact.
- **N4. Typographic ASCII renderings** (l.92 first, l.93 second and third, l.189-192). The record writes en dashes and
  minus signs as "-", U+00B1 as "+-", U+00D7 as "x", and superscript units as "h-1" and "cm3". No word differs.
- **N5. Incomplete citations in section 6.** Reiffurth et al. 2023 lacks Anesthesiology 138:611-623, and Attwell and
  Iles 1979 lacks Proc R Soc Lond B 206:115-131. Both resolve by PMID and DOI.
- **N6. Works named without an identifier.** Breslin et al. 2018 (the one Europe PMC match is PMID 29775457) and Cserr
  et al. (PMID 7223889 through Hladky's reference CR511). Neither is relied on, by the record's own statement.
- **N7. Unnamed file behind a number.** "13,710 on the synthetic graph of the root-finder measurement" (l.47) is in
  `docs/generated/root_finder_measurement_*_2026-12-02.json`, which the record does not name.
- **N8. Decision 9.113 (l.316-317).** The row states the fact as what the code does (`reactome_import.py:145-147`, now at
  line 182), within a row about calcium's conductance term. The reference holds; the code line is the more direct
  pointer.
- **N9. References into the scratchpad.** H, F, `trace.md`, `trace.check.md` and the pass folder of saved pages all
  resolve today but are outside the repository. The record and log say so, and they would not survive a replaced
  container unless they are filed.
- **N10. The pass's progress log** (not the record). Three of its quotations do not match as written. Log l.51 has "[K+]
  to a ceiling value": the source's words are those of record l.91, which match. Log l.74 has "(Dietzel et al., 1982)"
  as a standalone parenthetical: in the source it ends a longer parenthetical, which record l.92 reproduces. Log l.90 has
  the same omitted marker as N1. The pass's fetch logs `_run2.log` to `_run4.log` have interleaved lines. They confirm the
  retries of the DOI lookup and of PMC4612498 by address; the PMC5508927 retry shows only as a second "timed out" in run 2
  that names no address.

## 5. What was run, and what was not

- The scripts are in `<scratchpad>/mech_depl/scripts/`: `epmc_meta.py`, `extract_quotes.py`, `check_quotes.py`,
  `diag.py`, `lyck_table.py`, `lyck_table2.py` and `hladky_cserr.py`. Their outputs are in `<scratchpad>/mech_depl/out/`:
  `pmids*.json`, `dois.json`, `breslin.json`, `cserr.json`, `nov7_works.json`, `record_quotes.json`,
  `report_record.json`, `log_quotes.json` and `report_log.json`. Saved pages and graph files were read with `python -I`.
- **Not done, as outside the brief:**
  - whether each source supports its claim (substance, on Fable);
  - the record's arithmetic and inferences;
  - re-deriving its measurements beyond the counts that identify H;
  - licence verification;
  - bib entries.
- The section 5 counts of non-pool extracellular metabolites (1,686, 1,637, 3,854, 42 and the transmitter counts) were
  not recounted.
