"""Build batch5.csv for decision 9.99's pass (27 November 2026, Fable 5.2).

Reads the receptor rows from configs/admitted_receptor_g_alpha_coupling.csv (read only) and writes one line per table
row and PMID. Every verdict, quotation and note is held here, per receptor, PMID and G-protein family, with per-gene
overrides where a paper resolves the G alpha gene. Nothing in the repository is written.

Usage: python build_batch5_csv.py <repository root> <output csv>
"""
import csv
import sys
from collections import Counter

REPO, OUT = sys.argv[1], sys.argv[2]
RECEPTORS = ["ADORA1", "ADRB2", "CCKAR", "CRHR1", "FFAR1", "GPR4", "GRM5", "MCHR1", "MLNR", "NPSR1", "NTSR1", "P2RY1", "S1PR4"]

SUP, FAM, NO, NOTREC = "supports", "supports the family but not the gene", "does not support", "not about this receptor"
AB = "PubMed abstract (PubMed connector, 27 Nov 2026)"


def unread(reason):
    return f"unread ({reason})"


# PAPERS[(receptor, pmid)] = (label, where_read, held, {family: (verdict, quotation, system, species, density, note)},
#                             {(family, gene): (verdict, note_suffix)})
PAPERS = {}


def paper(receptor, pmid, label, where, held, families, genes=None):
    PAPERS[(receptor, pmid)] = (label, where, held, families, genes or {})


# ---------------------------------------------------------------- ADORA1
JOCK_WHERE = "full text, Results and Discussion (Consensus connector get_full_text, DOI 10.1016/S0021-9258(18)31603-X, chars 0-39,611 of 48,743, OCR of the scan; 27 Nov 2026); abstract on PubMed"
paper("ADORA1", "7798201", "Jockers 1994 JBC 269:32077", JOCK_WHERE, "full text", {
    "Gi/o": (FAM, "the recombinant receptor interacted equally well with the recombinant G protein alpha-subunits Gi alpha-1, Gi alpha-2, Gi alpha-3; G(o) alpha displayed a lower affinity for the receptor while Gs alpha was inactive",
             "both", "human (recombinant receptor in E. coli membranes; native human parietal cortex membranes); bovine brain for comparison",
             "0.2-0.4 pmol/mg (E. coli membranes); brain not stated",
             "Reconstitution with purified or recombinant G alpha plus beta-gamma; in brain membranes the endogenous Gi/o was inactivated with N-ethylmaleimide and exogenous alpha subunits added. Tested: Gi alpha-1, -2, -3 and Go alpha. Gz and the transducins were not tested. Authors' caveat (Discussion): 'the preferential high affinity association of a receptor with a defined G protein in vitro does not necessarily imply this protein as the predominant signal transducer in vivo'."),
    "Gs": (NO, "In contrast, rGs alpha-S and rGs alpha-L did not promote high affinity binding of 125I-HPIA, although under similar conditions interaction with beta-adrenergic receptors can be detected (33).",
           "heterologous", "human (recombinant receptor in E. coli membranes)", "0.2-0.4 pmol/mg",
           "An explicit NEGATIVE for Gs (Results, 'G Protein Specificity of the Recombinant Receptor'; OCR subscripts normalised; the abstract has 'while Gs alpha was inactive'). GtoPdb cites this paper for Gi/Go only."),
    "Gq/11": (NO, "Stimulation of this receptor leads to pertussis toxin-sensitive activation of inward rectifying K+-channels, inhibition of neuronal calcium channels, inhibition of adenylyl cyclase, and, in some cells, enhanced formation of inositoltrisphosphate (8-10).",
              "not stated", "not stated", "not stated",
              "The quoted Introduction sentence is background citing other work and is the paper's only mention of an inositol phosphate response; no Gq-family subunit was tested. GtoPdb cites this paper for Gi/Go only."),
}, {
    ("Gi/o", "GNAI1"): (SUP, "Gene resolved: Gi alpha-1."), ("Gi/o", "GNAI2"): (SUP, "Gene resolved: Gi alpha-2."),
    ("Gi/o", "GNAI3"): (SUP, "Gene resolved: Gi alpha-3."),
    ("Gi/o", "GNAO1"): (SUP, "Gene resolved: Go alpha, at lower affinity ('in human membranes ... high concentrations of G(o) alpha were required')."),
})
CORD_WHERE = "full text (PMC1575922 page, read_public_page.py, saved batch5_pages/b6ea4c4ce1747224.html; 27 Nov 2026)"
CORD_SYS = ("heterologous", "human receptor in CHO cells", "3.05 +/- 0.17 pmol/mg protein ([3H]DPCPX, whole cells)")
paper("ADORA1", "15302686", "Cordeaux 2004 Br J Pharmacol 143:705", CORD_WHERE, "full text", {
    "Gi/o": (FAM, "In CHO cells expressing this receptor, inhibition or potentiation of forskolin-stimulated cAMP accumulation was used as an end point to measure the activation of Gi and, in Pertussis toxin (PTX)-treated cells, Gs, respectively.",
             *CORD_SYS, "Second-messenger index (cAMP inhibition); no G alpha subunit identified."),
    "Gs": (FAM, "We were assured that this stimulation of cAMP accumulation (in PTX-treated cells) could be attributed to the activation of the A1 adenosine receptor, since in native CHOK1 cells (pretreated with PTX), NECA did not potentiate forskolin-stimulated adenylyl cyclase (n=4, data not shown).",
           *CORD_SYS, "Gs is inferred from potentiation of forskolin-stimulated cAMP after PTX; no G alpha identified; agonist-dependent (2'deoxyCPA activated Gi only). The only Gs citation GtoPdb gives. Heterologous only, at 3.05 pmol/mg: the shape decision 9.109's caution describes."),
    "Gq/11": (FAM, "Agonists also stimulated PTX-resistant inositol phosphate accumulation, indicative of Gq coupling.",
              *CORD_SYS, "Gq is inferred from PTX-resistant inositol phosphate accumulation; no G alpha identified. The authors allow another route for the response: 'Since both Gi betagamma and Gq alpha subunits may contribute to this response' (Discussion). The only Gq/11 citation GtoPdb gives. Heterologous only."),
})

