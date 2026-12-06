# Is "the primary coupling is at least as strong as the secondary" true by definition? (decision 9.80; Fable pass, 6 December 2026)

Status: a record of a research pass, on Fable (Fable 5.2, `claude-fable-5-2`), with its verification by a second Fable
pass the same day and the verifier's corrections applied (section 0.3), and with the findings of a verification of
this record, also on Fable the same day, applied (section 0.4). The owner asked on 6 December 2026, about
option (a) of decision 9.80: 'what exactly do you mean by "outweigh primary coupling"? i thought the primary coupling
was by definition option a physiologically but you're saying that's a numerical choice'. Nothing here is built or
ruled: `docs/open_decisions.md`, `configs/admitted_receptor_g_alpha_coupling.csv` and the code are not edited, and
sections 5 and 6 are a reading for the owner to check, not a decision. Working log:
`primary_coupling_definition_2026-12-06.progress.md` beside this file. Saved pages:
`data/raw/public_pages/fable_2026-12-06/primary_coupling_9_80/` in the main checkout, which the repository does not
track (`coupling_pages/` for the pass, `verify80_pages/` for the verifier, `coupling_xlsx/` for the workbook,
`coupling_tools/` and `vtools80/` for the two passes' scripts). Each page read with `experiments/read_public_page.py`
has its address, time and SHA-256 in a `.json` file beside it. The full text of Inoue 2019 from the PubMed connector
(`coupling_pages/inoue2019/PMC6773469_fulltext_pubmed_connector.txt`), the `*.plain.txt` files derived from saved
pages and the workbook's copy in `coupling_xlsx/` are saved without such a file. The quotations marked "abstract
only" or "abstract (PubMed)" (section 3, and the Inoue 2019 abstract sentence of section 2.2, which is not in the saved
Inoue copy) were read in the PubMed connector and have no saved copy. No source refused the reader. No page text
addressed to an AI assistant was found. No number here was measured on a graph build.

