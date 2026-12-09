"""Build batch4.csv for the decision 9.99 pass (27 November 2026, Fable 5.2).

Holds every verdict of the pass. One output line per table row and PMID. Reads the committed
configs/admitted_receptor_g_alpha_coupling.csv (path given as argv[1]) and writes argv[2].

Verdict vocabulary (the brief's): supports; supports the family but not the gene; does not support;
not about this receptor; unread (reason). "effector only" in a note means the paper shows the family's
canonical effector response (cyclase inhibition or stimulation, inositol phosphates) and neither names nor
tests a G protein.
"""
import csv
import sys

S = "supports"
F = "supports the family but not the gene"
N = "does not support"
X = "not about this receptor"

AB = "PubMed abstract (PubMed connector, 27 Nov 2026)"

# paper[(receptor, pmid)] = dict(where, held, fam={family: dict(v, q, sys, sp, dens, note, genes={gene: verdict})})
P = {}


def add(rec, pmid, where, held, **fam):
    P[(rec, pmid)] = dict(where=where, held=held, fam=fam)


def e(v, q, system="not stated", sp="not stated", dens="not stated", note="", genes=None):
    return dict(v=v, q=q, sys=system, sp=sp, dens=dens, note=note, genes=genes or {})


# ---------------------------------------------------------------- ADRA2B
add("ADRA2B", "2553931", AB, "abstract",
    **{"Gi/o": e(F, "the neonatal rat lung and the NG108 neuroblastoma X glioma hybrid cell contain the alpha-2B adrenergic receptor. Using the attenuation of the cyclic AMP accumulation as a functional assay",
                 "native", "mouse x rat hybrid cell line NG108 (alpha-2B); human HT29 is alpha-2A", "not stated",
                 "Bylund & Ray-Prenger 1989. Effector only: cAMP attenuation, no G protein named, no toxin. Rodent receptor, not human."),
       "Gs": e(N, "Using the attenuation of the cyclic AMP accumulation as a functional assay",
               "native", "mouse x rat hybrid cell line NG108", "not stated",
               "The paper measures only attenuation of cAMP; nothing on cyclase stimulation or Gs. GtoPdb cites it for its Gi/Go mechanism only; its Gs refs are 1322406 and 36101495, neither in the table.")})
add("ADRA2B", "2840317", AB, "abstract",
    **{"Gi/o": e("unread (the abstract is a general review of receptors linked to cyclase inhibition and names no receptor; full text not open, no PMC copy)",
                 "Many hormones and neurotransmitters attenuate cyclic AMP (cAMP) accumulation in intact cells by virtue of their ability to inhibit adenylate cyclase activity via the GTP-binding protein denoted as Gi.",
                 note="Limbird 1988, FASEB J review. Whether it discusses the alpha-2B subtype cannot be told from the abstract."),
       "Gs": e(N, "Receptors linked to inhibition of adenylate cyclase: additional signaling mechanisms. [title] ... including acceleration of Na+/H+ exchange, activation of K+ conductances, and inhibition of voltage-sensitive Ca2+ channels",
               note="Abstract only. A 1988 review of Gi-linked receptors whose listed additional mechanisms do not include cyclase stimulation or Gs. GtoPdb cites it for Gi/Go only.")})

# ---------------------------------------------------------------- BDKRB1
q_austin = "a stable clone of Chinese hamster ovary cells expressing ... a Bmax of 38 fmol/mg protein ( approximately 40,000 receptors/cell) was isolated ... immunoprecipitation of photoaffinity-labeled G-proteins from membranes indicated specific coupling of the receptor to Galphaq/11 and Galphai1,2"
add("BDKRB1", "9111052", AB + "; www.jbc.org refused by its robots file", "abstract",
    **{"Gq/11": e(F, q_austin, "heterologous", "human receptor in CHO (hamster) cells", "38 fmol/mg protein, about 40,000 receptors/cell",
                  "Austin et al. 1997. Photoaffinity labelling with immunoprecipitation: G alpha q/11 named as a pair (not separated); GNA14 and GNA15 not addressed.",
                  genes={"GNAQ": S, "GNA11": S}),
       "Gi/o": e(F, q_austin, "heterologous", "human receptor in CHO (hamster) cells", "38 fmol/mg protein, about 40,000 receptors/cell",
                 "Austin et al. 1997. G alpha i1,2 named as a pair (not separated); GNAI3, GNAO1, GNAZ and the transducins not addressed. No native-tissue observation in this citation.",
                 genes={"GNAI1": S, "GNAI2": S})})

# ---------------------------------------------------------------- CNR1
GS_NOTE = " GtoPdb's Gs refs for CB1 are 9751186 (Rhee 1998) and 9204917 (Glass & Felder 1997); neither is in the table."


def cnr1(pmid, gi, where=AB, held="abstract", gs_q=None, gs_note=""):
    add("CNR1", pmid, where, held,
        **{"Gi/o": gi,
           "Gs": e(N, gs_q or gi["q"], gi["sys"], gi["sp"], gi["dens"],
                   ("Nothing in the abstract on cyclase stimulation or Gs. " + gs_note + GS_NOTE).strip())})


