"""Anchored replacements for fix round 1 of B_item21_L_U_R.md. Each anchor must occur exactly once."""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
edits = []


def edit(old, new):
    edits.append((old, new))


# ---- title (B2)
edit("# Answers to sheet questions 10 to 23 (item 21 record: L1, U1 and the group 1 removals R1 to R19)",
     "# Answers to sheet questions 10 to 23 (item 21 record: L1, U1, the group 1 removals R1 to R7 and R9 to R19, and MAR00052 of group 2 at R8)")

# ---- header (corrected after verification; U1 disclosure pointer; B1)
edit("""did not read the diff itself or any other reaction. Nothing below is proposed on upstream's later form alone; where it is named, it is
named beside a form the literature supports.
""",
     """did not read the diff itself or any other reaction. Nothing below is recommended on upstream's later form: where
1177's form is named (Nos. 12, 14 and 20) it is named as an option and said to be 1177's. **The owner has not yet
answered U1, which asks whether this reading may be done at all; the session should point the owner to this
paragraph and to No. 12, section 6, when it brings these answers.**

**Corrected after verification round 1** (8 December 2026, Fable 5.2). The corrections are listed at the end of this
file. The answers as first written are kept beside it as `B_item21_L_U_R.before_fix_round1.md`.
""")

edit("""| Other papers (listed in each section) | abstract only, PubMed connector, fields confirmed against Europe PMC | No open licence is stated for Zhou 2012, Lehre 2011, Tiedje 2010, Gomes 1999 and Larsen 1978 (Europe PMC licence field empty). Europe PMC's field reads "cc by" for the three Journal of Biological Chemistry papers (Wang 1999, Grishin 1998, Eskandari 1997); that is the index's field and not a sentence read in the article, so it is named and not verified. Each is quoted by one or two sentences of its abstract. |
""",
     """| Other papers (listed in each section) | abstract only, PubMed connector, fields confirmed against Europe PMC | No open licence is stated for Zhou 2012, Lehre 2011, Tiedje 2010, Gomes 1999 and Larsen 1978 (Europe PMC licence field empty), nor for Meier 2002 (PubMed connector's copyright record: "Copyright © 2002 European Molecular Biology Organization", no licence; Europe PMC licence field empty). Each is quoted by one or two sentences of its abstract. |
| The Journal of Biological Chemistry papers: Wang 1999, Grishin 1998, Eskandari 1997, Matskevitch 1999 | abstract only, PubMed connector | Crossref's record of each DOI (`api.crossref.org/works/<DOI>`, read 8 December 2026 with `experiments/read_public_page.py`; saved in `B_verify1_pages/3d5b9077445ed8b6.txt` and `B_fix1_pages/`) carries, in the licence field the publisher deposits, `http://creativecommons.org/licenses/by/4.0/` for the version of record, from 8 October 2020 (Wang), 1 October 2020 (Grishin), 14 October 2020 (Eskandari) and 8 October 2020 (Matskevitch). Europe PMC's field reads "cc by" for the same papers. So the licence is CC BY 4.0 by two indexes, one of them the publisher's own deposit. The licence line on the article page itself was not read (no page of `www.jbc.org` was requested), and that is the route left for the owner: `https://doi.org/10.1074/jbc.274.21.14875` and the three others. |
""")

edit("""No page read carried text addressed to an AI assistant. No request was refused. One request timed out (Europe PMC,
PMC6127144) and was read on the second attempt on the same host.
""",
     """No page read carried text addressed to an AI assistant. No request was refused. One request timed out (Europe PMC,
PMC6127144) and was read on the second attempt on the same host. In the correction round Crossref answered 429 twice
for Matskevitch 1999 (once on its robots file, once on the record) and the record was read on the third request to
the same host.
""")