Every quotation is verbatim, with the quotation marks and the subscript markup of the copy it was read in (`_x_` in
the PubMed connector's text, `<sub>` in GtoPdb's API records, a space before a subscript in Europe PMC's XML once its
tags are removed). "Abstract only" and "full text" say what was held. Bibliography keys are those of
`docs/references.bib`; the 18 entries for works the repository did not hold are added there in the commit that lands this
record (the pass's draft `.bib` was kept in scratch and is not committed).

## 0. Summary

### 0.1 What the repository holds

`configs/admitted_receptor_g_alpha_coupling.csv` (worktree `land-1204`, 6 December 2026): ADRB2 (GtoPdb target 29) Gs
primary, Gi/o secondary; ADORA1 (target 18) Gi/o primary, Gs and Gq/11 secondary; PTGER4 (target 343) Gs primary, Gi/o
secondary. The roles are GtoPdb's primary and secondary transducer labels. Option (a) of decision 9.80 is to "constrain
the secondary gain to at most the primary one" (row 9.80, `docs/open_decisions.md`).

### 0.2 Findings

1. **GtoPdb defines "primary" by physiological role, not by a measured strength.** Its help page: "the mechanism that
   used as the principal signalling activity in order to regulate established physiological function". No measure,
   threshold, cell type or species is named, and "secondary" is not defined as weaker. (Section 1.)
2. **GproteinDb uses the word in a second sense, a rank by measured strength inside one dataset**, which is not the
   label the repository's table carries. (Section 2.)
3. **GtoPdb's labels agree with the measured rank in most pairs, not all.** A family GtoPdb calls secondary is measured
   above the family it calls primary in 8 of 57 pairs (Bouvier), 3 of 53 (Martemyanov), 1 of 13 (Lambert) and 2 of 6
   (Inoue NanoBiT-G); without HRH2, whose sheet row the project corrected under decision 9.79, 7 of 57, 2 of 53 and
   0 of 13, with 2 of 6 unchanged. One of these pairs is a Gs with Gi/o pair: PTGER4 in Inoue NanoBiT-G. (Section 2.3.)
4. **In native cardiomyocytes the beta2 receptor's Gi arm cancels the functional effect of its Gs arm**, to an extent
   that depends on cell state, time and agonist. This rests on abstracts only. A reversal of the cAMP sign in a native
   cell is not shown by anything held. (Section 3.)
5. **The reading**: the claim is not true by definition as a statement about strength; it is true by construction only
   for GproteinDb's own rank; it holds in most measured pairs. (Sections 5 and 6.)

### 0.3 The verifier's corrections and where each is applied

The verifier's report (`verify_9_80.md`, copied whole into the working log, part B) supported the pass's findings with
six corrections. Each is applied here:

| | Correction | Applied in |
|---|---|---|
| V1 | PTGER4 in Inoue NanoBiT-G is an exception to "keeps the cAMP sign that every source gives as primary" | section 4.3, last paragraph; section 6, point 1 |
| V2 | Devic 2001's abstract supports a biphasic rate effect whose later decrease involves a pertussis-toxin-sensitive G protein; not a fall below baseline, not Gi by name, not native receptor levels | section 3.3; section 3.6; section 5, last row |
| V3 | "Measured in transfected HEK293 cells" is confirmed from held text only for Bouvier (Avet 2022) and Inoue 2019 | section 2.2, last paragraph; section 5, second row |
| V4 | The secondary-above-primary counts are given with and without HRH2 | section 0.2, point 3; section 2.3; section 5, third row; section 6, point 1 |
| V5 | Hauser 2022's Gs with Gi/o sentence is scoped to class A receptors and couplings supported by two datasets | section 2.3, last paragraph; section 5, third row |
| V6 | "As judged by curators" is the pass's inference, not the help page's wording | section 1.1 |

### 0.4 The findings of the verification of this record and where each is applied

A further Fable pass checked this record against the saved copies on 6 December 2026 (`verify_9_80.md` as that pass
left it; summarised in the working log, part D). It withdrew nothing and made seven findings on the record. Each was
confirmed against the saved copies and is applied:

| | Finding | Applied in |
|---|---|---|
| W1 | Inoue 2019's abstract sentence names HEK293 cells for the TGF-alpha shedding assay only; the cell system of the NanoBiT-G dataset, the Inoue dataset in the counts, is not stated in it. This narrows correction V3 | section 2.2, last paragraph; section 5, second row; section 6, point 2; section 7 |
| W2 | Four quotations differed from their saved copies in quotation marks or subscript markup, not in words | section 1.3 (Hauser 2022, Kim 2020); section 2.2 (Inoue 2019); section 4.1 (the API strings); the paragraph above section 0 |
| W3 | Not every saved file has its address, time and SHA-256 beside it, and the abstract-only quotations have no saved copy | the Status paragraph |
| W4 | Kim 2020's gloss cites GtoPdb's 2018 paper and Inoue 2019, so it is not independent of Inoue's | section 1.3; section 5, fourth row |
| W5 | The sentences quoted in section 1.2 do not state curation, on which the inference of section 1.1 rests | section 1.1 |
| W6 | "more so where Gi proteins are increased" was a comparison of degree the abstracts do not make | section 5, last row |
| W7 | A comma before the last alternative of a list | section 6, point 3 |

## 1. GtoPdb and NC-IUPHAR: what "primary" means

### 1.1 The definition, on GtoPdb's public help page

`https://www.guidetopharmacology.org/helpPage.jsp`, read 6 December 2026 19:43 UTC with
`experiments/read_public_page.py`; HTTP 200 without a login; 167,867 bytes; SHA-256
`3c9f7318e9265b68186abe96c84a6311bcdf65cdd7714cf0d9fc34ce2ec1ef38`; saved as `coupling_pages/3c9f7318e9265b68.html`.
The page's own spelling is kept:

> "Primary/Principal Transduction - The preferred principle receptor signalling pathway or mechanism, where
> established. This is the mechanism that used as the principal signalling activity in order to regulate established
> physiological function."

> "Secondary Transduction Mechanisms - The secondary receptor signalling pathways or mechanisms, where established."

So the stated criterion is physiological relevance: the principal signalling activity behind the receptor's established
physiological function, "where established". The page names no measure (efficacy, potency, rate), no threshold, no
cell type and no species. "Secondary" is defined only as "the secondary ... pathways", that is, as not the principal
one; the page does not say weaker.

The page does not say who applies the criterion or how (correction V6). That the label is a curator's judgement from
the literature is an inference of this pass, from two statements that the database is curated and from the HRH2 case,
where the flag was contested and changed (decision 9.79). The statements: Harmar et al. 2009 (`harmar2009iuphardb`;
abstract, and the saved full text `coupling_pages/d459380e09a1f9b9.txt`), "the data are provided through manual
curation of the primary literature by a network of over 60 subcommittees of NC-IUPHAR"; Hauser et al. 2022
(`hauser2022common`; saved full text `coupling_pages/23e4e27e5b08d6da.txt`), of GtoPdb, "contains reference data from
expert curation of literature". Neither says how the primary label in particular is assigned.

### 1.2 Other curator publications give no definition

- Concise Guide to PHARMACOLOGY 2025/26: G protein-coupled receptors (`alexander2025conciseguidegpcr`, PMID 41461581,
  doi 10.1111/bph.70230; full text, Europe PMC XML of PMC13242166, `coupling_pages/aee34e1c4494b9e6.txt`): the strings
  "primary transduc", "secondary transduc" and "principal transduc" occur 0 times. The verifier adds that "Principal
  signal transduction involves ..." occurs in the adhesion-receptor comments, also without a definition, so the count
  of 0 is literal. The edition's usage, in the orexin comment: "The primary coupling of orexin receptors to G q/11
  proteins is rather speculative and based on the strong activation of phospholipase C".
- Harmar et al. 2009, IUPHAR-DB (`harmar2009iuphardb`, PMID 18948278; full text, Europe PMC XML of PMC2686540,
  `coupling_pages/d459380e09a1f9b9.txt`): only "Details of primary and secondary transduction mechanisms are given,
  listing the G proteins involved and the downstream response to receptor activation."
- The repository already records (`docs/label_source_review.md`, sections 41 and 42) that the field is a boolean
  `secondaryMechanism` on a transducer-effector record, that the 2013/14 Concise Guide's "Principal transduction" row
  was dropped from later editions and that the flag was contested once (HRH2, decision 9.79).

### 1.3 How third parties paraphrase GtoPdb's labels

These are not the curators' words, and they differ from the help page.

- Inoue et al. 2019 (`inoue2019illuminating`, PMID 31160049; full text, the author manuscript PMC6773469 through the
  PubMed connector, `coupling_pages/inoue2019/PMC6773469_fulltext_pubmed_connector.txt`): "for the majority of
  well-studied receptors, only the primary (i.e., the most prominent) coupling is known, with secondary couplings
  known only for a minority"; the information "is limited to binary (primary coupling and not stated) or tertiary
  (primary, secondary couplings, and not stated) scoring and fails to provide quantitative data"; "these databases
  have issues with mixed quality of G-protein-coupling data".
- Hauser et al. 2022 (`hauser2022common`, PMID 35302494; full text, Europe PMC XML of PMC9005189,
  `coupling_pages/23e4e27e5b08d6da.txt`): "The G protein families have been classified into ‘primary’ and ‘secondary’
  transducers without quantitative values."
- Pándy-Szekeres et al. 2022 (`pandyszekeres2022gproteindb`, PMID 34570219; full text, first through the PubMed
  connector, then Europe PMC XML of PMC8728128 saved by the verifier, `verify80_pages/802f5b3a451e7d72.txt`): "the
  qualitative (primary versus secondary) couplings in Guide to Pharmacology are instead typically supported by multiple
  literature references."
- Kim et al. 2020 (`kim2020structural`, PMID 32572026; full text, Europe PMC XML of PMC7308389,
  `coupling_pages/5d240291393ded2d.txt`), citing GtoPdb's 2018 paper and Inoue 2019 (its references 11, Harding et
  al. 2018, and 12; the former was not read and is not cited by this record): "The most prominent coupling, which shows
  the highest coupling efficiency with fast kinetics, is referred to as ‘primary coupling’. The minor coupling, which
  shows lower coupling efficiency and/or slower kinetics, is referred to as ‘secondary coupling’". This is a definition
  by efficiency, but it is the authors' own gloss, and their test of it compares two receptors on purified Gi/o ("the
  M2R coupled more efficiently to both Gi3 and GoA than the β 2 AR"), not Gs against Gi/o for one receptor in a cell.
  Because the gloss cites Inoue 2019, whose own gloss is "the most prominent", the two are not independent usages.

