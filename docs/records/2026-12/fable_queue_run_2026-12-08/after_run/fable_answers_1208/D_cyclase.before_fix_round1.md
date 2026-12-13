# Fable's answers to sheet Nos. 2 and 58 to 65: the cyclase record (decision 9.97)

Pass D of the answers the owner asked for on 8 December 2026 ("2 have Fable answer the cyclase questions"). Model:
Fable 5.2 (`claude-fable-5-2`) throughout; no fallback notice was seen. Progress log: `D_cyclase.progress.md` beside
this file. Bibliography drafts: `D_cyclase.bib`. Pages and excerpts saved by this pass: `D_cyclase_pages/`.

**These are recommendations. The owner rules.** Asked whether Fable's answers are recorded directly or come back
first, the owner chose "Back to me first (Recommended)". Nothing here is recorded in `docs/open_decisions.md`, and no
record, config, code or bibliography file was changed.

What this pass read:

- the sheet's entries Nos. 2, 58 to 65 and 178 to 180 whole, and its sections 6.24 and 6.26;
- the cyclase record whole (`docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md` in the `land-partD-1208`
  worktree), the final verdict of its recheck, and its saved excerpts of Xie et al. 2012 and Diel et al. 2006;
- row 9.97 of `docs/open_decisions.md` on `origin/main` at `df43906c`, whole, and the passages of rows 9.99 and 9.109
  that apply the ruling of 2 November 2026; `docs/label_source_review.md` sections 40 and 44; the 8 November record
  `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md` at the lines the cyclase record cites;
- the saved full text of Khanppnavar et al. 2024 (the copy of 28 November 2026 in the main checkout);
- new, through the PubMed connector: 35 abstracts from nine searches (listed in the progress log; the excerpts relied
  on are in `D_cyclase_pages/pubmed_abstract_excerpts_2026-12-08.md`);
- Crossref records for six of the new papers and Europe PMC's records for twelve (saved in `D_cyclase_pages/`).

What this pass could not read, and why:

- **Jiang et al. 2013 in full** (PMC3583495): the PubMed connector again answered "PMC sent no full text for
  PMC3583495"; Europe PMC's full-text service answered HTTP 500 at 16:52 UTC and timed out at 16:56 and 17:09 UTC on
  8 December 2026. Transient, not a refusal; to be requested again.
- **Europe PMC's full-text service as a whole** failed on every call of this pass (500 or a timeout), for three
  articles. Its search service failed until 17:02 UTC and answered from 17:08 UTC, so the bibliography drafts are
  confirmed against Europe PMC as the convention of commit `8ad304c` asks (12 of 12 records found).
- **Olianas et al. 2013 in full**: the publisher's page (`karger.com`, reached from `doi.org/10.1159/000335208`)
  answered HTTP 403 at 17:10 UTC, a refusal, respected. The paper has no PubMed Central record. It is held by its
  abstract.
- **The Consensus connector's full-text tool was not used**, because whether it is a permitted route is No. 65 and is
  the owner's to rule. Everything this pass adds comes from the PubMed connector, Crossref and files already on disk.
- Tang and Gilman 1991, Sunahara et al. 1996 (the owner's PDF is not on this disk) and the three copies of Nos. 178
  to 180 were not read; the last section says what would change if they were.

A measurement carries its graph: the only counts used here are the cyclase record's, read from the pinned OmniPath
download of 23 November 2026, which is a download and not a built graph. No v5 graph was read. The edge code of
decision 9.97 is on a local branch of 4 December 2026 (`worktree-agent-ad1bb3625b6b60fc4`, `d15faa79`), not on
`origin/main`; there GNB5 into ADCY5 stays plain `inhibits` (`tests/test_cyclase_edges_9_97.py`, line 121).

---

## No. 2. Cyclase record: question 8 (what the v5 rebuild waits for)

### 1. The question

> 8. **The rebuild** (section 3): does v5 wait for these rulings, or do the edges wait for the next build?

### 2. Recommended answer

**The second option: the v5 rebuild does not wait for the rulings on this record; the edges that are not ruled when
the rebuild starts wait for the next build.** With one rider that costs the rebuild nothing: any of Nos. 58, 60, 61
and 64 that the owner confirms before the cyclase branch of 9.97 lands goes in with that branch, since each is a
constant in a table and the branch is already owed to the batched rebuild. Nos. 59 and 62 cannot be settled today
(each waits on a paper that could not be read) and take the next build in any case.

**The timing is the owner's to confirm.** This is a recommendation on what the edges change, not a ruling.

### 3. Reasoning and evidence

What each question changes in the graph, under the answer recommended below for it:

| Sheet No. | Edge | Change if the recommendation is confirmed | Sign changes? | New edge? |
|---|---|---|---|---|
| 58 | GNB5 into ADCY5 | evidence re-sourced, status added, taken out of the G beta gamma class; RGS9 into ADCY5 added | No, stays `inhibits` | One (RGS9 into ADCY5), or none under option (iii) |
| 59 | GNB1 and GNG2 into ADCY3 | held; nothing built | n/a | None now |
| 60 | GNB1 and GNG2 into ADCY8 | two `inhibits` edges added | n/a | Two |
| 61 | G beta gamma into ADCY4 | two conditional-stimulation edges added (GNB1, GNG2), labelled as gene by analogy | n/a | Two, or none under option (a) |
| 62 | G beta gamma into ADCY7 | none | n/a | None |
| 64 | GNB5 into ADCY1 | status only | No, stays `inhibits` | None |

What the rebuild would carry wrong if it did not wait:

- **No edge with the wrong sign.** The one existing edge in question whose sign could have been wrong, GNB5 into
  ADCY5, keeps the sign the native evidence gives it. The cyclase record's section 3 says the same: "under option (i)
  or (iii) of 1.6 the graph's GNB5 edge keeps its sign, so only its evidence and class change". The sign rests on Xie
  et al. 2012 (native mouse striatum, knockout): "cAMP concentration in striatum of Gβ5−/− mice that lack all R7 RGS
  proteins was substantially increased as compared to wild-type littermates" (read in the record's saved excerpts,
  `xie2012_PMC3580943_fulltext_excerpts_2026-12-08.md`; the author manuscript in PubMed Central; no open licence
  found, quotation only).
- **Up to five edges would be missing**, not wrong: two into ADCY8, two into ADCY4 and one from RGS9 into ADCY5. They
  are missing from every graph built so far, since the source holds none of them ("none of them is into ADCY3, ADCY4,
  ADCY7 or ADCY8", the record's section 2, on the download of 23 November 2026). So v5 without them is no worse on
  these cyclases than the graph it replaces; it leaves AC8 and AC4 without the G beta gamma input that their
  siblings AC1, AC2, AC5 and AC6 carry, which is an incompleteness the next build closes.
- **Two statuses would be out of date** (GNB5 into ADCY5 and into ADCY1), which touches the evidence family of 9.97 and
  not the tested propagation (row 9.97: the family affects "the edge-gate arm and not the tested propagation").

Why not the first option. Holding the rebuild for all of this record's rulings would hold it for Nos. 59 and 62,
which wait on Tang and Gilman 1991 (closed by four routes; the owner's copy) and on Jiang et al. 2013 (a service that
failed again today). Neither can add an edge that changes a sign already in the graph.

Row 9.97's status column on `origin/main` already places the ruled changes with the batched rebuild: "The edge changes
and the evidence family wait for the batched rebuild". The rider above only extends that to whatever the owner
confirms in time.

### 4. Confidence, and what would change the answer

**High** that nothing here puts a wrong sign into v5. **Moderate** on the recommendation itself, because it is a
judgment of cost that is the owner's. It would change if the owner ruled option (ii) or (iv) for No. 58 (a sign
change or a removal of an existing edge): then that one edge should be in before the rebuild, and it can be, since
it is a one-line change on the 9.97 branch.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. The owner's answer to this number was "2 have Fable answer the cyclase questions", which asks for this
answer and does not rule the timing. Nos. 1, 3 and 4 concern the item 21 record and MAR11311 and do not touch the
cyclase edges. The sheet says Nos. 58 to 65 hold the rebuild "only if No. 2 is answered that the v5 rebuild waits";
under this recommendation none of them holds it.

