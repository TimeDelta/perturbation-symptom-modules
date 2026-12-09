"""Writes batch1.csv for the decision 9.99 pass (batch 1, 27 November 2026). Reads the committed table; edits nothing."""
import csv
import sys

TABLE = sys.argv[1]
OUT = sys.argv[2]
RECEPTORS = ["ADCYAP1R1", "ADRA2C", "CALCR", "FSHR", "GPR18", "GPR68", "HCRTR1", "LPAR3", "LTB4R2", "MTNR1A", "NPY2R",
             "PTGER1", "S1PR2"]
S, FG, NO, NA = "supports", "supports the family but not the gene", "does not support", "not about this receptor"
ABS = "PubMed record, abstract (PubMed connector, 27 Nov 2026)"
EFF = "EFFECTOR-ONLY: a phospholipase C / calcium response is shown, the transducer is not tested (9.79's reading: shows the arm, not which G protein carries it). "
GZ = ("Evidence is pertussis-toxin sensitivity, which cannot show Gz: 'only Gzα is insensitive to PTX, as it lacks the Cys residue' "
      "(Yokomizo et al. 2000, Discussion, PMC2193217). ")
UNRES = "Gene not resolved by the paper. "


def U(reason):
    return "unread (" + reason + ")"


def spec(verdict, quote, system, species, density, note, genes=None, ptx=False):
    return dict(verdict=verdict, quote=quote, system=system, species=species, density=density, note=note,
                genes=genes or {}, ptx=ptx)


E = {}  # (receptor, pmid) -> dict(held, where, fam={family: spec})


def add(receptor, pmid, held, where, **fam):
    E[(receptor, pmid)] = dict(held=held, where=where, fam={k.replace("Gio", "Gi/o").replace("Gq11", "Gq/11").replace("G1213", "G12/13"): v for k, v in fam.items()})


# ---------------- ADCYAP1R1
q = "PACAP(1-27), PACAP(1-38) and VIP inhibited [125I-acetyl-His1]PACAP (1-27) binding, stimulated cyclic AMP and inositol phosphates production and induced [Ca2+]i increase with the same order of potency"
add("ADCYAP1R1", "7796937", "abstract", ABS,
    Gs=spec(S, q, "heterologous", "not stated in abstract (recombinant type I PACAP receptor in CHO)", "not stated",
            "Effector level (cAMP); no G protein identified. " + UNRES),
    Gq11=spec(NO, q, "heterologous", "not stated in abstract (recombinant type I PACAP receptor in CHO)", "not stated",
              EFF + "Abstract: IP3 and Ca2+ needed 100-fold more peptide than cAMP ('1 nM' against '0.010 nM'). GtoPdb (27 Nov 2026) cites this paper for PLC under 'G protein (identity unknown)'."))
add("ADCYAP1R1", "8663363", "full text", "PMC article page PMC6721843, read with read_public_page.py 27 Nov 2026 (saved bdde50bb7b367dc9.html); abstract and Discussion",
    Gs=spec(S, "For each splice variant, PACAP (both PACAP-38 and PACAP-27) had similar affinity and potency for stimulating either adenylate cyclase or phospholipase C.",
            "heterologous", "human", "50,000–200,000 receptors/cell (clones at 50,000–80,000 receptors/cell used for efficacy)",
            "Effector level (cAMP); stable NIH/3T3 transfectants; no toxin, antibody or G alpha measurement. " + UNRES),
    Gq11=spec(NO, "Alternatively, these receptors may couple to a single G protein such as Gαs with subsequent stimulation of AC and PLC by disassociated βγ-subunits as shown by overexpression of β2-adrenergic, luteinizing hormone, and vasopressin 2 (V2) receptors (38) in stably transfected cells.",
              "heterologous", "human", "50,000–200,000 receptors/cell (clones at 50,000–80,000 receptors/cell used for efficacy)",
              EFF + "The authors leave the PLC arm's transducer open (Discussion) and add 'Our study did not specifically address whether overexpression of PACAP receptors enhances inositol phosphate turnover'."))

# ---------------- ADRA2C
q = "The human platelet and the HT29 human colonic adenocarcinoma cell contain alpha-2A adrenergic receptors, whereas the neonatal rat lung and the NG108 neuroblastoma X glioma hybrid cell contain the alpha-2B adrenergic receptor."
n = "Bylund & Ray-Prenger 1989 studies alpha-2A (HT29) and alpha-2B (NG108) only; alpha-2C does not occur in the abstract. System and species columns describe those other receptors."
add("ADRA2C", "2553931", "abstract", ABS,
    Gio=spec(NA, q, "native", "human (HT29), rodent (NG108)", "not stated", n),
    Gs=spec(NA, q, "native", "human (HT29), rodent (NG108)", "not stated", n))
