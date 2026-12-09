import sys
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
E = []
def r(old, new):
    E.append((old, new))

# header
r("""**Corrected after verification round 1** (8 December 2026, Fable 5.2). The corrections are listed at the end of this
file. The answers as first written are kept beside it as `B_item21_L_U_R.before_fix_round1.md`.""",
"""**Corrected after verification round 1** (8 December 2026, Fable 5.2). The corrections are listed at the end of this
file. The answers as first written are kept beside it as `B_item21_L_U_R.before_fix_round1.md`.

**Corrected after verification round 2** (8 December 2026, Fable 5.2): No. 14 (the count of sources for 5-HTP on the
L-type carrier, which is three and not one; what would move the answer to deletion; what a carrier without a gene
means in the build) and one phrase of No. 12. The corrections are listed in the last section; the file as it stood
before them is `B_item21_L_U_R.before_fix_round2.md`. No recommendation changed.""")

r("""No open licence is stated for Zhou 2012, Lehre 2011, Tiedje 2010, Gomes 1999 and Larsen 1978 (Europe PMC licence field empty), nor for Meier 2002 (PubMed connector's copyright record: "Copyright © 2002 European Molecular Biology Organization", no licence; Europe PMC licence field empty). Each is quoted by one or two sentences of its abstract. |""",
"""No open licence is stated for Zhou 2012, Lehre 2011, Tiedje 2010, Gomes 1999 and Larsen 1978 (Europe PMC licence field empty), nor for Meier 2002 (PubMed connector's copyright record: "Copyright © 2002 European Molecular Biology Organization", no licence; Europe PMC licence field empty). Added in correction round 2, with three routes read for each and no open licence on any: Neels 2008 (connector copyright record: none; Europe PMC licence field empty, `isOpenAccess` "N", `B_fix2_pages/06e90d7bd5baed1f.txt`; Crossref deposits no licence field, `B_fix2_pages/36694189af6d1f84.txt`), Yamamoto and Newsholme 2000 (connector: none; Europe PMC: empty, "N", `B_fix2_pages/e9e1cd7af29081a9.txt`; Crossref's licence field holds only the publisher's text-mining licence, `https://www.elsevier.com/tdm/userlicense/1.0/`, content version "tdm", `B_fix2_pages/8fc16beb294e3fdd.txt`) and Simmons-Willis 2002 (connector: none; Europe PMC: empty, "N", `B_fix2_pages/d3f2ce4744b37235.txt`; Crossref: no licence field, `B_fix2_pages/95a24ec86d361023.txt`). The publishers' article pages were not requested; the addresses for the owner are `https://doi.org/10.1158/0008-5472.CAN-08-0095`, `https://doi.org/10.1016/s0361-9230(99)00276-2` and `https://doi.org/10.1042/BJ20020841`. Each paper in this row is quoted by one or two sentences of its abstract. |""")

r("""for Matskevitch 1999 (once on its robots file, once on the record) and the record was read on the third request to
the same host.
""", """for Matskevitch 1999 (once on its robots file, once on the record) and the record was read on the third request to
the same host. In correction round 2 Crossref answered 429 once (the record of Simmons-Willis 2002) and was read
on the next request to the same host; nothing was refused and no page carried text addressed to an AI assistant.
""")

# No. 12
r("""The owner's own words quoted in
  that passage of the row are "Agreed.""", """Among the owner's words quoted in
  that passage of the row (which also holds a fourth quoted phrase, "post-lockbox, pre-confirmatory-run") are "Agreed.""")

# No. 14 section 2
r("""It is the one closest to the carrier the evidence
names, and it is weakly supported: one rat-cell abstract for the substrate, two sources for the carrier's mechanism,
and a counter-substrate (leucine) that is taken from MAR06859 and that no source shows for 5-HTP.""",
"""It is the one closest to the carrier the evidence
names. Its support is uneven: three abstracts for the substrate (rat brain-capillary cells, a human tumour cell line,
rat striatal nerve endings), none of which names a gene or measures exchange; two primary papers for the carrier's
mechanism, neither on 5-HTP; and a counter-substrate (leucine) that is taken from MAR06859 and that no source shows
for 5-HTP. Until a gene is added the reaction is in every cell of the graph, whatever the cell expresses (section 3).""")