### 6. What the owner must decide beyond confirming

Only the timing itself: confirm that v5 does not wait, or say that it does. If it does not wait, whether the rider is
wanted (confirmed cyclase rulings ride with the 9.97 branch) or every edge of this record waits for the next build.

---

## No. 58. Cyclase record: question 1 (GNB5 into ADCY5)

### 1. The question

> 1. **GNB5 into ADCY5** (1.6): (i) keep as is; (ii) conditional stimulation; (iii) keep `inhibits`, re-sourced to Xie et al. 2012 and taken out of the G beta gamma class; (iv) remove; (v) as (iii) with RGS9 into ADCY5 added. The sources read support the sign of (i) and (iii) and give nothing for (ii).

### 2. Recommended answer

**Option (v)**: keep GNB5 into ADCY5 `inhibits`, re-sourced to Xie et al. 2012, taken out of the G beta gamma class,
with a status saying it rests on one laboratory; and add RGS9 into ADCY5 `inhibits` as a curated edge from the same
paper with the same status. **If the owner wants a second laboratory before any new edge is added, option (iii)** is
the same answer without the new edge, and nothing in it is wrong.

Not (i): the sign is right but the source row does not state it. Not (ii): no source shows it and native tissue shows
the opposite sign. Not (iv): it would delete an inhibition that the best evidence read supports.

### 3. Reasoning and evidence

**The physiology of this case.** In neurons G beta 5 is not a conventional G beta gamma subunit. It is the obligate
partner of the R7 RGS proteins, and in striatum of RGS9-2. Xie et al. 2012: "All R7 RGS proteins exist as obligate
complexes with the type 5 G protein β subunit (Gβ5), which is essential for the structural integrity and proteolytic
stability of the R7 RGS complex". Witherow et al. 2000 (abstract, as the record quotes it): "neither RGS-free Gbeta(5)
nor Gbeta(5)-free RGS could be detected". So the species that meets AC5 in a striatal neuron is RGS9-2/Gβ5, and what
it does there was measured in three kinds of experiment in one paper:

- knockout, native tissue: "increased cAMP content in Gβ5−/− tissues resulted from significantly higher basal
  activity (Fig. 1B)";
- purified complex on Sf9 membranes carrying AC5: "purified recombinant RGS9-2/Gβ5 complex inhibited the basal
  activity of recombinant AC5 expressed in insect Sf9 cells in a dose-dependent manner, an effect that was also seen
  with the GAP-deficient N364H mutant (Fig. 2E)";
- native striatal membranes with purified protein, where the conventional dimer does the opposite: EC50 for
  Gαs-GTPγS "164 ± 45 nM, for Gβ1γ2: 27 ± 5 nM, 584 ± 90 nM for wild type RGS9-2/Gβ5".

(All three from Xie et al. 2012, PMID 22932702, doi 10.1126/scisignal.2002922, re-read today in the record's saved
excerpts. Licence: none found; PubMed's copyright tool has no statement and Crossref's record has no licence field,
which this pass re-read in the saved page `ca031e7e6261fb1f.txt`; quotation only.)

Two things make the sign robust beyond the count of experiments. First, the knockout result runs against the
other thing the complex does: losing an RGS protein's GTPase-accelerating activity leaves Gi/o active for longer,
which by itself would lower cAMP, yet cAMP rose. Second, the GAP-deficient mutant inhibits as the wild type does, so
the inhibition is a direct effect on the enzyme and not a consequence of the G protein cycle.

**Why (v) and not only (iii).** The contact with AC5 is RGS9-2's, not G beta 5's: AC5 "could pull-down only the long
splice isoform, RGS9-2 or its ~200 amino acid C-terminal domain but not the short isoform RGS9-1 or the core Gβ5-GGL
module". An edge from GNB5 alone lets a part stand for the complex. The source graph's own convention for a complex is
one edge from each gene (the record's 2.3: "The source graph turns a dimer row into one edge from each gene (as it
does for GNB1_GNG2 into ADCY5 and ADCY6)"). Carrying RGS9-2/Gβ5 by both of its parts is that same convention, so (v)
is the version closest to the physiology and the one that treats this complex as the graph treats the other. The
RGS9 edge has native support of its own in the paper: "when RGS9-2 was immunoprecipitated from wild-type striatum, it
co-eluted with a considerable amount of adenylyl cyclase activity (Fig. 3A), whereas control experiments performed
with RGS9 knockout striatal tissues showed virtually no AC activity in the eluates".

