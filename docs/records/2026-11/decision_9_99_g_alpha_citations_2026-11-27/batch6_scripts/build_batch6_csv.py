"""Build batch6.csv for the decision 9.99 pass (27 November 2026, Fable 5.2).

Holds every verdict of the pass. One output line per table row and PMID. Reads the committed
configs/admitted_receptor_g_alpha_coupling.csv (path given as argv[1]) and writes argv[2].

Verdict vocabulary (the brief's): supports; supports the family but not the gene; does not support;
not about this receptor; unread (reason). The convention is batch 4's: "effector only" in a note means the
paper shows the family's canonical effector response (cyclase inhibition or stimulation, inositol phosphates)
and neither names nor tests a G protein; a calcium rise alone is not counted as identifying a family unless the
paper itself attributes it to the family with a toxin control.
"""
import csv
import sys

S = "supports"
F = "supports the family but not the gene"
N = "does not support"
X = "not about this receptor"

AB = "PubMed abstract (PubMed connector, 27 Nov 2026)"

P = {}


def add(rec, pmid, where, held, **fam):
    P[(rec, pmid)] = dict(where=where, held=held, fam=fam)


def e(v, q, system="not stated", sp="not stated", dens="not stated", note="", genes=None):
    return dict(v=v, q=q, sys=system, sp=sp, dens=dens, note=note, genes=genes or {})


# ---------------------------------------------------------------- ADORA2B (Gs primary, Gq/11 secondary)
ql = ("stably overexpressed (to >20,000 fmol/mg protein) in human embryonic kidney 293 cells (HEK-A(2B)) ... NECA or ... (IB-MECA) stimulate inositol trisphosphates and calcium accumulation in HEK-A(2B) or HEK-A(3) cells, "
      "respectively, but only the A(3) response is prevented by pertussis toxin. In human HMC-1 mast cells, A(2B)AR activation stimulates calcium mobilization and cAMP accumulation. We conclude that HEK-A(2B) cells and HMC-1 mast cells "
      "possess A(2B)AR glycoproteins that are coupled to both G(q/11) and G(s).")
add("ADORA2B", "10496952", AB, "abstract",
    **{"Gs": e(F, ql, "both", "human (recombinant receptor in HEK 293; endogenous in the HMC-1 mast cell line)", ">20,000 fmol/mg protein in HEK-A2B; not stated for HMC-1",
               "Linden 1999. cAMP accumulation; Gs named as the conclusion, no G alpha measured in the abstract."),
       "Gq/11": e(F, ql, "both", "human (recombinant receptor in HEK 293; endogenous in the HMC-1 mast cell line)", ">20,000 fmol/mg protein in HEK-A2B; not stated for HMC-1",
                  "Linden 1999. Gq/11 is the authors' conclusion from pertussis-toxin-insensitive IP3 and calcium in HEK cells overexpressing the receptor, and from calcium mobilization in HMC-1 cells; no G alpha is identified in the abstract. "
                  "The heterologous density is the highest kind decision 9.109's caution names. Full text not open (no PMC copy, no DOI in the PubMed record).")})
qf = ("NECA, but not CGS21680, increases inositol phosphate formation and intracellular calcium mobilization through a cholera and pertussis toxin-insensitive mechanism. In conclusion, both A2a and A2b receptors are present in HMC-1 cells "
      "and are coupled to adenylate cyclase. In addition, A2b receptors are coupled to phospholipase C and evoke IL-8 release.")
FEO = AB + "; PMC page PMC185836 saved as batch6_pages/b2e89a4281c59f1e.html (scanned article: abstract and reference list only as text)"
add("ADORA2B", "7560091", FEO, "abstract",
    **{"Gs": e(F, qf, "native", "human (HMC-1 mast cell line, endogenous receptor)", "not stated", "Feoktistov & Biaggioni 1995. Effector only: cAMP increase; the receptor is identified by agonist profile (NECA vs CGS21680), not by cloning."),
       "Gq/11": e(F, qf, "native", "human (HMC-1 mast cell line, endogenous receptor)", "not stated",
                  "Feoktistov & Biaggioni 1995. Inositol phosphates and calcium, insensitive to cholera and pertussis toxin; no G alpha named in the abstract. Endogenous receptor in a human tumour-derived mast cell line; "
                  "the A2B identity rests on agonist and xanthine pharmacology.")})

# ---------------------------------------------------------------- CHRM2 (Gi/o primary; Gq/11 and Gs secondary)
CH_SEC = (" GtoPdb's secondary mechanism (Gs family, Gq/G11 family) cites 17065363 (Michal 2007) and 17392404 (Griffin 2007), neither in the table. Michal: \"intact Chinese hamster ovary (CHO) cells expressing human M(2) receptors\", "
          "Gs alpha siRNA abolished cAMP stimulation \"induced by 1 mM carbachol\" and \"Removal of the G(q),G(11), or both alpha subunits reduced this response by 78, 54, and 92%\"; Griffin: \"stimulation of phosphoinositide hydrolysis "
          "through G(alpha15) in HEK 293T cells\" and Gs \"in CHO cells treated with pertussis toxin\". Both heterologous; abstracts only.")
qm = ("We found that both the chick and human m2 mAChRs can couple to Gi alpha-1, Gi alpha-2, Gi alpha-3, and G(o)alpha ... Both the G(o)1 and G(o)2 forms of the G(o)alpha subunit were effective in reconstituting coupling of the m2 and m4 "
      "mAChRs to inhibit adenylyl cyclase activity.")
add("CHRM2", "7608168", AB, "abstract",
    **{"Gi/o": e(F, qm, "heterologous", "human and chicken receptors (transfection with a CRE-luciferase reporter; cell line not named in the abstract)", "not stated",
                 "Migeon 1995. Reconstitution by co-expressed G alpha subunits: Gi alpha-1, -2, -3 and Go alpha named; GNAZ and the transducins not addressed.",
                 genes={"GNAI1": S, "GNAI2": S, "GNAI3": S, "GNAO1": S}),
       "Gq/11": e(N, qm, "heterologous", "human and chicken receptors", "not stated", "Abstract only. The paper is about inhibition of adenylyl cyclase through Gi and Go alpha subunits; nothing on phospholipase C or Gq/11." + CH_SEC),
       "Gs": e(N, qm, "heterologous", "human and chicken receptors", "not stated", "Abstract only. Nothing on cyclase stimulation or Gs." + CH_SEC)})
