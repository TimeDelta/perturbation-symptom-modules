"""Builds batch2.csv for the decision 9.99 pass (batch 2) from the verdicts recorded in batch2_report.progress.md.
One line per coupling-table row and PMID. Reads the table only; writes only the path given as argv[2]."""
import csv, sys
table, out = sys.argv[1], sys.argv[2]
REC = "ADGRG1 ADRB1 CXCR1 FZD6 GPR6 GRM1 LPAR4 MRGPRX2 OPRM1 OXTR PTAFR PTGER4 S1PR3".split()
S, F, N, X = "supports", "supports the family but not the gene", "does not support", "not about this receptor"
AB = "PubMed connector, abstract of the PubMed record"
ABL = " Abstract-level verdict: full text not read (%s)."
JBC = "www.jbc.org closed by its robots file; no PMC or Europe PMC copy"
def U(why): return "unread (%s)" % why
# E[(receptor, pmid)] = dict(where, held, fam={family: (verdict, quotation, system, species, density, note)}, gene={gene: (...)})
E = {}
def add(rec, pmid, where, held, fam, gene=None): E[(rec, pmid)] = dict(where=where, held=held, fam=fam, gene=gene or {})

# ---------------- ADGRG1
q = "As for intracellular signaling, GPR56 couples to the Galpha(12/13) family of G proteins and activates RhoA pathway upon ligand binding."
add("ADGRG1", "21768377", AB, "abstract", {
 "G12/13": (F, q, "not stated in abstract (MeSH: NIH 3T3 Cells; Mice)", "mouse (MeSH)", "not stated", "Luo et al. 2011. Abstract names the family only." + ABL % "pmc.ncbi.nlm.nih.gov answered with a human check; www.pnas.org 403; connector: PMC sent no full text"),
 "Gq/11": (N, "", "", "", "", "Abstract reports G12/13 only and is silent on Gq/11." + ABL % "as for the G12/13 rows")})
q13 = "Taken together, GPR56 likely couples to Galpha12/13 to activate RhoA. Indeed, the expression of the dominant negative mutant of Galpha13 blunted the activation of RhoA by recombinant collagen III [58]."
qq = "GPR56/CD81/Galphaq/11 signaling complex. Tetraspanins CD9/CD81 play a role as scaffolding proteins and stabilize GPR56/CD81/Galphaq/11 complex. This complex is disrupted when CD81 protein is engaged with its antibody resulting in the separation of Galphaq/11 from the complex."
w = "PubMed connector full text, PMC3538897; section 'Collagen III mediated GPR56 signaling' and legend of Fig. 5"
add("ADGRG1", "23001883", w, "full text", {
 "G12/13": (F, q13, "native (endogenous receptor in the NIH 3T3 cell line: 'NIH 3T3 as host cells that express an abundance of endogenous GPR56')", "mouse", "not stated", "Singer et al. 2013, a review; the experiment it describes is that of its ref. 58 = PMID 21768377. 'likely couples'."),
 "Gq/11": (F, qq, "not stated in the review", "not stated", "not stated", "Weak: the only Gq/11 statement in the review is this legend of Fig. 5b, 'adapted from [81]'. It reports a physical complex secondhand, no agonist-driven activation of Gq/11 and no effector; the body says 'the nature of its association and the effects of GPR56 mutations on its co-signaling molecules remain unknown'. GtoPdb's own comment: 'The downstream effectors of Gq/11 are unknown'. Antibody-level 'Galphaq/11', no gene.")},
 gene={"GNA13": (S, q13, "native (endogenous receptor in the NIH 3T3 cell line)", "mouse", "not stated", "Dominant-negative Galpha13; described secondhand from ref. 58 = PMID 21768377. 'likely couples'.")})

# ---------------- ADRB1
q = "we analyzed coupling of the Gly389-beta1AR to the G(s(alpha)) splice variants Gs(alpha)L and Gs(alpha)S using beta1AR-Gs(alpha) fusion proteins expressed in Sf9 cells"
noft = "no PMC or Europe PMC copy; publisher full text not open"
add("ADRB1", "12106601", AB, "abstract", {
 "Gs": (F, q, "heterologous (Sf9 insect cells, receptor-G-alpha fusion protein)", "human receptor", "not stated as sites; 'Fusion ensures defined receptor/G-protein stoichiometry'", "Wenzel-Seifert et al. 2002. Gs-alpha-olf (GNAL) not studied." + ABL % noft),
 "Gi/o": (N, "", "heterologous (Sf9, fusion protein)", "human receptor", "not stated", "The paper is about beta1AR-Gs-alpha fusion proteins; the abstract is silent on Gi/o." + ABL % noft)},
 gene={"GNAS": (S, q, "heterologous (Sf9 insect cells, receptor-G-alpha fusion protein)", "human receptor", "not stated as sites; 'Fusion ensures defined receptor/G-protein stoichiometry'", "Gs-alpha L and S are the splice variants of GNAS (gene mapping stated by this pass, no quotation). The transducer is fused to the receptor." + ABL % noft)})
u = U("PubMed holds no abstract for this 1984 review, 'Abstract not available'; no PMC or Europe PMC copy; journals.physiology.org closed by its robots file")
add("ADRB1", "6143332", "PubMed connector, record without abstract", "abstract", {
 "Gs": (u, "", "", "", "", "Stiles, Caron, Lefkowitz 1984, Physiol Rev 64:661-743. Title and MeSH only (Adenylyl Cyclases; Guanine Nucleotides). Nothing asserted."),
 "Gi/o": (u, "", "not stated", "not stated", "not stated", "As for the Gs rows. No claim made about whether a 1984 review can speak to beta1 Gi/o coupling.")})