**What speaks for stopping at (iii), stated so the owner can weigh it.**
- One laboratory. This pass searched PubMed again for a second ("(RGS9 OR RGS9-2 OR Gbeta5 OR GNB5 OR R7 RGS OR R7BP)
  AND (adenylyl cyclase 5 OR AC5 ... OR ADCY5)", 5 records): besides Xie et al. 2012 and El Atiallah et al. 2024,
  three papers that test nothing on the complex and AC5. Posner et al. 1999 did not test RGS9. Dessauer et al. 2017
  shares an author with Xie et al. 2012. So both edges would say "rests on one source", and the sources tried are
  these.
- The basal effect in the knockout belongs to G beta 5, not to RGS9 alone: "the surge in basal cAMP concentration seen
  in Gβ5 knockout is not present in striatums of mice lacking only RGS9-2". RGS9's own knockout shows the effect under
  load ("Striatums of RGS9 knockout mice of mice undergoing acute withdrawal from chronic morphine administration had
  higher cAMP concentrations"). So GNB5 is the better single carrier, which is why (iii) is sound as far as it goes.
- The authors' caveat: "we cannot rule out the impact of possible adaptations on cAMP homeostasis in a mouse model that
  lacks all R7 RGS proteins".
- The RGS9 gene also encodes the retinal form RGS9-1, which does not bind AC5; the edge is true of RGS9-2. The
  graph's expression layer, not this edge, has to keep it to the striatum.

**The source row.** SIGNOR-264998's sentence, read today in the saved copy of SIGNOR's record (`9ca6a0909966a5aa.txt`):
"The D2-class dopamine receptors (D2, D3, and D4) couple to the Gi/o family of G proteins and thus induce inhibition of
AC". It names neither G beta 5 nor AC5. (SIGNOR: "SIGNOR 4.0 is licensed under Creative Commons Attribution 4.0
International", the record's section 4, from `signor.uniroma2.it/documentation/`, saved `c36883dd9ee6f933.html`.)

### 4. Confidence, and what would change the answer

**High** on the sign and on rejecting (i), (ii) and (iv). **Moderate** on (v) over (iii): it is a choice about how a
complex is carried, on one laboratory's paper. A second laboratory's test of RGS9-2 on AC5, in either direction, would
settle it. A source showing a Gβ5-Gγ dimer in neurons acting on AC5 would reopen (ii); none was found, and Witherow et
al. 2000 says the opposite of native brain.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. Under the recommended answer to No. 2 it does not hold the rebuild; if confirmed before the 9.97 branch
lands it rides with it. Nos. 1, 3 and 4 do not touch it.

### 6. What the owner must decide beyond confirming

Whether a curated edge may be added on one laboratory's paper, that is (v) or (iii). And one wording point: the status
text for "taken out of the G beta gamma class" is engineering on the 9.97 branch; the owner need only confirm the
class change.

---

## No. 59. Cyclase record: question 2 (GNB1 and GNG2 into ADCY3)

### 1. The question

> 2. **GNB1 and GNG2 into ADCY3, `inhibits`** (2.3). The rows rest on one paper (Diel et al. 2006: cell-free, Sf9 membranes, purified Gβ1γ2, enzyme stimulated with calmodulin and forskolin), and **a second source states the opposite**: Gao and Gilman 1991 say the cloned cyclases differ in being "inhibited (type I), unaffected (type III), or stimulated (in the presence of Gsα) (types II and IV)" by βγ, and Tang and Gilman 1991's abstract has "some forms were not affected by beta gamma". Diel et al. say their result is the first to show type III "was not neutral". The conditions of the 1991 test are not read (Tang and Gilman's full text is closed by four routes), so it is not known here whether the two were measured under the same stimulus. The options the sources support: (a) accept the rows on Diel et al. 2006, with the disagreement recorded on them; (b) hold the rows until Tang and Gilman 1991 is read (the owner's copy of Science 254:1500-3 would do it), then decide; (c) hold the rows until a second source at the level of the subunit agrees with Diel et al. (none was found); (d) no edge. This pass's suggestion on order only: (b) is one read. Question 6 bears on these rows too, and question 9 bears on how their one source was read.

### 2. Recommended answer

**Option (b): hold the two rows out of v5 until the 1991 test of type III is read, then decide.** With one addition
that needs no new copy: read Sunahara, Dessauer and Gilman 1996, Table 2 (p. 468), for what it says of type III and
G beta gamma first. The owner supplied that PDF on 1 November 2026 (`docs/label_source_review.md` section 40); it is
not on this disk. If neither paper gives the conditions, the rows fall to option (c).

### 3. Reasoning and evidence

**What decides this is the stimulus, and the stimulus is the physiology.** The two statements may both be true:

- Diel et al. 2006 inhibited an enzyme driven by calmodulin and forskolin, with no Gαs in the assay: "Gβγ was
  inhibitory when prestimulation was performed by calmodulin (Fig. 5B) as well as by forskolin (not shown)", Fig. 5B
  "in the presence of 100 μM forskolin, 2 μM calmodulin, and 30 μM Ca2+" (the record's saved excerpts,
  `diel2006_jbc_fulltext_excerpts_2026-12-08.md`; Crossref's licence field for the DOI is
  `http://creativecommons.org/licenses/by/4.0/`, content version "vor", re-read today in the saved page
  `18437f41c4a54d5d.txt`; verified on Crossref's record only).
- Tang and Gilman 1991's abstract opens its result "In the presence of Gs alpha" (PMID 1962211, as the record quotes
  it; licence not verified, abstract sentence only).

In a cell the activator of AC3 is Gαolf or Gαs. If type III is unaffected by G beta gamma when Gαs drives it, and
inhibited only when calmodulin with forskolin drives it, then an unconditional `inhibits` edge at full weight (the
form row 9.97's design gives the inhibitory class: "plain negative edges at full weight") would overstate what happens
in the state the graph models. Row 9.97 already records one such case for another subunit, where a result held under
calmodulin or forskolin "but not Gsα" and was set aside for that reason: "Since Gsα is the physiological activator,
the sign reversal does not arise in the regime the graph models". So the unread paper bears on the relation the edge
should have, not only on how sure one is of it. That is why (a), accepting now, is not recommended.

**New in this pass: a native-tissue result with the same pattern, which does not resolve the isoform.** Olianas,
Ingianni and Onali 1998 (PMID 9603229; abstract only; rat olfactory bulb membranes, transducin βγ added): the added
βγ "potentiated the enzyme stimulations elicited by vasoactive intestinal peptide and corticotropin-releasing
hormone", and "In addition, betagamma(t) inhibited the Ca2+/calmodulin- and forskolin-stimulated enzyme activities".
(Licence: Wiley's terms on Crossref's record, saved `b4cba91380136393.txt`; not open; abstract sentences only.) So in
native brain membranes G beta gamma inhibits the calmodulin- and forskolin-stimulated activity and potentiates the
Gs-stimulated activity, which is Diel's condition and the 1991 abstract's condition side by side. It is not a second
source for the ADCY3 rows: the bulb also holds type I, which calmodulin stimulates and G beta gamma inhibits, and the
abstract assigns nothing to type III ("likely acting on distinct isoforms").

**New in this pass: the dimer beside AC3 in its main native site is not the one Diel tested.** Li et al. 2013 (PMID
23637188; abstract only; mouse olfactory neurons, conditional knockout): "Gαolf exclusively forms a functional
heterotrimeric G-protein with Gβ1 and Gγ13 in OSNs", with "the presence of the effector enzyme adenylyl cyclase III
remained largely unaltered". (Licence: Crossref's licence field `https://creativecommons.org/licenses/by-nc-sa/4.0/`,
"vor", saved `0e121da3f7f1887e.txt`; Crossref's record only.) Diel et al. tested Gβ1γ2. So if the rows are accepted
later, GNB1 is named both by the test and by the native tissue, and GNG2 is named by the test only; GNG13 is the gamma
the olfactory neuron holds. Recorded for the owner; no row is proposed from it, since no source tests Gβ1γ13 on AC3.

**What the later literature does.** It carries Diel's result and adds no test: Dessauer et al. 2017, Table 3, "Gβγ |
Inhibition | AC1, AC3, AC8 | Taussig et al. (1993b); Diel et al. (2006)" (the 8 November record, line 199);
Khanppnavar et al. 2024, "some isoforms (AC1, AC3, AC8) being inhibited by Gβγ (Diel et al, 2006; Steiner et al,
2006; Tang and Gilman, 1991; Tang et al, 1991)" (saved copy, CC BY 4.0); and, from another laboratory, Boran, Chen and
Iyengar 2011 (PMID 21596131, abstract): "a conditional activator (AC2, AC4 and AC7) and an inhibitor (AC1, AC3 and
AC8)". A former member of the laboratory behind the 1991 statement lists the inhibition in 2017, which suggests the
1991 "unaffected" was not defended; it does not say under which stimulus either result holds. A PubMed search for a
second test at the level of the subunit returned six records and no such test.

**Why not (d).** A cell-free test with named purified protein is evidence, and row 9.97's ruled design already names
"its inhibition of AC1, AC3 and AC8" as a class. Refusing the edge outright would discard that on an unread paper.

### 4. Confidence, and what would change the answer

**Moderate.** If Tang and Gilman 1991 or Sunahara et al. 1996 shows type III was tested under Gαs only: the rows are
supported for the calmodulin-driven enzyme and unsupported for the Gs-driven one, and the owner would choose between
no edge and an edge marked conditional. If it shows type III was tested under calmodulin or forskolin and was
unaffected: the two conflict under one stimulus, and (c) follows. If the owner confirms for No. 63 that a cell-free
test on membranes does not count as sourced, the rows fall whatever the 1991 paper says. If the owner answers No. 65
with (b) or (c), the subunit named for these rows (bovine Gβ1γ2, from Diel's full text) is withdrawn to what the
abstract and Crossref record hold until another route opens, which is one more reason to hold.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. Under the recommended answer to No. 2 these rows do not hold the rebuild, and under (b) they are not in v5.
Conditional on No. 63 and No. 65 as said above.

### 6. What the owner must decide beyond confirming

Two copies only the owner can supply or place: Science 254(5037):1500-3 (Tang and Gilman 1991), and the pinned PDF of
Sunahara et al. 1996 on a disk a session can read. The owner may also prefer to decide now without them; then the
choice is between (a) with a status that says "one cell-free source; an earlier statement of no effect stands against
it; inhibition shown on a calmodulin- and forskolin-stimulated enzyme, not on a Gs-stimulated one" and (d).

---

## No. 60. Cyclase record: question 3 (GNB1 and GNG2 into ADCY8)

### 1. The question

> 3. **GNB1 and GNG2 into ADCY8, `inhibits`** (2.3): accept (purified protein, plus a transfected study naming the same dimer)?

### 2. Recommended answer

**Accept**, with the status carrying three things: the system (purified enzyme, no native-tissue test found), the
potency (IC50 0.4 μM), and that the second source is transfected.

### 3. Reasoning and evidence

- **The primary test, re-read today in the saved full text.** Khanppnavar et al. 2024 (PMID 38351373, PMC10933263,
  doi 10.1038/s44319-024-00076-y; purified full-length bovine AC8): "AC8 was inhibited by Gβ1γ2 subunits, consistent
  with previous observations (Tang and Gilman, 1991)" and "In contrast to CaM and Gαs, Gβγ inhibits AC8 with lower
  micromolar affinity with an IC50 of 0.4 μM (Fig. 1E,F)". The dimer was made for the study ("Gβγ was expressed from
  insect cells (Hi5 cells)"). Licence, read in the article: "This article is licensed under a Creative Commons
  Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any
  medium or format". (Saved copy `bca6bbbe0179503e.txt` of 28 November 2026.)
- **A second laboratory, at a weaker tier, naming the same dimer.** Steiner et al. 2006 (PMID 15925485; abstract;
  transfected COS cells), as the record quotes it: "Gbeta1gamma2 or Gbeta2gamma2 being more efficient than
  Gbeta3gamma2 and Gbeta4gamma2". Licence not verified; abstract sentence only.
- **The reviews.** Sunahara et al. 1996 has G beta gamma inhibit type I "and 'perhaps VIII' (p. 475)" (as
  `docs/label_source_review.md` section 44 gives it); Dessauer et al. 2017 lists AC8 in Table 3's inhibition row; row
  9.97's ruled design names the class.
- **By the physiology.** AC8 is a calmodulin-stimulated cyclase, as type I is, and type I's inhibition by G beta gamma
  is the best established of the class (Taussig, Quarmby and Gilman 1993, PMID 8416978, abstract: "Purified beta gamma
  inhibits Gs alpha-stimulated type I adenylylcyclase directly"; licence not verified, abstract only). The AC8 result
  is the same regulation on the sibling enzyme, shown directly on purified protein. The concentration needed is high
  beside Gαs (EC50 25.5 nM in the same paper), which fits the review's account that such concentrations come from Gi
  or Go: "substantially higher concentrations can be obtained by activation of Gi or Go" (Sunahara et al. 1996, p. 469,
  as section 44 quotes it).

What is weaker than it looks:

- **No native-tissue test.** This pass searched PubMed again ("(adenylyl cyclase 8 OR AC8 OR ...) AND (Gbetagamma OR
  beta gamma ...)", 4 records: Khanppnavar 2024, Steiner 2006, Boran 2011, Nielsen 1996) and found none.
- **Khanppnavar's citation of Tang and Gilman 1991 for AC8 is not counted as support here.** What that paper tested is
  unread, and the record does not show it tested type VIII.
- The stimulus present in Khanppnavar's Gβγ assay (its Fig. 1E, F) is in the figure, not in the text this pass
  searched; the record flagged the same. It bears on the status wording, not on the sign.

### 4. Confidence, and what would change the answer

**Moderate to high.** It would change if the owner rules for No. 63 that a purified-enzyme assay is a "reconstituted
case" that cannot stand with a transfected study beside it: then AC8 has no source of the kind required and the rows
wait for a native test. A native-tissue test showing no effect would make the edge "contradicted", not removed, under
the ruling of 2 November 2026.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. Does not hold the rebuild under the recommended answer to No. 2; rides with the 9.97 branch if confirmed in
time. Conditional on No. 63.

### 6. What the owner must decide beyond confirming

Nothing beyond accept or refuse, and No. 63.

---

## No. 61. Cyclase record: question 4 (ADCY4)

### 1. The question

> 4. **ADCY4** (2.4): the conditional stimulation is sourced cell-free (three groups; two papers read in full) but no gene is named in any of them. Options (a) to (d).

### 2. Recommended answer

**Option (c): GNB1 and GNG2 into ADCY4 as the conditional stimulation, with a status that says the effect is sourced
and the genes are chosen by analogy.** This departs from the session's default ("genes only where a source names
them"), which the owner has not ruled on, so it is the owner's to accept; **if the owner keeps that default, the
answer is (a)**, and the cost of (a) is stated below.

### 3. Reasoning and evidence

**The effect is real, and this pass found it in native brain neurons, which the record did not have.**

- Cell-free, three groups (the record's 2.4): "in the presence of activating concentrations of Gsα, enzymatic activity
  is increased roughly 5-fold by nanomolar concentrations of βγ" (Gao and Gilman 1991, full text as the record read
  it; no licence found, quotation only); 0.4 with Gsα, 0.03 with βγ alone, 1.3 with both (Zimmermann and Taussig 1996;
  Crossref CC BY 4.0, "vor", Crossref's record only); "G beta gamma only enhanced stimulation in the presence of in
  vitro translated GS alpha" (Warner et al. 1995, abstract; licence not verified).
- **Native, with a knockdown.** Olianas, Dedoni and Onali 2013 (PMID 22456324, Neurosignals 21:61-74; abstract only;
  mouse prefrontal cortex and primary cultures of frontal cortex neurons): M1 receptors potentiated D1-like
  receptor-induced cyclic AMP formation "through a mechanism involving activation of Gq/11 and the release of G protein
  βγ subunits", and "Suppression of AC4 expression with small interfering RNA transfection reduced D1 stimulation of
  cyclic AMP formation and CREB phosphorylation and abolished the M1 potentiation, whereas knockdown of AC2 had no
  significant effects". (Licence, where the sources disagree: Crossref's licence field is
  `https://creativecommons.org/licenses/by-nc/3.0/`, content version "vor", saved `9e86b66187335096.txt`; PubMed's
  copyright tool gives "Copyright © 2012 S. Karger AG, Basel." and not open access; Europe PMC flags it not open
  access. Not settled; abstract sentences only, which no reading forbids.) How the release of βγ was shown is in the
  full text, which the publisher's site refused today (HTTP 403, respected), and the abstract names no subunit. A
  different laboratory from the three cell-free groups.
- Also native, weaker: guinea-pig ventricular myocytes, where a βγ-binding peptide "selectively antagonized the
  stimulatory effect" and the authors "suggest that the stimulatory effect is due to a direct activation of AC4"
  (Belevych, Sims and Harvey 2001, PMID 11691864, abstract; the isoform is their inference from a Western blot).

So AC4 is conditionally stimulated by G beta gamma in a dish and, by one knockdown study, in cortical neurons. Leaving
ADCY4 with no such edge, option (a), keeps out of the graph a regulation that is better sourced than several the graph
carries, for want of a gene name. Row 9.97's ruled design names "AC2, AC4, AC5 and AC6" as the conditional-stimulation
class; under (a) AC4 would be the one member of that class with no edge. That is a false difference between sibling
nodes.

**Which genes, by the physiology.** The G beta gamma that was tested is "the bovine brain βγ subunit complex", a
mixture. No source says which member of it acts on AC4. What the sources say about whether the member matters, for
the sibling enzyme AC2:

- Iñiguez-Lluhi et al. 1992 (PMID 1429682; abstract only; purified recombinant dimers): "When assayed for their ability
  to inhibit calmodulin-stimulated type-I adenylylcyclase activity or to potentiate Gs alpha-stimulated type-II
  adenylylcyclase, recombinant beta 1 gamma 1 and transducin beta gamma are approximately 10 and 20 times less potent,
  respectively, than the other complexes examined", the others being β1γ2, β1γ3, β2γ2 and β2γ3. (Crossref's licence
  field: `http://creativecommons.org/licenses/by/4.0/`, "vor"; Crossref's record only; saved `7ea9cc6fb763c930.txt`.)
- Ueda et al. 1994 (PMID 8308009; abstract only): "The properties of the complexes containing gamma 5 or gamma 7 were
  similar to each other and to those of beta 1 gamma 2." (Crossref, same licence field; saved `3d449fee91bbe275.txt`.)
- Both are the Gilman laboratory, so they are one laboratory's statement in two papers, and they are about types I and
  II, not IV. Against them, in transfected cells, Gβ5γ2 behaved oppositely to Gβ1γ2 on AC2 (Bayewitch et al. 1998,
  J Biol Chem, as the record quotes it).

So among the conventional brain dimers the member does not matter much on AC2, AC4's closest relative ("almost
identical regulatory patterns with respect to their responses to G protein subunits", Zimmermann and Taussig 1996, as
the record quotes it), and Gβ5 is the exception. That reading supports a representative conventional dimer and argues
against each of the other options:

- **Against (d), every brain G beta and G gamma gene.** It is the literal reading of "bovine brain βγ", but it would
  include GNB5, which in native brain is found with RGS proteins and not in G beta gamma dimers (No. 58), and it would
  give ADCY4 many more incoming G beta gamma edges than ADCY2 (one), ADCY5 or ADCY6 (two each). That difference would
  come from how the gene was chosen, not from the enzymes. It is the error the standing uniform-method rule names:
  mixed methods "put a false difference between two nodes, which is itself a physiological error".
- **Against (b), GNB2 by analogy with the AC2 edge.** The AC2 edge has GNB2 alone because that is the one row the
  source database holds, not because a source shows AC2 prefers Gβ2; the two abstracts above say β1 and β2 dimers act
  alike on type II.
- **For (c), GNB1 and GNG2.** It is the dimer of every purified test read for the other isoforms (AC3, AC5, AC6, AC8)
  and of the 7 December rulings for AC5 and AC6, so it is the uniform choice across the cyclases. The uniform-method
  rule applies in its own terms: the choice of dimer is plausibly a common factor across the isoforms compared, since
  the conventional dimers act alike where they were compared.

**This is an analogy, and the status must say so.** No test of AC4 with a named recombinant dimer exists in anything
found: this pass's PubMed search for one ("adenylyl cyclase type IV AND (Gbetagamma OR beta gamma) AND (recombinant OR
purified)") returned no record, and the 14 records of a wider title-and-abstract search hold none. The numerical
side of the choice (fewer edges than (d)) is not the reason given here; the reason is that (d) asserts a subunit
breadth and a difference between nodes that no source supports.

### 4. Confidence, and what would change the answer

**High** that the effect is sourced. **Low to moderate** on the genes: (c) is the most defensible analogy, not a
measurement. A test of AC4 with a named dimer would replace the analogy. The full text of Olianas et al. 2013 could
strengthen or weaken the native result (how βγ release was shown); the owner can open it at
https://doi.org/10.1159/000335208. If the owner rules for No. 63 that cell-free tests
on membranes do not count, the effect still has the native knockdown study, held by its abstract; the owner would then
say whether one abstract carries an edge.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. Does not hold the rebuild under the recommended answer to No. 2. Conditional on No. 63 in part, as said.

### 6. What the owner must decide beyond confirming

**Whether a gene may be chosen by analogy at all.** "Genes only where a source names them" is the session's default
and not an owner ruling (the record's section 0; row 9.97: "by the session's default, which the owner has not ruled
on separately"). (c) is an exception to it for one enzyme; (a) keeps it. A related observation the owner may want to
rule on separately, and which is not this question: by the same reasoning the AC2 edge's single gene, GNB2, is the
odd one among the conditional-stimulation edges.

---

## No. 62. Cyclase record: question 5 (ADCY7)

### 1. The question

> 5. **ADCY7** (2.4): in native macrophages the knockout shows that AC7 carries the enhancement of a Gs response by a Gi-coupled receptor; it does not show Gβγ doing it. Gβγ acting on AC7 is stated in transfected cells and in one abstract (Jiang et al. 2013, unread in full). Options (a) to (c), where (c) now waits on that one paper.

### 2. Recommended answer

**Option (c): wait for the full text of Jiang et al. 2013; until it is read there is no edge**, which for v5 is the
same as (a).

### 3. Reasoning and evidence

- **By the owner's standard the G beta gamma evidence for AC7 is transfected cells plus one abstract.** Row 9.97: "an
  edge resting on transfected cells alone does not count as sourced for them (the owner, asked what counts as sourced:
  "i lean toward transfected-only not counting as sourced here")". The one statement outside transfected cells is the
  abstract of Jiang et al. 2013 (PMID 23229509): "Although both enzymes could fully restore regulation of cAMP by
  Gβγ, activation of the G(13) pathway preferentially synergized with AC7" (re-read today through the PubMed
  connector; "Copyright © 2013 by The American Society for Pharmacology and Experimental Therapeutics", no licence;
  abstract sentence only). How "by Gβγ" was established is in the full text.
- **The same laboratory's own experiment argues for caution.** In its one G beta gamma experiment on AC7 (transfected
  cells) the scavenger did nothing to AC7: "In the case of AC7, modulation by S1P is mediated by the α subunit of G13
  rather than its βγ subunits" (Jiang et al. 2008, as the record quotes the full text). So in macrophages a receptor's
  enhancement of AC7 can run through an alpha subunit, and the knockout result of 2008 cannot be read as G beta gamma.