# ---- No. 10 (minor: choline; NEVER_CURRENCY_NAMES wording)
edit("""  (thyroid peroxidase, iodine on tyrosine) and two tripeptide hydrolyses (MAR11142, MAR11188). The hydroxylase
  steps that matter already hold 5-HTP or L-DOPA as their product, so naming the products covers them.
""",
     """  (thyroid peroxidase, iodine on tyrosine) and two tripeptide hydrolyses (MAR11142, MAR11188). The hydroxylase
  steps that matter already hold 5-HTP or L-DOPA as their product, so naming the products covers them.
- *The same objection applies to choline, and the three-name list is not uniform on it.* Choline is also a
  phospholipid precursor and a methyl source, and the one changed reaction its name adds, MAR08441, is not
  acetylcholine synthesis: in v2.1.1 it is `choline[m] + ubiquinone[m] -> betaine aldehyde[m] + ubiquinol[m]`
  (choline dehydrogenase, CHDH), mitochondrial choline oxidation. So "the name brings in unrelated chemistry" would
  leave choline out as well. What keeps it in here is the other test, distance from the transmitter: choline is one
  enzyme step from acetylcholine, as 5-HTP and L-DOPA are from serotonin and dopamine, while tyrosine and tryptophan
  are two. 5-HTP and L-DOPA pass both tests; choline passes one. A list uniform on both would be 5-HTP and L-DOPA
  only, and the difference in effect is MAR08441 alone, which already has a reading (the record's section 15.1).
""")

edit("""  error in the 27 names" and I agree: the 27 names stay as they are in `NEVER_CURRENCY_NAMES`, whose job is the
  currency tagging. What is revised here is only which reactions step (3) reads; the precursors are **not**
  proposed for `NEVER_CURRENCY_NAMES` (a precursor does not reach a receptor, which is that list's test).
""",
     """  error in the 27 names" and I agree: L1 changes nothing in `NEVER_CURRENCY_NAMES`, whose job is the currency
  tagging. What is revised here is only which reactions step (3) reads; the precursors are **not** proposed for
  `NEVER_CURRENCY_NAMES` (a precursor does not reach a receptor, which is that list's test). No. 11 is a separate
  question and does propose one name for that list, beta-alanine, by that list's own test.
""")

edit("""**4. Confidence.** Moderate. It is a scoping choice more than a fact. It would change if the owner means step (3)
to be the receptor-reaching species only (then (a)), or wants the list to follow the Reactome layer's synthesis
steps literally (then (b)).
""",
     """**4. Confidence.** Moderate. It is a scoping choice more than a fact. It would change if the owner means step (3)
to be the receptor-reaching species only (then (a)), wants the list to follow the Reactome layer's synthesis
steps literally (then (b)), or wants a list that passes both tests above (then 5-HTP and L-DOPA without choline).
""")

# ---- No. 11 (minor: source count)
edit("""**4. Confidence.** Moderate. Two sources agree that it acts at inhibitory receptors and one (by similarity) that
VGAT carries it; that it is a transmitter in its own right in the human brain is not shown, and the review says
so.""",
     """**4. Confidence.** Moderate. One source says that it acts at inhibitory receptors (Tiedje 2010, a review read as
its abstract), and one, by similarity to the rodent protein, that VGAT carries it (UniProt Q9H598, which speaks to
vesicular transport and not to receptors); a second source for the receptor action was not read. That it is a
transmitter in its own right in the human brain is not shown, and the review says so.""")

# ---- No. 12 (B3; disclosure)
edit("""- *What 9.151 already fixes.* The owner's row: "(1) the pin moves to the latest upstream release then published,
  not `develop`". Pull request 1177""",
     """- *What 9.151 already fixes.* Row 9.151's recorded step (1), which is the row's prose and not the owner's words:
  "(1) the pin moves to the latest upstream release then published, not `develop`". The owner's own words quoted in
  that passage of the row are "Agreed. Keep the pin temporarily but it should be updated and new rows adjudicated
  before final experiment", "b with the justification of time constraints" and "B: Before the draw"; the five steps
  are written under the last. Pull request 1177""")

edit("""  should see that before ruling. Three cases among Nos. 14 to 20 show it matters: MAR07634 (v2.1.1's ATP-driven
  5-HTP secretion; `develop` writes `5-HTP[c] <=> 5-HTP[e]` with the note "5-HTP is not a VMAT substrate that is
  secreted with ATP coupling; the plasma-membrane carrier is not assigned."); MAR05429""",
     """  should see that before ruling. Three cases among Nos. 14 to 20 show it matters: MAR07634 (v2.1.1's ATP-driven
  5-HTP secretion; `develop` writes `5-HTP[c] <=> 5-HTP[e]` with the note "5-HTP is not a VMAT substrate that is
  secreted with ATP coupling; the plasma-membrane carrier is not assigned."; No. 14 names that form as an option and
  recommends another); MAR05429""")

