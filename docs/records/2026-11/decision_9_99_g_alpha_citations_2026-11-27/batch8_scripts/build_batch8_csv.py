"""Build batch8.csv for the decision 9.99 pass (27 November 2026, Fable 5.2).

Holds every verdict of the pass. One output line per table row and citation. Reads the committed
configs/admitted_receptor_g_alpha_coupling.csv (argv[1]) and writes argv[2]; prints counts.

Verdict vocabulary (the brief's): supports; supports the family but not the gene; does not support;
not about this receptor; unread (reason). Convention, the same as batches 4 and 6: "effector only" in a note
means the paper shows the family's canonical effector response (cyclase inhibition or stimulation, inositol
phosphates) and neither names nor tests a G protein; a calcium rise or a reporter alone is not counted as
identifying a family unless the paper itself attributes it to the family with a toxin control.
"""
import collections
import csv
import sys

S = "supports"
F = "supports the family but not the gene"
N = "does not support"
X = "not about this receptor"
AB = "PubMed abstract (PubMed connector, 27 Nov 2026)"
NS = "not stated"
P = {}


def add(rec, pmid, where, held, **fam):
    P[(rec, pmid)] = dict(where=where, held=held, fam=fam)


def e(v, q, system=NS, sp=NS, dens=NS, note="", genes=None):
    return dict(v=v, q=q, sys=system, sp=sp, dens=dens, note=note, genes=genes or {})


# ------------------------------------------------------------ ADORA2A (Gs primary; Gq/11 secondary)
q = ("The A2aAR couples via Gs to adenylyl cyclase stimulation while the A1AR couples to Gi to inhibit adenylyl cyclase. To determine regions of the A2aAR that selectively couple to Gs, chimeric A1/A2aARs were expressed in "
     "Chinese hamster ovary cells and ligand binding and adenylyl cyclase activity analyzed.")
add("ADORA2A", "8995267", AB, "abstract",
    **{"Gs": e(F, q, "heterologous", "receptor species not stated in the abstract (MeSH: Dogs, Humans); CHO cells", NS,
               "Olah 1997. Adenylyl cyclase stimulation by wild-type and chimeric receptors; Gs is named, no G alpha is measured. Nothing on Golf (GNAL): GtoPdb's comment credits Golf in striatum to its reference id 735, not in the table."),
       "Gq/11": e(N, q, "heterologous", "receptor species not stated in the abstract (MeSH: Dogs, Humans); CHO cells", NS,
                  "Olah 1997 is GtoPdb's Gs reference. The abstract is about Gs-selective domains only and reports no phospholipase C, inositol phosphate or Gq/11 result. GtoPdb's one Gq/11 reference is 15306230 "
                  "(Fresco 2004, rat tail artery), not in the table. Abstract only; full text not attempted (a 'does not support' on the abstract).")})

# ------------------------------------------------------------ ADRB3 (Gs primary; Gi/o secondary)
q = ("The NE-induced effect on 2-deoxy-D-glucose uptake was mediated by adenylyl cyclase and cAMP because responses were inhibited by the adenylyl cyclase inhibitor 2',5'-dideoxyadenosine and the protein kinase A inhibitor "
     "4-cyano-3-methylisoquinoline. Cholera toxin and 8-bromoadenosine cAMP were both able to increase 2-deoxy-D-glucose uptake.")
add("ADRB3", "14551227", AB, "abstract",
    **{"Gs": e(F, q, "native", "mouse (brown adipocytes in primary culture)", NS, "Chernogubova 2004. Effector only plus cholera-toxin mimicry; no G alpha measured. Receptor identified by agonist pharmacology (BRL 37344, CL 316243, CGP 12177)."),
       "Gi/o": e(N, q, "native", "mouse (brown adipocytes in primary culture)", NS,
                 "Chernogubova 2004 is GtoPdb's Gs reference. The abstract reports no pertussis toxin experiment and no Gi; it says 'Involvement of other adrenergic signaling pathways (alpha1-and alpha2-adrenergic receptors) were excluded.' "
                 "None of GtoPdb's seven Gi/o references (22654837, 22674024, 23388888, 14711933, 10433503, 10498836, 10974023) is in the table. Abstract only.")})
q = ("The present studies were undertaken to explore the relationship between the levels of HSL protein and mRNA expressions and the lipolytic capacity. ... Basal and maximal lipolysis induced by catecholamines, an adenylyl cyclase "
     "activator forskolin, and a cyclic AMP analogue dibutyryl cAMP were 50% lower in LL- in comparison with HL-fat cells")
nl = ("Large 1998, hormone-sensitive lipase expression in human subcutaneous fat cells. The abstract and MeSH name no beta3-adrenoceptor (MeSH has Isoproterenol); no receptor coupling is studied. "
      "Abstract only: the publisher DOI returned a redirect stub, not the article.")
add("ADRB3", "9717730", AB, "abstract",
    **{"Gs": e(X, q, "native", "human (abdominal subcutaneous adipocytes)", NS, nl), "Gi/o": e(X, q, "native", "human (abdominal subcutaneous adipocytes)", NS, nl)})
TITLE = "b3-adrenergic regulation of cardiac L-type Ca2+ current in human atrial myocytes."
nt = ("The table cell holds a title, not an identifier. GtoPdb reference 1029 (Skeberdis VA, Jurevicius J, Fi..., 1999, pmid null), listed under ADRB3's Gs primary mechanism only. PubMed holds no record of it; the one PubMed record by "
      "these authors on the subject is PMID 18704193 (2008), a different, later paper, not read as this citation.")
UNT = "unread (no identifier and no PubMed record: a 1999 title only)"
add("ADRB3", TITLE, "title in the table and in GtoPdb's reference list (batch8_pages/gtopdb_target_30_transduction.json)", "neither",
    **{"Gs": e(UNT, "", NS, NS, NS, nt), "Gi/o": e(UNT, "", NS, NS, NS, nt)})

# ------------------------------------------------------------ C5AR1 (Gi/o primary; Gq/11 secondary)
q = ("C5a binding to polymorphonuclear leukocyte membranes is inhibited by pertussis, but not cholera, toxin and by a variety of guanine nucleotides. ... Gel filtration studies of the detergent-solubilized receptor and receptor-C5a "
     "complexes indicate that the receptor is precoupled to G protein in the absence of ligand (C5a).")