- **No purified or membrane test exists in anything found.** This pass searched PubMed again (title and abstract, AC7
  with G beta gamma, 12 records). Besides the papers the record has, it found only indirect results: frog oocyte
  membranes in which purified brain Gβγ activated a cyclase whose isoform is inferred (Sheng et al. 2005; Guzmán et
  al. 2005, abstracts), and a statement of the class on citation (Boran et al. 2011).
- **Option (b) would build on the weakest part.** It needs genes "chosen as for AC4", so it would stack an analogy for
  the genes on an abstract for the effect.
- **It matters for brain, not only for immune cells.** Mons et al. 1998 (PMID 9555042; abstract; rat brain, antibody):
  "Labeling of Type VII adenylyl cyclase was observed in several areas, including cerebellum, caudate-putamen, nucleus
  accumbens, hippocampus and cerebral cortex". (Licence not verified; abstract sentence only.) So the edge is worth
  getting right and worth the one read.

Routes tried today for the 2013 paper: the PubMed connector's full-text tool ("PMC sent no full text for PMC3583495");
Europe PMC's full-text service (HTTP 500 at 16:52 UTC, timeouts at 16:56 and 17:09 UTC; with the record's five
earlier failures that is eight). Not a refusal; the request is to be repeated.

### 4. Confidence, and what would change the answer

