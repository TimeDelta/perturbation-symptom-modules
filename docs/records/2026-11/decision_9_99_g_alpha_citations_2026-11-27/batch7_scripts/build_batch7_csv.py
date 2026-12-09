"""Build batch7.csv for decision 9.99's pass (27 November 2026, Fable 5.2).

Holds every verdict, quotation and note of the pass. Reads the receptors' rows from
configs/admitted_receptor_g_alpha_coupling.csv (read only) and writes one line per table row and PMID.
Usage: python3 build_batch7_csv.py <table csv> <output csv>
"""
import csv
import sys
from collections import Counter, defaultdict

S = "supports"
F = "supports the family but not the gene"
N = "does not support"
X = "not about this receptor"
U = "unread"

AB = "abstract, PubMed record (PubMed connector, 27 Nov 2026)"
NS = "not stated"
PTX_Z = (" GNAZ is not a pertussis toxin substrate, so the toxin result here cannot be assigned to this gene.")
PTX_T = (" The transducins are toxin substrates but are not expressed outside photoreceptor and taste cells; "
         "nothing in the paper concerns them.")

# P[receptor][pmid] = dict(cite, where, held, system, species, density, fam={family: (verdict, quotation, note)},
#                          gene={gene: (verdict, quotation, note)}, ptx=bool for the Gi/o evidence being toxin-based)
P = defaultdict(dict)

# ---------------------------------------------------------------- ADRA2A
P["ADRA2A"]["2553931"] = dict(
    cite="Bylund & Ray-Prenger 1989, J Pharmacol Exp Ther 251:640 (no DOI in PubMed).",
    where=AB, held="abstract", system="native", species="human (HT29 colonic adenocarcinoma cells, endogenous alpha-2A)",
    density=NS,
    fam={
        "Gi/o": (F, "Using the attenuation of the cyclic AMP accumulation as a functional assay, the affinities of various antagonists for the alpha-2 adrenergic receptor were determined in HT29 and NG108 cell lines.",
                 "Effector-level only (attenuation of cyclic AMP); the abstract names no G protein and uses no toxin. 'The human platelet and the HT29 human colonic adenocarcinoma cell contain alpha-2A adrenergic receptors'."),
        "Gs": (N, "Using the attenuation of the cyclic AMP accumulation as a functional assay, the affinities of various antagonists for the alpha-2 adrenergic receptor were determined in HT29 and NG108 cell lines.",
               "The abstract reports attenuation of cyclic AMP only; nothing on cyclase stimulation or Gs. GtoPdb cites this paper for Gi/Go, not for Gs."),
    })
P["ADRA2A"]["2840317"] = dict(
    cite="Limbird 1988, FASEB J 2:2686, doi 10.1096/fasebj.2.11.2840317 (review).",
    where=AB, held="abstract", system=NS, species=NS, density=NS,
    fam={
        "Gi/o": (U, "Many hormones and neurotransmitters attenuate cyclic AMP (cAMP) accumulation in intact cells by virtue of their ability to inhibit adenylate cyclase activity via the GTP-binding protein denoted as Gi.",
                 "Unread because the abstract of this general review of 'receptors linked to inhibition of adenylate cyclase' names no receptor at all (no alpha2-adrenoceptor), so nothing in it can be assigned to this receptor; full text not obtained (Consensus: blocked; no PMC copy)."),
        "Gs": (N, "Many hormones and neurotransmitters attenuate cyclic AMP (cAMP) accumulation in intact cells by virtue of their ability to inhibit adenylate cyclase activity via the GTP-binding protein denoted as Gi.",
               "A review of receptors linked to INHIBITION of adenylate cyclase; the abstract names no receptor and says nothing of Gs or of cyclase stimulation. GtoPdb cites it for Gi/Go only. Abstract only; full text not obtained."),
    })
P["ADRA2A"]["1847497"] = dict(
    cite="Jones, Halenda & Bylund 1991, Mol Pharmacol 39:239 (no DOI in PubMed).",
    where=AB, held="abstract", system="heterologous",
    species="alpha 2A-adrenergic receptor gene stably transfected into Chinese hamster ovary cells; species of the gene not stated in the abstract",
    density=NS, ptx=True,
    fam={
        "Gi/o": (F, "Pretreatment with pertussis toxin attenuates inhibition at lower concentrations of epinephrine and greatly potentiates forskolin-stimulated cyclic AMP production at higher concentrations of epinephrine.",
                 "Pertussis-toxin-sensitive inhibition of cyclase; 'inhibition of adenylate cyclase and stimulation of phospholipase A2, both via G1' (the PubMed record's rendering of Gi). No Gi/o member identified."),
        "Gs": (F, "Thus, it appears that the alpha 2-adrenergic receptor in these cells can simultaneously activate distinct signal transduction systems; inhibition of adenylate cyclase and stimulation of phospholipase A2, both via G1, and potentiation of cyclic AMP production by a different (pertussis toxin-insensitive) mechanism.",
               "WEAK, and the only table citation with anything for Gs. Effector-level only: potentiation of forskolin-stimulated cyclic AMP at high epinephrine concentrations. The abstract does NOT name Gs; it says 'a different (pertussis toxin-insensitive) mechanism'. GtoPdb cites this paper for Gi/Go, not for Gs; its Gs references are Eason et al. 1992 (PMID 1322406, not in the table: CHO, about 5 pmol/mg, Gs alpha identified by antiserum and co-immunoprecipitation) and Proudman et al. 2022 (PMID 36101495: 'For Gs-mediated responses to be observed, both a system with high receptor reserve and high agonist intrinsic efficacy were required'). Full text not obtained (no DOI, no PMC copy)."),
    })

# ---------------------------------------------------------------- BDKRB2
P["BDKRB2"]["1657928"] = dict(
    cite="Gutowski et al. 1991, J Biol Chem 266:20519 (pii S0021-9258(18)54955-3).",
    where=AB, held="abstract", system="native",
    species="NG108-15 cells (mouse neuroblastoma x rat glioma hybrid), endogenous bradykinin receptor; B2 subtype not named in the abstract",
    density=NS,
    fam={
        "Gq/11": (F, "Affinity-purified antibodies attenuated stimulation of phosphatidylinositide 4,5-bisphosphate hydrolysis by bradykinin, angiotensin, and histamine in membranes derived from NG108-15 cells, rat liver, and 1321N1 cells, respectively.",
                  "Antiserum X384 is against 'the common carboxyl termini of alpha q and alpha 11' with 'a broader specificity for this subfamily'; this gene is not resolved by it."),
        "Gi/o": (N, "This indicates that the Gq family of signaling proteins can couple to several receptors and is responsible for the hormonal regulation of phospholipase C in these diverse systems.",
                 "The abstract reports Gq-family coupling only; nothing on Gi/o."),
        "Gs": (N, "This indicates that the Gq family of signaling proteins can couple to several receptors and is responsible for the hormonal regulation of phospholipase C in these diverse systems.",
               "The abstract reports Gq-family coupling only; nothing on Gs or cyclic AMP. Full text not obtained (Consensus holds no text)."),
    },
    gene={g: (S, "Antiserum X384 was developed against a peptide representing the 12 amino acids of the common carboxyl termini of alpha q and alpha 11. [...] Affinity-purified antibodies attenuated stimulation of phosphatidylinositide 4,5-bisphosphate hydrolysis by bradykinin, angiotensin, and histamine in membranes derived from NG108-15 cells, rat liver, and 1321N1 cells, respectively.",
                  "Two sentences of the abstract joined at '[...]'. The antiserum recognises alpha q and alpha 11 jointly and does not separate the two from each other.") for g in ("GNAQ", "GNA11")})
P["BDKRB2"]["8458876"] = dict(
    cite="LaMorte et al. 1993, J Cell Biol 121:91, doi 10.1083/jcb.121.1.91, PMC2119771.",
    where=AB + "; the PMC page (read_public_page.py, saved batch7_pages/f96aac1d05486cbc.html) is a scan holding the abstract and reference list only",
    held="abstract", system=NS,
    species="not stated in the abstract (MeSH: 3T3 cells, mouse); bradykinin receptor subtype not named",
    density=NS,
    fam={
        "Gq/11": (F, "These results indicate that both thrombin and bradykinin utilize Gq to couple to increases in intracellular calcium, and that Gq is a necessary component of the mitogenic action of these factors.",
                  "Antibodies 'specific to distinct G alpha subunits' were microinjected; the abstract names G alpha q, not this gene."),
        "Gi/o": (N, "These data suggest that thrombin-induced mitogenesis requires both Gq and Gi2, whereas bradykinin needs only the former.",
                 "For bradykinin the abstract reports Gq only; its Gi finding is about THROMBIN, not bradykinin (the sentence a keyword sweep would misattribute)."),
        "Gs": (N, "These data suggest that thrombin-induced mitogenesis requires both Gq and Gi2, whereas bradykinin needs only the former.",
               "Nothing on Gs or cyclic AMP in the abstract. Full text not obtained (PMC page is a scan; Consensus blocked)."),
    },
    gene={
        "GNAQ": (S, "By microinjection of inhibitory antibodies specific to distinct G alpha subunits into living cells, we have determined that G alpha q transduces bradykinin- and thrombin-stimulated intracellular calcium transients which are likely to be mediated by PLC beta 1.", ""),
        "GNAI2": (N, "While microinjection of antibodies against G alpha i2 did not abolish calcium transients stimulated by either of these factors, such microinjection prevented DNA synthesis in response to thrombin but not to bradykinin.",
                  "An explicit NEGATIVE for G alpha i2 and bradykinin: 'bradykinin needs only the former [Gq]'. The Gi2 requirement in this paper is thrombin's."),
    })