## 2. GPCRdb and GproteinDb: two things carry the word "primary"

### 2.1 GtoPdb's labels, carried unchanged

The `GtoPdb` sheet of `GPCR-G_protein_couplings.xlsx`; its INFO sheet reads "Couplings from the Guide to Pharmacology
database. Not imported from this tab, but directly from that database." This is what
`configs/admitted_receptor_g_alpha_coupling.csv` uses. The definition is that of section 1.

The workbook: `https://files.gpcrdb.org/GPCR-G_protein_couplings.xlsx`, read 6 December 2026 with
`experiments/read_public_page.py` (robots file allows, HTTP 200); 824,526 bytes; SHA-256
`fd3a9e4d8b7dc5f181ae791073a20d0a290cdb3bd37a4acc8554aa24aad3bac7`, equal to the copy `docs/data_sources.md` pins
(fetched 14 October 2026); saved as `coupling_pages/fd3a9e4d8b7dc5f1.txt`, with a copy under its own name in
`coupling_xlsx/`.

### 2.2 GproteinDb's own rank-1 transducer per measured dataset

Pándy-Szekeres et al. 2024 (`pandyszekeres2024gproteindb`, PMID 38000391, doi 10.1093/nar/gkad1089; full text, Europe
PMC XML of PMC10767870, `coupling_pages/6b7ecd85d5c4a2fb.txt`): "we provide: (i) a G protein family count, (ii) the
primary transducer family/subtype (marked 1′), (iii) family rank orders (1′, 2′, 3′ and 4′) and (iv) family/subtype
percent activity (relative primary transducer)." This "primary" is the top-ranked family by the dataset's own measure.