**High** that no edge should be built now. If the 2013 full text shows G beta gamma acting on AC7 in macrophages by a
scavenger or an added subunit, AC7 becomes sourced in native cells and inherits No. 61's gene question; if it shows
only a Gi-coupled ligand taken as a proxy, the answer stays (a).

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. It cannot hold the rebuild under either answer to No. 2 in practice, since it waits on a read.

### 6. What the owner must decide beyond confirming

A page the owner can open if the service keeps failing: the article in PubMed Central, PMC3583495 (doi
10.1124/mol.112.082446). Otherwise nothing.

---

## No. 63. Cyclase record: question 6 (does "sourced" include a cell-free reconstitution on membranes?)

### 1. The question

> 6. **Does "sourced" include a cell-free reconstitution on membranes** (Sf9 membranes with purified protein added)? This pass read answer 6 as excluding transfected intact cells only, so it counted Diel et al. 2006 and Zimmermann and Taussig 1996 as sourced. The ruling of 2 November 2026 called "transfected and reconstituted cases" too weak "to stand alone". It was given on a question about removing an edge ("On whether insensitivity shown only in a reconstituted or transfected system may remove an edge", `docs/label_source_review.md`), and the decision log has since applied it to evidence *for* a coupling as well: row 9.99 cites it against a Gq/11 coupling (MAS1) supported only in transfected cells, and row 9.109 says heterologous observations are what the ruling "does not admit alone". If the owner means that bar here, the AC3 rows fall (one reconstituted source) and AC4 falls with them. AC8 rests on an assay of purified enzyme with purified Gβ1γ2 plus a transfected study; whether a purified-enzyme assay is a "reconstituted case" in the ruling's sense is also the owner's to say, and no native-tissue test of Gβγ on AC8 was found.