LIAO_WHERE = ("full text, read whole (Consensus connector get_full_text, DOI 10.1172/JCI116818, chars 0-25,501 of 25,501, returned inline "
              "and not saved to disk; 27 Nov 2026); abstract on PubMed; the PMC page PMC288395 is a scan (batch7_pages/32cc55f247458abe.html)")
P["BDKRB2"]["8227332"] = dict(
    cite="Liao & Homcy 1993, J Clin Invest 92:2168, doi 10.1172/JCI116818, PMC288395.",
    where=LIAO_WHERE, held="full text", system="native",
    species="bovine (aortic endothelial cells, fewer than 3 passages); 'only one pharmacologic subtype, B2' (Discussion)",
    density="34.5 +/- 2.3 fmol/mg of bradykinin-stimulated high-affinity agonist binding sites (Results; not a Bmax)", ptx=True,
    fam={
        "Gq/11": (F, "No distinction is made between G alpha q, G alpha 11, and G alpha 14 in this study since the COOH-terminal decapeptide sequence of G alpha q and G alpha 11 are identical and differs from G alpha 14 by only two amino acids.",
                  "Discussion. The QL antiserum 'reduced HABS and GTPase activity by 65 and 60%' (abstract). Family-level by the authors' own statement."),
        "Gi/o": (F, "The combination of P4 and EC antisera produced a loss of HABS (41%) and GTPase activity (40%) comparable to the effects of pertussis toxin.",
                 "Abstract. The paper resolves G alpha i2 and G alpha i3 only; of this gene it says the cells hold 'little if any G alpha i1 or G alpha o' (Results) or does not mention it."),
        "Gs": (N, "The combination of the QL, P4, and EC antisera produced a complete loss of BKR HABS (1.2 +/- 8.9 fmol/mg) and nearly abolished all of the bradykinin-stimulated GTPase activity (3.1 +/- 0.6 pmol/min per mg).",
               "Results. Full text read whole: no Gs coupling is tested or claimed, and the Gq-family, Gi2 and Gi3 antisera together account for all the detectable receptor-G protein coupling in this native tissue. Conclusion: 'The bradykinin receptor is predominantly coupled to pertussis toxin-insensitive G alpha q although pertussis toxin-sensitive G alpha i2 and G alpha i3 can also contribute to this signaling pathway.'"),
    },
    gene={
        "GNA15": (F, "The COOH-terminal decapeptide sequence of G alpha 15/16, however, is considerably different, and in previous studies is not recognized by the COOH-terminal antisera to G alpha q/11 (25).",
                  "Discussion. Family-level only, and the authors place G alpha 15/16 OUTSIDE what their antiserum detects, so nothing here reaches this gene."),
        "GNAI2": (S, "Functionally however, G alpha i2 and G alpha i3 account for most of the pertussis toxin-sensitive coupling and each appears to be equivalent in its ability to couple the bradykinin receptor despite an almost threefold excess of G alpha i2 compared to G alpha i3 in bovine aortic endothelial cells (28).",
                  "Discussion. Subunit-specific COOH-terminal antisera (P4 for G alpha i2)."),
        "GNAI3": (S, "Functionally however, G alpha i2 and G alpha i3 account for most of the pertussis toxin-sensitive coupling and each appears to be equivalent in its ability to couple the bradykinin receptor despite an almost threefold excess of G alpha i2 compared to G alpha i3 in bovine aortic endothelial cells (28).",
                  "Discussion. Subunit-specific COOH-terminal antisera (EC for G alpha i3)."),
    })
P["BDKRB2"]["7946358"] = dict(
    cite="Wilk-Blaszczak et al. 1994, Neuron 13:1215, doi 10.1016/0896-6273(94)90059-0.",
    where=AB, held="abstract", system="native",
    species="neuroblastoma-glioma hybrid cells (NG108-15: mouse x rat), endogenous receptor; B2 subtype not named in the abstract",
    density=NS,
    fam={
        "Gq/11": (F, "Antibodies raised against the homologous Gq and G11 proteins suppress only the activation of the K+ current; this suggested that at least two distinct G protein pathways transduce diverse effects of this transmitter.",
                  "Gq and G11 named; this gene not resolved."),
        "Gi/o": (N, "Both of these actions are mediated by pertussis toxin-insensitive G proteins.",
                 "A NEGATIVE for Gi/o in these cells: both bradykinin actions are pertussis-toxin-insensitive. The paper's new finding is G13 ('the inhibition of ICa,V by bradykinin is suppressed selectively by intracellular application of antibodies specific for G13'), a family the table holds no BDKRB2 row for."),
        "Gs": (N, "Here, we show that the inhibition of ICa,V by bradykinin is suppressed selectively by intracellular application of antibodies specific for G13.",
               "The abstract reports Gq/G11 and G13; nothing on Gs. Full text not obtained."),
    },
    gene={g: (S, "Antibodies raised against the homologous Gq and G11 proteins suppress only the activation of the K+ current; this suggested that at least two distinct G protein pathways transduce diverse effects of this transmitter.",
              "The sentence restates the group's earlier antibody result; the antibodies are to 'the homologous Gq and G11 proteins' and the two are not separated from each other.") for g in ("GNAQ", "GNA11")})
P["BDKRB2"]["10422787"] = dict(
    cite="Jones et al. 1999, Eur J Pharmacol 374:423, doi 10.1016/s0014-2999(99)00315-5.",
    where=AB, held="abstract", system="heterologous", species="rat and human B1 receptors in Cos-7 cells", density=NS,
    fam={f: (X, "This report describes the characterisation of cloned rat and human bradykinin B1 receptors in African green monkey kidney fibroblast (Cos-7) cells.",
             "Title: 'Molecular characterisation of cloned bradykinin B1 receptors from rat and human.' A paper on the B1 receptor (BDKRB1): ligand binding, gene structure and Northern blots. B2 appears only as 'known bradykinin B1 and B2 receptor ligands' used to compare pharmacology. The abstract reports no G protein coupling for any receptor. GtoPdb lists it (reference 1572) among BDKRB2's transduction references all the same.")
         for f in ("Gq/11", "Gi/o", "Gs")})
P["BDKRB2"]["2560387"] = dict(
    cite="Ewald et al. 1989, Neuron 2:1185, doi 10.1016/0896-6273(89)90185-2.",
    where=AB, held="abstract", system="native",
    species="rat dorsal root ganglion neurons in vitro, with purified bovine alpha subunits reconstituted; bradykinin receptor subtype not named in the abstract",
    density=NS, ptx=True,
    fam={
        "Gi/o": (F, "The effects of both peptides were completely blocked by treatment of cells with pertussis toxin.",
                 "Pertussis toxin blocks the bradykinin inhibition of Ca2+ currents; the reconstitution used alpha o, alpha i1 and alpha i2 only, not this gene."),
        "Gq/11": (N, "The effects of both peptides were completely blocked by treatment of cells with pertussis toxin.",
                  "The abstract reports a wholly pertussis-toxin-sensitive (Gi/o) effect; nothing on Gq/11."),
        "Gs": (N, "The effects of both peptides were completely blocked by treatment of cells with pertussis toxin.",
               "The abstract reports a wholly pertussis-toxin-sensitive (Gi/o) effect; nothing on Gs. Full text not obtained."),
    },
    gene={g: (S, "We examined the ability of three purified bovine alpha subunits (identified with antibodies as alpha o, alpha i1, and alpha i2) to reconstitute the inhibitory effects of NPY and BK. [...] However, in the case of BK all three G proteins were approximately equally effective.",
              "Two sentences of the abstract joined at '[...]'. Reconstitution into toxin-treated neurons with the purified subunit; 'Combinations of alpha o and alpha i2, however, were able to completely reconstitute the effects of BK'.")
          for g in ("GNAO1", "GNAI1", "GNAI2")})