# ---------------------------------------------------------------- ADRB2
paper("ADRB2", "9716378", "Seifert 1998 Eur J Biochem 255:369", AB, "abstract", {
    "Gs": (FAM, "Beta2AR-G(s alpha) reconstituted high-affinity agonist binding and regulated adenylyl cyclase more effectively than the beta2AR co-expressed with a large excess of G(s alpha).",
           "heterologous", "Sf9 insect cells; receptor species not stated in the abstract", "not stated in the abstract",
           "Receptor-G(s alpha) fusion protein and co-expression; reconstituted system."),
    "Gi/o": (NO, "The aim of this study was to establish a model system in which beta2AR-Gs interactions can be studied directly at the level of the G-protein.",
             "heterologous", "Sf9 insect cells", "not stated in the abstract",
             "The paper studies Gs alone; the abstract reports nothing on Gi/o. Not GtoPdb's Gi/Go citation (GtoPdb gives 14711933 and 25298054). Full text not read (no PMC copy)."),
}, {("Gs", "GNAS"): (SUP, "Gene resolved: the fused and co-expressed subunit is G(s alpha), the GNAS product.")})
paper("ADRB2", "12106601", "Wenzel-Seifert 2002 Biochem Pharmacol 64:9", AB, "abstract", {
    "Gs": (FAM, "The human beta1-adrenoceptor (beta1AR) and beta2-adrenoceptor (beta2AR) couple to Gs-proteins to activate adenylyl cyclase (AC).",
           "heterologous", "human receptor fused to Gs alpha, Sf9 insect cells", "not stated (fusion gives 1:1 stoichiometry)",
           "The beta2AR data are 'previously published data on beta2AR-Gs(alpha) fusion proteins (Seifert et al., J Biol Chem 1998;273:5109-16)', compared with new beta1AR fusions."),
    "Gi/o": (NO, "we analyzed coupling of the Gly389-beta1AR to the G(s(alpha)) splice variants Gs(alpha)L and Gs(alpha)S using beta1AR-Gs(alpha) fusion proteins expressed in Sf9 cells and compared the data with previously published data on beta2AR-Gs(alpha) fusion proteins",
             "heterologous", "human receptor, Sf9 insect cells", "not stated",
             "Gs splice variants only; nothing on Gi/o in the abstract. Not GtoPdb's Gi/Go citation. Full text not read."),
}, {("Gs", "GNAS"): (SUP, "Gene resolved: Gs(alpha)L and Gs(alpha)S are splice variants of GNAS.")})
STILES = unread("PubMed holds no abstract for this 1984 review; no PMC copy; the publisher answered HTTP 403 to read_public_page.py")
paper("ADRB2", "6143332", "Stiles, Caron & Lefkowitz 1984 Physiol Rev 64:661", "PubMed record (no abstract)", "abstract", {
    "Gs": (STILES, "", "not stated", "not stated", "not stated", "Review, 'Beta-adrenergic receptors: biochemical mechanisms of physiological regulation'. GtoPdb cites it for Gs."),
    "Gi/o": (STILES, "", "not stated", "not stated", "not stated", "Review of 1984. Not GtoPdb's Gi/Go citation (GtoPdb gives 14711933 and 25298054). No quotation is held for or against."),
})
LI_SYS = ("native", "rat (internal anal sphincter smooth muscle strips)", "not stated")
paper("ADRB2", "14711933", "Li, De Godoy & Rattan 2004 J Pharmacol Exp Ther 308:1111", AB, "abstract", {
    "Gs": (FAM, "In summary, beta(2)-AR activates both G(s)alpha and G(i/o)alpha-protein subunits and induces relaxation in the rat IAS via both cAMP/cGMP pathways.",
           *LI_SYS, "Inferred from inhibition of procaterol relaxation by NF 449 and SQ 22536 and a rise in cAMP; no G alpha identified directly."),
    "Gi/o": (FAM, "Both the selective G(i/o)alpha and G(s)alpha antagonists ... (NF 023) and ... (NF 449), respectively, inhibited the relaxation induced by procaterol.",
             *LI_SYS, "The one table citation that supports ADRB2's Gi/o rows, and one of GtoPdb's two Gi/Go citations. Native tissue, rat not human. The evidence is pharmacological: a suramin analogue (NF 023) on tissue strips with the receptor defined by the agonist procaterol; no toxin, no G alpha identified, no receptor density. Conclusion sentence: 'beta(2)-AR activates both G(s)alpha and G(i/o)alpha-protein subunits'. Full text not read (publisher gave a redirect stub; Consensus blocked)."),
})

# ---------------------------------------------------------------- CCKAR
paper("CCKAR", "8503909", "Ulrich 1993 BBRC 193:204", AB, "abstract", {
    "Gq/11": (FAM, "COS cells transfected with this cDNA clone bound CCK-8 and L-364,718 with high affinities appropriate for the CCKA receptor, and exhibited a transient increase in intracellular calcium in response to CCK.",
              "heterologous", "human receptor in COS cells", "not stated", "Effector only (calcium transient); no G protein named, no toxin."),
    "Gs": (NO, "COS cells transfected with this cDNA clone bound CCK-8 and L-364,718 with high affinities appropriate for the CCKA receptor, and exhibited a transient increase in intracellular calcium in response to CCK.",
           "heterologous", "human receptor in COS cells", "not stated",
           "The abstract's only functional result is a calcium transient; cAMP and Gs are not mentioned. GtoPdb cites this paper for Gq/11 only; its Gs citation is PMID 7678554 (Marino 1993, rat pancreatic acini), which the table does not carry. Full text not read."),
})
paper("CCKAR", "8343165", "de Weerth 1993 BBRC 194:811", AB, "abstract", {
    "Gq/11": (FAM, "Expression of the recombinant CCKAR in COS-7 cells displayed a pharmacological profile characteristic of a CCKAR subtype and mediated agonist stimulated increase in total inositol phosphates.",
              "heterologous", "human receptor in COS-7 cells", "not stated", "Effector only (total inositol phosphates); no G protein named."),
    "Gs": (NO, "Expression of the recombinant CCKAR in COS-7 cells displayed a pharmacological profile characteristic of a CCKAR subtype and mediated agonist stimulated increase in total inositol phosphates.",
           "heterologous", "human receptor in COS-7 cells", "not stated",
           "The abstract's only functional result is inositol phosphate accumulation; cAMP and Gs are not mentioned. GtoPdb cites this paper for Gq/11 only. Full text not read."),
})

# ---------------------------------------------------------------- CRHR1
CRH_GQ_NOTE = "The abstract reports cAMP only; no inositol phosphate or calcium result. Not one of GtoPdb's two Gq/11 citations (8536612 and 15450949). Full text not read."


def crh(pmid, label, gs_quote, system_species, gs_note, gq=None, genes=None, held="abstract", where=AB):
    fams = {"Gs": (FAM, gs_quote, "heterologous", system_species, "not stated in the abstract", gs_note)}
    fams["Gq/11"] = gq or (NO, gs_quote, "heterologous", system_species, "not stated in the abstract", CRH_GQ_NOTE)
    paper("CRHR1", pmid, label, where, held, fams, genes)


crh("7692441", "Chen 1993 PNAS 90:8967",
    "The receptor expressed in COS cells binds rat/human CRF with high affinity (Kd = 3.3 +/- 0.45 nM) and specificity and is functionally coupled to adenylate cyclase.",
    "human receptor in COS cells", "Effector only (cAMP). The PMC page (PMC47482, saved 9aed22aa44e9c9c0.html) holds the abstract and reference list only (scanned article).")
crh("8274282", "Chang 1993 Neuron 11:1187",
    "We have identified and characterized cDNAs encoding a novel receptor that is a member of a distinct class of seven transmembrane helix, Gs-coupled receptors.",
    "transfected cell line; receptor species not stated in the abstract (MeSH: Humans, Rats)", "'Gs-coupled' is the authors' classification from ligand-dependent cAMP stimulation.")
crh("8243338", "Perrin 1993 Endocrinology 133:3058",
    "The receptor transduces a CRF stimulated accumulation of intracellular cAMP which is inhibited by the CRF antagonist, alpha helCRF(9-41).",
    "RAT receptor in COSM6 cells", "Effector only (cAMP). Rat orthologue, not human.")
crh("8243652", "Vita 1993 FEBS Lett 335:1",
    "COS-7 cells transfected with the mouse CRF receptor cDNA bind radiolabelled ovine CRF with high affinity and respond specifically to CRF by accumulation of intracellular cAMP.",
    "MOUSE receptor in COS-7 cells (the human cDNA was cloned but the functional result quoted is for mouse)", "Effector only (cAMP).")