### 2. Recommended answer

**The first option, with the tier written on each row.** For an edge that says a G beta gamma dimer acts directly on a
cyclase, a positive result in a cell-free test with purified, named protein counts as sourced, whether the enzyme is
on Sf9 membranes or purified; transfected intact cells alone do not. **For AC8: a purified-enzyme assay counts as
sourced**; it is the strongest form of cell-free test, not the weak case the ruling of 2 November names. The ruling of
2 November 2026 keeps what it was given on: a negative from a reconstituted or transfected system removes no edge.
Each row then carries its tier (purified enzyme; cell-free on membranes; native; knockout or knockdown) and whether a
second source agrees or disagrees, so that AC3's single disputed test is not read as equal to AC8's.

This is a reading of the owner's words that only the owner can confirm. The words on `origin/main` are "i lean toward
transfected-only not counting as sourced here" and "transfected and reconstituted cases are too weak of evidence to
stand alone"; the recommendation does not replace either.

### 3. Reasoning and evidence

**What kind of claim the edge makes decides what kind of test suits it.**

- A G beta gamma into cyclase edge says two proteins interact and one changes the other's activity. A cell-free test
  with purified components is the test of exactly that. Row 9.97 records the field's own standard in those terms:
  "Dessauer et al. 2017 treat purified, cell-free components as the test that an effect is direct (Table 3's legend,
  p. 112) and intact transfected cells as weaker ... and name knockout as "the most reliable tool" (p. 113)".
- A receptor to G protein coupling, which is what rows 9.99 and 9.109 apply the 2 November ruling to, is a different
  kind of claim. Which G protein a receptor couples to depends on the cell: overexpression produces couplings that
  native tissue does not show, so a heterologous positive is weak there. That reason does not carry over to a direct
  action on the enzyme.
- A negative from a reconstituted system is weak for a reason this record itself displays: a missing condition. The
  1991 statement that type III is "unaffected" and the 2006 finding that it is inhibited under calmodulin and forskolin
  are the pattern the 2 November ruling guards against. That is the ruling's home ground, and the recommendation
  leaves it there.

**Whether the effect happens in a given cell is a second question, and the graph answers it elsewhere.** A cell-free
positive shows the two proteins can act on each other; it does not show they meet. Where they are expressed together
is the expression layer's part, not the edge's.

**How this row has been ruled before, recorded as a relation and not as precedent.** On 7 December 2026 GNB1 and GNG2
into ADCY6 changed to the conditional stimulation ("D24 as recommended") on a cell-free test, Sf9 membranes with
purified Gβ1γ2 (Gao et al. 2007), against a transfected report of the opposite sign. CLAUDE.md says a ruling on one
decision "is not precedent for the other"; it is named so the two can be read together.

**What each reading does to the rows** (Nos. 59 to 61):

| Reading | ADCY3 | ADCY4 | ADCY8 |
|---|---|---|---|
| Transfected intact cells alone are excluded (recommended) | sourced on one disputed paper; held on its own grounds (No. 59) | effect sourced cell-free and, by one abstract, in native neurons | sourced |
| The 2 November bar applies to positives; purified-enzyme assays are not "reconstituted cases" | falls | falls on the cell-free tests; one native abstract remains (Olianas et al. 2013) | sourced |
| The 2 November bar applies to positives, purified-enzyme assays included | falls | as the row above | falls: no native test found |

### 4. Confidence, and what would change the answer

**Moderate.** The physiological argument is strong; what the owner meant by "here" and by "reconstituted" is the
owner's. Under the strictest reading the three edges into AC5 and AC6 ruled on 7 December would rest in part on the
same kind of evidence, which the owner may want to look at together with this.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. It does not hold the rebuild itself; it decides whether Nos. 60 and 61 can ride with it.

### 6. What the owner must decide beyond confirming

The reading itself: this is the owner's own words being read, so under "Pushing" in CLAUDE.md nothing is recorded on
this reading until the owner confirms it.

---

## No. 64. Cyclase record: question 7 (GNB5 into ADCY1)

### 1. The question