add("C5AR1", "2123189", AB, "abstract",
    **{"Gi/o": e(F, q, "native", "human (polymorphonuclear leukocyte membranes)", NS,
                 "Siciliano 1990. Pertussis-toxin-sensitive, cholera-toxin-insensitive agonist binding; the title names Gi; no alpha subunit is identified ('a system which may allow identification of the transducing proteins')."),
       "Gq/11": e(N, q, "native", "human (polymorphonuclear leukocyte membranes)", NS,
                  "Siciliano 1990 is GtoPdb's Gi/o reference. The abstract reports only pertussis-toxin-sensitive coupling and nothing on Gq/11, G alpha 16 or phospholipase C. GtoPdb's Gq/11 reference is 7870028 "
                  "(Lee, Katz & Simon 1995, 'Multiple regions of G alpha 16 contribute to the specificity of activation by the C5a receptor'), not in the table. Abstract only.")})

# ------------------------------------------------------------ CNR2 (Gi/o primary; Gs secondary)
CNS = " GtoPdb's Gs secondary mechanism cites 9751186 (Rhee 1998, not in the table) and 12037135."
q = ("Both CB1 and CB2 receptors couple to the inhibition of cAMP accumulation that was pertussis toxin sensitive. ... Similar to results obtained for CB1 receptor, the CB2 receptor did not couple to the activation of "
     "phospholipases A2, C, or D or to the mobilization of intracellular Ca2+.")
add("CNR2", "7565624", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", "human receptor in AtT-20 (mouse) and CHO cells", NS, "Felder 1995. Pertussis-toxin-sensitive inhibition of cAMP accumulation; no alpha subunit identified."),
       "Gs": e(N, q, "heterologous", "human receptor in AtT-20 (mouse) and CHO cells", NS, "Felder 1995. Only inhibition of cAMP accumulation is reported; no stimulation." + CNS)})
q = ("CB2 receptor activation by cannabinoid agonists inhibited forskolin-induced cAMP production in a concentration-dependent and stereoselective manner but did not increase either cAMP production or Ca2+ mobilization in "
     "fura-2/acetoxymethyl ester-loaded CB2-CHO-K1 cells. The CB2 receptor-mediated inhibition of forskolin-induced cAMP production was abolished by pretreatment of the cells with 10 ng/ml pertussis toxin.")
d = "24.1 +/- 4.4 pmol/mg of protein in transiently transfected COS-M6 membranes (binding); not stated for the CB2-CHO-K1 line used for signalling"
add("CNR2", "7651369", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", "human receptor in COS-M6 and CHO-K1 cells", d, "Slipetz 1995. 'functionally coupled to inhibition of adenylyl cyclase activity via a pertussis toxin-sensitive G protein'; no alpha subunit identified."),
       "Gs": e(N, q, "heterologous", "human receptor in COS-M6 and CHO-K1 cells", d, "Slipetz 1995 argues against: agonists 'did not increase ... cAMP production'." + CNS)})
q = "Sodium and a GTP analog elicited a concentration-dependent decrease in specific binding to the CB2 receptor."
ns = "Showalter 1996, a ligand-binding study. Guanine nucleotide sensitivity of binding shows G-protein coupling in general; no family is named or tested in the abstract."
add("CNR2", "8819477", AB, "abstract",
    **{"Gi/o": e(N, q, "heterologous", "human receptor in a transfected cell line (MeSH: CHO Cells)", NS, ns), "Gs": e(N, q, "heterologous", "human receptor in a transfected cell line (MeSH: CHO Cells)", NS, ns + CNS)})
q = ("Pertussis toxin completely prevented both MAP kinase activation and Krox-24 induction, even more these responses appeared to be dependent of specific protein kinase C isoforms and independent of inhibition of adenylyl cyclase. "
     "A similar coupling of CB2 to a mitogenic pathway and to the regulation of Krox-24 expression was also observed in human promyelocytic cells HL60.")
add("CNR2", "8647116", AB, "abstract",
    **{"Gi/o": e(F, q, "both", "human (recombinant in CHO; endogenous in the HL60 cell line)", NS, "Bouaboula 1996. Pertussis-toxin-sensitive MAP kinase activation; no alpha subunit identified."),
       "Gs": e(N, q, "both", "human (recombinant in CHO; endogenous in the HL60 cell line)", NS, "Bouaboula 1996. Nothing on cAMP stimulation." + CNS)})
q = "Both hCB2 and mCB2 mediate agonist-stimulated inhibition of forskolin-induced cAMP production in CHO cell lines permanently expressing the receptors."
add("CNR2", "8679694", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", "mouse and human receptors in CHO cells (binding in COS-3)", NS, "Shire 1996. Effector only: cyclase inhibition; no toxin and no G protein in the abstract."),
       "Gs": e(N, q, "heterologous", "mouse and human receptors in CHO cells (binding in COS-3)", NS, "Shire 1996. Only inhibition of cAMP production." + CNS)})
q = "Both receptor types are coupled through G proteins to adenylyl cyclase and mitogen-activated protein kinase."
UNH = "unread (review; the abstract names no G-protein family, and the full text was blocked at the Consensus connector and the publisher DOI returned a redirect stub)"
add("CNR2", "12037135", AB, "abstract",
    **{"Gi/o": e(UNH, q, NS, NS, NS, "Howlett 2002, IUPHAR review. The abstract does not say whether the coupling to adenylyl cyclase is inhibitory or which family mediates it."),
       "Gs": e(UNH, q, NS, NS, NS, "Howlett 2002, IUPHAR review; GtoPdb cites it for the Gs secondary mechanism, so the Gs rows turn on its full text, which was not obtained. It is the only citation on the Gs rows not read as failing.")})
q = "Like hCB2 and mCB2 receptors, rCB2 activates mitogen-activated protein kinase when it is stably expressed in Chinese Hamster Ovary (CHO) cells."
nb = "Brown 2002, cloning of rat CB2. MAP kinase activation with no toxin control and no G protein named in the abstract."
add("CNR2", "12084572", AB, "abstract",
    **{"Gi/o": e(N, q, "heterologous", "rat receptor in CHO cells", NS, nb), "Gs": e(N, q, "heterologous", "rat receptor in CHO cells", NS, nb + CNS)})

