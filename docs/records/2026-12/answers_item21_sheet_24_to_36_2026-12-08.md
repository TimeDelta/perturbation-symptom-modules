# Fable's answers to sheet Nos. 24 to 36: the merged calcium-store steps (M1 to M4) and the changed reactions (C1 to C14)

**Filed 8 December 2026.** Fable's answers to sheet Nos. 24 to 36 of
`docs/records/2026-12/owner_question_sheet_2026-12-08.md` (the item 21 record,
`docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.md`: the merged calcium-store steps M1 to M4
and the changed reactions C1 to C14): recommendations for the owner, not rulings. Written on 8 December 2026 on Fable
5.2 (`claude-fable-5-2`) and corrected once the same day on the same model after independent checks on Fable. Two check
rounds read it, and the second (`answers_item21_sheet_24_to_36_2026-12-08.check_round2.md`) found it sound with nothing
blocking; its seven minor points are listed there and were not applied to the text below. Below this note the file is
the pass's text byte for byte. Where it, its checks or its logs name a file in the session's scratch folder
(`fable_queue_1208/after_run/fable_answers_1208/`), the filed file is as follows: `C_item21_M_C.md` is this file;
`C_item21_M_C.progress.md` is `answers_item21_sheet_24_to_36_2026-12-08.progress.md`; `C_item21_M_C.verify_round<n>.md`
and `C_item21_M_C.verify_round<n>.progress.md` are `answers_item21_sheet_24_to_36_2026-12-08.check_round<n>.md` and
`answers_item21_sheet_24_to_36_2026-12-08.check_round<n>.progress.md`; `C_item21_M_C.fix_round<n>.progress.md` is
`answers_item21_sheet_24_to_36_2026-12-08.fix_round<n>.progress.md`; `C_item21_M_C.bib` is
`answers_item21_sheet_24_to_36_2026-12-08_bib_drafts.bib`, whose entries are in `docs/references.bib`; and the saved
pages are under `answers_item21_sheet_24_to_36_2026-12-08_pages/` beside this file, which is not committed
(`docs/records/2026-12/.gitignore`), is pinned by `answers_item21_sheet_24_to_36_2026-12-08_pages_manifest.tsv` and is
copied to `data/raw/public_pages/fable_queue_2026-12-08/answers_item21_sheet_24_to_36_2026-12-08_pages/` on the machine
where the passes ran: `C_item21_M_C_pages/` is `pass/`; `C_verify1_pages/` is `check_round1/`; `C_verify2_pages/` is
`check_round2/`; `C_fix1_pages/` is `fix_round1/`. The sheet named `owner_questions_1208.md`
(`fable_queue_1208/after_run/owner_questions/`) is the text filed as
`docs/records/2026-12/owner_question_sheet_2026-12-08.md`, whose line numbers are three higher for its filed note. The
copies made before each correction round (`C_item21_M_C.before_fix_round<n>.*`) and, but for the pages named above, the
rounds' scripts and their `_tools` and `_work` folders stay in the session's scratch and are not filed.

Written on Fable 5.2 (`claude-fable-5-2`) on 8 December 2026, for the owner's answers "5-36 ask Fable" to the question
sheet `owner_questions_1208.md`. **These are recommendations for the owner to confirm. Nothing here is ruled, recorded
or built**, and nothing was written to `docs/open_decisions.md`, the records, the configs or the code. The owner chose
"Back to me first (Recommended)", so each answer comes back before it is recorded.

**What was read.** Each sheet entry (Nos. 24 to 36) whole, with Nos. 1 and 72 to 78 and the sheet's groups 6.13 and
6.14; the item 21 record (`item21_9151_transmitter_calcium_changes_2026-12-08.md`: sections 1, 4, 5, 12, 13, 14, 18's
finding F5 and 19, with the M and C lines of its check) and the Golgi pair record
(`golgi_calcium_pair_2026-12-08.md`, sections 1 to 10). The record's saved Chen et al. 2023 full text was re-opened.
New sources were read where a question was open for want of one: 41 PubMed records as abstracts (not all of them
bore on a question), four full texts, and one UniProt answer. They are listed per question; the progress log (`C_item21_M_C.progress.md`) has every
search, and `C_item21_M_C_pages/` the saved copies.

**Corrected on 8 December 2026 after verification round 1** (`C_item21_M_C.verify_round1.md`), on Fable 5.2. Every
correction is listed in the last section, "Corrections after verification round 1"; the first version is kept as
`C_item21_M_C.before_fix_round1.md`, and the correction round's log is `C_item21_M_C.fix_round1.progress.md`. One
recommendation changed in strength and none in direction: No. 27 (M4) is now T1 by a narrow margin over T3.

**Graph the statements are about.** No graph on Human-GEM v2.1.1 exists. Every statement about "the graph" below is a
reading of the two model files and of `main`'s code as the item 21 record reads them, not a measurement.

**How the owner's answers to Nos. 1 to 4 bear on all thirteen.**

- No. 1, "1 group 1 and the changed reactions only": C1 to C12 are changed reactions, so the rebuild waits for the
  owner's rulings on them. C13 and C14 (No. 36) are added reactions, and M1 to M4 (Nos. 24 to 27) concern added
  reactions too (MAR20212, MAR20214, MAR20215); the words of No. 1 name "the changed reactions" and not added ones.
  **What is already recorded on this** (row 9.151 of `docs/open_decisions.md`, read on `origin/main` at `cb96c447`
  on 8 December 2026; commit `e3eec057` of that day extended the row after these answers were first written):
  - from 7 December, of the transmitter and calcium changes of step (3): "the rebuild waits for the pass and for the
    owner's rulings on what it proposes (the owner, asked whether it waits for the pass alone or for their rulings
    too: "my rulings")";
  - from 8 December: "It still waits for the rulings on the label question, beta-alanine and the merged
    calcium-store steps M1 to M4 (sheet Nos. 10 to 12 and 24 to 27), under the 7 December words "my rulings", and
    not for those on MAR11311's remaining questions (Nos. 5 to 9) (the owner, asked: "Yes, as you read it")."

  So **for M1 to M4 the row records that the rebuild waits for the owner's rulings**; that is not open. **For C13
  and C14 the row's text names no added reaction.** Its status cell lists as "owed before the rebuild: Fable's
  answers to the transmitter and calcium record's questions on group 1, the changed reactions, the label,
  beta-alanine and the calcium-store steps (sheet Nos. 10 to 36), then the owner's rulings on them": the range
  includes No. 36 and the kinds listed do not name it. Whether the rebuild waits for a ruling on C13 and C14 is the
  owner's to say, with these recorded words beside the new ones; these answers do not decide it.
- No. 2 (the cyclase questions) and No. 4 (the pores of item 37a) do not bear on any of the thirteen.
- No. 3, "3 accept suggestions" and "Yes, option (i)": MAR11311 takes no genes. It does not bear on the thirteen.
  The Golgi pair (No. 72) is a separate question and is still open; M2 depends on it.

**Licences, in one place** (rewritten in the correction round; the first version left most abstract-only sources
unasked). Human-GEM: CC BY 4.0 (the record's section 1 quotes `LICENSE.md` at tag `v2.1.1`). UniProt: "UniProt
resources are available under a CC-BY (4.0) license" (UniProt Consortium 2021, as the record's section 19.4 verified
it). Reactome v98: **unverified**, as the record states; the address for the owner is `https://reactome.org/license`.
Only short quotations are used and nothing of any paper enters the repository.

For the papers, five routes were taken on 8 December 2026, and the tables say which answered for each:
(a) the article's own licence statement, read in its Europe PMC full text (`fullTextXML`, the `<permissions>`
element) where a PMC copy is served; (b) the PubMed connector's copyright tool, asked for every PMID below (it
answered `RATE_LIMIT_EXCEEDED` three times during the first pass and answered every PMID in this round); (c)
Crossref's record of the DOI (`api.crossref.org/works/<DOI>`, read with `experiments/read_public_page.py`), whose
licence field is an address the publisher deposited for the version of record and **not a sentence of the article**,
so it is given as a second route and never as the verification by itself; (d) the licence field of Europe PMC's
record (one REST search for 24 PMIDs and one for 4), which is likewise an index's field and not the article's
sentence, and agrees with Crossref wherever both hold one; (e) the publisher's page by DOI, for those with nothing
from (a) to (d). A "tdm" entry in Crossref is a text-mining licence and says nothing on reuse, so it is
counted as no answer. Saved copies: `C_fix1_pages/` (Europe PMC), `C_fix1_pages/crossref/` with
`crossref_licence_summary.txt`, `C_fix1_pages/pubmed_copyright_tool_fix1_extract.txt`, `C_fix1_pages/7af1fb3a406f07d9.txt` and
`9196801c58266b11.txt` (Europe PMC's records), `C_fix1_pages/publisher/` with `publisher_tries.txt`.

*Verified by the article's own sentence (route a):*

| source | licence sentence, and where read |
|---|---|
| Chen-Engerer 2019, Rokka 2009, Kikuchi 2008, Cooper 2022, Chen 2023, Bong 2024 | quoted in the answers below, from each article's Europe PMC copy (first pass and the record) |
| Timney 2016 (PMID 27697925, PMC5057280) | "This article is distributed under the terms of an Attribution–Noncommercial–Share Alike–No Mirror Sites license for the first six months after the publication date (see http://www.rupress.org/terms). After six months it is available under a Creative Commons License (Attribution–Noncommercial–Share Alike 3.0 Unported license, as described at http://creativecommons.org/licenses/by-nc-sa/3.0/)." (`C_fix1_pages/29c1ee6e20613fc8.txt`) |
| Brauburger 2011 (PMID 21264516, PMC3063566) | "This article is distributed under the terms of the Creative Commons Attribution Noncommercial License which permits any noncommercial use, distribution, and reproduction in any medium, provided the original author(s) and source are credited." (`3ad15f8f5b5d824f.txt`); the copyright tool and Crossref both give CC BY-NC 4.0 |
| Singh 2020 (PMID 31692262, PMC7318627) | "This is an open access article under the terms of the http://creativecommons.org/licenses/by/4.0/ License, which permits use, distribution and reproduction in any medium, provided the original work is properly cited." (`93713fd431e68782.txt`); Crossref agrees |
| Charton 2019 (PMID 30761734, PMC6767901) | the same sentence, CC BY 4.0 (`e718ab9ad14b2dca.txt`); Crossref agrees |

*A rights line read, no licence sentence read (routes b, c and d; route a not available or not answering). Where
Europe PMC's `fullTextXML` answered HTTP 500 on every try, its record marks the article "isOpenAccess": "N", so the
full-text service may simply not serve it; by the rule the answers are transient and not refusals, and the request
is owed again:*

| source | rights line (copyright tool) | Crossref's deposited licence address; Europe PMC's licence field | what is still owed |
|---|---|---|---|
| Sharp 1993 (PMID 8392539, PMC6576698) | "© 1993 by Society for Neuroscience" | `creativecommons.org/licenses/by-nc-sa/4.0/`, version of record, from 1 January 1994; "cc by-nc-sa" | the article's own statement: Europe PMC `fullTextXML` answered HTTP 500 or 502 on five tries (transient, to be repeated) |
| Sepulveda 2009 (PMID 19793975, PMC6666140) | "Copyright © 2009 Society for Neuroscience 0270-6474/09/2912174-09$15.00/0" | `creativecommons.org/licenses/by-nc-sa/4.0/`, from 30 March 2010; "cc by-nc-sa" | the same: HTTP 500 or 503 on five tries here and twice in the verification |
| Shcheynikov 2008 (PMID 18565999, PMC2538934) | "© 2008 The Authors. Journal compilation © 2008 The Physiological Society" | Wiley's terms and conditions (`onlinelibrary.wiley.com/termsAndConditions#vor`); none (Europe PMC's record lists no PMC copy for it) | the same: HTTP 500 or a timeout on six tries |
| Wang 2016 (PMID 27212239) | "Copyright © 2016 Elsevier Inc. All rights reserved." | Elsevier's user licence (`elsevier.com/open-access/userlicense/1.0/`), from 2 June 2017; none | nothing; the two do not agree on whether the article is now in an open archive, and only an abstract is quoted |
| Peng and Petersen 2019 (PMID 31623868) | "Copyright © 2019 Elsevier Ltd. All rights reserved." | none; none | nothing |
| Alanay 2014 (PMID 24194475); Sharkia 2019 (PMID 31102500) | "© 2013 Wiley Periodicals, Inc."; "© 2019 Wiley Periodicals, Inc." | Wiley's terms and conditions; none | nothing |

