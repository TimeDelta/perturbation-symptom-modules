"""Writes batch3.csv for the decision 9.99 pass (batch 3, 27 November 2026). Reads the committed table; edits nothing.

Usage: python make_batch3_csv.py <configs/admitted_receptor_g_alpha_coupling.csv> <batch3.csv>

Verdict convention (batch 1's, kept so the batches can be counted together): "supports" = the paper gives evidence for
the family in this receptor and either names this gene or resolves no gene; "supports the family but not the gene" =
the paper names other genes of the family, or its evidence is pertussis-toxin sensitivity and the row is GNAZ. A
phospholipase C, calcium or Rho response with no transducer test is "does not support" with a note starting
EFFECTOR-ONLY. A cAMP rise (Gs) or cAMP inhibition (Gi/o) with no toxin test is "supports" with "Effector level" in the
note. A research paper whose abstract reports its findings and is silent on a family is "does not support" with a note
starting ABSTRACT-ONLY; a review whose abstract does not enumerate couplings, a paper with no abstract and a list item
with no PMID are "unread".
"""
import csv
import sys
from collections import Counter

TABLE, OUT = sys.argv[1], sys.argv[2]
RECEPTORS = ["ADRA1A", "AGTR1", "EDNRB", "FPR2", "FZD7", "GHSR", "GPER1", "LPAR1", "LPAR5", "PROKR1", "PTGIR", "PTH1R",
             "RXFP1", "TSHR"]
S, FG, NO, NA = "supports", "supports the family but not the gene", "does not support", "not about this receptor"
ABS = "PubMed record, abstract (PubMed connector, 27 Nov 2026)"
EFF = "EFFECTOR-ONLY: an effector response is shown, the transducer is not tested (9.79's reading: shows the arm, not which G protein carries it). "
AO = "ABSTRACT-ONLY: the abstract reports the paper's findings and none concerns this family; full text not open and not read. "
GZ = "Evidence is pertussis-toxin sensitivity, which cannot show Gz (Gz alpha lacks the toxin's cysteine; quotation in batch1.csv from Yokomizo et al. 2000). "
NS = "not stated"


def U(reason):
    return "unread (" + reason + ")"


def spec(verdict, quote, system, species, density, note, genes=None, ptx=False):
    return dict(verdict=verdict, quote=quote, system=system, species=species, density=density, note=note,
                genes=genes or {}, ptx=ptx)


E = {}


def add(receptor, pmid, held, where, **fam):
    names = {"Gio": "Gi/o", "Gq11": "Gq/11", "G1213": "G12/13", "Gs": "Gs"}
    E[(receptor, pmid)] = dict(held=held, where=where, fam={names[k]: v for k, v in fam.items()})


Q14_15 = {"GNA14": (FG, "Gq and G11 named; G14 and G15 not. "), "GNA15": (FG, "Gq and G11 named; G14 and G15 not. ")}
QONLY = {g: (FG, "Gq named; this gene not. ") for g in ("GNA11", "GNA14", "GNA15")}
GAS = {"GNAL": (FG, "G alpha s named; G alpha olf not. ")}
GI_NOT_GO = {g: (FG, "'Gi' named without subtype; Go, Gz and the transducins are not named. ") for g in ("GNAO1", "GNAZ", "GNAT1", "GNAT2", "GNAT3")}

# ---------------------------------------------------------------- ADRA1A
q = "Although all three subtypes activate the same G(q/11) signaling pathway, they also appear to interact with different protein binding partners."
add("ADRA1A", "14609720", "abstract", ABS,
    Gq11=spec(S, q, NS, "human subtypes named (review)", NS, "Hague et al. 2003, review; secondhand, no experiment in the abstract. ", genes=Q14_15),
    G1213=spec(U("review; the abstract names G(q/11) only and says of other pathways 'yet to be clearly elucidated'; full text not open: Elsevier, Consensus blocked, no PMC copy"), q, NS, NS, NS,
               "GtoPdb (27 Nov 2026) cites this review and 14761886, 11337028, 14736339 for its secondary G12/G13 mechanism; 14761886 (Kawanabe 2004, CHO stably expressing alpha1A, dominant negative G13 but not G12) is the primary paper and is not in the table."))
q = "Significant advances have also been made in the elucidation of signaling pathway components, resulting in the identification of novel pathways that can lead to pathologic conditions."
u = U("review; the abstract names no G-protein family; full text not open: Elsevier, Consensus blocked, no PMC copy")
add("ADRA1A", "11337028", "abstract", ABS,
    Gq11=spec(u, q, NS, NS, NS, "Michelotti et al. 2000, review. "),
    G1213=spec(u, q, NS, NS, NS, "Michelotti et al. 2000, review. "))

# ---------------------------------------------------------------- AGTR1
q = "AT(1) receptors are predominantly coupled to G(q/11), and signal through phospholipases A, C, D, inositol phosphates, calcium channels, and a variety of serine/threonine and tyrosine kinases."
add("AGTR1", "10977869", "abstract", ABS,
    Gq11=spec(S, q, NS, NS, NS, "de Gasparo et al. 2000, IUPHAR review XXIII; secondhand. ", genes=Q14_15),
    Gio=spec(U("review; the abstract names G(q/11) only, 'predominantly'; full text not open: pharmrev.aspetjournals.org robots file disallows, DOI resolves to an Elsevier stub, Consensus blocked, no PMC copy"), q, NS, NS, NS,
             "The only citation on the eight Gi/o rows, which the table ranks primary. GtoPdb lists one mechanism 'Gi/Go family, Gq/G11 family' with this one reference."))

# ---------------------------------------------------------------- EDNRB
q = "These actions, mediated via an interaction with two major subtypes of cell surface seven-transmembrane receptors (ET(A) and ET(B)), are coupled to their effector systems by several distinct types of guanine nucleotide regulatory proteins (both inhibitory and stimulatory G proteins)."
u = U("review; the abstract's one G-protein sentence bundles ET(A) and ET(B) and apportions nothing between them; full text not open (Karger; no PMC copy)")
add("EDNRB", "9226297", "abstract", ABS,
    Gq11=spec(U("review; the abstract names phospholipase C but no Gq/11; full text not open (Karger; no PMC copy)"), q, NS, NS, NS, "Douglas & Ohlstein 1997. "),
    Gio=spec(u, q, NS, NS, NS, "Douglas & Ohlstein 1997. 'Inhibitory G proteins' is named, for the two receptors together. "),
    Gs=spec(u, q, NS, NS, NS, "Douglas & Ohlstein 1997. 'Stimulatory G proteins' is named, for the two receptors together. "))