# section 3, what does move
r("""endowed with the L-type amino acid transporter through which L-DOPA and L-5-HTP can be taken up", and L-DOPA uptake
  was the same without sodium (abstract re-read 8 December 2026: 5-HTP and BCH raised the Km of L-DOPA uptake and left
  Vmax unchanged, which is competition for one carrier). That is a carrier with no ATP and no sodium.""",
"""endowed with the L-type amino acid transporter through which L-DOPA and L-5-HTP can be taken up", and L-DOPA uptake
  without sodium "was similar to that observed in the presence of increasing concentrations of sodium" (abstract
  re-read 8 December 2026: 5-HTP and BCH, the system L inhibitor, which the abstract spells "BHC", raised the Km of
  L-DOPA uptake and left Vmax unchanged, which is competition for one carrier). That is a carrier with no ATP and no
  sodium. Two further sources, found by verification round 2 and read here as abstracts (PubMed connector, 8
  December 2026), say the same of 5-HTP in other cells. Neels et al. 2008 (PMID 18757434; a **human** neuroendocrine
  tumour cell line, BON, with the tracers [11C]-5-hydroxytryptophan and [18F]FDOPA): "Cellular transport of both
  tracers was inhibited by amino-2-norbornanecarboxylic acid", which is BCH; the stated aim was "to study tracer
  uptake via large amino acid transporters". Yamamoto and Newsholme 2000 (PMID 10779700; **rat striatal
  synaptosomes**, nerve endings, from rats run to fatigue): giving branched-chain amino acids beforehand "resulted in
  a post-fatigue decreased tryptophan uptake (-22%, p < 0.05) and 5-hydroxytryptophan (5-HTP) uptake (-29%, p <
  0.01) into the synaptosomes", and the abstract calls BCH "a specific inhibitor for the L-system transporter". What
  each does not show: Neels is a tumour line and not a neuron, and gives no sodium test in the abstract; Yamamoto's
  evidence is indirect (the amino acids were given to the animal and the nerve endings measured afterwards; the
  abstract reports BCH's effect on synaptosomal 5-HTP only pooled with the branched-chain group, and the rats are an
  albumin-deficient strain); and, like Gomes, **neither names a gene and neither measures efflux or exchange**. So
  the substrate claim rests on three primary sources in two species and three preparations, one of them brain nerve
  endings, all read as abstracts.""")

r("""leaves extracellular 5-HTP with no way in, which is also not the
  physiology the one source describes (a carrier that takes it up).""",
"""leaves extracellular 5-HTP with no way in, which is also not the
  physiology the three sources describe (a carrier that takes it up).""")

# exchanger bullet: independence and full Meier sentence
r("""by HPLC demonstrated an obligatory amino acid exchange with 1:1 stoichiometry." So where LAT1 takes up one 5-HTP""",
"""by HPLC demonstrated an obligatory amino acid exchange with 1:1 stoichiometry." **These two are not independent**:
  UniProt's sentence cites five papers, "(PubMed:11557028, PubMed:12117417, PubMed:12225859, PubMed:11847106,
  PubMed:17896864)", and PubMed:11847106 is Meier 2002, so UniProt is a curated summary and Meier one of the papers
  it summarises (the same relation No. 18 records for UniProt and Wang 1999). An independent primary paper, from
  another laboratory and also among UniProt's five, is Simmons-Willis et al. 2002 (PMID 12117417, abstract re-read 8
  December 2026; human LAT1-4F2hc and LAT2-4F2hc in oocytes): "Uptake and efflux of [(3)H]methionine and
  [(14)C]MeHg-L-cysteine were trans -stimulated by leucine and phenylalanine, but not by glutamate". So the mechanism
  rests on two primary papers and a curated summary of them; none tests 5-HTP. So where LAT1 takes up one 5-HTP""")

r("""gradient to give it a direction (Meier 2002: "relatively symmetrical substrate selectivities"), where MAR06859 is
  one-way inward;""",
"""gradient to give it a direction, where MAR06859 is one-way inward. Meier 2002's sentence in full: the two carriers
  "are obligatory exchangers with relatively symmetrical substrate selectivities but strongly asymmetrical substrate
  affinities such that the intracellular amino acid concentration controls their activity". The first half supports
  the reversible arrow (the same substrates are carried both ways); the second half says the two sides are not alike
  in affinity (high outside, "in the millimolar range" inside), which bears on the rate in each direction and not on
  whether both run, and which a reversible arrow in this graph cannot express;""")