The measure differs by dataset (the workbook's `Metadata` sheet): log(Emax/EC50) for Bouvier GEMTA, Inoue NanoBiT-G,
Inoue TGF-alpha and Roth TRUPATH; "Efficacy" and "Econstitutive" for Lambert RGB-GDP; "Activation rate (s-1)" for
Martemyanov FreeGβγ-Nluc.

Thresholds: Hauser 2022, "we selected the E max threshold (1.4 standard deviations [SDs] above basal) that gives the
best agreement between the Bouvier and Inoue dataset", with support from two datasets as the default; GproteinDb 2024,
Inoue TGF-alpha "log(Emax/EC 50 ) ≥ 7.0" and Lambert "a cutoff of 0.009 (defined by outlier identification with a
false discovery rate of 1%)". Inoue 2019 itself: "an E_max_/EC_50_ value was normalized by the maximum E_max_/EC_50_
value among the 11 Gα chimeras", giving a score the paper calls LogRAi, with "positive coupling if any member of the
subfamily scored LogRAi ≥ −1".
Avet et al. 2022 (`avet2022effector`, PMID 35302493; full text, Europe PMC XML of PMC9005190,
`coupling_pages/c1952eea3ecc678c.txt`) gives no definition of primary or secondary.

The two senses do not always coincide. GproteinDb 2024: "The primary G protein family is the same for 54 (68%) of 79
GPCR – primary transducer family pairs reported for 66 shared GPCRs in the GtoPdb, Bouvier GEMTA and Martemyanov
FreeGβγ-Nluc datasets ... The GtoPdb and Bouvier GEMTA datasets – focusing on E max and EC 50 – have a larger
agreement, 85% with each other than to the kinetics-based dataset, (Martemyanov FreeGβγ-Nluc) (77% and 71%,
respectively)." The same paper says that a mean log(Emax/EC50) across datasets "may not be meaningful as the
underlying biosensors differ substantially".