# ---------------- CXCR1
q = "HEK293 cells were stably cotransfected with the Gi-coupled receptor for interleukin-8, CXCR1, and with a chimeric Galpha, Galphaqz5, which resembles Galphai in susceptibility to activation by Gi-coupled receptors but cannot regulate the Galphai effector, adenylyl cyclase."
add("CXCR1", "9915816", AB, "abstract", {
 "Gi/o": (F, q, "heterologous (HEK293, stable)", "not stated in abstract", "not stated", "Neptune, Iiri, Bourne 1999. Pertussis toxin 'prevents activation of endogenous Galphai'; no Gi/o gene resolved in the abstract (MeSH carries Gi2)." + ABL % JBC),
 "Gq/11": (N, q, "heterologous (HEK293, stable, chimeric G-alpha co-transfected)", "not stated in abstract", "not stated", "Trap: Galphaqz5 is a Gq chimera built to be activated like Gi ('resembles Galphai in susceptibility to activation by Gi-coupled receptors'); CXCR1 activating it is not CXCR1 coupling to Gq/11. The abstract contrasts Gi-coupled receptors with 'receptors coupled to two other G proteins, Gs and Gq'." + ABL % JBC)})
qi = "All of the functional responses at both receptors were inhibited by pertussis toxin (PTX), suggesting coupling to a Gi/Go protein."
qq = "However, the calcium mobilization induced by IL-8 at CXCR1 was not fully inhibited by PTX, suggesting an interaction with a G-protein of the Gq family."
why = "connector: PMC sent no full text for PMC1565838; europepmc.org render closed by robots; pmc.ncbi.nlm.nih.gov answered with a human check"
add("CXCR1", "10188995", AB, "abstract", {
 "Gi/o": (F, qi, "heterologous (recombinant CHO cells, HA-tagged receptor)", "not stated in abstract", "not stated in abstract", "Hall et al. 1999. Family by pertussis toxin." + ABL % why),
 "Gq/11": (F, qq, "heterologous (recombinant CHO cells, HA-tagged receptor)", "not stated in abstract", "not stated in abstract", "Inference from incomplete pertussis-toxin block of a calcium signal; no Gq/11 protein measured. This is the only one of the three citations that supports the Gq/11 rows, and GtoPdb's Gq/11 record cites it with PMID 8692878 (not in the table)." + ABL % why)})
q = "The stimulation of CXCR1 and CXCR2 by IL-8 concentrations that result in migratory activation induced focal adhesion kinase (FAK) phosphorylation in a G(alpha)i-dependent manner."
add("CXCR1", "12627953", AB, "abstract", {
 "Gi/o": (F, q, "heterologous ('CXCR1-RBL cells'; MeSH Transfection, Rats)", "not stated in abstract", "not stated", "Feniger-Barish et al. 2003." + ABL % noft),
 "Gq/11": (N, "", "", "", "", "Abstract reports a G-alpha-i-dependent response and is silent on Gq/11." + ABL % noft)})

# ---------------- FZD6
q = "Here, we report that the Wnt signal is transduced in muscle progenitor cells by at least two Frizzled (Fz) receptors (Fz1 and/or Fz6), through the canonical beta-catenin pathway, in the epaxial domain of newly formed somites."
why = "journals.biologists.com and the DOI answered HTTP 403; no PMC or Europe PMC copy"
n = "Borello et al. 2006, Development 133:3723-32. The abstract concerns canonical Wnt/beta-catenin signalling and Myf5 in mouse somites and names no G protein of any family." + ABL % why + " GtoPdb's comment for target 234 rests on other references (ids 25108, 24857, 14341) and its secondary Gi/o record on PMID 21128903, none in the table."
add("FZD6", "16936075", AB, "abstract", {"Gi/o": (N, q, "native tissue (mouse embryo somites), per abstract", "mouse", "not stated", n), "Gq/11": (N, q, "native tissue (mouse embryo somites), per abstract", "mouse", "not stated", n)})

# ---------------- GPR6
q = "SPC- and S1P-induced GIRK currents were abolished in oocytes pretreated with pertussis toxin, confirming the notion that signal transduction is mediated by Gi or Go"
n = "Ignatov et al. 2003 is a GPR12 paper. GPR6 occurs only as a relative ('GPR12 shares only 24% sequence identity with OGR1 and GPR4, 34% with S1P5, but 57% and 58% with the orphan receptors GPR3 and GPR6, respectively'); no GPR6 experiment. The quoted sentence is about GPR12 in Xenopus oocytes."
w = "pmc.ncbi.nlm.nih.gov/articles/PMC6741930/ read with experiments/read_public_page.py, saved batch2_pages/7463129cc987dcf3.html; Results"
add("GPR6", "12574419", w, "full text", {"Gi/o": (X, q, "heterologous (GPR12 in Xenopus oocytes and CHO)", "not GPR6", "not stated", n), "Gs": (X, "", "", "", "", n)})
q = "Confirmation of Gs-mediated constitutive activity in HEK293 cells and striatal neurons led us to conclude that GPR6 can signal from intracellular compartments."
why = "febs.onlinelibrary.wiley.com answered HTTP 403; no PMC or Europe PMC copy"
add("GPR6", "19059244", AB, "abstract", {
 "Gs": (F, q, "both per abstract (HEK293 expressing tagged rat GPR6; striatal neurons, 'where endogenous GPR6 is expressed', carrying the tagged receptor)", "rat receptor", "not stated", "Padmanabhan et al. 2009. 'GPR6, a constitutively active Gs-coupled receptor'. No Gs gene (GNAS or GNAL) resolved in the abstract." + ABL % why),
 "Gi/o": (N, "", "", "", "", "Abstract describes GPR6 as Gs-coupled and is silent on Gi/o." + ABL % why)})