edit("""**4. Confidence.** High on the first half (it is the owner's own wording). Moderate on the second""",
     """**4. Confidence.** High on the first half (it is what row 9.151 records as step (1) on `origin/main`; the row
carries the owner's rulings, and the step's wording is the row's). Moderate on the second""")

edit("""(stated at the top). If the owner answers U1 "v2.1.1 as tagged, and do not read 1177", the passages below that name
`develop`'s form are to be disregarded; no recommendation here depends on them alone.
""",
     """(stated at the top), before the owner has answered this question; that is disclosed here and the session should
point the owner to it. If the owner answers U1 "v2.1.1 as tagged, and do not read 1177", the passages below that
name `develop`'s form are to be disregarded: the second-choice form of No. 14 (plain `5-HTP[c] <=> 5-HTP[e]`, which
is 1177's) and the MAR05429 route of No. 20 then fall away, and no first recommendation changes.
""")

# ---- No. 14 (B1, B2)
edit("""**2. Recommended answer.** **MAR00052: keep removed (option (i)). MAR07634: restore corrected**, as a plain
reversible transport without ATP, `5-HTP[c] <=> 5-HTP[e]`, no gene for now. That is the sheet's fourth form, but
recommended here on the literature and not on pull request 1177, so it does not hang on U1. If the owner prefers
to stay inside (iii-a) and (iii-b): (iii-a), delete by name. Not (iii-b), and not (ii).
""",
     """**2. Recommended answer.** **MAR00052: keep removed (option (i)). MAR07634: restore corrected as an exchange
without ATP**, `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`, on the pattern v2.1.1 already uses for L-dopa
(MAR06859), no gene for now. This form is not on the sheet. It is the one closest to the carrier the evidence
names, and it is weakly supported: one rat-cell abstract for the substrate, two sources for the carrier's mechanism,
and a counter-substrate (leucine) that is taken from MAR06859 and that no source shows for 5-HTP.

Second choice: the sheet's fourth form, plain `5-HTP[c] <=> 5-HTP[e]`. **That form is pull request 1177's**, so it
leans on U1, and it writes an obligatory exchanger as if it carried 5-HTP alone; the reason to take it in place of
the exchange would be one of evidence (it asserts no counter-substrate that nobody measured), and that reason is to
be recorded with it if the owner chooses it. If the owner prefers to stay inside (iii-a) and (iii-b): (iii-a),
delete by name. Not (iii-b), and not (ii).
""")

edit("""  the same without sodium. That is a carrier, reversible, with no ATP. In v2.1.1 nothing else connects 5-HTP[e]
  to the cell (I checked: the only reactions holding MAM01107e are MAR07634 and the exchange MAR09094), so deleting
  MAR07634 (iii-a) leaves extracellular 5-HTP with no way in, which is also not the physiology the one source
  describes (a carrier that takes it up).
""",
     """  the same without sodium (abstract re-read 8 December 2026: 5-HTP and BCH raised the Km of L-DOPA uptake and left
  Vmax unchanged, which is competition for one carrier). That is a carrier with no ATP and no sodium. In v2.1.1
  nothing else connects 5-HTP[e] to the cell (I checked: the only reactions holding MAM01107e are MAR07634 and the
  exchange MAR09094), so deleting MAR07634 (iii-a) leaves extracellular 5-HTP with no way in, which is also not the
  physiology the one source describes (a carrier that takes it up).
- *The L-type carrier is an exchanger, not a uniporter* (added after verification; the first version of this answer
  recommended the plain form and did not say this). UniProt Q01650 (SLC7A5, LAT1; my own saved page,
  `B_work/pages/uniprot/7c25bffaffd62ca4.txt`): "Functions as an obligatory amino acid antiporter, mediating the
  exchange of amino acids and amino acid-related compounds across the plasma membrane". Meier et al. 2002 (PMID
  11847106, abstract; human LAT1-4F2hc and LAT2-4F2hc in oocytes): "Quantification of amino acid influx and efflux
  by HPLC demonstrated an obligatory amino acid exchange with 1:1 stoichiometry." So where LAT1 takes up one 5-HTP
  it gives up one neutral amino acid from the cytosol. v2.1.1 writes the sister substrate exactly so: MAR06859,
  `L-dopa[e] + leucine[c] -> L-dopa[c] + leucine[e]`, gene rule SLC7A5 and SLC3A2. The recommended form follows it,
  with two differences that are my judgement: it is written reversible, because an exchanger has no ATP and no ion
  gradient to give it a direction (Meier 2002: "relatively symmetrical substrate selectivities"), where MAR06859 is
  one-way inward; and it carries no gene yet (below).
- *What the exchange form does not rest on.* (1) Gomes 1999 measured uptake only; no efflux or exchange of 5-HTP was
  measured, and the abstract names the system by function ("the L-type amino acid transporter") and no gene. That
  the carrier in those cells is LAT1 is my inference from the brain-capillary setting. Whether every carrier of
  system L is an exchanger was not read here; if 5-HTP entered by one that is not, the plain form would be the right
  one. (2) Leucine as the partner is MAR06859's choice. In the cell the partner is whichever large neutral amino
  acid is on the other side; one reaction with one named partner stands in for that. (3) Human-GEM is itself not
  uniform on this carrier: among the 210 reactions of v2.1.1 whose rule holds SLC7A5 there are plain forms (MAR05080,
  `tryptophan[c] <=> tryptophan[e]`) beside exchange forms (MAR05462, glycine for tryptophan). So the plain form has
  precedent in the model for the parent amino acid; it is still the less physiological statement of this carrier.
""")