*No statement of rights from the article or from PubMed; the indexes' fields only (routes c and d). Licence
**not verified** by a sentence:*

| source | copyright tool | Crossref's deposited licence address; Europe PMC's licence field |
|---|---|---|
| Yu 1993 (PMID 8388268, PMC1262440) | no licence held ("source": "not_available") | Elsevier's user licence (`elsevier.com/open-access/userlicense/1.0/`), from 16 July 2013; none; Europe PMC `fullTextXML` answered HTTP 500 on five tries (to be repeated) |
| Levy 1990 (PMID 2174042) | not_available | `creativecommons.org/licenses/by/4.0/`, version of record, from 27 October 2020; "cc by" |
| Dode 2005 (PMID 16192278) | not_available | `creativecommons.org/licenses/by/4.0/`, from 1 October 2020; "cc by" |
| Antonenkov and Hiltunen 2006 (PMID 17045662) | not_available | Elsevier's user licence, from 22 August 2013; none |
| Hanna and Anders 2019 (PMID 31944156) | not_available | `creativecommons.org/licenses/by-nc-nd/4.0/`, from 26 November 2019; "cc by-nc-nd" |
| Collins and Origitano 1983 (PMID 6644300) | not_available | Wiley's terms and conditions; none |

*Licence **unverified**: every route tried gave nothing (Europe PMC's record holds no licence field for any of the
eleven). Routes tried and the address for the owner:*

| source | routes tried | address |
|---|---|---|
| Abdul-Ghani 1996 (PMID 8899638) | copyright tool: not_available; Crossref: no licence field; publisher's page: journals.physiology.org refused the reader by its robots file (respected) | `https://doi.org/10.1152/jn.1996.76.4.2691` |
| Wang 2000 (PMID 10794676) | the same three, the same refusal | `https://doi.org/10.1152/ajpcell.2000.278.5.C1019` |
| Cohen and Collins 1970 (PMID 5461272) | copyright tool: not_available; Crossref: no licence field; www.science.org refused by robots (respected) | `https://doi.org/10.1126/science.167.3926.1749` |
| Cohen 1972 (PMID 5061251) | the same three, the same refusal | `https://doi.org/10.1126/science.175.4027.1269` |
| Paine 1975 (PMID 1117994) | copyright tool: not_available; Crossref: text-mining entry only; www.nature.com refused by robots (respected) | `https://doi.org/10.1038/254109a0` |
| Tandler 1986 (PMID 3733473) | copyright tool: not_available; Crossref: text-mining entry only; link.springer.com refused by robots (respected) | `https://doi.org/10.1007/BF00508655` |
| Hagos 2008 (PMID 18365245) | copyright tool: not_available; Crossref: no licence field; link.springer.com refused by robots (respected) | `https://doi.org/10.1007/s00424-008-0489-2` |
| Baba-Aissa 1998 (PMID 9642673) | copyright tool: not_available; Crossref: text-mining entry only; link.springer.com refused by robots (respected) | `https://doi.org/10.1007/BF02815182` |
| Musshoff 1996 (PMID 8891913) | copyright tool: not_available; Crossref: text-mining entry only; the DOI led to linkinghub.elsevier.com, which served a redirect page with no article text and no rights statement | `https://doi.org/10.1016/0378-4347(96)00106-5` |
| Cooper 2004 (PMID 15016471) | the same three, the same result | `https://doi.org/10.1016/j.neuint.2003.12.002` |
| Huang 2000 (PMID 10992006) | the same three, the same result (the DOI is Europe PMC's; PubMed holds none) | `https://doi.org/10.1016/s0022-3565(24)38914-1` |

In the answers below each of these sources carries a short tag ("licence: head table"), and the table above is the
statement for it.

---

## No. 24. Item 21 transmitter and calcium record: M1

**1. The question.** Section 12 (line 845): "SERCA merged node: with or without the luminal proton countertransport"

**2. Recommended answer.** The first listed option: the proposed node **with** the luminal proton countertransport,
`2 Ca2+[c] + ATP[c] + H2O[c] + 2 H+[r] -> 2 Ca2+[r] + ADP[c] + Pi[c] + 3 H+[c]`, one-way, genes ATP2A1, ATP2A2 and
ATP2A3, Reactome's five regulators kept, luminal calcium on the 9.75 ER store pool.

**3. Reasoning and evidence.** SERCA is a calcium-proton exchanger and not a plain calcium pump: the two luminal
protons are part of each transport cycle, and leaving them out states a transport that moves four positive charges
uncompensated, where the measured one is partly compensated. So the form with the protons is the one closer to
physiology. The count of two is measured, not only curated:

- Yu, Carroll, Rigaud and Inesi 1993 (PMID 8388268, Biophys J 64(4):1232-1242; **abstract only**, PubMed connector;
  licence: head table), the pump rebuilt into liposomes tight enough to measure both fluxes: "Countertransport of
  one H+ per one Ca2+ was demonstrated", and "net positive charge displacement was produced by Ca2+ transport". One
  proton per calcium is two protons for the two calcium ions of a cycle, which is the record's proposed number, and
  the pump stays electrogenic, which is Reactome's "partial charge balancing".
- Levy, Seigneuret, Bluzat and Rigaud 1990 (PMID 2174042, J Biol Chem 265(32):19524-19534; **abstract only**, cut
  off by PubMed at 400 words before any ratio; licence: head table): "Additional evidence that the Ca2+ pump of
  sarcoplasmic reticulum operated as a Ca2(+)-H+ countertransport was provided by measurements of ATP-dependent
  intraliposomal alkalinization". It confirms the exchange and gives no number in the part read. The two papers
  share an author (Rigaud), so they are not two independent laboratories.
- Reactome R-HSA-427910, as the record quotes the held v98 export: "There is a counter transport of two or possibly
  three protons ensuring partial charge balancing." (licence unverified, above).

So "two or possibly three" has a measured value of two behind it. Both papers studied the skeletal-muscle pump
(ATP2A1); no measurement of the ratio for ATP2A2 was read, and applying it to all three genes is an inference from
one pump family. ATP2A2 is the gene that matters most to the neuronal graph, by one laboratory's statements: Sepulveda
et al. 2009 (PMID 19793975; read whole in this correction round through the Consensus full-text tool by its DOI;
rights line "Copyright © 2009 Society for Neuroscience") used "the SERCA2b antibody, directed against the major
SERCA isoform in neural cells", and Baba-Aissa et al. 1998 (PMID 9642673, Mol Chem Neuropathol 33(3):199-208, a
review; abstract only; licence: head table): "In the brain, the organellar-type Ca2+ transport ATPases are almost exclusively
transcribed from the SERCA2 gene", with "SERCA3 and SERCA2a are coexpressed along with SERCA2b in the Purkinje
neurons, but are weakly expressed in the other brain regions if present at all". The two share authors (Wuytack,
Raeymaekers; Leuven), so they are one laboratory; Sharp et al. 1993's abstract (No. 26) speaks of "the major brain
intracellular Ca(2+)-pumping ATPase" without naming the isoform. No source from a second laboratory was read for
this point; nothing in the recommendation depends on it.