crh("8536612", "Yu, Xie & Abou-Samra 1996 Endocrinology 137:192",
    "Both urotensin I and sauvagine were more effective in stimulating cAMP accumulation in COS-7 cells transfected with the cCRF-R than CRF.",
    "CHICKEN receptor in COS-7 cells", "Effector only (cAMP). Chicken orthologue (87-88% identical to human, rat and mouse).",
    gq=(FAM, "Urotensin I was an effective as CRF in stimulating inositol phosphate accumulation in COS-7 cells transfected with the cCRF-R.",
        "heterologous", "CHICKEN receptor in COS-7 cells", "not stated in the abstract",
        "The one table citation with an inositol phosphate result, and one of GtoPdb's two Gq/11 citations. Effector only; no G protein named, no toxin. Chicken orthologue in a transfected monkey cell line; no human receptor and no native tissue. GtoPdb's comment on this mechanism: 'So far only conclusively shown for recombinant expression systems'. Full text not read (publisher HTTP 403; Consensus blocked)."))
crh("9326293", "Dautzenberg 1997 J Neurochem 69:1640",
    "EC50 values of 39.7 and 1.1 nM were found for sauvagine and for human/rat CRF or xenopus CRF, respectively, when the cyclic AMP production in HEK 293 cells stably transfected with xCRF-R1 was determined.",
    "XENOPUS receptor in HEK 293 cells", "Effector only (cAMP). Xenopus orthologue.")
crh("9863624", "Myers 1998 Mol Cell Endocrinol 144:21",
    "GTPgammaS studies indicate that both variant and wild-type receptors couple efficiently to Galphas however, only the wild-type oCRF1 is capable of stimulating cAMP production at physiological levels of CRF.",
    "OVINE receptor in COS-7 cells", "G alpha s is named but inferred from a GTPgammaS shift in agonist affinity and from cAMP; no subunit identified. Sheep orthologue.")
crh("9851694", "Palchaudhuri 1998 Eur J Biochem 258:78",
    "half maximum effective EC50 values of 0.83 nM (human/rat CRF), 1.41 nM (ovine CRF), 1.25 nM (rat urocortin) and 0.71 nM (sauvagine) were calculated when the cAMP production in HEK293 cells stably transfected with tCRF-R1 was stimulated with the four CRF analogues",
    "TUPAIA (tree shrew) receptor in HEK293 cells", "Effector only (cAMP). Tree shrew orthologue.")
CATFISH = unread("the abstract reports cloning, tissue distribution and ligand binding only, with no functional assay; full text not open (no PMC copy)")
paper("CRHR1", "11145609", "Arai, Assil & Abou-Samra 2001 Endocrinology 142:446", AB, "abstract", {
    "Gs": (CATFISH, "When transiently expressed in COS-7 cells, cfCRF-R1 bound CRF, urotensin I, and sauvagine with similar affinities.", "heterologous", "CATFISH receptors in COS-7 cells", "not stated", "Catfish orthologues (three receptors)."),
    "Gq/11": (CATFISH, "When transiently expressed in COS-7 cells, cfCRF-R1 bound CRF, urotensin I, and sauvagine with similar affinities.", "heterologous", "CATFISH receptors in COS-7 cells", "not stated", "Catfish orthologues. Not one of GtoPdb's Gq/11 citations."),
})
POHL_Q = "We have also functionally coupled the O. keta CRF(1) receptor, in Xenopus laevis oocytes, to the endogenous Ca(2+)-activated chloride conductance by co-expression with the G-protein alpha subunit, G(alpha16)."
crh("11711031", "Pohl 2001 Eur J Pharmacol 430:193",
    "for cells expressing the salmon CRF(1) receptor, EC(50) values for the stimulation of cAMP production were between 4.5+/-1.8 and 15.3+/-3.1 nM",
    "CHUM SALMON receptor in a transfected cell line", "Effector only (cAMP). Salmon orthologue.",
    gq=(NO, POHL_Q, "heterologous", "CHUM SALMON receptor in Xenopus laevis oocytes, with G alpha 16 co-expressed", "not stated in the abstract",
        "The only Gq-family observation is a coupling made by co-expressing G alpha 16, the promiscuous subunit used to link receptors to calcium read-outs; it shows nothing about G alpha q, 11 or 14. Not one of GtoPdb's Gq/11 citations. Full text not read."),
    genes={("Gq/11", "GNA15"): (SUP, "Gene resolved, by construction: G alpha 16 is the product of GNA15, and the coupling was seen only with that subunit co-expressed (the qualification row 9.99 records for HRH2's GNA14 and GNA15), for a salmon receptor in frog oocytes.")})
crh("14761672", "Oshida 2004 Life Sci 74:1911",
    "CRF and its related peptides increased cyclic AMP formation concentration-dependently in COS-7 cells transiently expressing the monkey CRF1 receptor.",
    "RHESUS MONKEY receptor in COS-7 cells", "Effector only (cAMP), with a GTP/GTPgammaS shift in binding. Monkey orthologue (99.5% identical to human).")

# ---------------------------------------------------------------- FFAR1
BRIS_WHERE = "full text, Results and Discussion (Consensus connector get_full_text, DOI 10.1074/jbc.M211495200, all 62,784 chars; first part saved batch5_pages/consensus_briscoe2003_bernier2006_xu2004.txt; 27 Nov 2026)"
BRIS_SYS = ("heterologous", "human receptor in CHO cells (Gal4-Elk1 reporter) and HEK293 cells (calcium)", "not stated (no binding assay)")
paper("FFAR1", "12496284", "Briscoe 2003 JBC 278:11303", BRIS_WHERE, "full text", {
    "Gq/11": (FAM, "These data suggest that activation of GPR40 by ETA in hGPR40-Gal4-Elk1/5xGal4-luc+ cells is coupled to a G alpha q/11 pathway.",
              *BRIS_SYS, "Inferred from pertussis-toxin insensitivity of a MAPK-driven reporter and from calcium; no G alpha identified."),
    "Gi/o": (NO, "However, PTX did not inhibit the induction of luciferase activity by ETA in hGPR40-Gal4-Elk1/5xGal4-luc+ cells at any concentration tested, nor did PTX treatment significantly change the pEC50",
             *BRIS_SYS, "A pertussis-toxin negative. The paper's one hint the other way is not attributed to GPR40 coupling: 'there may be a small PTX-sensitive inhibitory component to the ETA-mediated activation of the Gal4Elk1/5xGal4-luc+ reporter used, the identification of which is unclear at present' (Discussion). GtoPdb cites this paper for Gq/11 only; its Gi/Go citation is PMID 15695516 (Hardy 2005), which the table does not carry."),
    "Gs": (NO, "Experiments using CHO cells transiently transfected with GPR40 and a luciferase reporter containing cAMP-response elements demonstrated that the receptor was unable to increase cAMP levels through a G alpha s-coupled pathway in response to ETA (data not shown).",
           *BRIS_SYS, "An explicit NEGATIVE for Gs (Discussion). GtoPdb's Gs citation is PMID 16254037 (Feng 2006, primary rat beta-cells), which the table does not carry."),
})
KOT_Q = "Stimulation of FFAR increases the intracellular calcium concentration in cells expressing the receptor in a native (pancreatic beta-cell line) or in a recombinant form."
paper("FFAR1", "12565875", "Kotarsky 2003 BBRC 301:406", AB, "abstract", {
    "Gq/11": (FAM, KOT_Q, "both", "human receptor, recombinant; 'native (pancreatic beta-cell line)' (MeSH: Mice)", "not stated", "Effector only (calcium, aequorin per MeSH); no G protein named."),
    "Gi/o": (NO, KOT_Q, "both", "human receptor, recombinant; a beta-cell line", "not stated", "The abstract reports calcium only; no cAMP result and no toxin. GtoPdb cites this paper for Gq/11 only. Full text not read (publisher redirect stub)."),
    "Gs": (NO, KOT_Q, "both", "human receptor, recombinant; a beta-cell line", "not stated", "The abstract reports calcium only. GtoPdb cites this paper for Gq/11 only. Full text not read."),
})
ITOH = unread("the abstract names no G protein and no second messenger; full text not open: Consensus blocked, and www.nature.com disallows the article by its robots file")
ITOH_NOTE = "A page of this article was saved when the reader followed a doi.org redirect past nature.com's robots rule; it was not opened (batch5_pages/not_read_fetched_past_robots_by_redirect/WHY.txt). MeSH for the record: Calcium Signaling; MAP Kinase Signaling System; CHO Cells; Transfection."
paper("FFAR1", "12629551", "Itoh 2003 Nature 422:173", AB, "abstract", {
    "Gq/11": (ITOH, "Here we show that a G-protein-coupled receptor, GPR40, which is abundantly expressed in the pancreas, functions as a receptor for long-chain FFAs.", "not stated", "not stated", "not stated", ITOH_NOTE),
    "Gi/o": (ITOH, "", "not stated", "not stated", "not stated", ITOH_NOTE + " Of the three citations this is the only one not yet shown to fail for Gi/o, so the eight Gi/o rows turn on its full text."),
    "Gs": (ITOH, "", "not stated", "not stated", "not stated", ITOH_NOTE + " Of the three citations this is the only one not yet shown to fail for Gs, so the two Gs rows turn on its full text."),
})