# ---------------- GRM1 (four reviews, abstracts only)
for pmid, who, why in [
 ("9974152", "Anwyl 1999, Brain Res Rev 29:83-120", "no PMC or Europe PMC copy; publisher full text not open"),
 ("9131252", "Conn and Pin 1997, Annu Rev Pharmacol Toxicol 37:205-37", "no PMC or Europe PMC copy; publisher full text not open"),
 ("19112153", "Ferraguti, Crepaldi, Nicoletti 2008, Pharmacol Rev 60:536-81", "pharmrev.aspetjournals.org closed by its robots file; www.sciencedirect.com 403; no PMC or Europe PMC copy"),
 ("7623957", "Pin and Duvoisin 1995, Neuropharmacology 34:1-26", "no PMC or Europe PMC copy; publisher full text not open")]:
    u = U("review; its abstract does not describe transduction by G-protein family; full text closed: " + why)
    extra = " Its abstract says 'Together with subtype 5, mGlu1 receptors constitute a subgroup of receptors that couple to phospholipase C and mobilize Ca(2+) from intracellular stores', which names the effector and not the transducer." if pmid == "19112153" else ""
    add("GRM1", pmid, AB, "abstract", {
     "Gq/11": (u, "", "", "", "", who + "." + extra),
     "Gi/o": (u, "", "not stated", "not stated", "not stated", who + ". GtoPdb's secondary record for target 289 cites these same four reviews and comments: 'Activation of the mGlu1 triggers the PTX-sensitive Gi/o signaling pathway in transfected cell lines, but its physiological role is unclear'."),
     "Gs": (u, "", "not stated", "not stated", "not stated", who + ". GtoPdb's secondary record for target 289 comments: 'Stimulation of adenylyl cyclase via mGlu1 has been reported in transfected cell lines <Reference id=20427/> and suggested in neuronal cells <Reference id=20429/>'.")})

# ---------------- LPAR4
w = "Consensus connector full text of doi:10.1074/jbc.M302648200 (body through Discussion and figure legends)"
dens = "Bmax 37.2 pmol/mg of protein in transiently transfected RH7777 membranes (binding only); CHO clones used for signalling: 'clones highly expressing p2y9/GPR23', flow cytometry, no Bmax"
sysl = "heterologous (CHO stable clones for Ca2+ and cAMP; RH7777, B103, PC-12 transient)"
add("LPAR4", "12724320", w, "full text", {
 "Gs": (F, "It is, therefore, possible that p2y9/GPR23 is coupled with Gs, and that the effect of LPA on p2y9/GPR23 is unmasked by blocking the pertussis toxin-sensitive signals from endogenous LPA receptors in CHO cells.", sysl, "human receptor", dens, "Noguchi, Ishii, Shimizu 2003. Rests on cAMP accumulation ('18:1-LPA induced an increase in cAMP levels in p2y9/GPR23-expressing CHO cells'); 'possible'; no G protein measured, no gene."),
 "Gi/o": (N, "Conversely, at lower concentrations of LPA, p2y9/GPR23 might inhibit the production of cAMP via Gi, like Edg-2/LPA1, Edg-4/LPA2, and Edg-7/LPA3 (2,3).", sysl, "human receptor", dens, "A conjecture in the Discussion with no observation behind it. The pertussis-toxin-sensitive cAMP decrease in the paper is in MOCK-transfected CHO cells ('suggesting the existence of endogenous LPA receptors coupling with pertussis toxin-sensitive G protein (Gi/o)'); in the receptor-expressing cells the toxin 'further increased the cAMP levels'."),
 "Gq/11": (N, "Several experiments have demonstrated that they can mediate adenylyl cyclase inhibition, mitogen-activated protein kinase activation, phospholipase C activation, and Ca2+ mobilization through pertussis toxin-sensitive (Gi/o) and -insensitive G proteins (G12/13 and Gq/11/14) (2, 3).", sysl, "human receptor", dens, "Trap: the quoted sentence, the paper's only mention of Gq/11, is about Edg-2/LPA1, Edg-4/LPA2 and Edg-7/LPA3 ('they'), not p2y9/GPR23. For p2y9/GPR23 the paper shows a Ca2+ rise ('enhanced ~2-fold by the stable expression of p2y9/GPR23' over mock CHO cells that respond themselves) and identifies no transducer for it."),
 "G12/13": (N, "Several experiments have demonstrated that they can mediate adenylyl cyclase inhibition, mitogen-activated protein kinase activation, phospholipase C activation, and Ca2+ mobilization through pertussis toxin-sensitive (Gi/o) and -insensitive G proteins (G12/13 and Gq/11/14) (2, 3).", sysl, "human receptor", dens, "Trap: the only mention of G12/13 is this sentence about the Edg receptors. Nothing on Rho or G12/13 for p2y9/GPR23.")})

# ---------------- MRGPRX2
q = "These findings suggest that MrgX2 couples with not only G(alpha q) but also G(alpha i), consistent with previous reports on the pharmacological profile of PAMP signaling."
why = "no PMC or Europe PMC copy; publisher full text not open"
sy = "heterologous per MeSH (Cell Line; Cricetulus); abstract does not name the cells"
add("MRGPRX2", "15823563", AB, "abstract", {
 "Gq/11": (F, q, sy, "human receptor", "not stated", "Kamohara et al. 2005. From Ca2+ mobilization and [35S]GTPgammaS binding; no Gq/11 gene resolved." + ABL % why),
 "Gi/o": (F, q, sy, "human receptor", "not stated", "From 'inhibition of the forskolin-elevated cAMP accumulation' and [35S]GTPgammaS binding; no Gi/o gene resolved." + ABL % why)})
