# Verification round 1 of `C_item21_M_C.md` (answers to sheet Nos. 24 to 36)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`). Independent check of the Fable pass's answers before the session
brings them to the owner. Nothing in the repository was edited and nothing was committed. The progress log is
`C_item21_M_C.verify_round1.progress.md` beside this file; the two pages read here are in `C_verify1_pages/`.

**Verdict: fix.** Two blocking findings. One is in No. 27 (M4), where two sources are reported short of what they say,
both times in the direction of the recommendation. The other is the licence paragraph, which leaves most of the
abstract-only sources unasked although the route answers. No quotation is absent from its source, no model form is
wrong, and none of the thirteen recommendations is shown wrong; twelve stand as written or with a minor addition, and
No. 27's may stand once its evidence is restated. Eleven minor points follow.

## 1. What was checked and holds

- **Questions.** All thirteen (Nos. 24 to 36) are answered in the six-part form. Each question quotation matches the
  sheet (`owner_questions_1208.md`, lines 429 to 638) and the record's section 12 table (lines 854 to 867 of the
  record as it now stands; the sheet's "line 845" numbering is the sheet's and is kept by the answers).
- **The owner's words of 8 December** ("1 group 1 and the changed reactions only", "3 accept suggestions", "Yes,
  option (i)", "5-36 ask Fable", "Back to me first (Recommended)", and "I don't mean have two nodes in the graph. I
  meant have one node based on the two sources obviously.") are quoted exactly as the brief and the records give
  them. The answers rule nothing and record nothing; each says it is a recommendation.
- **Nos. 1 to 4.** The reading holds: C1 to C12 are changed reactions; C13, C14 and the three merged steps are added
  reactions, which the sheet itself notes the wording of No. 1 does not name (its note to No. 36). Nos. 2, 3 and 4 do
  not bear on the thirteen. No answer is made moot by them.
- **Model files.** v2.0.1 (`pores37a/reconcile/src_22e7e6e9/data/raw/Human-GEM/model`, version 2.0.1, 26 March 2026)
  and v2.1.1 (`hg_update/v2.1.1/model`, version 2.1.1, 7 October 2026) printed with the record's `show_reactions.py`
  for all 21 reaction ids: every equation, direction, gene rule and reference the answers state is as stated
  (MAR20212, MAR20214, MAR20215, MAR07752, the four condensations, MAR03848 gaining PXMP2, MAR08433, MAR08607 with
  KYAT1, MAR10107 identical by name, MAR12993 gaining `2 H2O[r]`, MAR08671 at 1:1, the five chloride reactions,
  MAR20209 and MAR20210 with 3 Na+ and SLC13A3).