The choice is not made for a numerical reason. In the graph the two forms differ only in currency edges (the
record's lines 383-384), so nothing propagates differently; the reason to write the protons is that the node then
states what the pump does.

**4. Confidence.** High that the exchange belongs on the node; moderate for the number two (one measurement read as
an abstract, on ATP2A1). The answer would change if a measurement at the pH of the ER lumen gave a different count,
or if the owner prefers that a currency participant be written only when its count is measured for the neuronal
isoform; then option (iii), without the luminal protons, is the fallback and the node's note should say that the
exchange exists and is not written.

**5. Moot or conditional.** Not moot. It rests on the owner's words of 8 December 2026 on the shared steps, "I
don't mean have two nodes in the graph. I meant have one node based on the two sources obviously.", which are not
yet in row 9.151 (No. 78); if the owner does not confirm the reading "one merged reaction node per shared step",
M1 falls away. MAR20212 is an added reaction, which the words of No. 1 do not name; row 9.151 on `origin/main`
(`cb96c447`) records that the rebuild waits for the owner's rulings on M1 to M4 (quoted at the head).

**6. For the owner beyond confirming.** Nothing to decide beyond the ruling itself. Because the rebuild waits for
it (row 9.151, quoted at the head), the record's engineering finding F3 matters to the build: v2.1.1 adds Ca2+[r] to Human-GEM, and unless the importer sends it to
the 9.75 store pool the rebuild would carry a second luminal calcium node beside the pool.

---

## No. 25. Item 21 transmitter and calcium record: M2

**1. The question.** Section 12 (line 846): "SPCA merged node: where its product lands"

**2. Recommended answer.** It depends on how the Golgi pair (No. 72) is ruled, so the answer is given under each
case:

- **If No. 72 is ruled (ii) (the pair stays on the currency node) or (iii) (the pair is left out): option (a).** The
  merged node's product stays the Golgi-lumen calcium as a currency sink, as on `main`.
- **If No. 72 is ruled (i) (a new Golgi store pool): option (b).** The product is that pool. In that case the SPCA
  node is the pool's one filling edge with direct support in neurons, and the compartment it fills is the SPCA1-only,
  trans side of the organelle; that bears on No. 75 (Q3) and is said there, not decided here.
- **Until No. 72 is ruled: option (a)**, which is what the record proposes ("The pass does not move it.").

The merged node itself is the same in every case: `Ca2+[c] + ATP[c] + H2O[c] -> Ca2+[Golgi lumen] + ADP[c] + Pi[c]
+ H+[c]`, one-way, genes ATP2C1 and ATP2C2.

**3. Reasoning and evidence.** A neuron does have a store filled by SPCA1: Sepulveda et al. 2009 (PMID 19793975;
read in full by the Golgi pair record, its section 4.1, and again whole in this correction round through the
Consensus full-text tool; rights line "Copyright © 2009 Society for Neuroscience", no licence type held by the
PubMed connector's copyright tool) found in mouse hippocampal neurons that silencing SPCA1 cut
the store that thapsigargin leaves "from 0.082 +/- 0.011 in control cells to 0.022 +/- 0.003 in SPCA1-interfered
neurons", "a significant reduction (76%) in this SERCA-independent, presumably mainly Golgi-derived Ca2+ release".
So a currency sink discards something real, and by physiology alone a pool is the closer form. Option (a) is still
recommended while no release step is ruled, for this reason, which is not a numerical one: a pool with one edge in
and none out holds calcium that can never return to the cytosol, so in the graph it behaves exactly as the sink
does and adds a node that states a store without the behaviour of one. That is the reasoning the code gives for
leaving the Golgi out of the stores of decision 9.75: a comment in
`mechanistic_pathway_learning/graph/reactome_import.py` (line 189 on `land-partD-1208`), as the record says, reads
"the graph holds its uptake pump (ATP2C1/2) and no release from it, so a Golgi pool would be a sink with one edge".
The words are the comment's; they are not in row 9.75 of `docs/open_decisions.md` on `origin/main`. The reasoning
still holds on the neuronal evidence: the Golgi pair record found
no release from the Golgi shown in a neuron (its section 5), and in the trans-Golgi "Ca2+ uptake is solely dependent
on the expression of SPCA1 whereas the SERCA is excluded" with the compartment "insensitive to IP3" (Lissandron et
al. 2010, HeLa cells, the record's section 3.1). What is given up under (a) is stated here so that it is not lost:
the neuron's SPCA1-filled store is not represented as a store.

*On the stoichiometry, which the record asks the owner to read M2 knowing.* The record's section 19.3 withdrew
UniProt's line as a source for 1 Ca2+ per ATP. This pass looked for a transport measurement and did not find one:
two PubMed searches (SPCA or PMR1 with stoichiometry or single-site wording, and with kinetics against SERCA1a)
returned nothing that states a ratio; Dode et al. 2005 (PMID 16192278, abstract; licence: head table) compares rates and
affinities with SERCA1a and gives no ratio; and the record's saved full text of Chen et al. 2023 (PMC9984183,
re-opened; licence sentence in the article: "Distributed under a Creative Commons Attribution NonCommercial License
4.0 (CC BY-NC)") holds no sentence on calcium moved per ATP, only the single binding site ("corresponding to the
second Ca2+-binding site in sarco/endoplasmic reticulum Ca2+-ATPase (SERCA)", abstract). So the ratio rests, as the
record says, on two curated models and one structure. The recommendation is to keep 1 Ca2+ per ATP: a pump with one
binding site cannot carry two ions per cycle, nothing read gives another number, and no alternative form is on
offer. The node's note should say that the ratio is structural and not measured.

**4. Confidence.** High for the conditional answer (the product follows the Golgi ruling). Moderate for the ratio. A
transport measurement of calcium per ATP for SPCA1 would settle the ratio; a release from the Golgi shown in a
neuron would make option (b) the answer even without a ruling on the pair.

**5. Moot or conditional.** Conditional on No. 72 as set out above, and on the owner's words of 8 December 2026 on
the shared steps being confirmed as read (No. 78). Not touched by Nos. 1 to 4, except that MAR20214 is an added
reaction, which the words of No. 1 do not name; row 9.151 on `origin/main` (`cb96c447`) records that the rebuild
waits for the owner's rulings on M1 to M4 (quoted at the head).

**6. For the owner beyond confirming.** The Golgi ruling itself (No. 72, with Nos. 73 to 77), which this pass was
not asked to answer. Nothing else.

---

## No. 26. Item 21 transmitter and calcium record: M3

**1. The question.** Section 12 (line 847): "ER release: two nodes by channel family, or one". Section 5.3 heading
(line 420): "ER release: one node or two (put to the owner, not chosen)"; line 444: "**Question M3 for the owner.**"

**2. Recommended answer.** **Option A**: two nodes, each merged with Human-GEM's genes for its family. `RCT_169683`
keeps ITPR1, ITPR2 and ITPR3 and `RCT_2855020` keeps RYR1, RYR2 and RYR3, each citing Human-GEM as a second source;
MAR20215 is not imported as a third node.

**3. Reasoning and evidence.** The two channel families are opened by different signals, are enriched in different
cell populations and in different parts of a neuron (while both occur in many neurons), and in at least one central
neuron draw on stores that behave as two. One node
would make a ryanodine-receptor perturbation and an IP3-receptor perturbation the same input, and would let IP3 gate
release through ryanodine receptors, which no source read supports. Beyond the record's sources (UniProt's function
lines for the six proteins, Reactome's separate regulators, Mak and Foskett 2015), this pass read three in neurons:

- Chen-Engerer et al. 2019 (PMID 31324793, Nat Commun 10(1):3223; full text through Europe PMC, PMC6642203, saved
  `C_item21_M_C_pages/public/a7cda277ad926619.txt`, read by keyword and not end to end; licence sentence: "This
  article is licensed under a Creative Commons Attribution 4.0 International License"): "We now demonstrate that in
  hippocampal CA1 pyramidal neurons IP3- and Ry-receptors are associated with two functionally distinct intracellular
  Ca2+ stores, respectively. While the IP3-sensitive Ca2+ store refilling requires Orai2 channels, Ry-sensitive Ca2+
  store refilling involves voltage-gated Ca2+ channels (VGCCs)."
- Sharp et al. 1993 (PMID 8392539, J Neurosci 13(7):3051-3063; abstract only; licence: head table), another
  laboratory, by antibody staining of rat brain: "IP3R is enriched in cerebellar Purkinje cells and hippocampal CA1
  pyramidal cells, while RyR is present at relatively low levels in these cells", and "Electron microscopy in the
  hippocampus reveals RyR in axons, dendritic spines, and dendritic shafts near dendritic spines while IP3R is
  primarily identified in dendritic shafts and cell bodies." These are the abstract's examples of difference; its
  general statement is weaker and belongs beside them: "IP3R and RyR occur in overlapping populations of neurons in
  widespread areas of the brain, but labeling is distinct in a number of areas", and it closes "These results
  suggest that the IP3- and ryanodine-sensitive Ca2+ pools have largely distinct roles in controlling intracellular
  Ca2+ levels, though in some sites they may interact to varying degrees." So the two families are found together
  in many neurons; what differs is where each is enriched and where in the cell it sits.
- Abdul-Ghani et al. 1996 (PMID 8899638, J Neurophysiol 76(4):2691-2700; abstract only; licence: head table), a
  third laboratory, rat dentate granule neurons: "In addition to the pool of intracellular Ca2+ that is mobilized by
  IP3, there is a distinct pool that is responsible for Ca(2+)-triggered Ca2+ release and is blocked by ryanodine or
  dantrolene." This sits beside a sentence of Chen-Engerer 2019, which writes that ryanodine-sensitive stores
  functionally separate from IP3-sensitive ones "have been previously reported in non-neuronal cells22,23 but not in
  central neurons8" (22, 23 and 8 are its reference numbers): Abdul-Ghani 1996's "distinct pool" in dentate granule
  neurons reads as such a report, 23 years earlier and by pharmacology. The two are not reconciled here (Chen-Engerer's
  reference 8 was not read). It bears on the observation in part 6 and not on option A.

The owner's words fit option A as the record says: each of two steps has one node built from the two sources.
Option A also leaves the graph's two release nodes as they are on `main`, so nothing is rebuilt for it.

**4. Confidence.** High. The answer would change only if the owner means by "one node" all ER release as one step,
which the record's reading of the words leaves open, or if a source showed that in neurons the two families are
gated together, which nothing read suggests.

**5. Moot or conditional.** Not moot. It rests on the owner's words of 8 December 2026 on the shared steps being
confirmed as read (No. 78). M4's option T2 is possible only under option B, so choosing A removes T2. MAR20215 is an
added reaction, which the words of No. 1 do not name; row 9.151 on `origin/main` (`cb96c447`) records that the
rebuild waits for the owner's rulings on M1 to M4 (quoted at the head).

**6. For the owner beyond confirming.** One thing the new reading raises, which is not M3 and is not proposed on
here: Chen-Engerer 2019 reports two functionally separate stores in CA1 pyramidal neurons, where the graph has one
ER store pool (decision 9.75) that both release nodes empty. The paper itself notes that the earlier view rests on
Purkinje neurons ("the hypothesis of Ry and IP3 receptors sharing the same Ca2+ pool is solely based on IP3 uncaging
experiments in cerebellar Purkinje", followed by its reference 4) and that the separation is "unexpected in view of the evidence that the ER
forms a continuous network in neurons", and a commentary asks whether both stores are in the ER at all (Peng and
Petersen 2019, PMID 31623868, abstract; licence: head table). It is one laboratory in one cell type, with Abdul-Ghani 1996's "distinct
pool" in dentate granule neurons beside it and Sharp 1993's "may interact to varying degrees" against reading the
separation as general. Whether the owner wants it looked at
as a question about the 9.75 pool is theirs to say; option A is the right answer to M3 either way, since two nodes
are needed before two stores could be.

---

## No. 27. Item 21 transmitter and calcium record: M4

**1. The question.** Section 12 (line 848): "TMCO1". Section 5.4 heading (line 458): "Where TMCO1 belongs"; line
489: "**Question M4 for the owner (options, not chosen).**"

**2. Recommended answer.** **(T1), by a narrow margin over (T3)**: a node of its own, "ER calcium leak through
TMCO1", `Ca2+[ER store] -> Ca2+[c]`, gene TMCO1, with no IP3 edge and no cytosolic-calcium gating edge, and with the
dispute over the mechanism written in the node's evidence note in the words of both sides. (T2) is ruled out by the
recommendation of option A for M3, and would be wrong under option B as well. The margin between T1 and T3 is small
enough that the owner should read part 3 as a weighing and not as a settled case.

**3. Reasoning and evidence.** Two things have to be kept apart: the *effect* of losing TMCO1 on the ER store, and
the *mechanism* of that effect. The sources agree on the first and disagree on the second.

*The effect: with TMCO1 lost or lowered, the ER store holds more calcium.*

- The channel's describers: Wang et al. 2016 (PMID 27212239, Cell 165(6):1454-1466; **abstract only**, re-read
  through the PubMed connector in this correction round; no PMC copy; licence: head table): TMCO1 "actively prevents Ca(2+) stores from
  overfilling", and "TMCO1 knockout mice reproduce the main clinical features of human cerebrofaciothoracic (CFT)
  dysplasia spectrum, a developmental disorder linked to TMCO1 dysfunction, and exhibit severe mishandling of ER
  Ca(2+) in cells." Its MeSH terms include "Intellectual Disability" and "Ataxia", and its cell lines are COS,
  HEK293 and HeLa.
- An independent laboratory: Bong et al. 2024 (PMID 39353922, full text read by the record, section 5.6, and its
  saved copy re-opened here, `cb7376a6b3ed00e1.txt`; CC BY 4.0 by the sentence the record quotes; breast cancer
  cells): "TMCO1 silencing also increased the endoplasmic reticulum Ca2+ levels with CPA treatment (Fig. 2D–F)",
  and, of release driven through a receptor, the sentence whole: "TMCO1 silencing did not significantly increase
  peak Ca2+ levels after ATP-mediated Ca2+ store release (Fig. 2G–J) but did increase both the area under curve and
  recovery rate (Fig. 2K, L)." So the receptor-driven release was **not** unchanged: its peak was, and the total
  released rose. That fits a fuller store. It does not show TMCO1 to be a step apart from the IP3 receptors, and it
  does not show by what mechanism the store is fuller. (The first version of this answer quoted only the first half
  of the sentence and drew "the receptor-driven release is unchanged" from it; that was wrong and is withdrawn.)

*The mechanism: a channel, or an indirect effect of the protein's other role.*

- For a channel: Wang 2016's abstract again: "TMCO1 undergoes reversible homotetramerization in response to ER
  Ca(2+) overloading and disassembly upon Ca(2+) depletion and forms a Ca(2+)-selective ion channel on giant
  liposomes." The liposome experiment is a direct observation of a channel, by one laboratory, read here only as an
  abstract. UniProt Q9UM00 carries it with that paper as its only citation: "In response to endoplasmic reticulum
  (ER) Ca2(+) overloading, assembles into a homotetramer, forming a functional calcium-selective channel
  facilitating Ca2(+) release (PubMed:27212239)" (saved `C_verify1_pages/6a4f2e744a6f724b.txt`; CC BY 4.0).
- Against it, from a laboratory independent of Wang's: McGilvray et al. 2020 (PMID 32820719, eLife; full text read
  by the record, saved copy re-opened here, `56c9243f3a7cb4e6.txt`), which found TMCO1 in a translocon that inserts
  multi-pass membrane proteins, writes: "Cells lacking TMCO1 show defects in Ca2+ handling, which has led to the
  proposal that TMCO1 functions as a Ca2+-channel (Wang et al., 2016). Our data reconcile these different
  observations, which likely result from biogenesis defects in hundreds of different multi-pass proteins." That is
  the authors' own position: the calcium defects likely follow from the translocon role and not from a channel. It
  is an inference in a structural paper. That paper measures no calcium, so it asserts the indirect route and does
  not show it; equally, it does not test or refute the liposome experiment. UniProt carries both functions, each
  with experimental evidence codes. (The first version of this answer quoted only the first of the two sentences,
  closed it before its citation, and glossed it "could be indirect"; the second sentence is the one that matters
  and is now quoted.)

*The brain.*

- Human genetics (abstracts read by this pass; licences: head table): loss of TMCO1 causes "a multiple congenital anomaly and
  intellectual disability syndrome" (Alanay et al. 2014, PMID 24194475), with epilepsy "as a characteristic feature
  of this syndrome" in a later family (Sharkia et al. 2019, PMID 31102500). So the gene matters to the human brain.
  These papers do not show by what mechanism, and a defect in the making of many membrane proteins would explain a
  developmental syndrome as well as a channel would.
- Expression: UniProt Q9UM00's tissue line, which the record sets against T1: "Widely expressed in adult and fetal
  tissues, with higher levels in thymus, prostate, testis and small intestine and lower levels in brain, placenta,
  lung and kidney (PubMed:10393320, PubMed:20018682)". Lower, not absent; the graph's expression flag decides
  whether the gene is carried at all.
- No source read measures store calcium in a neuron with TMCO1 changed: this pass's PubMed search (TMCO1 with
  neuron, brain or astrocyte; 13 records, all read as abstracts) found none, and the one neuronal experiment the
  record found is a null on neurite length (Yang et al. 2022).