cnr1("1902257", e(F, "AAI agonists also inhibited adenylyl cyclase in membranes from rat striatum and cerebellum. AAI agonists inhibited adenylyl cyclase through G-proteins, because AAI-inhibited adenylyl cyclase required GTP",
                  "native", "rat (brain membranes); mouse vas deferens", "not stated",
                  "Pacheco 1991. Effector only: the G protein is not named Gi/o in the abstract and no toxin is reported; the receptor is identified pharmacologically (aminoalkylindole site), before CB1 was named."))
cnr1("2869405", e(F, "pertussis toxin treatment of cells abolished the cannabimimetic response in intact cells and in membranes derived therefrom ... This evidence demonstrates the requirement for a functional Gi in the action of cannabimimetic drugs.",
                  "native", "mouse N18TG2 neuroblastoma and mouse x rat NG108-15 cells", "not stated", "Howlett 1986. Pertussis toxin; no G alpha gene resolved."))
cnr1("1315042", e(F, "Inhibition was blocked by incubation with pertussis toxin ... suggesting that the transduction pathway between the cannabinoid receptor and calcium channel involves a pertussis toxin-sensitive GTP-binding protein",
                  "native", "mouse x rat NG108-15 cells", "not stated", "Mackie & Hille 1992. PMC525583: PMC page refused (human check), Europe PMC XML HTTP 500/503; abstract only."))
cnr1("8781498", e(F, "Cannabinoids, including delta 9-tetrahydrocannabinol (THC), bind to receptors that couple to Gi/o-proteins and inhibit adenylyl cyclase.",
                  "not stated", "review (rat in MeSH)", "not stated", "Childers & Deadwyler 1996, review."),
     gs_note="The abstract's \"also coupled to other effector systems\" names no Gs.")
cnr1("10362691", e(F, "The inhibitory effects of both ligands on peak L-type Ca2+ currents were abolished by pertussis toxin pretreatment and application of the CB1-receptor antagonist SR-141716A",
                   "native", "cat (cerebral arterial smooth muscle cells)", "not stated", "Gebremedhin 1999."))
cnr1("7472417", e(F, "In cells expressing CB-1 (\"A-2\" cells), cannabinoid agonist potently and stereospecifically activated Kir via a pertussis toxin-sensitive G protein.",
                  "heterologous", "rat receptor in mouse AtT-20 cells", "not stated", "Mackie 1995. The PMC page (PMC6578016) holds the abstract only (scanned article)."),
     where=AB + "; PMC page saved as batch4_pages/c392dc9e803cf775.html (abstract only)")
cnr1("9242259", e(F, "the cannabimimetic WIN 55,212-2 reversibly inhibited whole cell Ba2+ current in a concentration-dependent (K(1/2) = 21 nM) and pertussis-toxin-sensitive fashion. Inhibition was reduced by the CB1 antagonist SR141716.",
                  "native", "rat (cultured hippocampal neurons)", "not stated", "Twitchell 1997."))
cnr1("7777206", e(F, "Co-expression of the cannabinoid receptor with cRNA coding for the G-protein-gated inwardly rectifying K+ channel (GIRK1) resulted in oocytes exhibiting large inward K+ currents in response to the cannabinoid agonist WIN 55,212-2.",
                  "heterologous", "rat receptor in Xenopus oocytes", "not stated",
                  "Henry & Chavkin 1995. Effector only (GIRK1 activation); no G protein named and no toxin in the abstract. Weak support."))
add("CNR1", "8954083", AB, "abstract",
    **{"Gi/o": e(N, "Low concentrations of 2-arachidonoylglycerol were found to induce rapid, transient elevation of intracellular free Ca2+ in NG108-15 cells",
                 "native", "mouse x rat NG108-15 cells", "not stated", "Sugiura 1996. A calcium transient blocked by SR141716A; the abstract names no G protein and no toxin, so it identifies no transducer family."),
       "Gs": e(N, "Low concentrations of 2-arachidonoylglycerol were found to induce rapid, transient elevation of intracellular free Ca2+ in NG108-15 cells",
               "native", "mouse x rat NG108-15 cells", "not stated", "No G protein, cyclase or cAMP statement in the abstract." + GS_NOTE)})
cnr1("7775459", e(F, "These effects were blocked by incubation with pertussis toxin but not by treatment with hydrolysis-resistant cAMP analogues, suggesting that the transduction pathway between the cannabinoid receptor and krox-24 involves a pertussis toxin-sensitive GTP-binding protein",
                  "both", "human (U373 MG astrocytoma, native; human CB1 in CHO)", "not stated", "Bouaboula 1995. Also \"in addition to the inhibition of adenylyl cyclase\"."))