- **Abstracts.** According to PubMed (connector, `get_article_metadata`, 8 December 2026), every abstract quotation
  is in the abstract named: Yu 1993 ([DOI](https://doi.org/10.1016/S0006-3495(93)81489-9)), Levy 1990 (PMID 2174042;
  the PubMed record holds no DOI), Dode 2005 ([DOI](https://doi.org/10.1074/jbc.M506181200)), Chen-Engerer 2019
  ([DOI](https://doi.org/10.1038/s41467-019-11207-8)), Sharp 1993
  ([DOI](https://doi.org/10.1523/JNEUROSCI.13-07-03051.1993)), Abdul-Ghani 1996
  ([DOI](https://doi.org/10.1152/jn.1996.76.4.2691)), Peng and Petersen 2019
  ([DOI](https://doi.org/10.1016/j.tins.2019.09.003)), Wang 2016 ([DOI](https://doi.org/10.1016/j.cell.2016.04.051)),
  Alanay 2014 ([DOI](https://doi.org/10.1002/ajmg.a.36248)), Sharkia 2019
  ([DOI](https://doi.org/10.1002/ajmg.a.61168)), Timney 2016 ([DOI](https://doi.org/10.1083/jcb.201601004)), Cohen
  and Collins 1970 ([DOI](https://doi.org/10.1126/science.167.3926.1749)), Collins and Origitano 1983
  ([DOI](https://doi.org/10.1111/j.1471-4159.1983.tb00866.x)), Cohen 1972
  ([DOI](https://doi.org/10.1126/science.175.4027.1269)), Tandler 1986 ([DOI](https://doi.org/10.1007/BF00508655)),
  Musshoff 1996 ([DOI](https://doi.org/10.1016/0378-4347(96)00106-5)), Antonenkov and Hiltunen 2006
  ([DOI](https://doi.org/10.1016/j.bbamcr.2006.08.044)), Kikuchi 2008 ([DOI](https://doi.org/10.2183/pjab.84.246)),
  Cooper 2004 ([DOI](https://doi.org/10.1016/j.neuint.2003.12.002)), Hanna and Anders 2019
  ([DOI](https://doi.org/10.1080/10408444.2019.1692191)), Shcheynikov 2008
  ([DOI](https://doi.org/10.1113/jphysiol.2008.154468)), Hagos 2008
  ([DOI](https://doi.org/10.1007/s00424-008-0489-2)), Brauburger 2011
  ([DOI](https://doi.org/10.1007/s10545-010-9268-2)), Wang 2000
  ([DOI](https://doi.org/10.1152/ajpcell.2000.278.5.C1019)), Huang 2000 (PMID 10992006; no DOI in the PubMed record),
  Rokka 2009 ([DOI](https://doi.org/10.1371/journal.pone.0005090)). Wang 2016's MeSH terms do include "Intellectual
  Disability" and "Ataxia".
- **Full texts.** Re-opened in the saved copies: Chen-Engerer 2019 (`a7cda277ad926619.txt`: the abstract sentence,
  "solely based on IP3 uncaging experiments in cerebellar Purkinje", "unexpected in view of the evidence that the ER
  forms a continuous network in neurons", and the CC BY 4.0 sentence); Rokka 2009 (`ef36d44bbbc7eb2a.txt`: "at least
  two types of channels", the 200-300 Da sentence, the loss of the 1.3 nS activity with 2.5 nS beside it, glycine only
  in the legend of Figure S7 and in a figure legend on glycolic acid, no "brain", the CC BY sentence); Cooper 2022
  (`efee0173c6fa71a4.txt`: all four quotations and the CC BY sentence); Kikuchi 2008 (`d4fa643feb4eb5fd.txt`, licence
  sentence); the record's Chen 2023 (`000f5017176423f4.txt`: the CC BY-NC sentence, the binding-site sentence, and no
  occurrence of "per ATP" or "stoichiometry"); the record's Bong 2024 and McGilvray 2020 (see blocking finding 1);
  the Golgi record's Lissandron 2010 (`3fe4c1cbd38355d2.html`: "Ca2+ uptake is solely dependent on the expression of
  SPCA1 whereas the SERCA is excluded", "insensitive to IP3").
- **Sepulveda 2009**, which has no saved copy: the PubMed connector's full-text tool returned no text for PMC6666140
  and Europe PMC's `fullTextXML` answered HTTP 500 twice (transient, not a refusal). Read whole through the Consensus
  full-text tool by DOI ([DOI](https://doi.org/10.1523/JNEUROSCI.2014-09.2009); 38,336 characters, the route the Golgi
  record used): "from 0.082 ± 0.011 in control cells to 0.022 ± 0.003 in SPCA1interfered neurons" (legend of Figure
  7) and "a significant reduction (76%) in this SERCA-independent, presumably mainly Golgi-derived Ca 2 + release"
  are there.
- **UniProt** (read by this check through the REST service, robots allowed, saved `C_verify1_pages/91965fd4805a89aa.txt`
  and `6a4f2e744a6f724b.txt`): O43511's 1:1 line, Q9NR77's "may contribute" line, Q8WWT9's "probable stoichiometry"
  line with no 2-hydroxyglutarate among its activities, P23378's equation with the protein-bound product, Q9UM00's
  channel line. The pass's own `532eb6fa861f64be.txt` holds the Q16773 line and Q6YP21 as described.
- **Reactome.** The held v98 export holds "There is a counter transport of two or possibly three protons ensuring
  partial charge balancing." Licence stated as unverified with the address: correct under the rule.
- **`origin/main`** (`df43906c`): row 9.151 holds "**Step (3), chloride, ruled 5 December 2026** (the owner: "I accept
  fix A for chloride"" and the words the answer to No. 35 quotes after it, with the elisions marked.
- **Bibliography drafts.** The fifteen entries' authors, journal, year, volume, issue and pages agree with the PubMed
  records fetched here and with the saved Europe PMC answer (`a73056d49e9c4a3f.txt`), which supplies the two DOIs the
  notes say it does.
- **The other word for a therapeutic compound** occurs in none of the three files.

## 2. Blocking findings

### B1. No. 27 (M4): two sources say more than the answer reports, both against the way the recommendation is argued

- **Bong et al. 2024.** The answer quotes "TMCO1 silencing did not significantly increase peak Ca 2+ levels after
  ATP-mediated Ca 2+ store release" and concludes "the receptor-driven release is unchanged, so TMCO1 is a step apart
  from the IP3 receptors". The sentence in the source (the record's `cb7376a6b3ed00e1.txt`) goes on: "TMCO1 silencing
  did not significantly increase peak Ca2+ levels after ATP-mediated Ca2+ store release (Fig. 2G-J) **but did
  increase both the area under curve and recovery rate (Fig. 2K, L)**." So the receptor-driven release was not
  unchanged: its peak was, and the total released rose. That fits an overfilled store and does not by itself show
  TMCO1 to be apart from the IP3 receptors. The record wrote "peak unchanged", which is accurate; the answer widened
  it. *Fix:* quote the sentence whole, and rest the case against T2 on what does carry it: TMCO1's gating (luminal
  overload, not IP3 and not cytosolic calcium, by Wang 2016's abstract and UniProt Q9UM00), which is the record's own
  ground at its lines 487-488.
- **McGilvray et al. 2020.** The answer quotes the one sentence on the channel and glosses it "The calcium effect
  could be indirect". The next sentence of the source (`56c9243f3a7cb4e6.txt`) is the authors' own position: "Our
  data reconcile these different observations, which likely result from biogenesis defects in hundreds of different
  multi-pass proteins." That is an independent laboratory saying the calcium defects likely follow from the
  translocon role, which is one of the three conditions under which the answer itself says "T1 would give way to T3"
  ("if a study showed the calcium effect to follow from the translocon role"). The paper measures no calcium, so the
  condition is asserted there and not shown; the owner should still see the sentence, because under it a node
  written `Ca2+[ER store] -> Ca2+[c]` with gene TMCO1 states a flux through a channel that this group does not think
  is the mechanism. *Fix:* quote the sentence, say that it is an inference of that paper and not a calcium
  measurement, and restate the confidence and the T1-against-T3 weighing with it in view. Whether the
  recommendation stays T1 is the fixing pass's to argue; as written it rests on a thinner account of the two
  independent sources than they give.

Two smaller things in the same answer belong with the fix: the quoted McGilvray sentence ends "...functions as a
Ca2+-channel (Wang et al., 2016)." in the source, where the answer (as the record) closes it after "channel"; and
UniProt Q9UM00's tissue line, "lower levels in brain, placenta, lung and kidney" (PubMed 10393320, 20018682), which
the record sets against T1, is not mentioned in the answer's weighing.

### B2. The licence paragraph leaves most abstract-only sources unasked, though the route answers

The head of the answers says the PubMed connector's copyright tool answered for four PMIDs and "The other
abstract-only papers were not asked again, and the publisher's page of none was read". The brief asks for the licence
of each source quoted, and CLAUDE.md ("A licence is verified") allows "unverified" only with the routes tried listed.
Asked by this check on 8 December 2026, the tool answered at once for 20 of the 23 PMIDs sent (it returned no row
for 8392539, 10794676 and 5461272, which the pass had already asked):

| answer | PMIDs |
|---|---|
| no licence held ("source": "not_available") | 2174042, 16192278, 8899638, 6644300, 5061251, 3733473, 8891913, 17045662, 15016471, 31944156, 18365245, 10992006, 8388268 |
| "Copyright © 2019 Elsevier Ltd. All rights reserved." | 31623868 (Peng and Petersen 2019) |
| "Copyright © 2016 Elsevier Inc. All rights reserved." | 27212239 (Wang 2016) |
| "© 2013 Wiley Periodicals, Inc." / "© 2019 Wiley Periodicals, Inc." | 24194475 (Alanay 2014) / 31102500 (Sharkia 2019) |
| "© 2016 Timney et al." (no licence type) | 27697925 (Timney 2016, PMC5057280) |
| "© 2008 The Authors. Journal compilation © 2008 The Physiological Society" | 18565999 (Shcheynikov 2008, PMC2538934) |
| CC BY-NC 4.0, source "pmc" | 21264516 (Brauburger 2011, PMC3063566) |

*Fix:* replace the paragraph's last sentences with these results per source (a rights line is a verified statement
of rights; "not_available" is one route tried), and for those still without a licence list the routes tried and the
DOI for the owner, as the rule asks. Where a PMC copy exists (Yu 1993 PMC1262440, Sharp 1993 PMC6576698, Timney 2016
PMC5057280, Shcheynikov 2008 PMC2538934) the article's own licence statement in Europe PMC's `fullTextXML` is a
second route not yet tried. The per-answer "licence not verified" tags and the `.bib` notes change with it.

## 3. Minor points

1. **No. 24 (M1).** "ATP2A2, the pump of neurons" has no source beside it. Sepulveda 2009, already read by the
   Golgi record, has "the SERCA2b antibody, directed against the major SERCA isoform in neural cells", which can
   stand there.
2. **No. 25 (M2).** "That is the reasoning of decision 9.75 ("a Golgi pool would be a sink with one edge")": the
   quoted words are a comment in `mechanistic_pathway_learning/graph/reactome_import.py`, line 189, as the record
   says, and are not in row 9.75's text on `origin/main`. Attribute them as the record does.
3. **No. 26 (M3).** "sit in different neurons" is stronger than Sharp 1993, whose abstract says "IP3R and RyR occur
   in overlapping populations of neurons in widespread areas of the brain, but labeling is distinct in a number of
   areas" and ends "though in some sites they may interact to varying degrees". The answer's two quotations are the
   "distinct" examples; add the "overlapping" clause. Option A does not depend on it.
4. **No. 26 (M3).** Chen-Engerer 2019 itself writes that functionally separate stores "have been previously
   reported in non-neuronal cells22,23 but not in central neurons8", which sits oddly beside Abdul-Ghani 1996's
   "distinct pool" in dentate granule neurons. Worth one clause where the two are set side by side; it bears on the
   observation in part 6, not on option A.
5. **No. 28 (C1).** "A second source was looked for and not found" after four PubMed searches. One further search
   (author Paine PL with "nuclear envelope permeability") finds an independent one: Paine, Moore and Horowitz 1975
   (PMID 1117994, Nature 254(5496):109-114, [DOI](https://doi.org/10.1038/254109a0); abstract only; amphibian
   oocytes, another laboratory, species and method than Timney 2016): "The envelope is a sieve, restricting molecular
   movement between the cytoplasm and nucleus. The patent radius of its pores is about 45å." A 103 Da solute is far
   below that. It still does not measure GABA. The tool holds no licence for it (not asked; to be asked with B2).
6. **No. 32 (C8).** UniProt Q6YP21's line reads "Has transaminase activity towards L-kynurenine, tryptophan,
   phenylalanine, serine, cysteine, methionine, histidine, glutamine and asparagine with glyoxylate as an amino group
   acceptor (in vitro)", tagged `ECO:0000250|UniProtKB:Q71RI9`. The answer's "by similarity" in quotation marks is
   not text of that row; say it without the marks, as the meaning of the evidence tag. The Cooper 2022 quotation
   "catalyzes the transamination of Gln to alpha-ketoglutaramate (KGM)" is said in the paper of a rat liver glutamine
   transaminase (Meister's), not of KYAT1 by name; the answer's wording "the glutamine transaminase" passes, a word on
   which enzyme would be exact.
7. **No. 34 (C11).** The answer leaves open whether UniProt's 1:1 line rests on Shcheynikov 2008. It does not:
   O43511 cites PubMed 10644529, 15155570, 24051746 and 35601831 for that sentence, and 18565999 is not among them.
   So the two are independent by citation, and "one measurement with a curated source agreeing" can be "two
   independent sources". (15155570 is Yoshida 2004, whose abstract the record says gives no ratio, so which of the
   four carries the 1:1 was not read.)
8. **No. 36 (C13, C14).** (a) UniProt Q8WWT9's "probable stoichiometry of 3 Na(+)" cites PubMed 10794676 and
   10992006, which are Wang 2000 and Huang 2000. So the two papers are the measurements behind UniProt's line and
   not a source beside it, and they are one laboratory; the answer says the second half and should say the first.
   (b) The Huang 2000 quotation joins two sentences with an ellipsis so that it reads as in situ hybridization "in
   rat primary astrocyte cultures"; the abstract has the hybridization and RT-PCR for brain, and separately "the
   expression of a Na(+)-coupled high-affinity dicarboxylate transporter ... demonstrable in rat primary astrocyte
   cultures". Quote the two apart. (c) The Hagos 2008 quotation drops PubMed's "L: -, and D: -2OHGA" rendering
   without saying so (as the record does). (d) UniProt lists glutarate, the parent compound, at 3 Na+ (its
   catalytic-activity lines), a closer analogue than succinate for the inference; optional.
9. **Head, and Nos. 24 to 27 and 36, part 5.** On whether the rebuild waits for the added reactions, the answers
   give only the words of No. 1. Row 9.151 on `origin/main` already holds, of the step (3) changes, "the rebuild
   waits for the pass and for the owner's rulings on what it proposes (the owner, asked whether it waits for the pass
   alone or for their rulings too: "my rulings")", which is how the sheet places No. 36. The owner should see the
   recorded words beside the new ones when asked; the answers do not decide it and should not.
10. **No. 30 (C6).** No search for an independent source on PXMP2 is logged beyond the Oulu laboratory's own
    papers; the answer says none "was found". Say which searches were run, or run one (a review of peroxisomal
    solute transport from another laboratory would at least be an independent reading of Rokka 2009).
11. **Progress log of the answers.** Its entry for Yu 1993 names "Rigoni" for Rigaud; the answers file and the
    `.bib` have it right.

## 4. Answer by answer

| No. | label | result |
|---|---|---|
| 24 | M1 | stands; minor 1 |
| 25 | M2 | stands (the mapping to No. 72's three options is right; Sepulveda and Lissandron quotations verified); minor 2 |
| 26 | M3 | stands; minors 3, 4 |
| 27 | M4 | **fix (B1)** |
| 28 | C1 | stands; minor 5 gives the second source |
| 29 | C2-C5 | stands as written |
| 30 | C6 | stands; minor 10 |
| 31 | C7 | stands as written |
| 32 | C8 | stands; minor 6 |
| 33 | C9, C10 | stands as written |
| 34 | C11 | stands; minor 7 strengthens it |
| 35 | C12 | stands as written |
| 36 | C13, C14 | stands; minor 8 |
| head | licences | **fix (B2)** |

## 5. Refusals, transients, and text addressed to an assistant

No robots refusal and no check that the visitor is human was met. Transient: Europe PMC `fullTextXML` for PMC6666140,
HTTP 500 twice. The PubMed connector's results carry a notice telling the reader to attribute PubMed and give DOI
links; it is the connector's terms and is followed above for attribution. No article page carried text addressed to
an assistant. Nothing of the owner's went into a request.