q = "Many hormones and neurotransmitters attenuate cyclic AMP (cAMP) accumulation in intact cells by virtue of their ability to inhibit adenylate cyclase activity via the GTP-binding protein denoted as Gi."
add("ADRA2C", "2840317", "abstract", ABS,
    Gio=spec(U("the abstract is a general review of receptors linked to Gi and names no receptor; full text, FASEB J 1988, not open"), q,
             "not stated", "not stated", "not stated", "Limbird 1988, review. Whether it treats the alpha-2C subtype cannot be told from the abstract."),
    Gs=spec(NO, q, "not stated", "not stated", "not stated",
            "Abstract level: the review's subject is receptors linked to inhibition of adenylate cyclase; nothing on Gs. Full text not open and not read. GtoPdb (27 Nov 2026) lists no Gs mechanism for target 27."))

# ---------------- CALCR
q = "expressing the CT(a) receptor alone or with RAMPs in COS-7 cells and measuring cAMP accumulation"
add("CALCR", "15692146", "abstract", ABS,
    Gs=spec(S, q, "heterologous", "not stated in abstract (MeSH: Humans, Rats)", "not stated", "Effector level (cAMP) in transfected COS-7. " + UNRES),
    Gq11=spec(NO, q, "heterologous", "not stated in abstract (MeSH: Humans, Rats)", "not stated", "Only cAMP was measured; nothing on phospholipase C or Gq/11. GtoPdb does not cite this paper for its Gq/G11 mechanism."))
q = "we carried out photoaffinity labeling studies followed by protein digestion and mapping of the radiolabeled photoconjugated receptor"
n = "Pham et al. 2004: ligand-contact mapping; the abstract holds no coupling result (MeSH lists Cyclic AMP; full text not read, jbc.org disallows the address by its robots file)."
add("CALCR", "14623894", "abstract", ABS,
    Gs=spec(NO, q, "heterologous", "human", "not stated", n),
    Gq11=spec(NO, q, "heterologous", "human", "not stated", n + " GtoPdb does not cite this paper for its Gq/G11 mechanism."))
q = "Both the CT and PTH receptors belong to the class II subclass of G-protein-coupled receptors [31]."
n = "Felsenfeld & Levine 2015, clinical review. The quotation is the only sentence in the full text that mentions a G protein; no transducer, cyclase or phospholipase statement anywhere."
add("CALCR", "25815174", "full text", "Europe PMC fullTextXML for PMC4370311, read with read_public_page.py 27 Nov 2026 (saved 05d75a96033f4082.txt)",
    Gs=spec(NO, q, "not stated", "not stated", "not stated", n),
    Gq11=spec(NO, q, "not stated", "not stated", "not stated", n + " GtoPdb cites it on both its Gs and its Gq/G11 mechanism."))

# ---------------- FSHR
W = "PubMed connector full-text tool, PMC3364461, 27 Nov 2026; section 'Multiple Transduction Mechanisms are Activated by FSH' (Gs: section 'The Canonical Gαs-Dependent Pathway')"
rev = "Review (Gloaguen et al. 2011), secondhand; the authors 'decided to aggregate data even if they were generated in different cellular models' (Introduction). "
add("FSHR", "22666216", "full text", W,
    Gs=spec(S, "Upon FSH activation, FSHR functionally couples to Gαs subunit which in turn induces adenylate cyclase activity (Northup et al., 1980).",
            "not stated", "not stated", "not stated", rev, genes={"GNAL": (FG, "The review names Gαs only. ")}),
    Gio=spec(S, "FSHR has been demonstrated to trigger pertussis toxin-sensitive pathways upon activation by certain hormonal variants (Arey et al., 1997) or in particular developmental stage of the target cells (Crépieux et al., 2001).",
             "not stated", "not stated", "not stated", rev + "No G alpha named; conditional on hormone variant or developmental stage. " + UNRES, ptx=True),
    Gq11=spec(FG, "Consistent with these data, FSHR directly interacts with Gαq subunit overexpressed in granulosa cells (Escamilla-Hernandez et al., 2008b).",
              "not stated", "not stated", "not stated",
              rev + "The Gαq was overexpressed; the IP3 response is 'particularly at high doses of agonist'; and the review gives an alternative that is not Gq/11: 'FSHR functionally couples to Gαh, also known as tissue transglutaminase, which leads to PLCδ activation and IP3 accumulation (Lin et al., 2006)'. ",
              genes={"GNAQ": (S, "The review names Gαq only, and only as overexpressed. ")}))

# ---------------- GPR18
add("GPR18", "16844083", "abstract", ABS,
    Gio=spec(S, "NAGly also inhibited forskolin-induced cAMP production in a pertussis toxin-sensitive manner in the GPR18-transfected CHO cells.",
             "heterologous", "human (cloned from HUT 102 cells)", "not stated", UNRES, ptx=True),
    Gq11=spec(NO, "N-arachidonylglycine (NAGly) induced an increase in intracellular Ca(2+) concentration in GPR18-transfected cells, which was significantly greater than that in mock-transfected cells.",
              "heterologous", "human (cloned from HUT 102 cells)", "not stated", EFF + "A calcium rise only; no toxin or inhibitor test on it in the abstract."))