The preparation (correction V3, narrowed by finding W1). That a dataset was measured on receptors and G proteins
expressed in HEK293 cells is confirmed from held text for Bouvier GEMTA and for Inoue 2019's TGF-alpha shedding assay;
for Inoue NanoBiT-G, the Inoue dataset that carries a GproteinDb rank and enters the counts of section 2.3, it is not
stated in so many words in what was held. Bouvier GEMTA, Avet 2022: "when using heterologously expressed GPCRs and
G proteins, some of the responses could result from favorable stoichiometries that may not exist under physiological
conditions. It follows that such profiling represents the coupling possibilities of a given GPCR and not necessarily
the coupling that will be observed in all cell types", and HEK293 cells "endogenously expressed Gα i1 , Gα i2 ,
Gα 12 , Gα 13 , Gα q , Gα 11 , Gα 14 , and Gαs but not Gα oA , Gα oB , Gα z , and Gα 15"
(the spacing is the XML's). Inoue 2019, abstract (PubMed): "a
transforming growth factor-α (TGF-α) shedding response in HEK293 cells lacking endogenous G_q/11_ and G_12/13_
proteins, and complemented G-protein-coupling profiles through a NanoBiT-G-protein dissociation assay". That sentence
names the cells for the shedding assay only. In the saved full text, the methods paragraph headed "NanoBiT-G-protein
dissociation assay" names no cell line; the general transfection paragraph reads "Typically, HEK293 cells were seeded
in a 6-well culture plate", and one NanoBiT experiment on designer receptors is described as "expressed together with
NanoBiT-G_12_ (in combination with Sm-Gγ_t1_) in the parental HEK293 cells". So HEK293 cells are the likely system of
the NanoBiT-G dataset, which is this record's inference and not the paper's statement. GproteinDb 2024's text does not
state the cell system for its datasets as a whole, and the papers behind
the Martemyanov, Lambert and Roth datasets were not read, so their preparation is not established here. Hauser 2022
states the general limit: "large-scale information about what G proteins and GPCRs couple physiologically is not
available" and "Future studies would be needed to profile the couplings of natively expressed GPCRs and G proteins
across different cell types."

### 2.3 The pass's count on the workbook

Not a published figure: a count by the pass (`coupling_tools/analyse_xlsx.py`), reproduced independently by the
verifier (`vtools80/recount.py`) with the same receptor lists, and rerun on the saved workbook when this record was
assembled.

For receptors with a GtoPdb primary and a dataset rank-1 family, the dataset's rank-1 family is GtoPdb's primary in 80
of 98 (Bouvier), 106 of 113 (Martemyanov), 24 of 27 (Lambert), 3 of 4 (Roth) and 1 of 8 (Inoue NanoBiT-G).

A family GtoPdb calls secondary measured above the family GtoPdb calls primary, with and without HRH2 (correction V4):

| Dataset | Pairs with secondary above primary | Receptors | Without HRH2 | Ties (counted as not above) |
|---|---|---|---|---|
| Bouvier GEMTA | 8 of 57 | CLTR1, C5AR1, HRH2, 5HT2C, GHSR, ADORA1, GPR39, FFAR2 | 7 of 57 | 9 |
| Martemyanov FreeGβγ-Nluc | 3 of 53 | ADORA2B, HRH2, GRM5 | 2 of 53 | 8 |
| Lambert RGB-GDP | 1 of 13 | HRH2 | 0 of 13 | 2 |
| Inoue NanoBiT-G | 2 of 6 | PTGER1, PTGER4 | 2 of 6 | 0 |
| Roth TRUPATH | 0 of 3 | | 0 of 3 | 0 |

HRH2 accounts for 3 of the 14 pairs. They come from the sheet's HRH2 row (primary Gq/11, secondary Gs), which the
project already treats as wrong: decision 9.79 closed with Gs primary and the repository's table holds that. The
without-HRH2 counts are the verifier's and keep the denominators; HRH2 is one pair in each of the three datasets, so
with its pair also taken out of the denominators they are 7 of 56, 2 of 52 and 0 of 12.

Which families the 14 pairs involve, from the recount's output: one is a Gs with Gi/o pair, PTGER4 in Inoue NanoBiT-G
(Gi/o 7.79 above Gs 7.11). The other 13 have Gq/11 or G12/13 on one side (for example ADORA1 in Bouvier is Gq/11 6.61
above Gi/o 6.20, and the three HRH2 pairs are Gs above Gq/11).

Limits of the count: each G-protein family is read by a different sensor, so a comparison of magnitudes across families
inside one dataset is itself method-dependent; a 0 can mean below the cut-off; a tie (both 0, or equal) is counted as
not above.

For Gs against Gi/o, Hauser 2022: "The G s and G i/o families have an inverse correlation in all of the overall,
coupling/noncoupling, and activation level comparisons (darkest red in Figure 5A and C–D ). This means that G s and
G i/o rarely co-couple to GPCRs and, when they do, they do so with a large difference in their strength of
activation." The scope of that sentence is the figure's (correction V5); its legend reads "( A, C–D ) All G protein
couplings are for class A GPCRs and supported by two datasets (Bouvier or Inoue group or Guide to Pharmacology)". The
sentence does not name the cell system.

## 3. Can a secondary coupling dominate in a native cell?

Every paper in this section was held as an abstract only, read through the PubMed connector by the pass and read
again there by the verifier. Sections 3.1 to 3.5 give what each abstract says; 3.6 says what they show together.

### 3.1 The "switch" in HEK293 cells, and its contest

- Daaka, Luttrell and Lefkowitz 1997 (`daaka1997switching`, PMID 9363896, doi 10.1038/36362). HEK293 cells, readout
  MAP kinase: "although most of the actions of the prototype beta2-adrenergic receptor are mediated through Gs
  proteins and the cyclic-AMP-dependent protein kinase (PKA) system, beta-adrenergic receptors can also couple to Gi
  proteins"; "a mechanism previously shown to mediate uncoupling of the beta2-adrenergic receptor from Gs and thus
  heterologous desensitization (PKA-mediated receptor phosphorylation), also serves to 'switch' coupling of this
  receptor from Gs to Gi and initiate a new set of signalling events."
- Contested: Friedman, Babu and Clark 2002 (`friedman2002beta2`, PMID 12391272, doi 10.1124/mol.62.5.1094), HEK293:
  "Pertussis toxin pretreatment caused only a weak inhibition of epinephrine activation of ERK1/2 in the HEK293
  (7-16%) and no inhibition in the PKA(-) cells"; "the dominant mechanism of beta(2)AR activation of ERK1/2 does not
  require PKA phosphorylation of the beta(2)AR, receptor internalization or switching from activation of G(s) to
  G(i)".
- Lynch et al. 2005 (`lynch2005rnasilencing`, PMID 16030021, doi 10.1074/jbc.M414316200), which supported the switch,
  carries the article type "Retracted Publication" in PubMed and is not used; nothing is asserted from it.

### 3.2 Native ventricular myocytes

Xiao et al. 1999 (`xiao1999coupling`, PMID 9915773, doi 10.1161/01.res.84.1.43), mouse ventricular myocytes, wild type
and a line overexpressing the human receptor: "beta2AR stimulation was also ineffective in increasing contractility in
WT myocytes. Pertussis toxin (PTX) treatment fully rescued the ICa, [Ca2+]i, and contractile responses to beta2AR
agonists in both WT and TG4 cells"; "beta2ARs in murine cardiac myocytes couple to concurrent Gs and Gi signaling,
resulting in null inotropic response, unless the Gi signaling is inhibited". The same abstract: "The PTX-rescued
murine cardiac beta2AR response is mediated by cAMP-dependent mechanisms".

### 3.3 Neonatal myocytes from knockout mice (correction V2)

Devic, Xiang, Gould and Kobilka 2001 (`devic2001beta`, PMID 11502890; no DOI in the PubMed record), spontaneous
contraction rate of neonatal myocyte cultures from wild-type and receptor-knockout mice: "stimulation of the beta(2)AR
in beta(1)AR-KO myocytes results in a biphasic effect on contraction rate with an initial increase in rate that does
not require PKA, followed by a decrease in rate that involves coupling to a pertussis toxin sensitive G protein."

What the abstract supports is a biphasic effect on rate: an increase, then a decrease that involves a
pertussis-toxin-sensitive G protein. It does not say that the rate falls below baseline, it does not name Gi and it
does not say that the receptors are at native levels (the cultures are from beta1-knockout mice). The pass's report
had "in one preparation later reverses" and "receptors at native levels"; both went beyond the abstract and are
withdrawn here.

### 3.4 Dependence on G-protein abundance and on the ligand

- Xiao et al. 2003 (`xiao2003enhanced`, PMID 12975249, doi 10.1161/01.CIR.0000087595.17277.73), cardiomyocytes from
  failing spontaneously hypertensive rat hearts: "G(i) proteins and the beta2/beta1 ratio were increased. Disruption
  of G(i) signaling by pertussis toxin (PTX) enabled beta2- but not beta1-AR to induce a full positive inotropic
  response in SHR myocytes"; "fenoterol, another beta2-AR agonist, induced a full positive inotropic effect in SHR
  myocytes even in the absence of PTX." The verifier's note: an association in failing myocytes, plus a difference
  between agonists.
- Woo et al. 2015 (`woo2015biased`, PMID 25298054, doi 10.1111/bph.12965), a review by the same group, which GtoPdb
  cites for the beta2 secondary record: "β2-adrenoceptor-Gi signalling negates the stimulatory effect of the Gs
  signalling on cardiomyocyte contraction and further exacerbates cardiodepression."
- Tong et al. 2005 (`tong2005role`, PMID 15802488, doi 10.1096/fj.04-3067fje), perfused mouse heart: "The Gi inhibitor
  pertussis toxin blocked the ISO-induced improvement in postischemic LVDP and infarct size"; "These data show an
  important role for beta2-AR in cardioprotection and support the novel hypothesis that preconditioning involves
  switching of beta2-AR coupling from Gs to Gi."

### 3.5 GtoPdb's own references for the secondary couplings

- Beta2, native smooth muscle: Li, De Godoy and Rattan 2004 (`li2004role`, PMID 14711933,
  doi 10.1124/jpet.103.060145), rat internal anal sphincter: "beta(2)-AR activates both G(s)alpha and
  G(i/o)alpha-protein subunits and induces relaxation in the rat IAS via both cAMP/cGMP pathways."
- ADORA1: Cordeaux, Ijzerman and Hill 2004 (`cordeaux2004coupling`, PMID 15302686, doi 10.1038/sj.bjp.0705925), CHO
  cells expressing the human receptor, with Gs read in pertussis-toxin-treated cells: "CHA (N(6)-cyclohexyladenosine)
  activated Gi, Gs and Gq, but was more efficacious than CPA in activating Gs"; one analogue "was a full agonist,
  relative to CPA, at Gi and Gs". A transfected system, and the Gs arm is seen after Gi is removed.
- PTGER4: Fujino, Xu and Regan 2003 (`fujino2003prostaglandin`, PMID 12566441, doi 10.1074/jbc.M212665200), the first
  of GtoPdb's four references for the Gi/o record. Its abstract reports "phosphorylation of the extracellular
  signal-regulated kinases (ERKs) through a PI3K-dependent mechanism" by EP4 and not EP2 receptors, and does not name
  Gi. The other three references were not read.

### 3.6 What the abstracts show and do not show

Shown: in native cardiomyocytes the beta2 receptor's Gi arm cancels the functional effect of its Gs arm on
contractility ("null inotropic response", Xiao 1999; "negates", Woo 2015), and in neonatal cultures a later decrease in
contraction rate involves a pertussis-toxin-sensitive G protein (Devic 2001, within the limits of section 3.3). How far
this goes depends on the cell's state (Gi proteins increased in failing myocytes, Xiao 2003), on time (biphasic, Devic
2001) and on the agonist (fenoterol, Xiao 2003).