P["BDKRB2"]["2159473"] = dict(
    cite="Linder et al. 1990, J Biol Chem 265:8243 (pii S0021-9258(19)39064-7).",
    where=AB, held="abstract", system="native",
    species="rat dorsal root ganglion neurons (MeSH: Rats), with recombinant alpha subunits from E. coli; bradykinin receptor subtype not named in the abstract",
    density=NS, ptx=True,
    fam={
        "Gi/o": (F, "The recombinant proteins restore inhibition of Ca2+ currents in pertussis toxin-treated dorsal root ganglion neurons in response to neuropeptide Y and bradykinin, indicating that the proteins can interact functionally with all necessary components of at least one signal transduction system.",
                 "The four recombinant proteins are Gi alpha 1, 2, 3 and Go alpha; this gene was not among them."),
        "Gq/11": (N, "The recombinant proteins restore inhibition of Ca2+ currents in pertussis toxin-treated dorsal root ganglion neurons in response to neuropeptide Y and bradykinin, indicating that the proteins can interact functionally with all necessary components of at least one signal transduction system.",
                  "The abstract concerns recombinant Gi and Go alpha subunits only; nothing on Gq/11."),
        "Gs": (N, "Despite these results, high concentrations of activated Gi alpha proteins are without effect on adenylyl cyclase activity, either in the presence or absence of forskolin or Gs alpha, the G protein that activates adenylyl cyclase.",
               "The one occurrence of Gs alpha in the abstract is about the recombinant Gi proteins' lack of effect on adenylyl cyclase, not about a bradykinin receptor coupling to Gs (a sentence a keyword sweep would misattribute). Full text not obtained (Consensus holds no text)."),
    },
    gene={g: (S, "The two different receptors function with different arrays of G proteins to mediate their responses, since all four G proteins restored responses to bradykinin, while Gi alpha 2 was inactive with neuropeptide Y.",
              "The four are 'Gi alpha 1, Gi alpha 2, Gi alpha 3, and Go alpha', each purified after expression in E. coli and restoring the bradykinin response in toxin-treated neurons.")
          for g in ("GNAI1", "GNAI2", "GNAI3", "GNAO1")})
GOHLA_WHERE = ("full text, first 38,838 of 48,386 characters (through the Discussion and figure legends; the tail not fetched), read by sentence search "
               "(Consensus connector get_full_text, DOI 10.1074/jbc.274.25.17901, saved batch7_pages/gohla1999.txt; 27 Nov 2026); abstract on PubMed")
P["BDKRB2"]["10364236"] = dict(
    cite="Gohla et al. 1999, J Biol Chem 274:17901, doi 10.1074/jbc.274.25.17901.",
    where=GOHLA_WHERE, held="full text", system="heterologous",
    species="human B2 receptor cDNA ('the human bradykinin B2 receptor was carried by pcDNA1') microinjected into mouse embryonic fibroblasts, wild-type and G alpha q/G alpha 11-deficient",
    density="not measured; 'the tested receptors were functionally expressed at densities comparable to each other and to those of endogenous thrombin and LPA receptors' (Results, inferred from calcium responses)",
    ptx=True,
    fam={
        "Gq/11": (F, "Thus, the G alpha q/G alpha 11-deficient, PTX-treated fibroblasts did not respond to various receptor agonists with measurable, PLC-mediated elevation of [Ca2+]i.",
                  "Results. The knock-out is of G alpha q and G alpha 11 only; nothing resolves this gene. The abstract calls B2 one of 'many Gq/G11-coupled receptors'."),
        "Gi/o": (F, "Similarly, the agonist-dependent activation of ET A, ET B, AT 1A, and B2 receptors that were heterologously expressed by intranuclear microinjection of respective cDNAs induced partially PTX-sensitive calcium responses.",
                 "Results. In G alpha q/G alpha 11-deficient cells the B2 response was 'a slight increase in the intracellular calcium concentration that was completely PTX-sensitive (Fig. 1B)'. Toxin-level only; no Gi/o member identified."),
        "Gs": (N, "Lysophosphatidic acid, B2, and 5-HT2C receptor-mediated stress fiber formation was dependent on G alpha 13 and involved epidermal growth factor (EGF) receptors, whereas thrombin, ET A, and V 1A receptors induced stress fiber accumulation via G alpha 12 in an EGF receptor-independent manner.",
               "Abstract. In the 80% of the full text read, the only cyclic AMP assay is a carbachol control in HEK 293 cells; nothing on B2 and Gs. What the paper adds for B2 is G alpha 13, a family the table holds no BDKRB2 row for."),
    },
    gene={g: (S, "Thus, the G alpha q/G alpha 11-deficient, PTX-treated fibroblasts did not respond to various receptor agonists with measurable, PLC-mediated elevation of [Ca2+]i.",
              "Results. Gene-level by knock-out, for G alpha q and G alpha 11 jointly (double-deficient cells; the two are not separated): in those cells the B2 calcium response fell to 'a slight increase ... that was completely PTX-sensitive'.")
          for g in ("GNAQ", "GNA11")})

# ---------------------------------------------------------------- CASR
P["CASR"]["9556057"] = dict(
    cite="Chang et al. 1998, J Bone Miner Res 13:570, doi 10.1359/jbmr.1998.13.4.570.",
    where=AB, held="abstract", system="heterologous",
    species="bovine parathyroid CaR in Xenopus oocytes, HEK 293 (stable) and COS 7 (transient) cells", density=NS,
    fam={
        "Gq/11": (F, "These results indicate that the activation of the recombinant CaR by extracellular Ca2+ can couple negatively to adenylate cyclase but positively to phospholipase C (PLC), the latter at physiological [Ca2+]o.",
                  "Effector-level only (inositol phosphate accumulation, 45Ca efflux); no G protein named, no toxin."),
        "Gi/o": (F, "In HEK 293 cells stably expressing CaR cDNA, there were significant reductions in cAMP content when adding high Ca2+, Mg2+, Gd3+, or the CaR modulator NPS R-467.",
                 "Effector-level only (fall in cyclic AMP); no pertussis toxin and no G protein in the abstract. GtoPdb's own comment on this receptor: 'In some cases, inhibition of adenylate cyclase appears to be indirect, occurring by a calcium sensing receptor-mediated increase in the cytosolic calcium concentration, which then inhibits a calcium-sensitive isoform of adenylate cyclase'."),
        "G12/13": (N, "These results indicate that the activation of the recombinant CaR by extracellular Ca2+ can couple negatively to adenylate cyclase but positively to phospholipase C (PLC), the latter at physiological [Ca2+]o.",
                   "The abstract reports cyclase and phospholipase C coupling only; nothing on G12/13, Rho or phospholipase D."),
    })
P["CASR"]["3755106"] = dict(
    cite="Nemeth & Scarpa 1986, FEBS Lett 203:15, doi 10.1016/0014-5793(86)81427-2.",
    where=AB, held="abstract", system="native", species="bovine (dissociated parathyroid cells); written before the receptor was cloned, no receptor named",
    density=NS,
    fam={
        "Gq/11": (F, "Cytosolic Ca2+ transients arose from the mobilization of cellular Ca2+ and could be evoked by a variety of divalent cations.",
                  "WEAK. Effector-level at one remove: mobilisation of cellular Ca2+ by extracellular divalent cations; no phospholipase C measurement, no G protein and no receptor in the abstract (the paper predates the cloning of CaSR)."),
        "Gi/o": (N, "Cytosolic Ca2+ transients arose from the mobilization of cellular Ca2+ and could be evoked by a variety of divalent cations.",
                 "The abstract reports cytosolic Ca2+ and secretion only; nothing on cyclase, toxin or Gi/o."),
        "G12/13": (N, "Cytosolic Ca2+ transients arose from the mobilization of cellular Ca2+ and could be evoked by a variety of divalent cations.",
                   "The abstract reports cytosolic Ca2+ and secretion only; nothing on G12/13."),
    })
P["CASR"]["9144337"] = dict(
    cite="Kifor et al. 1997, J Bone Miner Res 12:715, doi 10.1359/jbmr.1997.12.5.715.",
    where=AB, held="abstract", system="both",
    species="bovine parathyroid cells (native) and CaR-transfected HEK293 cells (species of the transfected receptor not stated in the abstract)",
    density="not stated ('parathyroid cells cultured for 4 days, in which expression of the CaR decreases by 80% or more', relative only)",
    fam={
        "Gq/11": (F, "Elevated Ca2+(o) increased the formation of IPs in parathyroid cells as well in HEK-CaR but not in HEK-WT cells.",
                  "Effector-level only (inositol phosphates); 'The ... CaR is a G protein-coupled receptor that activates phospholipase C (PLC)'. No G protein named."),
        "Gi/o": (N, "Thus, the CaR activates, directly or indirectly, at least three phospholipases in bovine parathyroid and CaR-transfected HEK293 cells, providing for coordinate, receptor-mediated regulation of multiple signal transduction pathways in parathyroid and presumably other CaR-expressing cells.",
                 "The abstract concerns phospholipases C, A2 and D; nothing on cyclase inhibition, toxin or Gi/o."),
        "G12/13": (N, "Moreover, high Ca2+(o)-stimulated PLD activity was abolished following down-regulation of PKC by overnight phorbol myristate acetate (PMA) pretreatment, suggesting that CaR-mediated activation of PLD depends largely upon stimulation of PKC.",
                   "This paper reports phospholipase D activation and attributes it to protein kinase C, that is downstream of phospholipase C, not to G12/13; neither G12/13 nor Rho appears in the abstract. (Huang et al. 2004, PMID 12954603, later reports the opposite mechanism in MDCK cells: PLD through G alpha 12/13 with protein kinase C 'excluded'.)"),
    })