# what it does not rest on (1)
r("""(1) Gomes 1999 measured uptake only; no efflux or exchange of 5-HTP was
  measured, and the abstract names the system by function ("the L-type amino acid transporter") and no gene.""",
"""(1) Gomes 1999, Neels 2008 and Yamamoto 2000 measured uptake only; no efflux or exchange of 5-HTP was
  measured in any, and each abstract names the system by function (Gomes: "the L-type amino acid transporter") and
  no gene.""")

# why no gene yet
r("""- *Why no gene yet.* The carrier would be LAT1 (SLC7A5 with SLC3A2), but I have **one** source for 5-HTP through
  system L (a rat cell line, abstract only) and none naming the human gene: UniProt Q01650 (SLC7A5, read 8
  December 2026) names L-dopa and L-tryptophan and not 5-HTP, and three PubMed searches (two in the first pass, one
  in the correction round: "5-hydroxytryptophan AND (LAT1 OR SLC7A5 OR "system L") AND transport", one hit, PMID
  24988527, on fluoroethoxy-tryptophan tracers and not on 5-HTP transport) found nothing more.
  A curated gene needs a second source (CLAUDE.md, manual curation). So the form is recommended uncatalysed, with
  the gene owed.""",
"""- *Why no gene yet.* The carrier would be LAT1 (SLC7A5 with SLC3A2), but **none of the three sources for 5-HTP
  through system L names a gene**, and nothing else read does: UniProt Q01650 (SLC7A5, read 8 December 2026) names
  L-dopa and L-tryptophan and not 5-HTP. (Corrected in round 2: the earlier text said there was one source and that
  three PubMed searches "found nothing more". The searches were too narrow; the verifier's search, repeated here,
  "5-hydroxytryptophan AND (BCH OR "large neutral amino acid transporter" OR "L-type amino acid") AND uptake",
  returns Gomes 1999 and Yamamoto 2000, and an author search found Neels 2008. One more search in this round, for
  5-hydroxytryptophan or 5-HTP in title or abstract with LAT1, SLC7A5, LAT2, SLC7A8 or "system L", returned one
  paper, PMID 31776959, which is not on transport.) The manual-curation rule does not forbid a gene on one source: "a
  row resting on one source says so and says which second sources were tried". The obstacle is that there is no
  source to rest it on; putting SLC7A5 on the reaction would be my inference from the brain-capillary setting and
  from the carrier's known substrates, not a curated reading. So the form is recommended uncatalysed, with the gene
  owed.
- *What a reaction without a gene means in the build.* It has no catalyst whose expression could gate it, so it is
  in every cell's graph whatever that cell expresses, and no gene perturbation reaches it
  (`experiments/audit_transporter_connectivity.py`: such reactions "move metabolites, but no gene perturbation
  reaches them"). No. 22 counts exactly this against MAR09941 ("The removed copy, having no gene, would have stayed
  in the graph regardless of expression"). The recommended form, and the plain form too, carry the same cost until
  the gene is added: a 5-HTP carrier present in cells that may not have it. The difference from MAR09941 is that
  there the catalysed twin exists and the gene-less copy adds nothing, while here the gene-less reaction is the only
  statement of a transport three sources show; and system L is widely expressed (Meier 2002: "ubiquitous
  LAT1-4F2hc"), so the over-statement is smaller than for a liver enzyme. This is a reading of the code and of No.
  22, not a measurement on a built graph.""")

r("""Sources and licences: UniProt (CC BY 4.0); Human-GEM (CC BY 4.0); Gomes 1999 and Meier 2002, abstracts, no open
licence stated for either;""",
"""Sources and licences: UniProt (CC BY 4.0); Human-GEM (CC BY 4.0); Gomes 1999, Neels 2008, Yamamoto and Newsholme
2000, Meier 2002 and Simmons-Willis 2002, abstracts, no open licence stated for any (the header table lists the
routes read);""")