qp = ("We show that the HM2 and HM3 mAChRs efficiently inhibit adenylyl cyclase activity but poorly activate PI hydrolysis. In contrast, the HM1 and HM4 mAChRs strongly activate PI hydrolysis, but do not inhibit adenylyl cyclase, "
      "and in fact can substantially elevate cAMP levels.")
add("CHRM2", "2841607", AB, "abstract",
    **{"Gi/o": e(F, qp, "heterologous", "human receptor \"expressed individually in a cell lacking endogenous mAChRs\" (cell line not named in the abstract)", "not stated", "Peralta 1988. Effector only: cyclase inhibition; no G protein named, no toxin."),
       "Gq/11": e(F, qp, "heterologous", "human receptor \"expressed individually in a cell lacking endogenous mAChRs\" (cell line not named in the abstract)", "not stated",
                  "Peralta 1988. Effector only, and weak: HM2 \"poorly activate[s] PI hydrolysis\"; no G protein named and no toxin, so the abstract does not say that Gq/11 rather than a Gi/o beta-gamma route carries it. "
                  "This is the only table citation with anything for a second family, and it is transfected-only. Full text (Nature) not open." + CH_SEC),
       "Gs": e(N, qp, "heterologous", "human receptor in a transfected cell line", "not stated",
               "TRAP: the cAMP elevation in this abstract is about HM1 and HM4, not HM2 (\"the HM1 and HM4 mAChRs ... can substantially elevate cAMP levels\"); for HM2 it reports only cyclase inhibition and weak PI hydrolysis." + CH_SEC)})

# ---------------------------------------------------------------- CRHR2 (Gs primary; Gq/11 secondary)
CR_SEC = (" GtoPdb's Gq/G11 mechanism for CRF2 cites one paper, 15450949 (Dautzenberg 2004), which is not in the table, with the curators' comment \"So far only conclusively shown for recombinant expression systems\"; its abstract: "
          "\"In SK-N-MC cells, neither CRF receptor stimulated calcium mobilization ... In contrast, intracellular calcium was strongly mobilized by agonist stimulation of hCRF1 and hCRF2(a) receptors in HEK293 cells\", both lines being stably transfected "
          "and \"highly expressed\", and no G alpha identified.")


def crhr2(pmid, gs, where=AB, held="abstract", q_note="Abstract only. Nothing on phospholipase C, inositol phosphates, calcium or Gq/11."):
    add("CRHR2", pmid, where, held, **{"Gs": gs, "Gq/11": e(N, gs["q"], gs["sys"], gs["sp"], gs["dens"], q_note + CR_SEC)})


crhr2("9326293", e(N, "EC50 values of 39.7 and 1.1 nM were found for sauvagine and for human/rat CRF or xenopus CRF, respectively, when the cyclic AMP production in HEK 293 cells stably transfected with xCRF-R1 was determined.",
                   "heterologous", "Xenopus laevis receptors in HEK 293 cells", "not stated",
                   "Dautzenberg 1997. Abstract only. The receptors are Xenopus, and the abstract's cAMP assay is on the type 1 receptor (xCRF-R1); for xCRF-R2 it reports binding only. Whether the full text shows cAMP for xCRF-R2 is not known (not open)."))
crhr2("7846062", e(F, "When expressed in mouse Ltk- cells, this receptor stimulates cAMP production in response to CRF and known CRF-like agonists.", "heterologous", "rat receptor in mouse Ltk- cells", "not stated", "Lovenberg 1995. Effector only."),
      where=AB + "; PMC page PMC42715 saved as batch6_pages/b0771ca4bb932180.html (scanned article: abstract and reference list only as text)")
crhr2("7755719", e(F, "These effects are elicited by binding to specific high-affinity receptors, which are coupled to guanine nucleotide stimulatory factor (Gs)-response pathways.", "not stated", "mouse receptor", "not stated",
                   "Kishimoto 1995. The Gs sentence in the abstract is background about CRF receptors in general; the abstract reports no functional assay of the new heart/muscle receptor itself."),
      where=AB + "; PMC page PMC42647 saved as batch6_pages/5db0bd7301ab5619.html (scanned article: abstract and reference list only as text)")
crhr2("11416224", e(F, "Comparisons of the binding affinities and potencies for stimulating cAMP accumulation in cells stably expressing the human CRF-R1, rat CRF-R2alpha, and mouse CRF-R2beta are shown in Table 1 ... Ucn II and Ucn III are able to activate "
                       "endogenous CRF-R2beta at sub- or low nanomolar concentrations of ligand (Fig. 2A).",
                    "both", "rat and mouse receptors in CHO cells; endogenous CRF-R2beta in rat A7r5 aortic smooth muscle cells", "not stated", "Lewis 2001. Effector only: cAMP accumulation; no G protein named."),
      where="PMC page PMC34709 read with experiments/read_public_page.py, saved batch6_pages/50afe6f6cd06ebb3.html (Results; cAMP Assay in Methods)", held="full text",
      q_note="Full text searched for phospholipase, inositol, calcium and Gq: no occurrence. The paper measures cAMP only.")
crhr2("7565810", e(F, "Functional studies using CRH-R2-transfected cells indicate that CRH and the CRH-related amphibian peptide, sauvagine, bind with high affinity to CRH-R2 and stimulate intracellular accumulation of cAMP.",
                   "heterologous", "mouse receptor in transfected cells", "not stated", "Stenzel 1995. Effector only. PubMed's abstract is truncated at 250 words."))
crhr2("8536644", e(F, "Cells transfected with the full-length human CRF2 receptor cDNA responded to rat/human CRF and sauvagine by increasing the intracellular cAMP level, with EC50 values of approximately 20 and 1 nM, respectively.",
                   "heterologous", "human receptor in transfected cells", "not stated", "Liaw 1996. Effector only."))
crhr2("9199241", e("unread (the abstract names no assay: \"Its functional response to human urocortin was demonstrated after stable expression in HEK-293 cells\"; full text not open)",
                   "Its functional response to human urocortin was demonstrated after stable expression in HEK-293 cells.", "heterologous", "human CRF2beta in HEK-293 cells", "not stated", "Valdenaire 1997."),
      q_note="Abstract only; it names no second messenger at all.")
crhr2("9717834", e("unread (the abstract names no assay: \"responds in a dose-dependent manner to CRF and related peptides\"; full text not open)",
                   "When expressed in 293-EBNA (Epstein-Barr nuclear antigen) cells, the CRF2gamma receptor responds in a dose-dependent manner to CRF and related peptides", "heterologous", "human CRF2gamma in 293-EBNA cells", "not stated", "Kostich 1998."),
      q_note="Abstract only; it names no second messenger at all.")