q = "In MrgX2-expressing cells, cortistatin-stimulated increases in intracellular Ca2+ but had no effect on basal or forskolin-stimulated cAMP levels, suggesting that this receptor is Gq-coupled."
add("MRGPRX2", "12915402", AB, "abstract", {
 "Gq/11": (F, q, "heterologous ('MrgX2-expressing cells'; MeSH Transfection)", "human receptor (MeSH Humans)", "not stated", "Robas, Mead, Fidock 2003. Inferred from Ca2+; no gene." + ABL % JBC),
 "Gi/o": (N, q, "heterologous ('MrgX2-expressing cells'; MeSH Transfection)", "human receptor (MeSH Humans)", "not stated", "Reports a negative for the Gi/o read-out: 'no effect on basal or forskolin-stimulated cAMP levels'. Disagrees with PMID 15823563 on Gi/o." + ABL % JBC)})
q = "Here, we report that the basic molecules activate G proteins through the Mas-related gene (Mrg) receptors on mast cells, leading to mast cell degranulation."
n = "Tatemoto et al. 2006. The abstract says G proteins are activated through Mrg receptors on mast cells and names no G-protein family." + ABL % why
add("MRGPRX2", "16979137", AB, "abstract", {"Gq/11": (N, q, "native per abstract (mast cells; MeSH Humans, Rats)", "human and rat (MeSH)", "not stated", n), "Gi/o": (N, q, "native per abstract (mast cells; MeSH Humans, Rats)", "human and rat (MeSH)", "not stated", n)})

# ---------------- OPRM1  (Gi/o primary, Gq/11 secondary)
def opr(pmid, where, held, gi, gq, gene=None): add("OPRM1", pmid, where, held, {"Gi/o": gi, "Gq/11": gq}, gene)
silentq = "Silent on Gq/11."
opr("9030567", AB, "abstract",
 (F, "acute activation of the mu-opioid receptor inhibited the activity of adenylyl cyclases I, V, VI, and VIII, while types II, IV, and VII were stimulated and type III was not affected", "heterologous (transfected COS-7)", "not stated in abstract", "not stated", "Avidor-Reiss et al. 1997. The abstract frames the receptor among 'inhibitory Gi/o-coupled receptors'; no toxin or G-alpha experiment in the abstract." + ABL % JBC),
 (N, "", "heterologous (transfected COS-7)", "not stated in abstract", "not stated", silentq + ABL % JBC))
why = "pmc.ncbi.nlm.nih.gov answered with a human check; connector: PMC sent no full text"
opr("8643659", AB, "abstract",
 (F, "The opioid-induced effects on alpha1A and alpha1B currents were blocked by pertussis toxin and the GTP analogue guanosine 5'-[beta-thio]diphosphate.", "heterologous (Xenopus oocytes, coexpressed receptor and channels)", "not stated in abstract (MeSH Rats)", "not stated", "Bourinet et al. 1996. Family by pertussis toxin." + ABL % why),
 (N, "", "heterologous (Xenopus oocytes)", "not stated in abstract", "not stated", silentq + ABL % why))
q = "Two separate antibodies raised against distinct regions of the Go alpha sequence attenuated the effect of DAMGO by 50-60%, whereas antibodies to Gi alpha 1,2 or Gi alpha 3 reduced the mu-opioid signal insignificantly or to a lesser extent."
opr("8097884", AB, "abstract",
 (F, q, "native (membranes of SH-SY5Y human neuroblastoma cells; rat brain striatum membranes)", "human and rat", "not stated in abstract", "Carter and Medzihradsky 1993. For Gi-alpha-1, 2 and 3 the abstract reports an insignificant or lesser effect: 'preferential, although not exclusive, interaction'." + ABL % why),
 (N, "", "native (SH-SY5Y; rat striatum)", "human and rat", "not stated", silentq + ABL % why),
 gene={"GNAO1": (S, q, "native (membranes of SH-SY5Y human neuroblastoma cells; rat brain striatum membranes)", "human and rat", "not stated in abstract", "Also: 'Addition of Go, purified from bovine brain, to membranes from pertussis toxin-treated SH-SY5Y cells restored the inhibition of adenylyl cyclase by DAMGO to 70%'." + ABL % why)})
q = "When pertussis toxin-sensitive G protein alpha subunits were tested under similar conditions, all three forms of alpha i and both forms of alpha o were able to enhance the opioid response to various extents."
qz = "The opioid-induced response became pertussis toxin-insensitive and was enhanced significantly upon co-expression with the alpha subunit of Gz, whereas those of Gq, G12, or G13 inhibited the opioid response."
why = "no PMC or Europe PMC copy; publisher full text not open; PubMed's abstract is truncated at 250 words"
hs = "heterologous (HEK293, transient, G-alpha subunits co-transfected)"
gco = "Chan, Chiu, Wong 1995. Coupling seen with the transducer co-transfected, the qualification row 9.99 records for HRH2's GNA14 and GNA15." + ABL % why
opr("7595566", AB, "abstract",
 (F, "The opioid-induced stimulation of type II adenylyl cyclase was mediated via pertussis toxin-sensitive Gi proteins, because it was abolished completely by the toxin.", hs, "not stated in abstract", "not stated", "Transducins not mentioned in the abstract." + ABL % why),
 (N, qz, hs, "not stated in abstract", "not stated", "Reads against the row: co-expressed Gq 'inhibited the opioid response'; no Gq/11 coupling reported." + ABL % why),
 gene={"GNAI1": (S, q, hs, "not stated in abstract", "not stated", gco), "GNAI2": (S, q, hs, "not stated in abstract", "not stated", gco), "GNAI3": (S, q, hs, "not stated in abstract", "not stated", gco),
       "GNAO1": (S, q, hs, "not stated in abstract", "not stated", gco), "GNAZ": (S, qz, hs, "not stated in abstract", "not stated", gco)})