P["CASR"]["2462488"] = dict(
    cite="Chen et al. 1989, Endocrinology 124:233, doi 10.1210/endo-124-1-233.",
    where=AB, held="abstract", system="native",
    species="bovine (cultured parathyroid cells); written before the receptor was cloned ('a receptor-like mechanism')",
    density=NS, ptx=True,
    fam={
        "Gi/o": (F, "Instead, the present data suggest that extracellular divalent cations modulate the formation of cellular cAMP in parathyroid cells by a process involving a pertussis toxin-sensitive guanine nucleotide regulatory protein, presumably inhibition of adenylate cyclase by Gi via a receptor-like mechanism.",
                 "Toxin-level: 'Pertussis toxin (0.5 microgram/ml) totally blocks the inhibitory effects of Ca2+ and Mg2+ on cAMP content'; two toxin substrates 'with mol wt of 40K and 41K', not identified. The abstract also excludes the indirect route through cytosolic Ca2+ ('ionomycin had no significant effect on cellular cAMP levels')."),
        "Gq/11": (N, "Instead, the present data suggest that extracellular divalent cations modulate the formation of cellular cAMP in parathyroid cells by a process involving a pertussis toxin-sensitive guanine nucleotide regulatory protein, presumably inhibition of adenylate cyclase by Gi via a receptor-like mechanism.",
                  "The abstract's finding is toxin-sensitive inhibition of cyclic AMP (Gi); nothing on Gq/11 or phospholipase C."),
        "G12/13": (N, "Instead, the present data suggest that extracellular divalent cations modulate the formation of cellular cAMP in parathyroid cells by a process involving a pertussis toxin-sensitive guanine nucleotide regulatory protein, presumably inhibition of adenylate cyclase by Gi via a receptor-like mechanism.",
                   "The abstract's finding is toxin-sensitive inhibition of cyclic AMP (Gi); nothing on G12/13."),
    })
P["CASR"]["12954603"] = dict(
    cite="Huang et al. 2004, Am J Physiol Cell Physiol 286:C22, doi 10.1152/ajpcell.00229.2003.",
    where=AB, held="abstract", system="heterologous",
    species="Madin-Darby canine kidney (MDCK) cell lines stably overexpressing wild-type CaR; species of the CaR not stated in the abstract",
    density="not stated ('stably overexpress')",
    fam={
        "G12/13": (F, "These findings demonstrate that the CaR couples to Galpha12/13 to regulate PLD via a Rho-dependent mechanism and does so independently of Galphai and Galphaq.",
                   "By a p115RhoGEF RGS-domain construct, which does not separate G alpha 12 from G alpha 13: 'Overexpression of p115RhoGEF-RGS ... inhibited extracellular Ca2+-stimulated PLD activity'. Overexpressed receptor; no density. Abstract only (Consensus: blocked)."),
        "Gi/o": (N, "The Ca2+-sensing receptor (CaR) couples to multiple G proteins involved in distinct signaling pathways: Galphai to inhibit the activity of adenylyl cyclase and activate ERK, Galphaq to stimulate phospholipase C and phospholipase A2, and Gbetagamma to stimulate phosphatidylinositol 3-kinase.",
                 "The quoted sentence is the abstract's opening statement of others' findings, not a result of this paper. Its own result for Gi is that it is NOT involved in the response studied: 'pretreatment of cells with pertussis toxin and overexpression of RGS4 were without effect'."),
        "Gq/11": (N, "The Ca2+-sensing receptor (CaR) couples to multiple G proteins involved in distinct signaling pathways: Galphai to inhibit the activity of adenylyl cyclase and activate ERK, Galphaq to stimulate phospholipase C and phospholipase A2, and Gbetagamma to stimulate phosphatidylinositol 3-kinase.",
                  "The quoted sentence is the abstract's opening statement of others' findings, not a result of this paper. Its own result for Gq is that it is NOT involved in the response studied: 'overexpression of RGS4 [was] without effect'."),
    })

# ---------------------------------------------------------------- CYSLTR1
P["CYSLTR1"]["10391245"] = dict(
    cite="Lynch et al. 1999, Nature 399:789, doi 10.1038/21658.",
    where=AB, held="abstract", system="heterologous", species="cloned human CysLT1 receptor (MeSH: COS cells, Xenopus laevis, transfection)",
    density=NS,
    fam={
        "Gq/11": (F, "We describe the functional activation (calcium mobilization) of this receptor by LTD4 and LTC4, and competition for radiolabelled LTD4 binding to this receptor by the cysteinyl leukotrienes and three structurally distinct classes of CysLT1-receptor antagonists.",
                  "Effector-level at one remove (calcium mobilisation); the abstract names no G protein, no phospholipase C and no toxin."),
        "Gi/o": (N, "We describe the functional activation (calcium mobilization) of this receptor by LTD4 and LTC4, and competition for radiolabelled LTD4 binding to this receptor by the cysteinyl leukotrienes and three structurally distinct classes of CysLT1-receptor antagonists.",
                 "The only signalling result in the abstract is calcium mobilisation; nothing on Gi/o, toxin or cyclase. GtoPdb cites this paper for Gq/G11 only; its Gi/Go references are PMIDs 14518564, 1964390 and 2174431, none in the table. Abstract only (Nature; not attempted through doi.org because of the reader's redirect defect)."),
    })
P["CYSLTR1"]["10462554"] = dict(
    cite="Sarau et al. 1999, Mol Pharmacol 56:657, doi 10.1124/mol.56.3.657.",
    where=AB, held="abstract", system="heterologous", species="human CysLT receptor in HEK-293 cells", density=NS,
    fam={
        "Gq/11": (F, "LTD(4)-induced calcium mobilization in HEK-293 cells expressing the CysLT receptor was not affected by pertussis toxin, and the signal appears to be the result of the release from intracellular stores.",
                  "Effector-level (toxin-insensitive release of Ca2+ from stores); no G protein named."),
        "Gi/o": (N, "LTD(4)-induced calcium mobilization in HEK-293 cells expressing the CysLT receptor was not affected by pertussis toxin, and the signal appears to be the result of the release from intracellular stores.",
                 "An explicit NEGATIVE for Gi/o: the response 'was not affected by pertussis toxin'. GtoPdb cites this paper for Gq/G11 only. Abstract only (Consensus: blocked)."),
    })

# ---------------------------------------------------------------- FZD1
P["FZD1"]["10557084"] = dict(
    cite="Gazit et al. 1999, Oncogene 18:5959, doi 10.1038/sj.onc.1202985.",
    where=AB, held="abstract", system="heterologous", species="human frizzled 1 (transfection; cell line not named in the abstract)", density=NS,
    fam={f: (N, "Hfz1 was shown to couple to Wnt signal transduction pathways by its ability to enhance Wnt induced TCF dependent transcription in both autocrine and paracrine modes.",
             "The abstract's signalling result is Wnt-induced TCF-dependent transcription; no G protein, toxin or second messenger appears in it. GtoPdb cites this paper only for the mechanism it leaves WITHOUT a transducer ('FZD/beta-catenin signalling'), not for its Gi/Go and Gq/G11 mechanism. Abstract only (Oncogene, nature.com).")
         for f in ("Gq/11", "Gi/o")})
P["FZD1"]["15923619"] = dict(
    cite="Wang et al. 2005, Mol Cell Biol 25:5022, doi 10.1128/MCB.25.12.5022-5030.2005, PMC1140585.",
    where="full text, whole (36,440 characters), read by sentence search (Consensus connector get_full_text, saved batch7_pages/wang2005.txt; 27 Nov 2026); abstract on PubMed; the PMC page answered a human check and was not read",
    held="full text", system="heterologous", species="mouse Fzd1 and Fzd10 with Wnt7b and LRP5 in transfected 293 and PAC-1 cells", density=NS,
    fam={f: (N, "Biochemical analysis demonstrates that Wnt7b can bind to Fzd1 and -10 on the cell surface and cooperatively activate canonical Wnt signaling with these receptors in the presence of LRP5.",
             "Abstract. A search of the whole text for G protein, G alpha, heterotrimeric, pertussis, Gq and Go returns nothing: the paper is Wnt7b-Fzd-LRP5 canonical signalling plus a negative JNK reporter result. GtoPdb cites it only for the transducer-less mechanism.")
         for f in ("Gq/11", "Gi/o")})
GAO6_WHERE = ("full text, whole (39,972 characters), read by sentence search (Consensus connector get_full_text, DOI 10.1074/jbc.M601112200, "
              "saved batch7_pages/gao2006.txt; 27 Nov 2026); abstract on PubMed")