crhr2("10336722", e(F, "EC50 values were substantially lower for urocortin-and sauvagine-stimulated than for h/rCRF-and oCRF-stimulated cyclic AMP accumulation in HEK293 cells stably transfected with tCRF-R2alpha or tCRF-R2beta cDNAs.",
                    "heterologous", "tree shrew (Tupaia belangeri) receptors in HEK293 cells", "not stated", "Palchaudhuri 1999. Effector only; not the human receptor."))

# ---------------------------------------------------------------- FFAR2 (Gq/11 primary; Gi/o secondary)
CONS = "Consensus connector full text (chars 0-{} of {}; saved batch6_pages/consensus_lepoul2003_brown2003.txt; read by targeted search, the remainder not fetched)"
add("FFAR2", "12496283", CONS.format("39,558", "46,419") + ", Results", "full text",
    **{"Gq/11": e(F, "Treatment with PTX had no significant effect on either the magnitude or EC50 of the [Ca2+]i response to acetate in HEK293 cells expressing GPR43 ... hGPR43 could activate Gpa1p/G alpha chimeras containing the C termini of mammalian "
                     "G alpha 12, G alpha 13, G alpha 14, G alpha i1, and G alpha i3 (Fig. 1 B) ... this suggests that GPR43 may activate the Gi, Gq, and G12 families of G proteins.",
                  "heterologous", "human receptor in HEK293 cells and in yeast", "not stated",
                  "Brown 2003. A pertussis-toxin-insensitive calcium response plus a yeast chimera carrying the five C-terminal residues of G alpha 14; no mammalian Gq-family alpha subunit is identified, and the Gpa1p/G alpha q and G alpha 16 strains are not "
                  "among those listed as activated."),
       "Gi/o": e(F, "hGPR43 could activate Gpa1p/G alpha chimeras containing the C termini of mammalian G alpha 12, G alpha 13, G alpha 14, G alpha i1, and G alpha i3 (Fig. 1 B) ... we introduced hGPR43 into HEK293T cells by cotransfection in combination "
                    "with the G i/o family protein G alpha o1. Acetate provoked dose-dependent increases in [35S]GTPgammaS binding in membranes prepared from these cells (Fig. 3). Acetate responses mediated by hGPR43 could also be detected in X. laevis oocytes "
                    "upon coexpression with GIRK G protein-regulated potassium channels.",
                 "heterologous", "human receptor in yeast, HEK293T cells and Xenopus oocytes", "not stated",
                 "Brown 2003. Every Gi/o observation is with the transducer supplied: yeast chimeras with the C-terminal five residues of G alpha i1 and i3, G alpha o1 co-transfected, GIRK co-injected. No native-tissue Gi/o observation. "
                 "The same yeast panel also lit the G alpha 12 and 13 chimeras, a family the table has no FFAR2 row for.")})
add("FFAR2", "12684041", AB, "abstract",
    **{"Gq/11": e(N, "Upon ligand stimulation, the receptor mobilized intracellular calcium in both a recombinant system as well as in human granulocytes.", "both", "human and mouse receptors (recombinant); human granulocytes", "not stated",
                  "Nilsson 2003. Abstract only. A calcium rise alone, with no toxin, no inositol phosphates and no G protein named; by the convention above it does not identify a family."),
       "Gi/o": e(N, "Upon ligand stimulation, the receptor mobilized intracellular calcium in both a recombinant system as well as in human granulocytes.", "both", "human and mouse receptors (recombinant); human granulocytes", "not stated",
                 "Abstract only. Nothing on cyclase inhibition, pertussis toxin or Gi/o.")})
add("FFAR2", "12711604", CONS.format("39,780", "49,919") + ", Results \"Intracellular Coupling of GPR41 and GPR43\"; abstract through the PubMed connector", "full text",
    **{"Gq/11": e(F, "PTX abolished the response of GPR41 but not of GPR43 (Fig. 4, C and D). This suggested a unique G i/o coupling for GPR41 and a dual coupling through the G i/o and G q families for GPR43 ... transient expression of GPR43 in COS-7 cells "
                     "led to the accumulation of inositol phosphate products in a PTX-independent mechanism ... [neutrophils] This calcium-mobilizing effect was not sensitive to PTX",
                  "both", "human receptor in CHO-K1 and COS-7 cells; human neutrophils", "not stated (no binding assay)",
                  "Le Poul 2003. Gq is inferred from pertussis-toxin-insensitive inositol phosphates (COS-7) and calcium (CHO-K1; native neutrophils); no G alpha identified."),
       "Gi/o": e(F, "investigated in CHO-K1 cells expressing the human receptors but devoid of aequorin or additional coupling proteins such as G alpha 16 (CHO/GPR43 and CHO/GPR41 cells). We first demonstrated that both receptors coupled negatively "
                    "to adenylyl cyclase through a Pertussis toxin-sensitive G protein (G i/o class) ... A [35S]GTPgammaS binding assay was used alternatively ... PTX treatment inhibited the response to SCFAs for both receptors.",
                 "heterologous", "human receptor in CHO-K1 cells", "not stated (no binding assay)",
                 "Le Poul 2003. Pertussis-toxin-sensitive cyclase inhibition, GTPgammaS binding and ERK1/2 in stably transfected CHO-K1 cells. In the part read, the one native observation (neutrophil calcium) is pertussis-toxin-insensitive, "
                 "so it is not a native Gi/o observation.")})

# ---------------------------------------------------------------- GALR2 (Gq/11 primary; Gi/o and G12/13 secondary)
GA_GT = (" GtoPdb's secondary mechanism (Gi/Go family, G12/G13 family) cites 9578584, 9685625 and 9281594 (Wang 1997, not in the table), and its comment calls the coupling \"somewhat controversial\".")


def galr2(pmid, gq, gi=None, g12=None, where=AB, held="abstract"):
    gi = gi or e(N, gq["q"], gq["sys"], gq["sp"], gq["dens"], "Abstract only. Nothing on cyclase inhibition, pertussis-toxin-sensitive signalling or Gi/o." + GA_GT)
    g12 = g12 or e(N, gq["q"], gq["sys"], gq["sp"], gq["dens"], "Abstract only. Nothing on G12/13 or Rho." + GA_GT)
    add("GALR2", pmid, where, held, **{"Gq/11": gq, "Gi/o": gi, "G12/13": g12})


galr2("9880084", e(F, "hGALR2, along with rGALR2, can be distinguished from the other cloned galanin receptors by ... a primary signaling mechanism involving phosphatidyl inositol hydrolysis and calcium mobilization.",
                   "heterologous", "human receptor (cloned and expressed; MeSH CHO Cells)", "not stated", "Borowsky 1998. Effector only."))