# ------------------------------------------------------------ CYSLTR2 (Gq/11 primary; Gi/o secondary)
q = "The CysLT(2) receptor is responsible for the increase in intracellular Ca(2+) following exposure of HUVECs to cys-LTs and is coupled to a pertussis toxin-insensitive G(q) protein."
add("CYSLTR2", "21753081", AB, "abstract",
    **{"Gq/11": e(F, q, "native", "human (umbilical vein endothelial cells, primary culture; antagonist also characterised in transfected COS-7)", NS,
                  "Carnini 2011. 'G(q) protein' is the authors' attribution from pertussis-toxin-insensitive calcium; the abstract identifies no alpha subunit (MeSH: GTP-Binding Protein alpha Subunits, Gq-G11)."),
       "Gi/o": e(N, q, "native", "human (umbilical vein endothelial cells, primary culture)", NS,
                 "Carnini 2011 is GtoPdb's Gq/11 reference and argues against Gi/o for the calcium response in HUVECs (pertussis-toxin-insensitive). GtoPdb's Gi/o reference is 13679572 (Mellor 2003, human mast cells, 'p38 activation'), not in the table.")})
q = "The recombinant human CysLT(2) receptor was expressed in Xenopus oocytes and HEK293T cells and shown to couple to elevation of intracellular calcium when activated by LTC(4), LTD(4), or LTE(4)."
add("CYSLTR2", "10851239", AB, "abstract",
    **{"Gq/11": e(N, q, "heterologous", "human receptor in Xenopus oocytes and HEK293T cells", NS,
                  "Heise 2000, cloning paper. A calcium rise alone, with no G protein named and no toxin control in the abstract, is not counted (the batch convention). Abstract only: the publisher DOI returned a redirect stub; the full text may hold more."),
       "Gi/o": e(N, q, "heterologous", "human receptor in Xenopus oocytes and HEK293T cells", NS, "Heise 2000 is GtoPdb's Gq/11 reference. The abstract has nothing on Gi/o or pertussis toxin. Abstract only.")})

# ------------------------------------------------------------ GPR12 (Gs and Gi/o, both primary)
q = ("Heterologous expression of GPR12 in Chinese hamster ovary cells and in frog oocytes revealed a high-affinity interaction with sphingosylphosphorylcholine in the nanomolar range. Blockade of its action by pertussis toxin was taken as "
     "evidence that GPR12 is coupled to an inhibitory G-protein.")
add("GPR12", "12574419", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", "receptor species not stated in the abstract (expression studied in mouse); CHO cells and frog oocytes", NS,
                 "Ignatov 2003. Pertussis toxin blockade; no alpha subunit identified. Full text refused (PMC human check; jneurosci.org HTTP 403)."),
       "Gs": e(N, q, "heterologous", "receptor species not stated in the abstract; CHO cells and frog oocytes", NS, "Ignatov 2003. The abstract reports only the pertussis-toxin-sensitive action; nothing on cAMP stimulation or Gs.")})
q = "the GPR(3/6/12) receptors have a high constitutive activity but are further activated by S1P and/or SPC"
UNM = "unread (review; the abstract names no G-protein family for GPR12, and the full text was not attempted: an Elsevier DOI, which returned a redirect stub for the three tried)"
add("GPR12", "17078925", AB, "abstract",
    **{"Gs": e(UNM, q, NS, NS, NS, "Meyer zu Heringdorf & Jakobs 2007, review."), "Gi/o": e(UNM, q, NS, NS, NS, "Meyer zu Heringdorf & Jakobs 2007, review.")})
q = ("their expression in various cell lines results in constitutive stimulation of cAMP production. When the constitutively active GPCRs were overexpressed in rat cerebellar granule neurons in culture ... GPR12-mediated neurite outgrowth "
     "was the most prominent and was shown to depend on G(s) and cAMP-dependent protein kinase.")
add("GPR12", "17284443", AB, "abstract",
    **{"Gs": e(F, q, "heterologous", "receptor species not stated in the abstract; overexpressed in cultured rat cerebellar granule neurons and in cell lines", "not stated (overexpressed)",
               "Tanaka 2007. Gs dependence of neurite outgrowth; how Gs was tested is not in the abstract. The endogenous receptor of these neurons is GPR3, not GPR12 ('GPR3 was revealed to be enriched')."),
       "Gi/o": e(N, q, "heterologous", "overexpressed in cultured rat cerebellar granule neurons and in cell lines", "not stated (overexpressed)", "Tanaka 2007. Nothing on Gi/o in the abstract.")})
q = ("all three receptors are capable of constitutively activating inhibitory G(alpha)(i/o) proteins: (i) in the presence of pertussis toxin, gpr3-, gpr6- and gpr12-mediated stimulation of AC is enhanced; and (ii) overexpression of "
     "G(alpha)(i) significantly reduces the stimulatory action on intracellular cAMP levels. ... our data suggest that gpr3, gpr6 and gpr12 are a family of constitutively active receptors with dual coupling to G(alpha)(s) and G(alpha)(i) type of G proteins.")
add("GPR12", "12220620", AB, "abstract",
    **{"Gs": e(F, q, "heterologous", "human receptor, transient expression in HEK293 cells", "not stated (transient overexpression)",
               "Uhlenbrock 2002. 'constitutive activation of adenylate cyclase (AC) similar in amplitude to that seen with fully activated G(alpha)(s)-coupled receptors'; constitutive, no G alpha measured."),
       "Gi/o": e(F, q, "heterologous", "human receptor, transient expression in HEK293 cells", "not stated (transient overexpression)",
                 "Uhlenbrock 2002. Pertussis toxin enhancement and G alpha i overexpression (isoform not given in the abstract); the Gi evidence is with the transducer supplied in excess, the qualification row 9.99 records for HRH2.")})

# ------------------------------------------------------------ HCRTR2 (Gq/11, Gi/o, Gs; all primary in the table)
HG = " GtoPdb's HCRTR2 entry names only the Gq/G11 family as transducer; Gi and Gs appear in its comment, which ends 'the signal transduction has not been investigated in detail in native neurons'."
q = "Responses mediated by activation of both receptor subtypes with either orexin-A or -B were primarily dependent on extracellular Ca(2+), suggesting similar activation of Ca(2+) influx as we have previously shown for orexin-A and OX(1) receptors."
na = "Ammoun 2003, a peptide structure-activity study. Calcium responses only; no G protein named, no toxin, no inositol phosphate or cAMP in the abstract."
hs = "human receptors in CHO cells"
add("HCRTR2", "12606634", AB, "abstract", **{"Gq/11": e(N, q, "heterologous", hs, NS, na), "Gi/o": e(N, q, "heterologous", hs, NS, na + HG), "Gs": e(N, q, "heterologous", hs, NS, na + HG)})
q = "Wild type (WT) and EGFP-tagged human OxR constructs for both subtypes were able to induce robust inositol phosphate production in the presence of either orexin ligand."
DAL = "full text, PMC page PMC3089514 (batch8_pages/119e141d7b83e2e1.html, SHA-256 119e141d...48b3), Results, 'Inositol Phosphate Signaling'; sentence search, not read end to end"
nd = "Dalrymple 2011, an arrestin and ubiquitin study. No pertussis toxin, no cAMP and no named G protein in the text searched."
hd = "human receptors in COS-7 cells (also HEK293, HEK293FT)"
add("HCRTR2", "21378163", DAL, "full text",
    **{"Gq/11": e(F, q, "heterologous", hd, NS, "Dalrymple 2011. Effector only: inositol phosphate production in transfected COS-7 cells; no G protein named or tested."),
       "Gi/o": e(N, q, "heterologous", hd, NS, nd + HG), "Gs": e(N, q, "heterologous", hd, NS, nd + HG)})