add("CNR1", "7556170", AB, "abstract",
    **{"Gi/o": e(N, "we report the distribution patterns for both CB1 and CB2 transcripts in human immune cells and in several human tissues, as analysed using a highly sensitive and quantitative PCR-based method",
                 "native", "human", "not stated", "Galiegue 1995. An mRNA distribution study; the abstract holds no coupling measurement (only the generic \"guanosine-nucleotide-binding-protein-coupled receptors\")."),
       "Gs": e(N, "we report the distribution patterns for both CB1 and CB2 transcripts in human immune cells and in several human tissues",
               "native", "human", "not stated", "An mRNA distribution study; no coupling data." + GS_NOTE)})

# ---------------------------------------------------------------- GNRHR
add("GNRHR", "8898346", AB, "abstract",
    **{"Gq/11": e(F, "We demonstrated that in these cells GnRH stimulated through a specific receptor, IPs formation, a rapid and sustained diacylglycerol generation",
                  "native", "mouse (alpha T3-1 gonadotrope line)", "not stated", "Poulin 1996. Effector only: phospholipase C, A2 and D; the abstract names no G protein."),
       "Gi/o": e(N, "the coupling of the GnRH receptor with phospholipases-C (PLC), -A2 (PLA2) and -D (PLD) activities in a gonadotrope cell line (alpha T3-1)",
                 "native", "mouse (alpha T3-1 gonadotrope line)", "not stated",
                 "No G protein, toxin or cyclase statement in the abstract. GtoPdb cites this paper for Gq/11 only; its Gi/Go ref is 15082521 (Millar 2004 review), not in the table.")})
add("GNRHR", "8058044", AB, "abstract",
    **{"Gq/11": e(F, "These data suggest that the GnRH receptor is able to interact functionally with both Gq alpha and G11 alpha in alpha T3-1 cells",
                  "native", "mouse (alpha T3-1 gonadotrope line)", "not stated (\"expresses high levels of the gonadotrophin-releasing hormone (GnRH) receptor\")",
                  "Shah & Milligan 1994. Agonist-induced down-regulation of Gq alpha and G11 alpha, resolved separately by gel and selective antisera; GNA14 and GNA15 not addressed.",
                  genes={"GNAQ": S, "GNA11": S}),
       "Gi/o": e(N, "In contrast to Gq alpha/G11 alpha, membrane-associated levels of Gs alpha and G12 alpha, the G proteins that transduce stimulatory and inhibitory regulation, respectively, of adenylyl cyclase, were not altered by agonist treatment.",
                 "native", "mouse (alpha T3-1 gonadotrope line)", "not stated",
                 "The only Gi statement is a negative on the paper's own readout: the inhibitory G protein (printed \"G12 alpha\" in the PubMed abstract, described as the one transducing inhibition of adenylyl cyclase, i.e. Gi2) was not down-regulated by agonist. GtoPdb cites this paper for Gq/11 only.")})

# ---------------------------------------------------------------- GPR17
add("GPR17", "21773766", "PMC full text, pmc.ncbi.nlm.nih.gov/articles/PMC3224640/, saved batch4_pages/f3692694d0bdbc17.html", "full text",
    **{"Gi/o": e(F, "Results showed that in the absence of FSK, UDP did not produce the concentration-response curve, but in the presence of it, a good concentration-response curve was obtained, confirming that this receptor is coupled with a G alpha i [10]. (Results)",
                 "heterologous", "human receptor, transiently transfected HEK293", "not stated", "Buccioni 2011. cAMP biosensor only; no pertussis toxin."),
       "Gq/11": e(N, "The P2Y1, P2Y2, P2Y4, P2Y6, and P2Y11 receptors couple to G alpha q, to activate PLC, and the P2Y12, P2Y13, and P2Y14 receptors couple to G alpha i, to inhibit adenylyl cyclase [4]. (Introduction)",
                  "heterologous", "human receptor, transiently transfected HEK293", "not stated",
                  "The paper's only G alpha q sentence is about other receptors (P2Y1, 2, 4, 6, 11), not GPR17: a keyword-sweep trap. A cAMP assay paper; GtoPdb cites it for Gi/Go only.")})
add("GPR17", "16990797", "PMC full text, pmc.ncbi.nlm.nih.gov/articles/PMC1589991/, saved batch4_pages/ef79c0f2bd4dc43d.html", "full text",
    **{"Gi/o": e(F, "PTX strongly inhibited [35S]GTPgammaS binding stimulated by UDP, UDP-galactose, UDP-glucose and LTD4, thus establishing an essential role for Gi proteins in GPR17 responses (Figure 4A). (Results)",
                 "heterologous", "human and rat receptors transfected into 1321N1, COS-7, HEK-293 cells", "not stated", "Ciana 2006. Pertussis toxin on GTPgammaS binding and on cAMP inhibition; no G alpha gene resolved."),
       "Gq/11": e(N, "as P2Y12,13,14 and CysLT1 receptors can also couple to phospholipase C and increase intracellular calcium ([Ca2+]i) likely via Gi-protein beta gamma subunits ..., responses of GPR17 were also investigated by single-cell calcium imaging ... GPR17 is coupled to Gi proteins and, in a similar way to many GPCRs (Milligan and Kostenis, 2006), leading to both adenylyl cyclase inhibition and [Ca2+]i increases. (Results)",
                  "heterologous", "human receptor transfected into 1321N1 and COS-7 cells", "not stated",
                  "The string Gq does not occur anywhere in the article; the calcium response is attributed to Gi beta-gamma. GtoPdb nonetheless lists this paper under its Gq/G11 mechanism.")})