for title, what in (("Endothelin receptors and signalling mechanisms.", "a book: Pollock DM, Highsmith RF (1998), Springer, Berlin, ISBN 3540559701, pp 1-224 (as GtoPdb gives it)"),
                    ("Cell signalling by endothelin peptides.", "Simonson MS (2001), Handb Exp Pharmacol 152:115-140 (as GtoPdb gives it)")):
    u = U("list item is a title, not a PMID; " + what + "; no PubMed record (title search: 0 hits); not obtained")
    add("EDNRB", title, "not held", "not read", Gq11=spec(u, "", NS, NS, NS, ""), Gio=spec(u, "", NS, NS, NS, ""), Gs=spec(u, "", NS, NS, NS, ""))
q = "These observations indicate that both ET(A) and ETB receptors are able to couple to Gq, G11, Gs and Gi2, and suggest that endothelin receptors stimulate multiple effectors via several types of G protein simultaneously."
n = "Takigawa et al. 1995: COS-7, receptor cDNA 'transfected alone or together with four different G protein alpha subunit cDNAs', so each named coupling was seen with the transducer supplied by co-transfection (the qualification 9.99 records for HRH2's GNA14 and GNA15). "
add("EDNRB", "7882989", "abstract", ABS,
    Gq11=spec(S, q, "heterologous", "not stated in abstract (MeSH: Rats)", NS, n + "Without G alpha, 'ETB-receptor-transfected cells also produced Ins(1,4,5)P3'. ", genes=Q14_15),
    Gio=spec(FG, q, "heterologous", "not stated in abstract (MeSH: Rats)", NS, n + "Gi2 only, and only 'when G alpha i2 was co-transfected'; pertussis toxin abolished it. ", genes={"GNAI2": (S, "Gi2 named. ")}),
    Gs=spec(S, q, "heterologous", "not stated in abstract (MeSH: Rats)", NS, n + "Without G alpha, 'ET-1 also stimulated production of cAMP in ET(A) or ETB receptor-transfected cells'. ", genes=GAS))

# ---------------------------------------------------------------- FPR2
w = "PMC2191537, full text through the PubMed connector full-text tool, 27 Nov 2026 (inline, not on disk; the text is OCR of a scanned article, and its hyphenation and character errors are normalized in the quotation); Summary, Results, Table 2"
add("FPR2", "8006586", "full text", w,
    Gio=spec(S, "Selective inhibition of LXA4-induced release of 3H-arachidonate from pINF114 transfected CHO cells was observed when labeled cells were exposed to PT (4-6 h, 37 C) before agonist addition (Table 2).",
             "both", "human", "~2,000 LXA4 receptors per cell on intact transfected CHO cells (transient, DEAE-dextran, 20-30% of cells transfected); ~1,800/cell on the neutrophil surface (the paper's reference 4)",
             "Fiore et al. 1994. The G-protein test is in transfected CHO (Table 2: 89.9% inhibition at 10 ng/ml toxin, 100% at 100 ng/ml; LXA4 also stimulated GTPase); the native statement is the Summary's 'Lipoxin A4 (LXA4) triggers selective responses with human neutrophils that are pertussis toxin sensitive'. No G alpha identified. ", ptx=True),
    Gq11=spec(NO, "Selective inhibition of LXA4-induced release of 3H-arachidonate from pINF114 transfected CHO cells was observed when labeled cells were exposed to PT (4-6 h, 37 C) before agonist addition (Table 2).",
              "heterologous", "human", "~2,000 LXA4 receptors per cell on intact transfected CHO cells",
              "Read in full: the response measured was abolished by pertussis toxin (Table 2, 100% at 100 ng/ml), no toxin-insensitive component is reported and Gq does not occur in the paper. "))
q = "LXA4-induced phospholipase D (PLD) activation gave a biphasic concentration-dependent response comprised of at least two components: one phase being islet-activating protein (IAP)-sensitive (LXA4 10(-9) mol/L peak activity) and the other was staurosporine-sensitive (LXA4 10(-7) mol/L peak activity)."
add("FPR2", "8389617", "abstract", ABS,
    Gio=spec(S, q, "native", "human", NS, "Fiore et al. 1993: differentiated HL-60 cells and human neutrophils, before the receptor was cloned, so the receptor is identified by its ligand (specific [3H]LXA4 binding). Islet-activating protein is pertussis toxin. No G alpha identified. ", ptx=True),
    Gq11=spec(NO, q, "native", "human", NS, AO + "The second phase is defined by staurosporine sensitivity, a kinase inhibitor, not by a G protein. "))
n = ("Jiang et al. 1996 study 'the cDNA encoding the C5a receptor or fMLP receptor' in COS-7; the strings FPRL1, FPR2 and lipoxin do not occur in the paper. That 'the fMLP receptor' cDNA of 1996 is FPR (today FPR1) is this pass's reading and has no quotation behind it. "
     "System, species and density columns describe that other receptor (density is given for the C5a receptor only: '300-375 fmol per 1 x 10^5 cells'). ")
w = "full text through the Consensus connector full-text tool (doi 10.1074/jbc.271.23.13430), 27 Nov 2026, inline, not on disk (Greek letters restored from the substitute glyphs of the returned text); Results and Introduction"
add("FPR2", "8662841", "full text", w,
    Gio=spec(NA, "we interpret this result to conclude that the receptors for C5a and fMLP may interact with endogenous PTx-sensitive G proteins, presumably Gi2 proteins, and cause release of the βγ subunits, which activate the recombinant PLC β2.",
             "heterologous", "not stated", "not stated for the fMLP receptor", n),
    Gq11=spec(NA, "COS-7 cells transfected with the cDNA encoding the C5a receptor or fMLP receptor alone showed no ligand-dependent accumulation of IPs (Fig. 1), confirming the report that the C5a and fMLP receptors do not couple to Gαq/11 (27) (COS-7 cells contain endogenous Gαq/11 but not Gα16 (26)).",
              "heterologous", "not stated", "not stated for the fMLP receptor", n + "What the paper says of that receptor is a NEGATIVE for Gq/11; it reports coupling to G alpha 16 from earlier work ('have previously been shown to couple selectively to PTx-insensitive Gα subunit, Gα16'). "))
