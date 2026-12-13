REC = "item21_9151_transmitter_calcium_changes_2026-12-08"
F = REC + ".md"

G1 = ("Not stated for this item alone. The question the session must put (section 12, lines 891-892) is whether the "
      "rebuild waits for the owner's rulings on all 155 or on group 1 and the changed reactions only; this removal is "
      "in group 1. A plain 'restore' is three reaction_added rows the session generates from removed.tsv (lines 886-888).")
CH = ("Not stated for this item alone. The question the session must put (section 12, lines 891-892) is whether the "
      "rebuild waits for the owner's rulings on all 155 or on group 1 and the changed reactions only; this is a changed "
      "reaction under the two lists.")

ENTRIES = [
dict(
    label="L1",
    location=F + ", section 2.2, lines 84-99 (asked); section 12 table, line 834; restated in section 19.5, lines 1843-1850",
    question_verbatim=("Section 2.2 (lines 84-87): \"Question L1 for the owner (a revision of the transmitter list is the "
        "owner's): should step (3)'s \"transmitter node\" also cover the immediate precursors the Reactome layer's synthesis "
        "steps start from (5-HTP, L-DOPA, choline, tyrosine, tryptophan)?\" Section 12 (line 834): \"Does step (3)'s "
        "transmitter list also cover the transmitters' immediate precursors?\" "),
    context=("Eight ids on the 24 November working list are outside both stated lists \"because that sweep's unrecorded "
        "filter also matched precursors and neighbours of transmitters\" (lines 71-72). Option (a) \"is what row 9.151 "
        "states and what this record counts\" (lines 87-88); option (b), \"Counted from the two model files on 8 December "
        "2026\", adds five changed reactions (MAR06793, MAR07634, MAR08441, MAR11142, MAR11188) and \"no removal that is "
        "not already among the 155\" (lines 88-95); option (b) \"does not reach MAR06813 or MAR06877\" (line 95), which "
        "the wider (c) would. \"The pass does not revise the list itself; it found no error in the 27 names.\" (lines 98-99)"),
    record_recommendation="",
    options=["(a) no, the list stays NEVER_CURRENCY_NAMES (27 names), \"what row 9.151 states and what this record counts\"",
             "(b) yes, add the five named precursors: adds five changed reactions (MAR06793, MAR07634, MAR08441, MAR11142, MAR11188), no new removal and no added reaction",
             "(c) wider: the precursors and the transmitters' oxidation products (the quinones and their conjugates), reaching MAR06813 and MAR06877; its reaction list not counted"],
    blocks=("What step (3) reads: under (b) five changed reactions join it, of which MAR11142 and MAR11188 \"have no section "
        "and no source read\" (section 9 item 4, lines 767-773); the recheck says they \"fall under the brief only if the "
        "owner answers L1 with (b)\" (recheck.md lines 87-88). No block on the rebuild is stated."),
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Reworded in place after the check's blocking finding E (check.md lines 82-97): option (b) "
        "recounted from the model files to five changed reactions (round 2 had named four, among them MAR06813 and "
        "MAR06877) and option (c) added (section 19.5, lines 1843-1850; recheck.md line 35, \"Resolved\"). Not answered; "
        "the final form is the one quoted."),
),
dict(
    label="unlabelled",
    location=F + ", section 17.3, lines 1551-1555 (in the paragraph on MAR00087, R110)",
    question_verbatim=("\"beta-alanine is not on the transmitter list (it is a glycine-receptor and GABA-receptor agonist; "
        "whether it belongs on the list is part of question L1's kind and is the owner's)\" "),
    context=("MAR00087 (beta-alanine secretion, SLC32A1) is \"The same case as section 3.1's GABA and glycine reactions: "
        "both lumped forms are deleted outright by the neuronal build\" (lines 1551-1553). L1's options name the "
        "transmitters' immediate precursors (5-HTP, L-DOPA, choline, tyrosine, tryptophan; lines 84-87) and not "
        "beta-alanine; section 12 has no line of its own for this."),
    record_recommendation="",
    options=[],
    blocks="Not stated.",
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R1-R7",
    location=F + ", section 3.1, lines 127-181 (options lines 173-181); section 12 table, line 835",
    question_verbatim=("Section 12 (line 835): \"MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314, MAR01396: "
        "vesicular secretion removals\". Section 3.1 (lines 173-174): \"Options, the same for each of MAR00058, MAR00065, "
        "MAR00334, MAR01442, MAR01555, MAR01314 and MAR01396 (each is its own question; the owner may answer them "
        "together or apart)\" "),
    context=("The removed Recon3D form spends 1 ATP per molecule; the unchanged twin 2 ATP per 3 amines or acetylcholine and "
        "1 per 3 GABA or glycine: \"2 H+ per amine at 10 H+ per 3 ATP is 0.6 ATP per amine; the twin's 2/3 is 0.667 and "
        "the removed form's is 1. Neither is exact; the twin is the closer.\" (lines 148-149). `reactome_import.py` deletes "
        "these shortcuts, \"the removed reaction and its twin alike ... So on the neuronal graph the removal changes "
        "nothing\" (lines 155-158). VGAT's 1 ATP per 3 GABA or glycine \"rests on upstream alone\" (lines 150-151), and "
        "section 14.2 finds VGAT's coupling disputed in the primary literature, which \"does not change the options for "
        "MAR01314 and MAR01396\" (lines 1101-1104). Section 12 (line 883): \"Every R and C line is one question per "
        "reaction id\"."),
    record_recommendation=("Closest to physiology (lines 159-160): \"The vesicle cycle of the Reactome layer, which is what "
        "the build already keeps. Between the two lumped forms the twin is closer for the monoamines and acetylcholine.\" "),
    options=["(i) Accept the removal: the step is carried by the twin on the base graph and by the vesicle cycle on the neuronal graph; effect on the neuronal graph none",
             "(ii) Restore the v2.0.1 reaction by three reaction_added rows (no source read supports 1 ATP per molecule; the build would delete it anyway)",
             "(iii) No other form is proposed: both lumped forms are deleted by the build"],
    blocks=G1,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R8",
    location=F + ", section 3.1, lines 183-197; section 12 table, line 836; section 18, lines 1728-1733 and 1745-1746",
    question_verbatim=("Section 12 (line 836): \"MAR00052 and the gene-less twin MAR07634 (finding F1)\". Section 3.1 "
        "(lines 196-197): \"The choice between (iii-a) and (iii-b) is the owner's; the fixture change is engineering.\" "),
    context=("In v2.1.1 MAR07634 carries \"no gene\", so \"a 5-HTP secretion with no gene is not deleted: on v2.1.1, as "
        "main's code reads, an uncatalysed route 5-HTP[c] -> 5-HTP[e] would stay in the neuronal graph\" (lines 183-189). "
        "UniProt Q05940 lists serotonin, dopamine and histamine; \"5-HTP, an amino acid and not a cationic monoamine, is "
        "not named as a substrate\" (lines 191-193). Section 18: upstream's reason for the lost genes is pull request "
        "1123's \"remove GPRs without evidence for the reaction (... MAR07634 ...)\" (lines 1728-1730), and pull request "
        "1177 (in no release) rewrites MAR07634 as `5-HTP[c] <=> 5-HTP[e]`, \"a fourth form for question R8\" (lines 1745-1746)."),
    record_recommendation="",
    options=["(i) accept the removal, and separately (iii-a) delete MAR07634 by name in the build (for example through REPLACED_HUMAN_GEM_REACTIONS), since no source read gives a 5-HTP secretion",
             "(i) accept the removal, and separately (iii-b) keep MAR07634 as upstream gives it, uncatalysed",
             "(ii) restore MAR00052 with its v2.0.1 genes, which the build then deletes",
             "a fourth form named in section 18 (pull request 1177, in no release): MAR07634 as a plain reversible transport 5-HTP[c] <=> 5-HTP[e] without ATP or gene (put beside the others only if U1 allows 1177's forms)"],
    blocks=("The rebuild: section 3.1 heads this \"MAR00052 and its twin MAR07634: a finding the session needs before the "
        "rebuild (F1)\" (line 183). The record says \"the rebuild\" and not \"v5\" (row 9.151 of docs/open_decisions.md, "
        "line 261, outside the record, calls it \"the v5 rebuild\"). F1's test fixture (MAR00334 gone in v2.1.1) is "
        "engineering, not a question (line 895)."),
    blocks_v5_rebuild="yes, stated",
    superseded_or_answered=("Extended, not answered: section 18 (lines 1745-1746) adds pull request 1177's form as \"a fourth "
        "form for question R8, beside (iii-a) and (iii-b)\", which depends on U1. Recheck minor 8 (recheck.md lines "
        "111-112): section 2.3's sentence that every twin of the eight vesicular removals is deleted is loose for "
        "MAR07634, which is kept, as F1 says."),
),
dict(
    label="R9",
    location=F + ", section 3.2, lines 199-228 (options lines 223-228); section 12 table, line 837; section 14.1, lines 1071-1093",
    question_verbatim="Section 12 (line 837): \"MAR09604 with MAR09886 (GABA by BGT1)\" ",
    context=("v2.1.1 removes MAR09604 and sets its twin MAR09886 to \"3 Na+ : 2 Cl- : 1 substrate, still reversible. Net "
        "charge per GABA moves from 0 to +1 inward in the surviving reaction.\" (lines 204-205). Rasola 1995 (abstract) "
        "gives \"3 Na+:2 Cl-:1 GABA\" and UniProt P48065's GABA line one chloride: \"Disagreement, recorded and not "
        "settled\" (lines 208-212); Matskevitch 1999 gives \"3:1:1 or 3:2:1\", so the disagreement \"is in the literature "
        "itself\" (lines 1073-1077). \"Direction (reversible as upstream writes it, or inward only as MAR09604 was) is a "
        "separate choice under each option; a carrier is not a pore, so decision 9.112's orientation does not settle "
        "it.\" (lines 227-228)"),
    record_recommendation=("Closest to physiology (lines 221-222): \"A coupled 3 Na+ : 2 Cl- (or 3:1) : 1 GABA carrier, "
        "electrogenic, inward under a neuron's gradients; reversible in principle.\" "),
    options=["(i) adopt v2.1.1: MAR09604 gone, MAR09886 at 3:2:1 reversible (Rasola 1995)",
             "(ii) keep v2.0.1's pair by corrections rows (restores a 1:1:1 electroneutral form no source read supports)",
             "(iii) MAR09886 at UniProt's 3 Na+ : 1 Cl- : 1 GABA (net charge +2), if the owner prefers UniProt's line over the abstract (drafted as a row in proposed_rows_2026-12-08.csv)",
             "direction, a separate choice under each option: reversible as upstream writes it, or inward only as MAR09604 was",
             "(iv) one node for the step (section 14.1; the separate line 'R9, R10 (addition)')"],
    blocks=CH + " MAR09604 itself is a group-1 removal.",
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Extended, not answered: option (iv) added after finding F4 (section 14.1, lines 1089-1093; "
        "section 12, line 849), reported as its own entry ('R9, R10 (addition)')."),
),
dict(
    label="R10",
    location=F + ", section 3.2, lines 199-228 (options lines 226-228); section 12 table, line 838",
    question_verbatim="Section 12 (line 838): \"MAR09603 with MAR09873 (betaine by BGT1)\" ",
    context=("MAR09603 and MAR09873 are the same pair as MAR09604 and MAR09886, for betaine (lines 203-204); v2.1.1 sets "
        "MAR09873 to 3 Na+ : 2 Cl- : 1 betaine, still reversible; for betaine Rasola 1995 and UniProt \"both give two\" "
        "chlorides (line 212). Direction \"is a separate choice under each option\" (lines 227-228)."),
    record_recommendation="",
    options=["(i) adopt v2.1.1 (3:2:1, both sources agree)",
             "(ii) keep v2.0.1's pair",
             "direction, a separate choice under each option",
             "(iv) one node for the step (section 14.1; the separate line 'R9, R10 (addition)')"],
    blocks=CH + " MAR09603 itself is a group-1 removal.",
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("Extended, not answered: option (iv) added after finding F4 (section 14.1, lines 1089-1093; "
        "section 12, line 849)."),
),
dict(
    label="R9, R10 (addition)",
    location=F + ", section 14.1, lines 1071-1093; section 12 table, line 849; section 12 note on F4, lines 897-902",
    question_verbatim=("Section 12 (line 849): \"BGT1 again, after finding F4: Reactome reaction 352029 already carries the "
        "step\". Section 14.1 (lines 1089-1093): \"A further option for R9 and R10 (section 12), put to the owner: (iv) one "
        "node for the step, as the owner ruled for the calcium stores on 8 December 2026 (\"one node based on the two "
        "sources\"): keep the Reactome reaction and delete MAR09886 and MAR09873 in the build, or keep the Human-GEM pair "
        "(which separates GABA from betaine, where Reactome uses one \"ligands\" set) and drop the Reactome reaction. The "
        "ruling of 8 December was about the three calcium-store steps and is not precedent here; the question is the "
        "owner's.\" "),
    context=("The held v98 export R-HSA-112316.sbml holds reaction 352029, \"SLC6A12 (BGT-1)-mediated uptake of GABA and "
        "betaine\", at 3 Na+ : 2 Cl- with catalyst SLC6A12 (lines 1079-1084), so \"Human-GEM's MAR09886 and MAR09873 "
        "state the same step a second time\" and at 3:2:1 \"SLC6A12 would load sodium, chloride and charge twice\" (lines "
        "1085-1088). F4 \"is read from the held Reactome v98 export and from the two model files, not from a built graph\"; "
        "whether the importer brings 352029 in as a node \"is for the rebuild's graph to show\" (lines 897-901)."),
    record_recommendation="",
    options=["(iv) keep the Reactome reaction 352029 and delete MAR09886 and MAR09873 in the build",
             "(iv) keep the Human-GEM pair (which separates GABA from betaine) and drop the Reactome reaction"],
    blocks=CH,
    blocks_v5_rebuild="not stated",
    superseded_or_answered=("F4's wording corrected after the check's minor finding 8: read from the export and the model "
        "files, not from a built graph (lines 897-901; section 19.10, lines 1879-1880). The option itself is unchanged and "
        "not answered."),
),
dict(
    label="R11-R14",
    location=F + ", section 3.3, lines 230-249; section 12 table, line 839",
    question_verbatim="Section 12 (line 839): \"MAR00094, MAR07667, MAR01636, MAR08930 (SMVT)\" ",
    context=("The twins MAR09609 and MAR09607 (`biotin[e] + 2 Na+[e] -> biotin[c] + 2 Na+[c]`, no ATP) are unchanged "
        "(lines 234-235). UniProt Q9Y289: \"the stoichiometry of Na(+):substrate is 2:1\"; Uchida 2015's abstract \"does "
        "not state the 2:1 ratio\" (lines 238-244). \"The twins are already nodes on the pin. The removal drops four "
        "ATP-coupled duplicates; no step is lost.\" (line 245)"),
    record_recommendation="Closest to physiology (line 247): \"The twins.\" ",
    options=["each: (i) accept the removal (twin carries the step)",
             "each: (ii) restore the v2.0.1 ATP-coupled form (no source read supports the ATP)"],
    blocks=G1,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R15",
    location=F + ", section 3.4, lines 251-259; section 12 table, line 840",
    question_verbatim="Section 12 (line 840): \"MAR06989 (NIS)\" ",
    context=("v2.0.1's `iodide[e] + Na+[e] -> iodide[c] + Na+[c]` goes; the unchanged twin MAR08924 carries 2 Na+ (lines "
        "253-254). UniProt Q92911: \"iodide(out) + 2 Na(+)(out) = iodide(in) + 2 Na(+)(in)\" (line 256). \"Twin already on "
        "the pin; a thyroid transporter.\" (line 258)"),
    record_recommendation="Closest to physiology (line 258): \"the twin (2 Na+).\" ",
    options=["(i) accept", "(ii) restore the 1 Na+ form (contradicted by UniProt)"],
    blocks=G1,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R16",
    location=F + ", section 3.5, lines 261-281; section 12 table, line 841",
    question_verbatim="Section 12 (line 841): \"MAR01444, and the change to MAR08892\" ",
    context=("\"The twin is a different step. MAR01444 exchanges sodium for potassium; MAR08892 exchanges a proton for "
        "potassium.\" (line 267). UniProt P54707 (ATP12A) lists both activities, so \"the removal drops ATP12A's sodium "
        "mode, which UniProt does state, though at 3 Na+ : 2 K+ and not MAR01444's 2 : 1\" (lines 268-272). ATP12A is an "
        "apical epithelial pump that \"reaches the electrical layer only if flagged brain-expressed, not measured here\" "
        "(lines 273-274)."),
    record_recommendation=("Closest to physiology (lines 275-276): \"For ATP12A, both modes; for the gastric pump, the "
        "proton mode with the proton exported (v2.1.1's MAR08892).\" "),
    options=["MAR01444 (i) accept the removal (the sodium mode is gone from the graph)",
             "MAR01444 (ii) restore v2.0.1's form (its 2 Na+ : 1 K+ matches no source read)",
             "MAR01444 (iii) add ATP12A's sodium mode at UniProt's ratio, 2 K+[e] + 3 Na+[c] + ATP + H2O -> 2 K+[c] + 3 Na+[e] + ADP + Pi + H+, gene rule ATP12A and ATP4B, by reaction_added rows (needs a new reaction id; not drafted as rows, lines 888-889)",
             "change to MAR08892 (i) adopt (proton exported; UniProt's line agrees)",
             "change to MAR08892 (ii) keep the proton in the cytosol"],
    blocks=G1,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R17",
    location=F + ", section 3.6, lines 283-296; section 12 table, line 842",
    question_verbatim=("Section 12 (line 842): \"MAR07629\". Section 3.6 (lines 290-291): \"No ruling of the owner on main "
        "covers MAR07629 by name, so it is proposed here\" "),
    context=("v2.0.1 exports 2 Ca2+ per ATP with every Ca2+ ATPase family; upstream (1116) deprecates it into the PMCA "
        "reaction MAR00119, and \"The twin carries the plasma-membrane step with the right family; the SERCA and SPCA genes "
        "go to MAR20212 to MAR20214\" (lines 286-291). Restoring it leaves \"a second PMCA reaction at 2 Ca2+ per ATP, which "
        "UniProt's and Rhea's 1 Ca2+ per ATP contradict\" (lines 292-293). F2 (engineering): the five (gene, MAR07629) "
        "pairs of HUMAN_GEM_CATALYSIS_REMOVED \"must go when the pin moves\" (lines 294-296)."),
    record_recommendation="",
    options=["(i) accept the removal",
             "(ii) restore it (the build already strips its SERCA and SPCA catalysis, leaving a second PMCA reaction at 2 Ca2+ per ATP)"],
    blocks=G1,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R18",
    location=F + ", section 3.7, lines 298-307; section 12 table, line 843",
    question_verbatim="Section 12 (line 843): \"MAR09941\" ",
    context=("MAR09941 (no gene) and its unchanged twin MAR08796 (GLYAT, RHEA:27850) are the identical equation; upstream "
        "merged duplicates in pull request 1090 (lines 300-302). \"An exact duplicate goes; glycine keeps the twin's "
        "edge.\" (line 306)"),
    record_recommendation="",
    options=["(i) accept", "(ii) restore the uncatalysed duplicate (nothing supports having two)"],
    blocks=G1,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
dict(
    label="R19",
    location=F + ", section 3.8, lines 309-317; section 12 table, line 844",
    question_verbatim="Section 12 (line 844): \"MAR12264, and MAR10119's joined gene rule\" ",
    context=("MAR12264 (`SLC10A1 or SLC10A2`) and MAR10119 (SLC10A1 only) were the identical equation; v2.1.1 keeps "
        "MAR10119 with `SLC10A1 or SLC10A2` (lines 311-312). UniProt gives 2 Na+ per bile acid for both transporters; "
        "\"taurohyocholate is listed for SLC10A1, hyocholate itself for neither\" (lines 314-315). \"Same step, same genes "
        "in total; liver and ileum transporters.\" (line 316)"),
    record_recommendation="",
    options=["(i) accept the removal and the joined gene rule",
             "(ii) keep MAR10119 at SLC10A1 alone and restore MAR12264"],
    blocks=G1,
    blocks_v5_rebuild="not stated",
    superseded_or_answered="",
),
]