edit("""- *Why no gene yet.* The carrier would be LAT1 (SLC7A5 with SLC3A2), but I have **one** source for 5-HTP through
  system L (a rat cell line, abstract only) and none naming the human gene: UniProt Q01650 (SLC7A5, read 8
  December 2026) names L-dopa and L-tryptophan and not 5-HTP, and two further PubMed searches found nothing more.
""",
     """- *Why no gene yet.* The carrier would be LAT1 (SLC7A5 with SLC3A2), but I have **one** source for 5-HTP through
  system L (a rat cell line, abstract only) and none naming the human gene: UniProt Q01650 (SLC7A5, read 8
  December 2026) names L-dopa and L-tryptophan and not 5-HTP, and three PubMed searches (two in the first pass, one
  in the correction round: "5-hydroxytryptophan AND (LAT1 OR SLC7A5 OR "system L") AND transport", one hit, PMID
  24988527, on fluoroethoxy-tryptophan tracers and not on 5-HTP transport) found nothing more.
""")

edit("""Sources and licences: UniProt (CC BY 4.0); Human-GEM (CC BY 4.0); Gomes 1999, abstract, no open licence stated;
the saved GitHub search answer.

**4. Confidence.** High that MAR00052 stays removed and that v2.1.1's ATP-driven form is wrong. Moderate on the
corrected form (one primary source, in rat cells, for the carrier). It would change to (iii-a) if the owner wants
no reaction in the graph that rests on a single abstract; (iii-a) is defensible and errs toward leaving out.

**5. Moot or conditional.** Not moot (the record calls F1 "a finding the session needs before the rebuild", and
No. 1's answer keeps group 1 with MAR00052). Not conditional on U1 as recommended here. If No. 10 is answered
(a), MAR07634 is outside step (3)'s list, but the removal of MAR00052 still forces the choice.

**6. For the owner beyond confirming.** (1) Whether one abstract is enough to keep a corrected, uncatalysed
MAR07634, or whether it is deleted until a second source is read. (2) The corrected form needs a corrections row
(a `reaction_equation` row; not drafted here). (3) The second source and the gene are owed to a later pass.
""",
     """Sources and licences: UniProt (CC BY 4.0); Human-GEM (CC BY 4.0); Gomes 1999 and Meier 2002, abstracts, no open
licence stated for either; the saved GitHub search answer.

**4. Confidence.** High that MAR00052 stays removed and that v2.1.1's ATP-driven form is wrong. Low to moderate on
the corrected form: that 5-HTP crosses by the L-type carrier rests on one primary source, in rat cells, read as an
abstract; that the carrier exchanges rests on two sources (UniProt and Meier 2002) but for LAT1 and LAT2 in general,
not for 5-HTP; the partner and the direction are choices. It would change to (iii-a) if the owner wants no reaction
in the graph that rests on a single abstract; (iii-a) is defensible and errs toward leaving out.

**5. Moot or conditional.** Not moot, and the ground is finding F1, not No. 1. MAR00052 is **group 2** in the
record (its section 3 table: "MAR00052 (group 2)"; the sheet: "the group 1 removals and MAR00052 of group 2 at No.
14"), so under "1 group 1 and the changed reactions only" its removal does not hold the rebuild. MAR07634 is a
changed reaction, but it is under step (3)'s lists only if No. 10 is answered beyond (a), since 5-HTP is not among
the 27 names. What makes this a matter before the rebuild either way is F1 (the record: "a finding the session needs
before the rebuild"): as the code stands, v2.1.1's gene-less MAR07634 survives the shortcut deletion, so a rebuild
with nothing decided gives (iii-b), the one outcome not recommended here. The recommended exchange form does not
depend on U1; the second-choice plain form does, being 1177's.

**6. For the owner beyond confirming.** (1) Which of the three: the exchange form (closest to the carrier named,
weakest in evidence for its details), the plain form (1177's; simpler, asserts no partner, less physiological), or
deletion until a second source is read. (2) If the exchange form: whether leucine as the partner and a reversible
arrow are acceptable. (3) Either corrected form needs a corrections row (a `reaction_equation` row; not drafted
here). (4) The second source and the gene are owed to a later pass.
""")