*Why T2 is wrong.* The case rests on gating, which is the record's own ground (its lines 487-488: "By the sources,
TMCO1 opens on ER luminal calcium overload, not on IP3 and not on cytosolic calcium. So it is neither of Reactome's
two release steps."), and not on Bong 2024. By Wang 2016's abstract and UniProt's line, what opens TMCO1 is the
store's own content. Inside an IP3-receptor or ryanodine-receptor node it would inherit a gating it does not have.
This holds if TMCO1 is a channel; if McGilvray's reading is right it is not a release step at all, and T2 is wrong
for that reason instead.

*T1 against T3.* What each states and what each risks:

- T1 states the effect both functional sources report (TMCO1 lowered, store fuller), and with the right sign under
  either mechanism: on the node, less TMCO1 means less leak and a fuller store. What it also states is a calcium
  flux carried by TMCO1 itself. If McGilvray 2020's reading is right, that flux does not exist as written, and the
  node gives the right sign of the gene's effect for the wrong reason. The form otherwise fits the channel sources:
  a leak that grows with the store's content, which the store pool's mass action supplies, though the sources
  describe a threshold ("in response to ER Ca(2+) overloading") and a mass-action edge is graded.
- T3 states nothing. It omits an effect two laboratories measured in cells and a gene whose loss harms the human
  brain. It is the choice if a reaction node should stand only on a mechanism that an independent laboratory
  supports or that was seen in a neuron: neither holds here. The channel is one laboratory's, at the abstract
  level; the one independent laboratory that addresses the mechanism doubts it; expression in brain is on the low
  side; and no neuronal measurement exists.

The recommendation stays T1 for this reason: the dispute is over mechanism, the graph's use of the node is the
direction of a gene's effect on the store, both functional sources agree on that direction, and the one direct
experiment on mechanism (the liposome channel) is contradicted by an inference and not by a measurement. Leaving
the gene out for want of an independent replication would ask of this step what the graph does not ask of its other
single-gene steps. But the weighing is close, and it is closer than the first version of this answer said, because
that version did not put McGilvray's own sentence in front of the owner. The Golgi pair was held to a standard of
its own question (a store with a way in and a way out in neurons); this case is decided on its own evidence, as the
record says of the hold-out for MAR01389.