# ---------------------------------------------------------------- GPR4
SIN_Q = "Overexpression of GPR4 or TDAG8 in HEK293 cells led to transcriptional activation from SRE- and CRE-driven promoters, independent of exogenously added ligand."
SIN = unread("the abstract reports reporter activation and names no G protein; full text not open: Consensus blocked, and www.nature.com disallows the article by its robots file")
SIN_BASE = "The table's only citation for all 16 GPR4 rows. Heterologous overexpression in HEK293 (abstract). A page of this article was saved when the reader followed a doi.org redirect past nature.com's robots rule; it was not opened. "
paper("GPR4", "15221007", "Sin 2004 Oncogene 23:6299", AB, "abstract", {
    "Gs": (SIN, SIN_Q, "heterologous", "HEK293 overexpression; receptor species not stated in the abstract", "not stated",
           SIN_BASE + "A CRE-driven reporter is the nearest the abstract comes to Gs. GtoPdb's own comment credits Gs/cAMP to other papers: Ludwig 2003 (PMID 12955148), Tobo 2007 (17462861) and Liu 2010 (20211729), none in the table."),
    "G12/13": (SIN, SIN_Q, "heterologous", "HEK293 overexpression", "not stated",
               SIN_BASE + "An SRE-driven reporter is the nearest the abstract comes to G12/13. GtoPdb's comment credits 'the G12/13/Rho signalling pathway' to Liu 2010 (PMID 20211729); Tobo 2007 (17462861) has 'coupling to Gs, G13, and Gq/11 proteins'."),
    "Gq/11": (SIN, SIN_Q, "heterologous", "HEK293 overexpression", "not stated",
              SIN_BASE + "Nothing in the abstract is specific to Gq/11. GtoPdb's comment credits 'the Gq/PLC signalling pathway' to Liu 2010 (PMID 20211729)."),
    "Gi/o": (SIN, SIN_Q, "heterologous", "HEK293 overexpression", "not stated",
             SIN_BASE + "Nothing in the abstract bears on Gi/o, and GtoPdb's own comment gives no source for Gi/o either: its three comment references (12955148, 17462861, 20211729) report Gs, G12/13 or G13, and Gq only, in their abstracts. The eight Gi/o rows are the GPR4 rows with the least behind them."),
})

# ---------------------------------------------------------------- GRM5
PIN95 = unread("the abstract is a general statement about metabotropic glutamate receptors and names no subtype and no G protein; full text not open: Consensus blocked, publisher redirect stub")
CONN97 = unread("the abstract is a general statement about the eight mGluR subtypes and names no coupling; full text not open: Consensus blocked, publisher HTTP 403")
GRM_GQ = "Review of the whole receptor family. GtoPdb's comment on this mechanism: 'The main action of mGlu5 is to activate PLC via Gq/11 ... both in cell lines expressing this recombinant receptor or in native tissue such as brain slices or cultured neurons or astrocytes' (the curators' words, not a quotation from the review)."
GRM_GS = "Review of the whole receptor family; GtoPdb cites it under the secondary mechanism too. GtoPdb's comment: 'Stimulation of adenylyl cyclase has been reported in transfected cell lines, and in native tissue although it is not yet known whether this effect is due to mGlu5 or mGlu1 or both' - so by the curators' own account the Gs evidence does not resolve mGlu5 from mGlu1."
GRM_GI = "Review of the whole receptor family; GtoPdb cites it under the secondary mechanism too. GtoPdb's comment: 'Coupling of group-I mGlu receptors to PTX-sensitive G-proteins Gi and Go has also been observed in many cells including neurons' - a statement about group I (mGlu1 and mGlu5), not mGlu5 alone."
for pmid, label, verdict, quote in (
        ("7623957", "Pin & Duvoisin 1995 Neuropharmacology 34:1", PIN95, "Recently, glutamate has been shown to regulate ion channels and enzymes producing second messengers via specific receptors coupled to G-proteins."),
        ("9131252", "Conn & Pin 1997 Annu Rev Pharmacol Toxicol 37:205", CONN97, "glutamate receptors that are not ligand-gated cation channels but are coupled to effector systems through GTP-binding proteins")):
    paper("GRM5", pmid, label, AB, "abstract", {
        "Gq/11": (verdict, quote, "not stated", "not stated", "not stated", GRM_GQ),
        "Gs": (verdict, quote, "not stated", "not stated", "not stated", GRM_GS),
        "Gi/o": (verdict, quote, "not stated", "not stated", "not stated", GRM_GI),
    })