GAO6_NOTE = ("Results, 'Heterotrimeric G Proteins Mediate Wnt Activation of CK2'. The G-protein experiments were run on a beta2-adrenergic receptor/rat Frizzled-1 CHIMERA stimulated with isoproterenol, not on full-length Frizzled-1 with Wnt ('F9 clones expressing beta2AR/Rfz1 chimera were treated with antisense ODN targeting G alpha q, G alpha o, or G alpha i2'). A functional requirement (toxin, knock-down, constitutively active mutants), not a direct receptor-G protein assay. Untransfected F9 cells do not respond.")
P["FZD1"]["16672224"] = dict(
    cite="Gao & Wang 2006, J Biol Chem 281:18394, doi 10.1074/jbc.M601112200.",
    where=GAO6_WHERE, held="full text", system="heterologous",
    species="rat Frizzled-1, and a beta2-adrenergic receptor/rat Frizzled-1 chimera, stably expressed in mouse F9 teratocarcinoma cells",
    density="not stated ('The ability to quantify chimeric receptor expression' is mentioned; no figure given)", ptx=True,
    fam={
        "Gq/11": (F, "These results demonstrate that Wnt activation of CK2 is mediated by G alpha q and G alpha o.",
                  GAO6_NOTE + " Only G alpha q and G alpha 11 of this family were tested; this gene was not."),
        "Gi/o": (F, "The result indicated that activation of one or more members of the pertussis toxin-sensitive G i family (G alpha i1-3, G alpha o, G alpha t1,2) of G proteins was necessary for CK2 activation.",
                 GAO6_NOTE + " Of this family only G alpha o and G alpha i2 were tested by knock-down; this gene was not."),
    },
    gene={
        "GNAQ": (S, "KD of G alpha q or G alpha o, but not G alpha i2, blocks not only CK2 activation but also the Lef/Tcf reporter gene response to stimulation (Fig. 4B).", GAO6_NOTE),
        "GNAO1": (S, "KD of G alpha q or G alpha o, but not G alpha i2, blocks not only CK2 activation but also the Lef/Tcf reporter gene response to stimulation (Fig. 4B).", GAO6_NOTE),
        "GNA11": (N, "Expression of constitutively active Q209L G alpha 11, in sharp contrast to expression of the G alpha q and G alpha o mutants, had no such effect on CK2 activity.",
                  "A gene-level NEGATIVE for G alpha 11 in the paper that supports G alpha q: 'Expression of Q209L G alpha q or Q205L G alpha o, but not Q209L G alpha 11, constitutively activated not only CK2 but also Lef/Tcf-dependent transcription'. " + GAO6_NOTE),
        "GNAI2": (N, "KD of G alpha q or G alpha o, but not G alpha i2, blocks not only CK2 activation but also the Lef/Tcf reporter gene response to stimulation (Fig. 4B).",
                  "A gene-level NEGATIVE for G alpha i2: its knock-down, shown effective by immunoblot, left the response intact. " + GAO6_NOTE),
    })
GAO7_WHERE = ("full text, first 39,852 of 66,713 characters (through most of the Results; later Results, Discussion and references not fetched), read by sentence search "
              "(Consensus connector get_full_text, DOI 10.1074/jbc.M702106200, saved batch7_pages/gao2007.txt; 27 Nov 2026); abstract on PubMed")
GAO7_NOTE = ("Results, 'G alpha q Mediates the Increase in Intracellular IP5 in Response to Wnt3a Stimulation'. Full-length rat Frizzled-1 with purified Wnt3a (not the chimera of the 2006 paper). Functional requirement by siRNA and constitutively active mutants, not a direct receptor-G protein assay.")
P["FZD1"]["17595165"] = dict(
    cite="Gao & Wang 2007, J Biol Chem 282:26490, doi 10.1074/jbc.M702106200.",
    where=GAO7_WHERE, held="full text", system="heterologous",
    species="rat Frizzled-1 stably expressed in mouse F9 embryonal teratocarcinoma cells",
    density="not stated in the part read",
    fam={
        "Gq/11": (F, "Knockdown of G alpha q abolishes the ability of Wnt3a to accumulate IP5 in the Fz1-expressing cells.",
                  GAO7_NOTE + " Only G alpha q and G alpha 11 of this family were tested; this gene was not."),
        "Gi/o": (F, "Knockdown of G alpha o, to a lesser extent than the knockdown of G alpha q, also suppresses the ability of Wnt3a to stimulate IP5 accumulation.",
                 GAO7_NOTE + " Of this family only G alpha o was tested in the part read; this gene was not. No pertussis toxin experiment in the part read."),
    },
    gene={
        "GNAQ": (S, "Knockdown of G alpha q abolishes the ability of Wnt3a to accumulate IP5 in the Fz1-expressing cells.",
                 GAO7_NOTE + " Also 'Knockdown of G alpha q, in contrast, virtually abolishes the ability of these cells to activate the canonical Wnt pathway in response to purified Wnt3a.'"),
        "GNAO1": (S, "Knockdown of G alpha o, to a lesser extent than the knockdown of G alpha q, also suppresses the ability of Wnt3a to stimulate IP5 accumulation.", GAO7_NOTE),
        "GNA11": (N, "Knockdown of G alpha 11, in contrast, has no effect on Wnt3a to stimulate the IP5 response.",
                  "A second gene-level NEGATIVE for G alpha 11: 'siRNA treatments of the cells with the control siRNA or siRNA targeting G alpha 11 have no influence on the ability of the cells to activate Lef/Tcf-sensitive transcription in response to Wnt3a' and 'Expression of the Q209L CA mutant of G alpha 11, in contrast, yields no change in the ambient levels of either IP3 or IP5 (Fig. 2D)'. " + GAO7_NOTE),
    })

# ---------------------------------------------------------------- HTR2C
P["HTR2C"]["8809227"] = dict(
    cite="Lucaites et al. 1996, Life Sci 59:1081, doi 10.1016/0024-3205(96)00423-7.",
    where=AB, held="abstract", system="heterologous",
    species="5-HT2C receptor in stably transformed AV12 cells; species of the receptor not stated in the abstract",
    density="12 pmol/mg membrane protein for the coupling to cyclase inhibition ('high density'); at 'low density' (no figure in the abstract) the inhibition is absent and cyclic AMP is potentiated instead",
    ptx=True,
    fam={
        "Gq/11": (F, "Preincubation of cells with PTX showed that the G protein coupling of the 5-HT2C receptor to phospholipase C is PTX insensitive, while the G protein coupling to inhibition of adenylyl cyclase is PTX sensitive, even to concentrations as low as 20 ng/ml of PTX.",
                  "Toxin-insensitive phospholipase C (IP3 production); no G protein identified."),
        "Gi/o": (F, "Within the 5-HT2 subfamily, only the 5-HT2C receptor also coupled to inhibition of forskolin-stimulated cAMP production when expressed at high density (12 pmol/mg membrane protein) in stably transformed AV12 cells.",
                 "The ONLY table citation for this family, and the one GtoPdb cites for it. Toxin-level; no Gi/o member identified. The coupling is density-dependent by the authors' own account: 'When expressed at low density the 5-HT2C receptor potentiated forskolin-stimulated cAMP production by 2 fold while still maintaining its ability to enhance PI hydrolysis' and 'influenced by receptor density' - the case Zhu et al. 1994's caution describes. Abstract only (Consensus: blocked)."),
    })
P["HTR2C"]["11976386"] = dict(
    cite="Day et al. 2002, J Neurophysiol 87:2490, doi 10.1152/jn.00843.2001.",
    where=AB, held="abstract", system="native",
    species="rat (acutely isolated layer V-VI prefrontal pyramidal neurons); also neurons from Ca(v)1.3 knockout mice",
    density=NS,
    fam={
        "Gq/11": (F, "These findings argue that 5-HT(2) receptors couple through G(alphaq) proteins to trigger a phospholipase Cbeta/inositol trisphosphate signaling cascade resulting in the mobilization of intracellular Ca(2+), activation of calcineurin, and inhibition of Ca(v)1.2 L-type Ca(2+) currents.",
                  "G alpha q is named ('blocked by disruption of G(alphaq) signaling'), but the RECEPTOR is not resolved: the result is for '5-HT(2)-class receptors', and 'The vast majority (>80%) of these neurons had detectable levels of 5-HT(2A) or 5-HT(2C) receptor mRNA'. So the abstract does not assign the coupling to 5-HT2C over 5-HT2A; for that reason this is recorded at family level even on the GNAQ row. Abstract only (Consensus: blocked)."),
        "Gi/o": (N, "These findings argue that 5-HT(2) receptors couple through G(alphaq) proteins to trigger a phospholipase Cbeta/inositol trisphosphate signaling cascade resulting in the mobilization of intracellular Ca(2+), activation of calcineurin, and inhibition of Ca(v)1.2 L-type Ca(2+) currents.",
                 "The abstract reports G alpha q coupling of 5-HT2-class receptors only; nothing on Gi/o. GtoPdb cites this paper for Gq/G11 only."),
    })
P["HTR2C"]["2940597"] = dict(
    cite="Conn et al. 1986, Proc Natl Acad Sci USA 83:4086, doi 10.1073/pnas.83.11.4086, PMC323671.",
    where=AB + "; the PMC page (read_public_page.py, saved batch7_pages/a2e7434dccff9c29.html) is a scan holding the abstract and reference list only",
    held="abstract", system="native", species="rat (choroid plexus); the receptor is the '5-HT1C site', today's 5-HT2C", density=NS,
    fam={
        "Gq/11": (F, "These data suggest that the 5-HT1C site in choroid plexus is a functional receptor that utilizes phosphatidylinositol turnover as its biochemical effector system.",
                  "Effector-level only (phosphatidylinositol turnover); no G protein named."),
        "Gi/o": (N, "These data suggest that the 5-HT1C site in choroid plexus is a functional receptor that utilizes phosphatidylinositol turnover as its biochemical effector system.",
                 "The abstract reports phosphatidylinositol turnover only; nothing on Gi/o or cyclase. GtoPdb cites this paper for Gq/G11 only."),
    })