q = ("The OXA-induced initial current was partially pertussis toxin (PTX) sensitive and partially PTX insensitive, whereas the OXA-suppressed current was PTX insensitive. These data suggest that orexin receptors couple with more than one type "
     "of G-protein, including PTX-sensitive (such as Gi/o) and PTX-insensitive (such as Gq/11) G-proteins.")
hh = "human OX1R or OX2R in HEK293A cells with GIRK1/2 (the neurons used are rat locus coeruleus and tuberomammillary cultures, receptor subtype not resolved there)"
add("HCRTR2", "12702704", AB, "abstract",
    **{"Gq/11": e(F, q, "heterologous", hh, NS, "Hoang 2003. 'such as Gq/11' is the authors' inference from pertussis-toxin insensitivity; 'through both types of orexin receptors'."),
       "Gi/o": e(F, q, "heterologous", hh, NS, "Hoang 2003. 'such as Gi/o' is the authors' inference from partial pertussis-toxin sensitivity of the GIRK current increase in transfected HEK cells; no alpha subunit identified." + HG),
       "Gs": e(N, q, "heterologous", hh, NS, "Hoang 2003. Nothing on Gs or cAMP." + HG)})
q = "Neuro-2a murine neuroblastoma and PC12 human pheochromocytoma cells were stably transfected with human OX(1) or OX(2) receptors. Activation of both receptors strongly elevated cellular inositol phosphates and Ca(2+)."
nh = "Holmqvist 2002. Nothing on cAMP, pertussis toxin, Gi/o or Gs in the abstract."
hp = "human receptors in Neuro-2a (mouse) and PC12 cells (the abstract calls PC12 'human pheochromocytoma'; PC12 is a rat line, MeSH: Rats)"
add("HCRTR2", "12208495", AB, "abstract",
    **{"Gq/11": e(F, q, "heterologous", hp, NS, "Holmqvist 2002. Effector only: inositol phosphates; no G protein named or tested."),
       "Gi/o": e(N, q, "heterologous", hp, NS, nh + HG), "Gs": e(N, q, "heterologous", hp, NS, nh + HG)})
q = ("we demonstrated the presence of CRH receptors 1alpha and 2alpha, and orexin type 2 receptor mRNA. None of the other CRH receptor variants or orexin type 1 receptor were detected. ... Using photoaffinity labeling, we determined which "
     "G proteins are coupled to the CRH and orexin receptors in fetal adrenals ... treatment with orexin A (100 nM) increased the labeling of G(s) and G(i), but not G(o) and G(q).")
hk = "human (fetal adrenal membranes; only the type 2 orexin receptor detected)"
add("HCRTR2", "11549701", AB, "abstract",
    **{"Gq/11": e(N, q, "native", hk, NS, "Karteris 2001 reports the negative for this tissue: orexin A did not increase labelling of G(q)."),
       "Gi/o": e(F, q, "native", hk, NS, "Karteris 2001. Agonist-stimulated photoaffinity labelling of G(i) in native human tissue; the abstract does not resolve Gi1, Gi2 or Gi3." + HG,
                 genes={"GNAO1": (N, "Karteris 2001 reports the negative for this gene's product: labelling of G(o) was not increased.")}),
       "Gs": e(F, q, "native", hk, NS, "Karteris 2001. Agonist-stimulated photoaffinity labelling of G(s) in native human tissue; GNAS and GNAL are not distinguished in the abstract." + HG)})
q = "Treatment of adult adrenal membranes with orexin-A increased the labeling of G(s), G(q), and, to a lesser degree, G(i), but not G(o). Stimulation with orexin-A induced cAMP and IP3 production in a dose-dependent manner."
hr = "human (adult adrenal membranes; type 2 but not type 1 orexin receptor expressed in the cortex)"
add("HCRTR2", "11600545", AB, "abstract",
    **{"Gq/11": e(F, q, "native", hr, NS, "Randeva 2001. Agonist-stimulated labelling of G(q) and IP3 production in native human tissue; q and 11 not distinguished in the abstract. The same laboratory's fetal adrenal paper (11549701) found no G(q) labelling."),
       "Gi/o": e(F, q, "native", hr, NS, "Randeva 2001. Labelling of G(i) 'to a lesser degree'." + HG, genes={"GNAO1": (N, "Randeva 2001 reports the negative for this gene's product: 'but not G(o)'.")}),
       "Gs": e(F, q, "native", hr, NS, "Randeva 2001. Labelling of G(s) and cAMP production in native human tissue; GNAS and GNAL not distinguished." + HG)})
q = "We have identified two novel neuropeptides, both derived from the same precursor by proteolytic processing, that bind and activate two closely related (previously) orphan G protein-coupled receptors."
UNS = "unread (the abstract makes no coupling statement, and the publisher DOI returned a redirect stub, not the article)"
nk = "Sakurai 1998, the discovery paper (MeSH: CHO Cells, GTP-Binding Proteins)."
add("HCRTR2", "9491897", AB, "abstract", **{"Gq/11": e(UNS, q, NS, NS, NS, nk), "Gi/o": e(UNS, q, NS, NS, NS, nk), "Gs": e(UNS, q, NS, NS, NS, nk)})
q = ("In HEK-293 cells stably over-expressing recombinant human OX2R ... Using dominant-negative G-proteins and selective inhibitors of intracellular signalling cascades, we determined that orexin-A and orexin-B induced ERK(1/2) and p38 MAPK "
     "activation through multiple G-proteins and different intracellular signalling pathways. ERK(1/2) activation involves Gq/phospholipase C (PLC)/protein kinase C (PKC), Gs/adenylyl cyclase (AC)/cAMP/protein kinase A (PKA) and Gi cascades")