A form that would state exactly what the sources agree on (TMCO1 lowers the store's content, mechanism open) is a
signed edge from the gene to the store with no flux. The record does not offer it, and it is not proposed here; it
is named so that the owner knows neither T1 nor T3 says precisely "effect known, mechanism disputed".

**4. Confidence.** Low to moderate for T1 over T3, the lowest of the thirteen; high that T2 is wrong. One of the
conditions under which the first version said T1 would give way to T3 ("if a study showed the calcium effect to
follow from the translocon role") is asserted, though not shown, by McGilvray 2020. T1 would give way to T3 if a
study measured the calcium effect and traced it to the translocon role (for example a TMCO1 variant that keeps the
translocon and loses the channel, or the reverse), if Wang 2016's full text showed the store overfilling or the
channel recording to be weaker than its abstract says, or if a neuronal measurement found the store unchanged
without TMCO1. It would be strengthened by an independent recording of the channel, or by any measurement of store
calcium in a neuron or astrocyte lacking TMCO1.

**5. Moot or conditional.** Not moot. T2 depends on M3 (possible only under its option B). The whole question rests
on the owner's words of 8 December 2026 on the shared steps being confirmed as read (No. 78). MAR20215 is an added
reaction, which the words of No. 1 do not name; row 9.151 on `origin/main` (`cb96c447`) records that the rebuild
waits for the owner's rulings on M1 to M4 (quoted at the head).

**6. For the owner beyond confirming.** Two things.

- **The choice between T1 and T3 is closer than a confirmation.** If the owner holds that a reaction node must
  state a mechanism an independent laboratory supports, the answer is T3, with the exclusion recorded as a stated
  departure from upstream, as the record words it.
- **A page only the owner can open:** Wang et al. 2016, `https://doi.org/10.1016/j.cell.2016.04.051` (the
  publisher's page refused the reader by its robots file on 8 December 2026, as the record's section 18 states, and
  the refusal is respected). What to look for: the size of the store overfilling in the knockout cells, in which
  cells it was measured, whether any was a neuron, and how the liposome channel was recorded. T1 as recommended
  rests on that paper's abstract for the mechanism, and on it and Bong 2024 for the effect.

---

## No. 28. Item 21 transmitter and calcium record: C1

**1. The question.** Section 12 (line 850): "MAR07752 (GABA, cytosol to nucleus)"

**2. Recommended answer.** **(i)**: adopt v2.1.1, `4-aminobutyrate[c] <=> 4-aminobutyrate[n]`, reversible. No
corrections row is needed.

**3. Reasoning and evidence.** GABA is a molecule of 103 Da and the nuclear pore's barrier concerns
macromolecules, so GABA passes in both directions. The v2.0.1 form is the unphysiological one in a way that matters
to propagation: a one-way step into a compartment with no other reaction is a drain that removes cytosolic GABA and
never returns it, while the reversible form is a small reservoir that comes to balance with the cytosol. Option
(iii), dropping the reaction because it leads nowhere, would be a choice for tidiness and not for physiology, and
would need its own justification; the reversible form costs nothing and states what happens.

- Timney et al. 2016 (PMID 27697925, abstract, as the record quotes it; yeast; CC BY-NC-SA 3.0 by the article's
  own sentence, head table): the pore "forms a soft barrier to
  passive diffusion that intensifies gradually with increasing molecular mass".
- Upstream, pull request 1105: "flagged nuclear diffusions reversible" (Human-GEM, CC BY 4.0).

- Paine, Moore and Horowitz 1975 (PMID 1117994, Nature 254(5496):109-114; abstract only, three sentences, read
  whole; licence: head table; another laboratory, species and method than Timney 2016: tritiated dextrans in amphibian oocytes): "The
  envelope is a sieve, restricting molecular movement between the cytoplasm and nucleus. The patent radius of its
  pores is about 45å." A solute of 103 Da is far smaller than that opening (its size against 45 Å is general
  chemistry, not from a source read here).

**The second source.** The first version of this answer said that a second source was looked for and not found,
after four PubMed searches (the wordings are in the first progress log). The verification found one with a fifth
search (author Paine PL with "nuclear envelope permeability"), and it is the paper above, re-read here. So the pore
as a sieve open to small solutes has two independent sources, a measurement in yeast and one in amphibian oocytes.
As the record says, no source read measures GABA in a nucleus: the answer rests on two papers on the pore, on
upstream, and on the size of the molecule.

**4. Confidence.** High for the direction (reversible over one-way); nothing read is specific to GABA. It would
change only if a source showed a barrier to small solutes at the nuclear envelope, which would contradict the two
papers read.

**5. Moot or conditional.** Not moot. It is a changed reaction, so under the owner's answer to No. 1 the rebuild
waits for the ruling on it.

**6. For the owner beyond confirming.** Nothing.

---

## No. 29. Item 21 transmitter and calcium record: C2-C5

**1. The question.** Section 12 (line 851): "MAR04554, MAR06742, MAR06744, MAR06807 (condensations with
formaldehyde)"

**2. Recommended answer.** **(i) for each of the four**, decided one by one: adopt v2.1.1's one-way, spontaneous
condensation `amine + formaldehyde -> product + H2O`. No corrections row is needed.

| | reaction | amine | answer | sources for the direction |
|---|---|---|---|---|
| C2 | MAR04554 | serotonin | (i) | Musshoff 1996; Tandler 1986 (chemistry only) |
| C3 | MAR06742 | noradrenaline | (i) | Musshoff 1996; Cohen and Collins 1970 |
| C4 | MAR06744 | adrenaline | (i) | Musshoff 1996; Cohen and Collins 1970 |
| C5 | MAR06807 | dopamine | (i) | Musshoff 1996; Maruyama 2001; Cohen 1972 |

**3. Reasoning and evidence.** In each case the amine and formaldehyde close a ring, and every source read
describes the product forming from the amine; none describes the product giving the amine back. v2.0.1's reversible
form lets the graph make a transmitter from its condensation product, a synthesis route with no source. The record
found two sources for dopamine and one (Musshoff 1996) for the other three; this pass looked for a second for each.

- C3 and C4. Cohen and Collins 1970 (PMID 5461272, Science 167(3926):1749-1751; abstract, three sentences, read
  whole; licence: head table), a different laboratory from Musshoff's: "Epinephrine and norepinephrine condensed
  with acetaldehyde or with formaldehyde in dilute aqueous solution at neutral pH and room temperature to form
  1,2,3,4-tetrahydroiso-quinoline alkaloids. Similar condensation reactions occurred in cow adrenal glands perfused
  with dilute aldehyde solutions at 37 degrees C." That is a second source for the direction and for no enzyme,
  for both amines, in tissue. For noradrenaline, Collins and Origitano 1983 (PMID 6644300, abstract; licence: head table) also names the
  product, "a TIQ derived from norepinephrine and formaldehyde"; Collins is an author of both, so it adds no
  independent laboratory.