add("GPR18", "22266325", "abstract", ABS,
    Gio=spec(S, "Pretreatment with pertussis toxin or siRNA to knock down the expression of GPR18 significantly attenuated the apoptosis induced by NAGly.",
             "native", "mouse (RAW264.7 macrophage line)", "not stated", "Toxin and knockdown each attenuate the same response; the two are not combined in the abstract. " + UNRES, ptx=True),
    Gq11=spec(NO, "Pretreatment with pertussis toxin or siRNA to knock down the expression of GPR18 significantly attenuated the apoptosis induced by NAGly.",
              "native", "mouse (RAW264.7 macrophage line)", "not stated", "Nothing on Gq/11, phospholipase C or calcium in the abstract."))

# ---------------- GPR68
add("GPR68", "20622109", "abstract", ABS,
    Gq11=spec(S, "Experiments with knockdown with small interfering RNA specific to OGR1 and specific inhibitors for G proteins showed that acidification-induced COX-2 expression, PGI(2) production, and MKP-1 expression, but not PAI-1 expression and inhibition of proliferation, were dependent on OGR1 and mainly mediated by G(q/11) protein.",
              "native", "human (aortic smooth muscle cells)", "not stated", "Endogenous receptor, siRNA plus G-protein inhibitors. " + UNRES),
    Gio=spec(NO, "LPA remarkably enhanced, through the LPA(1) receptor/G(i) protein, the OGR1-mediated vascular actions to acidic pH.",
             "native", "human (aortic smooth muscle cells)", "not stated",
             "TRAP: the only Gi in the abstract belongs to the LPA1 receptor, not to OGR1 ('cross-talk between LPA(1)/G(i) protein and OGR1/G(q/11) protein')."))
add("GPR68", "21907704", "abstract", ABS,
    Gq11=spec(S, "The extracellular acidic pH-induced effects were inhibited by knockdown of a proton-sensing ovarian cancer G-protein-coupled receptor (OGR1) with its specific small interfering RNA and by addition of the G(q/11) protein-specific inhibitor, YM-254890, or the inositol-1,4,5-trisphosphate (IP(3)) receptor antagonist, 2-APB.",
              "native", "human (airway smooth muscle cells)", "not stated", "Endogenous receptor, siRNA plus YM-254890. " + UNRES + "Whether YM-254890 reaches G15 was not read in this pass (no quotation)."),
    Gio=spec(NO, "extracellular acidification induces CTGF production through the OGR1/G(q/11) protein and inositol-1,4,5-trisphosphate-induced Ca(2+) mobilization in human ASMCs",
             "native", "human (airway smooth muscle cells)", "not stated", "Nothing on Gi/o."))
q = "Recently, ovarian cancer G protein-coupled receptor 1 (OGR1, also known as GPR68), G protein-coupled receptor 4 (GPR4), and G2A have been identified as receptors for SPC and LPC. The signaling and ligand-binding properties of these receptors are reviewed here."
n = ("Xu 2002, review by the author of the OGR1/SPC ligand claim. The primary paper for that claim, Xu et al. 2000 (PMID 10806476), carries the publication type "
     "'Retracted Publication' in PubMed (read 27 Nov 2026), so whatever this review reports of SPC-driven OGR1 signalling rests on a retracted source.")
u = U("the abstract names no G protein; full text, Biochim Biophys Acta 2002, not open")
add("GPR68", "12069813", "abstract", ABS,
    Gq11=spec(u, q, "not stated", "not stated", "not stated", n), Gio=spec(u, q, "not stated", "not stated", "not stated", n))
q = "these data indicate that OGR1 is expressed early during osteoclastogenesis both in vivo and in vitro and plays a role in osteoclast differentiation"
n = "Yang et al. 2006: expression and role in osteoclast differentiation; the abstract names no G protein or second messenger. Full text not read: jbc.org disallows the address by its robots file; no PMC copy."
add("GPR68", "16787916", "abstract", ABS,
    Gq11=spec(NO, q, "native", "rat, mouse", "not stated", n), Gio=spec(NO, q, "native", "rat, mouse", "not stated", n))

# ---------------- HCRTR1
CHO = "heterologous"
def ca_only(receptor, pmid, quote, species, held=("abstract", ABS), density="not stated", extra=""):
    add(receptor, pmid, held[0], held[1],
        Gq11=spec(NO, quote, CHO, species, density, EFF + extra),
        Gio=spec(NO, quote, CHO, species, density, "Nothing on Gi/o. " + extra),
        Gs=spec(NO, quote, CHO, species, density, "Nothing on Gs. " + extra))