# section 4
r("""Low to moderate on
the corrected form: that 5-HTP crosses by the L-type carrier rests on one primary source, in rat cells, read as an
abstract; that the carrier exchanges rests on two sources (UniProt and Meier 2002) but for LAT1 and LAT2 in general,
not for 5-HTP; the partner and the direction are choices. It would change to (iii-a) if the owner wants no reaction
in the graph that rests on a single abstract; (iii-a) is defensible and errs toward leaving out.""",
"""Moderate that 5-HTP
crosses by a sodium-independent L-type carrier without ATP: three primary sources (rat brain-capillary cells, human
tumour cells, rat striatal nerve endings), consistent with each other, all read as abstracts, one of them indirect.
Low to moderate on the details of the corrected form: that the carrier exchanges rests on two primary papers (Meier
2002, Simmons-Willis 2002) and UniProt's summary of them, for LAT1 and LAT2 in general and not for 5-HTP; no source
names the gene; the partner and the direction are choices. **What would move the answer to (iii-a)** is no longer
the count of sources for the substrate. It would be one of these, each the owner's to weigh: the owner wants no
transport reaction whose carrier gene no source names (the reaction would then sit in every cell without a gene);
or no reaction resting on abstracts alone, the full texts being unread; or no reaction whose counter-substrate
nobody measured, with the plain form also unwanted. (iii-a) stays defensible and errs toward leaving out, at the
cost of leaving extracellular 5-HTP with no way into any cell.""")

# section 6
r("""or
deletion until a second source is read.""", """or
deletion until a source names the gene.""")
r("""here). (4) The second source and the gene are owed to a later pass.""",
"""here). (4) Whether a reaction without a gene, present in every cell until the gene is added, is acceptable for this
carrier. (5) Owed to a later pass: the gene (a source that names LAT1 or another carrier for 5-HTP), and the full
texts of Gomes 1999, Neels 2008 and Yamamoto 2000, of which only abstracts were read.""")

# summary row
r("""failing both (iii-a) delete; not (iii-b). Held before the rebuild by finding F1, not by No. 1 | high / low to moderate |""",
"""failing both (iii-a) delete; not (iii-b). 5-HTP on the L-type carrier rests on three abstracts (rat brain-capillary cells, human tumour cells, rat striatal nerve endings); none names a gene or measures exchange, so the gene stays owed and the reaction is in every cell until it is added. Held before the rebuild by finding F1, not by No. 1 | high / moderate on the carrier, low to moderate on the form's details |""")

# round 1 corrections row: dated note
r("""Confidence on the form lowered from moderate to low to moderate.""",
"""Confidence on the form lowered from moderate to low to moderate (restated in round 2, below, when the count of sources for the substrate was corrected from one to three).""")

for old, new in E:
    n = t.count(old)
    assert n == 1, (n, old[:80])
    t = t.replace(old, new)