ht = "human receptor stably over-expressed in HEK-293 cells"
nt2 = "Tang 2008. Dominant-negative G proteins; which alpha subunits is not in the abstract. Heterologous over-expression: the kind of evidence the ruling of 2 November 2026 holds too weak to stand alone."
add("HCRTR2", "18599270", AB, "abstract",
    **{"Gq/11": e(F, q, "heterologous", ht, "not stated ('over-expressing')", nt2), "Gi/o": e(F, q, "heterologous", ht, "not stated ('over-expressing')", nt2 + HG),
       "Gs": e(F, q, "heterologous", ht, "not stated ('over-expressing')", nt2 + HG)})

# ------------------------------------------------------------ LHCGR (Gs primary; Gq/11 secondary)
q = ("The luteinizing hormone/chorionic gonadotropin receptor is a member of the seven-transmembrane receptor family. It is coupled, presumably via Gs and Gq, to two signal pathways involving adenylyl cyclase/cAMP and phospholipase C/inositol "
     "phosphate (IP).")
hg = "rat receptor and point mutants expressed in a cell line (MeSH: Cell Line; the line is not named in the abstract)"
add("LHCGR", "8702611", AB, "abstract",
    **{"Gs": e(F, q, "heterologous", hg, NS, "Gilchrist 1996. Effector only: cAMP induction by wild-type and Lys583 mutant receptors; 'presumably via Gs'."),
       "Gq/11": e(F, q, "heterologous", hg, NS,
                  "Gilchrist 1996. Effector only, and the paper's own word is 'presumably': inositol phosphates are measured, Gq is not tested. Rat receptor. The table's other citation for this row (10493819) found that alpha q and alpha 11 "
                  "did not reproduce the response. GtoPdb's comment: 'At high receptor and/or agonist concentrations, Gq/11 is stimulated', citing 15919743 (Donadeu & Ascoli 2005), not in the table.")})
q = ("The receptor protein was inserted into the cell membrane at an expression level of 0.8 pmol/mg of membrane protein. Sf9 cells expressing the LH receptor responded to hCG challenge with a concentration-dependent accumulation of "
     "intracellular cAMP (EC50 = 630 nM) but not of inositol phosphates ... Most notably, coinfection with baculoviruses encoding alpha q or alpha 11 did not reproduce the PLC activation by the LH receptor. Thus, the murine LH receptor "
     "activates adenylyl cyclase via Gs and PLC via selective coupling to Gi2.")
hu = "mouse receptor in baculovirus-infected Sf9 insect cells, with mammalian G alpha subunits co-expressed"
add("LHCGR", "10493819", AB, "abstract",
    **{"Gs": e(F, q, "heterologous", hu, "0.8 pmol/mg of membrane protein", "Kuehn & Gudermann 1999. cAMP accumulation through the insect cells' endogenous alpha s; no mammalian Gs subunit tested."),
       "Gq/11": e(N, q, "heterologous", hu, "0.8 pmol/mg of membrane protein",
                  "Kuehn & Gudermann 1999 argues against this row: in Sf9 cells, which have alpha q/11, hCG raised no inositol phosphates, and co-expressed alpha q or alpha 11 'did not reproduce the PLC activation'; PLC was restored by alpha i2. "
                  "GtoPdb nevertheless lists it under the Gq/11 secondary mechanism. The paper supports Gi2, a family for which the table holds no LHCGR row. GNA14 and GNA15 were not tested.")})

# ------------------------------------------------------------ LPAR2 (Gi/o, Gq/11, G12/13; all primary)
q = ("each receptor was heterologously expressed in B103 rat neuroblastoma cells ... LPA induced cell rounding in LP(A1)- and LP(A2)-expressing cells. ... Each of the receptors could couple to multiple G-proteins and induced LPA-dependent "
     "inositol phosphate production, mitogen-activated protein kinase activation, and arachidonic acid release while inhibiting forskolin-induced cAMP accumulation")
hi = "mouse receptor, retroviral expression in B103 rat neuroblastoma cells"
UNI = "unread (the abstract reports cell rounding but names neither Rho nor G12/13; the full text was refused: publisher HTTP 403, Consensus blocked)"
add("LPAR2", "11040035", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", hi, NS, "Ishii 2000. Effector only: inhibition of forskolin-induced cAMP accumulation; 'multiple G-proteins' are not named in the abstract. The one citation on all 14 LPAR2 rows."),
       "Gq/11": e(F, q, "heterologous", hi, NS, "Ishii 2000. Effector only: inositol phosphate production; no G protein named in the abstract."),
       "G12/13": e(UNI, q, "heterologous", hi, NS, "Ishii 2000. Whether the paper ties LPA2's cell rounding to Rho and G12/13 is in the full text, not obtained. The only citation on the two G12/13 rows.")})

# ------------------------------------------------------------ LPAR6 (G12/13, Gi/o, Gs; all primary)
LG = " GtoPdb's comment on the Gs family: 'Increased intracellular calcium using a promiscuous Gs protein, ERK1/2 activation, and reduced forskolin-stimulated cAMP' - the first is a chimeric G protein and the last is a Gi/o effect."
q = ("P2Y5 heterologously expressed in CHO and small intestinal hBRIE 380i cells was activated by LPA resulting in an increase in intracellular calcium ([Ca(2+)](i)) when the cells concurrently expressed G(alpha)(Delta6qi5myr). P2Y5 activation "
     "also increased the phosphorylation of ERK1/2 that was sensitive to pertussis toxin. ... induced the activity of a serum response element (SRE)-linked luciferase reporter that was inhibited by the RGS domain of p115RhoGEF, C3 exotoxin, "
     "and Y-27632, suggesting the involvement of G(alpha)(12/13), Rho GTPase, and ROCK, respectively.")
hl = "receptor species not stated in the abstract; CHO and hBRIE 380i (rat small-intestinal) cells"
add("LPAR6", "19679818", AB, "abstract",
    **{"G12/13": e(F, q, "heterologous", hl, NS, "Lee 2009. SRE reporter blocked by the RGS domain of p115RhoGEF; G alpha 12 and 13 not distinguished. Full text refused (PMC human check; publisher HTTP 403)."),
       "Gi/o": e(F, q, "heterologous", hl, NS, "Lee 2009. Pertussis-toxin-sensitive ERK1/2 phosphorylation; the calcium rise needed a co-expressed Gq/Gi chimera (G alpha Delta6qi5myr). No alpha subunit identified."),
       "Gs": e(N, q, "heterologous", hl, NS, "Lee 2009. The title and abstract give G alpha i and G alpha 12/13 only; nothing on Gs or cAMP stimulation." + LG)})