q = "Our results suggest that (i) the fMet-Leu-Phe receptor is associated with a Ni GTP regulatory protein, and (ii) a fMet-Leu-Phe-Ni complex is important in the control of several neutrophil functions, probably involving multiple transduction systems, including adenylate cyclase."
n = ("Lad et al. 1985: 'the fMet-Leu-Phe receptor' of human neutrophil plasma membranes, published before either formyl peptide receptor was cloned; the abstract does not and could not say which. Attributing it to the high-affinity fMLP receptor (FPR1) is this pass's reading, with no quotation behind it. "
     "The PMC copy (PMC397148, saved 842628f57f63c26d.html) is a scan with the abstract as its only text. System and species describe that receptor. ")
add("FPR2", "2983319", "abstract", ABS,
    Gio=spec(NA, q, "native", "human", NS, n), Gq11=spec(NA, q, "native", "human", NS, n + "Nothing in the abstract concerns a toxin-insensitive G protein. "))
q = "Furthermore, we show that cyclic ADP-ribose can directly induce intracellular Ca++ release in neutrophils and is required for sustained extracellular Ca++ influx in neutrophils that have been stimulated by the bacterial chemoattractant, formyl-methionyl-leucyl-phenylalanine (fMLP)."
n = AO + "Partida-Sanchez et al. 2001: CD38-deficient mouse neutrophils and fMLP; the abstract names no G protein and no formyl peptide receptor subtype. Full text: Consensus blocked, no PMC copy. "
add("FPR2", "11689885", "abstract", ABS,
    Gio=spec(NO, q, "native", "mouse", NS, n),
    Gq11=spec(NO, q, "native", "mouse", NS, n + "This and 17191385 are GtoPdb's only two references for its secondary Gq/G11 mechanism, whose comment reads 'Many of these receptors also couple to Gq in addition to Gi proteins' - a sentence about a group of receptors, not a measurement on FPR2/ALX. "))
u = U("PubMed holds no abstract; a review chapter, Adv Exp Med Biol 590:171-83, on CD38 by its title; full text not open")
add("FPR2", "17191385", "not held", "PubMed record (title only; no abstract)",
    Gio=spec(u, "", NS, NS, NS, "Partida-Sanchez et al. 2007, 'CD38: an ecto-enzyme at the crossroads of innate and adaptive immune responses'. "),
    Gq11=spec(u, "", NS, NS, NS, "Partida-Sanchez et al. 2007, 'CD38: an ecto-enzyme at the crossroads of innate and adaptive immune responses'. One of GtoPdb's two Gq/G11 references. "))

# ---------------------------------------------------------------- FZD7
w = "full text through the Consensus connector full-text tool (doi 10.1111/bph.12364), 27 Nov 2026 (first part saved consensus_fulltext_1.txt; second part inline, quoted in the progress log); sections 'FZD7' and 'Evidence for the physiological relevance of FZD-G protein signalling'; reference list A-V not returned"
rev = "Dijksterhuis, Petersen & Schulte 2014, IUPHAR Review 3; secondhand for every statement. "
add("FZD7", "24032637", "full text", w,
    Gs=spec(S, "In the same study, mass spectrometry and co-immunoprecipitation studies revealed an association between FZD7 and Gαs and possibly Gαo.",
            NS, "mouse (the study cited, von Maltzahn et al. 2012, is on mouse skeletal muscle)", NS,
            rev + "Also: 'in myotubes it was shown that FZD7, WNT7A, Gα(s) and PI3K interact to induce the subsequent activation of the Akt/mammalian target of rapamycin growth pathway (von Maltzahn et al., 2012)'. The review does not say whether the co-immunoprecipitation used endogenous or expressed protein; the primary paper was not read. An association, not a measured activation. ", genes=GAS),
    Gio=spec(FG, "In E. coli experiments, WNT-5A induced FZD7-dependent Gαo activation, whereas WNT-3A and WNT-7A were less effective (Katanaev and Buestorf, 2009).",
             "both", "not stated for the E. coli experiment; Xenopus laevis for the toxin experiment; mouse for the co-immunoprecipitation", NS,
             rev + "Three statements: G alpha o activation in an E. coli reconstitution (heterologous); 'possibly Gαo' by co-immunoprecipitation; and 'In X. laevis embryo experiments, tissue separation was restored by co-expression of PKCα after blocking G protein-mediated signalling with the inhibitor PTX (Winklbauer et al., 2001)' (native, amphibian). "
             "The E. coli source is without peer review: Crossref holds Katanaev & Buestorf 2009 as a Nature Precedings preprint (doi 10.1038/npre.2009.2765.1, 9 Jan 2009) and a meeting abstract; which the review cites was not read. "
             "TRAP: the review's sentence naming Gαo, Gαi1 and Gαi2 and the negatives for Gαz, Gαs, Gαq, Gα12 is about FZD1 ('In a study with FZD1-expressing L-cells ...'), not FZD7. ",
             genes={"GNAO1": (S, "G alpha o named (E. coli reconstitution; 'possibly' by co-immunoprecipitation). ")}))

# ---------------------------------------------------------------- GHSR
w = "PMC article page PMC3281683, read with read_public_page.py 27 Nov 2026 (saved fc10a20484b4bb4e.html); Experimental Procedures and Results"
dn = "Damian et al. 2012: human GHS-R1a purified and reconstituted as a monomer in lipid discs with purified G proteins ('Cephalopod Gαq was purified from dark-adapted retinas of Sepia officinalis'; 'Gαi2 and Gβ1γ2 were produced ...'), plus HEK293T transfection for inositol phosphates. "
add("GHSR", "22117076", "full text", w,
    Gq11=spec(FG, "As shown in Fig. 3B, a significant increase in GTPγS binding to Gαq was observed in the presence of the purified ligand-free GHS-R1a receptor, as compared with the binding measured in the absence of the receptor.",
              "heterologous", "human receptor; squid (Sepia officinalis) G alpha q", "not stated (purified receptor in lipid discs; transfected HEK293T)",
              dn + "Reconstituted and transfected only, which the owner's ruling of 2 November 2026 holds too weak to stand alone. ", genes={"GNAQ": (S, "G alpha q named. ")}),
    Gio=spec(NO, "Such an increase was specific of Gαq, because no significant change in GTPγS was observed with the two other Gα subtypes, i.e. Gαi and Gαs (supplemental Data S3).",
             "heterologous", "human receptor", "not stated (purified receptor in lipid discs)",
             dn + "A stated NEGATIVE for G alpha i (G alpha i2) in the reconstituted system; the paper reports no Gi/o coupling. GtoPdb cites this paper, 15905359 and 21402696 for a secondary 'Gi/Go family, G12/G13 family, G protein independent mechanism'; neither of the other two abstracts names Gi/o. "),
    G1213=spec(NO, "All these data establish that the monomeric GHS-R1a reconstituted in lipid discs is functional toward its two main partners, Gαq and arrestin.",
               "heterologous", "human receptor", "not stated (purified receptor in lipid discs)",
               dn + "G12, G13 and Rho do not occur in the text; only G alpha q, G alpha i2 and G alpha s were tested. GtoPdb's G12/13 evidence is 21402696 (Sivertsen 2011: serum response element, 'conceivably the Gα(12/13) pathway', COS/HEK cells), which the table does not carry. "))
