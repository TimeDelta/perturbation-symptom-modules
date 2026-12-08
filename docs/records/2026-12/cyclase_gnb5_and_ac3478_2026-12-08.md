# Decision 9.97, the cyclase edges: GNB5 into ADCY5, and G beta gamma into ADCY3, ADCY4, ADCY7 and ADCY8

Research pass P4 of the Fable queue of 8 December 2026. Model: Fable 5.2 (`claude-fable-5-2`) throughout; no fallback
notice was seen. Brief: `fable_queue_1208/P4_cyclase_edges.md` (session scratchpad). Progress log:
`fable_queue_1208/P4_cyclase_edges.progress.md`. Saved pages and excerpts:
`docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_pages/` (called `pages/` below). Bibliography drafts:
`docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib`.

**Corrected on 8 December 2026 after the independent check** (`cyclase_gnb5_and_ac3478_2026-12-08.check.md`), on Fable
5.2, in place: the record had been read by the check only and was not yet filed. All eleven findings (two blocking,
nine minor) were re-read against their sources and confirmed. What changed: Jiang et al. 2008, Jiang et al. 2007, Gao
and Gilman 1991 and Yen et al. 2024 were read in full, and the AC4 and AC7 passages are rewritten from them (2.1, 2.2,
2.4, question 5); a quotation from Jiang et al. 2007 that had been cut so that it read as a statement about AC7 is
given whole (it is about AC2); question 6 now says how the decision log already applies the ruling of 2 November; four
bibliography drafts are added; smaller corrections are in 1.4, 1.5, 4, 5 and 7. The options of 1.6 and the proposed
rows of 2.3 are unchanged. The excerpts of the fix round are in `pages/fix_round_fulltext_excerpts_2026-12-08.md`; the
record as it stood before is kept at `fable_queue_1208/P4_fix_work/record_before_fix.md` (session scratchpad).

**Corrected a second time on 8 December 2026, after the verification of that fix**
(`cyclase_gnb5_and_ac3478_2026-12-08.recheck.md`: one blocking finding, seven minor), on Fable 5.2, in place. All eight
were re-read against their sources and confirmed; none is disputed. What changed: **a disagreement between sources on
AC3 is now stated beside the two proposed ADCY3 rows** (2.1, 2.2, 2.3, question 2): a 1991 paper from the laboratory
that supplied Diel's reagents says type III is "unaffected" by βγ. The rows and their sign are not changed; what the
owner is asked in question 2 is. A question on the route by which six papers were read in full is added (section 5,
question 9). Smaller corrections are in 0, 1.4, 2.1, 2.5 and 5. Every correction of this round is listed in the last
section; its excerpts are in `pages/fix_round2_excerpts_2026-12-08.md`; the record as it stood before this round is
kept at `fable_queue_1208/P4_round2_prefix/` (session scratchpad).

**This record proposes; it rules nothing.** It changes no edge, no row of `docs/open_decisions.md`, no config and no
code. Every choice below is put to the owner as a question with the options the sources support.

## 0. What was asked, and the standard applied

- **Pass 1.** Does G beta 5 inhibit, or conditionally stimulate, adenylyl cyclase 5, and in what system? The owner's
  "D24 as recommended" and "5 ok" (7 December 2026) changed GNB1 into ADCY5, GNB1 into ADCY6 and GNG2 into ADCY6 to the
  conditional stimulation and left GNB5 into ADCY5 `inhibits` and unruled until its sources were read.
- **Pass 2.** Can a G beta gamma edge into ADCY3, ADCY4, ADCY7 or ADCY8 be sourced? The owner: added "only if they can
  be sourced", and "6 i lean toward transfected-only not counting as sourced here" (7 December 2026). So each
  measurement below carries its system (purified protein, cell-free reconstitution on membranes, transfected intact
  cells, native tissue, knockout) and species, and an isoform addressed only in transfected cells is reported as not
  sourced by that standard.
- **Genes only where a source names them** is the session's default (the brief says so; it is not an owner ruling). An
  edge is proposed from a G beta or G gamma gene only where a source names that subunit for that isoform.
- The owner's answer D2 of 8 December 2026 ("Option a": row 9.97's "driven by Gi/o-derived G beta gamma" is a
  description only, nothing built) is taken as given; nothing here proposes routing beta gamma through Gi/o. **Where
  that answer is recorded:** not yet in `docs/open_decisions.md` on `origin/main` (at `5a6cd996`, read 8 December
  2026: no "Option a" in the file). It is in the session's scratchpad file `questions1207/owner_answers_1208.md`
  (line 77: "**D2: "Option a".** Sheet question 26: row 9.97's "driven by Gi/o-derived G beta gamma" is a description
  only; nothing is built for it."), which the queue's `README.md` (line 153) says is "not yet on `main`". So this
  record rests on an answer that is the session's note of the owner's words until it is filed.
- **Measurements carry their graph.** The only counts in this record are read from the pinned OmniPath download
  (`data/raw/omnipath/omnipath_interactions.tsv` and `omnipath_interactions_evidences.json`, 23 November 2026, read in
  the main checkout on 8 December 2026). That is a download, not a built graph; no v5 graph was read.

## 1. Pass 1: GNB5 into ADCY5

### 1.1 What the edge's source actually says

The edge comes from one row of the pinned OmniPath download: GNB5 > ADCY5, `is_stimulation` True, `is_inhibition`
True, consensus inhibition, sources "SIGNOR", references "SIGNOR:21303898". The evidences file gives its parts:
negative = SIGNOR (PMID 21303898, mechanism "binding") and KEGG (dataset `pathwayextra`, no reference); positive = KEGG
(`pathwayextra`, no reference). So **the stimulation flag is KEGG's and carries no reference**, and the inhibition
rests on one SIGNOR row.

SIGNOR's own record, read from the provider on 8 December 2026 (`signor.uniroma2.it/getData.php?id=O14775`, saved
`pages/9ca6a0909966a5aa.txt`, SHA-256 9ca6a090...99f0):

> SIGNOR-264998: GNB5 (O14775) "down-regulates activity" ADCY5 (O95622), mechanism "binding", tissue BTO:0004032,
> PMID 21303898, sentence: **"The D2-class dopamine receptors (D2, D3, and D4) couple to the Gi/o family of G proteins
> and thus induce inhibition of AC"**

The same sentence, word for word, backs SIGNOR-264996 (GNB5 down-regulates ADCY1), SIGNOR-267850 (GNB5 down-regulates
the "Adenylate_cyclase" protein family) and three rows in which DRD2, DRD3 and DRD4 "up-regulate" GNB5. **The sentence
names neither G beta 5 nor adenylyl cyclase 5.** It is the textbook statement that D2-class receptors inhibit adenylyl
cyclase through Gi/o; SIGNOR's curation stands GNB5 in for "the Gi/o family" and ADCY5 and ADCY1 in for "AC". The
inhibition the sentence describes is the one the graph already carries as G alpha i/o into the cyclases.

The review itself (Beaulieu and Gainetdinov 2011, Pharmacol Rev 63:182-217, PMID 21303898, doi
10.1124/pr.110.002642) could not be read in full, so the sentence is confirmed as SIGNOR's quotation of it and not on
the review's page. Routes tried on 8 December 2026: the PubMed id converter (no PMC record); `doi.org`, which now
resolves to Elsevier's ScienceDirect, which answered 403 (a refusal, respected); the journal's former host
`pharmrev.aspetjournals.org`, whose robots file disallows the address (a refusal, respected); Consensus (the paper is
listed without an open full text); a web search for the sentence (no copy of the review returned). The abstract,
read on 7 December by the B pass, names no G beta subunit and no cyclase isoform. **What would close this:** the
owner opening the review at https://doi.org/10.1124/pr.110.002642 and searching it for "β5" and "RGS9".

### 1.2 Every primary test of G beta 5 against AC5 or AC6 that was found

Searched: PubMed, "(Gbeta5 OR "G beta 5" OR GNB5) AND adenylyl cyclase", 8 records, all opened; the reference list of
Dessauer et al. 2017 (Europe PMC, 550 references, `pages/cad13dcf6e14b15b.txt`); the full texts of Gao et al. 2007 and
Xie et al. 2012.

| Source | What was tested | System, species | Result for G beta 5 | Read |
|---|---|---|---|---|
| Xie et al. 2012 (PMID 22932702, PMC3580943, doi 10.1126/scisignal.2002922) | the RGS9-2/Gβ5 complex on AC5; Gβ5 knockout | **native mouse striatum, Gβ5−/− and RGS9−/− mice**; mouse striatal membranes with purified recombinant complexes; Sf9 membranes expressing AC5 with purified complex; transfected HEK293T | **Inhibition.** Knockout raises striatal cAMP and basal cyclase activity; the purified complex inhibits basal activity and lowers the sensitivity to Gαs | full text |
| Posner et al. 1999 (PMID 10521509, doi 10.1074/jbc.274.43.31087) | purified RGS6/β5 and RGS7/β5 on AC1, AC2, AC5 | purified complexes from Sf9 cells; assay system not given in the abstract | **No effect**: "Neither RGS6/beta5 nor RGS7/beta5 altered the activity of adenylyl cyclases types I, II, or V" | abstract only |
| Bayewitch et al. 1998 (PMID 9707174, doi 10.1096/fasebj.12.11.1019) | Gβ1 or Gβ5, with or without Gγ2, on AC5 and AC6 | **transfected COS-7 cells only**; rabbit AC5 and AC6 (the species as Gao et al. 2007 give it) | Inhibition, weaker than Gβ1: "Gbeta5 produced less inhibition of these isozymes, and its activity was enhanced by the addition of Ggamma2" | abstract only; full text closed (below) |
| Gao et al. 2007 (PMID 17110384, doi 10.1074/jbc.M607522200) | Gβ1γ2 on human, rat and canine AC5 and AC6 | Sf9 (and COS-7) membranes with purified recombinant Gβ1γ2 and Gαs; transfected COS-7 for AC6 | **Gβ5 not tested.** Only Gβ1γ2 was assayed; Gβ2 and Gβ1 bound the N terminus of AC5 in a two-hybrid screen | full text |
| Thomas and Hoffman 1996 (PMID 8622641) | sensitisation of AC1, AC2, AC6 after Gi-coupled receptor activation | transfected HEK 293 cells, human | **Gβ5 not tested; AC5 not tested; no subunit named.** | abstract only |