- C5. Beside the record's two sources, Cohen, Mytilineou and Barrett 1972 (PMID 5061251, abstract; licence: head table): the product "can be formed by condensation of dopamine with formaldehyde".
- C2. Tandler et al. 1986 (PMID 3733473, Histochemistry 85(1):67-72; abstract; licence: head table): the
  serotonin-formaldehyde conjugate "has the configuration of a tetrahydro-beta-carboline (THBC) ring structure",
  formed "in vitro and in tissues" (formaldehyde-fixed raphe neurons). This is fixation chemistry and not
  metabolism: it is a second source for what serotonin and formaldehyde form, not for the reaction in a living
  cell. For the living case serotonin still rests on Musshoff 1996 alone (PMID 8891913, abstract; licence: head table: "the serotonine
  condensation product 6-hydroxy-1,2,3,4-tetrahydro-beta-carboline" in human urine).

No source read measures the reverse reaction for any of the four. That the ring closure is not reversed in the
cell is the general chemistry of this condensation (a carbon-carbon bond is made) and is not taken from a source
read here.

**4. Confidence.** High for C3, C4 and C5; moderate to high for C2, where the second source is chemistry in fixed
tissue. Any of the four would change if a source showed its product reopening to the amine in tissue.

**5. Moot or conditional.** Not moot. All four are changed reactions, so the rebuild waits for the rulings on them
under the owner's answer to No. 1.

**6. For the owner beyond confirming.** Nothing.

---

## No. 30. Item 21 transmitter and calcium record: C6

**1. The question.** Section 12 (line 852): "MAR03848 (glycine to peroxisome gains PXMP2)"

**2. Recommended answer.** **(i)**: adopt, with PXMP2 as the catalyst of `glycine[c] <=> glycine[x]`, and a note on
the reaction that PXMP2 is one route of at least two. No corrections row is needed. This answers MAR03848 only.

**3. Reasoning and evidence.** Glycine (75 Da) crosses the peroxisomal membrane through unspecific pores, PXMP2 is
the one such pore identified, and losing it restricts the membrane's permeability in part. Neither option states
that exactly. Under (i) a change in PXMP2 changes glycine's passage, which is right in direction and overstated in
size, since passage continues without it. Under (ii) no gene bears on the passage, which says nothing where the
sources say something. (i) is the closer of the two. A gene rule cannot say "PXMP2 or a route with no gene", so the
overstatement is recorded in the note and not in the rule.

- Rokka et al. 2009 (PMID 19352492, PLoS One 4(4):e5090; **full text** read through the PubMed connector and
  Europe PMC, PMC2662417, saved `C_item21_M_C_pages/pmc_fulltext_PMC2662417_rokka2009.json` and
  `public/ef36d44bbbc7eb2a.txt`, read by keyword and not end to end; licence sentence: "This is an open-access
  article distributed under the terms of the Creative Commons Attribution License"): "The Pxmp2 knock-out mouse
  model allowed us to collect additional evidence for the presence of at least two types of channels in mammalian
  peroxisomes"; "Such a channel allows nearly free diffusion of ions and non-electrolytes with molecular masses of
  up to 200-300 Da across the membrane"; and, in the membranes of the knockout, "the fluctuations with a conductance
  increment of 1.3 nS in 1.0 M KCl were lost" while a 2.5 nS activity is reported beside it in the wild type.
  Glycine is named only as an example of a small solute (the legend of its Figure S7) and as the peroxisomal
  product of glycolic acid; its passage was not measured. All the functional work is on mouse liver.
- Antonenkov and Hiltunen 2006 (PMID 17045662, abstract; licence: head table): "the mammalian peroxisomal
  membrane is freely permeable to small solute molecules owing to the presence of pore-forming channels." This is
  the laboratory of Rokka 2009, and UniProt Q9NR77's line ("may contribute to the unspecific permeability of the
  peroxisomal membrane") rests on the same work. **So every measurement of PXMP2 as a pore traces to one
  laboratory** (Oulu).
- *The search for a source independent of that laboratory.* The first version said none "was found" without
  naming a search. Run in this correction round, PubMed connector, 8 December 2026: `PXMP2 OR "Pxmp2" OR "PMP22
  peroxisomal"` (57 records; the first 40 identifiers returned, nine read as abstracts, chosen by title) and
  `peroxisomal membrane permeability solutes channel review NOT Antonenkov[Author]` (2 records, both read). No
  second laboratory's measurement of PXMP2's channel was found. Two independent papers bear on it:
  - Charton, Plett and Linka 2019 (PMID 30761734, J Integr Plant Biol 61(7):817-835, a review from Duesseldorf;
    abstract, and the full text searched for PXMP2 in its Europe PMC copy; CC BY 4.0, head table), an independent reading of the field and not a measurement: "Smaller solutes with molecular
    masses below 300-400 Da, like the organic acids malate, oxaloacetate, and 2-oxoglutarate, are shuttled via
    non-selective channels across the peroxisomal membrane." Its full text says "the channel function of the mouse
    Pxmp2 protein has been verified (Rokka et al. 2009; Vapola et al. 2014)": both papers are the Oulu laboratory's,
    so the review reads that work and adds no measurement.
  - Singh et al. 2020 (PMID 31692262, FEBS J 287(9):1742-1757, Groningen; abstract, and the full text searched for
    PXMP2 in its Europe PMC copy; CC BY 4.0, head table), on the yeast member of
    the PXMP2 family, Pex37: "Introduction of human PXMP2 in H. polymorpha pex37 cells partially restored the
    peroxisomal phenotype, indicating that PXMP2 represents a functional homologue of Pex37", where that phenotype
    is one of peroxisome fission and segregation, and the cells without Pex37 "did not show aberrant growth on any
    of the tested carbon and nitrogen sources that are metabolized by peroxisomal enzymes, suggesting that Pex37
    may not fulfill an essential function in transport of these substrates or compounds required for their
    metabolism across the peroxisomal membrane." So an independent laboratory gives the family a second role and
    finds its yeast member not essential for solute passage. That agrees with "one route of at least two" and
    cautions against reading PXMP2 as the gate for glycine; it does not test the mammalian channel. Its
    introduction reads the Oulu work as a proposal ("both proteins were proposed to enable free diffusion of
    molecules with molecular masses up to 300 Da", of PXMP2 and yeast Pex11) and concludes of the family that its
    proteins "not only fulfill a function in solute transport, but in addition play roles in processes related to
    membrane shaping or organelle positioning".

**4. Confidence.** Moderate, and no higher: the channel is one laboratory's measurement, and the one independent
experimental paper found (on the yeast homologue) points to another role. The answer would change to a wider gene rule if the second channel is identified by a
source (the rule would then be PXMP2 or that gene), and the edge would matter little in the neuronal graph if PXMP2
is not expressed in brain, which no source read here states either way and which the expression flag decides.

**5. Moot or conditional.** Not moot; a changed reaction, so the rebuild waits for its ruling under No. 1. It is
tied to question C6b (sheet No. 71), which is not among the questions put to this pass: whether a peroxisomal pore
counts as a "pore" under decision 9.112. If the owner rules there that it does, the 9.112 switch governs how this
reaction is treated and the catalysis edge recommended here is read with that ruling.

**6. For the owner beyond confirming.** The same gene was added by upstream to 40 reversible peroxisomal
transports (the record's section 13.3). Only MAR03848 is in the sheet, because only it touches a transmitter node.
Under "Related decisions are decided one by one" this answer is not a ruling on the other 39; whether they are put
to the owner is the owner's to say.

---

## No. 31. Item 21 transmitter and calcium record: C7

**1. The question.** Section 12 (line 853): "MAR08433 (glycine cleavage product renamed)"

**2. Recommended answer.** **(i)**: adopt the protein-bound product, "[protein]-N6-(S-aminomethyldihydrolipoyl)
lysine", with MAR08434 changing with it.

**3. Reasoning and evidence.** In the glycine cleavage system the aminomethyl group never leaves the H protein:
it is carried on the protein's lipoyl arm from the P protein to the T protein. A free "S-aminomethyldihydrolipoamide"
is not an intermediate of the system. Two independent sources:

- UniProt P23378 (GLDC), as the record quotes its saved row: "N(6)-[(R)-lipoyl]-L-lysyl-[glycine-cleavage complex H
  protein] + glycine + H(+) = N(6)-[(R)-S(8)-aminomethyldihydrolipoyl]-L-lysyl-[glycine-cleavage complex H protein]
  + CO2" (CC BY 4.0).
- Kikuchi et al. 2008 (PMID 18941301, Proc Jpn Acad Ser B 84(7):246-263, a review; abstract read; licence sentence
  read in the article's Europe PMC copy, PMC3666648, saved `public/d4fa643feb4eb5fd.txt`: "This is an open access
  article distributed under the terms of the Creative Commons Attribution License"): "H-protein, a protein that
  carries the aminomethyl intermediate and then hydrogen through the prosthetic lipoyl moiety", and "aminomethyl
  moiety bound to lipoic acid of H-protein represents the intermediate".

**4. Confidence.** High. Nothing read supports the free form.

**5. Moot or conditional.** Not moot; a changed reaction under No. 1.

**6. For the owner beyond confirming.** Nothing.

---

## No. 32. Item 21 transmitter and calcium record: C8

**1. The question.** Section 12 (line 854): "MAR08607 (no longer makes glutamate; KYAT1)"

**2. Recommended answer.** **(i)**: adopt v2.1.1, `4-methylthio-2-oxobutanoic acid[c] + glutamine[c] ->
2-oxoglutaramate[c] + methionine[c]`, gene KYAT1. The reaction no longer makes glutamate.

**3. Reasoning and evidence.** A transaminase moves glutamine's alpha-amino group to the keto acid. What is left of
glutamine still carries its amide, so the product is 2-oxoglutaramate; glutamate would need the amide removed as
well, which is a second reaction (and v2.0.1's form had to consume two protons to balance). The lost glutamate edge
was not physiology. The product goes on to 2-oxoglutarate through NIT2 (MAR04114), which both releases hold.

- UniProt Q16773 (KYAT1; re-read by this pass through UniProt's REST service, saved `public/532eb6fa861f64be.txt`;
  CC BY 4.0): "3-phenylpyruvate + L-glutamine = 2-oxoglutaramate + L-phenylalanine" (EC 2.6.1.64). It confirms the
  product for glutamine transamination and, as the record says, does not list the methionine keto acid.
- Cooper 2004 (PMID 15016471, abstract, as the record quotes it; licence: head table): the enzyme is "present in most mammalian
  tissues, including brain" and one of its roles is "to close the methionine salvage pathway".
- Cooper et al. 2022 (PMID 36404951, Front Med; **full text read whole** through the PubMed connector, PMC9671947;
  licence sentence in the article's Europe PMC copy, saved `public/efee0173c6fa71a4.txt`: "This is an open-access
  article distributed under the terms of the Creative Commons Attribution License (CC BY)"): "The last step of the
  MSP is transamination of KMB to L-methionine. An important amine donor in this process is Gln", and, of the
  enzyme class, "Meister et al. showed that rat liver possesses a Gln transaminase (GT) that catalyzes the
  transamination of Gln to α–ketoglutaramate (KGM) in the presence of an α-keto acid acceptor". The second sentence
  is said of a rat liver glutamine transaminase and not of KYAT1 by name; the paper identifies its glutamine
  transaminases with KYAT1 and KYAT3 in the sentence quoted in part 6. Together these state the reaction for
  this substrate. The paper is from the laboratory of Cooper 2004, so it is **not an independent second source** for the
  substrate. The independent source (UniProt) supports the product and the enzyme class; the methionine keto acid as
  substrate rests on one laboratory.

**4. Confidence.** High that the reaction does not make glutamate. Moderate to high for KYAT1 with this substrate
(one laboratory, over decades). It would change only if a source showed a one-step route from glutamine to
glutamate by this enzyme, which the chemistry excludes.

**5. Moot or conditional.** Not moot; a changed reaction under No. 1, and the one that takes a transmitter edge
away, so the owner may want to see it singly.

**6. For the owner beyond confirming.** One observation, not a recommendation. Cooper et al. 2022 says the
methionine keto acid "is an excellent substrate of two mammalian Gln transaminases, namely GTK and L (GTL)", and
that these "are identical to enzymes other researchers have named kynurenine aminotransferase 1 (KAT1/KYAT1) and
kynurenine aminotransferase 3 (KAT3/KYAT3)". So upstream's rule (KYAT1 alone) may be short of KYAT3. UniProt Q6YP21
(KYAT3; same saved answer) names glutamine as an amino donor only in a line carrying the evidence tag
`ECO:0000250|UniProtKB:Q71RI9`, which marks it as inferred from another entry and not measured on the human
protein, and with glyoxylate as the acceptor: "Has transaminase activity towards L-kynurenine, tryptophan,
phenylalanine, serine, cysteine, methionine, histidine, glutamine and asparagine with glyoxylate as an amino group
acceptor (in vitro)". It does not list this keto acid, so the addition has one laboratory behind it and no second source. If the owner
wants it, it is a `reaction_gene_rule` row to be drafted after a second source is read; it is not proposed here.

---

## No. 33. Item 21 transmitter and calcium record: C9, C10

**1. The question.** Section 12 (line 855): "MAR10107, MAR12993"

**2. Recommended answer.** **C9 (MAR10107): (i) adopt; nothing to restore.** **C10 (MAR12993): (i) adopt**, the form
with `2 H2O[r]` on the left.

**3. Reasoning and evidence.**

- C9. By name, bounds and gene rule the reaction is the same in both releases; only a participant's id moved when
  upstream merged duplicate metabolite ids (the record's section 13.6, read from the two model files). There is no
  step to decide. It follows the id merge of the hyocholic acid family (the record's sections 3.8 and 15), whose
  removals are other sheet questions and outside this pass.
- C10. Turning a glutathione conjugate into a cysteine conjugate and free glutamate and glycine takes two
  hydrolyses, so two waters. Hanna and Anders 2019 (PMID 31944156, Crit Rev Toxicol 49(10):819-929, a review;
  abstract only; licence: head table): the pathway runs "by the sequential action of the glutathione transferases,
  gamma-glutamyltransferases, dipeptidases, and cysteine S-conjugate N-acetyltransferase to yield glutathione
  S-conjugates, l-cysteinylglycine S-conjugates, l-cysteine S-conjugates, and mercapturic acids". One step removes
  glutamate and one removes glycine, each with one water when the products are the free amino acids, as this
  reaction writes them. The record had only the arithmetic; this is a source for the two steps. Water is a currency
  node, so nothing propagates differently, and the reaction runs only when the model is given paracetamol.

**4. Confidence.** High for both.

**5. Moot or conditional.** Not moot in form: both are changed reactions under No. 1, so each needs the owner's
word, though C9 changes nothing.

**6. For the owner beyond confirming.** Nothing to decide. One observation on C10 that is in both releases and is
not part of the change: the reaction is written in the ER with no gene, while the two enzymes of these steps are
usually described at the cell surface (general knowledge, not from a source read here). It is noted so that it is
not mistaken for something this answer checked.

---

## No. 34. Item 21 transmitter and calcium record: C11

**1. The question.** Section 12 (line 856): "MAR08671 (pendrin 1:1)"

**2. Recommended answer.** **(i)**: adopt 1 iodide per chloride, `chloride[e] + iodide[c] -> chloride[c] +
iodide[e]`, SLC26A4.

**3. Reasoning and evidence.** Both sources the record read give 1:1 and an electroneutral exchange, and nothing
read gives 2:1:

- Shcheynikov et al. 2008 (PMID 18565999, abstract, as the record quotes it; oocytes; licence: head table): "SLC26A4 functions as a
  coupled, electroneutral I(-)/Cl(-), I(-)/HCO(3)(-) and Cl(-)/HCO(3)(-) exchanger with 1: 1 stoichiometry".
- UniProt O43511, as the record quotes its saved row: "Mediates electroneutral chloride-bicarbonate, chloride-iodide
  and chloride-formate exchange with 1:1 stoichiometry" (CC BY 4.0).

The two are independent by citation. UniProt's sentence ends "(PubMed:10644529, PubMed:15155570, PubMed:24051746,
PubMed:35601831)" (the row saved by the verification, `C_verify1_pages/91965fd4805a89aa.txt`, re-opened here), and
Shcheynikov 2008 (PMID 18565999) is not among the four. So the ratio has **two independent sources**: one
measurement read as an abstract, and a curated line resting on four other papers. Which of the four carries the 1:1
was not read; the record says of one of them, Yoshida et al. 2004 (PMID 15155570), that its abstract "shows the
exchange and gives no ratio". (The first version left the independence open and counted one measurement.) The consequence the
record names is the right one physiologically: at 1:1 the exchange moves no net charge, so the reaction stops
telling the membrane potential something that was an artefact of the 2:1 form.

**4. Confidence.** High. It would change only on a measurement of a different ratio.

**5. Moot or conditional.** Not moot; a changed reaction under No. 1.

**6. For the owner beyond confirming.** Nothing.

---

## No. 35. Item 21 transmitter and calcium record: C12

**1. The question.** Section 12 (line 857): "MAR00035, MAR07029, MAR07092, MAR07093, MAR07097 (chloride + H+)".
Section 13.9 (lines 1042-1043): "*Options (C12, one answer for the five unless the owner splits them):*"

**2. Recommended answer.** **(i) adopt, for each of the five.** Each was looked at singly and none differs: in each,
"hydrochloride" (MAM02144) becomes chloride (MAM01442) and a proton, with genes unchanged.

**3. Reasoning and evidence.** These five follow from a ruling the owner has already made. Row 9.151 on
`origin/main` records "**Step (3), chloride, ruled 5 December 2026** (the owner: "I accept fix A for chloride" ...
v2.1.1 annotates MAM01442 as chloride ... and retires MAM02144, hydrogen chloride, into it, its five reactions now
writing chloride and H+". Hydrogen chloride in water is chloride and a proton, so the new form is also the true
one. On the pin the build already treats the two ids as one node (`ION_POOL_ALIASES`, the record's section 13.9), so
the chloride node receives nothing new. No option (ii) is proposed by the record, because restoring MAM02144 would
contradict the ruling; this pass agrees.

**4. Confidence.** High.

**5. Moot or conditional.** Close to moot: the 5 December ruling already covers the five, and this answer only
confirms that each follows from it. They are changed reactions under No. 1. **One of the five is conditional on
another question:** upstream's later pull request 1177, which is in no release, changes MAR00035 again ("consumes
chloride and H+" becomes "does not", the record's finding F5). Whether such later forms are put beside v2.1.1's is
question U1 (sheet No. 12), which is not among the questions put to this pass. If the owner answers U1 so that
1177's forms are read, MAR00035 is looked at again then; adopting v2.1.1's form now is what the pin decision names.

**6. For the owner beyond confirming.** Nothing beyond U1.

---

## No. 36. Item 21 transmitter and calcium record: C13, C14

**1. The question.** Section 12 (line 858): "MAR20209, MAR20210 (added: 2-hydroxyglutarate with 3 Na+)"

**2. Recommended answer.** **(i) for each**: adopt MAR20209 and MAR20210 as upstream gives them, `3 Na+[e] +
2-hydroxyglutarate[e] -> 3 Na+[c] + 2-hydroxyglutarate[c]` for the (S) and the (R) form, SLC13A3, with a note on
each that the substrate rests on one laboratory. No corrections row and no new engineering is needed.

**3. Reasoning and evidence.** The two halves of each reaction have different support, and this pass found a
measured basis for the half the record had only as UniProt's "probable".

- *That NaDC3 carries both forms*: one laboratory, two papers, as the record says. Hagos et al. 2008 (PMID
  18365245, abstract; licence: head table; in PubMed's rendering of the prefixes, which stands for "L-, and D-2OHGA"): "Oocytes expressing
  the human (h) sodium-dicarboxylate cotransporter (NaDC3) showed sodium-dependent inward currents mediated by GA,
  3OHGA, L: -, and D: -2OHGA." Brauburger et al. 2011 (PMID 21264516, abstract; CC BY-NC 4.0 by the PubMed
  connector's copyright tool, source PMC): "D- and L-2OHGA, but not 3OHGA, showed affinities to NaDC3". Both forms
  are named in both papers, so C13 and C14 stand on the same evidence. Six PubMed searches for a second
  laboratory's measurement of 2-hydroxyglutarate on this transporter returned these two papers or nothing.
- *The 3 Na+*: measured on the human transporter, for other substrates, by one laboratory that is not Hagos's.
  Wang et al. 2000 (PMID 10794676, Am J Physiol Cell Physiol 278(5):C1019-30; abstract; licence: head table): "The Na(+)-to-succinate
  stoichiometry is 3:1", and "Simultaneous measurements of succinate-evoked charge transfer and radiolabeled
  succinate uptake in hNaDC3-expressing oocytes indicate a charge-to-succinate ratio of 1:1 for the transport
  process, suggesting a Na(+)-to-succinate stoichiometry of 3:1." Huang et al. 2000 (PMID 10992006, abstract; licence: head table; the
  same laboratory as Wang 2000): "The transport process was electrogenic and the Na(+):N-acetylaspartate
  stoichiometry was 3:1." **These two papers are not a source beside UniProt's line; they are its basis.** UniProt
  Q8WWT9 reads "Transports the dicarboxylate into the cell with a probable stoichiometry of 3 Na(+) for 1 divalent
  dicarboxylate, rendering the process electrogenic (PubMed:10794676, PubMed:10992006)" (saved
  `C_verify1_pages/91965fd4805a89aa.txt`, re-opened here). So what this pass added to the record's "probable" is
  the measurements behind it, read as abstracts: one laboratory, two substrates. The first version presented them
  as if they stood beside UniProt; they do not. For 2-hydroxyglutarate itself the ratio was not measured; Hagos
  2008's inward current shows the transport is electrogenic for it, which fits 3:1 and does not by itself prove it.
  Applying 3:1 to 2-hydroxyglutarate is an inference from the transporter's other substrates. The closest of those
  is glutarate, the parent compound, which UniProt also writes at three sodium ions, citing two further papers not
  read by this pass: "glutarate(out) + 3 Na(+)(out) = glutarate(in) + 3 Na(+)(in)" (RHEA:71955; evidence PubMed
  15561973 and 17356845).
- *In brain*: Huang et al. 2000, in two sentences that are quoted apart here because the first version joined them
  by an ellipsis so that the hybridization read as done in astrocyte cultures: "The functional expression of NaDC3
  in the brain was demonstrated by in situ hybridization and reverse transcription-polymerase chain reaction as well
  as by isolation of a full-length functional NaDC3 from a rat brain cDNA library." And, separately: "In addition,
  the expression of a Na(+)-coupled high-affinity dicarboxylate transporter and the interaction of the transporter
  with N-acetylaspartate were demonstrable in rat primary astrocyte cultures."

Option (ii), leaving the reactions out until a second laboratory is read, would omit a transport that one
laboratory measured directly by current and by affinity on the human protein, and would need a new corrections kind
or a deletion written into the build. Adopting with the limit stated is the closer to physiology and the simpler.

**4. Confidence.** Moderate: the substrate is one laboratory's; the sodium number is measured by one other
laboratory, for other substrates, and is the basis of UniProt's "probable". It would change if a second laboratory failed to see the transport, or if a measurement of charge per
2-hydroxyglutarate gave another ratio.

**5. Moot or conditional.** Not moot, but **the words of No. 1 do not name them**: these are added reactions, and
"group 1 and the changed reactions only" does not say whether the rebuild waits for a ruling on them. Row 9.151 on
`origin/main` (`cb96c447`) holds recorded words that bear on it, quoted at the head: the 7 December "my rulings" on
"what it proposes", the 8 December sentence that names M1 to M4 and not C13 or C14, and a status cell whose range
"(sheet Nos. 10 to 36)" includes this question. Since (i) is what the build does with no row at all, a rebuild that
did not wait would carry the recommended form.

**6. For the owner beyond confirming.** Whether the rebuild waits for a ruling on these two added reactions, read
with the recorded words above. (For the merged steps of Nos. 24 to 27 the row now records that it waits.)

---

## Summary

| No. | label | recommended answer | confidence |
|---|---|---|---|
| 24 | M1 | The proposed SERCA node with the luminal proton countertransport (2 H+ from the lumen; 1 H+ per Ca2+ measured, Yu 1993) | high for the exchange, moderate for the count |
| 25 | M2 | Option (a), the currency sink as on `main`, if the Golgi pair is ruled (ii) or (iii) or is not yet ruled; option (b), the pool, if it is ruled (i). Keep 1 Ca2+ per ATP, noted as structural | high for the condition, moderate for the ratio |
| 26 | M3 | Option A: two release nodes by channel family, MAR20215 not imported | high |
| 27 | M4 | T1 by a narrow margin over T3: TMCO1 on a leak node of its own, the mechanism dispute (channel, Wang 2016; indirect through the translocon role, McGilvray 2020) in its note; T2 wrong; Wang 2016's full text is for the owner to open | low to moderate for T1 over T3; high that T2 is wrong |
| 28 | C1 | (i) adopt the reversible form | high for direction; two independent papers on the pore, none on GABA |
| 29 | C2-C5 | (i) for each of the four: one-way condensation | high for C3, C4, C5; moderate to high for C2 |
| 30 | C6 | (i) adopt PXMP2 on MAR03848, noted as one route of at least two; this reaction only | moderate; the channel is one laboratory's |
| 31 | C7 | (i) adopt the protein-bound product | high |
| 32 | C8 | (i) adopt: 2-oxoglutaramate, KYAT1, no glutamate | high for the product, moderate to high for the substrate |
| 33 | C9, C10 | C9 (i) adopt, nothing changes; C10 (i) adopt the two waters | high |
| 34 | C11 | (i) adopt 1:1 | high; two independent sources |
| 35 | C12 | (i) adopt for each of the five, following the 5 December chloride ruling; MAR00035 again if U1 (No. 12) brings in pull request 1177 | high |
| 36 | C13, C14 | (i) adopt each, the substrate noted as one laboratory's; 3 Na+ is measured by one other laboratory for succinate and N-acetylaspartate (the basis of UniProt's "probable") | moderate |

**Left for the owner beyond confirming:** whether the rebuild waits for a ruling on the two added reactions of No.
36 (for M1 to M4, Nos. 24 to 27, row 9.151 on `origin/main` now records that it waits; the recorded words are
quoted at the head); the Golgi ruling (No. 72) that M2 follows; for M4, the choice between T1 and T3, which is
close, and Wang et al. 2016 to open (`https://doi.org/10.1016/j.cell.2016.04.051`); and two things raised and not
proposed (the two-store finding of Chen-Engerer 2019 against the single 9.75 pool, and KYAT3 as a possible second
gene for MAR08607).

**Sources quoted from PubMed carry their DOIs** in `C_item21_M_C.bib` (19 drafted entries for the sources new to
this pass: 15 from the first version and 4 added in the correction round, Paine 1975, Baba-Aissa 1998, Singh 2020
and Charton 2019) and in the records for the others.

---

## Corrections after verification round 1

Made on Fable 5.2 (`claude-fable-5-2`) on 8 December 2026, answering `C_item21_M_C.verify_round1.md`. Each finding was
checked against its source again before the text was changed; all are accepted (the report's two blocking findings
and eleven minor points), and none is disputed. Read
in this round: the record's saved Bong 2024 and McGilvray 2020 full texts; the verification's saved UniProt rows
(Q9UM00, O43511, Q8WWT9, Q9NR77, P23378) and this pass's own (Q16773, Q6YP21); the saved Chen-Engerer 2019 and Cooper
2022 full texts; row 9.151 and the absence of the quoted phrase from `docs/open_decisions.md` on `origin/main`
(`cb96c447`); `reactome_import.py` line 189; according to PubMed (connector), the abstracts of Wang 2016, Sharp 1993,
Huang 2000, Hagos 2008, Sepulveda 2009, Paine 1975, Baba-Aissa 1998 and 1996, and nine records of the PXMP2 search;
Sepulveda 2009 whole through the Consensus full-text tool; the copyright tool for 28 PMIDs; Crossref's records of 28
DOIs; Europe PMC's records of the same 28; and the Europe PMC full texts of Timney 2016, Brauburger 2011, Singh 2020 and Charton 2019 for their licence
statements. The log is `C_item21_M_C.fix_round1.progress.md`.

**Blocking.**

1. **No. 27 (M4), finding B1: two sources reported short.** Confirmed in the saved copies. The Bong 2024 sentence
   is now quoted whole ("... but did increase both the area under curve and recovery rate (Fig. 2K, L)."), and the
   conclusion "the receptor-driven release is unchanged" is withdrawn in the text. McGilvray 2020's own position is
   now quoted ("Our data reconcile these different observations, which likely result from biogenesis defects in
   hundreds of different multi-pass proteins."), with the citation "(Wang et al., 2016)" restored to the sentence
   before it, and it is said that this is an inference of a structural paper that measures no calcium. The case
   against T2 now rests on TMCO1's gating (the record's lines 487-488, Wang 2016's abstract and UniProt Q9UM00) and
   not on Bong 2024. UniProt Q9UM00's "lower levels in brain" line is in the weighing. Parts 2 to 6 are rewritten:
   the effect and the mechanism are separated, T1 and T3 are weighed with McGilvray's sentence in view, **the
   recommendation stays T1 but "by a narrow margin over (T3)", the confidence is lowered from "moderate" to "low to
   moderate"**, the conditions for T3 are restated (one of the first version's conditions is asserted, though not
   shown, by McGilvray 2020), and part 6 tells the owner that the choice is closer than a confirmation. A form
   neither option gives (a signed edge with no flux) is named and not proposed.
2. **Head, finding B2: the licence paragraph.** Confirmed: the copyright tool answers now. The paragraph is
   replaced by four tables giving, per source, the article's own sentence where one was read (Timney 2016,
   Brauburger 2011, Singh 2020, Charton 2019, beside the six of the first version), the rights line and Crossref's
   deposited licence address where only those exist, and for eleven sources still unverified the routes tried and
   the DOI for the owner. Of the four PMC copies the finding names, Timney 2016's statement was read; Europe PMC's
   `fullTextXML` answered HTTP 500 or 502, or timed out, on every try for Yu 1993, Sharp 1993 and Sepulveda 2009
   (five tries each over about twenty-five minutes) and Shcheynikov 2008 (six), which is transient by the rule and
   is owed again; Europe PMC's own records mark the first three "isOpenAccess": "N" and list no PMC copy for the
   fourth, so the service may not serve them at all. The
   publishers' pages were tried for the eleven: four hosts refused by their robots files (respected) and Elsevier's
   resolver served a page with no article. The per-answer tags now read "licence: head table", and the `.bib` notes
   carry the routes.

**Minor.**

3. **No. 24 (M1): "ATP2A2, the pump of neurons" had no source.** The phrase is removed; Sepulveda 2009's sentence
   ("the SERCA2b antibody, directed against the major SERCA isoform in neural cells", confirmed in the full text)
   and Baba-Aissa 1998's abstract are quoted, and said to be one laboratory.
4. **No. 25 (M2): words attributed to decision 9.75.** Confirmed: the phrase is a comment at line 189 of
   `mechanistic_pathway_learning/graph/reactome_import.py` and occurs nowhere in `docs/open_decisions.md` on
   `origin/main`. The attribution is corrected and the comment quoted at greater length.
5. **No. 26 (M3): "sit in different neurons" overstated Sharp 1993.** Confirmed in the abstract. The sentence now
   says the families are enriched in different populations while both occur in many neurons, and the abstract's
   "overlapping" sentence and its closing "may interact to varying degrees" are quoted.
6. **No. 26 (M3): Chen-Engerer 2019 beside Abdul-Ghani 1996.** Confirmed in the saved full text ("but not in
   central neurons8"). The two are set side by side in one place and in part 6; they are not reconciled.
7. **No. 28 (C1): a second source exists.** Confirmed: Paine, Moore and Horowitz 1975 (PMID 1117994) re-read; it
   is added, the statement that none was found is corrected, and the confidence line and the summary row follow. A
   bibliography entry is drafted.
8. **No. 30 (C6): no search was logged.** Confirmed. Two PubMed searches were run and are named in the answer. No
   second laboratory's measurement of the channel was found; two independent papers are added (Charton 2019, a
   review that cites only the Oulu work for the channel; Singh 2020, which gives the family's yeast member a role in
   fission and finds it not essential for solute passage). The recommendation stands at moderate confidence.
9. **No. 32 (C8): "by similarity" in quotation marks; the Cooper 2022 quotation.** Confirmed in the saved row and
   full text. The quotation marks are gone and the evidence tag is named with UniProt's actual sentence; the Cooper
   quotation is given in full and said to be of a rat liver glutamine transaminase, not of KYAT1 by name.
10. **No. 34 (C11): independence left open.** Confirmed in the saved row: UniProt's 1:1 sentence cites four papers
    and not Shcheynikov 2008. The answer now counts two independent sources.
11. **No. 36 (C13, C14).** (a) Confirmed: Wang 2000 and Huang 2000 are the two papers UniProt's "probable
    stoichiometry" cites; the answer now says they are its basis and one laboratory. (b) The Huang 2000 quotation
    is given as its two sentences. (c) The Hagos 2008 quotation is given in PubMed's rendering ("L: -, and D:
    -2OHGA") and that is said. (d) UniProt's glutarate line at 3 Na+ (RHEA:71955, citing two papers not read) is
    added as the closest analogue.
12. **Head and Nos. 24 to 27 and 36: the rebuild.** The recorded words of row 9.151 are now quoted at the head
    beside the owner's answer to No. 1. **`origin/main` moved after the verification was written** (to `cb96c447`;
    commit `e3eec057` recorded the owner's answers to Nos. 1 to 4), and the row now also says the rebuild "still
    waits for the rulings on ... the merged calcium-store steps M1 to M4 (sheet Nos. 10 to 12 and 24 to 27), under
    the 7 December words "my rulings"" with the owner's "Yes, as you read it". So for Nos. 24 to 27 the question the
    first version raised is recorded as answered, and their parts 5 and 6 say so; for No. 36 it stays the owner's,
    and the answer does not decide it.
13. **The first progress log: "Rigoni" for Rigaud.** Confirmed against the PubMed record (Yu X, Carroll S, Rigaud
    JL, Inesi G). A dated correction line is added at the end of `C_item21_M_C.progress.md`; the entry itself is
    left as written.

**Refusals and transients in this round.** Refused by robots files and respected: journals.physiology.org,
www.science.org, www.nature.com, link.springer.com. Transient and repeated: Europe PMC (HTTP 500, 502, 503 and
timeouts; four of eight full texts and both searches were read in the end, and four full texts are owed again),
Crossref (HTTP 429, all 28 read in the end). No check that the visitor is human was met. Text addressed to an assistant: the PubMed connector's results
carry a notice to attribute PubMed and link DOIs, which is the connector's terms and is followed (the sources are
named as PubMed records and their DOIs are in the `.bib` file and the licence tables); no article page carried such
text. Nothing of the owner's went into a request.
