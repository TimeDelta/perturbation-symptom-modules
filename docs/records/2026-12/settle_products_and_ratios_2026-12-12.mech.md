# Mechanical check, round 1, of `settle_products_and_ratios_2026-12-12.md` (pass SETTLE-PRODUCTS)

12 December 2026. Run on Opus 5.5 (`claude-opus-5-5`) as the mechanical part of a check round (CLAUDE.md, "Models",
item (3)): (a) each cited work exists; (b) each quotation is word for word in the saved source it is cited from, or in
a second rendering of it; (c) each line, section, page, table or file reference points where it says. **Whether a
source supports what it is cited for was not judged**; that is the substance check, on Fable. Nothing but this file and
its progress log (`settle_products_and_ratios_2026-12-12.mech.progress.md`) was written outside the scratchpad; the
record, its progress log, `_checks.py` and `_checks.txt` were not edited, and nothing was committed. Source text was not
printed to the transcript: quotations were compared by script, which printed only the quotation's index, the record's
line number, a match level and a file name.

Checked: the record as it stands in the working tree of `fable-queue-1212` (untracked at `cef1675e`; 718 lines,
SHA-256 `8c17a2769bab247e...`), its progress log (steps 0 to 23), and the two files beside it,
`settle_products_and_ratios_2026-12-12_checks.py` and `settle_products_and_ratios_2026-12-12_checks.txt`. The pass
folder, which the record does not locate (N4) and the pass's progress log does, is
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-PRODUCTS_pages/`
(`pages/`, 162 files; `tools/`).

This check's tools and outputs are in the scratchpad, under
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech_products/`:
`saved_meta.py` and `saved_ids.py` (saved copies: hashes and identifiers), `resolve.py` (identifiers against Europe
PMC), `extract_quotes.py` with `quotes.json`, `check_quotes_mech.py` with `quotes_results.json` (the quotation
comparison), `checks_rerun.txt` (a rerun of `_checks.py`), and `epmc/`, `epmc2/`, `epmc3/`: eleven Europe PMC REST
requests (lite records) through `experiments/read_public_page.py` of this checkout, each saved with its sidecar
(address, time, SHA-256), 19:06 to 19:15 UTC.

## 1. Summary

**Blocking (2).**

- **B1. Row 10 points to a measured case that section 4 does not hold (lines 341-342).** The bullet is headed
  "Measured: this is how transmitter pools behave" and says "Section 4 gives the cases (the dopamine transporter's
  loss; the degree of monoamine oxidase inhibition needed before function changes)". Section 4 gives the transporter's
  loss (4.2, Jones et al. 1998) and, for monoamine oxidase A, an occupancy at a clinical dose (4.1 and 4.2, Sacher et
  al. 2011, 74 per cent, "no size in the abstract"); it gives no degree of inhibition needed before function changes.
  Section 9 (lines 709-712) says the work that would give it (Green et al. 1977) has no abstract and no full text was
  read, and "The threshold is not asserted anywhere above." Fix: drop the second case from the parenthesis, or name
  what section 4 does hold.
- **B2. Two statements that records were not read, contradicted by the saved pages, section 8 and the pass's log (lines
  153 and 390-391).** Line 153 (row 1): "the searches for the reconstruction protocol and the Human-GEM paper were run
  but not read (section 9)". Line 390-391 (row 5): the search for the protein-level measurement "(Schwanhäusser et al.)
  was run and its record not read (section 9)". Section 8 (lines 683-685) lists Schwanhäusser et al. 2011, Thiele and
  Palsson 2010 and Robinson et al. 2020 as "Read and not relied on"; their core records are saved with abstracts
  (`a6bdb2e9838cae20.txt`, 1,108 characters; `c51cfb098bc3566c.txt`, 1,153; `9c4f699cbc30775a.txt`, 1,006); the pass's
  progress log, step 20, records all three abstracts as read. Section 9, which both lines cite, mentions none of the
  three (its nearest bullet says only that "Human-GEM's gene-rule semantics were not confirmed from a source"). Fix:
  say the records were read as abstracts and not relied on, and point to section 8.

**Non-blocking (8).**

- **N1. A quotation lowercases its source's capital (line 198).** "the stoichiometric coefficients ... appear as
  exponents in the numerator" (Liebermeister and Klipp 2006): both segments are word for word and in order in the saved
  full text (`eef19ed29e1cba50.txt`) and in its plain rendering, but only with case folded: the source's sentence
  begins with "The". Fix: "[t]he", or a capital.