q = "we identified oleoyl-L-alpha-lysophosphatidic acid (LPA), a bioactive lipid, as a ligand for P2Y5 in reporter gene and radioligand binding experiments. Homology and studies of signaling transduction pathways suggest that P2Y5 is a member of a subgroup of LPA receptors"
UNP = "unread (the abstract names no G-protein family; the full text, a subscription Nature Genetics article, was not attempted: batch 5 found the reader passes doi.org links to www.nature.com without checking that host)"
np_ = ("Pasternack 2008 (MeSH: COS Cells, Transfection). Second-hand and unconfirmed: Yanagida 2009's full text says of its reference 30, one of the hair-growth papers, '(30) showed LPA-induced CRE-directed luciferase activation in Chinese "
       "hamster ovary cells expressing p2y5' and 'a similar enhancing effect of PTX in reporter gene assays'; the saved page does not let me confirm reference 30 is this paper.")
add("LPAR6", "18297070", AB, "abstract", **{"G12/13": e(UNP, q, NS, NS, NS, np_), "Gi/o": e(UNP, q, NS, NS, NS, np_), "Gs": e(UNP, q, NS, NS, NS, np_ + " It is the only citation on the Gs rows not read as failing.")})
YAN = "full text, PMC page PMC2719412 (batch8_pages/51c91ff08d29af59.html, SHA-256 51c91ff0...f510), Results and Discussion; sentence search plus the passages around each hit"
hy = "human receptor in rat RH7777 and B103 cells; endogenous receptor knocked down in human umbilical vein endothelial cells"
dy = "not stated (specific [3H]LPA binding 'too low to detect the saturation of the binding')"
q13 = ("With membranes from RH7777 cells transiently expressing p2y5, 10 uM 1-oleoyl-LPA induced an ~4-fold increase in [35S]GTPgammaS binding to G13 proteins, whereas LPA had no effect on vector transfectants (Fig. 4B). ... The cells treated "
       "with p2y5 siRNA showed severe defects in the LPA-induced cell index decrease compared with control siRNA-treated cells (Fig. 7E, left).")
qgs = ("we applied Gs/13, a chimeric alpha subunit of Gs and G13 proteins that enables G13-coupling GPCRs to activate adenylyl cyclases (19). 1-Oleoyl-LPA again failed to induce any significant change in the intercellular cAMP level in "
       "B103-p2y5 cells with or without transfection of a Gs/13 expression vector. ... Reporter gene assays detected no p2y5-dependent activation of the zif268 or the CRE promoter (data not shown).")
qgi = "PTX-sensitive G proteins (possibly Gi/o family G proteins) might modulate the signaling of p2y5, although the precise mechanism is unclear and awaits further signaling analysis of this receptor."
add("LPAR6", "19386608", YAN, "full text",
    **{"G12/13": e(F, q13, "both", hy, dy, "Yanagida 2009. G alpha 13 identified by immunoprecipitation after GTPgammaS binding; G alpha 12 not measured ('This strongly suggested that p2y5 coupled to G12/13 protein').",
                   genes={"GNA13": (S, "Yanagida 2009. Gene-resolved for G alpha 13: agonist-stimulated [35S]GTPgammaS binding to immunoprecipitated G alpha 13 (human receptor, transient expression in rat RH7777 cells); native support from siRNA knockdown in HUVECs (Rho-dependent contraction, G protein not measured there).")}),
       "Gi/o": e(N, qgi, "heterologous", hy, dy, "Yanagida 2009. A conjecture only; the paper measured no Gi/o coupling (the cAMP rise through the chimera appeared 'only after pretreatment with PTX')."),
       "Gs": e(N, qgs, "heterologous", hy, dy,
               "Yanagida 2009 argues against: the abstract's 'G(s/13) chimeric protein-mediated cAMP accumulation' is a G13 read-out through a chimera carrying G13's last five residues, and without it LPA raised no cAMP and activated no CRE reporter. "
               "A keyword sweep for 'Gs' or 'cAMP accumulation' would misattribute it." + LG)})

# ------------------------------------------------------------ LTB4R (Gi/o and Gq/11, both primary)
q = "BLT receptors are activated by leukotriene B(4) and related hydroxyacids and this class of receptors can be subdivided into BLT(1) and BLT(2)."
UNB = "unread (review; the abstract names no G-protein family, and the full text was not obtained: the other two 10.1124 DOIs tried were blocked at Consensus, one refused by the publisher with HTTP 403)"
add("LTB4R", "12615958", AB, "abstract", **{"Gi/o": e(UNB, q, NS, NS, NS, "Brink 2003, IUPHAR nomenclature review."), "Gq/11": e(UNB, q, NS, NS, NS, "Brink 2003, IUPHAR nomenclature review.")})
q = "We investigated the pharmacological profile of the cysteinyl-LT antagonists CGP 45715A (iralukast), a structural analogue of LTD4 and CGP 57698, a quinoline type antagonist, in human airways in vitro"
nc = ("Capra 1998 is about cysteinyl-leukotriene (CysLT) receptor antagonists and [3H]-LTD4 binding in human lung; leukotriene B4 and its receptor do not occur in the abstract, and no G-protein family is named ('as in all the G-protein "
      "coupled receptors'). GtoPdb lists it (reference 19576) under BLT1's transduction. Abstract only: the PMC page answered with a human check.")
add("LTB4R", "9504401", AB, "abstract", **{"Gi/o": e(X, q, "native", "human (lung parenchyma membranes, bronchial strips)", NS, nc), "Gq/11": e(X, q, "native", "human (lung parenchyma membranes, bronchial strips)", NS, nc)})
q = ("COS-7 cells transfected with the leukotriene (LT) B4 receptor (BLTR) cDNA were unable to produce LTB4-induced inositol phosphates (IPs) in spite of the presence of endogenous Galphai, Galphaq and Galpha11 proteins. Co-transfection of "
     "BLTR with Galpha16, however, resulted in high levels of IP production, which were 17-, 10- and 6-fold higher than with co-transfected Galpha11, Galphaq and Galpha14, respectively.")