# ---------------------------------------------------------------- HTR5A
P["HTR5A"]["9720796"] = dict(
    cite="Hurley et al. 1998, Br J Pharmacol 124:1238, doi 10.1038/sj.bjp.0701928, PMC1565485.",
    where="full text, whole (24,318 characters), read by sentence search (Consensus connector get_full_text, saved batch7_pages/hurley1998.txt; 27 Nov 2026); abstract on PubMed; the PMC page answered a human check and was not read",
    held="full text", system="heterologous", species="human 5-HT5A receptor stably expressed in HEK-293 cells",
    density="2.1 +/- 0.5 pmol receptor/mg membrane protein (Bmax, Results)",
    fam={
        "Gi/o": (F, "A dose-dependent inhibition of cyclic AMP accumulation was observed in the recombinant Human 5-HT5A receptor cell line, suggesting a functional coupling to a G alpha i, G-protein in the HEK-293 cell line.",
                 "Abstract. [35S]GTP gamma S binding and cyclic AMP inhibition; no pertussis toxin used; no Gi/o member identified. The authors: 'the data suggest coupling to these G-proteins may be weak' (Discussion)."),
        "Gq/11": (N, "A dose-dependent inhibition of cyclic AMP accumulation was observed in the recombinant Human 5-HT5A receptor cell line, suggesting a functional coupling to a G alpha i, G-protein in the HEK-293 cell line.",
                  "Full text read: no calcium, inositol phosphate or phospholipase C measurement, and 'Gq' does not occur in it. GtoPdb cites this paper for Gi/Go only; its Gq/G11 reference is Noda et al. 2003 (PMID 12558985, not in the table)."),
    })
P["HTR5A"]["9865521"] = dict(
    cite="Francken et al. 1998, Eur J Pharmacol 361:299, doi 10.1016/s0014-2999(98)00744-4.",
    where=AB, held="abstract", system="heterologous", species="human 5-ht5A receptor stably transfected in HEK 293 cells", density=NS, ptx=True,
    fam={
        "Gi/o": (F, "Guanylyl-imidodiphosphate addition and pertussis toxin pre-treatment abolished high-affinity binding, indicating coupling to G proteins of the Gi/Go family.",
                 "Toxin-level ('5-Hydroxytryptamine stimulated guanosine-5'[gamma-35S]thiotriphosphate binding to 130% over basal and this effect was completely abolished by pertussis toxin'); no Gi/o member identified."),
        "Gq/11": (N, "5-Hydroxytryptamine consistently inhibited forskolin-induced cyclic adenosine monophosphate formation by 25% in h5-ht5A-HEK 293 cells; no effect was detected on basal cyclic adenosine monophosphate levels, on intracellular Ca2+ concentration or arachidonic acid release.",
                  "An explicit NEGATIVE for the Gq/11 effector: 'no effect was detected ... on intracellular Ca2+ concentration'. GtoPdb cites this paper for Gi/Go only. Abstract only (Consensus: blocked)."),
    })

# ---------------------------------------------------------------- HTR6
P["HTR6"]["12860470"] = dict(
    cite="Zhang et al. 2003, Eur J Pharmacol 472:33, doi 10.1016/s0014-2999(03)01855-7.",
    where=AB, held="abstract", system="heterologous",
    species="5-HT6 receptor transiently transfected in human embryonic kidney (HEK) cells; species of the receptor not stated in the abstract (MeSH: Humans)",
    density=NS,
    fam={
        "Gs": (F, "Moreover, the equivalent coupling efficiency, as indexed by agonist potency, observed using this system compared with the native coupling assay to cAMP suggests that the C-terminal five amino acids of G(alphas) are the major determinant for the receptor/G-protein interaction of the 5-HT(6) receptor subtype.",
               "Stimulation of cyclic AMP accumulation ('the native coupling assay to cAMP') and recognition of the G alpha s C-terminal tail on a chimera; the tail does not separate GNAS from GNAL, and no native G alpha s is identified directly."),
        "Gq/11": (N, "Using a transient transfection assay in human embryonic kidney (HEK) cells, Ca(2+) signaling in response to serotonin (5-HT) was facilitated by co-transfection of the 5-HT(6) receptor with the G(alphaq)/G(alphas) chimera, but not with the 5-HT(6) receptor alone or with a similar chimera incorporating the C-terminal five amino acids of G(alphai3).",
                  "The ONLY citation on this row, and it reports the opposite of the row: no Ca2+ signal 'with the 5-HT(6) receptor alone'. The calcium readout exists only through 'a chimeric G-protein, comprising of G(alphaq) with the C-terminal five amino acids from G(alphas)' (title: 'using an enabling chimeric G-protein'), i.e. an engineered G alpha q made to be recognised as G alpha s; it is an assay device, not Gq/11 coupling. GtoPdb cites this same paper for its secondary Gq/G11 mechanism. Abstract only (Consensus: blocked)."),
    })

# ---------------------------------------------------------------- OPRK1
OPRK_G12 = "None of the eight table citations, and none of GtoPdb's six references for its secondary 'Gi/Go family, G12/G13 family' mechanism (PMIDs 8863832, 7494457, 9572309, 7875310, 10646507, 15070904: Gi2/Go, Gi1, G16, Gz, G beta-gamma, and NHERF-1 independent of Gi/Go, by their abstracts), reports G12 or G13."
def oprk(pmid, cite, where, held, system, species, density, gi_v, gi_q, gi_note, g12_note, ptx=False):
    P["OPRK1"][pmid] = dict(cite=cite, where=where, held=held, system=system, species=species, density=density, ptx=ptx,
                            fam={"Gi/o": (gi_v, gi_q, gi_note), "G12/13": (N, gi_q, g12_note + " " + OPRK_G12)})
oprk("7700253", "Henry et al. 1995, Mol Pharmacol 47:551 (no DOI in PubMed).", AB, "abstract", "heterologous",
     "rat kappa-opioid receptor cRNA with GIRK1 cRNA in Xenopus oocytes", NS, F,
     "Coinjection of kappa receptor cRNA with cRNA coding for a G protein-linked, inwardly rectifying, K+ channel (GIRK1, or KGA) resulted in oocytes that responded to the kappa agonist U-69593 by activating a large (1.0-1.5-microA) K+ current.",
     "Channel-only readout (GIRK activation); no toxin, no G alpha named in the abstract.",
     "The abstract reports GIRK channel activation only; nothing on G12/13 or Rho.")
oprk("7700508", "Tallent et al. 1994, Neuroscience 63:1033, doi 10.1016/0306-4522(94)90570-3.", AB + " (the record's abstract is truncated at 250 words)", "abstract", "heterologous",
     "mouse kappa opioid receptor cDNA stably expressed in undifferentiated PC-12 cells (rat)", NS, F,
     "Further, the kappa agonist U-50,488 is able to inhibit an N-type calcium current in a pertussis toxin sensitive manner; this inhibition is blocked by the kappa-selective antagonist norbinaltorphimine.",
     "Toxin-level, plus inhibition of cyclic AMP accumulation; no Gi/o member identified.",
     "The abstract reports toxin-sensitive (Gi/o) coupling only; nothing on G12/13.", ptx=True)
oprk("8103800", "Lawrence & Bidlack 1993, J Pharmacol Exp Ther 266:1678 (no DOI in PubMed).", AB, "abstract", "native",
     "mouse (R1.1 thymoma cell line, endogenous kappa receptor)", NS, F,
     "These results suggest that a PTX-sensitive inhibitory guanine nucleotide-binding protein mediates the link between the thymoma kappa opioid receptor and adenylyl cyclase.",
     "Toxin-level: cyclase inhibition 'completely blocked' by pertussis toxin, which labelled 'a 41-kDa protein'; no Gi/o member identified.",
     "The abstract reports toxin-sensitive (Gi/o) coupling only; nothing on G12/13.", ptx=True)
oprk("2828959", "Attali & Vogel 1986, NIDA Res Monogr 75:141 (no DOI).", AB, "abstract", "native",
     "rat (spinal cord P2 membranes; spinal cord-dorsal root ganglion cocultures)", NS, F,
     "These data suggest that in spinal cord, opiate receptors of the K type are negatively coupled to adenylate cyclase and the induction of tolerance produced by K agonists is related to alterations of post-receptor regulatory components.",
     "Effector-level only (cyclase inhibition, which 'required the presence of GTP plus Na+ as well as Ca2+ ions'); no toxin, no G protein named.",
     "The abstract reports inhibition of adenylate cyclase only; nothing on G12/13.")
oprk("8381004", "Konkoy & Childers 1993, Biochem Pharmacol 45:207, doi 10.1016/0006-2952(93)90394-c.", AB, "abstract", "native",
     "guinea pig (brain membranes, eleven regions)", "not stated as a figure in the abstract ('cortex exhibited a high density of kappa 1 sites')", F,
     "Reaction of cerebellar kappa receptors with beta-chlornaltrexamine (beta-CNA) blocked both kappa 1 binding and kappa 1-inhibited adenylyl cyclase.",
     "Effector-level only (kappa1-inhibited adenylyl cyclase); no toxin, no G protein named.",
     "The abstract reports inhibition of adenylyl cyclase only; nothing on G12/13.")