Not shown, in anything held: a beta2 agonist lowering cAMP or cyclase activity in a native cell. The readouts are
contraction, calcium current and rate, and the 1999 abstract says the response rescued by pertussis toxin "is mediated
by cAMP-dependent mechanisms". Decision 9.80's flip is a sign flip of the cyclase and cAMP response, which is a
stronger statement than these abstracts support. This is an absence statement resting on abstracts, as the verifier
notes. The original HEK293 "switch" (Daaka 1997) is contested (Friedman 2002).

## 4. ADRB2, ADORA1 and PTGER4: what each source lists

### 4.1 GtoPdb, live

GtoPdb REST API, 6 December 2026 19:43 UTC, HTTP 200, with the owner's key through the proxy (the exception of 28
October 2026); saved as `coupling_pages/6b6da47162d3c1a4.txt` (target 29), `c3a1c0dd5dd43799.txt` (target 18) and
`429f0f527b69005d.txt` (target 343). `secondaryMechanism` false is primary. Strings in quotation marks are the
records' own, with their `<sub>` markup; family names outside quotation marks are written plainly. The reference
numbers are the PubMed identifiers GtoPdb's records carry; apart from those cited in section 3, the works behind them
were not read and are not cited by this record.

| Receptor | GtoPdb primary | GtoPdb secondary | Matches the repository's table |
|---|---|---|---|
| ADRB2 (target 29) | Gs family, "Adenylyl cyclase stimulation" (refs 14711933, 9716378, 6143332, 12106601) | Gi/Go family, "Adenylyl cyclase inhibition, Guanylate cyclase stimulation" (refs 14711933, 25298054) | yes |
| ADORA1 (target 18) | Gi/Go family, "Adenylyl cyclase inhibition" (refs 7798201, 15302686) | "G<sub>s</sub> family, G<sub>q</sub>/G<sub>11</sub> family", "Adenylyl cyclase stimulation, Phospholipase C stimulation" (ref 15302686) | yes |
| PTGER4 (target 343) | Gs family, "Adenylyl cyclase stimulation" (ref 9013884) | Gi/Go family, "Other - See Comments": "A second EP<sub>4</sub> signaling pathway is PI3K dependent via G protein G<sub>i</sub> activation." (refs 12566441, 15855407, 22002714, 22012553) | yes |