w = "PMC article page PMC2887579, read with read_public_page.py 27 Nov 2026 (saved 2279a244408f75c9.html); whole text searched"
n = "Stevens & Parsi 2010, a review of endoscopic ultrasound in chronic pancreatitis; 'ghrelin', 'GHS' and 'G protein' do not occur in it. A wrong PMID, and GtoPdb's own (its primary-mechanism reference list for target 246 carries it, read 27 Nov 2026). "
q = "Endoscopic ultrasound (EUS) has become a well accepted test for the diagnosis of chronic pancreatitis."
add("GHSR", "20556829", "full text", w, Gq11=spec(NA, q, NS, NS, NS, n), Gio=spec(NA, q, NS, NS, NS, n), G1213=spec(NA, q, NS, NS, NS, n))

# ---------------------------------------------------------------- GPER1
q = "Activating GPR30 by estrogen resulted in intracellular calcium mobilization and synthesis of phosphatidylinositol 3,4,5-trisphosphate in the nucleus."
add("GPER1", "15705806", "abstract", ABS,
    Gio=spec(NO, q, NS, "not stated in abstract (MeSH: Humans, Transfection)", NS, EFF + "Revankar et al. 2005; the abstract names no G protein and no toxin. Full text (Science) not open. "),
    Gs=spec(NO, q, NS, "not stated in abstract (MeSH: Humans, Transfection)", NS, AO + "Revankar et al. 2005. GtoPdb's references for its secondary Gs mechanism are 15539556 and 11773440, neither in the table; this is one of its three Gi/Go references. "))
q = "Consistent with acting through a G protein-coupled receptor, estradiol signaling to Erk-1/-2 occurred via a Gbetagamma-dependent, pertussis toxin-sensitive pathway that required Src-related tyrosine kinase activity and tyrosine phosphorylation of tyrosine 317 of the Shc adapter protein."
gs = AO + "GtoPdb's references for its secondary Gs mechanism are 15539556 (Thomas 2005) and 11773440 (Filardo 2002), neither in the table; this is one of its three Gi/Go references. "
add("GPER1", "11043579", "abstract", ABS,
    Gio=spec(S, q, "both", "human", NS, "Filardo et al. 2000: SKBR3 breast cancer cells with endogenous GPR30 and MDA-MB-231 cells transfected with GPR30; the abstract does not say in which the toxin was used. No G alpha identified. ", ptx=True),
    Gs=spec(NO, q, "both", "human", NS, gs))
q = "GPR30-dependent activation of ERK1/2 by E2 and phytoestrogens occurs via a Gbetagamma-associated pertussis toxin-sensitive pathway that requires both Src-related and EGF receptor tyrosine kinase activities."
add("GPER1", "15090535", "abstract", ABS,
    Gio=spec(S, q, "both", "human", NS, "Maggiolini et al. 2004: SKBR3 cells (endogenous GPR30, antisense control) and GPR30-transfected MDA-MB 231 and BT-20 cells; the abstract does not say in which the toxin was used. No G alpha identified. ", ptx=True),
    Gs=spec(NO, q, "both", "human", NS, gs))

# ---------------------------------------------------------------- LPAR1
w = "PMC article page PMC27607, read with read_public_page.py 27 Nov 2026 (saved 78588d1518798374.html); Results and Discussion"
fk = "Fukushima et al. 1998: vzg-1 expressed in RH7777 hepatoma (transient) and B103 neuroblastoma (stable), with TSM, 'a neuroblast cell line endogenously expressing vzg-1'. "
dens = "no Bmax or sites/cell; 'Specific binding in pflag/vzg-1-transfected cells was 6.4 ± 0.9 cpm/μg protein, 60% of total binding'"
sp = "mouse gene (vzg-1; species not stated in the sentences read) in rat cell lines; TSM is a mouse line"
add("LPAR1", "9600933", "full text", w,
    Gio=spec(FG, "LPA increased [35S]-GTPγS binding in the immunoprecipitates with anti-Gαi3 antibody from S-3, over A-5 (Fig. 2E), confirmed by Western blot of the labeled protein (data not shown), indicating that VZG-1 directly coupled to Gi.",
             "both", sp, dens,
             fk + "Also '[35S]-GTPγS binding increased in response to 1 nM–1 μM LPA and was blocked by pretreatment of cells with functional PTX (Fig. 2C)' in S-3, S-7 and the endogenous TSM line. The antibody 'recogniz[es] Gαi1 and Gαi2 less than Gαi3'. ",
             genes={"GNAI3": (S, "G alpha i3 named (immunoprecipitation). ")}),
    Gq11=spec(NO, "Although we could not demonstrate direct coupling of VZG-1 to other G proteins, Western blot analysis of the cell lines showed that G proteins thought to be involved in LPA signaling were expressed in control B103 and RH7777 cell lines, although the latter did not express Go (Fig. 2F).",
              "heterologous", sp, dens, fk + "Read in full: no phospholipase C, inositol phosphate or calcium measurement in the paper; the anti-Gαq/11 antibody was not 'useful for immunoprecipitation'. "),
    G1213=spec(NO, "It signals through at least two distinct pathways—a Gi/Go pathway and a PTX-insensitive pathway that involves Rho activation—in vzg-1 null cell lines from both a neuronal and nonneuronal lineage (Fig. 6).",
               "heterologous", sp, dens, EFF + fk + "The arm is Rho (C3 exoenzyme-sensitive stress fibres and neurite retraction); G12/13 was not tested: 'Although we could not demonstrate direct coupling of VZG-1 to other G proteins', the anti-Gα13 antibody not being useful. "))