oprk("2906610", "Schoffelmeer et al. 1988, Eur J Pharmacol 154:169, doi 10.1016/0014-2999(88)90094-5.", AB, "abstract", "native",
     "rat (superfused brain slices)", NS, N,
     "On the other hand, the D-1 DA receptor-stimulated cyclic AMP efflux from striatal slices appeared to be inhibited by activation of mu as well as of delta receptors.",
     "The adenylate cyclase result of this paper is about MU and DELTA receptors, not kappa (the sentence a keyword sweep on the title would misattribute). For the kappa receptor the abstract reports only presynaptic inhibition of [3H]dopamine release, with no cyclase, toxin or G protein. GtoPdb lists the paper among kappa's Gi/Go references.",
     "For kappa the abstract reports inhibition of dopamine release only; nothing on G12/13.")
oprk("7902584", "Grudt & Williams 1993, Proc Natl Acad Sci USA 90:11429, doi 10.1073/pnas.90.23.11429, PMC47996.",
     AB + "; the PMC page answered a human check, Europe PMC was unavailable (HTTP 500, twice) and Consensus holds no text", "abstract", "native",
     "guinea pig (substantia gelatinosa neurons in a brain slice)", NS, F,
     "The hyperpolarization caused by U69593 was mediated by a potassium conductance as determined with voltage clamp experiments.",
     "Channel-only readout (increase in potassium conductance); no toxin, no G protein named in the abstract.",
     "The abstract reports a potassium conductance only; nothing on G12/13.")
oprk("7931552", "Moises et al. 1994, J Neurosci 14:5903, doi 10.1523/JNEUROSCI.14-10-05903.1994, PMC6577010.",
     "full text, first 38,875 of 82,667 characters (abstract, Introduction, Methods, first Results), read whole as returned inline by the Consensus connector get_full_text and not saved to disk (27 Nov 2026); the rest of the Results and the Discussion not fetched; abstract on PubMed; the PMC page answered a human check",
     "full text", "native", "rat (acutely dissociated dorsal root ganglion neurons, 21-30 days old)", NS, F,
     "Agonists selective for either mu- (Tyr-Pro-NMePhe-D-Pro-NH2, PLO17) or kappa-opioid receptors (dynorphin A, U69,593) inhibited high-threshold calcium currents in a reversible and naloxone-sensitive manner, whereas administration of D-Pen2,5-enkephalin, a delta-selective agonist, was without effect.",
     "Abstract. Channel-only readout (inhibition of high-threshold calcium current, blocked by nor-BNI); in the 47% of the full text read there is no toxin experiment and no G alpha is named, only the general remark that such receptors 'are known to be coupled in an inhibitory manner to calcium channels via G-proteins' (Results). Most of the paper's channel dissection concerns the mu receptor.",
     "In the part read, calcium-channel inhibition only; nothing on G12/13.")

# ---------------------------------------------------------------- P2RY11
P["P2RY11"]["11156592"] = dict(
    cite="Qi et al. 2001, Br J Pharmacol 132:318, doi 10.1038/sj.bjp.0703788, PMC1572546.",
    where=AB + "; full text not obtained (PMC page: human check; PubMed connector: no XML; Europe PMC: timed out twice; Consensus: blocked; publisher: HTTP 403)",
    held="abstract", system="heterologous",
    species="human P2Y11 receptor stably expressed in 1321N1 human astrocytoma cells and Chinese hamster ovary cells",
    density=NS,
    fam={
        "Gq/11": (F, "In 1321N1-hP2Y(11) cells, ATP promoted inositol phosphate (IP) accumulation with low microM potency (EC(50)=8.5+/-0.1 microM), whereas it was 15 fold less potent (130+/-10 microM) in evoking cyclic AMP production.",
                  "Effector-level only (inositol phosphate accumulation); no G protein named in the abstract."),
        "Gs": (F, "We conclude that coupling of hP2Y(11) receptors to adenylyl cyclase in these cell lines is much weaker than coupling to phospholipase C, and that activation of PKC and intracellular Ca(2+) mobilization as consequences of inositol lipid hydrolysis potentiates the capacity of ATP to increase cyclic AMP accumulation in both 1321N1-hP2Y(11) and CHO-hP2Y(11) cells.",
               "WEAK, and the only citation on this row. Effector-level only (cyclic AMP accumulation); Gs is not named in the abstract, and part of the cyclic AMP signal is secondary to phospholipase C: 'down regulation of PKC by chronic treatment with phorbol ester decreased ATP-promoted cyclic AMP accumulation by 60--80%' and 'chelation of intracellular Ca(2+) decreased ATP-promoted cyclic AMP accumulation by approximately 45% in 1321N1-hP2Y(11) cells'. GtoPdb's other Gs reference, Communi et al. 1999 (PMID 10578132, not in the table), is also recombinant human receptor in 1321N1 and CHO-K1 cells."),
    })

# ---------------------------------------------------------------- PROKR2
P["PROKR2"]["15772293"] = dict(
    cite="Chen et al. 2005, Mol Pharmacol 67:2070, doi 10.1124/mol.105.011619.",
    where=AB + "; full text not obtained (no PMC copy; Consensus: blocked; publisher: robots file disallows)",
    held="abstract", system="heterologous",
    species="'PKR-expressing cells' (MeSH: COS cells, humans; GtoPdb's comment: human PKR2 in HEK 293 cells); not stated in the abstract",
    density=NS,
    fam={
        "Gq/11": (F, "However, the PK2beta stimulus of Ca(2+) responses in PKR2-expressing cells is at least 10-fold less potent than that of PK1 or PK2.",
                  "Effector-level at one remove (Ca2+ responses); no G protein identified by this paper in the abstract. GtoPdb's comment on it: 'Coexpression of Gqi5 with the PKR2 receptor increases the PK stimulated Ca2+ response in HEK 293 cells'."),
        "Gs": (F, "In this report, we show that PKs not only stimulate Ca(2+) mobilization but also induce cAMP accumulation in PKR-expressing cells.",
               "WEAK, and the only table citation with anything for Gs. Effector-level only (cyclic AMP accumulation); Gs is not named, and the sentence says 'PKR-expressing cells' without saying whether PKR1, PKR2 or both. Abstract only."),
        "Gi/o": (N, "PKRs have been reported to couple to G(q) and G(i) proteins.",
                 "The quoted sentence restates others' reports ('have been reported') as background; it is not a finding of this paper, whose own results in the abstract are Ca2+ mobilisation and cyclic AMP accumulation. GtoPdb's Gi/Go reference is Lin et al. 2002 (PMID 11751915, not in the table), in which the receptor is not identified. Abstract only."),
    })
P["PROKR2"]["18826963"] = dict(
    cite="Monnier et al. 2009, Hum Mol Genet 18:75, doi 10.1093/hmg/ddn318, PMC3298864.",
    where="full text, whole (37,101 characters), read by sentence search (PMC page PMC3298864, read_public_page.py, saved batch7_pages/d9e0be5e4610f852.html; 27 Nov 2026)",
    held="full text", system="heterologous", species="recombinant murine Prokr2 (HA-tagged) transiently transfected in HEK-293 cells",
    density="not stated as a density (cell-surface amount by ELISA, relative to wild type, arbitrary units)",
    fam={
        "Gq/11": (F, "This indicates that the W178S and P290S mutations not only impair cell surface-targeting of the receptor, but also its ability to activate the Gq protein.",
                  "Results. The readout throughout is 'Intracellular calcium release upon stimulation by PROK2'; Gq is the authors' reading of it, resting on their statement 'PROKR2 is a Gq-coupled receptor that promotes inositol-phosphate production, and intracellular Ca2+ mobilization (17-19)', which cites others. No G alpha identified. Mouse receptor."),
        "Gs": (N, "PROKR2 is a Gq-coupled receptor that promotes inositol-phosphate production, and intracellular Ca2+ mobilization (17-19).",
               "Results. Full text read: neither Gs nor cyclic AMP occurs anywhere in it. GtoPdb cites this paper for Gq/G11 only."),
        "Gi/o": (N, "PROKR2 is a Gq-coupled receptor that promotes inositol-phosphate production, and intracellular Ca2+ mobilization (17-19).",
                 "Results. Full text read: neither Gi nor pertussis toxin occurs anywhere in it. GtoPdb cites this paper for Gq/G11 only."),
    })