# ---- No. 15 (minor: Matskevitch chloride line; species)
edit("""  al. 1999 (PMID 10358010, abstract), "yielded a coupling ratio of Na+/Cl-/organic substrate of 3:1:1 or 3:2:1",
  which allows both and chooses neither. A PubMed search for further measurements of BGT1's coupling found none.
""",
     """  al. 1999 (PMID 10358010, abstract), "yielded a coupling ratio of Na+/Cl-/organic substrate of 3:1:1 or 3:2:1",
  which allows both and chooses neither. The same abstract reports that the currents and tracer uptake "were
  strictly Na+-dependent but only partially dependent on the presence of Cl-". That line speaks for a looser
  chloride coupling in the dog transporter, which is the kind of evidence that would favour one chloride over two;
  it gives no number, and the abstract's own ratio leaves both open. The recommendation stays on the one
  measurement made on the human protein. A PubMed search for further measurements of BGT1's coupling found none.
""")

edit("""  it have normal seizure thresholds. These are mouse data; Rasola 1995 and UniProt report the human transcript "in
  brain" from bulk tissue, which a meningeal signal would also give.
""",
     """  it have normal seizure thresholds. **All three are mouse data, and where the human protein sits is not shown by
  anything read here.** Rasola 1995 and UniProt report the human transcript "in brain" from bulk tissue, which a
  meningeal signal would also give. On the held base graph (v2.0.1, 4 December 2026; history) the human bulk
  figures are SLC6A12 19.8 TPM against SLC6A1 (GAT1) 62.6 TPM, about 1 to 3, nowhere near the mouse "several
  hundred times lower"; the two are measured by different methods in different species, so the difference is
  recorded as method- and species-dependent and not read as physiology.
""")

edit("""**4. Confidence.** Moderate on 3:2 (one human measurement read as an abstract, one dog study that allows it,
Reactome agreeing but citing the same two papers). Moderate on direction. It would change if Rasola 1995's full
text (not read; no PMC copy; the publisher's page never requested) showed the chloride dependence to be weak, or
if a later measurement gave 3:1.
""",
     """**4. Confidence.** Moderate on 3:2 (one human measurement read as an abstract, one dog study that allows it and
also reports only partial chloride dependence, Reactome agreeing but citing the same two papers). Moderate on
direction. It would change if Rasola 1995's full text (not read; no PMC copy; the publisher's page never requested)
showed the chloride dependence to be weak in the human protein as Matskevitch 1999 reports it for the dog's, or if a
later measurement gave 3:1.
""")

edit("""graph (19.8 TPM; history), so the carrier would load the neuronal sodium and chloride pools although the protein
is on the meninges and scarcely in neurons or glia. Whether a bulk-tissue flag should admit it to the electrical
layer is item 37b's matter and the owner's.
""",
     """graph (19.8 TPM; history), so the carrier would load the neuronal sodium and chloride pools although, in the
mouse, the protein is on the meninges and scarcely in neurons or glia (Zhou 2012, Lehre 2011, Kempson 2014). For the
human brain the localisation is not shown by any source read here. Whether a bulk-tissue flag should admit it to the
electrical layer is item 37b's matter and the owner's.
""")