BROKEN = ("BROKEN REFERENCE. PMID 9578584 is Davis TM, McFail-Isom L, Keane E, Williams LD, \"Melting of a DNA hairpin without hyperchromism\", Biochemistry 37(19):6975-8 (1998), doi:10.1021/bi980047l - physical chemistry of an oligonucleotide, "
          "no receptor in it. GtoPdb's own reference 20476 for target 244 carries this PMID with these authors, so the error is GtoPdb's and GPCRdb and the table inherited it. The paper meant is almost certainly PMID 9578554, "
          "Wang S, Hashemi T, Fried S, Clemmons AL, Hawes BE, \"Differential intracellular signaling of the GalR1 and GalR2 galanin receptor subtypes\", Biochemistry 37(19):6711-7, doi:10.1021/bi9728405: same journal, same issue, one digit apart. "
          "Its abstract (CHO and COS-7 cells; nothing asserted from it for this row since it is not the table's citation): \"GalR2 is capable of stimulating signaling which is consistent with activation of Go, Gq/G11, and Gi\"; nothing on G12/13.")
bq = "UV absorbance spectroscopy is the most common method for detecting nucleic acid structural transitions and obtaining thermodynamic parameters."
galr2("9578584", e(X, bq, note=BROKEN), e(X, bq, note=BROKEN), e(X, bq, note=BROKEN))
qfa = ("In HEK-293 cells, human GALR2 couples both to Galphaq/11 to stimulate phospholipase C and increase intracellular calcium levels and to Galphai/o to inhibit forskolin-stimulated intracellular cAMP accumulation.")
galr2("9685625", e(F, qfa, "heterologous", "human receptor stably expressed in HEK-293 cells", "not stated", "Fathi 1998. The abstract names G alpha q/11 as the route of the phospholipase C response; how it was identified is not in the abstract."),
      e(F, qfa, "heterologous", "human receptor stably expressed in HEK-293 cells", "not stated",
        "Fathi 1998. Inhibition of forskolin-stimulated cAMP in a transfected line; the abstract names G alpha i/o without a toxin or a G alpha measurement. No native-tissue observation." + GA_GT))
galr2("9427506", e(F, "Galanin increases intracellular inositol phosphate levels in HEK 293 cells expressing the rat GALR2 receptor via a pertussis toxin-insensitive G-protein.", "heterologous", "rat receptor in HEK 293 cells", "not stated",
                   "Fathi 1997. Inferred from pertussis-toxin-insensitive inositol phosphates; no G alpha identified. Rat receptor."))
galr2("9832122", e(F, "In binding studies utilizing membranes from COS-7 cells transfected with mouse GalR2 cDNA, the receptor displayed high affinity (K(D) = 0.47 nM) and saturable binding with 125I-galanin (Bmax = 670 fmol/mg). ... Receptor activation by "
                      "galanin in COS-7 cells stimulated phosphoinositide metabolism, which was not reversed by pertussis toxin.", "heterologous", "mouse receptor in COS-7 cells", "Bmax 670 fmol/mg",
                   "Pang 1998. Inferred from pertussis-toxin-insensitive phosphoinositide metabolism. Mouse receptor."),
      e(N, "Receptor activation by galanin in COS-7 cells stimulated phosphoinositide metabolism, which was not reversed by pertussis toxin.", "heterologous", "mouse receptor in COS-7 cells", "Bmax 670 fmol/mg",
        "Abstract only: nothing on cyclase inhibition. GtoPdb's own comment lists this paper (its reference 20466) among the \"Several studies [that] demonstrate no alterations in forskolin-stimulated cAMP accumulation following galanin exposure\", "
        "i.e. as a negative for Gi/o." + GA_GT))
galr2("9305929", e(F, "Activation of GALR2 receptors with porcine galanin and other galanin analogues increased inositol phospholipid turnover and intracellular calcium levels in stably transfected Chinese hamster ovary cells and generated "
                      "calcium-activated chloride currents in Xenopus oocytes, suggesting that the rat GALR2 receptor is primarily coupled to the activation of phospholipase C.", "heterologous", "rat receptor in CHO cells and Xenopus oocytes", "not stated",
                   "Smith 1997. Effector only. Rat receptor."),
      e(N, "suggesting that the rat GALR2 receptor is primarily coupled to the activation of phospholipase C.", "heterologous", "rat receptor in CHO cells and Xenopus oocytes", "not stated",
        "Abstract only: nothing on cyclase inhibition. GtoPdb's own comment lists this paper (its reference 14067) among the \"Several studies [that] demonstrate no alterations in forskolin-stimulated cAMP accumulation following galanin exposure\", "
        "i.e. as a negative for Gi/o." + GA_GT))
qw = ("We identified the galanin receptor type 2 (GALR2) as the only galanin receptor expressed in H69 and H510 cells. Photoaffinity labeling of G proteins in H69 cell membranes revealed that GALR2 activates G proteins of three subfamilies: "
      "G(q), G(i), and G(12). In H69 cells, galanin-induced Ca2+ mobilization was pertussis toxin-insensitive.")
WSP = "human (endogenous receptor in H69 small cell lung cancer cells; transfected HEK293, COS-7 and Swiss 3T3 cells for the supporting assays)"
galr2("10980593", e(F, qw, "both", WSP, "not stated", "Wittau 2000. Photoaffinity labelling of G proteins in membranes of a tumour line expressing the receptor endogenously; the abstract gives subfamilies, not the alpha subunits labelled."),
      e(F, qw + " ... In support of G(i) coupling, stimulation of GALR2 expressed in HEK293 cells inhibited isoproterenol-induced cAMP accumulation and raised cAMP levels in COS-7 cells when coexpressed with a chimeric G alpha(S)-G alpha(i) protein",
        "both", WSP, "not stated",
        "Wittau 2000. The only table citation with a Gi/o observation outside a transfected line: photoaffinity labelling in H69 membranes (a human tumour cell line, not normal tissue). The cAMP evidence is in transfected HEK293 and with a chimeric G alpha in COS-7."),
      e(F, qw + " ... In H69 cells, galanin activated the monomeric GTPase RhoA and induced stress fiber formation in Swiss 3T3 cells expressing GALR2. Thus, we provide the first direct evidence that ... galanin, interacting with GALR2, "
        "simultaneously activates multiple classes of G proteins and signals through the G(q) phospholipase C/calcium sequence and a G(12)/Rho pathway.",
        "both", WSP, "not stated",
        "Wittau 2000. The ONLY table citation for G12/13. Photoaffinity labelling and RhoA activation in H69 membranes and cells (endogenous receptor, human tumour line); stress fibres in transfected Swiss 3T3. The abstract says \"G(12)\" as a subfamily; "
        "which of G alpha 12 and 13 was labelled is not in the abstract. Full text (Oncogene) not open to the reader."))

