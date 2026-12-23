# G alpha into PLC beta (decision 9.178): full-text and second-source pass, 23 December 2026

A research worker session on Fable (`claude-fable-5-2`), 23 December 2026, working from a read-only clone at
origin/main `f54ccf5`. It follows the first pass of 14 December
(`docs/records/2026-12/g_protein_plc_beta_edges_2026-12-14.md` and the 27-row table beside it). Nothing in the
repository is changed; no CSV is edited. Every grade below is a proposal for the owner, not a ruling.

## 0. What this pass could and could not read (read this first)

**The main owed item is not met: the full text of Hepler et al. 1993 (PMID 8314796) was not read.** Three routes
were tried and none gave it:

- PubMed Central: the PubMed connector's ID converter returns no PMC ID for PMID 8314796 (nor for any other of the
  1991 to 1994 Journal of Biological Chemistry papers of the first pass).
- Consensus full text: answered "no full text: open access, but Consensus holds no text for it" for Hepler 1993
  and also for Park 1993, Jhon 1993, Lee 1994, Wu 1992, Smrcka and Sternweis 1993, Boyer 1994 and Boyer 1992.
- Europe PMC through `experiments/read_public_page.py`: **the agent proxy refused the host `www.ebi.ac.uk`**
  ("403 Forbidden (agent proxy: no rule or network setting allows this host)"). Per the brief I stopped there and
  requested no other host. `jbc.org` was not requested; `docs/label_source_review.md` (line 3707) already records
  that its robots file refuses automated readers.

So the 12 Gi/o rows and the GNAS row that rest on Hepler still rest on **its abstract**, which I re-read on the
PubMed record today and which reads as the 14 December pass quoted it. I cannot quote a per-isoform sentence from
its Results, say which concentrations were used, or say whether any condition gave a response. The abstract's own
words on the isoforms are in section 2.

**Full texts I did read myself** (tool and extent stated; "OCR" means the text came from a scanned copy and its
Greek letters are garbled, which I show as returned):

| source | route | extent read |
|---|---|---|
| Jiang, Wu and Simon 1994, PMID 8125982, DOI 10.1016/S0021-9258(17)37328-3 | Consensus full text, OCR | 12,315 characters; begins mid-Introduction, so the opening is missing; Methods, Results and Discussion present; no figures |
| Wu, Katz and Simon 1993, PMID 8389480, DOI 10.1073/pnas.90.11.5297 | Consensus full text, OCR | whole paper, 26,453 characters, with figure legends; no figure images |
| Brands et al. 2024, PMID 39227390, PMC11372221, DOI 10.1038/s41467-024-51991-6 | PubMed connector, PMC text | text obtained whole (79,682 characters); I read the sentences matching G protein and PLC beta terms, not every line |
| Falzone and MacKinnon 2023, PMID 37172014, PMC10194004, DOI 10.1073/pnas.2301121120 | PubMed connector, PMC text | obtained whole; matching sentences read |
| Falzone and MacKinnon 2023, PMID 37991948, PMC10691244, DOI 10.1073/pnas.2315011120 | PubMed connector, PMC text | obtained whole; matching sentences read |
| Fisher, Senarath et al. 2026, eLife, DOI 10.7554/eLife.110382.3 | Consensus, passages only | 6 passages |
| Falzone, Banerjee and MacKinnon 2026, PNAS, DOI 10.1073/pnas.2603275123 | Consensus, passages only | 5 passages |
| Phan et al. 2022, J Biol Chem, DOI 10.1016/j.jbc.2022.102134 | Consensus, passages only | 5 passages |
| Harden et al. 2011, Chem Rev, DOI 10.1021/cr200209p (review) | Consensus, passages only | 5 passages |

The last three publications postdate or sit outside what I can vouch for from memory; I report only what the tool
returned. PMIDs for Fisher 2026, Falzone 2026, Phan 2022 and Harden 2011 were not looked up.