# ---------------------------------------------------------------- MCHR1
MCH_GS = "GtoPdb lists Gs in MCHR1's single (primary) mechanism but names only 'Adenylyl cyclase inhibition, Phospholipase C stimulation' as effectors and gives these same four papers. Full text not read."
paper("MCHR1", "10421368", "Saito 1999 Nature 400:265", AB, "abstract", {
    "Gi/o": (FAM, "We demonstrate that nanomolar concentrations of MCH strongly activate SLC-1-related pathways through G(alpha)i and/or G(alpha)q proteins.",
             "heterologous", "transfected cells (MeSH: CHO Cells, Transfection); receptor species not stated in the abstract (MeSH: Humans, Rats)", "not stated", "'and/or': the abstract does not apportion the response between the two families."),
    "Gq/11": (FAM, "We demonstrate that nanomolar concentrations of MCH strongly activate SLC-1-related pathways through G(alpha)i and/or G(alpha)q proteins.",
              "heterologous", "transfected cells; receptor species not stated in the abstract", "not stated", "'and/or': the abstract does not apportion the response between the two families."),
    "Gs": (NO, "We demonstrate that nanomolar concentrations of MCH strongly activate SLC-1-related pathways through G(alpha)i and/or G(alpha)q proteins.",
           "heterologous", "transfected cells", "not stated", "The abstract names Gi and Gq only. " + MCH_GS + " (nature.com disallows the article by robots; a page saved through a doi.org redirect was not opened.)"),
})
HAWES_SYS = ("heterologous", "CHO cell line; receptor species not stated in the abstract (MeSH: Humans)", "3.6 pmol/mg protein")
paper("MCHR1", "11108264", "Hawes 2000 Endocrinology 141:4524", AB, "abstract", {
    "Gi/o": (FAM, "MCH inhibits forskolin-stimulated cAMP production in a pertussis toxin- (PTX)-sensitive manner in CHO-MCHR cells (EC50 = 100 pM), indicating that the MCH receptor couples to one or more members of the Gi subfamily of G proteins.",
             *HAWES_SYS, "Gi and Go are told apart by MAP kinase pharmacology (PKC dependence), not by identifying a subunit, so no gene is resolved."),
    "Gq/11": (FAM, "A distinct G protein-coupled (probably Gq type) mediates the PTX-insensitive component.",
              *HAWES_SYS, "'probably Gq type': inferred from the pertussis-toxin-insensitive part of the phosphoinositide and calcium responses, 40% and 60% of them respectively."),
    "Gs": (NO, "a CHO cell line expressing the MCH receptor (Kd = 1.3 nM; binding capacity, 3.6 pmol/mg protein) is used to assess the ability of the MCH receptor to couple to Gi, Go, and Gq proteins",
           *HAWES_SYS, "The study tests Gi, Go and Gq; cAMP is inhibited, not stimulated. " + MCH_GS),
})
PISS_SYS = ("heterologous", "HEK293 cells stably expressing MCHR1; receptor species not stated in the abstract", "not stated")
paper("MCHR1", "12865333", "Pissios 2003 Endocrinology 144:3514", AB, "abstract", {
    "Gi/o": (FAM, "Using HEK293 cells stably expressing MCHR1, we demonstrate that MCH, acting through MCHR1, antagonizes the action of forskolin, an adenylate cyclase activator that increases intracellular levels of cAMP.",
             *PISS_SYS, "Effector only in the abstract (cAMP inhibition); the ERK synergy 'proceeds through pertussis toxin-independent pathways'."),
    "Gq/11": (FAM, "MCH receptor 1 (MCHR1) is the sole receptor expressed in rodents and couples to G(i) and G(q) proteins.",
              *PISS_SYS, "A background statement, not a result of this paper; the result nearest Gq is that the ERK synergy 'requires ... protein kinase C, phospholipase C'."),
    "Gs": (NO, "MCH also inhibits cAMP induction by the G(s)-coupled beta-adrenergic receptor.",
           *PISS_SYS, "KEYWORD TRAP, as MAS1's 'Gi/o' sentence was: the 'G(s)' of the title ('synergizes with G(s)-coupled pathways') and of this sentence is the beta-adrenergic receptor's and forskolin's pathway. The paper says MCHR1 'couples to G(i) and G(q) proteins' and that MCH opposes Gs-driven cAMP. PubMed's MeSH carries 'GTP-Binding Protein alpha Subunits, Gs', which is probably how the paper came to sit on a Gs row. " + MCH_GS),
})
paper("MCHR1", "11708774", "Saito 2001 BBRC 289:44", AB, "abstract", {
    "Gi/o": (FAM, "In SK-MEL-37 cells, MCH inhibited forskolin-stimulated cyclic AMP accumulation and induced mitogen-activated protein kinase (MAPK) in a pertussis toxin-(PTX)-sensitive manner.",
             "both", "human (endogenous receptor in the melanoma line SK-MEL-37); overexpression in CHO and 293 cells", "not stated",
             "The only native-cell observation among MCHR1's citations: 'SLC-1 is coupled only to PTX-sensitive G alpha(i)/G alpha(o) in SK-MEL-37 cells'."),
    "Gq/11": (FAM, "Using Chinese hamster ovary cells and 293 cells overexpressing SLC-1 by cDNA transfection, it was shown that SLC-1 coupled to both G alpha(i)/G alpha(o) and G alpha(q) proteins.",
              "heterologous", "overexpression in CHO and 293 cells; the endogenous human receptor in SK-MEL-37 gave no calcium response", "not stated",
              "The same abstract is a NEGATIVE for Gq in the native cell: 'an increase in the intracellular free Ca(2+) concentration was not elicited by MCH in SK-MEL-37 cells. These results show that SLC-1 is coupled only to PTX-sensitive G alpha(i)/G alpha(o) in SK-MEL-37 cells.' So across the four citations Gq/11 is seen only on overexpression - the shape decision 9.109's caution describes, though the row is primary."),
    "Gs": (NO, "These results show that SLC-1 is coupled only to PTX-sensitive G alpha(i)/G alpha(o) in SK-MEL-37 cells.",
           "both", "human SK-MEL-37 (endogenous); CHO and 293 (overexpression)", "not stated", "Gi/Go and Gq only; cAMP is inhibited. " + MCH_GS),
})

# ---------------------------------------------------------------- NPSR1
BERN_WHERE = "full text (Consensus connector get_full_text, DOI 10.1074/jbc.M603691200, chars 0-39,881 of 48,761, through the Discussion and figure legends; saved batch5_pages/consensus_briscoe2003_bernier2006_xu2004.txt; sentence search; 27 Nov 2026)"
BERN_SYS = ("heterologous", "human receptor in CHO clones and transiently transfected HEK 293T cells", "not stated as a Bmax (125I-NPS binding and surface ELISA, relative)")
paper("NPSR1", "16790440", "Bernier 2006 JBC 281:24704", BERN_WHERE, "full text", {
    "Gq/11": (FAM, "To confirm the latter finding, we assessed NPS-dependent intracellular Ca2+-mobilization of the wild type (WT) and N107I variants of both NPSR-A and NPSR-B splice isoforms in multiple clones of CHO-NPSR cells.",
              *BERN_SYS, "Effector only: calcium mobilization is the paper's one functional read-out; no G protein is named in the part read. The paper shows the response scaling with expression: 'transfecting HEK 293 T cells with increasing amounts of NPSR-A-N107I DNA (0.003 to 0.1 ug) causes a dose-dependent increase in Emax without significantly affecting EC50'."),
    "Gs": (NO, "For HEK 293 T-NPSR cells, transfected cells were assessed in Ca2+-mobilization, binding, immunofluorescence, or enzyme-linked immunosorbent (ELISA) assays",
           *BERN_SYS, "No cAMP assay and no mention of Gs in the part read (a search for cAMP, Gs, G alpha and pertussis over the first 39,881 characters returns nothing; the unread tail is the reference list). GtoPdb cites this paper for Gq/11 only; its Gs citations are PMIDs 14757815 (Gupte 2004) and 16144971 (Reinscheid 2005), neither in the table."),
})
TANC = unread("the abstract describes a conformational and structure-activity study and names no assay and no G protein; full text not open: publisher HTTP 403, no PMC copy")
paper("NPSR1", "17696420", "Tancredi 2007 J Med Chem 50:4501", AB, "abstract", {
    "Gq/11": (TANC, "A parallel pharmacological and conformational study of single and multiple substitutions of glycines 5, 7, and 9 showed that helicity can be tolerated in the C-terminal part of the peptide but not around Gly7.",
              "not stated", "human NPSR ('hNPSR partial agonists'); cell system not stated in the abstract", "not stated", "MeSH carries 'Calcium' and 'Cell Line', which suggests a calcium assay in transfected cells, but that is not a quotation."),
    "Gs": (TANC, "", "not stated", "not stated", "not stated", "Nothing in the abstract or MeSH points to cAMP. GtoPdb cites this paper for Gq/11 only. The one NPSR1 citation not yet shown to fail for Gs, so the two Gs rows turn on its full text."),
})
XU_Q = "NPS acts by activating its cognate receptor (NPSR) and inducing mobilization of intracellular Ca2+."
paper("NPSR1", "15312648", "Xu 2004 Neuron 43:487", AB, "abstract", {
    "Gq/11": (FAM, XU_Q, "heterologous", "transfected cells (MeSH: CHO Cells); receptor species not stated in the abstract (MeSH: Humans, Mice, Rats)", "not stated", "Effector only (calcium); no G protein named in the abstract."),
    "Gs": (NO, XU_Q, "heterologous", "transfected cells (MeSH: CHO Cells)", "not stated",
           "The abstract reports calcium mobilization only. GtoPdb cites this paper for Gq/11 only. Full text not read: Consensus 'open access, but Consensus holds no text for it'; the publisher gave a redirect stub."),
})