w = "pmc.ncbi.nlm.nih.gov/articles/PMC1565931/ read with experiments/read_public_page.py, saved batch2_pages/651ac953d341517a.html"
q = "This study indicates that mu-opioid receptors, but not delta- or kappa-opioid receptors, modulate somatic calcium channel currents in mouse PAG neurons."
n = "Connor et al. 1999. Shows the effect is through the mu receptor (absent in MOR-1-deficient mice) and identifies no transducer: no pertussis toxin and no G-alpha measurement in the full text; its G-protein sentences cite other groups' work."
opr("10323586", w, "full text", (N, q, "native (acutely dissociated periaqueductal grey neurons)", "mouse", "not stated", n), (N, q, "native (mouse PAG neurons)", "mouse", "not stated", n))
opr("8752140", AB, "abstract",
 (F, "Both MAPK activation and increase in arachidonate release mediated by the opioid receptors were abolished by pretreatment with pertussis toxin, suggesting that these responses are mediated by Gi or Go types of GTP-binding regulatory proteins.", "heterologous (CHO, stable)", "not stated in abstract", "not stated", "Fukuda et al. 1996." + ABL % noft),
 (N, "", "heterologous (CHO, stable)", "not stated in abstract", "not stated", "Trap: the abstract involves protein kinase C, but assigns the responses to Gi or Go by pertussis toxin. Silent on Gq/11." + ABL % noft))
n = "Herlitze et al. 1996 (Nature 380:258-62) is about G-beta-gamma modulation of Ca2+ channels, with noradrenaline in sympathetic ganglion neurons; neither the abstract nor the MeSH terms mention an opioid receptor." + ABL % noft
opr("8637576", AB, "abstract", (X, "Here we report that G beta gamma subunits can modulate Ca2+ channels.", "", "", "", n), (X, "Here we report that G beta gamma subunits can modulate Ca2+ channels.", "", "", "", n))
n = "Koch et al. 2003. About PLD2 and ARF in mu-receptor endocytosis (HEK293, rat MOR1); the abstract names no G-alpha family." + ABL % JBC
q = "The DAMGO-mediated PLD2 activation was inhibited by brefeldin A, an inhibitor of ADP-ribosylation factor (ARF) but not by the protein kinase C (PKC) inhibitor calphostin C indicating that opioid receptor-mediated activation of PLD2 is ARF- but not PKC-dependent."
opr("12519790", AB, "abstract", (N, q, "heterologous (HEK293)", "rat receptor", "not stated", n), (N, q, "heterologous (HEK293)", "rat receptor", "not stated", n))
w = "pmc.ncbi.nlm.nih.gov/articles/PMC140949/ read with experiments/read_public_page.py, saved batch2_pages/0867c505030143dc.html"
q = "Most striking in these mice is the complete disruption of slow inhibitory postsynaptic potentials induced by receptors coupled to Gi/o (18)."
n = "Mitrovic et al. 2003. GIRK2-null mice and morphine antinociception. Gi/o appears only as framing (the quoted Introduction sentence, about GIRK2-null mice in general and citing its ref. 18, and the abstract's 'inhibitory G protein-coupled receptor agonists'); no transducer experiment on the mu receptor."
opr("12496346", w, "full text", (N, q, "native (mouse, behavioural)", "mouse", "not stated", n), (N, "", "native (mouse, behavioural)", "mouse", "not stated", n))
opr("7643119", AB, "abstract",
 (F, "These results indicate that the mu-opioid receptor expressed from cDNA functionally couples with omega-contoxin-sensitive N-type Ca2+ channels through the action of pertussis toxin-sensitive G proteins in NG108-15 cells.", "heterologous (NG108-15 cells transformed to express the receptor)", "rat receptor", "not stated", "Morikawa et al. 1995. Quoted as PubMed prints it ('contoxin')." + ABL % noft),
 (N, "", "heterologous (NG108-15)", "rat receptor", "not stated", silentq + ABL % noft))
q = "The delta, mu, and kappa receptor agonists stimulated the binding of guanosine-5'-O-(3-thio)triphosphate to the alpha subunits of Gi2 and G(o) but not to the alpha subunits of other G proteins. We conclude that opioid mu, delta, and kappa receptors are selectively coupled to Gi2 and G(o) in intestinal smooth muscle."
why = "molpharm.aspetjournals.org closed by its robots file; no PMC or Europe PMC copy"
sm = "native (dispersed intestinal smooth muscle cells and membranes)"
opr("8863832", AB, "abstract",
 (F, q, sm, "not stated in abstract (MeSH: Guinea Pigs)", "not stated", "Murthy and Makhlouf 1996. 'selectively coupled to Gi2 and G(o)'; which other alpha subunits were tested is not in the abstract." + ABL % why),
 (N, q, sm, "not stated in abstract (MeSH: Guinea Pigs)", "not stated", "Reads against the row, in native tissue: binding 'not to the alpha subunits of other G proteins'. Trap: the abstract contains 'phospholipase C-beta 3', which it assigns to 'the beta gamma subunits of both G proteins' (Gi2 and Go), not to Gq/11." + ABL % why),
 gene={"GNAI2": (S, q, sm, "not stated in abstract (MeSH: Guinea Pigs)", "not stated", "Also 'partially blocked by G alpha i2 and G alpha o antibodies'." + ABL % why), "GNAO1": (S, q, sm, "not stated in abstract (MeSH: Guinea Pigs)", "not stated", "Also 'partially blocked by G alpha i2 and G alpha o antibodies'." + ABL % why)})