ca_only("HCRTR1", "12606634", "Responses mediated by activation of both receptor subtypes with either orexin-A or -B were primarily dependent on extracellular Ca(2+), suggesting similar activation of Ca(2+) influx as we have previously shown for orexin-A and OX(1) receptors.", "human (in CHO)")
q = "The OXA-induced initial current was partially pertussis toxin (PTX) sensitive and partially PTX insensitive, whereas the OXA-suppressed current was PTX insensitive. These data suggest that orexin receptors couple with more than one type of G-protein, including PTX-sensitive (such as Gi/o) and PTX-insensitive (such as Gq/11) G-proteins."
sp = "human receptor in HEK293A; rat neurons (locus coeruleus, tuberomammillary)"
n = "The toxin result is from GTP-loaded HEK293A cells transfected with GIRK1/2 and human OX1R or OX2R ('through both types of orexin receptors'); in the cultured rat neurons the receptor subtype is not separated and no toxin result is given in the abstract. "
add("HCRTR1", "12702704", "abstract", ABS,
    Gio=spec(S, q, "both", sp, "not stated", n + UNRES, ptx=True),
    Gq11=spec(S, q, "both", sp, "not stated", n + "Gq/11 is the authors' inference from pertussis-toxin insensitivity ('such as Gq/11'), not a measurement. " + UNRES),
    Gs=spec(NO, q, "both", sp, "not stated", "Nothing on Gs."))
ca_only("HCRTR1", "12208495", "Activation of both receptors strongly elevated cellular inositol phosphates and Ca(2+).", "human (in Neuro-2a and PC12)")
ca_only("HCRTR1", "18488139", "OX(1) orexin receptors connect to multiple phospholipase activities, apparently composed of at least one phospholipase D and two different phospholipase C activities.", "not stated in abstract (in CHO)",
        extra="Full text not read: the PMC page PMC11131856 answered with a human check (refused); Europe PMC fullTextXML answered HTTP 500. ")
sp = "human (in CHO-K1)"
n = "The abstract speaks of 'human orexin receptors' without separating OX1 from OX2. "
add("HCRTR1", "27237973", "abstract", ABS,
    Gq11=spec(S, "Calcium elevations as well as activation of the phospholipases and diacylglycerol lipase were dependent on Gq, as they were fully blocked by UBO-QIC.", CHO, sp, "not stated",
              n + UNRES + "Whether UBO-QIC reaches G15 was not read in this pass (no quotation)."),
    Gs=spec(S, "The low-potency AC activation fully depended on Gs.", CHO, sp, "not stated", n + "Tested with cholera toxin ('to assess the involvement of Gi-, Gs- and Gq-family G-proteins'); 'low-potency'. " + UNRES),
    Gio=spec(U("the abstract reports that the adenylyl cyclase inhibition was UBO-QIC-sensitive and does not state the pertussis toxin result; full text, Biochem Biophys Res Commun 2016, not open"),
             "Surprisingly, the assumed Gi-dependent inhibition of AC was (fully or partially) inhibited by UBO-QIC, in opposition to the previous findings of no sensitivity of Gi proteins to UBO-QIC.",
             CHO, sp, "not stated", n + "The abstract ends 'AC regulation warrants more studies.' Its sentence 'It is also known that orexin receptors can couple to the G-protein families Gi, Gs and Gq' is background, not a result."))
q = "Almost all the detailed studies have been performed in Chinese hamster ovary cells, and we thus chose the same cell background for the studies on human OX2 receptors to allow comparison to human OX1 receptors."
n = "Kukkonen 2016 (Cell Signal): the experiments are on the OX2 receptor; OX1 is the comparison from earlier work."
add("HCRTR1", "26582739", "abstract", ABS, Gq11=spec(NA, q, CHO, "human OX2 (in CHO)", "not stated", n), Gio=spec(NA, q, CHO, "human OX2 (in CHO)", "not stated", n), Gs=spec(NA, q, CHO, "human OX2 (in CHO)", "not stated", n))
u = U("no PubMed record; identified through Crossref as a book chapter, Kukkonen & Åkerman 2005, in 'Hypocretins', doi:10.1007/0-387-25446-3_14; not open")
n = "The table carries this item as a title in place of a PMID. GtoPdb's list on 27 Nov 2026 does not hold it."
add("HCRTR1", "Intracellular Signal Pathways Utilized by the Hypocretin/Orexin Receptors.", "nothing", "Crossref works search, read with read_public_page.py 27 Nov 2026 (saved 83ad96d7c153c621.txt); PubMed title search, 0 hits",
    Gq11=spec(u, "", "not stated", "not stated", "not stated", n), Gio=spec(u, "", "not stated", "not stated", "not stated", n), Gs=spec(u, "", "not stated", "not stated", "not stated", n))
ca_only("HCRTR1", "14691055", "Calcium mobilisation studies showed that SB-334867, SB-408124 and SB-410220 are all functional antagonists of the OX(1) receptor",
        "human (in CHO-K1)", held=("full text", "PMC article page PMC1574197, read with read_public_page.py 27 Nov 2026 (saved 74a4ef0c2c72a526.html); abstract and Results"),
        density="Bmax 34.4±2.0 pmol/mg protein (whole cell) and 30.8±1.8 pmol/mg protein (membrane), as the Results give them; the abstract assigns the two values the other way round",
        extra="Binding paper (Langmead et al. 2004); no G-protein test in the full text. ")