# ---- No. 16 (minor: confidence the right way round)
edit("""**3. Reasoning and evidence.** Decided on betaine's own case; the evidence is cleaner than GABA's.
""",
     """**3. Reasoning and evidence.** Decided on betaine's own case. The evidence is thinner than GABA's: there is no
measurement of betaine transport on the human protein.
""")

edit("""  Matskevitch et al. 1999 measured betaine as well as GABA fluxes and currents and gives "3:1:1 or 3:2:1" for
  both. Reactome's reaction 352029 states two chlorides. No source read gives v2.0.1's 1:1:1.
""",
     """  UniProt's evidence tag on that line is "ECO:0000250|UniProtKB:P27799", similarity to the dog protein, not a
  human measurement. Matskevitch et al. 1999 measured betaine as well as GABA fluxes and currents on the dog
  transporter and gives "3:1:1 or 3:2:1" for both, with uptake "only partially dependent on the presence of Cl-"
  (No. 15). Reactome's reaction 352029 states two chlorides. No source read gives v2.0.1's 1:1:1. What carries
  betaine to 3:2 is therefore the human GABA measurement (Rasola 1995) together with the point of No. 15 that one
  carrier with one binding cycle does not couple differently to its two substrates; that is an inference from
  GABA's case to betaine's, and it is said here because the two are decided one by one.
""")

edit("""**4. Confidence.** Moderate to high on 3:2 (no source disagrees for betaine; the two-chloride line is by
similarity and the one measurement is on the dog protein). Moderate on direction.
""",
     """**4. Confidence.** Moderate on 3:2, and a little below No. 15's, not above it: no source disagrees for betaine,
but there is no human measurement, the two-chloride line is by similarity, and the one measurement, on the dog
protein, leaves 3:1 and 3:2 both open. Moderate on direction.
""")

# ---- No. 17 (minor: importer; engineering; species)
edit("""  each its own reaction on the graph's own GABA and betaine nodes. Reactome moves a set, "ligands of SLC6A12
  (BGT-1)", which is not the GABA node; how the importer resolves a set to its members was not read here, and if
  it does not, the Reactome reaction would move sodium and chloride without moving GABA. Keeping the Human-GEM pair
  keeps the transmitter on the reaction for certain. What Reactome adds (two chlorides, one-way inward) is taken
  into the kept pair by Nos. 15 and 16, so the kept node does rest on both sources.
""",
     """  each its own reaction on the graph's own GABA and betaine nodes. Reactome moves a set, "ligands of SLC6A12
  (BGT-1)", which is not the GABA node, and the importer does not resolve it (read in the correction round, in
  `mechanistic_pathway_learning/graph/reactome_import.py` of `land-partD-1208`; code read, not a built graph). In the
  held export, species 352007 is noted "Derived from a Reactome DefinedSet"; its identity (`bqbiol:is`) is only
  `reactome:R-ALL-352007`, and its four members' ChEBI ids (CHEBI:48950, 59888, 57966, 17750) sit under
  `bqbiol:hasPart`. The parser takes a species' ChEBI ids from the identity part alone (lines 297 to 301), so this
  species has none, and lines 554 to 566 then make it a `protein_entity` node `RCTE_352007`, not the GABA or the
  betaine node. So as the code stands the Reactome reaction moves sodium and chloride without moving GABA or
  betaine, which is the case this answer feared and the stronger reason to keep the Human-GEM pair. What Reactome
  adds (two chlorides, one-way inward) is taken into the kept pair by Nos. 15 and 16, so the kept node does rest on
  both sources.
- *The recommended side needs new engineering.* `import_reactome_layer` can delete a Human-GEM reaction in favour of
  a curated one (`replaced_human_gem_reactions`) but has no parameter that leaves a Reactome reaction out. Dropping
  352029 needs that added; keeping 352029 and deleting the pair needs none, but leaves the step without its
  substrate. This is a cost of the recommended side, stated so the owner weighs it; it is not a reason of physiology.
""")

