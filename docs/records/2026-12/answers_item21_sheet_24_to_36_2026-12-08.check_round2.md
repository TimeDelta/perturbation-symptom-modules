# Verification round 2 of `C_item21_M_C.md` (answers to sheet Nos. 24 to 36)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`). Independent check of the answers as corrected after round 1,
before the session brings them to the owner. Nothing in the repository was edited and nothing was committed. The
progress log is `C_item21_M_C.verify_round2.progress.md` beside this file; the quotation script is
`C_verify2_tools/q.py` and the one page saved here is in `C_verify2_pages/`.

**Verdict: sound.** Nothing blocking remains. Both blocking findings of round 1 and its eleven minor points were
resolved correctly, every passage changed since was checked against its source, and no recommendation is shown
wrong. Seven minor points follow; the first is the one the session should act on before the owner reads No. 27.

## 1. Round 1's findings, one by one

| finding | resolved? | how it was checked here |
|---|---|---|
| B1, No. 27 (M4): Bong 2024 and McGilvray 2020 reported short | yes | Both sentences are now quoted whole and are in the record's saved copies (`cb7376a6b3ed00e1.txt`, `56c9243f3a7cb4e6.txt`). The inference "the receptor-driven release is unchanged" is withdrawn in the text; the case against T2 rests on gating (record lines 487-488, Wang 2016's abstract, UniProt Q9UM00). UniProt's tissue line is in the weighing. The recommendation is T1 "by a narrow margin over (T3)" at "low to moderate" confidence, and part 6 tells the owner the choice is closer than a confirmation. The weighing follows from the evidence as now stated and rules nothing. |
| B2, head: licences | yes, with minor points 2 and 3 | Every cell of the four tables agrees with the saved Crossref summary, the saved Europe PMC records (`7af1fb3a406f07d9.txt`, `9196801c58266b11.txt`), the copyright-tool extract and the four licence sentences in the saved full texts (Timney, Brauburger, Singh, Charton). The Springer refusal, which the fix round's own log shows only as an http redirect, was confirmed here: `https://link.springer.com/article/10.1007/BF00508655` is refused by the robots file. |
| minor 1 (No. 24, "the pump of neurons") | yes | According to PubMed, Baba-Aissa et al. 1998 ([DOI](https://doi.org/10.1007/BF02815182)) holds the three sentences quoted; the one-laboratory statement is right (Wuytack and Raeymaekers are authors). |
| minor 2 (No. 25, words attributed to 9.75) | yes | The words are the comment at line 189 of `mechanistic_pathway_learning/graph/reactome_import.py`, quoted exactly. |
| minors 3, 4 (No. 26) | yes | According to PubMed, Sharp et al. 1993 ([DOI](https://doi.org/10.1523/JNEUROSCI.13-07-03051.1993)) holds the "overlapping populations" and "may interact to varying degrees" sentences as quoted; Chen-Engerer 2019's "but not in central neurons8" is in the saved full text; Abdul-Ghani et al. 1996 ([DOI](https://doi.org/10.1152/jn.1996.76.4.2691)) holds the "distinct pool" sentence. |
| minor 5 (No. 28, second source) | yes | According to PubMed, Paine, Moore and Horowitz 1975 ([DOI](https://doi.org/10.1038/254109a0)): the abstract is three sentences and the two quoted are there. |
| minor 6 (No. 32) | yes | UniProt Q6YP21's sentence and its tag `ECO:0000250|UniProtKB:Q71RI9` are in `532eb6fa861f64be.txt`; the Cooper 2022 sentence on Meister's rat liver enzyme is in `efee0173c6fa71a4.txt`. |
| minor 7 (No. 34) | yes | O43511's sentence ends with the four PubMed ids given, 18565999 not among them. |
| minor 8 (No. 36) a to d | yes | Q8WWT9's "probable stoichiometry" line cites 10794676 and 10992006; according to PubMed, Huang et al. 2000 (PMID 10992006; the PubMed record holds no DOI) has the two sentences apart as now quoted, Hagos et al. 2008 ([DOI](https://doi.org/10.1007/s00424-008-0489-2)) reads "L: -, and D: -2OHGA", and Wang et al. 2000 ([DOI](https://doi.org/10.1152/ajpcell.2000.278.5.C1019)) holds both 3:1 sentences; the glutarate line (RHEA:71955, PubMed 15561973 and 17356845) is in the saved row. |
| minor 9 (the rebuild) | yes | Row 9.151 on `origin/main` holds each passage quoted at the head: the 7 December "my rulings" sentence, the 8 December sentence naming M1 to M4 with "Yes, as you read it", and the status cell with "(sheet Nos. 10 to 36)". The answers leave C13 and C14 to the owner. See minor point 6 on the hash. |
| minor 10 (No. 30, the search) | yes | The two searches are named. According to PubMed, Singh et al. 2020 ([DOI](https://doi.org/10.1111/febs.15123)) and Charton et al. 2019 ([DOI](https://doi.org/10.1111/jipb.12790)) hold the abstract sentences quoted; the full-text sentences ("both proteins were proposed", said of mammalian PXMP2 and yeast Pex11; "not only fulfill a function in solute transport"; "has been verified (Rokka et al. 2009; Vapola et al. 2014)") are in the saved copies in the context the answer gives. |
| minor 11 ("Rigoni") | yes | A dated correction line closes `C_item21_M_C.progress.md`. |

## 2. What else was checked and holds

- **Questions.** The thirteen question quotations match the sheet (lines 429 to 638); every listed question is
  answered, C2 to C5, C9 and C10, the five of C12, and C13 and C14 each singly.
- **The owner's words.** "1 group 1 and the changed reactions only", "3 accept suggestions", "Yes, option (i)",
  "5-36 ask Fable", "Back to me first (Recommended)" are as the brief gives them; "I don't mean have two nodes in the
  graph. I meant have one node based on the two sources obviously." is as the Golgi record (line 685) carries it. No
  answer rules, and none decides what the owner has not delegated: the wait for C13 and C14, the Golgi ruling, the
  39 other PXMP2 transports, the two-store observation and KYAT3 are each left to the owner in words.
- **Nos. 1 to 4.** The moot and conditional statements hold: C1 to C12 are changed reactions; for M1 to M4 the row
  now records the wait; No. 3's option (i) and Nos. 2 and 4 do not touch the thirteen (No. 4 is about the item 37a
  pores of MAR11311, not the peroxisomal pore of C6, which the answer ties to No. 71 instead).
- **Quotations.** 46 quotations from saved copies compared by script (all present): Bong 2024, McGilvray 2020,
  UniProt Q9UM00, O43511, Q8WWT9, Q9NR77, Q16773 and Q6YP21, Chen-Engerer 2019, Cooper 2022, Rokka 2009, Kikuchi
  2008, Timney 2016, Brauburger 2011, Singh 2020, Charton 2019 and Chen 2023. According to PubMed (connector,
  `get_article_metadata`, 8 December 2026), the abstracts of the twelve records re-fetched here hold every sentence
  quoted from them, including Yu et al. 1993 ([DOI](https://doi.org/10.1016/S0006-3495(93)81489-9)), Levy et al. 1990
  (PMID 2174042; no DOI in the PubMed record; truncated at 400 words as the answer says) and Wang et al. 2016
  ([DOI](https://doi.org/10.1016/j.cell.2016.04.051)), whose MeSH terms and cell lines are as stated.
- **Record lines.** 383-384, 412-416 ("The pass does not move it."), 487-488 and 1036 (Yoshida 2004) read as quoted.
- **Unchanged answers.** Nos. 29, 31, 33 and 35 differ from the first version only in their licence tags.
- **Physiology.** Each answer still chooses the form closer to physiology or says why not: M2's option (a) is argued
  from the graph having no release step for the pool (stated as not numerical, with what is given up named); M4's
  T1 is argued on the sign of a gene's effect with the mechanism dispute put in front of the owner; C6 states the
  overstatement a single-gene rule makes. Related questions are decided singly.
- **Bibliography.** 19 entries; the four new ones agree with the PubMed records fetched here and with the saved
  Europe PMC answer.
- **The other word for a therapeutic compound** occurs in none of the answers, the `.bib` or the logs.

## 3. Minor points

1. **No. 27 (M4): the record and the sheet still carry the reading the answer withdrew.** Section 5.6 of the item
   21 record (lines 525-527) says Bong 2024 "finds the receptor-driven (IP3) release peak unchanged, which fits
   TMCO1 being a step apart from IP3-receptor release (bears on T1 against T2)", and quotes McGilvray's sentence
   closed after "channel" without the sentence that follows it (lines 531-533); the sheet's context for No. 27
   repeats "bears on T1 against T2". The answer corrects "the first version of this answer" and does not say that
   the record needs the same dated correction. The owner will read the sheet's context beside the answer, so one
   sentence in part 6 should say so, and the correction to the record is the session's to make (this pass may not
   edit it). The answer's own text is right.
2. **Head, second licence table (Yu 1993, Levy 1990, Dode 2005, Antonenkov and Hiltunen 2006, Hanna and Anders 2019,
   Collins and Origitano 1983).** The rule asks for the address for the owner beside an unverified licence; this
   table gives none (the DOIs are in the `.bib` and in round 1's report), and the publisher's page (route e) was not
   tried for these six. Tried here on 8 December 2026 with `experiments/read_public_page.py`:
   `https://doi.org/10.1074/jbc.M506181200` led to linkinghub.elsevier.com's redirect page with no article (saved
   in `C_verify2_pages/`); `https://www.jbc.org/article/S0021-9258(17)45404-4/fulltext` was refused by the robots
   file (respected); `https://doi.org/10.1080/10408444.2019.1692191` (www.tandfonline.com) and
   `https://doi.org/10.1111/j.1471-4159.1983.tb00866.x` (onlinelibrary.wiley.com) answered HTTP 403, a refusal or a
   check that the visitor is human (respected). So the six stay "not verified by a sentence"; add the route and the
   DOI addresses to the table.
3. **Head, the four full texts "owed again".** Repeated here once each: Europe PMC `fullTextXML` answered HTTP 500
   for PMC1262440, PMC6576698, PMC6666140 and PMC2538934. The PubMed connector's full-text tool, asked for
   PMC2538934, answered "PMC sent no full text ... Some publishers do not let PMC give out their full text as XML".
   That supports the answer's own guess that the service does not serve these copies; say so, so that the session
   does not keep the retries open indefinitely. According to PubMed, the abstract of Shcheynikov et al. 2008
   ([DOI](https://doi.org/10.1113/jphysiol.2008.154468)) returned with it holds the 1:1 sentence of No. 34.
4. **Head, licences of the records' sources quoted without a tag.** McGilvray 2020 (CC BY; the sentence is in the
   record, line 529, and in the saved copy) and Lissandron 2010 (No. 25; the Golgi record, line 486, holds it as
   **unverified** beyond "Freely available online through the PNAS open access option.") are quoted in the answers
   with no licence beside them and are not in the head tables. One line naming where each record states them would
   close it.
5. **Head, "What was read".** The counts ("41 PubMed records as abstracts ..., four full texts, and one UniProt
   answer") are the first pass's; the correction round read more (listed in the closing section). Say "in the first
   pass".
6. **Head and Nos. 24 to 27, 36: the hash.** `origin/main` is now `a317d31f`; `docs/open_decisions.md` is unchanged
   since `cb96c447` (the diff between the two touches `CLAUDE.md` only), so every quotation of row 9.151 stands.
   Worth a clause if the file is edited again.
7. **No. 25 (M2): the Sepulveda quotation's rendering.** The answer writes "0.082 +/- 0.011 ... 0.022 +/- 0.003 in
   SPCA1-interfered neurons" inside quotation marks where the source, as round 1 read it, has "±" and
   "SPCA1interfered". Either give the source's characters or say the rendering is the answer's, as was done for
   Hagos 2008.

## 4. Answer by answer

| No. | label | result |
|---|---|---|
| 24 | M1 | stands |
| 25 | M2 | stands; minors 4, 7 |
| 26 | M3 | stands |
| 27 | M4 | stands as rewritten (T1 by a narrow margin, the owner's to weigh); minor 1 |
| 28 | C1 | stands |
| 29 | C2-C5 | stands, unchanged |
| 30 | C6 | stands |
| 31 | C7 | stands, unchanged |
| 32 | C8 | stands |
| 33 | C9, C10 | stands, unchanged |
| 34 | C11 | stands |
| 35 | C12 | stands, unchanged |
| 36 | C13, C14 | stands |
| head | licences, Nos. 1 to 4 | stands; minors 2, 3, 4, 5, 6 |

## 5. Refusals, transients, and text addressed to an assistant

Refused and respected in this round: link.springer.com and www.jbc.org (robots files); www.tandfonline.com and
onlinelibrary.wiley.com (HTTP 403). Transient: Europe PMC `fullTextXML`, HTTP 500, four addresses, once each. The
PubMed connector's results carry a notice telling the reader to attribute PubMed and link DOIs; it is the
connector's terms and is followed above. No article page carried text addressed to an assistant. Nothing of the
owner's went into a request.