ca_only("HCRTR1", "10880509", "The results thus suggest that OX(1) receptor activation leads to two responses, (i) a Ca(2+) influx and (ii) a direct stimulation of phospholipase C", "not stated in abstract (in CHO)")
q = "Immunoprecipitation of the OX1R and immunoblotting revealed interactions with Gq/G11 proteins as well as with Gs and Gi proteins."
sp = "not stated in abstract (flag-tagged OX1R in HEK293)"
n = "Association by co-immunoprecipitation only, and the abstract adds 'No changes in cAMP levels could be detected upon receptor stimulation', so no functional Gs or Gi coupling was seen. " + UNRES
add("HCRTR1", "16430869", "abstract", ABS,
    Gq11=spec(S, q, CHO, sp, "not stated", "Co-immunoprecipitation, agonist-independent ('Stimulation with orexin-A did not affect the ability of the OX1R to coprecipitate Gq/G11 proteins'). ",
              genes={"GNA14": (FG, "Gq/G11 named; G14 not. "),
                     "GNA15": (S, "Rests on a chimera only: 'The Galphas/x chimeric proteins with Galpha11(Galphaq) and Galpha16 structure in the C terminus were stimulated by the OX1R.' ")}),
    Gs=spec(S, q, CHO, sp, "not stated", n), Gio=spec(S, q, CHO, sp, "not stated", n))
q = "The orexin-1 receptor interacts with beta-arrestin-2 in an agonist-dependent manner."
n = "Milasta et al. 2005: beta-arrestin and ERK; the abstract mentions 'agonist-mediated elevation of intracellular Ca2+ levels' and no G protein. Full text not read: the PMC page PMC1134986 answered with a human check (refused); Europe PMC fullTextXML answered HTTP 500."
add("HCRTR1", "15683363", "abstract", ABS, Gq11=spec(NO, q, CHO, "not stated in abstract (in HEK-293T, mouse embryo fibroblasts)", "not stated", n),
    Gio=spec(NO, q, CHO, "not stated in abstract (in HEK-293T, mouse embryo fibroblasts)", "not stated", n), Gs=spec(NO, q, CHO, "not stated in abstract (in HEK-293T, mouse embryo fibroblasts)", "not stated", n))
ca_only("HCRTR1", "17050705", "The results suggest that the OX1R activates a Ca2+ entry pathway that involves diacylglycerol-activated TRPC channels in neuronal cells.",
        "not stated in abstract (OX1R-GFP by baculovirus in IMR-32)", held=("full text", "PMC article page PMC6674737, read with read_public_page.py 27 Nov 2026 (saved 4a4115851be1e8f7.html); abstract; text searched for toxin and G-protein tests"),
        extra="No toxin or G-protein test in the full text; its one 'pertussis toxin' sentence is the title of a cited paper. ")
q = "We have identified two novel neuropeptides, both derived from the same precursor by proteolytic processing, that bind and activate two closely related (previously) orphan G protein-coupled receptors."
n = "Sakurai et al. 1998: the abstract holds no signalling statement. Full text not read: cell.com disallows the address by its robots file; no PMC copy."
add("HCRTR1", "9491897", "abstract", ABS, Gq11=spec(NO, q, CHO, "not stated in abstract", "not stated", n), Gio=spec(NO, q, CHO, "not stated in abstract", "not stated", n), Gs=spec(NO, q, CHO, "not stated in abstract", "not stated", n))
ca_only("HCRTR1", "10498827", "In conclusion, orexins cause a phospholipase C-mediated release of calcium from intracellular stores, with subsequent calcium influx.", "human (in CHO)",
        held=("full text", "PMC article page PMC1571615, read with read_public_page.py 27 Nov 2026 (saved a41288d1a07e948d.html); abstract; text searched for toxin and G-protein tests"),
        extra="No toxin or G-protein test in the full text. ")
ca_only("HCRTR1", "20002100", "Activation of OX(1) orexin receptors induced a strong, high-potency AA release, possibly via multiple PLA(2) species, and this response may be important for the receptor-operated Ca(2+) influx.", "human (in CHO-K1)",
        held=("full text", "PMC article page PMC2823366, read with read_public_page.py 27 Nov 2026 (saved f9696181e143b559.html); abstract; text searched for toxin and G-protein tests"),
        extra="No toxin or G-protein test in the full text. ")