add("GPR17", "19625605", AB + "; journals.physiology.org refused by its robots file", "abstract",
    **{"Gi/o": e(F, "GPR17 coupled to Gi and, to a lesser extent, Gq proteins.", "heterologous", "human receptor (long isoform) in 1321N1 cells", "not stated in the abstract", "Pugliese 2009. How the two families were told apart is not in the abstract."),
       "Gq/11": e(F, "GPR17 coupled to Gi and, to a lesser extent, Gq proteins.", "heterologous", "human receptor (long isoform) in 1321N1 cells", "not stated in the abstract",
                  "The one citation supporting the Gq/11 rows, by a single abstract sentence; method and density unread (full text refused by robots). Heterologous only.")})

# ---------------------------------------------------------------- GPR39
HW = "Consensus connector full text, doi 10.1074/jbc.M407676200, chars 0-39,274 of 74,628 (through the Discussion's SRE paragraph; not saved by the connector); abstract from PubMed"
add("GPR39", "15383539", HW, "full text (first 39,274 of 74,628 characters)",
    **{"Gq/11": e(F, "Determination of IP accumulation was used as a measure of signaling through the G alpha q, phospholipase C pathway in transiently transfected COS-7 cells ... Gene-dosing experiments with GPR39 also demonstrated a dose-dependent increase in IP accumulation in cells expressing the GPR 39 receptor as opposed to cells transfected with the empty vector (Results)",
                  "heterologous", "human receptor, transiently transfected COS-7", "not stated (surface ELISA, relative only)", "Holst 2004. Constitutive and Zn(II)-stimulated inositol phosphates; Gq is the label of the pathway, no G alpha measured."),
       "Gs": e(N, "Because there is no indication that these receptors couple through Gs and cAMP, it is likely that the CRE activation is mediated through a Gq pathway and various down-stream kinases (29,30). (Discussion)",
               "heterologous", "human receptor, transiently transfected HEK293", "not stated",
               "The paper argues against Gs. The abstract's \"cAMP response element pathways\" is a CRE-luciferase reporter, not a cAMP measurement, and \"GPR39 was only signaling with marginal constitutive activity through this pathway\" (Results). GtoPdb's comment credits Gs to 16284174 and 16959833, not to this paper, yet lists only this paper as the mechanism's reference."),
       "G12/13": e(F, "Y-27632 decreased the basal GPR39-mediated SRE activity by ~60% (Results) ... indicating that G12/13 is involved in the GPR39-induced, ligand-independent stimulation of SRE activation. (Discussion)",
                   "heterologous", "human receptor, transiently transfected HEK293", "not stated (gene-dose experiments; no binding)",
                   "Inferred from a Rho-kinase inhibitor on an SRE-luciferase reporter; no G alpha 12 or 13 measured; the abstract's own wording is \"in part, possibly, through G(12/13) and Rho kinase\". Constitutive activity, which the paper says \"is dependent on the expression level of the receptor\".")})

# ---------------------------------------------------------------- HTR4
G13_NOTE = " GtoPdb's G12/G13 ref is 11923294 (Ponimaskin 2002: Sf9 reconstitution and transfected cells; G13, and per GtoPdb's comment \"but not G12\"), which is not in the table."


def htr4(pmid, gs, where=AB, held="abstract", g_note="Nothing on G12/13, Rho or G13 in the abstract."):
    add("HTR4", pmid, where, held, **{"Gs": gs, "G12/13": e(N, gs["q"], gs["sys"], gs["sp"], gs["dens"], g_note + G13_NOTE)})


htr4("2849052", e(F, "A nonclassical 5-hydroxytryptamine (5-HT) receptor mediates the stimulation of adenylate cyclase activity in mouse embryo colliculi neurons in primary culture.",
                  "native", "mouse (colliculi neurons), guinea pig (hippocampal membranes)", "not stated", "Dumuis 1988. Effector only: cyclase stimulation, no G protein named. Abstract truncated at 400 words by PubMed."))
htr4("2314390", e(F, "Adult guinea pig hippocampal membranes contain two 5-hydroxytryptamine (5-HT) receptors positively coupled with an adenylate cyclase. One is a typical 5-HT1A receptor and the second is a nonclassical 5-HT receptor that we previously proposed to call 5-HT4.",
                  "native", "guinea pig (hippocampal membranes)", "not stated", "Bockaert 1990. Effector only."))
htr4("1319906", e(F, "5-HT and renzapride stimulated cyclic AMP formation concentration dependently ... consistent with the hypothesis that 5-HT4 receptors mediate relaxation ... via activation of adenylyl cyclase.",
                  "native", "rat (oesophagus)", "not stated", "Ford 1992. Effector only."))