q = "Each of the receptors could couple to multiple G-proteins and induced LPA-dependent inositol phosphate production, mitogen-activated protein kinase activation, and arachidonic acid release while inhibiting forskolin-induced cAMP accumulation, although the efficacy and potency of LPA varied from receptor to receptor."
ish = "Ishii et al. 2000: mouse LP(A1), LP(A2), LP(A3) 'heterologously expressed in B103 rat neuroblastoma cells' by retrovirus. Abstract only (Consensus blocked; ASPET). "
add("LPAR1", "11040035", "abstract", ABS,
    Gio=spec(S, q, "heterologous", "mouse receptor in rat cells", NS, "Effector level (inhibition of forskolin-induced cAMP); no toxin test in the abstract. " + ish),
    Gq11=spec(NO, q, "heterologous", "mouse receptor in rat cells", NS, EFF + "Inositol phosphate production; 'could couple to multiple G-proteins' names none. " + ish),
    G1213=spec(NO, q, "heterologous", "mouse receptor in rat cells", NS, EFF + "'LPA induced cell rounding in LP(A1)- and LP(A2)-expressing cells'; no G12/13 or Rho test in the abstract. " + ish))

# ---------------------------------------------------------------- LPAR5
w = "full text through the Consensus connector full-text tool (doi 10.1074/jbc.M603670200), 27 Nov 2026 (saved consensus_fulltext_1.txt and lee2006_from_consensus.txt; chars 0-39,861 of 41,549); Experimental Procedures, Results, Discussion"
lee = "Lee et al. 2006: human GPR92, HA-tagged, retrovirally expressed in rat B103 neuroblastoma ('B103 cells do not express endogenous GPR92 mRNA'). No native-cell experiment. "
dens = "'transduction of single-copy GPR92 expression'; binding as dpm only (specific 341 ± 23 dpm per 30 μg membrane against 87 ± 37 in controls); no Bmax or sites/cell"
add("LPAR5", "16774927", "full text", w,
    Gq11=spec(S, "However, PTX had no effect on calcium levels (Fig. 5D). These results indicate that GPR92 couples to Gq.",
              "heterologous", "human receptor in rat cells", dens,
              lee + "By minigene: calcium 'increase was significantly blocked by expression of a Gq minigene (18 of 27 cells were completely blocked, Fig. 5C)'; the minigene is 'Gq/11 (MGLQLNLKEYNLV)'. ",
              genes={"GNA14": (FG, "Gq/11 minigene; G14 and G15 not addressed. "), "GNA15": (FG, "Gq/11 minigene; G14 and G15 not addressed. ")}),
    G1213=spec(S, "Only blockade of G12/13 (using G12 and G13 minigenes) and downstream Rho (using Rho kinase inhibitor, Y27632) could block neurite retraction (Fig. 3D).",
               "heterologous", "human receptor in rat cells", dens, lee + "Both G12 and G13 minigenes named. "))

# ---------------------------------------------------------------- PROKR1
q = "In functional assays, mammalian cells expressing PK-Rs responded to prokineticins in a concentration-dependent manner."
n = AO + "Soga et al. 2002: the abstract names no G protein, effector or toxin (MeSH: Luciferases; Genes, Reporter). Consensus blocked; Elsevier. "
add("PROKR1", "12427552", "abstract", ABS,
    Gq11=spec(NO, q, "heterologous", "human", NS, n), Gs=spec(NO, q, "heterologous", "human", NS, n))
w = "full text through the Consensus connector full-text tool (doi 10.1074/jbc.M202139200), 27 Nov 2026, inline, not on disk (quotes in the progress log; symbols restored from the substitute glyphs of the returned text); Results"
dens = "Bmax = 11.2 ± 2.27 fmol/10^5 cells (COS-7, transient; about 67,000 sites per cell averaged over all cells, this pass's arithmetic)"
lin = "Lin et al. 2002: human PKR1 (GPR73a), transient in CHO (calcium) and COS-7 (inositol phosphates, binding). "
add("PROKR1", "11886876", "full text", w,
    Gq11=spec(FG, "PK1- and PK2-induced calcium mobilization was not affected by pertussis toxin treatment in transiently transfected CHO cells (data not shown), suggesting that GPR73a and GPR73b couple exclusively to Gq rather than to Gi/o.",
              "heterologous", "human", dens, lin + "By inference: toxin-insensitive calcium and inositol phosphate production; no direct G-protein test, and the toxin result is 'data not shown'. ", genes={"GNAQ": (S, "Gq named. ")}),
    Gs=spec(NO, "Finally neither GPR73a nor GPR73b had an effect on stimulation or inhibition of adenylate cyclase (data not shown).",
            "heterologous", "human", dens, lin + "A stated NEGATIVE for an adenylate cyclase response. GtoPdb's reference for its secondary Gs mechanism is 15772293 (Chen 2005: 'induce cAMP accumulation in PKR-expressing cells', COS cells), not in the table. "))
q = "Effects on chemotaxis and cytokine are not pertussis-toxin sensitive, but are completely prevented by addition of the phospholipase inhibitor U73122, suggesting a G(q) protein is involved in the Bv8-induced effects."
mar = "Martucci et al. 2006: mouse macrophages, endogenous receptors; 'Studies in PKR-1 knockout mice indicate that all the activities exerted by Bv8 on macrophages are mediated by the PKR-1 receptor'. Abstract only (PMC page: human check; connector and Consensus hold no text; Wiley 403). "
add("PROKR1", "16299550", "abstract", ABS,
    Gq11=spec(FG, q, "native", "mouse", NS, mar + "By inference (toxin-insensitive, U73122-sensitive); no direct G-protein test. ", genes={"GNAQ": (S, "Gq named. ")}),
    Gs=spec(NO, q, "native", "mouse", NS, AO + mar))

# ---------------------------------------------------------------- PTGIR
q = "Iloprost in a concentration-dependent fashion increased cAMP level and generated inositol phosphates in these cells, indicating that the receptor couples to multiple signal transduction pathways."
nam = "Namba et al. 1994: mouse prostacyclin receptor cDNA 'permanently expressing' in Chinese hamster ovary cells. Abstract only (J Biol Chem; jbc.org robots file disallows). "
add("PTGIR", "7511597", "abstract", ABS,
    Gs=spec(S, q, "heterologous", "mouse", "not stated in abstract (binding Kd 4.6 nM given, no Bmax)", "Effector level (cAMP); no G protein identified. " + nam),
    Gq11=spec(NO, q, "heterologous", "mouse", "not stated in abstract (binding Kd 4.6 nM given, no Bmax)",
              EFF + nam + "GtoPdb's references for its secondary 'Gi/Go family, Gq/G11 family' mechanism are 12016224 (Miggin & Kinsella 2002, RETRACTED per GtoPdb and PubMed) and 7532011; this paper is not among them. GtoPdb's comment: 'Gq signalling has been reported in heterologous expression systems but it is unclear whether this coupling occurs widely in native cells or tissues'. "),
    Gio=spec(NO, q, "heterologous", "mouse", "not stated in abstract (binding Kd 4.6 nM given, no Bmax)", AO + nam))