ca_only("HCRTR1", "22550093", "The results directly show, for the first time, that orexin receptors are able to generate potent endocannabinoid signals in addition to arachidonic acid signals", "human (in CHO-K1; also HEK-293, neuro-2a)")
q = "orexins were unable to promote apoptosis in fibroblast cells invalidated for the G alpha q subunit and transfected with OX1R cDNA, whereas they promoted apoptosis in cells equipped with G alpha q and OX1R"
sp = "not stated in abstract (OX1R in CHO and fibroblasts; 'colon cancer cells expressing the native receptor')"
add("HCRTR1", "18198212", "abstract", ABS,
    Gq11=spec(FG, q, "both", sp, "not stated", "Voisin et al. 2008 name Gq only. The Gq dependence is shown in transfected cells; the native colon cancer cells carry the phosphatase steps. ",
              genes={"GNAQ": (S, "Also: 'mutation of Y(358) into F ... uncoupled OX1R from Gq protein in transfected Chinese hamster ovary (CHO) cells'. ")}),
    Gio=spec(NO, q, "both", sp, "not stated", "Nothing on Gi/o."), Gs=spec(NO, q, "both", sp, "not stated", "Nothing on Gs."))

# ---------------- LPAR3
q = "Each of the receptors could couple to multiple G-proteins and induced LPA-dependent inositol phosphate production, mitogen-activated protein kinase activation, and arachidonic acid release while inhibiting forskolin-induced cAMP accumulation, although the efficacy and potency of LPA varied from receptor to receptor."
sp = "mouse receptor, in rat B103 neuroblastoma cells"
add("LPAR3", "11040035", "abstract", ABS,
    Gio=spec(S, q, "heterologous", sp, "not stated", "Effector level in the abstract (inhibition of forskolin-induced cAMP); the abstract names no G protein and gives no toxin result. Full text, Mol Pharmacol 2000, not open. " + UNRES),
    Gq11=spec(U("the abstract says 'could couple to multiple G-proteins' and reports inositol phosphate production but names no G protein; full text, Mol Pharmacol 2000, not open"),
              q, "heterologous", sp, "not stated", "Retroviral expression ('each receptor was heterologously expressed in B103 rat neuroblastoma cells'). At abstract level the Gq/11 reading would be effector-only."))

# ---------------- LTB4R2
q = "leukotriene B(4) induced inhibition of forskolin-stimulated cAMP accumulation in Chinese hamster ovary cells, stably expressing JULF2. Additionally, Chinese hamster ovary cells expressing exogenous JULF2 showed chemotactic responses with leukotriene B(4) in a pertussis toxin-sensitive manner."
add("LTB4R2", "10889186", "abstract", ABS,
    Gio=spec(S, q, "heterologous", "human", "not stated", "Kamohara et al. 2000 (JULF2 = BLT2). Full text not read (jbc.org robots refusal applies to this journal). " + UNRES, ptx=True),
    Gq11=spec(NO, q, "heterologous", "human", "not stated", "Nothing on Gq/11, phospholipase C or calcium in the abstract."))
q = "The BLTR2 gene is intronless and overlapped by a 5' UTR splice version of BLTR and, on the reverse strand, of the apoptosis-related CIDE-B gene."
n = "Nilsson et al. 2000: genomic organisation of the locus; no signalling experiment in the abstract."
add("LTB4R2", "10913347", "abstract", ABS, Gio=spec(NO, q, "not stated", "human", "not stated", n), Gq11=spec(NO, q, "not stated", "human", "not stated", n))
W = "PubMed connector full-text tool, PMC2193217, 27 Nov 2026; Results 'Intracellular Signaling of BLT2' and Discussion 'Signaling from BLT2'"
d = "not stated (clones 'with high expression' chosen by anti-HA flow cytometry; no Bmax or sites per cell for the CHO clones)"
add("LTB4R2", "10934230", "full text", W,
    Gio=spec(S, "chemotaxis of CHO-hBLT2 cells induced by LTB4 was abolished by PTX, showing that PTX-sensitive G protein(s) are absolutely required for LTB4-induced cell migration through BLT1 and BLT2",
             "heterologous", "human", d, "Stable HA-tagged hBLT2 in CHO-K1. Also 'Pretreatment of the cells with PTX diminished by half the response' (calcium). " + UNRES,
             genes={"GNAZ": (S, "The paper names Gz, by inference from toxin insensitivity and not by measurement: 'the same pretreatment had a negligible effect on cAMP accumulation in CHO-hBLT2 cells ... These results indicate that BLT2 uses Gz'; Discussion: 'BLT2 may use Gzα to inhibit adenylyl cyclase in transfected CHO cells'. ")}),
    Gq11=spec(S, "Therefore, we conclude that the calcium response mediated by hBLT2 involves both PTX-sensitive and -insensitive G protein(s) in CHO cells.",
              "heterologous", "human", d,
              "Inference only: 'Gq-like' is the authors' reading of the toxin-insensitive half of the calcium response ('uses at least three classes of G proteins (Gi, Gq-like, and Gz)'); no Gq/11 measurement. TRAP: the G16α co-transfection sentence in the Discussion is about BLT1, not BLT2. " + UNRES))