The quotations, each from the saved excerpts:

- **Xie et al. 2012**, results: "cAMP concentration in striatum of Gβ5−/− mice that lack all R7 RGS proteins was
  substantially increased as compared to wild-type littermates (Fig. 1A). Analysis of adenylyl cyclase activity in
  purified striatal membrane preparations revealed that increased cAMP content in Gβ5−/− tissues resulted from
  significantly higher basal activity (Fig. 1B)." "We next reconstituted striatal membranes with the individual
  recombinant RGS/Gβ5 complexes and found that they inhibited basal adenylyl cyclase activity. Out of the three proteins
  tested, the RGS9-2/Gβ5 complex, which is enriched in the striatum, displayed the highest inhibitory effect; RGS6/Gβ5
  had a weaker inhibitory effect and RGS7/Gβ5 showed no significant regulation (Fig. 1E)." "purified recombinant
  RGS9-2/Gβ5 complex inhibited the basal activity of recombinant AC5 expressed in insect Sf9 cells in a dose-dependent
  manner, an effect that was also seen with the GAP-deficient N364H mutant (Fig. 2E)." Discussion: "First, direct
  physical association of RGS9-2/Gβ5 with AC5 inhibits its basal activity and reduces the sensitivity to the activation
  by the Gαs. Second, during persistent activation of the Gαi/o coupled receptors, the GAP activity of the RGS9-2/Gβ5
  additionally promotes heterotrimer reformation and thus reduces the pool of free βγ subunits that promote AC5
  sensitization."
- **The contact is RGS9-2's, not G beta 5's.** "full-length AC5 expressed in HEK293T cells could pull-down only the
  long splice isoform, RGS9-2 or its ~200 amino acid C-terminal domain but not the short isoform RGS9-1 or the core
  Gβ5-GGL module, both of which lack the C-terminal region (Fig. 3F). These observations suggest that RGS9-2, through
  its unique C-terminal domain, directly interacts with the catalytic domains of AC5."
- **In the same membranes the conventional dimer does the opposite.** Fig. 2 legend: "The EC50 for Gαs-GTPγS in the
  control reaction was 164 ± 45 nM, for Gβ1γ2: 27 ± 5 nM, 584 ± 90 nM for wild type RGS9-2/Gβ5 and 560 ± 70 nM for N364H
  mutant". So Gβ1γ2 sensitises the striatal cyclase to Gαs (the conditional stimulation the owner ruled for the other
  three edges, seen here in native mouse striatal membranes with purified protein) while RGS9-2/Gβ5 desensitises it.
- The authors' own caveat: "we cannot rule out the impact of possible adaptations on cAMP homeostasis in a mouse model
  that lacks all R7 RGS proteins", and "the surge in basal cAMP concentration seen in Gβ5 knockout is not present in
  striatums of mice lacking only RGS9-2", so other R7 RGS complexes contribute.
- **Gao et al. 2007** on the transfected report: "Using overexpression of ACV, ACVI, and Gβγ subunits, Bayewitch et al.
  (47) reported that Gβγ subunits inhibit ACV and ACVI in COS-7 cells. This is opposite to our in vitro findings using
  ACV and ACVI from different species and purified Gβγ subunits. ... More likely, the effects that Bayewitch et al. (47)
  observed by overexpression of Gβγ subunits in intact cells may be due to some indirect effect."
- **Thomas and Hoffman 1996** does not say what Dessauer et al. 2017 cite it for. The review cites it with Gao et al.
  2007 for "a conditional stimulation of AC5 and AC6 by Gβγ" in "cellular and in vitro assays using purified proteins"
  (p. 112, as the 8 November record quotes it). Its abstract: "beta gamma subunits do not seem to directly activate
  type VI adenylyl cyclase, in contrast with their ability to directly activate the type II enzyme. Therefore, beta
  gamma subunits liberated after activation of inhibitory receptors seem to indirectly cause an increase in activity
  of type VI adenylyl cyclase." It tested types I, II and VI in transfected HEK 293 cells, not type V. So of the two
  papers behind the review's sentence, the purified-protein evidence for AC5 and AC6 is Gao et al. 2007 alone (and,
  since the review, Yen et al. 2024, point 3 of section 1.5). This does not touch the three edges already ruled; it is recorded
  so the citation is not read as two independent purified tests.

**Thomas and Hoffman 1996, full text: not open by the routes tried on 8 December 2026.** No PMC record in Europe
PMC's entry (`pages/a32d8f0f38a11318.txt`, not in Europe PMC, not open access); Consensus, by the DOI Europe PMC gives
(10.1016/s0026-895x(25)09084-4): "blocked: not open access, retracted, or no open-access copy held". That DOI is on
ScienceDirect, which refused the reader today for another article and was not asked again. So the subunits it used are
known only as far as the abstract goes, which names none (it used transducin alpha to scavenge beta gamma). **What
would close it:** the article, Mol Pharmacol 49(5):907-14, supplied by the owner.

**Bayewitch et al. 1998 (FASEB J), full text: closed by every route tried on 8 December 2026.** No PMC record
(PubMed id converter); Consensus ("blocked: not open access, retracted, or no open-access copy held"); OpenAlex
(`oa_status` closed, no repository copy, `pages/eb0c8d067bc0a432.txt`); Crossref (Wiley's terms only,
`pages/57a9370b1c074ca7.txt`); the publisher's page (`faseb.onlinelibrary.wiley.com`, 403, a refusal, respected). The
28 November pass had met a 403 at the Weizmann Institute's repository for the same laboratory's 2006 paper; it was
not tried again. So which gamma accompanied Gβ5 on AC5, and the size of the effect, are known only from the abstract
("its activity was enhanced by the addition of Ggamma2"). **What would close it:** the article, FASEB J 12(11):1019-25,
supplied by the owner.

### 1.3 Which Dessauer et al. 2017 "Bayewitch et al., 1998" is (the brief's item 4): settled

There are two 1998 papers by the same seven authors: PMID 9707174 (FASEB J 12:1019-25, AC5 and AC6) and PMID 9442071
(J Biol Chem 273:2273-6, AC1 and AC2). The review's reference list as Europe PMC holds it
(`www.ebi.ac.uk/europepmc/webservices/rest/MED/28255005/references`, 550 references, read 8 December 2026 02:18 UTC,
`pages/cad13dcf6e14b15b.txt`) contains **PMID 9707174 and not PMID 9442071**. So the report the review sets aside on
p. 112 is the FASEB J paper the OmniPath rows cite, as the B pass inferred from the title and year. The same list
holds Xie et al. 2012, Gao et al. 2007, Thomas and Hoffman 1996, Diel et al. 2006, Ehrlich et al. 2013 and Gao and
Gilman 1991; it does not hold Steiner et al. 2006.

### 1.4 Which G beta forms a G beta gamma dimer in neurons, as the sources state it

- Witherow et al. 2000 (PMID 10840031, doi 10.1074/jbc.M001535200; abstract; PubMed's indexing gives "Rats" and
  "Brain" and no term for the retina, so the species of the photoreceptor preparation is not known from what was read):
  "Native Gbeta(5) and RGS7 from brain, as well as photoreceptor-specific Gbeta(5)L and RGS9, always co-purified as
  tightly associated dimers, and neither RGS-free Gbeta(5) nor Gbeta(5)-free RGS could be detected. ... analysis of
  native Gbeta(5)-RGS and their coupled expression argue that in vivo, Gbeta(5) and Ggamma-like domain-containing RGSs
  only exist as heterodimers."
- Chen et al. 2003 (PMID 12738888, PMC164494, doi 10.1073/pnas.0631825100; abstract; mouse): "we inactivated the Gbeta5
  gene. We found that the levels of GGL domain-containing RGS proteins in retinas and in striatum are eliminated or
  reduced drastically, whereas the levels of Ggamma2 and RGS4 proteins remain normal in the absence of Gbeta5. ...
  complex formation between GGL domain-containing RGS proteins and the Gbeta5 protein is necessary to maintain their
  mutual stability in vivo."
- Xie et al. 2012 (full text): "All R7 RGS proteins exist as obligate complexes with the type 5 G protein β subunit
  (Gβ5), which is essential for the structural integrity and proteolytic stability of the R7 RGS complex".
- Posner et al. 1999 (abstract): "complexes of both RGS6 and RGS7 with the Gbeta5 subunit (but not Gbetas 1-4) are found
  in the cytosol"; "Unlike conventional G(betagamma) complexes, RGS6/beta5 and RGS7/beta5 do not form heterotrimeric
  complexes with either Galpha(o)-GDP or Galpha(q)-GDP."
- For the conventional dimers, Gao et al. 2007 (full text): "In cells, Gβ and Gγ subunits form an obligate
  heterodimer", and it found Gβ1 and Gβ2 as the partners of AC5's N terminus in a mouse brain library.
- Simonds and Zhang 2000 (PMID 10812978, doi 10.1016/s0031-6865(99)00043-6; abstract; a review, so it restates and
  tests nothing): the native complexes "between G beta 5 and the regulator of G protein signaling (RGS) protein-7
  (RGS7) and between G beta 5L (a splice variant with a 42 amino acid N-terminal extension) and RGS9 have been isolated
  from different retinal fractions", and "The G beta 5 isoform exhibits novel properties in its activation of effector
  pathways such as MAPK, phospholipase C-beta, and adenylyl cyclase type II when compared to G beta 1." The abstract
  does not say in what system the type II comparison was made; the primary report read here for Gβ5 against Gβ1 on
  AC2 is Bayewitch et al. 1998 (J Biol Chem), transfected COS cells, which shares an author with this review, so the
  review is not an independent second statement. (Added after the recheck; section 2.5 cites the same abstract for
  expression.)

Stated without inference: the sources read say that native brain Gβ5 is found paired with an R7 RGS protein (RGS6,
RGS7, RGS9, RGS11), not free and, in the one study that looked, never without its RGS partner. **No source read
reports a native Gβ5-Gγ dimer in neurons, and none reports its absence in those words**; Witherow's "only exist as
heterodimers" is said of Gβ5 with the RGS proteins. The Gβ5γ2 pairs of Bayewitch et al. 1998 and Steiner et al. 2006
were made by cotransfection.