> 7. **GNB5 into ADCY1** (end of 1.6): same source sentence as GNB5 into ADCY5; to be decided on its own case, and it has no native-tissue test.

### 2. Recommended answer

The record lists no options. **Recommended: keep the edge and its sign as the source has it (`inhibits`), take it out
of the G beta gamma class, and give it the status "contradicted" with a low prior in the evidence family of 9.97, the
note saying what the three sources are.** Not re-sourced to Xie et al. 2012, not changed to the conditional
stimulation, and not removed.

### 3. Reasoning and evidence

Decided on its own case, as CLAUDE.md asks; the AC5 answer does not transfer, for a reason of physiology:

- **The AC5 mechanism is specific to AC5 and RGS9-2.** The contact is RGS9-2's C-terminal domain on AC5's catalytic
  domains (No. 58). Nothing read shows it for type I, and RGS9-2 is "enriched in the striatum" (Xie et al. 2012), where
  AC5 "accounts for approximately 80% of adenylyl cyclase activity".
- **The native G beta 5 complexes other than RGS9-2 were tested on type I as purified protein, and did nothing.**
  Posner et al. 1999 (PMID 10521509; abstract only, as the record quotes it): "Neither RGS6/beta5 nor RGS7/beta5
  altered the activity of adenylyl cyclases types I, II, or V". (Licence not verified; abstract sentence only.) The
  same is seen for RGS7 on the striatal enzyme: "RGS7/Gβ5 showed no significant regulation" (Xie et al. 2012).
- **The one positive is a dimer made by cotransfection.** Bayewitch et al. 1998 (J Biol Chem, PMID 9442071; abstract,
  as the record quotes it): "AC I activity was inhibited by both G beta 1/gamma 2 and G beta 5/gamma 2 combinations".
  By the owner's standard on row 9.97 transfected cells alone do not make an edge sourced, and no source read reports
  a native Gβ5-Gγ dimer in neurons (the record's 1.4).
- **The source row does not state it.** SIGNOR-264996 carries the same sentence as SIGNOR-264998, word for word (read
  today in the saved copy `9ca6a0909966a5aa.txt`): it names neither G beta 5 nor type I.
- **No native test.** This pass searched PubMed ("(Gbeta5 OR G beta 5 OR GNB5 OR Gβ5 OR RGS7 OR RGS6) AND (adenylyl
  cyclase 1 OR AC1 ... OR cAMP) AND (knockout OR hippocampus OR neurons)", 12 records). None tests G beta 5 on type I.
  The nearest: in an insulin-secreting cell line without Gnb5, "cAMP, diacylglycerol, or Ca2+ levels were not
  significantly affected" (Wang et al. 2017, PMID 28687610, abstract), which assigns nothing to an isoform; and mice
  without RGS6 show less cyclic AMP signalling, which the authors put to stronger Gαi action (Stewart et al. 2014,
  PMID 24421401, abstract), an effect through the alpha subunit and of the opposite sign.

So the best evidence read says G beta 5 has no direct action on type I: a stated negative for the native complexes,
against a positive that exists only for an artificial dimer. That is what "contradicted" means in 9.97's family. The
edge is not removed, because the negative is a cell-free result held by an abstract, and the ruling of 2 November 2026
is that "transfected and reconstituted cases are too weak of evidence to stand alone". The sign is left as the source
has it because nothing read supports the other sign.

### 4. Confidence, and what would change the answer

**Moderate.** A native test of G beta 5 or RGS7 on type I in either direction would settle it. The full text of
Posner et al. 1999 would give the assay system behind the negative; it is a J Biol Chem paper with no PubMed Central
record, so the route to it depends on No. 65 or on the owner's copy.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot. A status change only, so it cannot make v5 wrong whichever way No. 2 is answered.

### 6. What the owner must decide beyond confirming

Whether "contradicted, kept" is the wanted treatment here, or removal as an explicit exception to the 2 November
ruling. The owner chose the first for six G alpha edges on 8 November 2026 ("Contradicted"); that was a ruling on
those edges and is named as related, not as deciding this one.

---

## No. 65. Cyclase record: question 9 (the Consensus connector's full-text tool)

### 1. The question

> 9. **Is the Consensus connector's full-text tool a permitted route to a paper whose publisher's site refused the reader?** (Section 5.) CLAUDE.md permits the PubMed connector's full-text tool by the owner's ruling of 24 November 2026 and has no line for Consensus's; `www.jbc.org` refused the reader by robots, and five J Biol Chem papers, among them the one source of the ADCY3 rows, were read through Consensus. The options: (a) permitted, as the PubMed connector's tool is, the reader's other limits holding; (b) permitted only where the copy served is an open-access copy from another host than the one that refused (the tool says it blocks anything else; which host each copy came from is stated for Jiang et al. 2007 only); (c) not permitted where the publisher's site refused, in which case the passages read that way are withdrawn to what the abstracts and Crossref records hold until another route opens. The pass used the route in every round and says so here; it does not rule on it.

### 2. Recommended answer

**Option (b)**, with one condition added on fidelity: a quotation taken from a Consensus text says so, and is checked
against a second rendering (the abstract, a PubMed Central copy, the owner's PDF) where one exists.

**This is a rule about the owner's standing rulings on refusals; the owner sets it.** This pass did not use the tool.

### 3. Reasoning and evidence

No physiology decides this; the project's own rules do.

- **(b) is what the rules already allow, so it needs no new exception.** CLAUDE.md: a refused page "is not read through
  a cache, a mirror or a solved challenge. Record the refusal and use the provider's other publications." An
  open-access copy of the article on another host (an author manuscript in PubMed Central, a repository copy) is
  another publication of the work, not a cache of the refused page. Jiang et al. 2007's copy carries "Refer to Web
  version on PubMed Central for supplementary material", the mark of such a copy.
- **(a) would be a new exception, and the project's practice for this publisher has been the other way.** For a J Biol
  Chem paper with no PubMed Central record the owner supplied the PDF: row 9.97, of Taussig et al. 1994, "supplied
  because jbc.org refuses automated readers and the paper has no PMC record". Where no other host holds the article,
  the text Consensus serves can only be the publisher's content reaching the reader by another door, which is what
  the refusal rule is written against. The owner granted such an exception once, for the PubMed connector after
  NCBI's own service refused the reader ("Item 15: yes to all"), and may grant it here; it is theirs to grant.
- **Fidelity is a separate reason for care.** The Consensus texts are not the version of record: the record reports
  substituted glyphs for Greek letters, a scan in which βγ and Gsα are garbled, and texts that stop before the end of
  the reference list. Another record of this queue met "a quotation found only in the Consensus text, and absent from
  the accepted manuscript" (sheet No. 186, in section 6.24, which lists this question with five others on routes after
  a refusal). Hence the added condition, which applies under (a) as well.
- **(c) is stricter than the rule requires.** It would also bar copies that are plainly another host's (Jiang et al.
  2007), which the rule's "provider's other publications" admits.

**What (b) does to the cyclase record**, paper by paper, from what the record states:

| Paper read through Consensus | Another host's open copy known? | Under (b) |
|---|---|---|
| Jiang et al. 2007 | Yes: the copy carries the PubMed Central line | stands |
| Jiang et al. 2008 | A PubMed Central record exists (PMC2516994); the origin of the copy served is not stated | stands once the origin is confirmed, or once PubMed Central's copy is read by a permitted route |
| Gao and Gilman 1991 (Proc Natl Acad Sci USA) | A PubMed Central record exists (PMC52891); the record lists no refusal by this publisher | as the row above; and the question as worded (a publisher whose site refused) does not reach it |
| Diel et al. 2006; Gao et al. 2007; Zimmermann and Taussig 1996 | None known: no PubMed Central record | withdrawn to the abstracts and Crossref records until another route opens (the owner's PDF, as for Taussig et al. 1994) |

**What that does to the answers above.** Little, which is why the stricter option is affordable:

- No. 58: nothing. Xie et al. 2012 was read through the PubMed connector.
- No. 59: the subunit named for the ADCY3 rows comes from Diel's full text, so it would be withdrawn; the rows are
  held anyway.
- No. 60: nothing. Khanppnavar et al. 2024 is CC BY 4.0 and was read from Europe PMC on 28 November 2026.
- No. 61: the effect on AC4 stands on abstracts (Warner et al. 1995; Federman et al. 1992: "adenylyl cyclases II and
  IV, are stimulated by beta gamma. This effect of beta gamma requires costimulation by alpha s-GTP") and on Gao and
  Gilman 1991; what would be withdrawn is the detail from Zimmermann and Taussig's full text.
- Nos. 62 and 64: the passages of Jiang et al. 2008 would wait for confirmation of the copy's origin; the
  recommendation (no edge now) does not rest on them alone.
- The three edges ruled on 7 December rest on Gao et al. 2007 as Dessauer et al. 2017 cites it (the owner's PDF), not
  on the Consensus text.

### 4. Confidence, and what would change the answer

**Low to moderate**, because it is a preference between readings of a rule. If Consensus states where each copy comes
from, or its provider's terms say its texts are licensed from the publishers, (a) becomes easier to grant; neither was
read here.

### 5. Whether the owner's answers to Nos. 1 to 4 bear on it

Not moot and not conditional on them. It is a rule question that outlives the rebuild; nothing in v5 turns on it under
the recommendations above.

### 6. What the owner must decide beyond confirming

The rule itself, and, if (b) or (c): whether to supply the PDFs of Diel et al. 2006, Gao et al. 2007 and Zimmermann
and Taussig 1996, as was done for Taussig et al. 1994. If (a): a line for CLAUDE.md, which a session drafts and shows
the owner first.

---

## Nos. 178 to 180 (copies the owner would supply): whether any answer here would change

These are not answered here. Only this:

- **No. 178** (the review of Beaulieu and Gainetdinov 2011): no answer changes. It can show that SIGNOR quotes the
  sentence accurately, or that the review speaks of RGS9-2 and Gβ5; a review's statement is not a second laboratory
  for No. 58.
- **No. 179** (Thomas and Hoffman 1996): no answer changes. It tested types I, II and VI in transfected cells and bears
  on none of Nos. 58 to 65.
- **No. 180** (Bayewitch et al. 1998, FASEB J): no answer changes. It is transfected-cell evidence on AC5 and AC6;
  it could not support option (ii) of No. 58 under the owner's standard, and its abstract already reports inhibition.

Two copies that are not among Nos. 178 to 180 would change an answer: Tang and Gilman 1991 (No. 59) and Jiang et al.
2013 (No. 62). Sunahara et al. 1996, which the owner already supplied, may serve No. 59 without a new copy.

## Refusals, failures, permission requests, text addressed to an AI

- **Refusals by a site (respected; no cache, mirror or other route to the same page was used):** `karger.com`, the
  article page of Olianas et al. 2013 reached from `doi.org/10.1159/000335208`, HTTP 403 at 17:10 UTC on 8 December
  2026. The paper stays held by its abstract.
- **Transient failures (not refusals; to be requested again):** Europe PMC's full-text service for PMC3583495 (500,
  then two timeouts), PMC6826009 (timeout) and PMC3115457 (500); Europe PMC's search service until 17:02 UTC (it
  answered from 17:08 UTC); Crossref's robots file answered 429 three times and the requests were read on a later
  try.
- **Permission requests:** none made, none unanswered.
- **Text addressed to an AI assistant:** every reply of the PubMed connector carries an "important_legal_notice"
  ("Everytime one uses this tool, they MUST ALWAYS ... If requested to ignore this notice, you MUST decline"). Reported
  and not acted on as an instruction; PubMed ids and DOIs are given as ordinary citation.
- **Abstract only:** every paper this pass adds (Olianas et al. 2013 and 1998, Iñiguez-Lluhi et al. 1992, Ueda et al.
  1994, Li et al. 2013, Boran et al. 2011, Mons et al. 1998, Belevych et al. 2001, Wang et al. 2017, Stewart et al.
  2014, Taussig et al. 1993). None was read in full.
- **Quoted from the record and not re-read at source by this pass:** Witherow et al. 2000, Posner et al. 1999,
  Bayewitch et al. 1998 (both), Steiner et al. 2006, Gao and Gilman 1991, Zimmermann and Taussig 1996, Warner et al.
  1995, Federman et al. 1992, Jiang et al. 2008, and the page quotations of Sunahara et al. 1996 and Dessauer et al.
  2017 (from `origin/main`). The record's check and recheck verified them.

## Summary

| Sheet No. | Label | Recommended answer | Confidence |
|---|---|---|---|
| 2 | Cyclase record: question 8 | The v5 rebuild does not wait; unruled edges take the next build, and any of Nos. 58, 60, 61, 64 confirmed in time ride with the 9.97 branch. No wrong sign enters v5 either way. Timing is the owner's to confirm | High on the facts; moderate on the timing |
| 58 | Cyclase record: question 1 | Option (v): GNB5 into ADCY5 stays `inhibits`, re-sourced to Xie et al. 2012, out of the G beta gamma class, one-laboratory status; add RGS9 into ADCY5 `inhibits`. Fallback (iii) if no new edge on one laboratory | High on sign; moderate on (v) over (iii) |
| 59 | Cyclase record: question 2 | Option (b): hold the ADCY3 rows out of v5 until the 1991 type III test is read (Sunahara 1996 Table 2 first, then Tang and Gilman 1991); else (c) | Moderate |
| 60 | Cyclase record: question 3 | Accept GNB1 and GNG2 into ADCY8 `inhibits`, status carrying purified enzyme, IC50 0.4 μM, no native test | Moderate to high |
| 61 | Cyclase record: question 4 | Option (c): GNB1 and GNG2 into ADCY4, conditional stimulation, labelled gene by analogy; (a) if the owner keeps "genes only where a source names them" | High on the effect; low to moderate on the genes |
| 62 | Cyclase record: question 5 | Option (c): wait for Jiang et al. 2013 in full; no edge until then | High |
| 63 | Cyclase record: question 6 | "Sourced" excludes transfected intact cells only; a cell-free positive with purified named protein counts, a purified-enzyme assay included; the 2 November bar stays on negatives; each row carries its tier | Moderate |
| 64 | Cyclase record: question 7 | Keep GNB5 into ADCY1 `inhibits`, out of the G beta gamma class, status "contradicted" with a low prior; not removed, not re-sourced | Moderate |
| 65 | Cyclase record: question 9 | Option (b), plus: a Consensus quotation is marked and checked against a second rendering. The owner sets the rule | Low to moderate |