q = "We suggest that in HEL cells (1) EP1 and EP3 receptor subtypes activate G1 proteins, that (2) the EP2 receptor subtype activates Gs proteins and that (3) the IP receptor activates both Gi and Gs proteins."
sch = ("Schwaner et al. 1995: membranes of the human erythroleukaemia line HEL, endogenous receptors, assigned by agonist selectivity (iloprost, which 'additionally, bind[s] to the EP1 subtype', and cicaprost). "
       "'PGE2, sulprostone, iloprost and cicaprost stimulated cholera toxin-catalysed ADP-ribosylation as well as labelling with GTP azidoanilide of membrane proteins comigrating with immunologically identified Gi protein alpha subunits. Furthermore, PGE2, iloprost and cicaprost enhanced GTP azidoanilide-labelling of Gs protein alpha subunits'. ('G1' in the quotation is the record's rendering of Gi.) Abstract only. ")
add("PTGIR", "7532011", "abstract", ABS,
    Gs=spec(S, q, "native", "human", NS, sch, genes=GAS),
    Gio=spec(S, q, "native", "human", NS, sch + "Membrane preparation: Hermans 2003's caution quoted in 9.79 applies ('disruption of the cellular organisation may favour the promiscuous coupling'). ", genes=GI_NOT_GO),
    Gq11=spec(NO, q, "native", "human", NS, AO + "The study examined Gs and Gi-type proteins only. " + "Schwaner et al. 1995, HEL membranes. This is one of GtoPdb's two references for the secondary 'Gi/Go family, Gq/G11 family' mechanism; it bears on the Gi half only. "))

# ---------------------------------------------------------------- PTH1R
q = "When cells were cotransfected with the cDNAs of receptor and different alpha-subunits of the Gq family (G alpha q, G alpha 11, G alpha 14, G alpha 15, and G alpha 16, a severalfold increase in the ligand-dependent inositol phosphate production could be observed, indicating that the receptors functionally interacted with all alpha-subunits of the G alpha q family."
off = "Offermanns et al. 1996: PTH/PTHrP receptor in COS-7 and HEK293. Abstract only. "
add("PTH1R", "8732687", "abstract", ABS,
    Gs=spec(S, "In COS-7 cells expressing the receptor alone, addition of the respective ligands resulted in the accumulation of cAMP and inositol phosphates.",
            "heterologous", "not stated in abstract (MeSH: Humans, Rats)", NS, "Effector level (cAMP); the abstract says regulation of adenylyl cyclase 'is thought to involve the G protein G(s)'. " + off),
    Gq11=spec(S, q, "heterologous", "not stated in abstract (MeSH: Humans, Rats)", NS,
              off + "All four genes are named, each under co-transfection of the G alpha subunit (the qualification 9.99 records for HRH2's GNA14 and GNA15). And: 'whereas PTH treatment of HEK293 cells coexpressing both the PTH/PTHrP receptor and G alpha q increased both second messengers, the same treatment in cells expressing the PTH/PTHrP receptor alone increased only cAMP'; 'activation of phospholipase C ... required higher ligand concentrations'. "))
q = "In stably transfected 293 cells, however, the full-length receptor as well as the majority of truncated constructs stimulated AC exclusively but failed to activate PI-PLC."
sn = "Schneider et al. 1994: human PTH receptor, transient in COS-1 and stable in 293 cells. Abstract only. "
add("PTH1R", "8082781", "abstract", ABS,
    Gs=spec(S, "Our results suggest that a core region of the human PTH receptor (first, second, third intracellular loop) can interact promiscuously with different G proteins and that the C-terminus of the full-length receptor directs the receptor towards an interaction with Gs.",
            "heterologous", "human", NS, "Effector level (adenylyl cyclase). " + sn),
    Gq11=spec(NO, q, "heterologous", "human", NS,
              EFF + sn + "PI-PLC coupling 'was observed with the full-length receptor' in transient COS-1 expression and not in stable 293 cells; the G protein shown by toxin is Gi, for the truncated R483 only ('functional coupling of R483 to Gi proteins'). "))
q = "Incubation of C21 membranes (but not C20 membranes) with [Nle8,18, Tyr34]-bovine PTH(1-34) amide (bPTH[1-34]) led to concentration-dependent incorporation of GTP-AA into the two isoforms of G alpha s, into G alpha q/11, and to a much lesser extent into G alpha i(1)."
sw = ("Schwindinger et al. 1998: photoaffinity labelling with peptide antisera, in 'rat osteoblast-like cells (ROS 17/2.8), and in human embryonal kidney cells expressing the cloned human PTH/parathyroid hormone-related peptide (PTHrP) receptor at 40,000 receptors/cell (C20) or 400,000 receptors/cell (C21)'. "
      "'In ROS 17/2.8 cells, bPTH(1-34) increased the incorporation of GTP-AA into G alpha s, but not into G alpha q/11 or G alpha i.' Abstract only. ")
add("PTH1R", "9704578", "abstract", ABS,
    Gs=spec(S, q, "both", "human receptor (HEK); rat (ROS 17/2.8, endogenous)", "400,000 receptors/cell (labelled); 40,000 receptors/cell (C20: no labelling reported, 'but not C20 membranes')", sw + "G alpha s labelled in the native rat cells as well. ", genes=GAS),
    Gq11=spec(S, q, "heterologous", "human receptor (HEK)", "400,000 receptors/cell; NOT seen at 40,000 receptors/cell",
              sw + "The Gq/11 labelling is density-dependent in the transfected cells and ABSENT in the native osteoblast-like cells: the pattern Zhu et al. 1994's caution (9.109) describes. GtoPdb also cites 10856878 (Esbrit 2000: rat Walker 256 tumour cells, endogenous receptor at 90,000 sites/cell, 'functional PTHR coupling to G(alpha)(q/11)'), a native observation the table does not carry. ", genes=Q14_15))
q = "Employing a combination of NMR methods and computer-based structural refinement, structural features involved in the activation of Galpha(s) by the PTH receptor (PTH1R) have been determined."
pl = "Plati et al. 2007: NMR of a receptor peptide, PTH1R(402-408) of the third intracellular loop, bound to G alpha s, with molecular dynamics; not a cell system. Abstract only (PMC page: human check; connector: no text). "
add("PTH1R", "17040990", "abstract", ABS,
    Gs=spec(S, q, NS, "not stated in abstract", "not applicable (peptide in vitro)", pl + "Structural, on a coupling 'previously shown'; reconstituted in vitro. ", genes=GAS),
    Gq11=spec(NO, q, NS, "not stated in abstract", "not applicable (peptide in vitro)", AO + pl + "The paper's subject is G alpha s. "))