t = t.rstrip("\n") + """

---

## Corrections after verification round 2

Made on 8 December 2026 on Fable 5.2 (`claude-fable-5-2`), against `B_item21_L_U_R.verify_round2.md`. Each finding
was re-checked at its source before anything was changed; what was re-opened is in
`B_item21_L_U_R.fix_round2.progress.md`, pages read in this round are in `B_fix2_pages/`, and the file as it stood
before this round is `B_item21_L_U_R.before_fix_round2.md` (the `.bib` likewise). All six findings (one blocking,
five minor) were found to be real; none is disputed. **No recommendation changed.** Nothing is ruled, recorded or
committed.

According to PubMed (connector, `get_article_metadata`, 8 December 2026), the abstracts read or re-read in this
round are: Neels et al. 2008 ([DOI](https://doi.org/10.1158/0008-5472.CAN-08-0095)), Yamamoto and Newsholme 2000
([DOI](https://doi.org/10.1016/s0361-9230(99)00276-2)), Gomes and Soares-da-Silva 1999
([DOI](https://doi.org/10.1016/s0006-8993(99)01387-6)), Meier et al. 2002
([DOI](https://doi.org/10.1093/emboj/21.4.580)), Simmons-Willis et al. 2002
([DOI](https://doi.org/10.1042/BJ20020841)), and Kur'yanova et al. 2019
([DOI](https://doi.org/10.1007/s10517-019-04673-z)), the one hit of a further search, which is not on transport and
is not relied on.

| # | finding (severity, No.) | re-checked at | correction |
|---|---|---|---|
| 1 | Blocking, No. 14: "one rat-cell abstract", searches "found nothing more", and the hinge "a single abstract" are wrong; two further sources exist | PubMed connector: PMID 18757434 (Neels 2008, human BON cells: "Cellular transport of both tracers was inhibited by amino-2-norbornanecarboxylic acid") and PMID 10779700 (Yamamoto and Newsholme 2000, rat striatal synaptosomes: the 5-HTP uptake sentence and "a specific inhibitor for the L-system transporter"); the verifier's search repeated (two hits, Gomes and Yamamoto); one further search (one hit, not relevant). Europe PMC core records and Crossref records of both read with `experiments/read_public_page.py` and saved in `B_fix2_pages/` | Both sources added to No. 14 section 3 with what each shows and does not show (neither names a gene, neither measures exchange; Neels is a tumour line; Yamamoto's evidence is indirect). The count corrected to three in sections 2, 3, 4 and 6, the sources line and the summary row; "found nothing more" replaced by a statement of what the searches missed. Section 4 restates what would move the answer to (iii-a): no longer the count of substrate sources, but a gene no source names, abstracts only, or an unmeasured partner. Confidence on the substrate raised from "one primary source" to moderate on three; on the form's details it stays low to moderate. Licences: no open licence on three routes for either (header table); each quoted by one or two sentences. Two draft entries added to `B_item21_L_U_R.bib` (`neels2008manipulation`, `yamamoto2000diminished`), and the note of `gomes1999ldopa`, which said "THE ONLY SOURCE", corrected |
| 2 | Minor, No. 14: UniProt Q01650 and Meier 2002 are not independent | My saved page `B_work/pages/uniprot/7c25bffaffd62ca4.txt`: the antiporter sentence cites "PubMed:11847106", which is Meier 2002, among five | Section 3 now says so and compares No. 18. Beyond the finding: Simmons-Willis 2002 (PMID 12117417, another laboratory; abstract re-read), which round 1 read and did not rely on, is now given as the independent second primary paper for exchange on LAT1 and LAT2, with a draft entry (`simmonswillis2002transport`); it is also one of UniProt's five and does not test 5-HTP |
| 3 | Minor, No. 14: Meier's sentence quoted by half | PubMed connector, PMID 11847106 | The sentence is given in full, with what the second half (asymmetrical affinities) does and does not bear on. The reversible arrow stands |
| 4 | Minor, No. 14: what a gene-less carrier means in the build is not said; "A curated gene needs a second source" overstates the rule | No. 22 of this file; `experiments/audit_transporter_connectivity.py` (docstring, worktree `land-partD-1208`); CLAUDE.md, "Manual curation takes more than one source where possible" | A bullet added to section 3 (the reaction is in every cell until the gene is added, as No. 22 says of MAR09941, and how this case differs); section 2, section 6 (4) and the summary row say it. The rule is now quoted as written, and the obstacle stated as it is: no source read names the gene |
| 5 | Minor, No. 14: "the same without sodium"; "BHC" | PubMed connector, PMID 10350540 | Now quotes the abstract ("was similar to that observed in the presence of increasing concentrations of sodium") and says the abstract spells BCH "BHC" |
| 6 | Minor, No. 12 section 3: a fourth quoted phrase in the passage | `origin/main`, `docs/open_decisions.md`, row 9.151: 'after first placing it "post-lockbox, pre-confirmatory-run"' | "The owner's own words quoted in that passage of the row are" changed to "Among the owner's words quoted in that passage of the row (which also holds a fourth quoted phrase, ...) are" |

Reading notes for this round: no page or record carried text addressed to an AI assistant; no request was refused;
Crossref answered 429 once (Simmons-Willis 2002) and was read on the next request to the same host. Full texts were
not read: Neels 2008 and Yamamoto 2000 are not in PMC (Europe PMC lists the publisher's copy of Neels 2008 as "Free
after 12 months"; no publisher page was requested), and Simmons-Willis 2002 has a PMC copy that was not opened.
"""
open(p, "w", encoding="utf-8").write(t)
print("ok", len(E))