edit("""  built graph. GAT1's mRNA is several hundred times BGT1's in mouse brain (Lehre et al. 2011), so if double
  statement is a fault for BGT1 it is a larger one there.""",
     """  built graph. GAT1's mRNA is several hundred times BGT1's in mouse brain (Lehre et al. 2011; mouse, and the human
  bulk ratio on the held base graph is about 3 to 1, No. 15, so how much larger GAT1's share is in the human brain is
  not shown), so if double statement is a fault for BGT1 it is at least as large a one there.""")

edit("""**4. Confidence.** Moderate that one statement is right; low to moderate on which to keep, because it turns on how
the importer treats Reactome's set, which only the rebuild's graph shows. If the importer expands the set onto
the GABA and betaine nodes, either choice is sound and the simpler build decides.
""",
     """**4. Confidence.** Moderate that one statement is right. Moderate on which to keep (raised from "low to moderate"
after the importer was read): the code makes Reactome's set a node of its own, so only the Human-GEM pair puts GABA
and betaine on the step. It is a reading of code and not of a built graph; if the rebuild's graph shows the set
expanded onto the GABA and betaine nodes after all, either choice is sound and the simpler build decides.
""")

edit("""**6. For the owner beyond confirming.** (1) Reactome's licence page, `https://reactome.org/license`, is still
unread by any route; this answer leans on the export. (2) Whether the GAT1-3 double statement is to be read and
put to the owner as its own question.
""",
     """**6. For the owner beyond confirming.** (1) Reactome's licence page, `https://reactome.org/license`, is still
unread by any route; this answer leans on the export. (2) Whether the GAT1-3 double statement is to be read and
put to the owner as its own question. (3) The recommended side asks the session for a new way to leave one Reactome
reaction out of the import (engineering, once the owner says yes).
""")

# ---- No. 20 (minor: Adams; quotation)
edit("""  H+,K+ exchange". UniProt P54707 lists both activities. So the removal does drop something real. But the 3 Na+ :
  2 K+ of UniProt's line is the class equation of the Na+/K+ ATPase (RHEA:18353, EC 7.2.2.13); neither paper
  UniProt cites for it measures a ratio for ATP12A (Grishin 1998 above; Adams et al. 2001, PMID 11341842, abstract:
  ATPase activity and inhibitor sensitivity, no ratio). So (iii)'s ratio is borrowed, not measured.
""",
     """  H+,K+ exchange". UniProt P54707 lists both activities. So the removal may drop something real; the second paper
  UniProt cites does not agree that it does. Adams et al. 2001 (PMID 11341842, abstract; the same human complex
  in insect-cell membranes): assays of the ouabain-sensitive ATPase activity "revealed inhibitory effects of Na(+)",
  the enzyme is a "K(+)-dependent ATPase sensitive to ouabain, SCH 28080, and Na(+)", and "It differs from
  Na,K-ATPase in cation dependence". Sodium inhibiting the enzyme's activity does not fit sodium being an ion it pumps, though the abstract reports
  no transport measurement. So
  the sodium mode has one source for (ion fluxes in HEK 293 cells) and one against (ATPase activity in insect-cell
  membranes); the two differ in preparation and in what was measured, and the disagreement is recorded, not settled
  here. And the 3 Na+ : 2 K+ of UniProt's line is the class equation of the Na+/K+ ATPase (RHEA:18353, EC
  7.2.2.13); neither paper measures a ratio for ATP12A. So (iii)'s mode is disputed and its ratio is borrowed, not
  measured, which strengthens (i).
""")

edit("""- *In a human brain cell it is absent.* UniProt's tissue line for ATP12A: "Expressed in airway epithelial cells
  (at protein level). Found in skin and kidney. Detected in prostate basal cells". On the held base graph ATP12A""",
     """- *In a human brain cell it is absent.* UniProt's tissue line for ATP12A: "Expressed in airway epithelial cells
  (at protein level) (PubMed:29391451). Found in skin and kidney. Detected in prostate basal cells (at protein
  level)". On the held base graph ATP12A""")