**Abstract only, read today on the PubMed record** (full text not open by any route tried): Hepler 1993; Boyer et
al. 1994 (PMID 8300614); Boyer, Waldo and Harden 1992 (PMID 1460039); Ushio-Fukai et al. 1998 (PMID 9677408);
Blayney, Gapper and Newby 1996 (PMID 8799575); Litosch 1996 (PMID 8870665); Filtz, Paterson and Harden 1996
(PMID 8940109); Koch et al. 1994 (PMID 8119963); Zhu and Birnbaumer 1996 (PMID 8610126); Rebres et al. 2011
(PMID 21036901); Pfeil et al. 2020 (PMID 33202251); Macrez et al. 1997 (PMID 9287322); and the first pass's Jhon
1993, Lee 1994, Wu 1992, Park 1993, Katz 1992, Camps 1992, Smrcka and Sternweis 1993. PMC holds scanned copies of
Zhu and Birnbaumer (PMC39718), Blayney (PMC1909526), Litosch (PMC1217751) and Wu 1993 (PMC46703), and a copy of
Rebres (PMC3020779) and of Lyon and Tesmer 2013 (PMC3781385), but the connector returned an empty text for each.

**Asserted by another document, not read by me:** Kuhn et al. 1996 (PMID 8961278), which decision 9.20 and
`docs/label_source_review.md` quote from the owner's supplied PDF.

## 1. Result in one table

Statuses are the 14 December record's. "2nd source" asks whether a source independent of the first (another
laboratory) now bears on the pair.

| pair | 14 Dec grade | grade after this pass | 2nd source? |
|---|---|---|---|
| GNAQ, GNA11 into PLCB1 | supported | supported | yes: Boyer 1994 (purified, another lab), abstract |
| GNAQ, GNA11 into PLCB2 | supported | supported | yes: Wu, Katz and Simon 1993 (transfected), full text read |
| GNAQ, GNA11 into PLCB3 | supported | supported | Hepler and Jhon as before; nothing new that names the gene |
| GNAQ into PLCB4 | supported | supported | Jiang full text confirms; Phan 2022 adds a purified positive control (passage read) |
| GNA11 into PLCB4 | weakly sourced | weakly sourced | no; Jiang full text confirms G alpha 11 was in the experiment |
| GNAI1, GNAI2, GNAI3, GNAO1 into PLCB1 | contradicted | contradicted | **yes: Boyer 1994, purified, another lab, names all four**, abstract |
| GNAI1, GNAI2, GNAI3, GNAO1 into PLCB2 | contradicted | contradicted | class-level only: Wu 1993 full text says "members of the Gi class" without naming genes |
| GNAI1, GNAI2 into PLCB3 | contradicted | contradicted | weak: Blayney 1996, one antibody to "G alpha i1/alpha i2", membranes, abstract |
| GNAI3, GNAO1 into PLCB3 | contradicted | contradicted | no; Hepler's abstract alone |
| GNAI2 into PLCB4 | contradicted | contradicted | no; Jiang full text confirms the negative |
| GNAI1, GNAI3, GNAO1 into PLCB4 | unsourced | unsourced | no source found tests them |
| GNAS into PLCB1 | contradicted | contradicted | indirect only (Brands 2024; Kuhn 1996 per the repo) |
| **GNA12 into PLCB1** | unsourced | **weakly sourced (proposed)** | one source: Ushio-Fukai 1998, native cells, abstract |
| **GNA13 into PLCB1** | unsourced | **contradicted (proposed)** | one source: Ushio-Fukai 1998, native cells, abstract |

**Two of 27 pairs change grade, both on one abstract.** Totals if the proposals are taken: 7 supported, 2 weakly
sourced, 15 contradicted, 3 unsourced. Of the 16 Gi/o rows: still 13 contradicted and 3 unsourced, and still no
positive for a Gi/o alpha subunit on any PLC beta isozyme in anything read.