hgd = "receptor species not stated in the abstract (MeSH: Humans, HL-60 Cells); COS-7 cells with co-transfected G alpha subunits"
add("LTB4R", "9742207", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", hgd, NS,
                 "Gaudreau 1998. The alpha i coupling is in the title only ('Signalling through the leukotriene B4 receptor involves both alphai and alpha16, but not alphaq or alpha11 G-protein subunits'); the abstract gives no alpha i experiment. "
                 "Full text refused (PMC human check; publisher HTTP 403)."),
       "Gq/11": e(F, q, "heterologous", hgd, NS, "Gaudreau 1998. G alpha 14 gave a response 6-fold below G alpha 16's under co-transfection; the title does not list it either way.",
                  genes={"GNA15": (S, "Gaudreau 1998. Gene-resolved for G alpha 16 (the human GNA15 product), but only with the transducer co-transfected in excess, the qualification row 9.99 records for HRH2's GNA14 and GNA15. GtoPdb's comment: 'In CHO cells, LTB4-elicited activation of phospholipase C is mediated via BLT1/G alpha 16 pathway.'"),
                         "GNAQ": (N, "Gaudreau 1998 states the negative for this gene in its title: 'but not alphaq or alpha11'; no IP production with endogenous G alpha q, and 10-fold less than G alpha 16 when co-transfected."),
                         "GNA11": (N, "Gaudreau 1998 states the negative for this gene in its title: 'but not alphaq or alpha11'; no IP production with endogenous G alpha 11, and 17-fold less than G alpha 16 when co-transfected.")})})
q = ("Ptx had differential effects on their ability to induce calcium mobilization, phosphoinositide hydrolysis, and exocytosis with complete inhibition of all responses by FR, intermediate effects on BLTR, and little effect on PAFR. ... "
     "These data suggest that of the chemoattractant receptors studied, G-protein usage varies with FR being totally dependent on G(i), whereas BLTR and PAFR utilize both G(i) and a Ptx-insensitive G-protein.")
hb = "receptor species not stated in the abstract ('Human leukocyte chemoattractant receptors'); transfected RBL-2H3 cells (rat)"
add("LTB4R", "10601267", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", hb, NS, "Haribabu 1999. Partial pertussis-toxin sensitivity; chemotaxis 'completely blocked by Ptx'. No alpha subunit identified."),
       "Gq/11": e(F, q, "heterologous", hb, NS, "Haribabu 1999. Effector only: a pertussis-toxin-insensitive share of phosphoinositide hydrolysis; the 'Ptx-insensitive G-protein' is not identified. Gaudreau 1998 identifies it as alpha 16 and excludes alpha q and alpha 11.")})
q = "in HeLa cells expressing BLT1 but not BLT2 receptors, BLT1 receptor activation resulted in IP3 mediated calcium release from intracellular stores initially, followed by calcium influx through cell membrane channels."
nsb = "Sabirsh 2004. Calcium signalling with kinase inhibitors; no G protein named and no toxin in the abstract (a calcium rise alone is not counted)."
add("LTB4R", "15363951", AB, "abstract",
    **{"Gi/o": e(N, q, "heterologous", "transfected HeLa cells (MeSH: Humans, Transfection)", NS, nsb), "Gq/11": e(N, q, "heterologous", "transfected HeLa cells (MeSH: Humans, Transfection)", NS, nsb)})
q = ("In CHO cells stably expressing this receptor, LTB4 induced increases in intracellular calcium, D-myo-inositol-1,4,5-triphosphate (InsP3) accumulation, and inhibition of adenylyl cyclase. Furthermore, CHO cells expressing exogenous BLTR "
     "showed marked chemotactic responses towards low concentrations of LTB4 in a pertussis-toxin-sensitive manner.")
hyk = "human receptor (cloned from HL-60 cells) in CHO cells; binding in Cos-7 membranes"
add("LTB4R", "9177352", AB, "abstract",
    **{"Gi/o": e(F, q, "heterologous", hyk, NS, "Yokomizo 1997, the cloning paper. Cyclase inhibition and pertussis-toxin-sensitive chemotaxis; no alpha subunit identified."),
       "Gq/11": e(F, q, "heterologous", hyk, NS, "Yokomizo 1997. Effector only: InsP3 accumulation; no G protein named, and the abstract does not say whether it was pertussis-toxin-sensitive.")})

# ------------------------------------------------------------ P2RY6 (Gq/11 primary; G12/13 secondary) - no citation
UNN = "unread (the row carries no citation: the cell holds the string 'nan')"
add("P2RY6", "nan", "no citation in the table", "neither",
    **{"Gq/11": e(UNN, "", NS, NS, NS, "GtoPdb's Gq/11 primary mechanism for target 326 lists no reference either (refs: [])."),
       "G12/13": e(UNN, "", NS, NS, NS,
                   "GtoPdb's G12/13 secondary mechanism cites 19008857 (Nishida 2008; abstract: 'activation of Galpha(12/13) in cardiomyocytes by the extracellular nucleotides-stimulated P2Y(6) receptor triggers fibrosis', "
                   "native, mouse cardiomyocytes, transgenic G alpha 12/13 inhibitory polypeptides) and 19011163 (Wong 2009; human bronchial epithelial line, calcium and cAMP/PKA, nothing on G12/13 in the abstract). Neither is in the table.")})

# ------------------------------------------------------------ PTGFR (Gq/11 primary; Gs secondary)
q = ("Fluprostenol-induced activation was pertussis toxin resistant. Granulosa cells express G proteins of the Gq family (resistant to pertussis toxin) and mRNA for both G alpha q and G alpha 1 l has been identified by RT-PCR. In conclusion, "
     "human granulosa cells have a functional FP receptor the effects of which are mediated through PLC-beta activation probably via Gq/1 l.")
PG = " GtoPdb's Gs secondary mechanism for target 344 gives no reference and no comment."
add("PTGFR", "9462300", AB, "abstract",
    **{"Gq/11": e(F, q, "native", "human (granulosa-lutein cells)", NS, "Carrasco 1997. Pertussis-toxin-resistant PLC activation, 'probably via Gq/11' (PubMed prints '1 l' for 11); expression of q and 11 shown, coupling to either not measured."),
       "Gs": e(N, q, "native", "human (granulosa-lutein cells)", NS, "Carrasco 1997 is GtoPdb's Gq/11 reference; nothing on Gs or cAMP in the abstract." + PG)})