# ---------------------------------------------------------------- NTSR1
H92_SYS = ("heterologous", "RAT receptor in CHO cells", "3.27 +/- 0.29 pmol/mg protein")
paper("NTSR1", "1331689", "Hermans 1992 Mol Brain Res 15:332", AB, "abstract", {
    "Gq/11": (FAM, "These results indicate that the transfected cells actively express the rat neurotensin receptor which is functionally coupled to phospholipase C through a pertussis toxin-insensitive GTP-binding protein",
              *H92_SYS, "Inferred from pertussis-toxin-insensitive phosphoinositide hydrolysis; no G alpha identified. Rat receptor."),
    "Gi/o": (NO, "The stimulation of phosphoinositides hydrolysis was not inhibited by pertussis toxin.", *H92_SYS,
             "A pertussis-toxin negative on the one response measured. Not one of GtoPdb's citations for the secondary mechanism. Full text not read."),
    "Gs": (NO, "Neurotensin stimulated the phosphoinositides hydrolysis in a time- and concentration-dependent manner", *H92_SYS,
           "Phosphoinositide hydrolysis only; no cAMP result in the abstract. Not one of GtoPdb's citations for the secondary mechanism."),
})
G00_SYS = ("heterologous", "RAT receptor in transfected CHO cell homogenates", "not stated in the abstract")
paper("NTSR1", "11042263", "Gailly, Najimi & Hermans 2000 FEBS Lett 483:109", AB, "abstract", {
    "Gq/11": (FAM, "As expected, NT-mediated phosphoinositide hydrolysis and intracellular calcium mobilization were not altered after PTx treatment.", *G00_SYS,
              "Inferred from the pertussis-toxin-insensitive arm; no G alpha identified."),
    "Gi/o": (FAM, "G(i/o)-type G-protein inactivation by pertussis toxin (PTx) resulted in a dramatic reduction of the NT-induced [(35)S]GTP gamma S binding",
             *G00_SYS, "One of GtoPdb's citations for the secondary mechanism. Pertussis-toxin-sensitive [35S]GTPgammaS binding on cell homogenates; the abstract concludes 'a dual coupling of the NTS1 with PTx-sensitive and insensitive G-proteins'. Heterologous and rat; the density of this clone is not in the abstract (the same laboratory's CHO line of 1992, PMID 1331689, had 3.27 pmol/mg). Homogenates are the preparation Hermans 2003 cautions about in row 9.79. Full text not read (publisher HTTP 403)."),
    "Gs": (NO, "These results support evidence for a dual coupling of the NTS1 with PTx-sensitive and insensitive G-proteins.", *G00_SYS,
           "The dual coupling reported is pertussis-toxin-sensitive and -insensitive, that is Gi/o and Gq-type; nothing on Gs or cAMP stimulation in the abstract. GtoPdb lists this paper under a mechanism that bundles Gs and Gi/Go, so it reaches the Gs rows by that bundling."),
})
W92_SYS = ("heterologous", "RAT receptor in CHO-K1 cells (clone CHO-rNTR-10)", "900 fmol/mg protein, 'approximately 4.4 x 10(5) sites on the cellular surface' per cell")
paper("NTSR1", "1328536", "Watson 1992 J Neurochem 59:1967", AB, "abstract", {
    "Gq/11": (FAM, "Incubation of intact CHO-rNTR-10 cells with neurotensin caused the release of inositol phosphates in a dose-dependent manner (EC50 = 3 nM), results indicating that the expressed transfected receptor was functional.",
              *W92_SYS, "Effector only; no G protein named. The clone with the highest expression of nineteen was chosen: 'the Bmax exceeded previously reported values'."),
    "Gi/o": (NO, "Neurotensin did not inhibit cyclic AMP levels stimulated by forskolin.", *W92_SYS,
             "An explicit NEGATIVE for cyclase inhibition, at about 440,000 sites per cell. Not one of GtoPdb's citations for the secondary mechanism."),
    "Gs": (NO, "Neurotensin did not inhibit cyclic AMP levels stimulated by forskolin.", *W92_SYS,
           "The abstract reports no stimulation of cAMP. The same laboratory reported one in this same clone a year later (Yamada 1993, PMID 8380559, GtoPdb's Gs citation, not in the table): 'neurotensin stimulated cyclic AMP formation in CHO-rNTR-10 cells in a dose-dependent manner (EC50 = 34 nM)'. So the density under GtoPdb's Gs evidence is this paper's 4.4 x 10^5 sites per cell, above the 100,000 to 300,000 at which Zhu 1994 saw second couplings (row 9.109)."),
})
AMAR86_WHERE = "full text (Consensus connector get_full_text, DOI 10.1016/0014-5793(86)80565-8, all 20,878 chars, returned inline; 27 Nov 2026)"
A86_SYS = ("native", "human (endogenous receptor in the colonic adenocarcinoma line HT29)", "45 fmol per 10^6 cells (section 3.1)")
paper("NTSR1", "3011505", "Amar, Kitabgi & Vincent 1986 FEBS Lett 201:31", AMAR86_WHERE, "full text", {
    "Gq/11": (FAM, "The main result of this work is that neurotensin stimulates the formation of inositol phosphates in HT29 cells, while not affecting cAMP and cGMP levels.",
              *A86_SYS, "Effector only (IP3, IP2, IP1); no G protein named and no toxin used. The one human, endogenous-receptor citation on NTSR1's rows."),
    "Gi/o": (NO, "Neurotensin was found to have no effect on the basal concentration of both cAMP and cGMP in HT29 cells, even at concentrations as high as 1 uM.",
             *A86_SYS, "A NEGATIVE for cyclic nucleotide modulation in a human cell with the endogenous receptor (section 3.2; basal cAMP only, forskolin-stimulated cAMP was not tested). The Introduction's 'decreased the prostaglandin E1-stimulated cAMP concentration by 55% [6]' is about N1E115 cells and another paper (Bozou 1986, PMID 3010077, GtoPdb's citation, not in the table)."),
    "Gs": (NO, "Neurotensin was found to have no effect on the basal concentration of both cAMP and cGMP in HT29 cells, even at concentrations as high as 1 uM.",
           *A86_SYS, "A NEGATIVE for cAMP stimulation in a human cell with the endogenous receptor (section 3.2), at 45 fmol per 10^6 cells, which is about 27,000 sites per cell (my arithmetic, not the paper's)."),
})
OURY_WHERE = "PubMed abstract (PubMed connector, 27 Nov 2026); the PMC page (PMC1909094, saved 25a42045b9870351.html) holds the abstract and reference list only"
paper("NTSR1", "8528577", "Oury-Donat 1995 Br J Pharmacol 116:1899", OURY_WHERE, "abstract", {
    "Gq/11": (FAM, "Neurotensin stimulated inositol monophosphate (IP1) formation in both human colonic carcinoma HT29 cells and in mouse neuroblastoma N1E115 cells with EC50 values of 3.5 +/- 0.5 nM (n = 4) and 0.46 +/- 0.02 nM (n = 3), respectively.",
              "both", "human HT29 and mouse N1E115 (endogenous); rat receptor in CHO", "not stated", "Effector only; antagonised by SR48692."),
    "Gi/o": (FAM, "Neurotensin also stimulated cyclic GMP production with an EC50 of 0.47 +/- 1.2 nM and inhibited cyclic AMP accumulation induced by forskolin (0.5 microM) with an IC50 of 1.33 +/- 1.5 nM (n = 3) on the N1E115 cell line.",
             "native", "MOUSE (endogenous receptor in neuroblastoma N1E115)", "not stated in the abstract",
             "One of GtoPdb's citations for the secondary mechanism. Effector only (cAMP inhibition, blocked by SR48692, pA2 9.8); no toxin and no G protein in the abstract. Mouse, not human; the human HT29 cells of the same paper are reported for IP1 only. Bozou 1986 (PMID 3010077, not in the table) gives N1E115 a Bmax of 30 fmol/mg protein and shows the inhibition is pertussis-toxin-sensitive."),
    "Gs": (FAM, "In CHO cells transfected with the rat neurotensin receptor, neurotensin stimulated IP1 and cyclic AMP formation with EC50 values of 3.0 +/- 0.5 nM (n = 3) and 72.2 +/- 20.7 nM (n = 3), respectively.",
           "heterologous", "RAT receptor in transfected CHO cells", "not stated in the abstract",
           "The ONLY table citation that supports NTSR1's two Gs rows. Effector only (cAMP formation, blocked by SR48692, pA2 7.2), 24-fold less potent than the IP1 response in the same cells; no G protein identified, so a calcium-stimulated cyclase is not excluded by the abstract. Heterologous and rat; in the same abstract the endogenous receptor of mouse N1E115 cells inhibits cAMP instead. This is the shape decision 9.109's caution describes."),
})
S86_SYS = ("native", "MOUSE (endogenous receptor in neuroblastoma clone N1E-115)", "not stated in the abstract")
paper("NTSR1", "3018165", "Snider 1986 J Neurochem 47:1214", AB, "abstract", {
    "Gq/11": (FAM, "Neurotensin also stimulated the release of [3H]inositol phosphates with an EC50 of about 1 nM.", *S86_SYS, "Effector only (inositol phosphates, calcium); no G protein named."),
    "Gi/o": (NO, "Murine neuroblastoma cells (clone N1E-115) possess neurotensin receptors that mediate cyclic GMP synthesis.", *S86_SYS,
             "Inositol phosphates, calcium and cyclic GMP only; no cAMP result and no toxin in the abstract. Not one of GtoPdb's citations for the secondary mechanism."),
    "Gs": (NO, "Murine neuroblastoma cells (clone N1E-115) possess neurotensin receptors that mediate cyclic GMP synthesis.", *S86_SYS,
           "No cAMP result in the abstract. Not one of GtoPdb's citations for the secondary mechanism."),
})
A87_SYS = ("native", "MOUSE (endogenous receptor in differentiated neuroblastoma N1E115)", "not stated in the abstract")
A87_Q = "Fluoroaluminate ions and pertussis toxin had the capacity to modulate positively and negatively, respectively, the formation of inositol triphosphate induced by neurotensin, indicating that GTP-binding proteins are involved in the regulation of inositol phosphate levels by neurotensin receptors."
paper("NTSR1", "3040912", "Amar, Kitabgi & Vincent 1987 J Neurochem 49:999", AB, "abstract", {
    "Gq/11": (FAM, "The association of neurotensin to its receptor in differentiated neuroblastoma N1E115 cells led to a fast and transitory increase of the intracellular concentration in inositol triphosphate and inositol biphosphate", *A87_SYS,
              "Effector only. Note that in this cell the IP3 response was reduced by pertussis toxin (next line), so the paper does not show a pertussis-toxin-insensitive, Gq-type transducer; it shows a phospholipase C response."),
    "Gi/o": (FAM, A87_Q, *A87_SYS,
             "Pertussis toxin 'negatively' modulated neurotensin's IP3 formation, which points to a pertussis-toxin-sensitive G protein in a native mouse cell. The abstract does not say how large the effect was or name the G protein. Not one of GtoPdb's citations for the secondary mechanism. Full text not read (publisher HTTP 403)."),
    "Gs": (NO, A87_Q, *A87_SYS, "Nothing on cAMP stimulation or Gs in the abstract. Not one of GtoPdb's citations for the secondary mechanism."),
})