# ---------------------------------------------------------------- GPR55 (Gq/11 and G12/13 both primary)
RY = "PMC page PMC2095107 read with experiments/read_public_page.py, saved batch6_pages/f828c30d78fdba2c.html (Results, \"G-protein coupling\" paragraph; Discussion)"
add("GPR55", "17876302", RY, "full text",
    **{"G12/13": e(F, "the G13 peptide dose dependently inhibited GTPgammaS binding suggesting that this peptide makes a specific interaction with GPR55 and prevents the receptor coupling to and activating G13 (Figure 6a) ... anti-Galpha13 prevented "
                      "GTPgammaS binding in a dose-dependent manner ... GPR55 appears to be G13 coupled at least in the recombinant systems we have tested.",
                   "heterologous", "human receptor transiently (and stably) expressed in HEK293s cells", "not stated (no Bmax reported)",
                   "Ryberg 2007. G alpha 13 identified by C-terminal peptide and antibody block of GTPgammaS binding, and by G alpha 13 co-transfection augmenting the signal. G alpha 12 was not among the peptides or antibodies "
                   "(G alpha 13, i1/2, i3 and s), so the GNA12 row has the family only.",
                   genes={"GNA13": S}),
       "Gq/11": e(N, "We also tested GPR55-expressing HEK293s cells using FLIPR to determine whether there was evidence of a calcium signal that could be indicative of Gq coupling. No agonist-mediated calcium signalling was detected when compared "
                     "to untransfected cells suggesting that Gq was not coupling to GPR55.",
                  "heterologous", "human receptor in HEK293s cells", "not stated (no Bmax reported)",
                  "THE PAPER ARGUES AGAINST THE ROW. It is the only citation on GPR55's four Gq/11 rows. GtoPdb's own comment credits Gq and G12 to another paper (\"Examination of its signaling pathway in HEK293 cells transiently expressing GPR55 "
                  "found the calcium increase to involve Gq, G12, RhoA ...\"), which is Lauckner et al. 2008, PMID 18263732 (GtoPdb reference 11667; the comment's tag reads 11668, which is a 2007 review), heterologous and not in the table.")})

# ---------------------------------------------------------------- HTR2A (Gq/11 primary; Gi/o secondary)
add("HTR2A", "11976386", AB, "abstract",
    **{"Gq/11": e(F, "The vast majority (>80%) of these neurons had detectable levels of 5-HT(2A) or 5-HT(2C) receptor mRNA ... The L-type channel modulation was blocked by disruption of G(alphaq) signaling or by inhibition of phospholipase Cbeta. ... "
                     "These findings argue that 5-HT(2) receptors couple through G(alphaq) proteins",
                  "native", "rat (acutely isolated prefrontal pyramidal neurons)", "not stated",
                  "Day 2002. Native neurons, and G alpha q is named; but the receptor is the 5-HT2 class (2A or 2C mRNA in the cells, 5-HT2 agonists), not 5-HT2A alone, so the gene is not marked as supported for this receptor. Rat."),
       "Gi/o": e(N, "These findings argue that 5-HT(2) receptors couple through G(alphaq) proteins to trigger a phospholipase Cbeta/inositol trisphosphate signaling cascade", "native", "rat (prefrontal pyramidal neurons)", "not stated",
                 "Abstract only. Nothing on Gi/o, pertussis toxin or cyclase. GtoPdb cites this paper for Gq/G11 only; its Gi/Go ref is 7651356 alone.")})
qg = ("Second messenger coupling of the 5-hydroxytryptamine (5-HT)2A receptor endogenous to cultured rat glomerular mesangial cells was studied. 5-HT induced an increase in total inositol phosphate levels ... insensitive to pertussis toxin "
      "... Inhibition of cAMP accumulation in intact cells and of adenylyl cyclase activity in washed membranes was (> 50%) sensitive to pertussis toxin, implicating Gi alpha or Go alpha subunits in the inhibitory signal.")
add("HTR2A", "7651356", AB, "abstract",
    **{"Gq/11": e(F, qg, "native", "rat (cultured glomerular mesangial cells, endogenous receptor)", "not stated", "Garnovskaya 1995. Inferred from pertussis-toxin-insensitive inositol phosphates; no G alpha identified."),
       "Gi/o": e(F, qg, "native", "rat (cultured glomerular mesangial cells, endogenous receptor)", "not stated",
                 "Garnovskaya 1995. The only citation for the Gi/o rows. Endogenous receptor in cultured rat cells; pertussis-toxin sensitivity was partial (\">50%\"), the 2A identity rests on antagonists (ketanserin, ritanserin, spiperone), and the authors' own "
                 "wording is \"can be permissive in its coupling\". Not the human receptor. Full text (Mol Pharmacol, no DOI in the PubMed record) not open.")})

# ---------------------------------------------------------------- NPY4R (Gi/o primary; Gq/11 secondary)
qmi = ("All Y receptors activated preferentially Gi2, but only Y2 and Y4 receptors activated Gq. ... Contraction induced by Y2 and Y4 agonists was not affected by 0 Ca2+, Ca2+ channel blockers, or pertussis toxin (PTx), but it was abolished by "
       "thapsigargin, U73122 ... The study demonstrates coexpression of Y1, Y2, and Y4 receptors on smooth muscle negatively coupled to adenylyl cyclase via Gi2. Coupling of Y2 and Y4 receptors to Gq determines their ability to induce IP3-dependent "
       "Ca2+ release and initiate contraction.")
add("NPY4R", "15308651", AB, "abstract",
    **{"Gi/o": e(F, qmi, "native", "rabbit (smooth muscle cells; MeSH Rabbits)", "not stated", "Misra 2004. Gi2 is named; the other Gi/o members are not addressed in the abstract. Y4 is addressed with pancreatic polypeptide in cells that co-express Y1, Y2 and Y4.",
                 genes={"GNAI2": S}),
       "Gq/11": e(F, qmi, "native", "rabbit (smooth muscle cells; MeSH Rabbits)", "not stated",
                  "Misra 2004. The only citation for the Gq/11 rows (and GtoPdb's only one). Native smooth muscle, not human; \"activated Gq\" is stated but the abstract does not give the method or say which of G alpha q and 11, "
                  "and the Y4 response is defined by the agonist pancreatic polypeptide and selective receptor protection in cells co-expressing three Y receptors. Full text (JPET) not open to the reader.")})
