F = "item21_9151_transmitter_calcium_changes_2026-12-08.md"


def G(n):
    return ("Not stated for this item alone. The question the session must put (section 12, lines 891-892) is whether "
            "the rebuild waits for the owner's rulings on all 155 or on group 1 and the changed reactions only; this "
            f"removal is in group {n}, not group 1. A plain 'restore' is three reaction_added rows the session generates "
            "from removed.tsv (lines 886-888).")


G2, G3 = G(2), G(3)

ENTRIES = [
dict(
    label="R20-R22",
    location=F + ", section 15.1, lines 1137-1170; section 12 table, line 859",
    question_verbatim="Section 12 (line 859): \"MAR04696, MAR04697, MAR04698 (cytosolic choline to betaine; no twin)\" ",
    context=("No twin: the step leaves the model, and betaine is then made only in mitochondria (lines 1141-1143, "
        "1162-1163). For MAR04696 \"three sources agree with upstream: the human enzyme is mitochondrial and does not use "
        "NAD+\" (lines 1152-1153). \"For MAR04697 the sources do not agree with upstream's reason taken alone\": a cytosolic "
        "NAD+ betaine aldehyde dehydrogenase exists (ALDH7A1), and \"what the cytosolic reaction lacks once MAR04696 goes "
        "is a source of betaine aldehyde in the cytosol\" (lines 1154-1160). Choline is the acetylcholine precursor (line "
        "1162)."),
    record_recommendation=("Closest to physiology (lines 1165-1166): \"Choline oxidised in mitochondria by CHDH with "
        "ubiquinone; betaine aldehyde oxidised by ALDH7A1 where it is made. A cytosolic ALDH7A1 step is real enzymology "
        "but has no substrate supply in the model.\" "),
    options=["MAR04696 (R20): (i) accept the removal; (ii) restore (contradicted by three sources)",
             "MAR04697 (R21): (i) accept, on the ground that its substrate has no cytosolic source; (ii) restore it by reaction_added rows (it would then be a dead end, catalysed by ALDH7A1); (iii) none",
             "MAR04698 (R22): (i) accept; (ii) restore (no source read supports NADP+)"],
    blocks=G2,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R23-R28",
    location=F + ", sections 15.2 (lines 1172-1185), 15.3 (lines 1187-1194) and 15.4 (lines 1196-1227); section 12 table, line 860",
    question_verbatim="Section 12 (line 860): \"MAR08543, MAR08544, MAR10423, MAR10424, MAR12221, MAR12230 (exact duplicates)\" ",
    context=("Thyroid peroxidase pair: in v2.1.1 \"twin and removed reaction are the same equation with the same gene\" "
        "(lines 1176-1177); \"An exact duplicate goes; thyroid only.\" (line 1185). Phenylacetylglycine transport and "
        "exchange: identical uncatalysed reactions; \"An exchange reaction is a model boundary and not a biochemical "
        "step.\" (lines 1192-1194). MAR12221 and MAR12230: Recon3D exchange reactions duplicated by HMR's MAR10087 and "
        "MAR10083 (line 1198)."),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore the duplicate"],
    blocks=G2,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R29, R30",
    location=F + ", section 15.4, lines 1196-1237; section 12 table, line 861; section 19.1, lines 1789-1798",
    question_verbatim="Section 12 (line 861): \"MAR12262, MAR12294 (bile acid export; twin gains ABCC2)\" ",
    context=("The twins MAR10103 and MAR10101 now carry the union `ABCC2 or ABCB11 or ABCC3` (line 1201). UniProt supports "
        "the three transporters unequally; \"Hyocholate and taurohyocholate are named for none of the three.\" (lines "
        "1217-1221). Option (ii) is \"an argument from substrate class in one database, not a measurement on these "
        "substrates\" (lines 1233-1234). The recheck adds that ABCC3's unsulfated taurine-conjugate lines are by "
        "similarity to the rat protein while ABCC2's and ABCB11's are experimental, \"so the owner should see that ABCC3's "
        "unsulfated taurine conjugates are by similarity\" (recheck.md lines 92-97)."),
    record_recommendation="",
    options=["each: (i) accept the removal and the joined gene rule",
             "each: (ii) accept the removal but keep the twin at ABCB11 or ABCC3 by a reaction_gene_rule row, on substrate class (rows drafted for MAR10103 and MAR10101 in proposed_rows_2026-12-08.csv)",
             "R29 (MAR12262) only: (iii) ABCB11 only, by the same class argument for unconjugated hyocholate (not drafted as a row)"],
    blocks=G2,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Reworded after the check's blocking finding A: option (ii)'s ground rewritten from \"no source "
        "gives ABCC2 this substrate\" to an argument from substrate class, and option (iii) for R29 added (lines 1229-1237; "
        "section 19.1, lines 1789-1798; section 12 line 861, \"as corrected\"; recheck.md line 31, \"Resolved\"). Not "
        "answered; the final form is the one given."),
),
dict(
    label="R31-R38",
    location=F + ", section 16.1, lines 1253-1278; section 12 table, line 862",
    question_verbatim="Section 12 (line 862): \"the eight cytosolic vitamin D catabolism copies\" ",
    context=("The removed copies are MAR02129, MAR02131, MAR02133, MAR02135, MAR02137, MAR02139, MAR02142 and MAR02144 "
        "(R31 to R38); the mitochondrial copy of each step survives (lines 1255-1265). UniProt Q07973 (CYP24A1): "
        "\"Mitochondrion\"; COQ6 and CYP4V2 list no vitamin D substrate; \"So the enzyme is mitochondrial and the three "
        "genes of the removed copies have no support.\" (lines 1268-1273)"),
    record_recommendation="",
    options=["each: (i) accept",
             "each: (ii) restore the cytosolic copy (contradicted by UniProt's location, and for six of them by the genes)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R39-R44",
    location=F + ", section 16.2, lines 1280-1294; section 12 table, line 863",
    question_verbatim="Section 12 (line 863): \"the six intermembrane-space CYP2E1 copies\" ",
    context=("MAR20022, MAR20024, MAR20026, MAR20028, MAR20030 and MAR20032 (R39 to R44), CYP2E1 hydroxylations written in "
        "the mitochondrial intermembrane space; the ER copies survive with NADPH (lines 1282-1286). UniProt P05181: \"An "
        "ER enzyme fed by NADPH, not an intermembrane-space enzyme fed by FMNH2.\" (lines 1288-1291)"),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore (contradicted by UniProt)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R45-R56",
    location=F + ", section 16.3, lines 1296-1339; section 12 table, line 864",
    question_verbatim="Section 12 (line 864): \"twelve sterol side routes, among them the ER copy of C4 demethylation\" ",
    context=("R45, R46: CH25H \"Catalyzes the formation of 25-hydroxycholesterol from cholesterol\" only (lines 1301-1303). "
        "R47 to R51: \"each removed equation is not a dehydrogenation at all\" (lines 1312-1313). R52, R53: \"Upstream "
        "alone\" (line 1320). R54 to R56, with a \"Note for the owner: all three enzymes sit on the ER membrane by UniProt, "
        "while upstream keeps the complete pathway in the model's cytosol and has, by its own words, left the ER copy "
        "incomplete. That is a compartment simplification upstream chose, not a finding about physiology.\" (lines "
        "1335-1337)"),
    record_recommendation="",
    options=["MAR01781 (R45), MAR01785 (R46): (i) accept; (ii) restore (contradicted by UniProt)",
             "MAR01783 (R47), MAR02881 (R48), MAR01787 (R49), MAR03259 (R50), MAR02184 (R51): (i) accept; (ii) restore (chemically inconsistent)",
             "MAR01578 (R52), MAR02895 (R53): (i) accept; (ii) restore (a gene-less reaction to a dead end)",
             "MAR00117 (R54), MAR00118 (R55), MAR02302 (R56): (i) accept; (ii) restore; (iii) none proposed here (rebuilding the ER copy step by step would be new curation beyond a removal's adjudication)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R57, R58",
    location=F + ", section 16.4, lines 1341-1355; section 12 table, line 865; section 17.1, lines 1510-1511",
    question_verbatim="Section 12 (line 865): \"MAR01806, MAR03209 (CYP27A1 as an NAD+ dehydrogenase)\" ",
    context=("\"A P450 oxidises the alcohol to the aldehyde with O2 and adrenodoxin, not reversibly with NAD+.\" (lines "
        "1348-1349). The step survives \"as MAR01610 (mitochondria, CYP27A1, NADPH and O2) and MAR01608 (cytosol)\" (lines "
        "1351-1353), so \"those two removals lose a form and not a step\" (lines 1510-1511)."),
    record_recommendation="",
    options=["(i) accept", "(ii) restore (a reversible NADH form UniProt contradicts)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Option (iii), to add the step if it were missing from v2.1.1, \"is withdrawn (8 December "
        "2026), because section 17.1 found the step present\" (lines 1353-1355; section 19.6, line 1855; check.md minor 2; "
        "recheck.md line 60). Options (i) and (ii) not answered."),
),
dict(
    label="R59-R63",
    location=F + ", section 16.5, lines 1357-1370; section 12 table, line 866",
    question_verbatim="Section 12 (line 866): \"the five beta-GalNAc-globoside reactions\" ",
    context=("MAR08194 (R59), MAR08195 (R60), MAR08196 (R61), MAR08197 (R62), MAR08193 (R63). \"So the gene on the removed "
        "synthesis is contradicted by UniProt; that no human enzyme makes the compound rests on upstream and the unread "
        "paper.\" (lines 1367-1369)"),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R64-R69",
    location=F + ", section 16.6, lines 1372-1410; section 12 table, line 867",
    question_verbatim="Section 12 (line 867): \"MAR08512, MAR08514, MAR08610, MAR04840, MAR08111, MAR08365\" ",
    context=("R64 (MAR08512): LDHD is \"The mitochondrial D-lactate dehydrogenase\"; \"Two sources agree.\" R65 (MAR08514): "
        "the gene is contradicted by UniProt; \"the absence of the activity in human rests on upstream\". R66 (MAR08610): "
        "\"Two sources agree that a cytosolic, FAD-pool PRODH2 proline step is wrong.\" R67 (MAR04840): \"Upstream, with "
        "UniProt only indirectly.\" R68 (MAR08111): \"upstream alone\". R69 (MAR08365): acetone is not an MCT1 substrate and "
        "\"The diffusion MAR02222 carries the step.\" (lines 1374-1410)"),
    record_recommendation="",
    options=["R64: (i) accept; (ii) restore (contradicted)",
             "R65: (i) accept; (ii) restore",
             "R66: (i) accept; (ii) restore",
             "R67: (i) accept; (ii) restore (a gene-less source of H2S)",
             "R68: (i) accept; (ii) restore (a transport of a metabolite nothing makes)",
             "R69: (i) accept; (ii) restore (contradicted on substrate and location)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R70-R77",
    location=F + ", section 16.7, lines 1412-1438; section 12 table, line 868; section 18, lines 1734-1737",
    question_verbatim=("Section 12 (line 868): \"MAR01518, MAR08922 (metanephrine), MAR01857, MAR01861, MAR02290, MAR02298 "
        "(bile salts from the peroxisome), MAR01597, MAR10395\" "),
    context=("MAR01518 and MAR08922 have no gene, so the shortcut deletion never applied: \"on the pin both are in the "
        "neuronal graph as uncatalysed ATP-driven exports of an adrenaline metabolite\" (lines 1419-1420; recheck minor 9: "
        "a reading of the deletion rule's code, not a look at a built graph); \"Upstream alone\" (line 1421), and pull "
        "request 1123 later gives \"Remove reactions without evidence, or duplicates\" (lines 1734-1737). Bile salts: \"A "
        "peroxisome does not border the extracellular space.\" (lines 1428-1429). MAR01597 and MAR10395: \"Upstream "
        "alone\" (lines 1433-1438)."),
    record_recommendation="",
    options=["each of MAR01518 (R70), MAR08922 (R71), MAR01857 (R72), MAR01861 (R73), MAR02290 (R74), MAR02298 (R75), MAR01597 (R76), MAR10395 (R77): (i) accept",
             "each: (ii) restore"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R78-R80",
    location=F + ", section 16.8, lines 1440-1455; section 12 table, line 869",
    question_verbatim="Section 12 (line 869): \"MAR03161 (dopaminochrome with glutathione, peroxisome), MAR08703, MAR08706\" ",
    context=("GSTK1: \"Significant glutathione conjugating activity is found only with the model substrate\"; "
        "\"Dopaminochrome is a dopamine oxidation product, not dopamine, so this is outside the transmitter list; it is the "
        "nearest of the 50 to a transmitter.\" (lines 1444-1448). The retinoate pair rests \"on upstream and the "
        "chemistry\" (line 1454)."),
    record_recommendation="",
    options=["MAR03161 (R78): (i) accept; (ii) restore (GSTK1's activity on this substrate has no support in UniProt)",
             "MAR08703 (R79), MAR08706 (R80): (i) accept; (ii) restore"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R81-R95",
    location=F + ", section 17.1, lines 1480-1523; section 12 table, line 870",
    question_verbatim="Section 12 (line 870): \"fifteen bile-acid and sterol removals with a twin\" ",
    context=("MAR01784 (R81), MAR01786 (R82), MAR01797 (R83), MAR01802 (R84), MAR01604 (R85), MAR01803 (R86), MAR01609 "
        "(R87), MAR01613 (R88), MAR03214 (R89), MAR03210 (R90), MAR03815 (R91), MAR03766 (R92), MAR03768 (R93), MAR10455 "
        "(R94), MAR03420 (R95); each is \"same step\", \"same step, genes lost\" or \"different form\" (table, lines "
        "1492-1508). For R91, MAR01611 \"has no gene in v2.1.1, having lost CYP27A1, so without (iii) the cytosolic step is "
        "uncatalysed\", and (iii) \"rests on the generic activity only\" (lines 1520-1523)."),
    record_recommendation="",
    options=["each: (i) accept",
             "each: (ii) restore the v2.0.1 reaction beside its twin",
             "R91 (MAR03815) only: (iii) accept the removal but put ALDH3A1 or ALDH9A1 back on MAR01611 by a reaction_gene_rule row (drafted in proposed_rows_2026-12-08.csv)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("R91 (iii) restated after the check's minor finding 6: the twin MAR01611 itself lost CYP27A1 "
        "between the releases (table line 1503-1504; section 19.8, lines 1867-1869). Not answered."),
),
dict(
    label="R96-R109",
    location=F + ", section 17.2, lines 1525-1547; section 12 table, line 871",
    question_verbatim="Section 12 (line 871): \"fourteen merged duplicates of pull request 1090\" ",
    context=("MAR01338 (R96), MAR07052 (R97), MAR07055 (R98), MAR07056 (R99), MAR08700 (R100), MAR09934 (R101), MAR09945 "
        "(R102), MAR09948 (R103), MAR10166 (R104), MAR10167 (R105), MAR11527 (R106), MAR11528 (R107), MAR13041 (R108), "
        "MAR00751 (R109); most are \"same step\" (table, lines 1527-1541). \"For MAR07056 the CYP3A genes' activity on this "
        "substrate was not checked against a second source ... it rests on upstream.\" (lines 1545-1547)"),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore beside the twin"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R110-R113",
    location=F + ", section 17.3, lines 1549-1580; section 12 table, line 872",
    question_verbatim=("Section 12 (line 872): \"MAR00087 (beta-alanine secretion), MAR03928, MAR06815, MAR06817 "
        "(aminochrome)\" "),
    context=("MAR00087 (R110) is \"The same case as section 3.1's GABA and glycine reactions\", deleted with its twin by the "
        "neuronal build (lines 1551-1554). MAR06815 (R112): twin MAR12023 is \"GSTM2 only\", both \"reversible\"; \"Same "
        "step, 19 genes lost; no direction is lost\"; \"the narrowing rests on upstream\" (lines 1560-1573). MAR06817 "
        "(R113): CRYZ is a one-electron reductase; \"Same step, CRYZ lost, with UniProt agreeing.\" (lines 1576-1580)"),
    record_recommendation="",
    options=["each: (i) accept",
             "each: (ii) restore (for R112: the twenty-gene form beside the twin, which differs from it in its genes only)",
             "R112 (MAR06815) only: (iii) accept the removal and widen MAR12023's gene rule to the cytosolic mu-class transferases, only if a source the owner accepts gives them the activity (none read)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("R112 reworded after the check's blocking finding B: the twin is reversible in both releases, "
        "so \"only genes are at stake\" (lines 1563-1566, 1574; section 19.2, lines 1800-1806; section 12 line 872, \"as "
        "corrected\"; recheck.md line 32, \"Resolved\"). Not answered."),
),
dict(
    label="R114-R125",
    location=F + ", section 17.4, lines 1582-1608; section 12 table, line 873",
    question_verbatim="Section 12 (line 873): \"twelve glycolipid duplicates\" ",
    context=("MAR00595 (R114), MAR00766 (R115), MAR01076 (R116), MAR01078 (R117), MAR01118 (R118), MAR01141 (R119), "
        "MAR01348 (R120), MAR01349 (R121), MAR01351 (R122), MAR12053 (R123), MAR12065 (R124), MAR12132 (R125). MAR00766 "
        "\"ran a beta-galactosidase backwards as a synthesis\" (line 1598). For R124 (iii): \"one source for the dependence "
        "and none for the membership\" (lines 1606-1607); for R115 (iii) \"whether extracellular lactosylceramide is an LCT "
        "substrate in vivo was not read\" (line 1608)."),
    record_recommendation="",
    options=["each: (i) accept",
             "each: (ii) restore beside the twin",
             "R115 (MAR00766) only: (iii) accept, and add LCT to MAR12035's rule (drafted in proposed_rows_2026-12-08.csv)",
             "R124 (MAR12065) only: (iii) accept, and record NEU1's complex partners on MAR00826 by a reaction_gene_rule row, (CTSA and GLB1 and NEU1) or NEU2 or NEU3 or NEU4"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("R124 (iii)'s ground corrected (lines 1603-1607; section 19.7, lines 1859-1863): UniProt's NEU1 "
        "row names \"the multienzyme complex\" and no partner, so the membership rests on the removed reaction's own gene "
        "rule. Not answered."),
),
dict(
    label="R126, R127",
    location=F + ", section 17.5, lines 1610-1622; section 12 table, line 874",
    question_verbatim="Section 12 (line 874): \"MAR02283, MAR02300\" ",
    context=("MAR02283 (R126): no gene and no measured ratio in either form; pull request 1105 moved plasma-membrane bile "
        "salt export to 1 ATP, \"so upstream is not uniform here. Upstream alone.\" (lines 1612-1617). MAR02300 (R127): "
        "\"Two sources agree with the twin.\" (lines 1619-1622)"),
    record_recommendation="",
    options=["R126: (i) accept (2 ATP form stays); (ii) restore the 1 ATP form beside it; (iii) keep one reaction and set it to 1 ATP for uniformity with MAR01870, which no source read decides",
             "R127: (i) accept; (ii) restore"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R128-R135",
    location=F + ", section 17.6, lines 1624-1642; section 12 table, line 875",
    question_verbatim="Section 12 (line 875): \"eight cytosolic vitamin E omega-oxidation copies\" ",
    context=("MAR06426 (R128), MAR06428 (R129), MAR06441 (R130), MAR06443 (R131), MAR06464 (R132), MAR06466 (R133), MAR06476 "
        "(R134), MAR06478 (R135): the cytosolic five-gene copies go and the ER twins keep CYP4F2; \"these eight removals "
        "have direct UniProt support for the surviving gene\" (lines 1626-1640)."),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore the cytosolic five-gene copy"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R136-R142",
    location=F + ", section 17.7, lines 1644-1660; section 12 table, line 876",
    question_verbatim="Section 12 (line 876): \"seven glycan and phenylpropionate duplicates\" ",
    context=("MAR01340 (R136), MAR08300 (R137), MAR09333 (R138): same step, no genes. MAR08279 (R139), MAR08317 (R140): "
        "\"Same step, the wrong gene replaced, and a product that crossed a membrane inside one reaction put back in the "
        "Golgi.\" (lines 1655-1656). MAR10470 (R141), MAR10473 (R142): \"Upstream alone.\" (line 1659)"),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore (R139, R140: contradicted by UniProt)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R143-R147",
    location=F + ", section 17.8, lines 1662-1671; section 12 table, line 877",
    question_verbatim="Section 12 (line 877): \"five lipid peroxidation shortcuts\" ",
    context=("MAR01355 (R143), MAR01358 (R144), MAR01361 (R145), MAR01364 (R146), MAR01405 (R147): unbalanced 1:1 "
        "duplicates of balanced twins. \"These are non-enzymatic radical reactions lumped into one line; neither form is a "
        "mechanism, and the twin's is the one that balances.\" (lines 1668-1669)"),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore the unbalanced form"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R148-R150",
    location=F + ", section 17.9, lines 1673-1687; section 12 table, line 878",
    question_verbatim="Section 12 (line 878): \"MAR00449, MAR01169 (GPD2), MAR08611 (PRODH)\" ",
    context=("GPD2 couples to ubiquinone: \"This is the glycerol-phosphate shuttle, which matters to a neuron's redox "
        "balance; the step is kept in a better form.\" (lines 1680-1681). MAR08611: \"Same step in a better form; PRODH2 "
        "lost with UniProt's support\" (lines 1685-1686)."),
    record_recommendation="",
    options=["MAR00449 (R148), MAR01169 (R149): (i) accept; (ii) restore the FAD-pool form",
             "MAR08611 (R150): (i) accept; (ii) restore; (iii) accept and keep PRODH2 on MAR03838 by a reaction_gene_rule row, on UniProt's \"can also use proline\" (drafted in proposed_rows_2026-12-08.csv)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R151-R154",
    location=F + ", section 17.10, lines 1689-1708; section 12 table, line 879",
    question_verbatim="Section 12 (line 879): \"MAR09553, MAR04132, MAR04414, MAR20031\" ",
    context=("MAR09553 (R151), MAR04132 (R152), MAR04414 (R153): same step (FAM227B lost with UniProt's support). MAR20031 "
        "(R154): \"the copy upstream kept is the one in the compartment the model can connect, not the one where the "
        "enzyme sits; a xenobiotic step\" (lines 1706-1708). Pull request 1177 (in no release) changes the twins of R151 "
        "and R153 again (lines 1752-1755; see U1)."),
    record_recommendation="",
    options=["each: (i) accept", "each: (ii) restore (R154: the ER copy)"],
    blocks=G3,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="(none)",
    location=F + ", section 12 table, line 880; section 17.10, lines 1709-1715",
    question_verbatim=("Section 12 (line 880): \"MAR03138\" with \"already ruled by the owner (row 9.151 on "
        "`records-partD-1207`); not put again (17.10)\" "),
    context=("\"Already ruled by the owner and not put again: row 9.151 on the branch records-partD-1207 records the owner's "
        "\"option c with a flag for sourcing it separately (option b) eventually\" ... restoring MAR03138 and its product "
        "through configs/human_gem_corrections.csv, because the cytosolic methylcobalamin node carries the label "
        "CHEBI:28115.\" (lines 1710-1713). \"No option is drafted.\" (line 1715)"),
    record_recommendation="",
    options=[],
    blocks="Not stated.",
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Answered before this record: ruled by the owner (row 9.151); the record puts no question on it. "
        "Recheck minor 4 (recheck.md lines 103-104): origin/main at 5a6cd996 now holds that row's Part D addition, so the "
        "record's pointer to the branch records-partD-1207 is stale."),
),
dict(
    label="U1",
    location=F + ", section 18, lines 1738-1766 (question at lines 1763-1766); section 12 table, line 881; section 9 item 1, lines 757-758",
    question_verbatim=("Section 18 (lines 1763-1766): \"Question U1 for the owner (new): for the reactions pull request 1177 "
        "changes again, does \"upstream's form\" mean v2.1.1 as tagged (the pin decision 9.151 names), or may the pass or "
        "the session read 1177's diff and put its form beside v2.1.1's as a further option, reaction by reaction? This "
        "pass did not read the diff and proposes nothing from it.\" Section 12 (line 881): \"Upstream changed v2.1.1 again "
        "in pull request 1177 (in no release): MAR07634, MAR11311, MAR00035 and others\"; \"does \"upstream's form\" mean "
        "v2.1.1 as tagged, or is 1177's form put beside it reaction by reaction?\" "),
    context=("Pull request 1177 was merged into upstream's develop on 31 October 2026 and is in no release; its body says "
        "\"Thirteen changes have weak support\" (lines 1738-1742). It changes MAR07634 (\"a fourth form for question R8\"), "
        "MAR11311 (\"reversible\" becomes \"one-way\", pass P1's reaction), MAR00035, further SMVT, BGT1 and GAT duplicates, "
        "MAR04130, MAR06515, MAR06700 to MAR06703, MAR06983 to MAR06985, MAR05429, 21 COMT reactions, and MAR01389 and "
        "MAR02559 (sheet question 32) (lines 1745-1761). \"So a ruling to \"adopt upstream's v2.1.1 form\" for any of these "
        "adopts a form upstream itself has since changed.\" (line 1762)"),
    record_recommendation="",
    options=["\"upstream's form\" means v2.1.1 as tagged (the pin decision 9.151 names)",
             "the pass or the session reads 1177's diff and puts its form beside v2.1.1's as a further option, reaction by reaction"],
    blocks=("A read of pull request 1177's diff, owed \"if the owner answers U1 that way\" (section 9 item 1, lines "
        "757-758); and what a ruling to adopt v2.1.1's form means for the reactions 1177 changes (line 1762), among them "
        "R8's fourth form (lines 1745-1746). No block on the rebuild is stated."),
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="unlabelled",
    location=F + ", section 8, lines 747-749; section 12, lines 891-892",
    question_verbatim=("Section 12 (lines 891-892): \"One question the session must put, not this pass: whether the rebuild "
        "waits for the owner's rulings on all 155 or on group 1 and the changed reactions only.\" Section 8 (lines "
        "748-749): \"Whether the rebuild waits for the owner's rulings on all 155 or on group 1 alone is not this pass's "
        "to decide; the session asks the owner.\" "),
    context=("The owner ruled sheet question 33 (ii) \"yes. All 155\": \"every reaction upstream removed between the pin and "
        "v2.1.1 is adjudicated one by one\" (lines 15-17; held in scratch, not yet on main). Step (3)'s count \"is to be "
        "taken on the rebuild's own graph (the owner, 7 December 2026: \"c13 after\")\" (line 11). Reading depth differs: "
        "\"in group 3, 15 no-twin removals and a handful of twin removals rest on upstream's argument with the second "
        "source tried and named\" (lines 746-748)."),
    record_recommendation="",
    options=["the rebuild waits for the owner's rulings on all 155",
             "the rebuild waits for the owner's rulings on group 1 and the changed reactions only (section 8 words it \"group 1 alone\")"],
    blocks=("The rebuild: the question is what the rebuild waits for. The record says \"the rebuild\" and not \"v5\" (row "
        "9.151 of docs/open_decisions.md, line 261, outside the record, calls it \"the v5 rebuild\")."),
    blocks_v5_rebuild="yes, stated",
    superseded_or_answered=("Not answered; the check confirms \"whether the rebuild waits for all 155 is left to the "
        "session\" (check.md lines 171-175)."),
),
dict(
    label="unlabelled",
    location=F + ", section 19.4, lines 1828-1837; section 1, line 44; section 9 item 1, lines 758-759; recheck.md minor 12, lines 120-122",
    question_verbatim=("Section 19.4 (lines 1835-1837): \"For the owner to open: `https://reactome.org/license`. Whether the "
        "record's use of Reactome may stand on row 69 until then is the owner's or the session's to say, not this "
        "pass's.\" "),
    context=("Reactome's licence is \"Unverified by this record\": the licence page refused the reader by robots, the export "
        "header states no terms, and Reactome's own papers say \"open-source and open-access\" without naming a licence for "
        "the data (line 44). \"Until it is read, every use of Reactome in this record (the merged calcium-store steps of "
        "section 5, finding F4) rests on a licence named and not verified.\" (line 44). docs/data_sources.md row 69 \"names "
        "CC0\"; \"that name is not contradicted by anything read and is not confirmed by a sentence\" (lines 1834-1835)."),
    record_recommendation="",
    options=[],
    blocks=("Every use of Reactome in the record, \"the merged calcium-store steps of section 5, finding F4\" (line 44); the "
        "recheck: \"the owner's read of https://reactome.org/license is owed before those are filed as relied on\" "
        "(recheck.md lines 120-122)."),
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Not answered; added by the fix pass after the check's blocking finding D (check.md lines "
        "64-80; recheck.md line 34, \"Resolved in the way CLAUDE.md asks\")."),
),
dict(
    label="unlabelled",
    location=F + ", section 3.1, lines 149-152; section 14.2, lines 1095-1104",
    question_verbatim=("Section 3.1 (lines 150-152): \"the twin's 1 ATP per 3 GABA or glycine rests on upstream alone; the "
        "primary literature on VGAT's coupling (proton antiport against chloride cotransport) was not read this round and "
        "is owed if the owner wants the number checked.\" "),
    context=("UniProt Q9H598 (SLC32A1) \"writes the activity with \"n H(+)\" and gives no number\" (lines 149-150). Both "
        "lumped forms are deleted by the neuronal build (lines 155-158)."),
    record_recommendation="",
    options=[],
    blocks="Not stated.",
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Addressed by round 2 without waiting for the owner: section 14.2 (lines 1095-1104) read Juge "
        "et al. 2009 and Farsi et al. 2016, which \"disagree on the mechanism\", so upstream's ratio \"has no measured basis "
        "in anything read\"; \"This does not change the options for MAR01314 and MAR01396\"."),
),
dict(
    label="unlabelled",
    location=F + ", section 18, lines 1767-1771; section 14.4, lines 1124-1125; section 5.4, lines 494-497",
    question_verbatim=("Section 18 (lines 1767-1771): \"Wang et al. 2016's full text is closed to the reader. "
        "`https://www.cell.com/cell/fulltext/S0092-8674(16)30496-2` was requested on 8 December 2026 (03:31 UTC) and "
        "refused by the site's robots file; the refusal is respected. ... If the owner wants the full text read, the "
        "address above is the one to open.\" "),
    context=("\"M4's options rest on its abstract, UniProt, and the three full texts of section 5.6.\" (lines 1124-1125). "
        "M4's option T3 leaves TMCO1 out \"until a full-text read of Wang 2016 and a source in neurons\" (lines 494-495)."),
    record_recommendation="",
    options=[],
    blocks="Not stated; it bears on M4 (option T3).",
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
]
