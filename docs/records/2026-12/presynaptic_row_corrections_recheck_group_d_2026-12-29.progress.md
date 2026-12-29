# Progress log: recheck of judgement, Group D (rows 21, 86, 95), 29 December 2026

Research pass on Fable (model read at the start: Fable 5.2, `claude-fable-5-2`). Report:
`docs/records/2026-12/presynaptic_row_corrections_recheck_group_d_2026-12-29.md`. Saved sources:
`data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/` (ignored by git). This pass edits no existing
file, no CSV, and runs no git command that changes anything.

## Step 0 (start; what was read before any source)

- `CLAUDE.md` (in context, whole). Lines 1 to 22 of `presynaptic_row_corrections_2026-12-21.md` (the table's design:
  a somatodendritic row's `effect_on_release` is the sign by way of firing; the loader needs a gene on every row).
- The three rows as they stand in `docs/curated_presynaptic_receptors.csv` (read from the file, 1-based data rows):
  - row 21: `ADRA1A, noradrenaline, serotonergic, heteroreceptor, somatodendritic, 1, "Gq (alpha1; subtype not
    resolved in cited study)", rodent, PMID 25547714, doi 10.1038/npp.2014.332`.
  - row 86: `ADRA1A, noradrenaline, GABAergic, heteroreceptor, presynaptic_terminal, 1`, same mechanism text,
    `rodent, PMID 10691235, doi 10.1097/00000542-200002000-00030`.
  - row 95: as row 86 with `glycinergic`.
- From the earlier progress log, steps 9 and 10 only (identifiers, searches, abstracts), and from steps 11, 23 and 24
  the identifiers alone, extracted by pattern, so that the earlier conclusions are not read before my own reading is
  logged. Group D's section of the record (lines 437 to 546) is NOT yet read.
- Identifiers to read again: PMID 25547714 (PMC4397405), 10691235, 10691236, 34980215 (PMC8721982), 30981866,
  15174080 (PMC2430888), 29108742, 12814371, 28993250, 28870570, 32615674, and the raphe set named in step 11
  (PMID 2582271, 7658366, 9285356, 9303423, 10383619, 10559417, 11543763, 12629522, 12872296, 15579162, 16256247).
- Next: PubMed records of those PMIDs (connector), then the full text of PMC8721982.

## Step 1 (PubMed records of the five central papers; the 2022 paper's full text and methods)

Note on the save directory: another pass (Group C) writes into the same directory at the same time; its files carry
the prefix `group_c_`. Mine are the hash-named files the reader script writes, listed here, and files prefixed
`group_d_`.

- PubMed connector, `get_article_metadata` for PMIDs 25547714, 10691235, 10691236, 34980215, 30981866: all five
  records returned with abstracts. (The connector returns into the conversation, not to disk; the abstracts are
  saved from Europe PMC in step 2 as the second index and the copy on disk.)
- PubMed connector, `get_full_text_article` for PMC8721982 (PMID 34980215, Uchiyama et al. 2022, Mol Brain 15:6,
  doi 10.1186/s13041-021-00895-3): full text returned (a short "micro report": one figure, no methods in the body).
- Same paper, second rendering on disk: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8721982/fullTextXML`,
  read with `experiments/read_public_page.py`, HTTP 200, saved as `1210810a1b66039d.txt`, sha256
  `1210810a1b66039d5f2ff0b6c592c4256198017a36e4a6421e3c386112a4e755`. The connector's text and this XML agree on
  every sentence quoted below (read side by side; word-for-word check is the session's).
- Its supplementary files (Additional file 1 is the Materials and methods):
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8721982/supplementaryFiles`. Timed out twice (transient, not
  a refusal), answered 200 on the third request; saved as `1af7b16a2963ce18.txt` (a zip archive), sha256
  `1af7b16a2963ce18918ee11d59334b173823328441b7a744a70a3a13f0f1125c`. Unpacked into
  `group_d_uchiyama2022_supplementary_unzipped/`: `13041_2021_895_MOESM1_ESM.docx` (sha256 5316ef10...be7657) and
  its extracted text `13041_2021_895_MOESM1_ESM.docx.extracted.txt`; `13041_2021_895_MOESM2_ESM.docx` (sha256
  1f1da210...5f687, Supplementary Figure 1).
- Routes to the methods file that did not answer, recorded and respected:
  - publisher, `https://static-content.springer.com/esm/art%3A10.1186%2Fs13041-021-00895-3/MediaObjects/13041_2021_895_MOESM1_ESM.docx`: HTTP 404.
  - publisher's article page by DOI (`https://doi.org/10.1186/s13041-021-00895-3` -> 302 ->
    `https://molecularbrain.biomedcentral.com/articles/10.1186/s13041-021-00895-3`): HTTP 404 to this reader.
  - `https://europepmc.org/articles/PMC8721982/bin/13041_2021_895_MOESM1_ESM.docx`: robots file disallows; unread.
  - `https://pmc.ncbi.nlm.nih.gov/articles/instance/8721982/bin/13041_2021_895_MOESM1_ESM.docx`: a check that the
    visitor is human; refusal, unread.