htr4("2169944", e(F, "10 microM 5-HT increased both adenosine 3':5' cyclic-monophosphate (cyclic AMP) levels and cyclic AMP-dependent protein kinase activity",
                  "native", "human (right atrial appendage)", "not stated", "Kaumann 1990. Effector only. PMC1917575: PMC page refused (human check), Europe PMC XML HTTP 500/503; abstract only."))
htr4("1311410", e(F, "the inotropic effect of 5-HT in human atrial myocytes is related to an increase of ICa via an elevation of intracellular cAMP levels and stimulation of cAMP-dependent protein kinase",
                  "native", "human (atrial myocytes)", "not stated", "Ouadid 1992. Effector only, cAMP inferred from PKA inhibitor and non-additivity."))
add("HTR4", "7965722", AB, "abstract",
    **{"Gs": e(N, "intracellular electrophysiological recordings were used to test the effects of three of these compounds ... on the 5-HT4 reduction of the afterhyperpolarization seen in adult CA1 hippocampal neurons in brain slices",
               "native", "rat (CA1 hippocampal neurons)", "not stated", "Torres 1994. An antagonist-potency study; the abstract (truncated at 250 words by PubMed) holds no cAMP, cyclase or G-protein statement. Full text not open."),
       "G12/13": e(N, "the 5-HT4 reduction of the afterhyperpolarization seen in adult CA1 hippocampal neurons in brain slices", "native", "rat", "not stated", "Nothing on G12/13." + G13_NOTE)})
htr4("12819788", e(F, "Activation of the Gs-coupled serotonin 5-HT(4) receptor initiates this signalling cascade in various cell types.",
                   "both", "not stated in the abstract (MeSH: CHO cells, mouse cortical neurons)", "not stated", "Maillet 2003. A statement, with cAMP/Epac1 signalling downstream."),
     g_note="A keyword-sweep trap: the paper links 5-HT4 to the Rho-family GTPase Rac, but through cAMP, Epac1 and Rap1 (\"Rac activation results from activation of Rap1 through the cAMP guanine nucleotide-exchange factor (GEF) Epac1\"), not through G12/13.")

# ---------------------------------------------------------------- MAS1
add("MAS1", "22003054", AB + " (re-read; row 9.99's addition of 2 November 2026 reads the same record); journals.physiology.org refused by its robots file", "abstract",
    **{"Gq/11": e(F, "Expression of Mas in either HEK293 cells or cardiac myocytes resulted in constitutive coupling to the G(q) protein, which in turn activated phospholipase C and caused inositol phosphate accumulation.",
                  "heterologous", "not stated in the abstract (expression in human HEK293 cells or cardiac myocytes)", "not stated",
                  "Zhang et al. 2011 (print 2012). As recorded on 2 Nov 2026: transfected-only and gene-unresolved. New here: GtoPdb's entry (target 150) lists this as its sole mechanism reference, and its comment rests the Gq/11 claim on Canals 2006 (PMID 16611642, HEK293, [35S]GTPgammaS loading onto G alpha 11, YM-254890), which is not in the table."),
       "Gi/o": e(N, "Expression of Mas in either HEK293 cells or cardiac myocytes resulted in constitutive coupling to the G(q) protein",
                 "heterologous", "not stated in the abstract", "not stated",
                 "As recorded on 2 Nov 2026: reports no Gi/o coupling. New here: GtoPdb's transduction entry gives no reference for its Gi statement (\"Transducer Gi is linked to the effector cAMP inhibition.\"). One candidate source found and not in the table: Burghi et al. 2019, PMID 30853914, MasR-transfected cells, \"receptor coupling to G alpha i-adenylyl cyclase signaling pathway\" (abstract only).")})

# ---------------------------------------------------------------- MRGPRD
CW = "PMC full text, pmc.ncbi.nlm.nih.gov/articles/PMC6672314/, saved batch4_pages/45c2ea3ca839348f.html"
add("MRGPRD", "17442834", CW, "full text",
    **{"Gq/11": e(F, "acute blockade of phospholipase C (PLC) with U73122 (1 uM) or edelfosine (10 uM) completely prevented the effect of beta-alanine-induced suppression of KCNQ2/3 currents ... These data suggest that in CHO cells, MrgD modulation of KCNQ2/3 occurs predominantly via Gq and the PLC pathway. (Results)",
                  "both", "rat receptor (transiently transfected CHO; endogenous in rat DRG neurons)", "not stated",
                  "Crozier 2007. Gq is inferred from PLC inhibitors, no G alpha identified. In native DRG neurons PLC inhibition \"had a modest but significant effect\" and the paper concludes MrgD there \"couples predominantly to G i/o proteins\". Rat, not human."),
       "Gi/o": e(F, "PTX treatment completely prevented the response (3.9 +/- 1.8% inhibition; n = 6) ... consistent with MrgD-induced modulation of KCNQ/M-channels primarily by G i/o proteins in DRG neurons. (Results)",
                 "both", "rat receptor (endogenous in rat DRG neurons; transiently transfected CHO)", "not stated",
                 "Crozier 2007. Pertussis toxin, native neurons; in CHO the toxin gave \"an incomplete effect\". Rat, not human.")})