add("NPY4R", "10640301", AB, "abstract",
    **{"Gi/o": e(F, "one class of binding site was identified ... with a K(d) value of 0. 26 nM and a B(max) value of 1.44 pmol/mg protein ... The inhibitory effect of hPP was abolished when cells were incubated with pertussis toxin, indicating a "
                    "pertussis toxin-sensitive G(i) protein-mediated event.", "heterologous", "human receptor in CHO cells", "Bmax 1.44 pmol/mg protein", "Voisin 2000. Pertussis-toxin-sensitive cyclase inhibition; no G alpha identified."),
       "Gq/11": e(N, "the natural peptides hPP, hPYY, and hNPY inhibited forskolin-stimulated cAMP production in clone 29 cells", "heterologous", "human receptor in CHO cells", "Bmax 1.44 pmol/mg protein",
                  "Abstract only. Nothing on phospholipase C, calcium or Gq. GtoPdb cites this paper for Gi/Go only.")})
add("NPY4R", "9210181", AB, "abstract",
    **{"Gi/o": e("unread (the abstract reports \"[cAMP] radioimmunoassays\" without saying whether cAMP falls; full text not open)",
                 "Structure-activity profiles derived from 125I-PP binding assays and [cAMP] radioimmunoassays reveal a selective receptor interaction with rat PP vs. neuropeptide Y (NPY) or peptide YY (PYY).",
                 "heterologous", "rat and human receptor clones (expression system not named in the abstract)", "not stated", "Walker 1997."),
       "Gq/11": e(N, "Structure-activity profiles derived from 125I-PP binding assays and [cAMP] radioimmunoassays", "heterologous", "rat and human receptor clones", "not stated",
                  "Abstract only. A cAMP assay; nothing on phospholipase C, calcium or Gq. GtoPdb cites this paper for Gi/Go only.")})

# ---------------------------------------------------------------- OPN4 (Gq/11 and Gi/o both primary)
BA = "PMC page PMC3619500 read with experiments/read_public_page.py, saved batch6_pages/cd0d8985db8e5e8d.html (Results sections a-c; Discussion)"
add("OPN4", "23554393", BA, "full text",
    **{"Gq/11": e(F, "Not only was the human melanopsin-driven calcium response insensitive to pertussis toxin (data not shown) ... The most parsimonious explanation is that this fast calcium response is a direct consequence of activation of a Gq family "
                     "alpha subunit ... at least under heterologous expression in HEK293 cells, human melanopsin exhibits robust Gq/11 signalling, while exhibiting some ability to interact with Gi/o",
                  "heterologous", "human melanopsin transiently expressed in HEK293 cells (also mouse, amphioxus and chicken melanopsins)", "not stated",
                  "Bailes & Lucas 2013. Inferred from an aequorin calcium response that is pertussis-toxin-insensitive, with Gs excluded by a cAMP reporter; no G alpha identified and no inositol phosphate assay. No native observation of the human pigment."),
       "Gi/o": e(F, "Cells expressing human melanopsin also showed a small but reproducible decrease in luminescence in the first minute following light exposure ... suggesting that this pigment may be capable of interacting with a Gi family G-protein. "
                    "... pre-treatment with 100 ng ml-1 pertussis toxin for 18 h inhibited this light response in cells containing either melanopsin or rod opsin",
                 "heterologous", "human melanopsin transiently expressed in HEK293 cells", "not stated",
                 "Bailes & Lucas 2013. A small pertussis-toxin-sensitive fall in forskolin-raised cAMP in transfected HEK293 cells; no G alpha identified. The authors' own weight: \"some ability to interact with Gi/o\" and \"as G-protein selectivity "
                 "could be cell-type-dependent, it is safest simply to conclude that both Gq/11 than Gi/o are viable origins\". The row's role is primary in the table, but the paper ranks it below Gq/11; and it notes natively \"ipRGCs contain this pigment "
                 "at very low density\". The transducin rows (GNAT1-3) get nothing specific here: the paper's Gt statement is about mouse melanopsin \"when purified in vitro [25]\", by citation.")})

# ---------------------------------------------------------------- P2RY2 (Gq/11 primary; Gi/o and G12/13 secondary)
P2_SEC = (" GtoPdb's secondary mechanism (Gi/Go family, G12/G13 family) cites 16186116 (Bagchi 2005) and 17452627 (Liao 2007), neither in the table; both are \"human P2Y(2)R expressed in 1321N1 astrocytoma cells\" (heterologous), "
          "reporting activation of Go and of G12 that requires the receptor's interaction with alpha v integrins; abstracts only (the PMC page for Liao 2007 answered with a check that the visitor is human).")


def p2ry2(pmid, gq, where=AB, held="abstract"):
    add("P2RY2", pmid, where, held,
        **{"Gq/11": gq,
           "Gi/o": e(N, gq["q"], gq["sys"], gq["sp"], gq["dens"], "Abstract only. Nothing on Gi/o or pertussis toxin; GtoPdb cites this paper for Gq/G11 only." + P2_SEC),
           "G12/13": e(N, gq["q"], gq["sys"], gq["sp"], gq["dens"], "Abstract only. Nothing on G12/13 or Rho; GtoPdb cites this paper for Gq/G11 only." + P2_SEC)})


p2ry2("17609252", e(F, "The use of a specific pharmacological inhibitor (YM-254890), the depletion of G alpha(q/11) by siRNA, or the expression of a constitutively active G alpha(q/11) mutant (Q209L) show that activation of G alpha(q/11) is responsible "
                       "for these ATP/UTP-induced effects.", "native", "human keratinocytes (MeSH also lists a tumour cell line)", "not stated",
                    "Taboubi 2007. G alpha q/11 named as a pair and removed by siRNA; GNA14 and GNA15 not addressed.", genes={"GNAQ": S, "GNA11": S}))
p2ry2("17291397", e(F, "The activation of I(Cl.UTP) was sensitive to protein kinase C (PKC) inhibitor, phospholipase C (PLC) inhibitor, intracellular GDPbetaS (nonhydrolyzable GDP analogue) or anti-Gq/11 antibody. ... through Gq/11-coupled P2Y2 "
                       "receptor-PLC-PKC signaling and ATP hydrolysis in mouse heart.", "native", "mouse (ventricular myocytes)", "not stated",
                    "Yamamoto 2007. Anti-Gq/11 antibody in the pipette; G alpha q/11 as a pair, GNA14 and GNA15 not addressed. The P2Y2 identity rests on agonist potency order and suramin, not on a knockout. Mouse.",
                    genes={"GNAQ": S, "GNA11": S}))