- **N2. The header gives the range of check ids as K1 to K8 (line 24).** `_checks.py` and `_checks.txt` hold K9, and
  the record cites K9 on lines 63, 541 and 581. Fix: "K1 to K9".
- **N3. Section 8's description of the saved copies (line 657).** The sidecars are `<name>.txt.json`, not `<name>.json`
  ("a `.json` beside each"); each holds the address, time and SHA-256, and each SHA-256 matches its file. Fix: "a
  `.txt.json` beside each".
- **N4. The record does not say where the pass folder is (lines 157, 655-657).** It names "`tools/humangem_counts.py`
  in the pass folder" and "the pass folder's `pages/`" without a path; only the pass's progress log (its line 4) gives
  one, and that folder is in the session scratchpad, which can be cleared. Every quotation's saved source is there and
  nowhere in the repository. Fix: give the path in section 8; before the record is filed, the session keeps the folder
  durably (CLAUDE.md, "Free disk by deleting only what a script can fetch again": a page saved as the provenance of a
  quotation stays).
- **N5. The Human-GEM v2.1.1 copy is named by a path that is not in the worktree (lines 157-158).**
  `data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy` is under the main checkout
  (`/home/user/perturbation-symptom-modules/`), not under the worktree the record says it read (line 28), which has no
  `data/raw`. The SHA-256 the record gives (`daee00ca...c5a904`) is that of `model/Human-GEM.yml` inside the folder,
  whose version field reads 2.1.1. Fix: name the file, from the main checkout's root.
- **N6. `data/processed` does not exist, rather than being empty (line 34).** It is absent from the worktree and from
  the main checkout. The statement it supports (no v5 graph on this machine) is unaffected. Fix: "does not exist".
- **N7. Section 8's list of reviews leaves out one work indexed as a review (lines 696-697).** "Reviews among them:
  Christopoulos and Kenakin 2002, Bintu 2005, Wyllie and Chen 2007." PubMed and Europe PMC also index Noor et al. 2013
  (PMID 23892083) with publication type Review. This is the index's label, not a judgement of the paper. Fix: add it,
  or say the list is of works indexed as reviews and include it.
- **N8. Two of section 9's service answers have no saved trace (lines 700-704).** `tools/ft1.log` holds one line for
  PMC5414049, status 500 at 18:24:22 UTC; `tools/ft.py` makes up to four attempts and logs only the last, so the "four
  times over about three minutes" is consistent with the tool but only the last answer is logged. No log holds the 500
  for PMC4912430 (`ft2.log` and `ft3.log` are empty; an empty `ft3.log` agrees with "served nothing within two
  minutes"). The connector's answer "PMC sent no full text" has no saved copy. The pass's progress log (steps 11, 17
  and 20) is the only record of these. No change to the record is needed; the next pass that repeats the requests
  should log each attempt.

## 2. (a) Each cited work exists

All 20 works of section 8 resolve, with every identifier as section 8 gives it.

- **Europe PMC, by PMID** (two lite queries, `epmc/c9650c18368e94c3.txt` and `ed1ce4330dde220b.txt`): each PMID is found;
  its PMCID is the one given, or none where section 8 gives none; its DOI is the one given; journal, volume and first
  page agree with section 8 where it gives them (Theor Biol Med Model 3:41; Bioinformatics 26:1528; FEBS Lett
  587:2772; Genetics 97:639, and so on).
- **Europe PMC, by DOI** (three lite queries, `bf05d2965392ea01.txt`, `c63e28a625a77432.txt`, `dbd06d635ce9cbb5.txt`):
  every DOI returns the PMID section 8 pairs it with.
- **PubMed connector, a second route.** `convert_article_ids` on the 12 PMCIDs of section 8: each maps to the PMID and
  DOI given. `get_article_metadata` on 17173669, 20385728, 23892083, 27789812, 27159581, 7297851, 6141562, 12037145,
  17245371 and 27720452: titles, journals, volumes and pages agree.
- **The saved copies themselves.** Each of the 20 named files exists in the pass folder's `pages/`; its SHA-256 begins
  with its name and equals the SHA-256 in its sidecar; each was requested on 12 December 2026 from `www.ebi.ac.uk` with
  status 200. The 19 marked "abstract" are core records (`resultType=core`) of the PMID given, each with an abstract;
  the one marked "full text" is the `fullTextXML` of PMC1781438.
- **Shared authors.** Bintu et al. 2005 lists Buchler, Gerland and Hwa, the three authors of Buchler et al. 2003;
  Liebermeister is an author of the 2006, 2010 and Noor 2013 papers. Both as section 8 says.