q = ("Gq alpha antibody applied intracellularly blocked both outward and inward currents induced by 1 microM PGF2 alpha. These results demonstrate that the PGF2 alpha receptor is coupled to phosphoinositide metabolism in CHO-PGF2 alpha cells "
     "via Gq.")
hio = "receptor species not stated in the abstract (MeSH: Cattle); stably transfected CHO cells"
add("PTGFR", "8179609", AB, "abstract",
    **{"Gq/11": e(F, q, "heterologous", hio, "not stated (Kd = 25.2 nM; Bmax not in the abstract)", "Ito 1994. Block by an intracellular Gq alpha antibody; G alpha 11, 14 and 15 not addressed.",
                  genes={"GNAQ": (S, "Ito 1994. Gene-resolved as far as the antibody is: an intracellular 'Gq alpha antibody' blocked the PGF2 alpha currents in transfected CHO cells. Whether the antibody distinguishes alpha q from alpha 11 is not in the abstract.")}),
       "Gs": e(N, q, "heterologous", hio, NS, "Ito 1994 is GtoPdb's Gq/11 reference; nothing on Gs or cAMP in the abstract." + PG)})

# ------------------------------------------------------------ TACR2 (Gq/11 and Gs, both primary)
PAL = ("full text through the Consensus connector (DOI 10.1074/jbc.M104363200), chars 0-39,928 of 53,406 read whole: Introduction, Experimental Procedures, Results, start of Discussion; the rest of the Discussion not read")
hpa = "receptor species not stated in the part read (MeSH: Humans); EGFP-tagged NK2 receptor in HEK 293 cells"
qc = ("TR1-NKA (300 nM) produces a marked cAMP elevation, which contrasts with the lack of response to TR7-NKA-(4-10) (up to 1 uM). ... the cAMP response evoked by TR1-NKA can be as large as that evoked by 30 uM forskolin (Fig. 5A), "
      "supporting the notion that adenylate cyclase is activated by TR1-NKA. The TR1-NKA cAMP response is insensitive to calcium chelation by BAPTA, suggesting that cAMP formation is not linked to the elevation of intracellular calcium (Fig. 5B).")
qi = "PKA and PKC effectors have similar effects on IP 3 responses evoked either by TR1-NKA or TR7-NKA-(4-10) (Fig. 4E)."
add("TACR2", "11459843", PAL, "full text",
    **{"Gq/11": e(F, qi, "heterologous", hpa, "not stated in the part read", "Palanche 2001. Effector only: IP3 formation and calcium; no G protein named or tested for the NK2 response in the part read."),
       "Gs": e(F, qc, "heterologous", hpa, "not stated in the part read",
               "Palanche 2001. Effector only: cAMP accumulation, calcium-independent, evoked by full-length NKA and not by NKA-(4-10); no G protein named or tested, no cholera toxin. The only one of the three citations that reports a cAMP response.")})
q = ("NKA (EC50=68+/-18 nM) induced a rapid and concentration-dependent increase in the intracellular level of inositoltrisphosphate (IP3). ... Pretreatment of the cells with pertussis toxin (500 ng/ml for 18 h) did not significantly modify "
     "the basal or stimulated phosphatidylinositol turnover")
add("TACR2", "9826060", AB, "abstract",
    **{"Gq/11": e(F, q, "heterologous", "human receptor in CHO cells", NS, "Catalioto 1998. Pertussis-toxin-insensitive IP3 formation; no G protein named."),
       "Gs": e(N, q, "heterologous", "human receptor in CHO cells", NS, "Catalioto 1998. Phospholipases C and A2 only; no cAMP measurement in the abstract.")})
q = ("we have developed a cellular screening system that measures the biological activity of receptors coupled to the IP3/DAG signal transduction pathway via the transcriptional activation of a reporter gene. ... Stable test cell lines were "
     "developed by transfecting the reporter cell line A20 with the genes for the human neurokinin receptors NK1, NK2 or NK3")
nst = "Stratowa 1995. A TPA-response-element luciferase reporter; no inositol phosphate or cAMP measured, no G protein named, no toxin (a reporter alone is not counted)."
add("TACR2", "8903968", AB, "abstract",
    **{"Gq/11": e(N, q, "heterologous", "human receptor in the A20 reporter cell line", NS, nst), "Gs": e(N, q, "heterologous", "human receptor in the A20 reporter cell line", NS, nst)})

# ------------------------------------------------------------ write
RECS = ["ADORA2A", "ADRB3", "C5AR1", "CNR2", "CYSLTR2", "GPR12", "HCRTR2", "LHCGR", "LPAR2", "LPAR6", "LTB4R", "P2RY6", "PTGFR", "TACR2"]
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["receptor_gene_symbol"] in RECS]
out, used = [], set()
for r in rows:
    for pmid in r["primary_pubmed_id"].split("|"):
        p = P[(r["receptor_gene_symbol"], pmid)]
        used.add((r["receptor_gene_symbol"], pmid))
        f = p["fam"][r["g_alpha_family"]]
        v, note = f["v"], f["note"]
        if r["g_alpha_gene_symbol"] in f["genes"]:
            v, note = f["genes"][r["g_alpha_gene_symbol"]]
        out.append([r["receptor_gene_symbol"], r["g_alpha_gene_symbol"], r["g_alpha_family"], r["transducer_role"], pmid, v, f["q"], p["where"], p["held"], f["sys"], f["sp"], f["dens"], note])
assert used == set(P), set(P) - used
with open(sys.argv[2], "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow("receptor_gene_symbol g_alpha_gene_symbol g_alpha_family transducer_role pubmed_id verdict quotation where_read held system species receptor_density note".split())
    w.writerows(out)


def cls(v):
    return "unread" if v.startswith("unread") else v


print(len(rows), "table rows;", len(out), "lines;", len(P), "receptor-citation pairs")
print(collections.Counter(cls(o[5]) for o in out))
by = collections.defaultdict(list)
for o in out:
    by[(o[0], o[2], o[3], o[1])].append(cls(o[5]))
grp = collections.defaultdict(lambda: collections.Counter())
for (rec, fam, role, gene), vs in by.items():
    ok = any(v in (S, F) for v in vs)
    un = any(v == "unread" for v in vs)
    state = "supported" if ok else ("pending on unread" if un else "every citation fails")
    grp[state][(rec, fam, role)] += 1
for state, c in grp.items():
    print("==", state, sum(c.values()), "rows")
    for k, n in sorted(c.items()):
        print("  ", k, n)