edit("""  carries ATP12A's sodium mode by one gene-rule row and no new reaction id. It rests on the same single paper for
  the mode and the same borrowed ratio, so it is an option and not a recommendation.
""",
     """  carries ATP12A's sodium mode by one gene-rule row and no new reaction id. It rests on the same single paper for
  the mode, against Adams 2001, and on the same borrowed ratio, so it is an option and not a recommendation, and a
  weaker one than the first version of this answer made it.
""")

edit("""**5. Moot or conditional.** Not moot (group 1, and MAR08892 a changed reaction). The MAR05429 route depends on
U1 only in that it is upstream's later form; it can equally be proposed on Grishin 1998 alone.
""",
     """**5. Moot or conditional.** Not moot (group 1, and MAR08892 a changed reaction). The MAR05429 route depends on
U1 in that it is upstream's later form; proposed apart from 1177 it would rest on Grishin 1998 alone, with Adams
2001 against it.
""")

# ---- summary
edit("""| 10 | L1 | A narrowed (b): add 5-HTP, L-DOPA and choline for step (3), not tyrosine or tryptophan, not the quinones; if a listed option is wanted, (b). `NEVER_CURRENCY_NAMES` itself unchanged. Adds MAR07634 and MAR08441, both already read | moderate |""",
     """| 10 | L1 | A narrowed (b): add 5-HTP, L-DOPA and choline for step (3), not tyrosine or tryptophan, not the quinones; if a listed option is wanted, (b). Choline is in by distance from the transmitter though its name, like tyrosine's, brings in unrelated chemistry (MAR08441). L1 changes nothing in `NEVER_CURRENCY_NAMES` (No. 11 proposes one name for it). Adds MAR07634 and MAR08441, both already read | moderate |""")

edit("""| 11 | unlabelled (beta-alanine) | Yes, it belongs on the transmitter list by taurine's test; changes nothing step (3) reads (only MAR00087, already R110) | moderate |""",
     """| 11 | unlabelled (beta-alanine) | Yes, it belongs on the transmitter list (`NEVER_CURRENCY_NAMES`) by taurine's test; changes nothing step (3) reads (only MAR00087, already R110) | moderate |""")

edit("""| 14 | R8 | MAR00052 keep removed; MAR07634 restore corrected as `5-HTP[c] <=> 5-HTP[e]`, no ATP, gene owed; failing that (iii-a) delete; not (iii-b) | high / moderate |""",
     """| 14 | R8 | MAR00052 (group 2) keep removed; MAR07634 restore corrected as an exchange, `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`, no ATP, gene owed; second choice the plain `5-HTP[c] <=> 5-HTP[e]` (pull request 1177's form, leans on U1, simplifies an obligatory exchanger); failing both (iii-a) delete; not (iii-b). Held before the rebuild by finding F1, not by No. 1 | high / low to moderate |""")

edit("""| 16 | R10 | Option (i): 3 Na+ : 2 Cl- : 1 betaine, MAR09603 stays removed; inward only | moderate to high |""",
     """| 16 | R10 | Option (i): 3 Na+ : 2 Cl- : 1 betaine, MAR09603 stays removed; inward only | moderate (a little below No. 15: no human measurement for betaine) |""")

edit("""| 17 | R9, R10 (addition) | One statement of the step: keep the Human-GEM pair, leave Reactome 352029 out; conditional on the rebuild's graph; the same pattern exists for GAT1-3 and is reported, not answered | moderate / low to moderate |""",
     """| 17 | R9, R10 (addition) | One statement of the step: keep the Human-GEM pair, leave Reactome 352029 out (the importer makes Reactome's ligand set its own node, not GABA or betaine; leaving 352029 out needs new engineering); conditional on the rebuild's graph; the same pattern exists for GAT1-3 and is reported, not answered | moderate / moderate |""")

edit("""| 20 | R16 | MAR01444 keep removed (option (i)), (iii) optional later through MAR05429's gene rule; MAR08892 adopt, proton exported | moderate / high |""",
     """| 20 | R16 | MAR01444 keep removed (option (i)); the sodium mode has one source for and one against; (iii) optional later through MAR05429's gene rule (1177's form); MAR08892 adopt, proton exported | moderate / high |""")

for old, new in edits:
    count = text.count(old)
    if count != 1:
        sys.exit(f"anchor occurs {count} times: {old[:90]!r}")
    text = text.replace(old, new)
open(path, "w", encoding="utf-8").write(text)
print(f"{len(edits)} edits applied")