# ---------------------------------------------------------------- P2RY1
GTP_P2Y1 = "GtoPdb's comment on the primary mechanism, citing this paper and 15509659: 'Purified recombinant human P2Y1 receptors coupled to G alpha q and G alpha 11, but not G alpha 0, G alpha i1, G alpha i2 or G alpha i3.'"
paper("P2RY1", "15509659", "Ding 2005 Am J Physiol Cell Physiol 288:C559", AB, "abstract", {
    "Gq/11": (FAM, "We conclude that the two arginine residues (R333R334) in the COOH terminus of the human P2Y(1) receptor are essential for G(q) coupling.",
              "heterologous", "human receptor stably in CHO-K1 cells", "not stated in the abstract ([3H]MRS2279 binding was done)",
              "'G(q) coupling' is read from inositol phosphate production and calcium mobilization; no G alpha identified."),
    "Gi/o": (NO, "The P2Y(1) ADP receptor activates G(q) and causes increases in intracellular Ca(2+) concentration through stimulation of PLC.",
             "heterologous", "human receptor stably in CHO-K1 cells", "not stated in the abstract",
             "Gq only. The abstract's one mention of a Gi-coupled receptor is P2Y12, as a chimera donor: 'a chimeric P2Y(12) receptor with the P2Y(1) COOH terminus failed to elicit G(q) functional responses'. GtoPdb cites this paper for Gq/11 only; its Gi/Go citations are PMIDs 16957090 and 18689674, neither in the table. Full text not read (publisher HTTP 403)."),
})
paper("P2RY1", "14742685", "Waldo & Harden 2004 Mol Pharmacol 65:426", AB, "abstract", {
    "Gq/11": (FAM, "Both RGS4 and PLC-beta1 were potent and efficacious GTPase-activating proteins for Galphaq and Galpha11 in P2Y1-R-containing vesicles.",
              "heterologous", "human receptor purified from Sf9 insect cells and reconstituted in proteoliposomes with purified G proteins", "not applicable (purified, reconstituted receptor)",
              "Reconstituted system; G alpha 14 and 15/16 are not mentioned in the abstract."),
    "Gi/o": (NO, "Steady-state GTP hydrolysis in vesicles reconstituted with P2Y1-R and Galpha(q)beta(1)gamma(2) was stimulated by the addition of either 2MeADP or RGS4 alone and was increased by up to 50-fold in their combined presence.",
             "heterologous", "human receptor purified from Sf9 cells, reconstituted", "not applicable (purified, reconstituted receptor)",
             "The abstract reports coupling to G alpha q and G alpha 11 and nothing for Gi/o. " + GTP_P2Y1 + " So by the curators' own reading this paper is a NEGATIVE for Go, Gi1, Gi2 and Gi3; that sentence is GtoPdb's, and I could not check it against the full text (Consensus blocked; publisher redirect stub)."),
}, {
    ("Gq/11", "GNAQ"): (SUP, "Gene resolved: 'vesicles reconstituted with P2Y1-R and Galpha(q)beta(1)gamma(2)'."),
    ("Gq/11", "GNA11"): (SUP, "Gene resolved: 'GTPase-activating proteins for Galphaq and Galpha11 in P2Y1-R-containing vesicles'."),
})