## 2. Hepler et al. 1993, verified as far as the abstract goes

PMID 8314796; J Biol Chem 268(19):14367-75; DOI 10.1016/S0021-9258(19)85249-3. Preparation: recombinant G alpha
subunits purified from Sf9 cells, purified PLC isozymes (purified, reconstituted). **Abstract only.**

The sentences of the abstract that bear on each isoform, exactly:

- beta 1, beta 2, beta 3, Gq and G11: "Activated rGq alpha and rG11 alpha each stimulated all three isoforms of
  purified PLC-beta with the rank order of potency PLC-beta 1 = PLC-beta 3 > or = PLC-beta 2; both alpha subunits
  also stimulated PLC-beta 1 and PLC-beta 3 to a much greater extent (10-fold) than they did PLC-beta 2."
- delta 1 and gamma 1: "In contrast, activated rGq alpha and rG11 alpha failed to stimulate either PLC-delta 1 or
  PLC-gamma 1."
- Gi/o, Gs, Gz on every isoform tested: "Recombinant Gi alpha 1, Gi alpha 2, Gi alpha 3, Go alpha (A), Gs alpha,
  and Gz alpha all failed to stimulate any of the isoforms of PLC."
- beta gamma: "Purified brain beta gamma subunits also stimulated the three isoforms of PLC-beta."

What the 14 December pass said of it is correct. Three limits stand, none of which the abstract resolves: (a) the
negative for the Gi/o subunits is one sentence covering all isoforms together, with no per-isoform statement;
(b) PLC beta 4 was not among the isoforms (the abstract names beta 1, beta 2, beta 3, delta 1 and gamma 1), so
Hepler says nothing on any PLCB4 row; (c) the Go form is "Go alpha (A)" only. The 14 December record's count of
"about tenfold less" for beta 2 is the abstract's "(10-fold)".

## 3. One entry per pair

Each entry: grade; sentences with PMID or DOI; preparation; second source; difference from 14 December.
"(abstract)" marks a sentence from an abstract; "(full text)" one I read in the body of the paper.

### Gq/11 into PLC beta (8 pairs)