# ---------------------------------------------------------------- RXFP1
def rx(pmid, quote, system, species, gs_note, gio=None, gs_genes=None, gs_verdict=S, held="abstract", where=ABS, density=NS):
    gio = gio or spec(NO, quote, system, species, density, AO + gs_note)
    add("RXFP1", pmid, held, where, Gs=spec(gs_verdict, quote, system, species, density, gs_note, genes=gs_genes), Gio=gio)


rx("17509748", "The heterodimeric peptide hormone relaxin acts through the novel G-protein coupled receptor LGR7 to elicit the production of cAMP in the human monocyte cell line THP-1.",
   "both", "human", "Effector level (cAMP). Anand-Ivell et al. 2007: THP-1 (endogenous) and LGR7-transfected HEK293T; 'The very small number of receptors on the cell surface, and the lack of response in cell membranes imply the involvement of a cytoplasmic signal amplification process'. No G protein identified. ",
   density="'very small number of receptors on the cell surface' (THP-1; no figure in abstract)")
rx("11517286", "Upon RLX stimulation, both cell types showed a rapid increase in cAMP accumulation, which could be inhibited by an inhibitor of G-protein activation, GDP-beta-S.",
   "native", "human", "Effector level (cAMP), with G-protein involvement by GDP-beta-S. Bartsch et al. 2001: primary human endometrial stromal cells and THP-1, before the receptor was cloned ('The relaxin receptor has so far avoided molecular cloning'), so the receptor is identified by its ligand. Gs not named. ")
q = "This study supports a time-dependent biphasic cAMP response: an initial short Gs-adenylate cyclase-mediated cAMP response is followed by receptor signal switching to a Gi-PI3-kinase-mediated response."
n = "Halls et al. 2005 (Ann N Y Acad Sci; a short conference paper): LGR7 and human gene 2 relaxin; the abstract does not name the cell system (MeSH: Cell Line, Humans). 'The current study identifies the upstream involvement of Gi in the PI3-kinase-mediated response'. "
rx("15956719", q, NS, "not stated in abstract (MeSH: Humans)", n, gio=spec(S, q, NS, "not stated in abstract (MeSH: Humans)", NS, n, genes=GI_NOT_GO), gs_genes=GAS)
q = "Thus, initially both RXFP1 and RXFP2 couple to Galphas and an inhibitory GalphaoB pathway. Differences in cAMP accumulation stem from the ability of RXFP1 to recruit coupling to Galphai3, release G-betagamma subunits and thus activate a delayed PI3K-PKCzeta pathway to further increase cAMP accumulation."
n = "Halls et al. 2006: 'In HEK293T cells stably transfected with RXFP1'. Heterologous only; no receptor density in the abstract. Abstract only (Consensus blocked; ASPET). "
gi3 = {g: (FG, "G alpha i3 and G alpha oB named; this gene not. ") for g in ("GNAI1", "GNAI2", "GNAZ", "GNAT1", "GNAT2", "GNAT3")}
gi3.update({"GNAI3": (S, "G alpha i3 named. "), "GNAO1": (S, "G alpha oB named. ")})
rx("16569707", q, "heterologous", "not stated in abstract (MeSH: Humans)", n, gio=spec(FG, q, "heterologous", "not stated in abstract (MeSH: Humans)", NS, n, genes=gi3), gs_genes=GAS)
w = "PMC article page PMC2924647, read with read_public_page.py 27 Nov 2026 (saved a5754acf225516a4.html); Results"
n = ("Halls & Cooper 2010: HEK293 expressing RXFP1, and 'two cell types that endogenously express RXFP1: HeLa cells (Dschietzig et al, 2004) and primary cultures of rat cardiac fibroblasts (Samuel et al, 2004)'. No receptor density stated. ")
rx("20664520", "In contrast, inhibition of Gαs by NF449 (Hohenegger et al, 1998) significantly inhibited the 10 fM relaxin response (Figure 2C and D). To confirm this finding, Gαs was primed using a low concentration of cholera toxin (200 ng/ml).",
   "heterologous", "human (HEK293)", n + "The G alpha s tests (NF449, cholera toxin) are in the transfected HEK293 cells. ", gs_genes=GAS, held="full text", where=w,
   gio=spec(S, "As RXFP1 can couple to Gαi/o (Halls et al, 2006), we assessed the effect of the Gαi/o inhibitor pertussis toxin (PTX); this revealed the biphasic concentration–response curve initially observed in HEK293 cells (EC50: 7.10±0.94 aM; 0.18±0.09 nM; Table I), and indicates that the classical relaxin response in HeLa cells involves the inhibition of AC through Gαi/o.",
            "both", "human (HeLa, HEK293); rat (primary cardiac fibroblasts)", NS,
            n + "NATIVE evidence for Gi/o by toxin: HeLa, and 'Pre-treatment of fibroblasts with PTX also revealed a biphasic, stimulatory concentration–response curve'. G alpha i3 and G alpha oB are named only by citation of Halls 2006 and 2009. ", ptx=True))
q = "Relaxin activation of RXFP1 initially results in accumulation of cAMP via G(alpha)(s), but this is modulated by inhibition of cAMP through G(alpha)(oB). Over time, RXFP1 recruits coupling to G(alpha)(i3), causing additional cAMP accumulation via a G(alpha)(i3)-Gbetagamma-phosphoinositide 3-kinase (PI3K)-protein kinase C (PKC)zeta pathway."
n = "Halls et al. 2009: chimeric, truncated and point-mutant receptors (so expressed receptors; the abstract does not name the cell); 'RXFP1 coupled to G(alpha)(i3) after only 3 min of receptor stimulation'. Abstract only. "
rx("19029286", q, "heterologous", "not stated in abstract (MeSH: Humans)", n, gio=spec(FG, q, "heterologous", "not stated in abstract (MeSH: Humans)", NS, n, genes=gi3), gs_genes=GAS)
rx("18805799", "We investigated whether relaxin can activate adenylate cyclase in primary human myometrial cells from non-pregnant tissue, and we show that relaxin is able to stimulate the generation of cAMP in a manner, which is dependent upon a tyrosine phosphorylation activity, as in the endometrium.",
   "native", "human", "Effector level (cAMP). Heng et al. 2008: primary human myometrial cells with RXFP1 transcripts. No G protein identified. Abstract only (OUP PDF: 403). ")