why = "pmc.ncbi.nlm.nih.gov answered with a human check; connector: PMC sent no full text"
q = "Experiments with intracellular application of guanosine 5'-[gamma-thio]triphosphate indicated that a guanine nucleotide-binding regulatory protein was involved in the coupling between opioid receptor and potassium channel"
n = "North et al. 1987. The abstract shows a G protein is involved and does not name its family." + ABL % why
opr("2440052", AB, "abstract", (N, q, "native (rat locus coeruleus neurons)", "rat", "not stated", n), (N, q, "native (rat locus coeruleus neurons)", "rat", "not stated", n))
opr("8863841", AB, "abstract",
 (F, "In summary, cloned mu- and delta-opioid receptors expressed in GH3 cells voltage-dependently couple through Gi/G(o) proteins to L-type Ca2+ channels.", "heterologous (GH3 cells, stable)", "rat receptor", "not stated", "Piros et al. 1996. The pertussis-toxin experiment in the abstract is on the delta agonist DPDPE; the conclusion covers both receptors." + ABL % why.replace("pmc.ncbi.nlm.nih.gov answered with a human check; connector: PMC sent no full text", "molpharm.aspetjournals.org closed by its robots file; no PMC or Europe PMC copy")),
 (N, "", "heterologous (GH3)", "rat receptor", "not stated", silentq + ABL % "molpharm.aspetjournals.org closed by its robots file"))
opr("7746271", AB, "abstract",
 (F, "Ba2+ current inhibitions by DAMGO and SRIF were attenuated by pertussis toxin pretreatment.", "heterologous (GH3 cells, stable)", "rat receptor", "not stated", "Piros et al. 1995. Family by pertussis toxin." + ABL % "molpharm.aspetjournals.org closed by its robots file; no PMC or Europe PMC copy"),
 (N, "", "heterologous (GH3)", "rat receptor", "not stated", silentq + ABL % "molpharm.aspetjournals.org closed by its robots file"))
q = "Perfusion of GTP-gamma-S into the cells produced a rapid rundown of the Ca2+ current and occluded further effects of the opioid agonists, suggesting the involvement of a G-protein in the coupling mechanism."
n = "Rhim and Miller 1994. The abstract shows a G protein is involved and does not name its family. The PMC page for PMC6576891 was read (batch2_pages/51927be3c83f9c72.html) and holds the abstract only." + ABL % "www.jneurosci.org answered HTTP 403; PMC serves a scan"
opr("7996199", AB, "abstract", (N, q, "native (neurons acutely isolated from rat nucleus tractus solitarius)", "rat", "not stated", n), (N, q, "native (rat NTS neurons)", "rat", "not stated", n))
q = "These findings suggest that the mu- and kappa-receptors mediate phospholipase C activation through Gi1 alpha, and that these receptor mechanisms including downstream signalings might be inhibited by phosphorylation in vivo in the Xenopus oocyte."
ho = "heterologous (Xenopus oocytes, Gi1-alpha RNA co-injected)"
opr("7494457", AB, "abstract",
 (F, q, ho, "not stated in abstract", "not stated", "Ueda et al. 1995." + ABL % noft),
 (N, q, ho, "not stated in abstract", "not stated", "Trap: phospholipase C activation here is 'through Gi1 alpha', seen only with Gi1-alpha RNA co-injected; it is not Gq/11 coupling." + ABL % noft),
 gene={"GNAI1": (S, q, ho, "not stated in abstract", "not stated", "Seen 'only when the oocyte was coinjected with Gi1 alpha RNA and pretreated with K-252a': transducer supplied." + ABL % noft)})
q = "Both the inhibitory and stimulatory effects of morphine were blocked by naloxone or pretreatment of the transfected HEK 293 cells with pertussis toxin."
opr("8700117", AB, "abstract",
 (F, q, "heterologous (HEK 293, transfected)", "not stated in abstract (MeSH Mice, Humans)", "not stated", "Yoshimura, Ikeda, Tabakoff 1996. Trap for the GNAT rows: 'the alpha subunit of transducin, which is considered to be the putative scavenger of the beta gamma subunits' is used as a scavenger, not as a transducer of the receptor." + ABL % "molpharm.aspetjournals.org closed by its robots file; no PMC or Europe PMC copy"),
 (N, "", "heterologous (HEK 293)", "not stated in abstract", "not stated", silentq + ABL % "molpharm.aspetjournals.org closed by its robots file"))

# ---------------- OXTR (Gq/11 primary, Gi/o secondary)
q = "In the present work we have demonstrated that OTRs are coupled to both Gi and Gq/11, using immunoprecipitation of solubilized OTR complexes and ADP ribosylation."
why = "journals.physiology.org closed by its robots file; no PMC or Europe PMC copy"
add("OXTR", "9575824", AB, "abstract", {
 "Gq/11": (F, q, "heterologous (CHO cells stably transfected with the rat oxytocin receptor)", "rat receptor", "not stated in abstract", "Strakova et al. 1998. 'Gq/11' at antibody level; no gene resolved in the abstract." + ABL % why),
 "Gi/o": (F, q, "heterologous (CHO cells stably transfected with the rat oxytocin receptor)", "rat receptor", "not stated in abstract", "Also 'partially inhibited by pertussis toxin (PTX), consistent with OTR-Gi coupling'. The only citation in the table that supports the Gi/o rows; rat receptor, heterologous, density not given in the abstract. GtoPdb's secondary Gi/o record cites it with PMID 9176188 (not in the table)." + ABL % why)})