BROKEN = ("BROKEN REFERENCE. PubMed's record for PMID 15037631 is Qi X, Tang J, Pramanik R, et al., J Biol Chem 279(21):22138-44, doi 10.1074/jbc.M313964200, a colon-cancer p38 MAPK paper with no GPCR in it. "
          "GtoPdb's own entry (target 152) carries the same PMID with the authors \"Qi X, Tang J, Pramanik R,\", so the error is GtoPdb's. The paper meant is almost certainly PMID 15037633, Shinohara et al. 2004, "
          "J Biol Chem 279:23559-64, doi 10.1074/jbc.M314240200 (same journal, same e-publication day, PMIDs two apart; Crozier 2007 cites it for exactly this coupling), whose abstract reads "
          "\"beta-alanine decreased forskolin-stimulated cAMP production in cells expressing TGR7, suggesting that TGR7 couples with G proteins Gq and Gi\" (CHO cells; human, rat and mouse receptors). It is not in the table.")
qq = "p38 MAPK activation selectively induces cell death in K-ras-mutated human colon cancer cells through regulation of vitamin D receptor. [title]"
add("MRGPRD", "15037631", AB, "abstract",
    **{"Gq/11": e(X, qq, "not applicable", "not applicable", "not applicable", BROKEN),
       "Gi/o": e(X, qq, "not applicable", "not applicable", "not applicable", BROKEN)})

# ---------------------------------------------------------------- QRFPR
QW = "Consensus connector full text, saved batch4_pages/consensus_fukusumi2003_jiang2003.txt"
qf = "we detected a rapid rise of intracellular Ca2+ concentrations in CHO-hAQ27 after the stimulation. We also detected the suppression of cAMP production in these cells (Fig. 4B and Table I). These results suggest that AQ27 couples to G proteins, that is Gi/o and Gq, in CHO cells. (Results)"
add("QRFPR", "12960173", QW + " (chars 0-39,180 of 46,381; doi 10.1074/jbc.M305270200)", "full text (first 39,180 of 46,381 characters)",
    **{"Gq/11": e(F, qf, "heterologous", "human receptor stably in CHO cells", "Bmax 0.51 pmol/mg protein", "Fukusumi 2003. Inferred from a calcium rise; no toxin, no G alpha identified."),
       "Gi/o": e(F, qf, "heterologous", "human receptor stably in CHO cells", "Bmax 0.51 pmol/mg protein", "Fukusumi 2003. Inferred from suppression of forskolin-stimulated cAMP; no pertussis toxin.")})
add("QRFPR", "12714592", QW + " (whole text, 37,471 characters; doi 10.1074/jbc.M302945200)", "full text",
    **{"Gq/11": e(F, "The activation of SP9155 by P518 in the absence of added G proteins, suggests that SP9155 probably couples to Gq. (Results)",
                  "heterologous", "human receptor (cloned from a human brain cDNA library) transiently in HEK293SFM cells", "not stated", "Jiang 2003. \"probably\"; inferred from a FLIPR calcium signal."),
       "Gi/o": e(N, "Moreover, the ability of P518 to mobilize intracellular Ca2+ via SP9155 was not affected by pertussis toxin treatment (data not shown). (Results)",
                 "heterologous", "human receptor transiently in HEK293SFM cells", "not stated",
                 "The paper's one Gi/o-relevant result is a pertussis-toxin negative on the calcium response; it reports no cAMP assay. It does not support a Gi/o coupling.")})

# ---------------------------------------------------------------- SUCNR1
add("SUCNR1", "26386312", AB, "abstract",
    **{"Gi/o": e(F, "Following analyses of SUCNR1 signaling pathways, we show that the GloSensor system allows real time, FSK-free detection of an agonist effect. This FSK-free agonist signal was confirmed on other Gi-coupled receptors such as CXCR4.",
                 "heterologous", "human (HEK293 cells per MeSH)", "not stated", "Gilissen 2015. SUCNR1 treated as a Gi-coupled receptor in a cAMP assay; the abstract does not say how the pathway was established."),
       "Gq/11": e(N, "Forskolin-free cAMP assay for Gi-coupled receptors. [title]", "heterologous", "human (HEK293 cells per MeSH)", "not stated",
                  "Nothing on Gq/11 in the abstract. GtoPdb's own Gq/G11 comment counts this paper against the coupling: \"Several authors were unable to confirm the activation of the Gq/G11 in transfected HEK293 cells\" [Sundstrom 2013][Gilissen 2015]. GtoPdb's Gq/G11 mechanism cites 15141213 alone.")})