# ---------------- MTNR1A
add("MTNR1A", "7946354", "abstract", ABS,
    Gio=spec(S, "Functional studies of NIH 3T3 cells stably expressing the sheep receptor show that the mammalian melatonin receptor is coupled to inhibition of adenylyl cyclase through a pertussis toxin-sensitive mechanism.",
             "heterologous", "sheep (functional assay); human receptor used for binding in COS-7 only", "not stated", UNRES, ptx=True),
    Gq11=spec(NO, "Functional studies of NIH 3T3 cells stably expressing the sheep receptor show that the mammalian melatonin receptor is coupled to inhibition of adenylyl cyclase through a pertussis toxin-sensitive mechanism.",
              "heterologous", "sheep (functional assay); human receptor used for binding in COS-7 only", "not stated", "Nothing on Gq/11 or phospholipase C. GtoPdb does not cite this paper for its Gq/G11 mechanism."))
q = "Ramelteon inhibited forskolin-stimulated cAMP production in the CHO cells that express the human MT1 or MT2 receptors."
add("MTNR1A", "15695169", "abstract", ABS,
    Gio=spec(S, q, "heterologous", "human", "not stated", "Effector level (cAMP inhibition), no toxin test in the abstract. " + UNRES),
    Gq11=spec(NO, q, "heterologous", "human", "not stated", "Nothing on Gq/11 or phospholipase C. GtoPdb does not cite this paper for its Gq/G11 mechanism."))
q = "Masana and Dubocovich discuss how the level of receptor expression may alter their efficacy, so that caution is necessary when extrapolating the pharmacological properties of ligands defined on recombinant systems to the receptors in the organism."
u = U("the abstract names no transducer; full text, Sci STKE 2001, not open")
n = "Review. Its abstract carries a caution about receptor expression level in recombinant systems, which is 9.109's question."
add("MTNR1A", "11698691", "abstract", ABS, Gio=spec(u, q, "not stated", "not stated", "not stated", n), Gq11=spec(u, q, "not stated", "not stated", "not stated", n))
q = "It provides circadian and seasonal timing cues through activation of G protein-coupled receptors (GPCRs) in target tissues (1)."
u = U("the abstract names no transducer; the free PDF address Europe PMC lists, at article.imrpress.com, answered HTTP 404")
n = "Review (Dubocovich et al. 2003)."
add("MTNR1A", "12957828", "abstract", ABS, Gio=spec(u, q, "not stated", "not stated", "not stated", n), Gq11=spec(u, q, "not stated", "not stated", "not stated", n))
sp = "not stated in abstract (MeSH: Humans; in CHO)"
add("MTNR1A", "11992626", "abstract", ABS,
    Gio=spec(S, "an attenuation of melatonin (1nM)-mediated inhibition of forskolin-induced cAMP accumulation by approximately 20-40%", "heterologous", sp, "not stated", "Effector level (cAMP inhibition), no toxin test in the abstract. " + UNRES),
    Gq11=spec(NO, "melatonin (1pM to 1mM) was able to stimulate the formation of PIs to approximately 40-60% over basal [EC(50): MT(1)=29nM (2-300nM) and MT(2)=1.1nM (0.32-3.5nM), N=5]",
              "heterologous", sp, "not stated",
              EFF + "MacKenzie et al. 2002. GtoPdb's own first Gq/G11 citation, Roka et al. 1999 (PMID 10531408, not in the table; abstract), assigns the phospholipase C arm to Gi: 'the human Mel(1a)-melatonin receptor activates G(i)-dependent, pertussis toxin-sensitive signaling pathways, i.e., inhibition of adenylyl cyclase and stimulation of phospholipase Cbeta; the latter on condition that G(q) is coactivated'."))

# ---------------- NPY2R
add("NPY2R", "8132619", "abstract", ABS,
    Gio=spec(S, "All three NPY actions were mediated via Y2 receptors. Pretreatment with pertussis toxin completely abolished all of the NPY actions.", "native", "human (SMS-KAN neuroblastoma line)", "not stated", UNRES, ptx=True),
    Gq11=spec(NO, "These results provide the first evidence that Y2 receptors negatively couple to AII- or BK-induced phosphoinositide turnover leading to Ca2+ mobilization through pertussis toxin-sensitive GTP-binding protein(s).",
              "native", "human (SMS-KAN neuroblastoma line)", "not stated", "Reads the other way: Y2 inhibits phosphoinositide turnover through a pertussis-toxin-sensitive G protein. GtoPdb does not cite this paper for its Gq/G11 mechanism."))
q = "All Y receptors activated preferentially Gi2, but only Y2 and Y4 receptors activated Gq."
sp = "rabbit per MeSH ('Rabbits'); the abstract says 'smooth muscle cells'"
add("NPY2R", "15308651", "abstract", ABS,
    Gio=spec(FG, q, "native", sp, "not stated in abstract (radioligand binding was done)", "Misra et al. 2004 name Gi2 only. ", genes={"GNAI2": (S, "Gi2 named. ")}),
    Gq11=spec(FG, q, "native", sp, "not stated in abstract (radioligand binding was done)",
              "Misra et al. 2004 name Gq only. Also: 'Coupling of Y2 and Y4 receptors to Gq determines their ability to induce IP3-dependent Ca2+ release and initiate contraction' and contraction 'was not affected by ... pertussis toxin'. GtoPdb's only Gq/G11 citation. ",
              genes={"GNAQ": (S, "Gq named. ")}))