GPCRdb's GtoPdb sheet agrees on all three roles. Its beta2 secondary row is an older copy: effector "Guanylate cyclase
stimulation" only, reference 14711933 only.

### 4.2 GPCRdb's measured datasets

Family value and rank-1 family, from the workbook of section 2.1; 0 means no coupling above the cut-off. The verifier
reproduced the values.

| Receptor | Bouvier GEMTA, log(Emax/EC50) | Martemyanov, activation rate | Lambert, efficacy | Other |
|---|---|---|---|---|
| ADRB2 | Gs 8.20, Gi/o 0, Gq/11 6.31; rank 1 Gs | Gs 2.11, Gi/o 0, Gq/11 0.23; rank 1 Gs | Gs 0.087, Gi/o 0.049 (56% of Gs), Gq/11 0.022; rank 1 Gs | Roth TRUPATH: Gs 6.77, Gi/o 6.63, Gq/11 8.48 (G15); rank 1 **Gq/11** |
| ADORA1 | Gs 0, Gi/o 6.20, Gq/11 6.61, G12/13 4.92; rank 1 **Gq/11** | Gi/o 5.39, Gq/11 0.70; rank 1 Gi/o | Gi/o 0.055 only; rank 1 Gi/o | Inoue TGF-alpha chimeras (not imported by GproteinDb): Go 6.77, Gi1 5.88, Gs 4.46 |
| PTGER4 | Gs 10.47, Gi/o 8.90, Gq/11 8.68, G12/13 8.67; rank 1 Gs | Gs 1.73, Gi/o 0.10; rank 1 Gs | not tested | Inoue NanoBiT-G: Gs 7.11, Gi/o 7.79, G12/13 8.64; rank 1 **G12/13**. Inoue TGF-alpha chimeras: Gs 8.67, Gi1 8.36 |

### 4.3 Reading the two tables together

The dataset's rank-1 family is GtoPdb's primary for ADRB2 in three of four datasets, for ADORA1 in two of three and for
PTGER4 in two of three.

For the Gs against Gi/o comparison that sets the cAMP sign: in no dataset is ADRB2's Gi/o above its Gs. ADORA1's Gs is
below its Gi/o wherever both were measured. PTGER4's Gi/o is above its Gs in one dataset, Inoue NanoBiT-G (7.79
against 7.11, with G12/13 ranked first), and below it in two (Bouvier, Martemyanov) and in the Inoue TGF-alpha
chimeras. So the statement that every source gives the same cAMP sign as primary holds for ADRB2 and ADORA1, and for
PTGER4 it holds for GtoPdb and every measured dataset except Inoue NanoBiT-G (correction V1).

## 5. The reading, source by source

Claim under test: "a receptor's secondary coupling is at most as strong as its primary coupling".

| Source and its definition | Is the claim true by definition, in most cases or not implied? |
|---|---|
| GtoPdb (the source of `transducer_role`): primary is "the principal signalling activity in order to regulate established physiological function" | **Not true by definition as a statement about strength.** True by definition only in the sense that the secondary pathway is not the principal physiological one. The definition names no strength measure, cell or species. |
| GproteinDb's own rank 1 ("1′") per dataset | **True by construction, inside one dataset**: 1′ is the top-ranked family by that dataset's measure. But this is not the label the table uses, and the rank is specific to the assay (68% three-way agreement on the primary family). The rank is measured on expressed receptors in HEK293 cells in the one ranked dataset for which the preparation was confirmed (Bouvier, by Avet 2022). Inoue 2019's abstract confirms HEK293 cells for its TGF-alpha shedding assay; for Inoue NanoBiT-G the cell system is not stated in the text quoted (section 2.2); for Martemyanov, Lambert and Roth it was not checked. |
| GtoPdb's labels checked against the measured datasets | **True in most pairs, not all**: the GtoPdb-secondary family is measured above the GtoPdb-primary one in 8 of 57 pairs (Bouvier), 3 of 53 (Martemyanov), 1 of 13 (Lambert) and 2 of 6 (Inoue NanoBiT-G); without HRH2, 7 of 57, 2 of 53, 0 of 13 and 2 of 6. For Gs with Gi/o, "a large difference in their strength of activation" (Hauser 2022, for class A receptors and couplings supported by two datasets). None of ADRB2's four datasets puts Gi/o above Gs; one of PTGER4's three does. |
| Third-party glosses (Inoue 2019, "the most prominent"; Kim 2020, "the highest coupling efficiency with fast kinetics") | The claim is how these authors read the labels, so the owner's understanding matches a usage in the literature; these are paraphrases, not GtoPdb's criterion. The two are not independent: Kim 2020's gloss cites Inoue 2019 and GtoPdb's 2018 paper (section 1.3). |
| Native-cell physiology (section 3, abstracts only) | **Not implied for the net effect in every cell and state**: beta2's Gi arm cancels the Gs-driven contractile response in cardiomyocytes, also in failing rat myocytes where Gi proteins are increased and differently by agonist, and a later decrease in contraction rate involves a pertussis-toxin-sensitive G protein. Not shown: a reversal of the cAMP sign. |