# ---------------------------------------------------------------- SMO
P["SMO"]["14723707"] = dict(
    cite="Kasai et al. 2004, Genes Cells 9:49, doi 10.1111/j.1356-9597.2004.00701.x.",
    where=AB + "; full text not obtained (no PMC copy; Consensus: blocked; publisher: HTTP 403)",
    held="abstract", system="not stated",
    species="neuroblastoma cells and reporter assays (cell species not stated in the abstract); rat neural tube for the misexpression experiment",
    density=NS,
    fam={
        "G12/13": (F, "We found that the G12 family of heterotrimeric G proteins and the small GTPase RhoA are involved in Shh/Smo-mediated cellular responses, including stimulation of target gene promoter and inhibition of neurite outgrowth of neuroblastoma cells.",
                   "Family-level ('the G12 family'; 'a G12-specific GTPase-activating protein'); the abstract does not resolve G alpha 12 from G alpha 13, and reports involvement in Smo-mediated responses, not a direct receptor-G protein assay. The other citation on this row, Riobo et al. 2006 (PMID 16885213), reports that Smo 'does not activate members of the G(s), G(q), and G(12) families' - the two citations DISAGREE."),
        "Gi/o": (N, "Among four families of Galpha subunits, Galphai has been thought to be responsible for transducing Shh signalling, while several lines of evidence indicated that other signalling pathways may be involved.",
                 "The quoted sentence is background on others' view ('has been thought'), not a finding of this paper, whose finding is the G12 family. Abstract only."),
    })
P["SMO"]["16885213"] = dict(
    cite="Riobo et al. 2006, Proc Natl Acad Sci USA 103:12607, doi 10.1073/pnas.0600880103, PMC1567926.",
    where=AB + "; full text not obtained (PMC page: human check; PubMed connector: no XML; Europe PMC: HTTP 500 then timed out; Consensus: no text held; publisher: HTTP 403)",
    held="abstract", system="not stated",
    species="'mammalian Smo' (species and expression system not stated in the abstract); Gli activation in fibroblasts (MeSH: NIH 3T3 cells, mice)",
    density=NS, ptx=True,
    fam={
        "Gi/o": (F, "We found that Smo, by virtue of what appears to be constitutive activity, activates all members of the G(i) family but does not activate members of the G(s), G(q), and G(12) families.",
                 "The abstract claims 'all members of the G(i) family' without listing which members were tested, so no single gene can be read off it; recorded at family level until the full text is read. Also 'disruption of coupling to G(i) with pertussis toxin inhibits the activation of Gli by Sonic hedgehog'."),
        "G12/13": (N, "We found that Smo, by virtue of what appears to be constitutive activity, activates all members of the G(i) family but does not activate members of the G(s), G(q), and G(12) families.",
                   "An explicit NEGATIVE for the G12 family, in a paper GtoPdb cites for its 'Gi/Go family, G12/G13 family' mechanism. The other citation on this row, Kasai et al. 2004 (PMID 14723707), reports the G12 family's involvement - the two citations DISAGREE. Abstract only."),
    })

# ---------------------------------------------------------------- TAAR1
P["TAAR1"]["11459929"] = dict(
    cite="Borowsky et al. 2001, Proc Natl Acad Sci USA 98:8966, doi 10.1073/pnas.151105198, PMC55357.",
    where="full text, whole (43,548 characters), read by sentence search (PMC page PMC55357, read_public_page.py, saved batch7_pages/8e9162b91f69e7f6.html; 27 Nov 2026)",
    held="full text", system="heterologous",
    species="rat and human TA1 in Xenopus oocytes (with CFTR); human TA1 in transiently transfected COS-7 cells",
    density="not stated ('the relatively low expression levels of TA1 in COS-7 cells', Results; no figure)",
    fam={
        "Gs": (F, "The response in both assays indicates that TA1 couples to the stimulation of adenylate cyclase through a G alpha s G protein.",
               "Discussion. Inferred from cyclic AMP, in the authors' own words 'presumably via activation of the endogenous Xenopus G protein G alpha s' and 'likely via the G alpha s-class of G proteins in COS-7 cells transfected with human TA1'; no G alpha s identified directly. The binding membranes were 'from cells transiently transfected with human TA1 and rat G alpha s' (Methods)."),
        "Gq/11": (N, "The response in both assays indicates that TA1 couples to the stimulation of adenylate cyclase through a G alpha s G protein.",
                  "Discussion. Full text read: no calcium, inositol phosphate, phospholipase C or Gq result for TA1 anywhere in it. GtoPdb cites this paper for Gs only and gives NO reference for its secondary Gq/G11 mechanism, which it describes as 'the promiscuous Gq protein G alpha16' in RD-HGA16 cells."),
    })
P["TAAR1"]["11723224"] = dict(
    cite="Bunzow et al. 2001, Mol Pharmacol 60:1181, doi 10.1124/mol.60.6.1181.",
    where=AB, held="abstract", system="heterologous", species="rat trace amine receptor 1 (rTAR1); expression system not stated in the abstract (GtoPdb: HEK293)",
    density=NS,
    fam={
        "Gs": (F, "Here we report the discovery and pharmacological characterization of a rat G protein-coupled receptor that stimulates the production of cAMP when exposed to the trace amines p-tyramine, beta-phenethylamine, tryptamine, and octopamine.",
               "Effector-level only (cyclic AMP production); Gs not named in the abstract. Abstract only (Consensus: blocked)."),
        "Gq/11": (N, "Here we report the discovery and pharmacological characterization of a rat G protein-coupled receptor that stimulates the production of cAMP when exposed to the trace amines p-tyramine, beta-phenethylamine, tryptamine, and octopamine.",
                  "The abstract's only signalling result is cyclic AMP production; nothing on calcium, phospholipase C or Gq/11. GtoPdb cites this paper for Gs only."),
    })
P["TAAR1"]["15718104"] = dict(
    cite="Lindemann et al. 2005, Genomics 85:372, doi 10.1016/j.ygeno.2004.11.010.",
    where=AB, held="abstract", system=NS, species="human, chimpanzee, rat and mouse genes (a gene-family and nomenclature paper)", density=NS,
    fam={f: (U, "We completed the identification of all members of this novel GPCR family in human, chimpanzee, rat, and mouse and observed remarkable interspecies differences, even between human and chimpanzee.",
             "Unread because the abstract reports no signalling result for any receptor (gene identification, chromosomal localisation, phylogeny, nomenclature; 'most of these receptors do not respond to trace amines'), and the full text was not obtained (no PMC copy; Consensus: blocked). GtoPdb cites it for Gs.")
         for f in ("Gs", "Gq/11")})

ORDER = {"ADRA2A": ["2553931", "2840317", "1847497"],
         "BDKRB2": ["1657928", "8458876", "8227332", "7946358", "10422787", "2560387", "2159473", "10364236"],
         "CASR": ["9556057", "3755106", "9144337", "2462488", "12954603"],
         "CYSLTR1": ["10391245", "10462554"], "FZD1": ["10557084", "15923619", "16672224", "17595165"],
         "HTR2C": ["8809227", "11976386", "2940597"], "HTR5A": ["9720796", "9865521"], "HTR6": ["12860470"],
         "OPRK1": ["7700253", "7700508", "8103800", "2828959", "8381004", "2906610", "7902584", "7931552"],
         "P2RY11": ["11156592"], "PROKR2": ["15772293", "18826963"], "SMO": ["14723707", "16885213"],
         "TAAR1": ["11459929", "11723224", "15718104"]}

COLUMNS = ["receptor_gene_symbol", "g_alpha_gene_symbol", "g_alpha_family", "transducer_role", "pubmed_id", "verdict", "quotation",
           "where_read", "held", "system", "species", "receptor_density", "note"]


def main(table, out):
    rows = [r for r in csv.DictReader(open(table, newline="", encoding="utf-8")) if r["receptor_gene_symbol"] in ORDER]
    lines, per_row = [], defaultdict(list)
    for r in rows:
        rec, gene, fam, role = r["receptor_gene_symbol"], r["g_alpha_gene_symbol"], r["g_alpha_family"], r["transducer_role"]
        pmids = r["primary_pubmed_id"].split("|")
        assert pmids == ORDER[rec], (rec, pmids)
        for pmid in pmids:
            p = P[rec][pmid]
            verdict, quotation, note = p.get("gene", {}).get(gene) or p["fam"][fam]
            note = (p["cite"] + " " + note).strip()
            if fam == "Gi/o" and p.get("ptx") and verdict == F:
                if gene == "GNAZ":
                    note += PTX_Z
                elif gene.startswith("GNAT"):
                    note += PTX_T
            lines.append(dict(zip(COLUMNS, [rec, gene, fam, role, pmid, verdict, quotation, p["where"], p["held"], p["system"],
                                            p["species"], p["density"], note])))
            per_row[(rec, gene, fam, role)].append((pmid, verdict, p["held"]))
    with open(out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(lines)
    print("table rows", len(rows), "csv lines", len(lines))
    print("line verdicts", dict(Counter(line["verdict"] for line in lines)))
    print("held", dict(Counter(line["held"] for line in lines)))
    status = Counter()
    for key, cites in per_row.items():
        verdicts = [v for _, v, _ in cites]
        if any(v in (S, F) for v in verdicts):
            kind = "supported"
        elif all(v in (N, X) for v in verdicts):
            kind = "every citation fails"
        else:
            kind = "unread remains"
        status[kind] += 1
        if kind != "supported":
            print(kind, key, [(pm, v[:14], h) for pm, v, h in cites])
    print("row status", dict(status))
    for rec in ORDER:
        sub = {k: v for k, v in per_row.items() if k[0] == rec}
        gene_level = sorted(k[1] for k, v in sub.items() if any(x[1] == S for x in v))
        print(rec, "rows", len(sub), "gene-level support:", ",".join(gene_level) or "none")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