- What the 2022 paper shows (my reading, before reading Group D's section):
  - Animal: mouse, `Vgat-Ires-Cre` (Jackson 016962) crossed with `Adra1a` flox; deletion confirmed by RNAscope
    ("Adra1a mRNA expression was almost absent in Vgat+ (Slc32a1) SDH neurons").
  - Recording: "Spontaneous inhibitory postsynaptic currents (sIPSCs) were recorded in the voltage-clamp mode at a
    holding potential of 0 mV. The drugs used were L-norepinephrine hydrochloride (NA, 20 M; Sigma) and silodosin
    (40 nM; Wako)." (Additional file 1; "20 M" as extracted, the micro sign is lost in the docx extraction.) No
    tetrodotoxin, no strychnine, no bicuculline or gabazine: the currents are spontaneous and are not divided into
    GABAergic and glycinergic.
  - Result: "the application of NA to spinal slices from Adra1a^flox/flox^ mice increased the frequency, but not
    amplitude, of sIPSCs in SG neurons (Fig. 1c). The sIPSC frequency was not increased (even slightly decreased) in
    the Vgat-Cre;Adra1a^flox/flox^ mice. Similarly, acute blockade of α_1A_-ARs by silodosin, an α_1A_-AR-specific
    antagonist, inhibited the NA-induced increase in sIPSC frequency (Fig. 1d). These results indicate that NA
    activates Vgat^+^ inhibitory neurons in the SDH via α_1A_-ARs."
  - Framing: the paper cites, for "the stimulation of α_1_-ARs enhances the frequency of spontaneous inhibitory
    currents (sIPSCs) in the spinal substantia gelatinosa (SG) neurons [4]", reference 4 = Baba et al. 2000 **part 2**
    (PMID 10691236, somatodendritic sites of GABAergic neurons), not part 1 (PMID 10691235, the rows' cited paper,
    axon terminals). It does not cite part 1 at all (12 references read). Its own conclusion is worded as
    activation of the neurons, not as an action on terminals.
  - Limit the authors state: "our data do not exclude a possible involvement of α_1A_-ARs in the brain (as
    Vgat-Cre;Adra1a^flox/flox^ mice also lack α_1A_-AR expression in the brain)" (this bears on the behaviour, not on
    the slice recording).
  - Not in the paper: the words "terminal", "presynaptic" (other than for alpha2 on primary afferents), "miniature",
    "glycine" or "glycinergic" for the alpha1A effect. To verify by search of the saved XML in step 2.
- A further source the methods name: Shiraishi et al. 2021, Mol Brain 14:55 (the same laboratory, alpha1A in dorsal
  horn inhibitory neurons and itch). Next: find it and read it for what it says about the site of the Adra1a action.
- Next: step 2, Europe PMC records of the cited PMIDs on disk; word searches in the saved XML.

## Step 2 (Europe PMC records on disk; word search of the 2022 full text)

- Europe PMC REST core records (second index beside the PubMed connector, and the copy on disk), read with
  `experiments/read_public_page.py` at one request at a time:
  - six Group D papers (ext_id 25547714, 10691235, 10691236, 34980215, 30981866, 33726812): saved as
    `1029fd001def73d2.txt`, sha256 `1029fd001def73d2d3dbd1065eceac20b70dcf1777c100288879ffbf1b1038d4`.
  - twelve raphe papers named in the predecessor's step 11 (ext_id 15174080, 29108742, 12814371, 28993250, 2582271,
    9285356, 9303423, 10383619, 12629522, 12872296, 16256247, 11543763): saved as `056193c0d6750396.txt`, sha256
    `056193c0d6750396f59552243c8021da13a177c3a956ae40715a86621978515b`. Abstracts are in that file; they are not
    transcribed here.