he_un = "unread (the abstract holds no coupling statement; full text not open: no PMC copy and www.nature.com refused by its robots file)"
he_q = "Here we show that GPR91 (ref. 3), a previously orphan G-protein-coupled receptor (GPCR), functions as a receptor for the citric acid cycle intermediate succinate."
add("SUCNR1", "15141213", AB + "; www.nature.com refused by its robots file", "abstract",
    **{"Gi/o": e(he_un, he_q, note="He et al. 2004. MeSH carries Pertussis Toxin and Cell Line; GtoPdb cites it under both mechanisms."),
       "Gq/11": e(he_un, he_q, note="He et al. 2004. This is the only paper GtoPdb cites for the Gq/G11 mechanism, and the only one of the three on these rows not already read as failing; the Gq/11 rows turn on it.")})
sq = "These results show that GPR91 when expressed in HEK293s cells couples exclusively through the Galpha i pathway and acts through Galpha i not only to inhibit cAMP production but also to increase intracellular Ca(2+) in an inositol phosphate dependent mechanism via PLCbeta activation."
add("SUCNR1", "23770096", AB, "abstract",
    **{"Gi/o": e(F, sq, "heterologous", "human (HEK293s cells per the abstract; receptor species not stated)", "not stated", "Sundstrom 2013. Pertussis toxin on cAMP inhibition, inositol phosphates and dynamic mass redistribution."),
       "Gq/11": e(N, sq, "heterologous", "human (HEK293s cells)", "not stated",
                  "The paper states the opposite of the row: \"couples exclusively through the Galpha i pathway\", with the inositol phosphate and calcium arm pertussis-toxin-sensitive. GtoPdb's Gq/G11 comment cites it as a failure to confirm.")})

# ---------------------------------------------------------------- TACR1
add("TACR1", "20504688", AB, "abstract",
    **{"Gq/11": e(F, "All three receptors belong to the superfamily of G protein coupled receptors and are linked to the phosphoinositide transmembrane-signalling pathway.",
                  "not stated", "review", "not stated", "Guard & Watson 1991, review. Effector only; no G protein named in the abstract."),
       "Gs": e(N, "All three receptors ... are linked to the phosphoinositide transmembrane-signalling pathway.", "not stated", "review", "not stated", "Abstract only. Nothing on cAMP, cyclase or Gs.")})
add("TACR1", "2461321", AB, "abstract",
    **{"Gq/11": e(F, "Tachykinins of different classes (NK1, NK2, NK3) caused the concentration-dependent synthesis of IP3 in rat submandibular acinar cells with the potency rank order of NK1 greater than NK2 greater than NK3. Enhancement of IP3 was not affected by pertussis toxin treatment.",
                  "native", "rat (submandibular acinar cells)", "not stated", "Laniyonu 1988. Effector only, pertussis-toxin-insensitive; no G alpha identified."),
       "Gs": e(N, "The reverse rank order was found in the tachykinin inhibition of isoproterenol-induced cAMP synthesis and this inhibition was abolished by pertussis toxin, an inactivator of the adenylate cyclase Gi regulatory protein.",
               "native", "rat (submandibular acinar cells)", "not stated",
               "The paper's cAMP result is inhibition through Gi, strongest for NK3-type agonists, not stimulation: the opposite of a Gs coupling. A keyword sweep on \"cyclic AMP\" would misread it.")})
add("TACR1", "12065752", AB, "abstract",
    **{"Gq/11": e(F, "As expected, the fusion protein was almost totally silenced with respect to agonist-induced signaling through the normal Gq/G11 and Gs pathways.",
                  "heterologous", "not stated in the abstract (COS cells per MeSH)", "not stated", "Martini 2002. A statement of the receptor's normal pathways in a study of an NK1-arrestin fusion."),
       "Gs": e(F, "As expected, the fusion protein was almost totally silenced with respect to agonist-induced signaling through the normal Gq/G11 and Gs pathways.",
               "heterologous", "not stated in the abstract (COS cells per MeSH)", "not stated", "Martini 2002. Names Gs as a normal NK1 pathway; the measurement behind it is not in the abstract.")})
nq = "The three receptors commonly showed a rapid and marked stimulation in both phosphatidylinositol (PI) hydrolysis and cyclic AMP formation in response to tachykinin interaction. Direct linkage of the three receptors to both phospholipase C and adenylate cyclase was evidenced by the finding that tachykinin, added together with GTP, activated these enzyme activities in membrane preparations"
add("TACR1", "1370820", AB + "; Consensus holds no text for it", "abstract",
    **{"Gq/11": e(F, nq, "heterologous", "not stated in the abstract (receptor cDNAs in CHO cells)", "not stated", "Nakajima 1992. Effector only, GTP-dependent in membranes; no G protein named."),
       "Gs": e(F, nq + " ... The stimulation of cyclic AMP formation was less efficient than that of PI hydrolysis ... (about 1 order of magnitude difference in the effective peptide concentrations).",
               "heterologous", "not stated in the abstract (receptor cDNAs in CHO cells)", "not stated",
               "Nakajima 1992. Effector only: GTP-dependent cyclase stimulation in membranes of transfected CHO cells; Gs is not named. The authors' own wording is that the receptors \"have the potential to couple directly\" to adenylate cyclase.")})