### 1.5 Reading, for the owner

1. The row the edge comes from does not state a G beta 5 effect on AC5. It restates Gi/o inhibition of "AC" with GNB5
   as the stand-in, and its stimulation flag is an unreferenced KEGG entry.
2. There is nevertheless a real, native-tissue relation between G beta 5 and AC5, and its sign is inhibition: mice
   without Gβ5 have higher striatal cAMP and basal cyclase activity, and the purified RGS9-2/Gβ5 complex inhibits AC5
   (Xie et al. 2012; mouse; knockout, native membranes and purified protein). The acting species is the RGS9-2/Gβ5
   complex, the contact with AC5 is RGS9-2's C terminus, and the effect does not need Gs. It is not a G beta gamma
   effect.
3. Nothing read shows a Gβ5-containing dimer conditionally stimulating AC5. The purified-protein conditional
   stimulation is shown for Gβ1γ2 (Gao et al. 2007; Xie et al. 2012, Fig. 2B; Yen et al. 2024, full text: "Human
   Gβ1γ2 could also enhance AC5 activity after incubation with Gαs·GTPγS", purified human AC5 with human Gβ1γ2
   purified from Sf9 cells; Gβ5 appears nowhere in its text). The one test of Gβ5 with a gamma on AC5 is the
   transfected report, which found inhibition, weaker than Gβ1's.
4. A second source for point 2 at the same tier was looked for and not found: Posner et al. 1999 tested RGS6/β5 and
   RGS7/β5 (no effect on AC5, purified; consistent with Xie's "RGS7/Gβ5 showed no significant regulation", not with
   its "weaker inhibitory effect" for RGS6/Gβ5) and did not test RGS9. Dessauer et al. 2017 cites Xie et al. 2012 and
   shares an author with it, so it is not independent. **Point 2 rests on one laboratory's paper**, with three kinds
   of experiment in it; El Atiallah et al. 2024 (PMID 38182074, abstract) only lists "RGS9-2, spinophilin, Gβ5 and
   β-arrestin2" as "D2R regulatory proteins" whose levels change, and tests nothing on a cyclase.

### 1.6 Options for the owner (GNB5 into ADCY5)

| Option | What it does | What it rests on | Against it |
|---|---|---|---|
| (i) Keep `inhibits`, source unchanged | Nothing changes | SIGNOR-264998's sentence, "couple to the Gi/o family of G proteins and thus induce inhibition of AC" | That sentence does not name Gβ5 or AC5; kept as is, the edge is right in sign for a reason its source does not give |
| (ii) Change to the conditional stimulation, as for the other three | Fourth entry in `G_BETA_GAMMA_STIMULATION_RULED_EDGES` | Nothing read. Gao et al. 2007 tested Gβ1γ2 only: "Gβ1γ2 increased the activation of hACV and hACVI by forskolin or Gαs" | No source shows it for Gβ5; native tissue shows the opposite sign for Gβ5 (Xie et al. 2012); Witherow et al. 2000 has native brain Gβ5 with RGS partners |
| (iii) Keep `inhibits` and re-source it | The edge stays `inhibits`; its evidence becomes Xie et al. 2012 with the SIGNOR row noted as not stating it; it is taken out of the G beta gamma class (it is an RGS9-2/Gβ5 effect, unconditional on Gs) and carries a status that says it rests on one laboratory | Xie et al. 2012: "RGS9-2/Gβ5 directly interacted with and suppressed the basal activity of AC5" (abstract); the knockout and purified-protein quotations of 1.2 | One laboratory; the contact is RGS9-2's, so an edge from GNB5 alone is a part standing for the complex. The pinned download has no RGS9 > ADCY5 row (read 8 December 2026), so GNB5 is the only node through which the graph can carry it today |
| (iv) Remove it | The edge is dropped | The source row does not state it (1.1) | The owner's ruling of 2 November 2026, "transfected and reconstituted cases are too weak of evidence to stand alone", governs removal: here the evidence against the edge's *source* is strong, but the evidence for the edge's *sign* is native tissue with a knockout, so removing it would delete an inhibition that the best evidence read supports |

A fifth, which only the owner can weigh: (v) as (iii), and add RGS9 into ADCY5 `inhibits` as a curated edge from the
same paper, so the complex is carried by both of its parts. It adds an edge the source graph lacks, which is Pass 2's
kind of question, so it is listed and not proposed.

**What would settle what is left.** The sign needs nothing more. What stays open after any option is (a) the review's
own text (1.1) and (b) the FASEB J full text (1.2); neither can change the reading above, since the first can at most
show that SIGNOR's sentence is quoted accurately and the second is transfected-cell evidence.

**A related edge, to be decided on its own case:** GNB5 > ADCY1 rests on the same SIGNOR sentence (SIGNOR-264996) and
the same unreferenced KEGG flags. What was read for it: Posner et al. 1999, purified RGS6/β5 and RGS7/β5 did not alter
AC1; Bayewitch et al. 1998 (J Biol Chem, PMID 9442071, abstract), transfected COS cells, "AC I activity was inhibited
by both G beta 1/gamma 2 and G beta 5/gamma 2 combinations". No native-tissue test of Gβ5 on AC1 was found. It was not
this pass's subject and is named so the two can be read together.

## 2. Pass 2: G beta gamma into ADCY3, ADCY4, ADCY7 and ADCY8

The pinned OmniPath download (23 November 2026; a download, not a graph) has eight rows from a G beta or G gamma
gene into a cyclase, giving ten edges, and none of them is into ADCY3, ADCY4, ADCY7 or ADCY8 (re-read 8 December
2026). Every measurement found for the four isoforms follows, with its system and species.

### 2.1 The evidence, isoform by isoform