q = "The two cell types are alike with respect to oxytocin-stimulated intracellular Ca2+ transients, mediation via Gq, and the specific MAPK that catalyses the phosphorylation of cPLA2."
why = "physoc.onlinelibrary.wiley.com answered HTTP 403; no PMC or Europe PMC copy"
add("OXTR", "10795906", AB, "abstract", {
 "Gq/11": (F, q, "both (rabbit amnion cells; CHO cells stably transfected with the rat oxytocin receptor)", "rabbit (native); rat receptor (CHO)", "not stated", "Soloff et al. 2000, a review of the authors' own work whose abstract does state the coupling." + ABL % why),
 "Gi/o": (U("review; abstract silent on Gi/o; full text closed: " + why), "", "not stated", "not stated", "not stated", "Soloff et al. 2000.")})

# ---------------- PTAFR (all primary)
q = "To define the role(s) of G(i) and G(q) in PAF-induced leukocyte responses, two G-protein-linked receptors were generated by fusing G alpha(i3) (PAFR-G alpha(i3)) or G alpha(q) (PAFR-G alpha(q)) at the C terminus of PAFR."
q2 = "Altogether, the data indicate that G(i) exclusively mediates chemotactic and cross-regulatory signals of the PAFR, but both G(i) and G(q) activate PI hydrolysis and exocytosis by this receptor."
why = "journals.aai.org answered HTTP 403; no PMC or Europe PMC copy"
sy = "heterologous (RBL-2H3 rat cell line, stable; receptor-G-alpha fusion proteins)"
gn = "Brown et al. 2006. Coupling shown with the transducer fused to the receptor; the abstract adds as background 'PAFR couples to both pertussis toxin-sensitive and pertussis toxin-insensitive G proteins'." + ABL % why
add("PTAFR", "16920964", AB, "abstract", {"Gi/o": (F, q2, sy, "not stated in abstract", "not stated", gn), "Gq/11": (F, q2, sy, "not stated in abstract", "not stated", gn)},
 gene={"GNAI3": (S, q, sy, "not stated in abstract", "not stated", gn), "GNAQ": (S, q, sy, "not stated in abstract", "not stated", gn)})
q = "We show that PAF activated pertussis toxin-insensitive G alpha(q) protein upon binding to its seven transmembrane receptor."
sy = "native (human umbilical vein endothelial cells)"
add("PTAFR", "14617636", AB, "abstract", {
 "Gq/11": (F, q, sy, "human", "not stated", "Deo, Bazan, Hunt 2004." + ABL % JBC),
 "Gi/o": (N, q, sy, "human", "not stated", "Abstract reports a pertussis toxin-insensitive G-alpha-q and is silent on Gi/o." + ABL % JBC)},
 gene={"GNAQ": (S, q, sy, "human", "not stated", "Also 'PAF activated PLC beta 3 through its G alpha(q) protein-coupled receptor'. MeSH: Precipitin Tests." + ABL % JBC)})
for pmid, q, who, why in [
 ("11309383", "Finally, PAFR mutants that could not couple to G-proteins were found to effectively mediate Tyk2 activation and signaling.", "Lukashova et al. 2001", JBC),
 ("14500680", "The use of a G protein-uncoupled PAFR (D289A) mutant indicated that Jak2 activation was G protein independent.", "Lukashova et al. 2003", "no PMC or Europe PMC copy; journals.aai.org not open to this reader")]:
    n = who + ". The paper reports a G-protein-INDEPENDENT pathway (Tyk2/Jak2) and names no G-alpha family; it is the source of GtoPdb's 'G protein independent mechanism' and 'Janus kinase/STAT', which the table has no row for." + ABL % why
    add("PTAFR", pmid, AB, "abstract", {"Gi/o": (N, q, "both per abstract (monocytic cell lines; transfected COS-7)", "human", "not stated", n), "Gq/11": (N, q, "both per abstract (monocytic cell lines; transfected COS-7)", "human", "not stated", n)})
w = "Europe PMC fullTextXML for PMC3343035 read with experiments/read_public_page.py, saved batch2_pages/c233373fc0686554.txt; Results"
q = "We found that pre-treatment with a PAFR antagonist and PTX inhibited the Akt phosphorylation (90% and 86% inhibition respectively) induced by oxLDL"
add("PTAFR", "22570732", w, "full text", {
 "Gi/o": (F, q, "native (adherent human monocytes/macrophages)", "human", "not stated", "Rios et al. 2012. Family by pertussis toxin; the stimulus is oxidized LDL acting through PAFR and CD36, and for PAF itself: 'When the agonist PAF was added to the macrophages, it increased the expression of CD36 and this effect was also abrogated by PTX treatment'. No Gi/o gene resolved."),
 "Gq/11": (N, "", "native (human monocytes/macrophages)", "human", "not stated", "No Gq/11 statement in the full text.")})