The works section 8 names as read and not relied on, or found and not read, resolve by the identifiers in the pass's
progress log (steps 9 and 19), PMID, PMCID and DOI each matching: Fell 1992 (1530563), Hodgkin and Huxley 1952
(12991237), Green et al. 1977 (890205), Leach et al. 2007 (17629965), Schwanhäusser et al. 2011 (21593866, and its
corrigendum 23407496), Thiele and Palsson 2010 (20057383), Robinson et al. 2020 (32209698), Scholes et al. 2017
(28041762), Wu et al. 2001 (11716947), Machado and Herrgård 2014 (24762745), Veitia 2002 (11835282), Papp et al. 2003
(12853957), Bar-Even et al. 2011 (21506553). Their saves exist with matching hashes; Fell, Hodgkin and Huxley, and Green
have no abstract in Europe PMC, as section 8 says, and PubMed's record of Green 1977 has none either, as section 9 says.

The works held by the repository and used through its records resolve too (`epmc2/`, `epmc3/`): Düsterwald et al. 2018
(`dusterwald2018chloride`, PMID 30260315, the bib's DOI), Benet and Hoener 2002 (`benet2002changes`, 11907485), Smith
et al. 2010 (`smith2010effect`, 21119731), Cheng and Prusoff 1973 (PMID 4202581, the DOI `docs/study_sheet.md` links),
Farde et al. 1992 (PMID 1352677, Arch Gen Psychiatry 49:538-544, as the validation set cites it) and the PET review
PMC7722687 (PMID 32463584).

## 3. (b) Each quotation is word for word in its source

72 fragments in double quotation marks were extracted. Nine are not quotations of a source: the record's own terms and
headings ("Models", "What was not done", "Compound", "abstract", "full text") and the connector's message (N8). The
other 63 were compared after normalising whitespace, an ellipsis splitting a quotation into segments that must occur in
order:

| Source | Fragments | Word for word | Notes |
| --- | --- | --- | --- |
| Saved Europe PMC abstracts (19 works) | 37 | 37 | |
| Saved full text, Liebermeister and Klipp 2006 | 8 | 7 | Q15, line 198: only with case folded (N1) |
| Repository files | 18 | 17 | Q01, lines 4-6: the analysis's question 1 carries bold markers on its first words (`settle_point_as_decided_2026-12-08.md`:711); the record's quotation drops them, words identical |

Each repository quotation is where the record says: question 1 and the heading "Needs a Fable pass" in the as-decided
analysis (section 4, line 708); 9.168's sentence in its row (`docs/open_decisions.md`:278); "Shared enzyme capacity is
not represented" in A7 (analysis line 272, inside A7, 262-282); row 4's question and "one SITE over the substrates" in
the operator table (`non_sum_aggregators_2026-12-09.md`:225 and 223); the Düsterwald quotation in
`docs/membrane_potential_constants.md`:161; both study-sheet phrases (`docs/study_sheet.md`:56 and 368); the three
inventory counts in `docs/nonlinearity_inventory.md` section 1; the two D2 phrases in
`configs/physiology_validation_set.csv`, the 65-80 per cent phrase in the row citing the PET review PMC7722687 and the
above-80 phrase in the two rows citing Farde et al. 1992, as the record says; the currency-node sentence at
`docs/preregistration.md`:1749 and in the analysis's A6 (line 252); and 9.81's count in its row
(`docs/open_decisions.md`:201), the second of the four counts it lists, as line 560 says.

## 4. (c) Each reference points where it says

In order, except for B1, B2 and N2 to N6 above.

- **Repository at `551e61aa`.** The commit exists on `fable-queue-1212`.
- **Sections read** (lines 28-32). The analysis's sections 0, 1 (A1 to A13 at lines 159-335), 2 and 4 exist; D1 to D4
  (departures file 223-300); C2, C15, C17 (open-choices file 203, 635, 703); rows 9.81, 9.118, 9.157, 9.167, 9.168,
  9.170, 9.171 (and 9.97, 9.112, cited later); amendment item 37f (`docs/preregistration.md`:3130);
  `non_sum_aggregators_2026-12-09.md` sections 0, 1 (1.1 at 216), 2, 7; its `_math` file sections 0, 6, 7;
  `grouped_learned_parameters_2026-12-09.md` sections 0, 1, 5; `docs/nonlinearity_inventory.md` section 1 (counts on
  the build of 21 October 2026); `mechanistic_pathway_learning/graph/membrane_potential.py`. 9.168 is unruled
  ("not ruled, not registered, not built"), so "draft" holds.
- **The analysis's list of questions** (section 4). Question 3 covers endogenous tone and compartment pH (rows 5 and 15,
  4.3); 6 reversal (row 3); 9 held nodes (4.3); 10 binding and clearance (row 12); 11 the membrane potential (row 11);
  16 conserved pools (row 10); 18 adaptation, with 9.118 (4.2). Open choice O6 is at analysis line 581. The example
  -0.900 against -0.818 is at analysis lines 187-188, inside A1, and its arithmetic matches a resting occupancy of 0.5
  and a block of 0.9; result S0 is at line 101. A8 names 9.112, the pump and cross-ion effects (section 6, option 3).