| Isoform | Source | System, species | Subunits used | What it states | Read |
|---|---|---|---|---|---|
| **AC3** | Diel et al. 2006 (PMID 16275644, doi 10.1074/jbc.M511045200) | **Cell-free reconstitution**: membranes of Sf9 insect cells expressing full-length ACIII, purified protein added. Gβγ bovine; the species of the ACIII cDNA is not stated in the text read | **Gβ1γ2** ("Recombinant bovine Gβ1γ2 was heterologously expressed in Sf9 cells and purified"; baculoviruses "Gβ1 (M13236), tagged Gγ2 (K02199)") | **Inhibition**: "ACIII was not neutral but was inhibited by Gβγ ... Gβγ was inhibitory when prestimulation was performed by calmodulin (Fig. 5B) as well as by forskolin (not shown)" | full text |
| AC3, **against** | Gao and Gilman 1991 (PMID 1946437, doi 10.1073/pnas.88.22.10178), a statement in its discussion; Tang and Gilman 1991 (PMID 1962211, doi 10.1126/science.1962211), which it cites as "in press" | **Not read for type III.** Gao and Gilman assay types IV and I only and state the type III result without a reference; Tang and Gilman's abstract says "In the presence of Gs alpha" and names no type; its full text is closed (below) | not named for type III in anything read | **No effect**: the cloned cyclases differ in "their capacity to be inhibited (type I), unaffected (type III), or stimulated (in the presence of Gsα) (types II and IV) by the G-protein βγ subunit complex" (Gao and Gilman); "one form of adenylyl cyclase was inhibited by beta gamma, some forms were activated by beta gamma, and some forms were not affected by beta gamma" (Tang and Gilman, abstract). **This disagrees with the row above; see the first bullet under the table** | Gao and Gilman: full text (re-read 8 December 2026 for this row). Tang and Gilman: abstract only |
| AC3 | Rhee et al. 1998 (PMID 9751186, doi 10.1046/j.1471-4159.1998.71041525.x) | Transfected COS cells, receptor level (cannabinoid receptors, Gi/o); rat and human by its indexing | none named; no subunit expressed | "The inhibition of adenylyl cyclase type III by cannabinoids was observed only when forskolin was used as stimulant" | abstract |
| **AC4** | Zimmermann and Taussig 1996 (PMID 8900209, doi 10.1074/jbc.271.43.27161) | **Cell-free reconstitution**: Sf9 membranes expressing type IV (the baculovirus of Gao and Gilman 1991, whose cDNA is from a rat testis library), with purified protein | **not named**: methods, "G protein βγ subunits were purified from bovine brain", a mixture. The article is not consistent with itself here: the legend of Fig. 5, the type IV dose-response, says "varying amounts of recombinant βγ", and the methods describe no recombinant βγ. Neither wording names a β or γ subunit | **Stimulation, only with Gsα**: "type IV is stimulated by βγ in the presence of rGsα ... we observed no stimulation of type IV adenylyl cyclase at the βγ concentrations tested when assayed in the absence of rGsα"; 0.03 basal, 0.4 with Gsα, 0.03 with βγ, 1.3 with both (nmol/min/mg) | full text |
| AC4 | Gao and Gilman 1991 (PMID 1946437, PMC52891, doi 10.1073/pnas.88.22.10178) | **Cell-free reconstitution**: membranes of Sf9 cells expressing type IV (cDNA from a rat testis library), with bacterial recombinant Gsα·GTPγS | **not named**: the only description is "the bovine brain βγ subunit complex" (acknowledgments), a mixture | **Stimulation, only with Gsα**: "The βγ subunit complex has no effect on type IV adenylyl cyclase when tested alone. However, in the presence of activating concentrations of Gsα, enzymatic activity is increased roughly 5-fold by nanomolar concentrations of βγ" | full text (fix round, 8 December 2026) |
| AC4 | Warner et al. 1995 (PMID 8600828, doi 10.1006/abio.1995.9965) | **Cell-free**: type IV made by coupled transcription and translation; bovine brain Gs | not named | "G beta gamma only enhanced stimulation in the presence of in vitro translated GS alpha" | abstract |
| AC4 | Federman et al. 1992 (PMID 1312225, doi 10.1038/356159a0) | recombinant cyclases (the abstract's receptor experiments are on type II, transfected) | not named | "adenylyl cyclases II and IV, are stimulated by beta gamma. This effect of beta gamma requires costimulation by alpha s-GTP." | abstract |
| **AC7** | Jiang et al. 2008 (PMID 18541530, PMC2516994, doi 10.1074/jbc.M803281200) | **Native cells with a knockout**: bone marrow-derived macrophages (BMDMs) of AC7−/− mice, cAMP read in intact cells; also a macrophage and an erythroleukaemia cell line with knockdown, and transfected HEK 293 and 293T cells | endogenous, not named; **Gβγ is not manipulated in the macrophages** | In AC7−/− BMDMs the Gs-dependent second cAMP peak is lost for all three receptor pathways tested, S1P (G13), C5a (Gi) and UDP (Gq): "Addition of C5a or UDP following that of ISO induced 2nd cAMP peak responses in wild type and AC7 +/− heterozygous BMDMs ... However, these 2nd peak responses were all abolished in AC7-deficient BMDMs"; "integration of inputs from the non-Gs pathways appears to depend totally on AC7". The one Gβγ experiment is in transfected 293T cells and is negative for AC7: "sequestration of Gβγ with the Grk-PH domain reduced the effect of S1P only in cells expressing AC2"; "In the case of AC7, modulation by S1P is mediated by the α subunit of G13 rather than its βγ subunits" | full text (fix round, 8 December 2026), except its references 1 to 30 |
| AC7 | Jiang et al. 2007 (PMID 17283075, PMC2526465, doi 10.1074/jbc.M609695200) | Mouse macrophage-like RAW 264.7 cell line, intact cells; also primary macrophages "derived from mouse bone marrow", for S1P only (its supplemental Fig. S7, not served); no cyclase isoform is tested | none named | Pertussis toxin "effectively ablated the effect of C5a on cAMP". Of the isoforms it says: "RAW 264.7 cells minimally express four adenylyl cyclases, AC2, AC3, AC7, and AC9, where AC2 could account for the Gi-dependent effects of C5a via a βγ mechanism and AC3 could respond to stimulation via calcium/calmodulin", **a proposal about AC2, not AC7** | full text (fix round, 8 December 2026) |
| AC7 | Jiang et al. 2013 (PMID 23229509, doi 10.1124/mol.112.082446) | AC7-deficient mouse macrophages with AC7 or AC2 put back | endogenous, not named | "we compared the regulation of AC7 with that of AC2 in bone marrow-derived macrophages devoid of AC7. Although both enzymes could fully restore regulation of cAMP by Gβγ, activation of the G(13) pathway preferentially synergized with AC7." | abstract |
| AC7 | Yoshimura et al. 1996 (PMID 8700117) | **Transfected HEK 293 only** | Gβ1 and Gγ2 cDNAs (cotransfected) | morphine "stimulated this adenylyl cyclase activity beyond the stimulation produced by dopamine"; transducin alpha "suppressed the stimulatory effect of morphine on type VII adenylyl cyclase"; with "G beta 1 and G gamma 2 cDNAs" dopamine "was more efficacious in stimulating type VII adenylyl cyclase activity" | abstract |
| AC7 | Ehrlich et al. 2013 (PMID 23842570, doi 10.1124/mol.113.087288) | **Transfected HEK-293T only** | none named (transducin alpha as scavenger) | "depletion of adenylyl cyclase (AC) 7, a G(βγ)-sensitive AC isoform, abolished the facilitative action of EP1 on D1-induced cAMP production" | abstract |
| **AC8** | Khanppnavar et al. 2024 (PMID 38351373, PMC10933263, doi 10.1038/s44319-024-00076-y) | **Purified protein**: full-length bovine AC8 purified from HEK293 cells | **Gβ1γ2** (species of the dimer not found in the passages read) | **Inhibition**: "AC8 was inhibited by Gβ1γ2 subunits, consistent with previous observations (Tang and Gilman, 1991)"; "Gβγ inhibits AC8 with lower micromolar affinity with an IC50 of 0.4 μM" | full text (28 November 2026; re-read 8 December from the saved copy) |
| AC8 | Steiner et al. 2006 (PMID 15925485, doi 10.1016/j.cellsig.2005.03.014) | **Transfected COS cells only** | Gβ1γ2, Gβ2γ2, Gβ3γ2, Gβ4γ2, Gβ5 with γ2 | "G(betagamma) subunits inhibit AC-VIII activity"; "Gbeta1gamma2 or Gbeta2gamma2 being more efficient than Gbeta3gamma2 and Gbeta4gamma2, while Gbeta5 (transfected with gamma2) had no effect" (as the 28 November record quotes its abstract) | abstract only; full text closed (28 November record) |

What the table does not show:

- **For AC3 the inhibition is of a prestimulated enzyme**, and what was shown is calmodulin (with forskolin in the
  assay of Fig. 5B: "in the presence of 100 μM forskolin, 2 μM calmodulin, and 30 μM Ca2+"). Diel et al. put it
  generally: "Gβγ is a conditional regulator, i.e. both activation and inhibition are best observed at the prestimulated
  AC." Nothing read tests Gβγ on AC3 driven by Gαs alone. Rhee's receptor-level result, inhibition "only when forskolin
  was used as stimulant", is transfected and assigns nothing to Gβγ; it is noted as consistent, not as a second
  source.
- **For AC3 the sources disagree, and the disagreement is not settled here** (added 8 December 2026 after the
  recheck; the earlier text of this record gave the AC3 rows as resting on one source and did not say that another
  source states the opposite). Against Diel's inhibition stands an earlier statement of no effect:
  - Gao and Gilman 1991 (full text), discussion: "The most obvious functional differences noted to date among the
    cloned adenylyl cyclases are their sensitivity to stimulatory effects of calmodulin (types I and III) and their
    capacity to be inhibited (type I), unaffected (type III), or stimulated (in the presence of Gsα) (types II and IV)
    by the G-protein βγ subunit complex." The paper does not itself assay type III (its Table 2 has types IV and I),
    and the sentence carries no reference number; for the βγ effects on types I and II its results cite "Tang, W.-J. &
    Gilman, A. G. (1991) Science, in press".
  - Tang and Gilman 1991 (abstract only): "In the presence of Gs alpha, the alpha subunit of the G protein that
    activates adenylyl cyclase, one form of adenylyl cyclase was inhibited by beta gamma, some forms were activated by
    beta gamma, and some forms were not affected by beta gamma." The abstract names no type; that type III is among
    the "not affected" is Gao and Gilman's sentence, not the abstract's.
  - Diel et al. 2006 know the earlier description and say they overturn it: "at the time of construction, ACIII was
    not described to be regulated by Gβγ. In Fig. 5, we could show for the first time that ACIII was not neutral but
    was inhibited by Gβγ". They give no reference for the earlier description. Their reagents are from the
    laboratory of the 1991 papers: "We thank Dr. Alfred G. Gilman for cDNAs encoding ACI, -II, -III and baculoviruses
    encoding Gβ1 (M13236), tagged Gγ2 (K02199)". So the two statements are about the same isoform, from one line of
    reagents, fifteen years apart.
  - In transfected cells, at the level of a receptor, the project's 8 November record on `main` already holds one
    report each way from one laboratory: "types II, IV, and VII were stimulated and type III was not affected"
    (Avidor-Reiss 1997 and Nevo et al. 1998, PMID 9687584, abstracts, as that record quotes them at its lines 707 to
    709; not re-read here), against Rhee et al. 1998 above.
  **What is known of the two tests, and what is not.** Diel's inhibition is of ACIII in Sf9 membranes stimulated with
  forskolin, calmodulin and Ca2+, with purified Gβ1γ2 and no Gαs in the assay (Fig. 5B legend), and "as well as by
  forskolin (not shown)"; the paper reports no test of Gβγ on ACIII stimulated by Gαs. Of the 1991 test of type III
  nothing is read beyond the two sentences above: not the stimulus (the abstract's sentence opens "In the presence of
  Gs alpha"; whether calmodulin was present with type III is not read), not the preparation, not the βγ used, not the
  concentrations. **Whether the two results conflict under the same conditions or were obtained under different ones
  is therefore not known here, and this record does not read one as correcting the other**; that Diel et al. say so of
  their own result is recorded as their statement. Tang and Gilman 1991's full text was not open by any route tried
  on 8 December 2026: no PubMed Central id; Consensus ("blocked: not open access, retracted, or no open-access copy
  held", for the recheck and again for this round); OpenAlex (`oa_status` closed, no repository copy,
  `pages/58adcac909586fcb.txt`); the publisher's page (`www.science.org`, disallowed by its robots file, a refusal,
  respected). **What would close it:** the article, Science 254(5037):1500-3, supplied by the owner, read for the
  type III assay and its conditions. Later reviews do not settle it independently: Dessauer et al. 2017 cites Diel
  et al. 2006 for the inhibition of AC3 (as the 8 November record gives it, its line 247), and that record notes the
  inhibition is one "Sunahara did not carry".
- **For AC7 no test with purified protein or on membranes was found, and the macrophage work does not test Gβγ on
  it.** Searched: PubMed "(adenylyl cyclase VII OR adenylyl cyclase 7 OR AC7) AND (Gbetagamma OR "beta gamma" OR Gβγ)
  AND (structure OR purified OR macrophages)" (3 records), the AC7 entries of Dessauer et al. 2017's reference list, a
  Consensus search, and, in the fix round, the reference list of Jiang et al. 2008 as Europe PMC holds it (48
  references, `pages/37b60642891f0900.txt`), which contains no purified or membrane test of AC7 with Gβγ. Diel et al.
  2006, Gao et al. 2007 and Khanppnavar et al. 2024 each list AC7 among the Gβγ-stimulated isoforms on citation alone;
  Diel's own citation for it is Yoshimura et al. 1996, the transfected study. Jiang et al. 2008 does the same: "The
  activities of AC2, AC4, and AC7 isoforms are stimulated by the βγ subunits of G proteins" (introduction), and AC2 and
  AC7 "are similarly regulated by Gβγ based on in vitro assays (26, 27)". The reference list Consensus serves starts at
  31 and Europe PMC's is not in the paper's order, so those two works are not identified by number; the only primary
  papers on Gβγ and AC2 or AC7 among the 48 are Tang and Gilman 1991 (the paper's reference 38), Yoshimura et al. 1996
  and Diel et al. 2006, all three already in this record.
- **What the macrophage papers show, read in full (rewritten 8 December 2026 after the check).** Jiang et al. 2008: (i)
  in AC7−/− mouse BMDMs the enhancement of a Gs response by a Gi-coupled receptor (C5a) is lost, together with the
  enhancements by a G13-coupled receptor (S1P) and a Gq-coupled one (UDP), so "the non-Gs pathways" of the sentence
  quoted in the table are three receptor pathways, not Gβγ; (ii) that the C5a effect runs through Gβγ is not tested
  there: pertussis toxin shows it runs through Gi, and no scavenger or added subunit gives a result in macrophages. The
  knockout BMDMs are not given one; in the macrophage-like RAW 264.7 line the scavenger experiment was attempted and
  was uninformative: "Similar experiments have been attempted in RAW 264.7 cells, but apparent lower expression of the
  domains curtailed any significant effects, including attenuation of known responses such as the Gi-mediated
  stimulation of Ca2+ by C5a through its βγ subunits"; (iii)
  where a Gβγ scavenger is used, in transfected 293T cells, it leaves AC7's response to S1P untouched and reduces
  AC2's. The same laboratory's 2007 paper proposes a βγ mechanism for the C5a effect **for AC2, not AC7**: "AC2 could
  account for the Gi-dependent effects of C5a via a βγ mechanism". (The earlier text of this record quoted only "the
  Gi-dependent effects of C5a via a βγ mechanism", in a paragraph about AC7, which made the sentence say of AC7 what
  its source says of AC2.) The 2008 knockout then shows that the C5a second peak needs AC7 in BMDMs, cells that
  express AC2 as well ("RAW cells and BMDMs do express the isozyme").
- **The one statement read that assigns Gβγ regulation to AC7 in macrophages is an abstract**: "both enzymes could fully
  restore regulation of cAMP by Gβγ", of AC7 or AC2 put back into AC7-devoid BMDMs (Jiang et al. 2013). The paper is
  still held by its abstract only: Consensus holds no text for it, PubMed Central sent the connector none, and Europe
  PMC's full-text service answered 500 again in the fix round (section 5). How it established that the regulation
  restored was "by Gβγ", and whether it names a subunit, is not known here.

### 2.2 Sourced or not, by the owner's answer 6

| Isoform | Beyond transfected cells? | Genes named by a source in that system? | Reading |
|---|---|---|---|
| ADCY3 | Yes: cell-free reconstitution with purified protein (Diel et al. 2006) | Yes: Gβ1γ2 | **Sourced, on one paper, and contradicted by an earlier statement** that type III is "unaffected" by βγ (Gao and Gilman 1991; the test behind it is not read; 2.1). Rows proposed below with the disagreement beside them |
| ADCY8 | Yes: purified AC8 (Khanppnavar et al. 2024) | Yes: Gβ1γ2 | **Sourced**, with a transfected study from another laboratory agreeing and naming the same dimer. Rows proposed below |
| ADCY4 | Yes: cell-free tests from three groups (Gao and Gilman 1991, Dallas, and Zimmermann and Taussig 1996, Ann Arbor, both read in full, the second on the first's baculovirus; Warner et al. 1995, Bethesda, by abstract) | **No**: "the bovine brain βγ subunit complex" (Gao and Gilman); βγ "purified from bovine brain" (Zimmermann and Taussig, methods; its Fig. 5 legend says "recombinant βγ" and names none); Warner's abstract names no source. No isoform is named anywhere read | **The effect is sourced; the genes are not.** No row proposed; put to the owner (2.4) |
| ADCY7 | Partly, and not for Gβγ itself. Native mouse macrophages with a knockout show that AC7 carries the enhancement of a Gs response by a Gi-coupled receptor, and by G13- and Gq-coupled ones; Gβγ is not tested in them (Jiang et al. 2008, full text; one laboratory). That Gβγ regulation is restored by AC7 is stated in one abstract (Jiang et al. 2013, unread in full). Otherwise transfected cells | **No** in the native system; Gβ1 and Gγ2 only as cotransfected cDNAs (Yoshimura et al. 1996) | **Not transfected-only at the level of the receptor pathway. At the level of Gβγ: transfected cells and one paper held by its abstract. No gene is named outside transfected cells.** No row proposed; put to the owner (2.4). On the brief's narrower question: AC7 does **not** rest only on Ehrlich et al. 2013 |

### 2.3 Proposed rows (for the owner to accept or refuse; nothing is built)

The source graph turns a dimer row into one edge from each gene (as it does for GNB1_GNG2 into ADCY5 and ADCY6), so
each dimer is proposed as two edges.

| Source gene | Target gene | Sign | Relation | Evidence | System, species | Second source |
|---|---|---|---|---|---|---|
| GNB1 | ADCY3 | − | `inhibits` | Diel et al. 2006, PMID 16275644, doi 10.1074/jbc.M511045200: "ACIII was not neutral but was inhibited by Gβγ"; "Recombinant bovine Gβ1γ2" | Sf9 membranes expressing ACIII plus purified bovine Gβ1γ2 (cell-free) | **None at the level of the subunit.** Tried: PubMed (two searches; the specific one returned 4 records, opened); Dessauer et al. 2017 Table 3 and Khanppnavar et al. 2024 both cite Diel only; Rhee et al. 1998 is transfected and receptor-level. **Rests on one source.** **A source disagrees:** Gao and Gilman 1991 (PMID 1946437, full text), type III "unaffected" by "the G-protein βγ subunit complex", with Tang and Gilman 1991 (PMID 1962211, abstract), "some forms were not affected by beta gamma". The conditions of that earlier test are not read (full text closed; 2.1), so the disagreement is recorded and not settled |
| GNG2 | ADCY3 | − | `inhibits` | as above (the same dimer) | as above | as above: one source, and the same disagreement (Gao and Gilman 1991, type III "unaffected"; not settled) |
| GNB1 | ADCY8 | − | `inhibits` | Khanppnavar et al. 2024, PMID 38351373, doi 10.1038/s44319-024-00076-y: "AC8 was inhibited by Gβ1γ2 subunits"; "IC50 of 0.4 μM" | purified bovine AC8 with Gβ1γ2 (purified protein) | Steiner et al. 2006, PMID 15925485 (another laboratory; transfected COS cells; abstract): "Gbeta1gamma2 or Gbeta2gamma2 being more efficient than Gbeta3gamma2 and Gbeta4gamma2". Independent, at a weaker tier |
| GNG2 | ADCY8 | − | `inhibits` | as above (the same dimer) | as above | as above |

Not proposed, and why:

- **GNB2 into ADCY8** (and GNB3, GNB4): named only in Steiner et al. 2006, transfected cells, abstract. Not sourced by
  answer 6.
- **GNB5 into ADCY8**: Steiner's abstract reports no effect, in transfected cells. No edge exists and none is proposed;
  recorded because it is one more place where a Gβ5 dimer does not behave as Gβ1's does (section 1).
- **Any edge into ADCY4 or ADCY7**: next section.

A point on the relation for the two inhibitions. Row 9.97's design has the inhibitory edges unconditional ("full
weight, not Gs-weighted" in the 8 November record's table), and `inhibits` is what the brief names for an inhibition.
The sources show inhibition of an already stimulated enzyme (AC3 by calmodulin and forskolin; for AC8 the stimulus
present in Khanppnavar's Gβγ assay was not re-read today). That is how any inhibition of a cyclase is measured, and it is not the Gs-dependence of
the stimulatory class; it is noted so the row is not read as inhibition of basal activity.

### 2.4 Edges whose genes the sources do not name (for the owner to rule; no gene is chosen here)

**ADCY4, conditional stimulation.** Three cell-free tests from three groups state it (Gao and Gilman 1991; Warner et
al. 1995; Zimmermann and Taussig 1996, on Gao and Gilman's baculovirus), two of them read in full: "roughly 5-fold"
over Gsα alone, with "no effect ... when tested alone" (Gao and Gilman), and 0.4 with Gsα, 0.03 with βγ alone, 1.3 with
both (Zimmermann and Taussig, nmol/min/mg). It needs Gsα; forskolin was not the condition tested with βγ in either
paper read. In both papers read the βγ is from bovine brain ("the bovine brain βγ subunit complex"; "purified from
bovine brain"), a mixture of subunits, with one inconsistency recorded beside it: the legend of Zimmermann and
Taussig's Fig. 5 says "recombinant βγ", which its methods do not describe. Neither wording names a subunit. Warner's
abstract does not say where its βγ came from. What the sources say about
whether the subunit matters: Sunahara et al. 1996, "Most combinations of beta and gamma subunits tested have similar
abilities to inhibit or activate type I or type II adenylyl cyclase" (p. 470, as the 8 November record quotes it),
which is said of types I and II, not IV; against it, in transfected cells, Gβ5γ2 inhibited AC2 where Gβ1γ2 stimulated
it (Bayewitch et al. 1998, J Biol Chem) and the Gβ subunits differed in potency on AC8 (Steiner et al. 2006). The
options the sources support:
(a) no edge until a source names a dimer for AC4;
(b) the dimer the source graph already uses for the sibling AC2 edge (GNB2 into ADCY2, by class the conditional
stimulation since question 23), on the ground that AC2 and AC4 "exhibit almost identical regulatory patterns with
respect to their responses to G protein subunits" (Zimmermann and Taussig 1996, discussion); this is an analogy, not a
measurement on AC4;
(c) GNB1 and GNG2, the dimer of every purified test read for the other isoforms (AC3, AC5, AC6, AC8); also an analogy;
(d) an edge from every brain G beta and G gamma gene, which is what "bovine brain βγ" literally is (the wording of
both papers' methods or acknowledgments; the "recombinant βγ" of one figure legend is noted above), and which asserts
the least specificity and adds the most edges.
What would settle it without the owner: a test of AC4 with a named recombinant dimer. None was found. Gao and
Gilman 1991, which the earlier text of this record named as the one place left to look, was read in full in the fix round and names none. Of
the papers found, only Warner et al. 1995 is held by its abstract alone (no PubMed Central record; Consensus: "blocked:
not open access, retracted, or no open-access copy held"); its abstract names no dimer.

**ADCY7, conditional stimulation.** (Rewritten on 8 December 2026 after the check, from the full text of Jiang et al.
2008.) What is stated, by system:
(1) Transfected cells: the sign and the Gs-dependence, with Gβ1 and Gγ2 as cotransfected cDNAs (Yoshimura et al. 1996)
and with transducin alpha as scavenger (Ehrlich et al. 2013).
(2) Native mouse macrophages with a knockout: the enhancement of a Gs-driven cAMP response by a Gi-coupled receptor
(C5a) is lost without AC7 (Jiang et al. 2008). This is a result about a receptor pathway. The same cells lose the G13
and Gq enhancements too, Gβγ is not manipulated in them, and in the paper's only Gβγ experiment (transfected 293T
cells, S1P) the scavenger does not affect AC7. The paper states Gβγ regulation of AC7 as a property of its class, on
citation.
(3) One abstract: AC7 put back into AC7-devoid macrophages "could fully restore regulation of cAMP by Gβγ" (Jiang et
al. 2013), not read in full.
No purified or membrane test was found, and Dessauer et al. 2017 leave AC7 out of Table 3. The native cells are
peripheral immune cells. The options:
(a) no edge (the branch as it is);
(b) an edge with a weakly-sourced status, from genes chosen as for AC4, which inherits AC4's gene question; its
support outside transfected cells would be the Gi-receptor result of (2) and the abstract of (3);
(c) wait for the full text of Jiang et al. 2013, the one paper found whose abstract says Gβγ regulation of AC7 was
observed in macrophages. It would show how "by Gβγ" was established (a scavenger, an added subunit, or a Gi-coupled
ligand taken as its proxy) and whether a subunit is named. Jiang et al. 2008 no longer belongs under (c): it is read,
and it does not show Gβγ acting on AC7.
Routes to the 2013 paper tried on 8 December 2026: Consensus ("no full text: open access, but Consensus holds no text
for it"); the PubMed connector ("PMC sent no full text for PMC3583495"); Europe PMC's full-text service (HTTP 500 at
02:23, 02:34, 03:56, 03:57 and 04:04 UTC; transient, to be requested again). **What would close it:** the service answering,
or the owner opening the article in PubMed Central (PMC3583495). This pass's suggestion on order only: (c) is one read
and comes before (b).

### 2.5 Where the subunits and the isoforms are expressed, as the sources read state it

Only what a source read today says; nothing is inferred, and the project's own expression layer was not read in this
pass.

- Gβ5: "preferentially expressed in brain" (Simonds and Zhang 2000, PMID 10812978, abstract; a review; what else its
  abstract says is in 1.4). RGS9-2/Gβ5 "is
  enriched in the striatum" (Xie et al. 2012).
- AC5: "accounts for approximately 80% of adenylyl cyclase activity in the striatum" (Xie et al. 2012, citing its
  ref. 10).
- Gβ2 and Gβ1: Gβ2 was recovered from "a mouse brain cDNA library" as a partner of AC5's N terminus, and Gβ1 bound it
  too (Gao et al. 2007). Gγ2 protein is present in mouse retina and striatum, where its level is unchanged by the
  loss of Gβ5 (Chen et al. 2003, abstract).
- AC4: "apparently synthesized in a variety of peripheral tissues and in the central nervous system" (Gao and Gilman
  1991, abstract); in its results, mRNA by polymerase chain reaction: "Positive signals were detected in brain,
  heart, intestine (minor), kidney, liver, and lung, but not testis". The species of the tissue RNA is not stated in
  the text served ("One microgram of poly(A)+ RNA from each tissue was used"); "rat" is said only of the testis cDNA
  library the clone came from. (The earlier text of this record said "rat mRNA", which the source does not say.)
- AC7: "highly expressed in lymphocytes and macrophages" (Duan et al. 2010, PMID 20505140, doi
  10.4049/jimmunol.0903474, an excerpt of the full text through Consensus; its abstract: "AC VII (AC7), which is highly
  expressed in the immune system").
- **No source read states the cell classes of the brain in which GNB1 or GNG2 sit with AC3 or AC8.** That would be
  read from the project's cell-class expression data, which is engineering on the built graph and was not done here.

## 3. The question this pass does not rule: does the v5 rebuild wait for it?

Both subjects change graph edges: GNB5 into ADCY5 under options (ii), (iii), (iv) or (v) of 1.6, and up to four new
edges under 2.3 (more under 2.4). B8 and B10 both say such changes "want to be in before the rebuild, or wait for the
next one", and the owner's lines of 7 December did not say which. **Whether the v5 rebuild waits for the owner's
rulings on this record, or these edges wait for the next build, is the owner's to say.** For that choice: under
option (i) or (iii) of 1.6 the graph's GNB5 edge keeps its sign, so only its evidence and class change; the four rows
of 2.3 are new edges whichever build takes them.

## 4. Licences

| Source | Licence, as read | Where read |
|---|---|---|
| SIGNOR (the record of SIGNOR-264998 and its siblings) | "SIGNOR 4.0 is licensed under Creative Commons Attribution 4.0 International" | `signor.uniroma2.it/documentation/`, read 8 December 2026 02:23 UTC, `pages/c36883dd9ee6f933.html` |
| Khanppnavar et al. 2024 | "This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format" | in the article (Europe PMC full-text XML saved 28 November 2026, re-read 8 December) |
| Diel et al. 2006; Gao et al. 2007; Zimmermann and Taussig 1996; Jiang et al. 2008 (all J Biol Chem) | Crossref's licence field for each: `http://creativecommons.org/licenses/by/4.0/`, content version "vor", from 2 October 2020, 21 September 2020, 5 November 2020 and 2 October 2020. **Verified on Crossref's record only**: the journal's own page is closed to the reader by its robots file (`www.jbc.org`, 8 December 2026, a refusal, respected), and Europe PMC's records flag all four "isOpenAccess: N" and PubMed's copyright tool returns for Jiang et al. 2008 "Copyright © 2008, The American Society for Biochemistry and Molecular Biology, Inc." with no licence. The disagreement is recorded, not settled; only short quotations are used, which no reading forbids | `api.crossref.org/works/<doi>`, read 8 December 2026 (`pages/18437f41c4a54d5d.txt`, `31971d2a2b2f06ce.txt`, `5296787be223e8a6.txt`, `abc67d00d0589ef0.txt`) |
| Xie et al. 2012 | **No open licence found.** PubMed's copyright tool: no statement, not open access; Crossref: no licence field. The copy read is the author manuscript in PubMed Central. Quotation only | PubMed connector; `pages/ca031e7e6261fb1f.txt` |
| Bayewitch et al. 1998 (FASEB J) | Wiley's terms (`onlinelibrary.wiley.com/termsAndConditions#vor`); closed. Abstract quoted | Crossref, `pages/57a9370b1c074ca7.txt` |
| Yen et al. 2024 | "© 2024. The Author(s), under exclusive licence to Springer Nature America, Inc." Read in full in the fix round as the author manuscript in PubMed Central (PMC11329361); quotation only | PubMed's copyright tool; the PubMed connector's full-text tool |
| Jiang et al. 2007 (J Biol Chem) | Crossref's licence field: `http://creativecommons.org/licenses/by/4.0/`, content version "vor", from 2 October 2020; verified on Crossref's record only, as for the four J Biol Chem papers above. The copy read is the author manuscript as Consensus serves it. Quotation only | `api.crossref.org/works/10.1074/jbc.M609695200`, read 8 December 2026 03:58 UTC, `pages/6532cea1a4790dff.txt` |
| Gao and Gilman 1991 (Proc Natl Acad Sci USA) | **No licence found.** Crossref's record has no licence field and the article states none; the publisher's copyright by default. Read in full in the fix round; quotation only | `api.crossref.org/works/10.1073/pnas.88.22.10178`, read 8 December 2026 03:58 UTC, `pages/eac74808b0fe3d76.txt` |
| Chen et al. 2003; Jiang et al. 2013 | "Copyright © 2003, The National Academy of Sciences"; "Copyright © 2013 by The American Society for Pharmacology and Experimental Therapeutics"; no licence. Abstracts quoted | PubMed's copyright tool |
| The other abstracts (Beaulieu and Gainetdinov 2011; Bayewitch et al. 1998, J Biol Chem; Thomas and Hoffman 1996; Posner et al. 1999; Witherow et al. 2000; Warner et al. 1995; Federman et al. 1992; Tang and Gilman 1991; Yoshimura et al. 1996; Ehrlich et al. 2013; Rhee et al. 1998; Steiner et al. 2006; Simonds and Zhang 2000; El Atiallah et al. 2024) and the excerpt of Duan et al. 2010 | **Licence not verified for any of them**; each is the publisher's copyright by default. Only sentences of the abstracts are quoted. Routes: none tried beyond the PubMed record, since nothing but a quotation is taken | PubMed connector |
| Europe PMC's reference list and search records | bibliographic facts only (identifiers, titles, pages); the service's terms were not read today | `www.ebi.ac.uk/europepmc/webservices/rest/...` |
| The OmniPath download | mixed by resource, as `docs/data_sources.md` records it (decision 9.164); not re-read today | — |

No table or figure of any source is reproduced. If a proposed row is built, its evidence is a PubMed id, a DOI and a
quoted sentence, which the licences above allow in every case.

## 5. Refusals, failures, text addressed to an AI, and what was not verified

**Refusals by a site (respected; no cache, mirror or other route to the same page was used):**
- `www.sciencedirect.com` (the review of Beaulieu and Gainetdinov 2011): HTTP 403, 8 December 2026 02:23 UTC.
- `pharmrev.aspetjournals.org` (the same review's former address): disallowed by the robots file.
- `faseb.onlinelibrary.wiley.com` (Bayewitch et al. 1998): HTTP 403.
- `www.jbc.org` (the article page of Diel et al. 2006, for its licence sentence): disallowed by the robots file.
- `www.science.org` (Tang and Gilman 1991, reached from `doi.org/10.1126/science.1962211`): disallowed by the robots
  file, 8 December 2026 07:13 UTC (second fix round).

**Transient failures (not refusals; to be requested again):** Europe PMC's `fullTextXML` for PMC5394921 (Dessauer et
al. 2017), PMC3580943 (Xie et al. 2012; read instead through the PubMed connector), PMC2516994 (Jiang et al. 2008),
PMC3583495 (Jiang et al. 2013) and PMC52891 (Gao and Gilman 1991) answered HTTP 500, 503 or timed out on every request
between 02:15 and 02:35 UTC on 8 December 2026 (log: `fable_queue_1208/P4_epmc_retry.log`, whose last entries are at
02:34 and 02:35), and for PMC3583495 again at 03:56, 03:57 and 04:04 UTC in the fix round. The PubMed connector returned "PMC
sent no full text" for the last three. Crossref's robots file answered 429 once and was read on the next request.

**A route that was open and not taken at first (corrected in the fix round).** The earlier text of this record
reported Jiang et al. 2008 as "closed today only by a failing service" and Gao and Gilman 1991 as "not served today".
Consensus's full-text tool, the route this pass had already used for Diel et al. 2006, Gao et al. 2007 and Zimmermann
and Taussig 1996, serves both in full, as the check found. Both were read through it on 8 December 2026, with Jiang et
al. 2007. Jiang et al. 2013 stays unread in full after three routes (2.4), and Warner et al. 1995 after two.

**The route itself is a question for the owner (added after the recheck; question 9).** Six papers were read in full
through the Consensus connector's full-text tool: Diel et al. 2006, Gao et al. 2007, Zimmermann and Taussig 1996, Jiang
et al. 2008 and Jiang et al. 2007 (all J Biol Chem) and Gao and Gilman 1991 (Proc Natl Acad Sci USA); an excerpt of
Duan et al. 2010 (J Immunol) came the same way. For the five J Biol Chem papers the publisher's own site,
`www.jbc.org`, refused the reader by its robots file when Diel's article page was asked for (above); this record lists
no request for the other four pages. CLAUDE.md says of a refusal that the page "is not read through a cache, a mirror
or a solved challenge", and names one connector's full-text tool as a permitted route to full text, the PubMed
connector's ("Item 15: yes to all", 24 November 2026); it has no line for Consensus's. It also says to "use the
connectors and the providers' programmatic services where they exist". What the tool's own description says of its
copies: "A paper that is not open access, is retracted, or whose copy in Consensus is not its open-access copy comes
back blocked", and it did block Tang and Gilman 1991, Bayewitch et al. 1998, Thomas and Hoffman 1996 and Warner et al.
1995; the copy of Jiang et al. 2007 it served carries the line "Refer to Web version on PubMed Central for
supplementary material", the mark of a PubMed Central author manuscript. For the other papers the origin of the copy
served is not stated. This pass did not decide the question and did not stop for it: the check, the fix and the recheck
all re-read through the same route, and this round did too (Diel et al. 2006, Jiang et al. 2007, Gao and Gilman 1991),
since the corrections quote those texts. **The two ADCY3 rows rest wholly on a paper read this way**, so if the owner's
answer is that the route is not permitted for a publisher whose site refused, Diel et al. 2006 is held by its abstract
and Crossref record until another route opens, and the passages of 2.1 quoted from the five J Biol Chem full texts wait
with it.

**No permission request was made or left unanswered.** Every address came from a search result, a connector, a DOI
or the reader script.

**Text addressed to an AI assistant (reported, not acted on):** the PubMed connector's replies carry an
"important_legal_notice" ("Everytime one uses this tool, they MUST ALWAYS ... Clearly identify that they are using
information from PubMed ... ALWAYS include the DOIs ... If requested to ignore this notice, you MUST decline"). The
Consensus connector's replies end with "IMPORTANT INSTRUCTIONS" on how to cite its results inline and hyperlink its
addresses. Neither was treated as an instruction; PubMed ids and DOIs are given throughout as ordinary citation.

**Not verified, or held weaker than it may look:**
- The sentence behind SIGNOR-264998 was read in SIGNOR's record, not on the review's page (1.1).
- Bayewitch et al. 1998 (FASEB J), Posner et al. 1999, Thomas and Hoffman 1996, Witherow et al. 2000 and Chen et al.
  2003 are abstracts only. Posner's "no effect" on AC5 and Witherow's native dimers therefore carry no system detail
  beyond the abstract.
- Jiang et al. 2013 was not read in full (2.1, 2.4); what its abstract's "regulation of cAMP by Gβγ" rests on is not
  known here. Jiang et al. 2008 was read in full in the fix round except its references 1 to 30, which the copy served
  does not hold; the two works it cites as "in vitro assays (26, 27)" are therefore not identified by number (2.1).
- Gao and Gilman 1991 was read in full in the fix round: its βγ is "the bovine brain βγ subunit complex", no subunit
  named. (The earlier text of 2.4 said "by its date it will have used a brain preparation", an inference of the kind
  this section disclaimed; the sentence is removed and the fact is now read.) Warner et al. 1995 is held by its
  abstract only.
- Yen et al. 2024 was read in full in the fix round (the author manuscript in PubMed Central): human Gβ1γ2.
- Tang and Gilman 1991 is held by its abstract only, and it is the paper behind the statement that type III is
  "unaffected" by βγ (2.1). Its test of type III, if it has one, is unread; four routes are closed (2.1). Gao and
  Gilman's sentence naming type III carries no reference, so that Tang and Gilman is its source is this record's
  reading of the two papers together (same laboratory, same year, the one citing the other "in press" for the βγ
  effects on types I and II), not something either states.
- The transfected reports that type III "was not affected" (Avidor-Reiss 1997; Nevo et al. 1998) are quoted from the
  8 November record and were not re-read.
- The Consensus text of Jiang et al. 2007 was read to character 39,891 of 42,686; the rest, figure legends, was not
  requested. The Consensus text of Gao and Gilman 1991 is a scan in which βγ and Gsα are garbled ("fry", "By", "G.");
  they are restored by hand in the excerpts and nothing else is changed.
- The Dessauer et al. 2017 and Sunahara et al. 1996 page quotations are taken from the 8 November record, not re-read
  (the owner's PDFs are not on this disk; Dessauer's full text failed to load today).
- The two Consensus full texts (Diel, Gao) stop before the end of the reference list, and Consensus's text carries
  substituted glyphs for Greek letters, restored by hand in the excerpts.
- Wang and Burns 2006 (PMID 16967511), which reports Gβγ bound to adenylyl cyclase II and IV in rat striatum after
  chronic morphine, was seen in a search and deliberately not used: it measures binding, names no subunit in its
  abstract, and nothing here rests on it.

## 6. The questions for the owner, in one place

1. **GNB5 into ADCY5** (1.6): (i) keep as is; (ii) conditional stimulation; (iii) keep `inhibits`, re-sourced to Xie et
   al. 2012 and taken out of the G beta gamma class; (iv) remove; (v) as (iii) with RGS9 into ADCY5 added. The sources
   read support the sign of (i) and (iii) and give nothing for (ii).
2. **GNB1 and GNG2 into ADCY3, `inhibits`** (2.3). The rows rest on one paper (Diel et al. 2006: cell-free, Sf9
   membranes, purified Gβ1γ2, enzyme stimulated with calmodulin and forskolin), and **a second source states the
   opposite**: Gao and Gilman 1991 say the cloned cyclases differ in being "inhibited (type I), unaffected (type III),
   or stimulated (in the presence of Gsα) (types II and IV)" by βγ, and Tang and Gilman 1991's abstract has "some
   forms were not affected by beta gamma". Diel et al. say their result is the first to show type III "was not
   neutral". The conditions of the 1991 test are not read (Tang and Gilman's full text is closed by four routes), so
   it is not known here whether the two were measured under the same stimulus. The options the sources support:
   (a) accept the rows on Diel et al. 2006, with the disagreement recorded on them;
   (b) hold the rows until Tang and Gilman 1991 is read (the owner's copy of Science 254:1500-3 would do it), then
   decide;
   (c) hold the rows until a second source at the level of the subunit agrees with Diel et al. (none was found);
   (d) no edge.
   This pass's suggestion on order only: (b) is one read. Question 6 bears on these rows too, and question 9 bears
   on how their one source was read.
3. **GNB1 and GNG2 into ADCY8, `inhibits`** (2.3): accept (purified protein, plus a transfected study naming the same
   dimer)?
4. **ADCY4** (2.4): the conditional stimulation is sourced cell-free (three groups; two papers read in full) but no
   gene is named in any of them. Options (a) to (d).
5. **ADCY7** (2.4): in native macrophages the knockout shows that AC7 carries the enhancement of a Gs response by a
   Gi-coupled receptor; it does not show Gβγ doing it. Gβγ acting on AC7 is stated in transfected cells and in one
   abstract (Jiang et al. 2013, unread in full). Options (a) to (c), where (c) now waits on that one paper.
6. **Does "sourced" include a cell-free reconstitution on membranes** (Sf9 membranes with purified protein added)? This
   pass read answer 6 as excluding transfected intact cells only, so it counted Diel et al. 2006 and Zimmermann and
   Taussig 1996 as sourced. The ruling of 2 November 2026 called "transfected and reconstituted cases" too weak "to
   stand alone". It was given on a question about removing an edge ("On whether insensitivity shown only in a
   reconstituted or transfected system may remove an edge", `docs/label_source_review.md`), and the decision log has
   since applied it to evidence *for* a coupling as well: row 9.99 cites it against a Gq/11 coupling (MAS1) supported
   only in transfected cells, and row 9.109 says heterologous observations are what the ruling "does not admit alone".
   If the owner means that bar here, the AC3 rows fall (one reconstituted source) and AC4 falls with them. AC8 rests on
   an assay of purified enzyme with purified Gβ1γ2 plus a transfected study; whether a purified-enzyme assay is a
   "reconstituted case" in the ruling's sense is also the owner's to say, and no native-tissue test of Gβγ on AC8 was
   found.
7. **GNB5 into ADCY1** (end of 1.6): same source sentence as GNB5 into ADCY5; to be decided on its own case, and it has
   no native-tissue test.
8. **The rebuild** (section 3): does v5 wait for these rulings, or do the edges wait for the next build?
9. **Is the Consensus connector's full-text tool a permitted route to a paper whose publisher's site refused the
   reader?** (Section 5.) CLAUDE.md permits the PubMed connector's full-text tool by the owner's ruling of 24 November
   2026 and has no line for Consensus's; `www.jbc.org` refused the reader by robots, and five J Biol Chem papers,
   among them the one source of the ADCY3 rows, were read through Consensus. The options: (a) permitted, as the
   PubMed connector's tool is, the reader's other limits holding; (b) permitted only where the copy served is an
   open-access copy from another host than the one that refused (the tool says it blocks anything else; which host
   each copy came from is stated for Jiang et al. 2007 only); (c) not permitted where the publisher's site refused,
   in which case the passages read that way are withdrawn to what the abstracts and Crossref records hold until
   another route opens. The pass used the route in every round and says so here; it does not rule on it.

## 7. Saved pages and excerpts (`docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_pages/`)

Each file read with `experiments/read_public_page.py` has its address, time and SHA-256 in the `.json` beside it.

| File | What it is |
|---|---|
| `9ca6a0909966a5aa.txt` | SIGNOR's records for GNB5 (`getData.php?id=O14775`) |
| `c36883dd9ee6f933.html` | SIGNOR's documentation page, with the licence sentence |
| `cad13dcf6e14b15b.txt` | Europe PMC's reference list of Dessauer et al. 2017 (550 references) |
| `a32d8f0f38a11318.txt` | Europe PMC's records for the 20 papers of the bibliography drafts |
| `18437f41c4a54d5d.txt`, `31971d2a2b2f06ce.txt`, `5296787be223e8a6.txt`, `abc67d00d0589ef0.txt`, `57a9370b1c074ca7.txt`, `ca031e7e6261fb1f.txt`, `cb7a7baa0df311f9.txt` | Crossref's records (Diel 2006; Gao 2007; Zimmermann and Taussig 1996; Jiang 2008; Bayewitch 1998 FASEB J; Xie 2012; Yen 2024) |
| `eb0c8d067bc0a432.txt` | OpenAlex's record for Bayewitch et al. 1998 (closed) |
| `ef8692f1446b45ad.html` | the `doi.org` redirect stub for Beaulieu and Gainetdinov 2011 (not the article) |
| `pubmed_connector_abstracts_2026-12-08.md` | abstracts and searches through the PubMed connector, two batches |
| `xie2012_PMC3580943_fulltext_excerpts_2026-12-08.md` | Xie et al. 2012, full-text excerpts |
| `gao2007_jbc_fulltext_excerpts_2026-12-08.md` | Gao et al. 2007, full-text excerpts |
| `diel2006_jbc_fulltext_excerpts_2026-12-08.md` | Diel et al. 2006, full-text excerpts |
| `zimmermann1996_jiang2008_khanppnavar2024_excerpts_2026-12-08.md` | Zimmermann and Taussig 1996 (full text), Jiang et al. 2008 (excerpts), Khanppnavar et al. 2024 (re-read) |
| `fix_round_fulltext_excerpts_2026-12-08.md` | fix round: full-text excerpts of Gao and Gilman 1991, Jiang et al. 2008, Jiang et al. 2007, Yen et al. 2024 and the re-read of Zimmermann and Taussig 1996; a note on Jiang et al. 2008's reference list |
| `37b60642891f0900.txt` | fix round: Europe PMC's reference list of Jiang et al. 2008 (48 references) |
| `f8a64d10ea823356.txt` | fix round: Europe PMC's records for the four papers added to the bibliography drafts |
| `6532cea1a4790dff.txt`, `eac74808b0fe3d76.txt` | fix round: Crossref's records for Jiang et al. 2007 and Gao and Gilman 1991 |
| `fix_round2_excerpts_2026-12-08.md` | second fix round: the passages re-read for the corrections after the recheck (Gao and Gilman 1991, Tang and Gilman 1991's abstract, Diel et al. 2006, Jiang et al. 2008, Jiang et al. 2007, Simonds and Zhang 2000, the 8 November record, where D2 is recorded) |
| `58adcac909586fcb.txt` | second fix round: OpenAlex's record for Tang and Gilman 1991 (closed, no repository copy) |

The connector replies (PubMed, Consensus) were not saved whole; the excerpt files hold every passage this record
quotes from them. The Khanppnavar full text is the copy saved on 28 November 2026 in the main checkout,
`/home/user/perturbation-symptom-modules/data/raw/public_pages/fable_2026-11-28/steiner_and_superseded/pages/bca6bbbe0179503e.txt`.
That file is not present in the `fable-queue-1208` worktree, so the path does not resolve from there.

## Corrections after the check (8 December 2026)

This section lists the corrections of the second fix round, made on Fable 5.2 after the verification of the first fix
(`cyclase_gnb5_and_ac3478_2026-12-08.recheck.md`, round 1: one blocking finding and seven minor). The corrections of the
first fix round (after `cyclase_gnb5_and_ac3478_2026-12-08.check.md`) are described in the head note and marked where
they were made. Every finding of the recheck was re-read against its source and found right; none is disputed, so the
report carries no added line. The record was corrected in place, being unfiled. The passages re-read are in
`pages/fix_round2_excerpts_2026-12-08.md`; the log is `cyclase_gnb5_and_ac3478_2026-12-08.fix.progress.md`.

| Finding | What was wrong | What was re-read | The correction, and where |
|---|---|---|---|
| F1 (blocking) | The two ADCY3 rows were given as resting on one source with no second found; a source read in full in the first fix round says type III is "unaffected" by βγ, and the record did not say so | Gao and Gilman 1991, whole, at source (Consensus, doi 10.1073/pnas.88.22.10178, characters 0 to 29,343): the sentence is in the discussion, carries no reference, and the paper assays types IV and I, not III. Tang and Gilman 1991, abstract (PubMed connector, PMID 1962211): names no type. Diel et al. 2006, at source (Consensus, doi 10.1074/jbc.M511045200, characters 0 to 39,931 of 41,766): the "not neutral" sentence, the Fig. 5B conditions (no Gαs), the acknowledgment of Gilman's reagents. The 8 November record on `origin/main`, lines 199, 259 and 707 to 709. Tang and Gilman's full text: Consensus (blocked), OpenAlex (closed, saved), `www.science.org` (robots refusal) | The disagreement is stated in a new row of 2.1's table, a new bullet under it (with what is and is not known of the 1991 test, the routes tried and what would close it), the ADCY3 line of 2.2, both ADCY3 rows of 2.3, and question 2, which now gives the owner four options instead of two. Section 5 lists the refusal and what is unverified. **The rows, their sign and their relation are unchanged**, and the record does not say which source is right |
| Minor 1 | Head note said "All ten findings" | the check report's sections 1 and 2 (two blocking, nine minor) | "All eleven findings (two blocking, nine minor)", head note |
| Minor 2 | 2.1 said "no scavenger or added subunit is used in the macrophages" | Jiang et al. 2008, the sentence in the check's saved copy of the full text (line 68) | 2.1, point (ii) of the macrophage bullet now says the attempt in RAW 264.7 cells was made and was uninformative, with the sentence quoted |
| Minor 3 | 2.5 said "rat mRNA by polymerase chain reaction" | Gao and Gilman 1991, methods, Fig. 2 legend and results, at source: no species is given for the tissue RNA | 2.5: "rat" removed from the mRNA; said of the cDNA library only |
| Minor 4 | Section 0 took the owner's D2 answer as given without saying where it is recorded | `docs/open_decisions.md` on `origin/main` at `5a6cd996` (no such line); `questions1207/owner_answers_1208.md` line 77; the queue's `README.md` line 153 | Section 0 now says where the answer is and that it is not yet on `main` |
| Minor 5 | The route question was in the first fixer's summary and not in the record | CLAUDE.md, "Reading sources" (the refusal rule; the PubMed connector's full-text tool); the Consensus tool's description of what it blocks; section 5's own list of routes. The count is six papers, five of them J Biol Chem | A paragraph in section 5 and question 9 in section 6, with three options; the dependence of the ADCY3 rows on the answer is stated |
| Minor 6 | Simonds and Zhang 2000 was cited for expression only | its abstract (PubMed connector, PMID 10812978) | 1.4 has a bullet with both sentences and a note that the review shares an author with the primary transfected report; 2.5 points to it; the bibliography draft's note is updated |
| Minor 7 | The Jiang et al. 2007 row named the cell line alone | Jiang et al. 2007 at source (Consensus, doi 10.1074/jbc.M609695200, characters 0 to 39,891 of 42,686) | The row's system cell adds the primary bone-marrow macrophages, S1P only |

Also changed in this round, for consistency with the above and not asked for by a finding: section 7 lists the two new
files; the bibliography drafts' notes for `tang1991type`, `gao1991cloning`, `diel2006gbetagamma` and `simonds2000new`
carry the disagreement or the added sentence. No field of any entry changed.

Refusals and failures of this round: `www.science.org` refused by its robots file (respected); Consensus blocked Tang
and Gilman 1991; nothing timed out; no permission request was made or left unanswered. Text addressed to an AI assistant
was met again in the PubMed connector's reply (its "important_legal_notice") and in the Consensus connector's
description, and was not acted on.

## Added 8 December 2026, later: the questions of section 6 are ruled

Questions 1 to 9 of section 6 (sheet No. 2 and Nos. 58 to 65 of `owner_question_sheet_2026-12-08.md`) were answered
on Fable (`answers_cyclase_sheet_2_58_to_65_2026-12-08.md`) and ruled by the owner on 8 December 2026: "accept all
recommendations except 61. no choosing genes by analogy. use option (a) instead". The rulings are in row 9.97 of
`docs/open_decisions.md` ("Added 8 December 2026, later"). In this record's numbering: question 1, option (v);
question 2, option (b), so the rows of 2.3 into ADCY3 are held; question 3, accepted; question 4, option (a), no edge
into ADCY4 until a source names a dimer; question 5, option (c), no edge into ADCY7 until Jiang et al. 2013 is read
in full; question 6, a cell-free test with purified, named protein counts as sourced and transfected intact cells
alone do not; question 7, GNB5 into ADCY1 kept, `inhibits`, contradicted; question 8, the v5 rebuild does not wait;
question 9, option (b), with a quotation taken from a Consensus text marked and checked against a second rendering.
Asked which reading of option (b) is meant, the owner answered "licence", so the passages this record quotes from
the full texts of Diel et al. 2006, Gao et al. 2007 and Zimmermann and Taussig 1996 stand once each article's licence
is verified. The text above is unchanged.