# ---------------------------------------------------------------- PTGER3 (Gi/o primary; Gq/11 secondary)
PT_SEC = (" GtoPdb's Gq/G11 mechanism for EP3 cites 7981210 (An 1994) and 19769944 (Yamaoka 2009, not in the table); Yamaoka: COS-7 cells, \"an EP3 agonist stimulated IP(3) formation and intracellular Ca(2+) mobilization, which was blocked by "
          "U73122, but not by pertussis toxin ... suggest that EP3 elicits adenylyl cyclase superactivation via G(q)/phospholipase C activation\" (abstract; heterologous).")
qan = ("When stably expressed in CHO cell transfectants, all isoforms exhibited similar EP3-specific binding ... The EP3-selective agonist M&B 28767 both decreased the intracellular cAMP concentration ([cAMP]i) and increased the intracellular "
       "concentration of calcium ([Ca2+]i) ... Pertussis toxin treatment completely blocked the decrease in [cAMP]i, but not the increase in [Ca2+]i evoked by M&B 28767.")
add("PTGER3", "7981210", AB, "abstract",
    **{"Gi/o": e(F, qan, "heterologous", "human receptor isoforms in CHO cells", "not stated", "An 1994. Pertussis-toxin-sensitive fall in cAMP; no G alpha identified."),
       "Gq/11": e(N, qan, "heterologous", "human receptor isoforms in CHO cells", "not stated",
                  "An 1994. The abstract reports a pertussis-toxin-insensitive calcium rise in transfected CHO cells and nothing else for a second transducer: no inositol phosphates, no G protein named. By the convention above a calcium rise alone does not identify "
                  "a family, so the line reads \"does not support\"; a reader who accepts a toxin-insensitive calcium rise as Gq/11 evidence would read it as family-level, heterologous support. Full text (Biochemistry) not open. "
                  "This is the only table citation with any second-pathway observation." + PT_SEC)})
qsc = ("Sulprostone stimulated high-affinity GTPase in HEL membranes in a pertussis toxin (PTX)-sensitive manner. ... PGE2, sulprostone, iloprost and cicaprost stimulated cholera toxin-catalysed ADP-ribosylation as well as labelling with GTP "
       "azidoanilide of membrane proteins comigrating with immunologically identified Gi protein alpha subunits. ... We suggest that in HEL cells (1) EP1 and EP3 receptor subtypes activate G1 [sic] proteins")
add("PTGER3", "7532011", AB, "abstract",
    **{"Gi/o": e(F, qsc, "native", "human (HEL erythroleukaemia cell membranes, endogenous receptors)", "not stated",
                 "Schwaner 1995. Gi alpha subunits labelled, not resolved to a gene in the abstract. Sulprostone is an EP1 and EP3 agonist, so the paper's own conclusion is for \"EP1 and EP3\", not EP3 alone."),
       "Gq/11": e(N, qsc, "native", "human (HEL cell membranes)", "not stated", "Abstract only. The paper studies Gs and Gi; nothing on Gq/11 or phospholipase C." + PT_SEC)})
qsa = ("the Gi-coupled mouse prostaglandin EP3 receptor ... The wild-type and EP3-D318N receptors but not EP3-D318L receptor associated with Gi in guanine nucleotide- and pertussis toxin-sensitive manners. On the other hand, the wild-type receptor "
       "but not two mutant receptors had the ability to stimulate GTPase activity and to inhibit the adenylate cyclase.")
add("PTGER3", "10082673", AB, "abstract",
    **{"Gi/o": e(F, qsa, "not stated", "mouse receptor (expression system not named in the abstract)", "not stated", "Satoh 1999. A mutagenesis study; Gi association, GTPase and cyclase inhibition for the wild type."),
       "Gq/11": e(N, qsa, "not stated", "mouse receptor", "not stated", "Abstract only. Nothing on Gq/11, phospholipase C or calcium." + PT_SEC)})
qne = ("In HepG2 cells stably transfected with the chimeric rEP3hEP4R cDNA PGE2 did not increase cAMP formation characteristic of Gs coupling but attenuated the forskolin-stimulated cAMP synthesis characteristic of Gi coupling. This effect was "
       "inhibited by pre-treatment of the cells with pertussis toxin. Thus, the hybrid receptor behaved both in binding and in functional coupling characteristics as the native rat EP(3beta)R.")
add("PTGER3", "9013884", AB, "abstract",
    **{"Gi/o": e(F, qne, "heterologous", "rat EP3beta receptor and a rat EP3 / human EP4 hybrid in HEK293 and HepG2 cells", "not stated",
                 "Neuschaefer-Rube 1997. The functional result in the abstract is for a hybrid receptor (rat EP3beta body, human EP4 C-terminus), said to behave as the rat EP3beta receptor. Not the human EP3 receptor."),
       "Gq/11": e(N, "EP1R are coupled to Gq, EP2 and EP4R to Gs and EP3R to Gi.", "heterologous", "rat EP3beta receptor and hybrid", "not stated",
                  "TRAP: the abstract's only \"Gq\" is about EP1 (\"EP1R are coupled to Gq\"). Its other second-transducer sentence, \"Different C-terminal splice variants of the bovine EP3R are coupled to different G-proteins\", is background about the "
                  "bovine receptor and names no family." + PT_SEC)})

# ---------------------------------------------------------------- RXFP2 (Gs and Gi/o both primary)
qh6 = ("In HEK293T cells stably transfected with RXFP2, the cAMP response involved Galphas and was modulated by inhibition mediated by GalphaoB and release of inhibitory G-betagamma subunits. Thus, initially both RXFP1 and RXFP2 couple to Galphas "
       "and an inhibitory GalphaoB pathway. Differences in cAMP accumulation stem from the ability of RXFP1 to recruit coupling to Galphai3")
add("RXFP2", "16569707", AB, "abstract",
    **{"Gs": e(F, qh6, "heterologous", "receptor stably transfected in HEK293T cells (species of the cDNA not in the abstract)", "not stated", "Halls 2006. G alpha s named for RXFP2; the method is not in the abstract. GNAL not addressed.", genes={"GNAS": S}),
       "Gi/o": e(F, qh6, "heterologous", "receptor stably transfected in HEK293T cells", "not stated",
                 "Halls 2006. G alpha oB named for RXFP2 (a GNAO1 product). TRAP for the GNAI3 row: the abstract's G alpha i3 is RXFP1's, given as the difference between the two receptors, and GtoPdb's comment says \"RXFP2 couples to Gs and GOB but unlike "
                 "RXFP1 does not couple to Gi3\". The other Gi/o members are not addressed.",
                 genes={"GNAO1": S, "GNAI3": N})})