# ---------------- PTGER4 (Gs primary, Gi/o secondary)
q = "EP1R are coupled to Gq, EP2 and EP4R to Gs and EP3R to Gi."
q2 = "In HepG2 cells stably transfected with the chimeric rEP3hEP4R cDNA PGE2 did not increase cAMP formation characteristic of Gs coupling but attenuated the forskolin-stimulated cAMP synthesis characteristic of Gi coupling."
why = "no PMC or Europe PMC copy; publisher full text not open"
add("PTGER4", "9013884", AB, "abstract", {
 "Gs": (F, q, "not applicable: asserted as background, no EP4 receptor is assayed", "human EP4 C-terminal domain only (chimera with rat EP3beta)", "not stated", "Neuschaefer-Rube et al. 1997. Assertion only: the paper measures no coupling of the EP4 receptor. Its experiment is a rat EP3beta receptor carrying the human EP4 C-terminal domain, which 'did not increase cAMP formation characteristic of Gs coupling'. Whether a background assertion meets row 9.99's standard is not decided here." + ABL % why),
 "Gi/o": (N, q2, "heterologous (HEK293 transient for binding; HepG2 stable for cAMP), chimeric receptor", "rat EP3beta receptor body with the human EP4 C-terminal domain", "not stated", "Trap: the Gi coupling reported is that of the rat EP3beta portion of the hybrid ('the hybrid receptor behaved both in binding and in functional coupling characteristics as the native rat EP(3beta)R'), not of EP4. The title's 'confers agonist-dependent coupling control to Gi' would be misattributed by a keyword sweep. GtoPdb's Gi/o record for target 343 cites other papers (12566441, 15855407, 22002714, 22012553), none in the table." + ABL % why)})

# ---------------- S1PR3 (all primary)
q = "Galphaqi or Galphaq co-injection also potentiated the EDG-5 and EDG-3 mediated responses to SPP. These data suggest that SPP receptors couple differentially to the Gq and Gi pathway."
sy = "heterologous (Xenopus oocytes, receptor mRNA injected; G-alpha co-injected)"
add("S1PR3", "10383399", AB, "abstract", {
 "Gq/11": (F, q, sy, "not stated in abstract", "not stated", "Ancellin and Hla 1999. 'Microinjection of the EDG-3 and EDG-5 but not EDG-1 mRNA conferred SPP-responsive intracellular calcium transients'." + ABL % JBC),
 "Gi/o": (F, q, sy, "not stated in abstract", "not stated", "Weak for EDG-3: the Gi inference rests on potentiation by a chimeric Galphaqi; the abstract's clear Gi case is EDG-1." + ABL % JBC),
 "G12/13": (N, "", sy, "not stated in abstract", "not stated", "Abstract silent on G12/13." + ABL % JBC)},
 gene={"GNAQ": (S, q, sy, "not stated in abstract", "not stated", "Potentiation with G-alpha-q co-injected: transducer supplied." + ABL % JBC)})
w = "Consensus connector full text of doi:10.1074/jbc.274.39.27351 (Introduction through Discussion and figure legends); Results and Fig. 7"
sy = "heterologous, reconstituted (Sf9 insect cells co-infected with baculoviruses for the receptor and mammalian G-alpha, beta1, gamma2)"
dn = "not measured: 'Expression of Edg-3 and Edg-5 was not quantified, as the receptors were not epitope-tagged'"
qa = "It is quite clear that although Edg-1 couples strictly to Gi, Edg-3 and Edg-5 couple to Gi, Gq, and G13."
n0 = "Windh et al. 1999. Direct [35S]GTPgammaS binding to immunoprecipitated G-alpha, with the transducer supplied by co-expression. For Edg-3 only Gi2, Gq and G13 were tested (Fig. 7). Trap: 'other members of the Gi family (Gi1, Gi3, Go, and Gz; not shown)' and the 650 fmol/10^5 cells density are about Edg-1."
add("S1PR3", "10488065", w, "full text", {"Gi/o": (F, qa, sy, "human receptor", dn, n0), "Gq/11": (F, qa, sy, "human receptor", dn, n0), "G12/13": (F, qa, sy, "human receptor", dn, n0 + " G12 is not reported for Edg-3.")},
 gene={"GNAI2": (S, "Edg-3, but not Edg-5, was found to promote an agonistindependent activation of Gi2, and both Edg-3 and Edg-5 activated Gi2 in response to S1P", sy, "human receptor", dn, n0 + " Quoted as the connector's text prints it ('agonistindependent')."),
       "GNAQ": (S, "Gq was additionally activated by Edg-3 and Edg-5 but only in the presence of S1P", sy, "human receptor", dn, n0),
       "GNA13": (S, "Furthermore, both Edg-3 and Edg-5 activated G13 with S1P", sy, "human receptor", dn, n0)})

rows = [r for r in csv.DictReader(open(table)) if r["receptor_gene_symbol"] in REC]
cols = "receptor_gene_symbol g_alpha_gene_symbol g_alpha_family transducer_role pubmed_id verdict quotation where_read held system species receptor_density note".split()
n = 0
with open(out, "w", newline="") as fh:
    wr = csv.writer(fh, lineterminator="\n"); wr.writerow(cols)
    for r in rows:
        for pmid in r["primary_pubmed_id"].split("|"):
            e = E[(r["receptor_gene_symbol"], pmid)]
            v = e["gene"].get(r["g_alpha_gene_symbol"]) or e["fam"][r["g_alpha_family"]]
            verdict, quo, system, species, dens, note = v
            wr.writerow([r["receptor_gene_symbol"], r["g_alpha_gene_symbol"], r["g_alpha_family"], r["transducer_role"], pmid, verdict, quo, e["where"], e["held"], system or "not stated", species or "not stated", dens or "not stated", note]); n += 1
used = {(r["receptor_gene_symbol"], p) for r in rows for p in r["primary_pubmed_id"].split("|")}
assert used == set(E), (used ^ set(E))
print(n, "lines;", len(rows), "table rows;", len(E), "receptor-PMID pairs")