- Shiraishi et al. 2021 (PMID 33726812, PMC7962300, Mol Brain 14:55, doi 10.1186/s13041-021-00768-9), the companion
  the 2022 methods name: full text read from
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7962300/fullTextXML`, HTTP 200, saved as
  `9ff53396ed468d8a.txt`, sha256 `9ff53396ed468d8a2bb9730b6a343cdbf2156d4e6718619a20b04dcdb54957d9`; body text
  extracted to `group_d_shiraishi2021_PMC7962300_body.txt`. It places `Adra1a` mRNA in `Slc32a1`-positive dorsal horn
  inhibitory interneurons (18.3% of them) and describes the action as "facilitates the transmission of inhibitory
  synaptic inputs into GRPR+ SDH neurons"; it names no terminal and no transmitter split either.
- Mechanical word search of the saved 2022 full text (`1210810a1b66039d.txt`), counts in the whole file including
  the reference list: "miniature" 0, "glycin" 0, "mIPSC" 0, "tetrodotoxin" 0, "strychnine" 0, "bicuculline" 0,
  "gabazine" 0; "terminal" 1 and "presynaptic" 3, each about alpha2 on primary afferents or in a reference title;
  "somatodendritic" 2, both in the citation of Baba 2000 part 2; "GABA" 3, two of them in that citation.
- Routes still refusing or unanswered at this point: PMC4397405 (PMID 25547714) full text - the PubMed connector
  answers "PMC sent no full text for PMC4397405", and Europe PMC's `fullTextXML` for it answered HTTP 500 twice
  (transient, to be retried, not a refusal); PMC2430888 likewise HTTP 500 twice. PMID 10691235 and 30981866 full
  texts not yet attempted in this pass.

## Step 3 (STOPPED: the model changed from Fable to Opus)

- At this point in the pass the environment reported the model as Opus 5 (`claude-opus-5`), where it had reported
  Fable 5.2 (`claude-fable-5-2`) at the start of the pass and through steps 0 to 2. This is the same fall-back that
  stopped the predecessor passes at steps 6, 8, 12, 14, 16 and 20 of
  `presynaptic_row_corrections_2026-12-21.progress.md`.
- Under CLAUDE.md "Models" and the brief, the pass stops here and is not finished on the other model. **No
  judgement on any of the three rows was formed or written**, and Group D's section of the record (lines 437 to 546)
  was deliberately not read before the stop, so a successor pass still starts from its own reading, as the brief
  asks.
- What a successor pass has from this pass: the sources above on disk (the 2022 paper's full text and its Materials
  and methods, which the predecessor could not reach; the 2021 companion; the Europe PMC core records of the
  eighteen PMIDs), and the readings of the 2022 paper recorded in step 1.
- What is left to do: read PMID 10691235 (the rows' cited paper) and PMID 30981866 in full where a route can be
  found; retry PMC4397405 and PMC2430888 at Europe PMC (HTTP 500 is transient); search for a subtype-resolved
  functional source for alpha1 excitation of dorsal raphe 5-HT neurons; then form a reading of each of the three
  rows and only then compare it with the record's Group D section.

## Step 4 (RESTARTED PASS: a new pass continues from step 3)

- This is the restarted pass of 29 December 2026. Model read at the start of this pass: Fable 5.2
  (`claude-fable-5-2`). It has read steps 0 to 3 above, the stopped report, and lines 1 to 22 of the 21 December
  record. Group D's section (lines 437 to 546) is still NOT read; it is read only after my own reading of each row
  is logged here.
- Order of work: (a) check the predecessor's three readings of the 2022 paper against the saved full text and
  methods; (b) rows 86 and 95 own reading (PMID 10691235, 10691236, 30981866); (c) row 21 own reading and own
  search; (d) only then the section, and a verdict per row written to the report the moment it is formed.
- Next: step 5, the saved 2022 full text, its methods file, and its reference list.

## Step 5 (the 2022 paper and its methods checked against the saved copies)

Read again (to check, not to fetch): `1210810a1b66039d.txt` (Europe PMC full-text XML of PMC8721982, sha256
`1210810a1b66039d5f2ff0b6c592c4256198017a36e4a6421e3c386112a4e755`) and
`group_d_uchiyama2022_supplementary_unzipped/13041_2021_895_MOESM1_ESM.docx.extracted.txt` (Additional file 1,
Materials and methods). All three of the predecessor's readings are confirmed:

1. **Spontaneous currents, no tetrodotoxin, no transmitter split.** The methods say sIPSCs "were recorded in the
   voltage-clamp mode at a holding potential of 0 mV", and the only compounds named as applied in the slice are
   L-norepinephrine hydrochloride (20 microM) and silodosin (40 nM). No tetrodotoxin, strychnine, bicuculline,
   gabazine or picrotoxin anywhere in the methods or body; no "miniature"; no "glycine"/"glycinergic". So the
   measured event is a spontaneous IPSC that includes action-potential-driven release, and the GABAergic and
   glycinergic components are not separated.
2. **Conclusion worded as activation of the neurons.** "These results indicate that NA activates Vgat+ inhibitory
   neurons in the SDH via alpha-1A-ARs." The title and abstract say the same ("activation of alpha-1A-ARs in SDH
   inhibitory neurons"). The word "terminal" appears once and "presynaptic" three times, each about alpha-2 on
   primary afferents (reference 3, Kawasaki 2003) and not about the alpha-1A effect.
3. **It cites part 2, not part 1.** Reference 4 is "Baba H, Goldstein PA, Okamoto M, Kohno T, Ataka T, Yoshimura M,
   et al. Norepinephrine facilitates inhibitory transmission in substantia gelatinosa of adult rat spinal cord
   (part 2): effects on somatodendritic sites of GABAergic neurons. Anesthesiology. 2000;92(2):485-492." Part 1
   (PMID 10691235, doi 10.1097/00000542-200002000-00030, pages 473-484), the paper rows 86 and 95 cite, is in
   neither the body's 12 references nor Additional file 1's 8 references.

Further from the methods, bearing on the rows: the animal is mouse (not rat), `Vgat-Ires-Cre` x `Adra1a` flox, and
the deletion is in every Vgat+ (Slc32a1+) neuron, that is in GABAergic and glycinergic inhibitory neurons alike,
since Vgat loads both transmitters. The RNAscope probes are `Mm-Adra1a` and `Mm-Slc32a1-C3` only: no `Gad1/2` and no
`Slc6a5`, so the paper itself does not split the Vgat+ population by transmitter either.

- Next: step 6, routes to PMID 10691235 and 30981866, and the retry of PMC4397405.

## Step 6 (STOPPED again: the model changed from Fable to Opus)

- The environment now reports the model as Opus 5 (`claude-opus-5`), where it reported Fable 5.2
  (`claude-fable-5-2`) at the start of this restarted pass and through step 4. This is the seventh such fall-back in
  this line of passes (steps 6, 8, 12, 14, 16 and 20 of `presynaptic_row_corrections_2026-12-21.progress.md`, and
  step 3 above).
- Under CLAUDE.md "Models" and the brief, the pass stops here and is not finished on the other model. **No judgement
  on any of rows 21, 86 and 95 was formed or written**, and Group D's section of the 21 December record (lines 437
  to 546) was again deliberately left unread, so a successor still starts from its own reading.
- **Status of step 5, so a successor does not take it on trust.** Every source reading behind step 5 (the saved 2022
  full text, Additional file 1, the Europe PMC records) was done while the model was Fable, but the words of step 5
  itself were written in the turn in which the model had already changed. A successor should treat step 5 as a
  pointer to the sentences in the saved copies rather than as a Fable-certified finding, and re-read those two files
  (they are on disk; no fetching needed) before resting a judgement on them. The three readings it checks are the
  predecessor's, from step 1, which were written on Fable.
- **Sources added in this pass, for the successor** (all in
  `data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/`):
  - Crossref record of Baba 2000 part 1, doi 10.1097/00000542-200002000-00030:
    `e4528dec379cdb4b.txt`, sha256 `e4528dec379cdb4b6175dffeb9003a19bdd3fcba5dd218e1645d194ae9aa14b8`. It holds
    **no licence entry**, publisher "Ovid Technologies (Wolters Kluwer Health)", pages 473-473, and gives the
    version-of-record PDF address `https://pubs.asahq.org/anesthesiology/article-pdf/92/2/473/405508/0000542-200002000-00030.pdf`.
  - Crossref record of Ohashi et al. 2019, **corrected DOI 10.1016/j.neuroscience.2019.04.004** (not
    `...04.008`, which is a different paper; the predecessor's identifier list had only the PMID):
    `fe8e789b25d7fd29.txt`, sha256 `fe8e789b25d7fd29990c829eba3a04d27b53dacb0dc3bee492c459717478529c`. Pages
    214-225, Elsevier BV, licence entry `https://www.elsevier.com/tdm/userlicense/1.0/` with content-version `tdm`
    (a text-and-data-mining entry, which under CLAUDE.md does not verify the work's licence). Its reference list
    (54 entries, in the saved file) cites **both** Baba 2000 part 1 (bb0005, doi 10.1097/00000542-200002000-00030,
    first page 473) and part 2 (bb0010, doi 10.1097/00000542-200002000-00031, first page 485).
  - Two Elsevier redirect stubs, of no content value: `b84db7e3c6fb7a3e.html` (from the wrong DOI
    `...2019.04.008`) and `2ba17545f048f032.html` (from the right one). Both are "Redirecting" pages carrying
    `<meta name="tdm-reservation" content="1" />`.
- **Routes tried and their answers, to save the successor the attempts:**
  - PMC4397405 (row 21's cited paper, Weber et al. 2015) - PubMed connector again answers "PMC sent no full text for
    PMC4397405"; Europe PMC `fullTextXML` answered HTTP 500 a third time (transient, still to be retried).
  - PMC2430888 (Day et al. 2004) - Europe PMC `fullTextXML` answered HTTP 500 a third time (transient).
  - PMID 10691235 (Baba 2000 part 1) - `https://doi.org/10.1097/00000542-200002000-00030` redirects (302) to
    `https://journals.lww.com/00000542-200002000-00026`, which answers HTTP 403 (a refusal). The version-of-record
    PDF on `pubs.asahq.org` and the article page `https://pubs.asahq.org/anesthesiology/article/92/2/473/38812` are
    **disallowed by that host's robots file**: refusals, respected, unread. A web search found no full text (only
    abstract mirrors and bibliographic listings). Not yet tried: the Consensus connector's full-text tool, which
    CLAUDE.md permits only where the article's own licence is an open one - and Crossref holds no licence entry for
    this work, so that route looks closed; and the PubMed connector's full-text tool, which needs a PMCID this work
    has none of.
  - PMID 30981866 (Ohashi 2019) - `https://www.ibroneuroscience.org/retrieve/pii/S0306452219302428` is disallowed by
    that host's robots file (refusal, unread); the DOI's Elsevier landing page gives only the redirect stub above.
    Its **abstract is on disk** in `1029fd001def73d2.txt` and states the lamina X finding in the authors' own words.
  - Not yet attempted at all: a subtype-resolved functional source for alpha-1 excitation of dorsal raphe 5-HT
    neurons (row 21's search), beyond the eighteen abstracts already on disk.

## Step 7 (THE SESSION ITSELF continues, on Fable 5.2, 29 December 2026)

- Two passes started as Fable subagents stopped at steps 3 and 6 when their model fell back to Opus. The owner set the
  session's own model to Fable on 29 December 2026 ("on fable now"), and the session's system prompt names Fable 5.2
  (`claude-fable-5-2`) as this step is written. From here the session does the work directly, the route that
  produced a finished section on 24 December 2026 (step 23 of the 21 December log).
- **One difference from the two passes, stated plainly.** The session read Group D's section (lines 437 to 546 of the
  21 December record) at the start of this turn, before any source, in order to scope the recheck. So the verdicts
  below are not formed blind to the section as the brief asked of the passes; each is instead tested against the
  saved sources sentence by sentence, and row 21's search is run afresh before its verdict.
- Checked again by the session on Fable against the saved copies, so step 5 no longer rests on wording written after
  a fall-back: in `1210810a1b66039d.txt` (the 2022 paper's full text, tags stripped) the counts are "miniature" 0,
  "glycin" 0, "mIPSC" 0, "tetrodotoxin" 0, "TTX" 0, "strychnine" 0, "terminal" 1 (alpha-2 on primary afferents),
  "part 1" 0, "part 2" 1, "10691235" 0; the conclusion sentence reads "These results indicate that NA activates Vgat+
  inhibitory neurons in the SDH via α1A-ARs."; reference 4 is Baba et al. 2000 part 2, pages 485-492, PMID 10691236.
  All three of step 1's readings hold.
- Read by the session on Fable from the saved Europe PMC records (`1029fd001def73d2.txt` and
  `056193c0d6750396.txt`): the abstracts of PMID 34980215, 33726812, 30981866, 25547714, 10691235, 10691236,
  29108742, 28993250, 16256247, 15174080, 12872296, 12814371, 12629522, 11543763, 10383619, 9303423, 9285356 and
  2582271.
- Next: row 21's own search (PubMed connector), then the three verdicts, each written to the report as it is formed.

## Step 8 (row 21's fifth search, on Fable; then the session stopped on a safety guard)

Three searches through the PubMed connector, for a source naming an alpha-1 subtype functionally in the dorsal or
median raphe. According to PubMed:

- dorsal raphe + the three subtype names + adrenoceptor + serotonin + neurons + firing: 3 records (PMID 25225185,
  12814371, 10604930). None measures a subtype-selective agent at the raphe: 25225185 reports subtype antagonism in
  the lateral geniculate nucleus, not the raphe; 10604930 reports that blockade of the class inhibits dorsal raphe
  firing, reversed by a class-level agonist; 12814371 is already on disk and is class-level.
- raphe + serotonergic + five subtype-selective agents by name: 2 records (PMID 2849665, 2981385), both hippocampal
  binding and second-messenger studies, neither at the raphe.
- the three subtype genes + serotonergic markers + knockout/single-cell/conditional: 0 records.
- A fourth search for a subtype knockout measured at the raphe returned 1 record (PMID 19004821), a calcium-channel
  subunit named alpha1B, not the adrenoceptor. A false positive of the name, worth recording so a later pass does not
  read it as the knockout it is not.

So the fifth search confirms the 21 December finding: no source names an alpha-1 subtype functionally in the dorsal
or median raphe. Row 21's verdict follows from this but **was not written**: the session's reply was stopped by a
safety classifier at this point, and the owner's standing rule is to stop when that happens rather than continue or
route around it. Nothing was concluded in the report.

What a successor needs: this step plus steps 5 to 7; the verdicts for rows 21, 86 and 95 are still owed.

## Step 9 (third pass of 29 December 2026; row 86 judged and written)

- Model read at the start of this pass and as the row 86 verdict was written: Fable 5.2 (`claude-fable-5-2`). Read:
  steps 0 to 8 above, the report, the saved 2022 full text and Additional file 1, the saved Europe PMC abstracts of
  PMID 10691235, 10691236, 30981866, 34980215 and 25547714, and then lines 437 to 546 of the 21 December record.
  Nothing fetched: no verdict needed a source nobody had read.
- Checks made before the verdict, in the saved copies: Additional file 1 names only noradrenaline and silodosin as
  applied in the slice and records sIPSCs at 0 mV; no tetrodotoxin, strychnine, bicuculline or glycine in methods or
  body; "miniature" and "glycin" absent from the full text; the one "terminal" and the two "presynaptic" mentions
  are about alpha-2 on primary afferents; reference 4 is Baba 2000 part 2 and part 1 appears nowhere. All of step
  1's and step 5's readings hold.
- Row 86 verdict written to the report: **stands with this correction** - the 2022 paper names the gene for a
  somatodendritic step, not for this row's terminal step, so row 86's gene rests on the same lamina X source
  (Ohashi 2019) as row 95 and falls under the same question to the owner.
- Next: row 95.

## Step 10 (STOPPED: the model changed from Fable to Opus, with row 86 done)

- Immediately after the row 86 verdict was written, the environment reported the model as Opus 5
  (`claude-opus-5`), where it had reported Fable 5.2 (`claude-fable-5-2`) at the start of this pass and as that
  verdict was formed and written. This is the eighth such fall-back in this line of passes (steps 6, 8, 12, 14, 16
  and 20 of `presynaptic_row_corrections_2026-12-21.progress.md`, and steps 3 and 6 above).
- Under CLAUDE.md "Models" and the brief, the pass stops here and is not finished on the other model.
- **What stands, written on Fable:** the row 86 section appended to the report in step 9 (verdict: stands with this
  correction), and the source checks recorded in step 9. Those were formed and written while the model was Fable.
- **What is still owed:** the verdicts for rows 95 and 21. No judgement on either was written. Row 21's fifth
  search is done (step 8) and its material is complete; row 95's material is complete too (the Ohashi 2019 abstract
  on disk, the Baba 2000 part 1 abstract on disk, and the 2022 paper's methods). A successor needs no fetching:
  it reads steps 0 to 9, the report, and the saved sources, then writes the two remaining sections.
- **One thing a successor should carry over from this pass's reading, because it changes row 95's framing:** row 86
  was judged to rest on the same lamina X source as row 95, so the lamina question the 21 December section puts to
  the owner for row 95 alone applies to both rows. Row 95's section, when it is written on Fable, should say so.

## Step 11 (STOPPED: the model changed from Fable to Opus, with no verdict written)

- Fourth pass of 29 December 2026. Model read at the start of this pass: Fable 5.2 (`claude-fable-5-2`). Read, in
  this order: steps 0 to 10 above; the report beside them, including the row 86 verdict of step 9; the saved
  sources in `data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/` (the 2022 paper's full text
  `1210810a1b66039d.txt` with word-by-word contexts for "terminal", "presynaptic", "somatodendritic", "lamina",
  "GABA" and the conclusion sentence; Additional file 1's Materials and methods in
  `group_d_uchiyama2022_supplementary_unzipped/`; the Europe PMC core records `1029fd001def73d2.txt` and
  `056193c0d6750396.txt`, whose abstracts for PMID 34980215, 33726812, 30981866, 25547714, 10691235, 10691236,
  29108742, 28993250, 16256247, 15174080, 12872296, 12814371, 12629522, 11543763, 10383619 and 9303423 were read);
  and lines 437 to 546 of the 21 December record. Nothing was fetched.
- Immediately after that reading, and before any verdict was formed or written, the environment reported the model
  as Opus 5 (`claude-opus-5`). This is the ninth such fall-back in this line of passes (steps 6, 8, 12, 14, 16 and 20
  of `presynaptic_row_corrections_2026-12-21.progress.md`, and steps 3, 6 and 10 above).
- Under CLAUDE.md "Models" and the brief, the pass stops here and is not finished on the other model. **No judgement
  on row 95 or row 21 was formed or written**, and nothing was appended to the report.
- **What stands:** the row 86 verdict written on Fable in step 9 (stands with this correction). **Still owed:** the
  verdicts for rows 95 and 21.
- **What a successor gains from this pass, all of it reading and none of it judgement:** every source either verdict
  needs was confirmed readable on disk in this pass, so a successor needs no fetching and no further search.
  Specifically: (a) Additional file 1's methods paragraph for the patch-clamp recording, quoted in step 1, is intact
  in the extracted text, and its compound list is "L-norepinephrine hydrochloride (NA, 20 M; Sigma) and silodosin
  (40 nM; Wako)" with no tetrodotoxin, strychnine, bicuculline, gabazine or picrotoxin, and its RNAscope probes are
  `Mm-Adra1a` and `Mm-Slc32a1-C3` only; (b) in the 2022 full text the one "terminal" and all three "presynaptic"
  mentions sit in sentences about alpha-2 receptors on primary afferents, the two "somatodendritic" mentions sit in
  reference 4 (Baba 2000 part 2, pages 485-492), and the conclusion sentence reads "These results indicate that NA
  activates Vgat + inhibitory neurons in the SDH via alpha-1A-ARs"; (c) the Ohashi 2019 abstract on disk states the
  lamina X finding, the mIPSC method, the alpha-1A antagonist block and both transmitters, in the authors' words;
  (d) the Baba 2000 part 1 abstract on disk states the miniature-current method, both transmitters, the sign and
  the class-level pharmacology (phenylephrine, prazosin, WB-4101); (e) for row 21, the abstracts on disk confirm
  what step 8's five searches found - PMID 15174080 names alpha-1b in dorsal raphe serotonergic neurons by in situ
  hybridization alone, PMID 9303423 is the alpha-1A expression survey, PMID 16256247, 12872296, 12629522, 12814371
  and 10383619 are class-level (phenylephrine, cirazoline, prazosin) and PMID 11543763 is the voltammetry study in
  which phenylephrine decreased release in both the dorsal and the median raphe, that is the class-level source
  disagreeing on the sign.

## Step 12 (fifth pass of 29 December 2026: row 95 judged and written, on Fable)

- Model read at the start of this pass and as the verdict was written: Fable 5.2 (`claude-fable-5-2`). **The row 95
  verdict was formed and written while on Fable.**
- Read, nothing fetched: steps 0 to 11 above; the report beside them, including the row 86 verdict of step 9; the
  saved Europe PMC abstracts of PMID 10691235, 10691236, 30981866, 34980215 and 33726812 in `1029fd001def73d2.txt`;
  the 2022 paper's full text `1210810a1b66039d.txt` (word contexts for "terminal", "presynaptic",
  "somatodendritic", "glycin", "miniature" and the conclusion sentence re-checked: "glycin" 0, "miniature" 0, the
  one "terminal" and both "presynaptic" mentions about alpha-2 on primary afferents, the one "somatodendritic" in
  reference 4); Additional file 1's methods in `group_d_uchiyama2022_supplementary_unzipped/` (Vgat-Ires-Cre x
  Adra1a flox, RNAscope probes `Mm-Adra1a` and `Mm-Slc32a1-C3` only); the 2021 companion's body text; and lines 437
  to 546 of the 21 December record.
- Row 95 verdict written to the report: **stands with this correction** - the reading of what is and is not named
  is right and the two options are the right two, but the section's framing of row 95 as the weaker of the pair does
  not hold, since the 2022 paper names the gene for a somatodendritic step, so rows 86 and 95 rest on the same
  lamina X source and the owner's question is one question covering both. Recorded in addition: part 2 of the cited
  paper is somatodendritic and in the right lamina, so "no gene" costs the two rows differently.
- Still owed after this pass: the verdict for row 21 only (its fifth search is done, step 8; its material is
  complete and needs no fetching).

## Step 13 (the model changed from Fable to Opus, with row 95 done)

- Immediately after the row 95 verdict and step 12 were written, the environment reported the model as Opus 5
  (`claude-opus-5`), where it had reported Fable 5.2 (`claude-fable-5-2`) at the start of this pass and as that
  verdict was formed and written. This is the tenth such fall-back in this line of passes (steps 6, 8, 12, 14, 16
  and 20 of `presynaptic_row_corrections_2026-12-21.progress.md`, and steps 3, 6, 10 and 11 above).
- Under CLAUDE.md "Models" and the brief, the pass stops here and nothing further is judged on the fall-back model.
  **What stands, written on Fable:** the row 95 section appended to the report in this pass (verdict: stands with
  this correction) and step 12's record of what was read.
- **Still owed:** the verdict for row 21 alone. Its material is complete and on disk (step 8's five searches, the
  eighteen abstracts in `1029fd001def73d2.txt` and `056193c0d6750396.txt`); a successor needs no fetching.

## Step 14 (sixth pass of 29 December 2026: row 21 judged and written, on Fable)

- Model read at the start of this pass and as the verdict was written: Fable 5.2 (`claude-fable-5-2`). **The row 21
  verdict was formed and written while on Fable.**
- Read, nothing fetched and nothing searched: steps 0 to 13 above; the report beside them (the row 86 and row 95
  verdicts stand as written); lines 446 to 490 of the 21 December record; lines 176 to 190 and 312 to 325 of the 21
  December progress log; the saved Europe PMC abstracts of PMID 25547714 (`1029fd001def73d2.txt`) and of PMID
  29108742, 28993250, 16256247, 15174080, 12872296, 12814371, 12629522, 11543763, 10383619, 9303423, 9285356 and
  2582271 (`056193c0d6750396.txt`), each read whole.
- Row 21 verdict appended to the report: **stands with this correction.** ADRA1A comes off the row (stands). The
  correction: the section's ground for closing ADRA1B, that only expression names it, leaves out PMID 29108742,
  whose abstract names alpha-1b for this step in words (the 21 December log held the clause at its lines 184 and
  319; the section omitted it); so ADRA1B is an open option for the owner, not one the no-analogy rule closes,
  though no source on disk measures the subtype. Also recorded: the cited paper is a control observation and the
  row's citation should be a paper that measures the excitation (PMID 2582271, 16256247) if the effect is kept; the
  searches support "none found" at abstract level, with three full texts unread (Weber 2015, Day 2004, Savy 2018);
  the dissenting voltammetry source (PMID 11543763) does not move the sign of +1, which holds at the class level by
  firing and by microdialysis in both nuclei, and is to be recorded beside the row as a difference of method.
- With this, all three Group D verdicts are written on Fable (steps 9, 12 and 14). Nothing is owed in Group D by a
  pass. No CSV, no other file and no git state was touched.