qh5 = "INSL3 was found to exhibit characteristics of a partial agonist at the RXFP2 and chimeric RXFP1/2 receptors, with low maximal cAMP responses but high potency in coupling to this pathway."
add("RXFP2", "15649866", AB, "abstract",
    **{"Gs": e(F, qh5, "not stated", "not stated in the abstract (native and chimeric receptors, expressed)", "not stated", "Halls 2005. Effector only: cAMP accumulation; a binding-site study."),
       "Gi/o": e(N, qh5, "not stated", "not stated in the abstract", "not stated", "Abstract only. Nothing on cyclase inhibition, pertussis toxin or Gi/o.")})
qhs = "two orphan heterotrimeric guanine nucleotide binding protein (G protein)-coupled receptors, LGR7 and LGR8, are capable of mediating the action of relaxin through an adenosine 3',5'-monophosphate (cAMP)-dependent pathway"
add("RXFP2", "11809971", AB, "abstract",
    **{"Gs": e(F, qhs, "not stated", "not stated in the abstract", "not stated", "Hsu 2002. Effector only: a cAMP-dependent pathway; no G protein named."),
       "Gi/o": e(N, qhs, "not stated", "not stated in the abstract", "not stated", "Abstract only. Nothing on cyclase inhibition or Gi/o.")})
qka = "INSL3, in turn, binds a G protein-coupled receptor, LGR8 (leucine-rich repeat-containing G protein-coupled receptor 8), expressed in germ cells to activate the inhibitory G protein, thus leading to decreases in cAMP production."
add("RXFP2", "15123806", AB + "; PMC page PMC409917 answered with a check that the visitor is human and the PubMed connector returned no full text", "abstract",
    **{"Gs": e(N, qka, "native", "mammalian germ cells (species not named in the abstract)", "not stated", "Kawamura 2004. The paper reports a fall in cAMP through the inhibitory G protein, the opposite of a Gs response."),
       "Gi/o": e(F, qka, "native", "mammalian germ cells (oocytes and male germ cells; species not named in the abstract)", "not stated",
                 "Kawamura 2004. The only table citation with a native Gi/o observation. \"the inhibitory G protein\" is named as a class; how it was shown (toxin or otherwise) and which alpha subunit are not in the abstract.")})
qku = "treatment with INSL3 stimulated cAMP production in cells expressing recombinant LGR8 but not LGR7 ... treatment of cultured gubernacular cells with INSL3 stimulated cAMP production and thymidine incorporation."
add("RXFP2", "12114498", AB, "abstract",
    **{"Gs": e(F, qku, "both", "recombinant LGR8 in transfected cells; cultured gubernacular cells (species not named in the abstract)", "not stated", "Kumagai 2002. Effector only: cAMP production, recombinant and in native gubernacular cells."),
       "Gi/o": e(N, qku, "both", "recombinant LGR8; cultured gubernacular cells", "not stated", "Abstract only. Nothing on cyclase inhibition or Gi/o.")})
qsu = "Here, we demonstrate that H3 relaxin activates LGR7 but not LGR8. ... chimeric receptors were generated to elucidate the mechanism of ligand activation of LGR7."
SU = "Sudo 2003. The paper is about ligand activation of LGR7 (RXFP1); LGR8 (RXFP2) enters as the receptor H3 relaxin does not activate and as the donor of a transmembrane region in chimeras. The abstract reports no signalling of LGR8 itself."
add("RXFP2", "12506116", AB, "abstract", **{"Gs": e(X, qsu, note=SU), "Gi/o": e(X, qsu, note=SU)})

# ---------------------------------------------------------------- S1PR5 (Gi/o and G12/13 both primary)
qim = ("When HEK293T cells were co-transfected with Edg-8 and G protein DNAs, prepared membranes showed sphingosine 1- phosphate-dependent increases in [(35)S]guanosine 5'-(3-O-thio)triphosphate binding ... In a rat hepatoma Rh7777 cell line ... "
       "this lipid mediator inhibited forskolin-driven rises in cAMP by greater than 90% when the cells were transfected with Edg-8 DNA (IC(50) 0.7 nm). This response is blocked fully by prior treatment of cultures with pertussis toxin, thus implicating "
       "signaling through G(i/o)alpha proteins.")
add("S1PR5", "10799507", AB, "abstract",
    **{"Gi/o": e(F, qim, "heterologous", "rat receptor in HEK293T and Rh7777 cells and Xenopus oocytes", "not stated", "Im 2000. Pertussis-toxin-sensitive cyclase inhibition; which G protein DNAs were co-transfected is not in the abstract. Rat receptor."),
       "G12/13": e(N, qim, "heterologous", "rat receptor in HEK293T and Rh7777 cells and Xenopus oocytes", "not stated",
                   "Abstract only. Nothing on G12/13 or Rho; the abstract's conclusion is \"couples to G(i/o)alpha proteins\". Full text (JBC) not read: www.jbc.org is closed to the reader by its robots file (batch 4's log).")})
qma = ("In Chinese hamster ovary cells heterologously expressing EDG-8 ... Treatment with pertussis toxin ... blocked S1P-mediated inhibition of cAMP accumulation ... A subunit selective [35S] guanosine 5'-3-O-(thio)triphosphate binding assay "
       "demonstrates that EDG-8 activated G(i/o) and G12 but not Gs and G(q/11) in response to S1P.")
add("S1PR5", "11069896", AB, "abstract",
    **{"Gi/o": e(F, qma, "heterologous", "rat receptor in CHO cells", "not stated", "Malek 2001. Subunit-selective GTPgammaS assay and pertussis toxin; \"G(i/o)\" as a class in the abstract. Rat receptor."),
       "G12/13": e(F, qma, "heterologous", "rat receptor in CHO cells", "not stated",
                   "Malek 2001. The ONLY table citation for G12/13. G alpha 12 is named from a subunit-selective GTPgammaS assay; G alpha 13 is not mentioned in the abstract. Rat receptor in transfected CHO cells; no native observation, no human receptor.",
                   genes={"GNA12": S})})


def main(table, out):
    rows = [r for r in csv.DictReader(open(table, encoding="utf-8"))]
    want = "ADORA2B CHRM2 CRHR2 FFAR2 GALR2 GPR55 HTR2A NPY4R OPN4 P2RY2 PTGER3 RXFP2 S1PR5".split()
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