# ---------------------------------------------------------------- S1PR4
GR_SYS = ("heterologous", "CHO-K1 cells 'ectopically expressing S1P(4)' and Jurkat T cells overexpressing it; receptor species not stated in the abstract", "not stated")
paper("S1PR4", "12761884", "Graeler 2003 J Cell Biochem 89:507", AB, "abstract", {
    "Gi/o": (FAM, "Here we show that S1P(4) couples directly to Galpha(i) and even more effectively to Galpha(12/13)-subunits of trimeric G-proteins, but not to Galpha(q) unlike other S1P receptors.",
             *GR_SYS, "'Galpha(i)' with no subtype in the abstract; 'Overexpression of S1P(4) in Jurkat T cells induces pertussis toxin-sensitive cell motility'. Full text not read (publisher HTTP 403; Consensus blocked)."),
    "G12/13": (FAM, "Here we show that S1P(4) couples directly to Galpha(i) and even more effectively to Galpha(12/13)-subunits of trimeric G-proteins, but not to Galpha(q) unlike other S1P receptors.",
               *GR_SYS, "The abstract writes 'Galpha(12/13)' without separating G alpha 12 from G alpha 13, so neither gene is resolved from the abstract; the full text may resolve them. The one table citation that supports S1PR4's G12/13 rows. Also a stated negative for Gq, for which the table rightly has no row."),
})
KOH_SYS = ("heterologous", "CHO cells expressing C-terminally tagged Edg-6; receptor species not stated in the abstract (MeSH: Humans, Mice)", "not stated")
paper("S1PR4", "12875654", "Kohno 2003 Genes Cells 8:685", AB, "abstract", {
    "Gi/o": (FAM, "Using these cells, we found that Sph-1-P induced cell migration through cell surface-expressed Edg-6 in a pertussis toxin-sensitive manner.",
             *KOH_SYS, "Inferred from pertussis-toxin sensitivity of migration; no G alpha identified."),
    "G12/13": (NO, "This motility was mediated through the activation of a member of the Rho family of small GTPases, Cdc42.",
               *KOH_SYS, "The abstract reports a pertussis-toxin-sensitive pathway through Cdc42 and names no G12/13 protein; Cdc42 is a small GTPase, not a G alpha subunit. GtoPdb's comment cites this paper for 'Activation of Cdc42'. Full text not read (publisher HTTP 403; Consensus blocked)."),
})

# ---------------------------------------------------------------- build
rows = [r for r in csv.DictReader(open(f"{REPO}/configs/admitted_receptor_g_alpha_coupling.csv")) if r["receptor_gene_symbol"] in RECEPTORS]
primary_family = {}
for r in rows:
    if r["transducer_role"] == "primary":
        primary_family.setdefault(r["receptor_gene_symbol"], set()).add(r["g_alpha_family"])

out, row_status = [], {}
for r in rows:
    rec, gene, fam, role = r["receptor_gene_symbol"], r["g_alpha_gene_symbol"], r["g_alpha_family"], r["transducer_role"]
    pmids = [p for p in r["primary_pubmed_id"].split("|") if p and p != "nan"]
    verdicts = []
    if not pmids:
        v = unread("the row carries no citation: the table's field is 'nan', and GtoPdb's transduction entry for target 297 lists no reference and no comment")
        out.append([rec, gene, fam, role, "none", v, "", "configs/admitted_receptor_g_alpha_coupling.csv; GtoPdb REST /services/targets/297/transduction (27 Nov 2026)", "", "not stated", "not stated", "not stated",
                    "A row with no source at all, which is row 9.99's 'a row left with no source' before any paper is read. GtoPdb gives 'Gq/G11 family, G12/G13 family', effector 'Phospholipase C stimulation', primary, with an empty reference list. Nothing was searched for in this pass beyond that entry."])
        verdicts.append(v)
    for p in pmids:
        label, where, held, fams, genes = PAPERS[(rec, p)]
        verdict, quote, system, species, density, note = fams[fam]
        if (fam, gene) in genes:
            verdict, extra = genes[(fam, gene)]
            note = extra + " " + note
        elif verdict == FAM and any(k[0] == fam for k in genes):
            note = "This gene was not among the subunits the paper tested or names. " + note
        if role == "primary" and fam in primary_family.get(rec, ()):  # question 2 is not asked of these rows
            note = note + " [Primary family and role: question 2 not asked; the system columns are given for the record.]"
        out.append([rec, gene, fam, role, p, verdict, quote, where, held, system, species, density, f"{label}. {note}"])
        verdicts.append(verdict)
    if any(v in (SUP, FAM) for v in verdicts):
        row_status[(rec, gene, fam, role)] = "supported"
    elif any(v.startswith("unread") for v in verdicts):
        row_status[(rec, gene, fam, role)] = "pending on unread"
    else:
        row_status[(rec, gene, fam, role)] = "every citation fails"

with open(OUT, "w", newline="") as handle:
    w = csv.writer(handle)
    w.writerow(["receptor_gene_symbol", "g_alpha_gene_symbol", "g_alpha_family", "transducer_role", "pubmed_id", "verdict", "quotation", "where_read", "held", "system", "species", "receptor_density", "note"])
    w.writerows(out)

print("table rows", len(rows), "lines", len(out), "receptor-PMID pairs", len(PAPERS))
c = Counter("unread" if o[5].startswith("unread") else o[5] for o in out)
print("line verdicts", dict(c))
print("row status", dict(Counter(row_status.values())))
by = {}
for (rec, gene, fam, role), s in row_status.items():
    by.setdefault((rec, fam, role, s), []).append(gene)
for k in sorted(by):
    print(" ", *k, len(by[k]), ",".join(by[k]))
print("held", dict(Counter(v[2] for v in PAPERS.values())))