rx("10935549", "Although the putative ligands for LGR6 and LGR7 are unknown, studies on single amino acid mutants of LGR7, with a design based on known LH and TSH receptor gain-of-function mutations, indicated that the action of LGR7 is likely mediated by the protein kinase A but not the phospholipase C pathway.",
   "heterologous", "not stated in abstract (MeSH: Humans)", "Effector level (protein kinase A pathway of constitutively active mutants; the ligand was unknown). Hsu et al. 2000. No G protein identified. ")
rx("11809971", "Here, we demonstrate that two orphan heterotrimeric guanine nucleotide binding protein (G protein)-coupled receptors, LGR7 and LGR8, are capable of mediating the action of relaxin through an adenosine 3',5'-monophosphate (cAMP)-dependent pathway distinct from that of the structurally related insulin and insulin-like growth factor family ligand.",
   "heterologous", "not stated in abstract (MeSH: Humans, Transfection)", "Effector level (cAMP). Hsu et al. 2002. No G protein identified. ")
rx("10235632", "The relaxin AC activating effect was inhibited with a selective tyrosine kinase blocker tyrphostin 47 and potentiated with Gpp[NH]p providing evidence for the participation of the receptor-tyrosine kinase and G-protein of the stimulatory type (Gs) in the regulatory action of relaxin.",
   "native", "human (myometrium); rat (skeletal muscle); mollusc", "Kuznetsova et al. 1999, before the receptor was cloned: the receptor is identified by its ligand, and the authors' chain is 'receptor tyrosine kinase ==> Gs protein ==> AC', not a G protein-coupled relaxin receptor. Gs by potentiation with Gpp[NH]p. ", gs_genes=GAS)
rx("15956721", "However, relaxin did not increase cAMP production in MCF-7 cells.",
   "native", "human", AO + "Nguyen & Dessauer 2005 (Ann N Y Acad Sci): endogenous relaxin receptors in MCF-7 gave no cAMP rise unless type V adenylyl cyclase, 'which is activated by PKCζ', was overexpressed; no G protein named. PMC page: human check; connector and Europe PMC: no text. ",
   gs_verdict=NO)
rx("15604116", "PKCzeta-ODNs abolish relaxin-mediated PKCzeta translocation and inhibit relaxin stimulation of cAMP by 40%, as compared with mock and random ODN controls.",
   "native", "human (THP-1, MCF-7, myometrial 1-31); mouse (mesangial)", "Effector level (cAMP), and the paper's subject is the part of it that runs through PI3K and PKC zeta. Nguyen & Dessauer 2005. No G protein identified. ")
rx("12595573", "Adenylyl cyclase activation by relaxin in purified plasma membranes from THP-1 cells was not inhibited by LY294002, consistent with a mechanism involving direct stimulation by a Galphas-coupled relaxin receptor.",
   "native", "human", "Nguyen et al. 2003: THP-1 cells, endogenous receptors ('RT-PCR confirmed the existence of mRNA for both LGR7 and LRG8 in THP-1 cells', so the response is not attributed to LGR7 alone). G alpha s by the authors' 'consistent with'. Abstract only (OUP PDF: 403). ", gs_genes=GAS)

# ---------------------------------------------------------------- TSHR
q = "TSH concentration dependently led to the activation of two forms of Gs (Gs short and Gs long) as well as of Gq and G11, demonstrating that signaling pathways induced by TSH already bifurcate in the course of the receptor-G-protein interaction."
al = "Allgeier et al. 1994: 'we studied the coupling of the TSH receptor to Gs and Gq/11 in human thyroid membranes' - native human tissue, a membrane preparation (MeSH: Precipitin Tests). Abstract only (J Biol Chem; no DOI; jbc.org robots file disallows). "
add("TSHR", "8188646", "abstract", ABS,
    Gs=spec(S, q, "native", "human", "not stated in abstract", al, genes=GAS),
    Gq11=spec(S, q, "native", "human", "not stated in abstract", al + "Hermans 2003's caution quoted in 9.79 applies to membrane preparations. ", genes=Q14_15))

# ---------------------------------------------------------------- write
rows = [r for r in csv.DictReader(open(TABLE)) if r["receptor_gene_symbol"] in RECEPTORS]
out, rowclass = [], {}
for r in rows:
    key = (r["receptor_gene_symbol"], r["g_alpha_gene_symbol"], r["g_alpha_family"], r["transducer_role"])
    for pmid in r["primary_pubmed_id"].split("|"):
        e = E[(r["receptor_gene_symbol"], pmid)]
        s = e["fam"][r["g_alpha_family"]]
        verdict, note = s["verdict"], s["note"]
        gene = r["g_alpha_gene_symbol"]
        if gene in s["genes"]:
            verdict, extra = s["genes"][gene]
            note = extra + note
        elif s["ptx"] and gene == "GNAZ" and verdict == S:
            verdict, note = FG, GZ + note
        out.append([r["receptor_gene_symbol"], gene, r["g_alpha_family"], r["transducer_role"], pmid, verdict, s["quote"], e["where"], e["held"],
                    s["system"], s["species"], s["density"], note.strip()])
        rowclass.setdefault(key, []).append((pmid, verdict, e["held"], note))
with open(OUT, "w", newline="") as f:
    w_ = csv.writer(f)
    w_.writerow(["receptor_gene_symbol", "g_alpha_gene_symbol", "g_alpha_family", "transducer_role", "pubmed_id", "verdict", "quotation", "where_read", "held",
                 "system", "species", "receptor_density", "note"])
    w_.writerows(out)
print(len(rows), "rows;", len(out), "lines")
c = Counter("unread" if v[5].startswith("unread") else v[5] for v in out)
print(dict(c), "effector-only:", sum("EFFECTOR-ONLY" in v[12] for v in out), "abstract-only fails:", sum(v[12].startswith("ABSTRACT-ONLY") or " ABSTRACT-ONLY" in v[12] for v in out if v[5] == NO))
cls = Counter()
detail = {}
for key, vs in rowclass.items():
    verdicts = [("unread" if v.startswith("unread") else v) for _, v, _, _ in vs]
    if S in verdicts:
        k = "supported"
    elif FG in verdicts:
        k = "family only"
    elif "unread" in verdicts:
        k = "no support read, some unread"
    else:
        k = "every citation fails" + ("" if all(h == "full text" for _, _, h, _ in vs) else " (some by abstract only)")
    cls[k] += 1
    detail.setdefault((key[0], key[2], key[3], k), []).append(key[1])
print(dict(cls))
for k in sorted(detail):
    print(k, detail[k])