# ---------------- PTGER1
q = "Thus, the signal transduction of EP1 is extracellular Ca2+ entry through a pathway independent of phospholipase C activation."
sp = "mouse receptor, in CHO"
add("PTGER1", "7766667", "abstract", ABS,
    Gq11=spec(NO, q, "heterologous", sp, "not stated",
              EFF + "Katoh et al. 1995 go further: the calcium rise was 'insensitive to U-73122' and 'EP1-stimulated phosphatidylinositol hydrolysis is the result of extracellular Ca2+ influx'. No G protein is identified in the abstract (MeSH lists Guanine Nucleotides). Full text, Biochim Biophys Acta 1995, not open."),
    Gio=spec(NO, q, "heterologous", sp, "not stated",
             "Nothing on Gi/o or on inhibition of adenylyl cyclase in the abstract. GtoPdb cites a different paper for its Gi/Go mechanism: Schwaner et al. 1995 (PMID 7532011, not in the table), HEL cell membranes, where sulprostone acts on both EP1 and EP3 ('EP1 and EP3 receptor subtypes activate G1 proteins', sic)."))

# ---------------- S1PR2
sp = "rat per MeSH ('Rats'; AGR16), in CHO and K562"
W = ABS + "; the connector's full-text tool sent no full text for PMC1219937 and the PMC page answered with a human check (refused)"
add("S1PR2", "9854026", "abstract", W,
    Gq11=spec(S, "In CHO-AGR16 cells, but not in parental CHO cells, S1P stimulated the production of inositol phosphates and Ca2+ mobilization which was only 30% inhibited by pertussis toxin (PTX)",
              "heterologous", sp, "not stated in abstract ([32P]S1P binding was done)", "Inference from toxin insensitivity; no Gq/11 measurement. " + UNRES),
    G1213=spec(S, "In CHO-AGR16 cells, S1P induced stress-fibre formation, with an increase in myosin light chain phosphorylation, in a PTX-insensitive and Rho-dependent manner.",
               "heterologous", sp, "not stated in abstract ([32P]S1P binding was done)", "Inference from a Rho-dependent, toxin-insensitive response; G12/13 is not named in the abstract. " + UNRES),
    Gs=spec(S, "S1P also induced an increase in the cellular cAMP content in CHO-AGR16 cells, which contrasts sharply with the case of EDG1.",
            "heterologous", sp, "not stated in abstract ([32P]S1P binding was done)",
            "Effector level (a cAMP rise); Gs is not named. The other citation on this row (17283075) attributes an S1P2 cAMP effect to G13 and states that S1P 'does not activate Gs' in macrophages. " + UNRES))
W = "PMC article page PMC2526465, read with read_public_page.py 27 Nov 2026 (saved 36a163eb74321657.html); abstract, Results and Discussion"
sp = "mouse (RAW 264.7 macrophage line)"
add("S1PR2", "17283075", "full text", W,
    G1213=spec(FG, "Studies with RNAi and chemical perturbations demonstrate that the effect of S1P is mediated by the S1P2 receptor and the heterotrimeric G13 protein.",
               "native", sp, "not stated", "Jiang et al. 2007; endogenous receptor (S1P1 and S1P2 found by RT-PCR). ", genes={"GNA13": (S, "siRNA pool and a retroviral shRNA against Gα13. ")}),
    Gs=spec(NO, "Enhancement of the activity of Gs by the S1P/G13 pathway would require pre-activation of Gs as S1P by itself does not activate Gs.",
            "native", sp, "not stated", "Reads against the row: S1P 'greatly enhances increases in intracellular cAMP triggered by the ligands for Gs-coupled receptors while having only a minimal effect by itself', and the enhancement is carried by G13."),
    Gq11=spec(NO, "Because inactivation of the Gi pathway did not attenuate the S1P effect on cAMP and the lack of calcium response to S1P indicates that activation of Gq is unlikely, we explored the potential role of G13 in the S1P synergism.",
              "native", sp, "not stated", "No Gq/11 result for S1P2; its sentence 'S1P2 can act through Gi, Gq, and G12/13' is an introduction to other work (refs 30, 31, 33)."))

# ---------------- write
rows = [r for r in csv.DictReader(open(TABLE)) if r["receptor_gene_symbol"] in RECEPTORS]
out = []
for r in rows:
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
with open(OUT, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["receptor_gene_symbol", "g_alpha_gene_symbol", "g_alpha_family", "transducer_role", "pubmed_id", "verdict", "quotation", "where_read", "held",
                "system", "species", "receptor_density", "note"])
    w.writerows(out)
print(len(out), "lines")