## 6. What this means for option (a) under "the version closest to physiology is used"

This section is the pass's reading, for the owner to check. It is not a decision and proposes no row.

1. The owner's statement is right about the label's intent and about a common usage. GtoPdb's primary is the pathway
   behind the receptor's established physiological function, and the measured datasets put the GtoPdb-secondary
   family at or below the GtoPdb-primary one in most pairs: 49 of 57 (Bouvier), 50 of 53 (Martemyanov), 12 of 13
   (Lambert) and 4 of 6 (Inoue NanoBiT-G) by the pass's count; without HRH2's three pairs, 50 of 57, 51 of 53 and 13
   of 13. On that reading, a `couples_secondary` gain of at most the `couples_primary` gain encodes the central
   tendency of the annotation. For the three receptors 9.80 names it keeps the cAMP sign that GtoPdb gives as primary,
   which every measured dataset of section 4 also gives, with one exception: PTGER4 in Inoue NanoBiT-G, where Gi/o is
   above Gs.
2. It is not true "by definition" in the strict sense that would make the constraint free of any physiological cost.
   GtoPdb's definition is about physiological role, not coupling strength. The measured rank is not from native
   cells where its preparation was confirmed (Bouvier; section 2.2). One gain per relation is shared by all receptors,
   and the roles are fixed per receptor, not per cell class, while the abstracts of section 3 say the balance for beta2
   moves with cell state, G-protein abundance, time and agonist. Under option (a) the model could not represent,
   through the coupling gains, a cell class in which a secondary arm outweighs a primary one. Whether that case exists
   as a cAMP sign reversal, as opposed to cancellation of a downstream response, could not be established from what was
   held.
3. So, as the pass reads the project's rule: option (a) can be recorded as the physiological version for the typical
   receptor, on GtoPdb's definition plus the measured agreement, with the exceptions named (the pairs of section 2.3;
   PTGER4 in Inoue NanoBiT-G; beta2 in cardiomyocytes), and not as true by definition. If the owner takes it as
   physiological, the record would cite the help-page definition and the counts. If the owner takes the cardiomyocyte
   evidence as a case the model must be able to represent, options (b) or (c) or a treatment per cell class are what
   would carry it. That choice is the owner's.
4. A point that may bear on the choice: the claim compares coupling strengths, but what the gain ratio decides in the
   model is the sign at the cyclase after each G alpha's in-degree divisor (decisions 9.80 and 9.86). A physiological
   ordering of coupling strengths does not by itself fix the ordering of the two effective inputs at the cyclase.

## 7. Gaps

- Section 3 rests on abstracts only (Daaka 1997, Friedman 2002, Xiao 1999 and 2003, Devic 2001, Tong 2005, Woo 2015,
  Li 2004, Cordeaux 2004, Fujino 2003). Woo 2015 and Cordeaux 2004 have PMC copies (PMC4667850, PMC1575922) that were
  not read. Devic 2001's full text would settle the three points of section 3.3.
- GtoPdb's definition rests on one source, the help page. The NC-IUPHAR nomenclature reviews in Pharmacological Reviews
  were not searched for a second statement; the detailed target pages are behind the website login and were not read.
  Who applies the criterion is not stated on the page (section 1.1).
- Inoue 2019's per-receptor values were read from GPCRdb's workbook, not from the paper's Table S1.
- The preparation of the Martemyanov, Lambert and Roth datasets was not read from their papers (section 2.2). The
  cell system of Inoue's NanoBiT-G dataset is not stated in the methods paragraph of the saved full text; HEK293 cells
  are inferred from the paper's general transfection paragraph.
- No search was made for native-cell evidence on ADORA1 or PTGER4 beyond GtoPdb's own references, and three of
  PTGER4's four references were not read.
- Hauser 2022's Gs with Gi/o sentence covers class A receptors only (section 2.3).