**1. GNAQ into PLCB1: supported.** Hepler 1993 sentence above (abstract; purified). Boyer et al. 1994, PMID
8300614, DOI 10.1016/S0021-9258(17)42015-1 (abstract; purified recombinant subunits reconstituted with purified
bovine brain PLC beta 1 in phospholipid vesicles): "Turkey erythrocyte G alpha 11 and recombinant G alpha 11 and
G alpha q obtained after expression in Sf9 cells activated both bovine brain PLC-beta 1 and turkey erythrocyte
PLC-beta." Wu 1993 (full text, OCR; transfected COS-7) restates the group's earlier result: "members of the Gq
class of a subunits including Gaq, Gall, Gal4, and Gal6 were all found to activate the PLC (81 isoform".
Second source: yes, Boyer 1994 is a different laboratory from Hepler's. No change of grade.

**2. GNA11 into PLCB1: supported.** Same sentences as entry 1; Boyer 1994 names recombinant G alpha 11 and the
native turkey protein. Second source: yes. No change.

**3. GNAQ into PLCB2: supported.** Hepler 1993 (abstract; purified; beta 2 the weakly activated one). Wu, Katz and
Simon 1993, PMID 8389480 (full text, OCR; transfected COS-7): "In similar cotransfection assays with cDNA encoding
PLC P2 (Fig. 1B) Gq a-subunit recombinant proteins were also found to activate PLC (2." and, legend of Fig. 1B,
"COS-7 cells were cotransfected with cDNA (0.5 ,g per well) encoding Gaq (aq), Gall (all), Gal4 (al4), Ga16 (al6),
or ,-galactosidase (LacZ) and cDNA (0.5 /kg per well) encoding PLC (2 (P2) or LacZ." Jhon 1993 (abstract) as
before. Second source: yes, and one of them now read in full. No change.

**4. GNA11 into PLCB2: supported.** As entry 3; the Fig. 1B legend names "Gall (all)". No change.

**5. GNAQ into PLCB3: supported.** Hepler 1993 and Jhon 1993 (abstracts; purified). Phan 2022, DOI
10.1016/j.jbc.2022.102134 (passage of full text; partially purified proteins on vesicles), in passing: "PLCβ3 was
not activated by purified XLαs but was activated by Gαq in the same assay." Falzone and MacKinnon 2023, PMID
37991948 (full text; purified, planar bilayer): "The apparent equilibrium constant for binding is ~120 nM, and
maximal activation is ~35-fold greater than the basal (i.e., in the absence of Gα_q_) catalytic rate." Second
source: yes. No change.

**6. GNA11 into PLCB3: supported.** Hepler 1993 and Jhon 1993 (abstracts). Nothing new names G alpha 11 on PLC
beta 3; Smrcka and Sternweis 1993 uses the alpha q/11 mixture and still carries no row. No change.

**7. GNAQ into PLCB4: supported.** Jiang, Wu and Simon 1994, PMID 8125982 (full text, OCR; transfected COS-7):
"Our results indicate that the a subunits of the Gq class can activate PLC p4 (Fig. 3A )." with the legend
"COS-7 cells were co-transfected with cDNA (0.5 pg/well) encoding PLC 134 ( P 4 ) and cDNA (0.5 pglwell) encoding
@galactosidase (LacZ), Gaq, Gall, Ga14, Ga15, Ga16, Gai2, or transducin ( a t )." Lee 1994 (abstract; purified)
as before. Phan 2022 (passage; partially purified): "Direct activation of PLCβ4 by Gαq was tested as a positive
control (Fig.2C)." Second source: yes. No change. Not resolved: whether Lee's "alpha subunit of Gq" was a
recombinant single gene product or a brain q/11 preparation; its full text was not open.

**8. GNA11 into PLCB4: weakly sourced.** Jiang 1994 alone (sentences of entry 7; "Gall" is in the Fig. 3A legend,
so G alpha 11 was tested, which the abstract already said). The authors' own limit on the assay, full text:
"Since it is very difficult to control the expression level of each transfected component in this assay, we cannot
make precise quantitative comparisons among the Ga subunits with regard to their ability to activate PLC."
Second source: none found. Peng et al. 1997 (PMID 9050893, abstract) co-localises G alpha 11 and PLC beta 4 in rod
outer segments and calls the Gq family "known to activate PLCbeta4"; that is an assertion, not a test. No change.

### Gi/o into PLC beta (16 pairs)

The purified negatives for PLCB1 now have two laboratories. Boyer et al. 1994, PMID 8300614 (abstract; purified
recombinant subunits, purified bovine brain PLC beta 1, phospholipid vesicles): "In contrast, under the same assay
conditions, recombinant G alpha i1, G alpha i2, G alpha i3, and G alpha o were without effect on either type of
PLC." The two types are "purified bovine brain PLC-beta 1 or turkey erythrocyte PLC-beta". Its conclusion: "The
data suggest that pertussis toxin-sensitive activation of PLC is mediated by the beta gamma-subunits of
G-proteins acting on specific phospholipase C isoenzymes."

**9. GNAI1 into PLCB1: contradicted.** Hepler 1993 Gi/o sentence (section 2; abstract; purified) and Boyer 1994
sentence above (abstract; purified). Second source: yes. Differs from 14 December only in no longer being a
one-source row.

**10. GNAI2 into PLCB1: contradicted.** As entry 9. Second source: yes.

**11. GNAI3 into PLCB1: contradicted.** As entry 9. Second source: yes.

**12. GNAO1 into PLCB1: contradicted.** Hepler 1993 ("Go alpha (A)"), Boyer 1994 ("G alpha o", form not given in
the abstract) and Wu 1992 (abstract; transfected and membranes), three sources. Boyer, Waldo and Harden 1992,
PMID 1460039 (abstract; purified, turkey erythrocyte enzyme): "G alpha o had no effect on the catalytic activity
of phospholipase C." That enzyme is avian, so it supports and carries no row.

**13. GNAI1 into PLCB2: contradicted.** Hepler 1993 (abstract; purified), one gene-naming source. Wu, Katz and
Simon 1993 (full text, OCR; transfected COS-7): "In cotransfection experiments with PLC P2 and members of the G;
class of a-subunit proteins, there was no apparent activation of PLC (2." The text names no member and shows no
data for it, so under the no-analogy rule it supports the class and carries no gene's row.

**14. GNAI2 into PLCB2: contradicted.** As entry 13. Slepak, Katz and Simon 1995, PMID 7876152 (abstract;
transfected COS-7) has wild-type G alpha i2 *inhibit* beta gamma stimulation of PLC beta 2 by binding the dimer:
"the inhibitory effect of wild-type G alpha i2, which could be reversed upon activation of the cotransfected
muscarinic M2 receptor, presumably by release of beta gamma from the G protein heterotrimer". That is a second,
indirect source for no activation by G alpha i2 here.

**15. GNAI3 into PLCB2: contradicted.** As entry 13. One gene-naming source.

**16. GNAO1 into PLCB2: contradicted.** As entry 13 (Wu 1993's sentence says "Gi class"; whether Go was in it is
not stated). One gene-naming source.

**17. GNAI1 into PLCB3: contradicted.** Hepler 1993 (abstract; purified). Blayney, Gapper and Newby 1996, PMID
8799575, DOI 10.1111/j.1476-5381.1996.tb15499.x (abstract; pig aortic smooth muscle, partially resolved soluble
PLC beta 3 reconstituted with plasma membranes, native proteins): "Antibodies to G alpha i1/alpha i2 had no
effect." One antibody for two gene products, in a crude system; a weak second source.

**18. GNAI2 into PLCB3: contradicted.** As entry 17.

**19. GNAI3 into PLCB3: contradicted.** Hepler 1993 alone. No second source found.

**20. GNAO1 into PLCB3: contradicted.** Hepler 1993 alone. No second source found.

**21. GNAI1 into PLCB4: unsourced.** Nothing found tests it. Hepler did not test beta 4; Jiang tested Gi2 only.

**22. GNAI2 into PLCB4: contradicted.** Jiang, Wu and Simon 1994 (full text, OCR; transfected COS-7): "No
apparent activation of PLC p4 could be observed in the similar co-transfection experiments using Goli2 or
transducin together with PLC p4 (Fig. 3.4)." ("Goli2" is the scan's rendering of G alpha i2; the legend has
"Gai2".) One source; no purified test found. No change.

**23. GNAI3 into PLCB4: unsourced.** Nothing found tests it.

**24. GNAO1 into PLCB4: unsourced.** Nothing found tests it.

For entries 21, 23 and 24, Blayney 1996 (abstract) reports on PLC beta 4 only at the level of the toxin: "when
plasma membranes were preincubated with pertussis toxin to inhibit the activity of G-protein subunits G alpha
i/alpha o the activities of PLC beta 2, beta 3 and beta 4 were stimulated". No gene is named and the direction is
inhibition (section 4), so it carries no row.

### Gs and G12/13 into PLCB1 (3 pairs)

**25. GNAS into PLCB1: contradicted.** Hepler 1993 Gi/o sentence, which includes "Gs alpha" (abstract; purified):
the one direct source. Indirect, read in full text: Brands et al. 2024, PMID 39227390 (HEK293 lines with PLCB1 to
PLCB4 deleted and one isoform re-expressed; transfected): "These results provide compelling evidence that PLCβ1
and β4 exclusively support a uniform cAMP-driven Ca^2+^ release mechanism, while PLCβ2 enables Ca^2+^ regulation
by a Gs-dependent but cAMP-independent pathway only." and, as the field's prior view, "the latter of which
activate PLCβ2 and PLCβ3 only, but not by active Gα_s_, Gs-derived Gβγ or Gα_i_ proteins". Their own finding puts
the Gs route on the dimer and on beta 2 and beta 3: "we pin down Gs-derived Gβγ as driver of a PLCβ2/3-mediated
cytosolic Ca2+ release module" (abstract). Asserted by the repository and not read by me: Kuhn et al. 1996, PMID
8961278, "overexpression of α12 or αs did not enhance histamine-stimulated phospholipase C activation" (decision
9.20's quotation; COS-7, endogenous PLC, so no isozyme is named). Second direct source: none. No change.
One thing the owner may want to know: the GNAS locus has a second product. Phan 2022 (passage): "XLαs increased
PLCβ4 enzymatic activity in a concentration-dependent manner (Fig.2B)." and "Purified Gαs did not activate PLCβ4
(Fig.2D)." with the authors' caveat "the preparation of XLαs is impure". That is PLC beta 4, not beta 1, and the
graph has no GNAS into PLCB4 edge in the slice.

**26. GNA12 into PLCB1: weakly sourced (proposed; was unsourced).** Ushio-Fukai et al. 1998, PMID 9677408, DOI
10.1074/jbc.273.31.19772 (abstract; cultured rat vascular smooth muscle cells, native proteins, antibodies
introduced by electroporation): "Ang II-stimulated inositol trisphosphate (IP3) formation measured at 15 s, which
corresponds to the peak response, was significantly inhibited by electroporation of antibodies against
PLC-beta1, but not by anti-PLC-gamma and -delta antibodies. Electroporation of anti-Galphaq/11 and -Galpha12
antibodies also showed significant inhibition of the Ang II-induced IP3 generation at 15 s, while anti-Galphai and
Galpha13 antibodies were ineffective." and "the initial AT1 receptor-PLC-beta1 coupling is mediated by
Galphaq/11beta gamma and Galpha12 beta gamma". Reasons this is weak and not supported: one source, abstract only;
the evidence is loss of a receptor response after an antibody, which shows G12 is needed for the coupling and
not that its alpha subunit acts on the enzyme; the same abstract has a beta gamma scavenger cut the response, so
the dimer may be the actor. Against it, asserted by the repository: Kuhn 1996's alpha 12 negative (entry 25). The
status vocabulary has no name for "one native-cell positive"; I used the nearest. **Differs from 14 December.**

**27. GNA13 into PLCB1: contradicted (proposed; was unsourced).** Ushio-Fukai 1998, the sentence of entry 26:
"anti-Galphai and Galpha13 antibodies were ineffective" on the PLC beta 1-mediated response (abstract; native
cells). One source, one receptor, one cell type; a negative of the same indirect kind as entry 26's positive.
Macrez et al. 1997, PMID 9287322 (abstract; rat portal vein myocytes) has G13 carry the same receptor's signal to
calcium channels through its dimer, which is a different effector and carries no row. **Differs from 14
December.** If the owner holds that an antibody experiment in one cell type cannot contradict, the row stays
unsourced.

## 4. What the full texts say about the Gi/o route

**Read in full text, every source places the Gi/o route to PLC beta on the beta gamma dimer; none gives a
positive for a Gi/o alpha subunit.** The 14 December reading holds, with four additions.

1. *Stated as the route, in papers read in full.* Falzone and MacKinnon 2023 (PMID 37172014): "There are four
   PLCβs (1–4) in humans: PLCβ4 is activated by Gα_q,_ and PLCβ1–3 are activated by both Gα_q_ and Gβγ." and "Upon
   activation of a Gα_i_-coupled receptor, GTP is exchanged for GDP in the Gα_i_ subunit and free Gβγ is released
   to bind PLCβ, which increases the concentration of PLCβ at the membrane and orients the active site for
   catalysis." Jiang 1994 (full text, OCR): "Only PLC p2 but not PLC p l or PLC 84 can be activated by Gpy in
   co-transfection assays (151, whereas purified PLC p2 and PLC p3 as well as PLC 81 to a much less extent can be
   activated by GPy in reconstitution assays (16)(17)(18)33)." and "these two assay systems are rather consistent
   in showing that PLC p4 could not be activated by GPy (34)." Fisher 2026 (passage): "PLCβ2, PLCβ3, and to a
   lesser extent PLCβ1, are also stimulated by binding of Gβγ heterodimers, released by Gi-coupled receptors
   (1, 2)." and "explain why Gβγ does not activate PLCβ4 (43, 44)". So: beta 3 and beta 2 chiefly, beta 1 weakly,
   beta 4 not, as the first pass had it. These are introductory or discussion statements in those papers, not their
   own Gi alpha experiments.
2. *Receptor-level evidence that it is the dimer* (abstracts): Koch et al. 1994, PMID 8119963 (transfected COS-7):
   "Phosphoinositol hydrolysis in response to activation of receptors that stimulate phospholipase C via Gi beta
   gamma (alpha 2-adrenergic and M2-muscarinic cholinergic receptors) was markedly inhibited by the coexpressed
   beta ARK1 polypeptide, whereas that mediated by Gq alpha subunits (alpha 1-adrenergic and M1-muscarinic
   cholinergic receptors) was unaffected." Rebres et al. 2011, PMID 21036901 (native macrophages and NIH-3T3):
   synergy "could not be reconstituted by human PLCβ3 with a mutation of the Y box, which disrupted activation by
   Gβγ". This is the native-tissue evidence the first pass listed as owed, at abstract level.
3. *New and unsettled: whether the dimer route needs active Gq.* Pfeil et al. 2020, PMID 33202251 (abstract;
   living cells): "the Gα_i_-Gβγ-PLCβ-Ca^2+^ signaling module is entirely dependent on the presence of active
   Gα_q_." Brands 2024 (full text): "neither Gi- nor Gs-Gβγ-Ca^2+^ signaling modules act as stand-alone entities
   but only as part of a Gq-dominated PLCβ-dependent network." Against it, Falzone 2026 (passage; mouse macrophage
   line, endogenous proteins): "C5a-dependent Ca2+ transients are intact upon FR and YM treatment, demonstrating
   that Gαq is not required for Gαi-dependent PLCβ activation in macrophages". If the graph carries the dimer
   route, whether it is conditional on Gq is a modelling question the literature does not settle.
4. *A dissent on the sign in membranes* (abstracts only). Blayney 1996: "Activation of pertussis sensitive
   G-protein by GTP analogues results in inhibition of PLC beta 3 activity from liberated G-protein beta gamma
   subunits." Litosch 1996, PMID 8870665 (rat liver membranes with bovine brain PLC beta 1): "Low concentrations
   of beta gamma subunits inhibited PLC- beta 1 activity. Inhibition was followed by reversal to basal activity
   and onset of stimulation as the beta gamma concentration was increased." Two crude-membrane reports against
   the purified-protein consensus; I record them and do not weigh them.

One meeting abstract (Fisher et al. 2022, FASEB J, DOI 10.1096/fasebj.2022.36.s1.r3949; not peer-reviewed full
paper, abstract only) proposes that one Gβγ–PLCβ3 conformation "is compatible with simultaneous binding of Gαi".
That is a structural hypothesis about scaffolding, not activation by the alpha subunit.

## 5. Where this reading differs from the 14 December pass

- GNA12 into PLCB1 and GNA13 into PLCB1 gain a source and a proposed grade each (entries 26, 27).
- The four Gi/o rows into PLCB1 are no longer one-source rows: Boyer 1994 is a second purified source from
  another laboratory. The first pass did not have it.
- "Every source read is purified protein, membranes or transfected cells" (its section 7) no longer holds:
  Ushio-Fukai 1998, Rebres 2011, Blayney 1996 and Falzone 2026 are native cells or tissue, the first three at
  abstract level.
- Its section 4 is confirmed, with the Gq-dependence question and the membrane dissent added.
- Nothing in the 14 December table was found wrong. Jiang's and Wu 1993's full texts say what their abstracts say.

## 6. Left for the owner, and still owed by a session

For the owner (the 14 December record's section 6 questions stand; these are added or sharpened):

1. Do the 13 contradicted Gi/o edges go, stay with a status, or give way to a beta gamma route? Nothing read
   offers a reason to keep them as alpha-subunit activations.
2. Whether an antibody result in one native cell type may set a grade (entries 26 and 27), and what the status
   is called.
3. The three unsourced Gi/o edges into PLCB4: no test exists in anything found, and beta 4 is the isoform the
   dimer does not activate either.
4. If a dimer route is modelled, whether it is conditional on Gq (section 4, point 3).

Still owed by a session:

- **Hepler 1993's full text.** It needs either the owner's PDF, as for Kuhn 1996, or the host `www.ebi.ac.uk`
  allowed for this session's network (and even then Europe PMC may hold only the abstract).
- The full texts of Boyer 1994 and Ushio-Fukai 1998, since three of this pass's additions rest on their abstracts.
- The mechanical checks of this file's quotations and any `references.bib` entries; none was written.
- The check round, and the v5 pairs out of GNA14 and GNA15 and the G beta and G gamma edges, untouched here.

## 7. Attribution

Abstracts and PMC full texts were retrieved from PubMed and PubMed Central through the PubMed connector; other
full texts and passages through Consensus. DOIs as links for the works quoted:
[Hepler 1993](https://doi.org/10.1016/S0021-9258(19)85249-3),
[Boyer 1994](https://doi.org/10.1016/S0021-9258(17)42015-1),
[Jiang 1994](https://doi.org/10.1016/S0021-9258(17)37328-3),
[Wu 1993](https://doi.org/10.1073/pnas.90.11.5297),
[Ushio-Fukai 1998](https://doi.org/10.1074/jbc.273.31.19772),
[Blayney 1996](https://doi.org/10.1111/j.1476-5381.1996.tb15499.x),
[Litosch 1996](https://doi.org/10.1042/bj3190173),
[Slepak 1995](https://doi.org/10.1074/jbc.270.8.4037),
[Macrez 1997](https://doi.org/10.1074/jbc.272.37.23180),
[Peng 1997](https://doi.org/10.1073/pnas.94.5.1995),
[Rebres 2011](https://doi.org/10.1074/jbc.M110.198200),
[Pfeil 2020](https://doi.org/10.1016/j.molcel.2020.10.027),
[Brands 2024](https://doi.org/10.1038/s41467-024-51991-6),
[Falzone 2023a](https://doi.org/10.1073/pnas.2301121120),
[Falzone 2023b](https://doi.org/10.1073/pnas.2315011120),
[Falzone 2026](https://doi.org/10.1073/pnas.2603275123),
[Fisher 2026](https://doi.org/10.7554/eLife.110382.3),
[Phan 2022](https://doi.org/10.1016/j.jbc.2022.102134),
[Harden 2011](https://doi.org/10.1021/cr200209p),
[Zhu and Birnbaumer 1996](https://doi.org/10.1073/pnas.93.7.2827),
[Filtz 1996](https://doi.org/10.1074/jbc.271.49.31121).
PubMed gives no DOI for Koch 1994 (PMID 8119963), Boyer 1992 (PMID 1460039) or Kuhn 1996 (PMID 8961278).
