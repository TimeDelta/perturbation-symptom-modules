F = "item21_9151_transmitter_calcium_changes_2026-12-08.md"

CH = ("Not stated for this item alone. The question the session must put (section 12, lines 891-892) is whether the "
      "rebuild waits for the owner's rulings on all 155 or on group 1 and the changed reactions only; this is a changed "
      "reaction under the two lists.")
ADD = ("Not stated for this item alone. The question the session must put (section 12, lines 891-892) names all 155 or "
       "'group 1 and the changed reactions only'; this is an added reaction under the two lists, which that wording does "
       "not name.")
M_BUILD = ("The importer's merged calcium-store nodes: section 5.5 is the \"Drafted description for the importer (PROPOSED "
           "2026-12-08, not ruled; the build is the session's after the owner rules)\" (line 501). No block on the "
           "rebuild is stated.")

ENTRIES = [
dict(
    label="M1",
    location=F + ", section 5.1, lines 359-387; section 12 table, line 845; section 5.5, line 505",
    question_verbatim="Section 12 (line 845): \"SERCA merged node: with or without the luminal proton countertransport\" ",
    context=("The owner ruled the three shared steps \"one node based on the two sources\" (section 5 heading, line 345; "
        "held in scratch, not yet on main, lines 15-18). Reactome R-HSA-427910 has \"no ATP, ADP or Pi among its "
        "participants\" and a counter transport \"of two or possibly three protons\" (lines 363, 368-370); Yu and Inesi "
        "1995: the ratio \"is commonly lower than the optimal value of 2\" (lines 370-373). \"In the graph the two forms "
        "differ only in currency edges.\" (lines 383-384)"),
    record_recommendation=("Proposed merged node, \"PROPOSED 2026-12-08, not ruled\" (lines 376-381): \"one reaction, `2 "
        "Ca2+[c] + ATP[c] + H2O[c] + 2 H+[r] -> 2 Ca2+[r] + ADP[c] + Pi[c] + 3 H+[c]` (Human-GEM's hydrolysis plus "
        "Reactome's proton countertransport; the three cytosolic protons are one from hydrolysis and two exchanged), "
        "one-way; cytosolic side the pool `NEURON_MAM01413c`, luminal side the 9.75 ER store pool, so the store keeps its "
        "fill. Genes: ATP2A1, ATP2A2, ATP2A3 ... Regulators: Reactome's five, kept as they are on `main`.\" "),
    options=["the proposed node with the luminal proton countertransport (2 H+[r] in, 3 H+[c] out)",
             "(iii) \"Alternative the owner may prefer\": the same node without the luminal protons, 2 Ca2+ + ATP + H2O -> 2 Ca2+[r] + ADP + Pi + H+, if Reactome's \"two or possibly three\" is judged too uncertain to write"],
    blocks=M_BUILD,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="M2",
    location=F + ", section 5.2, lines 389-418; section 12 table, line 846; section 14.3, lines 1106-1120; section 19.3, lines 1808-1815",
    question_verbatim="Section 12 (line 846): \"SPCA merged node: where its product lands\" ",
    context=("Decision 9.75 \"built no Golgi store\", so on main \"the product is the Golgi-lumen calcium as a currency "
        "sink. The pass does not move it.\" (lines 412-414); the Golgi pair MAR20213 and MAR20216 is pass P6's (line 340). "
        "As corrected, SPCA's 1 Ca2+ per ATP \"rests on the two curated models (Human-GEM MAR20214 and Reactome "
        "R-HSA-936883, which may share a source) and on one primary paper, Chen et al. 2023, and that paper is a "
        "structure\" (lines 1116-1119)."),
    record_recommendation=("Proposed merged node, \"PROPOSED 2026-12-08, not ruled\" (lines 410-411): \"`Ca2+[c] + ATP[c] + "
        "H2O[c] -> Ca2+[Golgi lumen] + ADP[c] + Pi[c] + H+[c]`, one-way, genes ATP2C1 and ATP2C2 (both sources each)\"; "
        "on the product: \"The pass does not move it.\" (line 414); \"The merge is the same either way.\" (line 416)"),
    options=["(a) the merged node's product stays the Golgi-lumen currency sink until the Golgi pair is ruled (P6)",
             "(b) if the owner creates a Golgi pool after P6, the product is that pool, and MAR20213 and MAR20216 are then its other edges"],
    blocks=("Option (a) holds \"until the Golgi pair is ruled (P6)\" (line 415). " + M_BUILD),
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Not answered; its basis was weakened after the check's blocking finding C: UniProt's activity "
        "line is withdrawn as a second source for SPCA's ratio, and \"This weakens the basis of the proposed merged SPCA "
        "node's stoichiometry (section 5.2) and the owner should read M2 knowing it\" (section 19.3, lines 1813-1815; "
        "recheck.md line 33, \"Resolved\")."),
),
dict(
    label="M3",
    location=F + ", section 5.3, lines 420-456 (question at lines 444-454); section 12 table, line 847; section 5.5, lines 507-508",
    question_verbatim=("Section 12 (line 847): \"ER release: two nodes by channel family, or one\". Section 5.3 heading "
        "(line 420): \"ER release: one node or two (put to the owner, not chosen)\"; line 444: \"Question M3 for the owner.\" "),
    context=("\"Do the two families differ in physiology? Yes, by every source read.\" (line 434); on main \"IP3 activates "
        "RCT_169683 only; cytosolic calcium activates RCT_2855020 only\" (lines 440-443). \"The owner's words \"one node "
        "based on the two sources\" fit either: under A each of two steps has one node; under B the step is all ER "
        "release. The sources differ in physiology between the families, which is why the pass does not choose.\" "
        "(lines 452-454)"),
    record_recommendation="",
    options=["Option A, two nodes, each merged with Human-GEM's genes for its family: RCT_169683 keeps ITPR1-3 and RCT_2855020 keeps RYR1-3, each citing Human-GEM as a second source; MAR20215 is not imported as a third node; an IP3 signal and a calcium-induced signal stay separable",
             "Option B, one release node: Ca2+[ER store] -> Ca2+[c] with all six channel genes and the regulators of both Reactome reactions on the one node; IP3, cytosolic calcium, TRIC-A and TRIC-B all act on one node"],
    blocks=("M4's option T2 is \"possible only under option B of M3\" (lines 492-493). " + M_BUILD),
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="M4",
    location=F + ", section 5.4, lines 458-499 (question at lines 489-499); section 5.6, lines 515-547; section 12 table, line 848",
    question_verbatim=("Section 12 (line 848): \"TMCO1\". Section 5.4 heading (line 458): \"Where TMCO1 belongs\"; line "
        "489: \"Question M4 for the owner (options, not chosen).\" "),
    context=("\"Human-GEM lists TMCO1 on MAR20215; Reactome lists it on neither release reaction.\" (line 460). \"By the "
        "sources, TMCO1 opens on ER luminal calcium overload, not on IP3 and not on cytosolic calcium. So it is neither of "
        "Reactome's two release steps.\" (lines 487-488). The full texts read: Bong 2024, an independent laboratory, "
        "reproduces the store overfilling on loss of TMCO1 and \"bears on T1 against T2\"; McGilvray 2020 treats the "
        "channel as a proposal and \"bears on T3\"; the brain evidence is \"developmental and glial\" (lines 517-546). "
        "\"This is settled by TMCO1's own evidence; the hold-out ruled for MAR01389 on 8 December is a different case and "
        "is not used as precedent here.\" (lines 498-499)"),
    record_recommendation="",
    options=["(T1) A node of its own: \"ER calcium leak through TMCO1\", Ca2+[ER store] -> Ca2+[c], gene TMCO1, no IP3 or calcium gating edge",
             "(T2) Inside the merged release node: possible only under option B of M3",
             "(T3) Left out of the neuronal graph until a full-text read of Wang 2016 and a source in neurons; the merged node(s) cite Human-GEM for the six channel genes only and the exclusion is recorded as a stated departure from upstream"],
    blocks=("Depends on M3 (T2 only under its option B, lines 492-494). " + M_BUILD),
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C1",
    location=F + ", section 13.1, lines 915-928; section 12 table, line 850",
    question_verbatim="Section 12 (line 850): \"MAR07752 (GABA, cytosol to nucleus)\" ",
    context=("v2.1.1 makes `4-aminobutyrate[c] -> 4-aminobutyrate[n]` reversible and flags it spontaneous (lines 917-918). "
        "\"GABA[n] takes part in no other reaction in either release ... so the reaction leads to a dead end on both.\" "
        "(lines 924-925). \"No source read measures GABA in a nucleus; this rests on one paper on the pore and on "
        "upstream.\" (lines 922-923)"),
    record_recommendation=("Closest to physiology (line 926): \"Free exchange through nuclear pores in both directions "
        "(v2.1.1's form).\" "),
    options=["(i) adopt v2.1.1 (reversible); no corrections row needed",
             "(ii) keep the one-way v2.0.1 form, which nothing read supports",
             "(iii) drop the reaction from the neuronal graph as a dead end"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C2-C5",
    location=F + ", section 13.2, lines 930-951; section 12 table, line 851",
    question_verbatim="Section 12 (line 851): \"MAR04554, MAR06742, MAR06744, MAR06807 (condensations with formaldehyde)\" ",
    context=("v2.1.1 rewrites each reversible \"hydrolysis\" as a one-way, spontaneous Pictet-Spengler condensation (lines "
        "932-935). \"In v2.0.1's reversible form they could also make a transmitter from its condensation product, a "
        "route no source read describes.\" (lines 947-948). For serotonin, noradrenaline and adrenaline \"the direction "
        "rests on Musshoff 1996 alone\" (lines 944-945)."),
    record_recommendation=("Closest to physiology (line 949): \"A slow, non-enzymatic, one-way condensation (v2.1.1).\" "),
    options=["each: (i) adopt v2.1.1",
             "each: (ii) keep v2.0.1's reversible form by reaction_equation rows, which keeps a synthesis route for the transmitter that nothing read supports",
             "each: (iii) none proposed"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Option (ii)'s row kind corrected after the check's minor finding 7: reaction_equation, where "
        "round 2 wrote reaction_changed, which does not exist (line 951; section 19.9, lines 1873-1875). Not answered."),
),
dict(
    label="C6",
    location=F + ", section 13.3, lines 953-968; section 12 table, line 852",
    question_verbatim="Section 12 (line 852): \"MAR03848 (glycine to peroxisome gains PXMP2)\" ",
    context=("Rokka 2009: Pxmp2 loss \"leads to partial restriction of peroxisomal membrane permeability\", \"a general "
        "diffusion pore\"; UniProt Q9NR77: \"may contribute to the unspecific permeability of the peroxisomal membrane\". "
        "\"Neither names glycine ... the loss is partial, so PXMP2 is one route and not the only one.\" (lines 958-963). "
        "The change \"Adds one catalysis edge, PXMP2 to a reaction that was uncatalysed.\" (line 964)"),
    record_recommendation="",
    options=["(i) adopt (PXMP2 catalyses)",
             "(ii) keep the reaction uncatalysed by a reaction_gene_rule row, on the ground that loss of Pxmp2 only partly restricts permeability (drafted in proposed_rows_2026-12-08.csv)",
             "(iii) none"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Option (ii)'s row kind named as reaction_gene_rule after the check's minor finding 7 (section "
        "19.9, lines 1873-1875). Not answered."),
),
dict(
    label="C6b",
    location=F + ", section 13.3, lines 964-966; section 12 table, line 852; section 12 note, lines 903-905",
    question_verbatim=("Section 12 (line 852): \"C6b: is a peroxisomal pore a \"pore\" under 9.112?\" Section 13.3 (lines "
        "965-966): \"whether a peroxisomal pore reaction counts as a \"pore\" there is not this pass's to say (question "
        "C6b).\" "),
    context=("\"Under decision 9.112 the session will want to know that upstream now attaches a pore gene to 40 reversible "
        "transports\" (lines 964-965); \"upstream's v2.1.1 puts PXMP2 on 40 reversible peroxisomal transports (section "
        "13.3), which the 9.112 switch will meet\" (lines 903-905). Rokka 2009 describes \"a general diffusion pore\" "
        "with \"weak cation selectivity and no voltage dependence\" (lines 959-961)."),
    record_recommendation="",
    options=[],
    blocks=("Not stated beyond the record's note that \"the 9.112 switch will meet\" the 40 PXMP2 reactions (lines 903-905)."),
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C7",
    location=F + ", section 13.4, lines 970-980; section 12 table, line 853",
    question_verbatim="Section 12 (line 853): \"MAR08433 (glycine cleavage product renamed)\" ",
    context=("The product is renamed from free \"S-aminomethyldihydrolipoamide\" to the protein-bound form; genes unchanged "
        "(lines 972-973). UniProt P23378 (GLDC) writes the product protein-bound (lines 975-977). \"Same reaction, same "
        "genes, same glycine edge; one metabolite node is re-identified.\" (line 979)"),
    record_recommendation="",
    options=["(i) adopt", "(ii) keep the free-lipoamide name (contradicted by UniProt's equation)"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C8",
    location=F + ", section 13.5, lines 982-1001; section 12 table, line 854",
    question_verbatim="Section 12 (line 854): \"MAR08607 (no longer makes glutamate; KYAT1)\" ",
    context=("\"This is the one changed reaction that takes a transmitter edge away: the reaction no longer produces "
        "glutamate.\" (lines 997-998). UniProt Q16773 (KYAT1) and Cooper 2004 give 2-oxoglutaramate as the product of "
        "glutamine transamination; \"one (Cooper) for this substrate\" (lines 989-996). The new product is consumed by NIT2 "
        "(MAR04114) (lines 998-999)."),
    record_recommendation=("Closest to physiology (line 1000): \"v2.1.1: a transaminase cannot turn glutamine's amide into "
        "glutamate in one step.\" "),
    options=["(i) adopt", "(ii) keep v2.0.1 (a glutamate source no source read supports)", "(iii) none"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C9, C10",
    location=F + ", sections 13.6 (lines 1003-1008) and 13.7 (lines 1010-1017); section 12 table, line 855",
    question_verbatim="Section 12 (line 855): \"MAR10107, MAR12993\" ",
    context=("C9: \"only the id of a participant moved ... No step changes ... It is listed so the owner sees that the "
        "listing script counts an id change as a change.\" (lines 1006-1008). C10: MAR12993 gains `2 H2O[r]`; \"Removing "
        "two amino acids from a glutathione conjugate is two peptide hydrolyses, so two waters is what the chemistry "
        "needs\"; it \"applies only when the model is given paracetamol\" (lines 1012-1016)."),
    record_recommendation="",
    options=["C9 (MAR10107): (i) adopt; nothing to restore",
             "C10 (MAR12993): (i) adopt",
             "C10 (MAR12993): (ii) keep the unbalanced form (given in section 13.7, line 1017; section 12's line lists (i) only)"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C11",
    location=F + ", section 13.8, lines 1019-1033; section 12 table, line 856",
    question_verbatim="Section 12 (line 856): \"MAR08671 (pendrin 1:1)\" ",
    context=("Shcheynikov 2008 (\"with 1: 1 stoichiometry\") and UniProt O43511 agree on 1:1; \"Two sources agree on 1:1.\" "
        "(lines 1023-1028). \"v2.0.1's 2:1 form moved one net charge and v2.1.1's is electroneutral, so it no longer tells "
        "the membrane potential\" (lines 1029-1030)."),
    record_recommendation="",
    options=["(i) adopt 1:1", "(ii) keep 2:1 (contradicted by both sources)"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C12",
    location=F + ", section 13.9, lines 1035-1043; section 12 table, line 857",
    question_verbatim=("Section 12 (line 857): \"MAR00035, MAR07029, MAR07092, MAR07093, MAR07097 (chloride + H+)\". Section "
        "13.9 (line 1042): \"Options (C12, one answer for the five unless the owner splits them)\" "),
    context=("These follow from \"the retirement of MAM02144 into MAM01442 that row 9.151 records as ruled on 5 December "
        "2026\"; \"So the chloride node gains nothing it did not already receive.\" (lines 1039-1041). Pull request 1177 "
        "(in no release) changes MAR00035 again: \"consumes chloride and H+\" becomes \"does not\" (line 1749; see U1)."),
    record_recommendation="",
    options=["(i) adopt", "(ii) none proposed, since restoring MAM02144 would contradict the 5 December ruling"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="C13, C14",
    location=F + ", section 13.10, lines 1045-1067; section 12 table, line 858",
    question_verbatim="Section 12 (line 858): \"MAR20209, MAR20210 (added: 2-hydroxyglutarate with 3 Na+)\" ",
    context=("\"that NaDC3 carries both enantiomers rests on one laboratory's two papers; the 3 Na+ rests on UniProt's "
        "\"probable\" ratio for dicarboxylates in general\" (lines 1057-1058). \"Two new sodium edges and one net positive "
        "charge inward per substrate, on an astrocyte transporter if SLC13A3 is flagged brain-expressed.\" (lines 1059-1060)"),
    record_recommendation="",
    options=["each: (i) adopt as upstream gives it",
             "each: (ii) leave out until a second laboratory's measurement is read; needs a new corrections-table kind or a deletion by name in the build, \"engineering for the session to choose if the owner picks (ii)\"",
             "each: (iii) none"],
    blocks=ADD,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Option (ii) corrected after the check's minor finding 7: round 2 wrote \"by a "
        "`reaction_removed` row\", a kind configs/human_gem_corrections.csv does not have (lines 1062-1066; section 19.9, "
        "lines 1873-1875). Not answered."),
),
]