add("TACR1", "8903968", AB, "abstract",
    **{"Gq/11": e(F, "we have developed a cellular screening system that measures the biological activity of receptors coupled to the IP3/DAG signal transduction pathway via the transcriptional activation of a reporter gene",
                  "heterologous", "human receptor in the A20 reporter cell line", "not stated", "Stratowa 1995. Effector only, by a TRE-luciferase reporter."),
       "Gs": e(N, "The neurokinin receptor family is known to modulate phospholipase C activity.", "heterologous", "human receptor in the A20 reporter cell line", "not stated", "Abstract only. Nothing on cAMP, cyclase or Gs.")})

# ---------------------------------------------------------------- VIPR1
VSEC = (" GtoPdb's secondary mechanism (Gi/Go, Gq/G11, identity unknown) cites 8993443, 9223629 and 11353814, none in the table. Of those, 9223629 (transfected CHO) assigns Gi/Go to the VIP1 receptor and Gq to the PACAP I receptor "
        "(\"probably activated the phospholipase C through G proteins of the G(q), and of the G(i)/G(o) families, respectively\") and says \"The maximal stimulation depended on the number of receptor expressed\".")


def vipr1(pmid, gs, sec_q=None, sec_note="Nothing on Gi/o, Gq/11, phospholipase C or calcium in the abstract.", where=AB, held="abstract"):
    add("VIPR1", pmid, where, held,
        **{"Gs": gs,
           "Gi/o": e(N, sec_q or gs["q"], gs["sys"], gs["sp"], gs["dens"], sec_note + VSEC),
           "Gq/11": e(N, sec_q or gs["q"], gs["sys"], gs["sp"], gs["dens"], sec_note + VSEC)})


vipr1("8390245", e(F, "Transfection of the cDNA into COS-7 cells and 293 cells resulted in expression of specific saturable binding of VIP with a Kd of 0.8 nM, and induction of increases in intracellular cAMP by VIP with an EC50 of 1 nM.",
                   "heterologous", "human receptor in COS-7 and 293 cells", "not stated", "Sreedharan 1993. Effector only."))
vipr1("8074647", e(F, "VIP induced increases in intracellular cAMP levels ([cAMP]i) dose-dependently with an EC50 of 0.2 nM in 293 and CHO stable transfectants ... native VIP1 receptors of HT29 cells also increased [cAMP]i and [Ca2+]i",
                   "both", "human (transfected 293 and CHO cells; native HT29 cells)", "about 10^6 receptors per cell in the transfectants; not stated for HT29", "Sreedharan 1994. Effector only."),
      sec_q="VIP induced increases in intracellular cAMP levels ... and concurrently evoked dose-dependent increases in intracellular calcium concentrations ([Ca2+]i) ... Thus recombinant and native human VIP1 receptors both couple to two distinct signal transduction pathways within a single cell type.",
      sec_note="The only paper of the four with a second pathway: a calcium rise, in transfectants at about 10^6 receptors per cell and in native HT29 cells. The abstract names no G protein, reports no toxin and no inositol phosphates, so it does not say which family, if any second one, carries the calcium signal.")
vipr1("208077", e(F, "Vasoactive intestinal peptide (VIP) is a potent and efficient stimulator of adenosine 3':5'-cyclic monophosphate (cAMP) accumulation in a human colon carcinoma cell line, HT 29.",
                  "native", "human (HT 29 and HRT 18 cell lines)", "not stated", "Laburthe 1978. Effector only; predates the cloning of the receptor (HT29 is the line VPAC1 was later cloned from). PMC page holds the abstract and reference list only."),
      where=AB + "; PMC page saved as batch4_pages/f2129675f872132b.html (scanned; abstract only as text)")
vipr1("8791009", e(F, "VIP stimulated cAMP production in Clone 15 cells with an EC50 of 0.20 nM", "heterologous", "human receptor in CHO cells", "Bmax 1.62 pmol/mg protein", "Gaudin 1996. Effector only."))


def main(table, out):
    rows = [r for r in csv.DictReader(open(table, encoding="utf-8"))]
    want = "ADRA2B BDKRB1 CNR1 GNRHR GPR17 GPR39 HTR4 MAS1 MRGPRD QRFPR SUCNR1 TACR1 VIPR1".split()
    cols = ["receptor_gene_symbol", "g_alpha_gene_symbol", "g_alpha_family", "transducer_role", "pubmed_id", "verdict", "quotation",
            "where_read", "held", "system", "species", "receptor_density", "note"]
    n = 0
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            rec = r["receptor_gene_symbol"]
            if rec not in want:
                continue
            for pmid in r["primary_pubmed_id"].split("|"):
                p = P[(rec, pmid)]
                f = p["fam"][r["g_alpha_family"]]
                verdict = f["genes"].get(r["g_alpha_gene_symbol"], f["v"])
                w.writerow([rec, r["g_alpha_gene_symbol"], r["g_alpha_family"], r["transducer_role"], pmid, verdict, f["q"], p["where"], p["held"],
                            f["sys"], f["sp"], f["dens"], f["note"]])
                n += 1
    print(n, "lines")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