- **The operator table and the grouped-parameters record.** Rows 1 to 15 and 7b are in section 1.1 (lines 222-236);
  row 4's pole note and question (225), BRENDA note (226), row 7's note on a non-limiting member (229). The
  grouped-parameters table's row 2 is "A FACTOR of negative sign | No law chosen" (183); its section 5, item 4, is
  isozyme flux share (546).
- **Liebermeister and Klipp's equations.** The saved full text holds display equations numbered (3), (4), (5) and (11)
  at the places the record and `_checks.py` point to (structure checked, not content).
- **Human-GEM counts.** `tools/humangem_counts.py`, rerun on the held v2.1.1 file, prints exactly
  `tools/humangem_counts.txt`; every count in the record matches it (12,748; 5,002; 3,360; 3,673; 584; 129; 713 =
  584 + 129; 3,802 = 3,673 + 129; 932; 5,668; 7,746; 7,054; and for v2.0.1 12,877; 5,101; 3,366; 3,713; 577; 120).
  `scripts/fetch_raw_sources.sh`:124-127 pins v2.0.1, and its comment gives 12,748 reactions for 2.1.1.
- **Derivation checks.** `_checks.py`, rerun, prints byte for byte `_checks.txt`. Every number the record attributes to
  K1 to K9 is in it: K1 (+1.0/+0.5, +4.0/+0.8, +9.0/+0.9, none at f = 1; f/(e - f), none at e = 0.5, f = 0.5); K2
  (-0.6/+0.2; 0.0 with -0.5 and +1.0); K3 (the nine values of row 7's table); K4 (9.2, 5.3, 1.8, 1.1 at alpha 10); K5
  (48, 33, 8, 1 per cent); K6 (shares 0.636, 0.182, 0.182; +39.4/+14.3, 2.75; +23.3/+11.5, 2.04; +10.5/+7.2, 1.47; 1.22);
  K7 (-0.333/-0.250, -0.111/-0.143, -0.476/-0.323, -0.040/-0.192, -1); K8 (-0.556/-0.667, -0.967/-1.636); K9 (-0.784,
  -0.764; -0.577/-0.600/+0.2). The record's inline arithmetic also holds: 0.2 x 3.5 - 1 = -0.30, -0.8 + 2.5 = +1.7, zero
  at e = 0.32; 0.25 x 300 = 75; 0.09/1.09 = 0.083; 1/(1 - 0.0636) = 1.07.
- **Repository files named.** `membrane_potential.py`'s docstring names the parallel-conductance law and Goldman, and
  the file holds the constants K6 uses (20, 70, -72.6, -95.1, -83.8, 145, 14.0). The bib keys
  `dusterwald2018chloride`, `benet2002changes` (its note says the text was not retrieved, as row 12 says) and
  `smith2010effect` exist. `docs/study_sheet.md` cites Cheng and Prusoff 1973 (line 367). The sibling record
  `saturation_resting_concentrations_2026-12-12.md` exists. CLAUDE.md holds "Models" (line 271) and the rule on reading
  suggestions as specifying (line 64).
- **Section 8 and the saved copies.** All 20 dated 12 December 2026, read from `www.ebi.ac.uk` through
  `experiments/read_public_page.py`; abstract and full text as the "Read" column says. The 11 PMCIDs section 9 asks to
  retry are exactly section 8's PMCIDs other than PMC1781438. The numbers stated beside the quotations (77 subjects,
  13 patients, 42 studies and 798 rats, tyrosine hydroxylase down 90 per cent, 25 cultures) are in the abstracts named.
- **Section 9's searches.** `tools/search3.log` holds the two abstract-field searches (status 200, 18:45-18:46 UTC).
