# Progress log: check of batch 8 (decision 9.99 pass)

Fable check, 27 November 2026, model claude-fable-5-2. No earlier log existed at this path. Nothing in the repository
or the batch files is edited. Work files in `batch8_check_work/`, pages in `batch8_check_pages/`.

1. Read `batch8_report.md` (226 lines) and `batch8.csv` (464 data lines, 44 receptor-citation items, 14 receptors).
   Verdict counts recomputed: 3 supports, 205 family, 158 does not support, 22 not about this receptor, 76 unread -
   as the report's section 2 states.
2. Coverage (`batch8_check_work/units.py`): `configs/admitted_receptor_g_alpha_coupling.csv` (working tree clean
   against HEAD 342c8b8) holds 136 rows for the 14 receptors, expanding on `|` to 464 (receptor, gene, family, role,
   citation) items; batch8.csv holds exactly those 464, none missing, extra or doubled. P2RY6's cell is `nan`.
3. Lines to check: 158 "does not support" + 22 "not about this receptor" + every fifth of the other 284 in file
   order (56: 41 family, 15 unread) = 236 lines, 80 units (receptor, citation, family, verdict, quotation), 43
   citations. Saved as `batch8_check_work/units.json`. Next: print units, then PubMed records for each PMID.
4. Europe PMC REST search for the 41 PMIDs on checked lines (one request, `experiments/read_public_page.py`; robots
   allowed, HTTP 200). Saved `batch8_check_pages/b8ef95ee16966e0b.txt` (SHA-256 b8ef95ee...a83e). 41 of 41 records
   returned. `batch8_check_work/match_epmc.py`: all 71 units whose line names "PubMed abstract" have every part of
   their quotation in the Europe PMC abstract, character for character after stripping markup and whitespace (parts
   split at the batch's " ... "). Record list in `batch8_check_work/epmc_records.txt`. Next: the same PMIDs through
   the PubMed connector, for identity and for reading who each sentence is about.
5. PubMed connector, PMIDs 8995267, 14551227, 9717730, 2123189, 7565624, 7651369, 8819477, 8647116, 8679694,
   12037135, 12084572: each record is the paper the note names (Olah 1997; Chernogubova 2004; Large 1998; Siciliano
   1990; Felder 1995; Slipetz 1995; Showalter 1996; Bouaboula 1996; Shire 1996; Howlett 2002; Brown 2002). Read whole.
   - 8995267: abstract is Gs only; no PLC/Gq. ADORA2A Gq/11 "does not support" holds.
   - 14551227: beta3 in mouse brown adipocytes, cAMP, cholera toxin; no pertussis toxin, no Gi. Gi/o "does not
     support" holds.
   - 9717730: HSL expression in human fat cells; no beta3-adrenoceptor in title, abstract or MeSH (MeSH has
     Isoproterenol). "not about this receptor" holds.
   - 2123189: pertussis-toxin-sensitive C5a binding, neutrophil membranes; nothing on Gq/G16. Both verdicts hold.
   - 7565624, 7651369, 8679694: inhibition of cAMP only (7651369: "did not increase either cAMP production"). Gs
     "does not support" holds; Gi/o family holds for 7565624 and 7651369 (pertussis toxin).
   - 8819477: "Sodium and a GTP analog" only; no family. Holds for both Gi/o and Gs.
   - 8647116: pertussis toxin blocks MAP kinase; nothing on cAMP stimulation. Both hold.
   - 12084572: MAP kinase activation, no toxin, no G protein in the abstract. Holds on the abstract.
   Next: PubMed connector for the next PMIDs.
6. PubMed connector, PMIDs 21753081, 10851239, 12574419, 17078925, 17284443, 12220620, 12606634, 21378163, 12702704,
   12208495: each is the paper its note names (Carnini 2011; Heise 2000; Ignatov 2003; Meyer zu Heringdorf & Jakobs
   2007; Tanaka 2007; Uhlenbrock 2002; Ammoun 2003; Dalrymple 2011; Hoang 2003; Holmqvist 2002). Read whole.
   - 21753081: "coupled to a pertussis toxin-insensitive G(q) protein", about CysLT2 in HUVECs. Gq/11 family holds;
     Gi/o "does not support" holds.
   - 10851239: calcium only, recombinant human CysLT2 in oocytes and HEK293T. Both "does not support" hold; the
     Gq/11 one rests on the batch convention (calcium alone not counted).
   - 12574419: pertussis toxin blockade, GPR12 in CHO and oocytes. Gi/o family holds; Gs "does not support" holds.
   - 17078925: review; abstract names no family. "unread" holds.
   - 17284443: GPR12 neurite outgrowth "depend on G(s)"; nothing on Gi/o. Both hold.
   - 12220620: dual Gs / Gi coupling of gpr3, gpr6, gpr12 in HEK293. Both family lines hold.
   - 12606634: calcium only, human OX1 and OX2 in CHO. All three "does not support" hold on the abstract.
   - 21378163: abstract mentions "inositol phosphate signaling"; full text to be checked on the saved page.
   - 12702704: PTX experiment is in HEK cells expressing "either" OX1R or OX2R; the abstract's PTX sentence does not
     say which receptor. Gq/11 family line holds as the batch reads it, with that limit (L). Gs holds.
   - 12208495: inositol phosphates and calcium only. Gi/o and Gs "does not support" hold.
   Next: remaining PMIDs through the connector.
7. PubMed connector, PMIDs 11549701, 11600545, 9491897, 18599270, 8702611, 10493819, 11040035, 19679818, 18297070,
   19386608: each is the paper its note names (Karteris 2001; Randeva 2001; Sakurai 1998; Tang 2008; Gilchrist 1996;
   Kuehn (Kühn) & Gudermann 1999; Ishii 2000; Lee 2009; Pasternack 2008; Yanagida 2009). Read whole.
   - 11549701: human fetal adrenal expresses orexin type 2 receptor mRNA and no type 1; "orexin A (100 nM) increased
     the labeling of G(s) and G(i), but not G(o) and G(q)". Gq/11 "does not support", GNAO1 "does not support", Gs
     family and Gi/o family all hold. The attribution to OX2R rests on OX1R not being detected.
   - 11600545: adult adrenal, "but not G(o)". GNAO1 "does not support" holds.
   - 9491897: no coupling statement in the abstract. "unread" holds.
   - 18599270: recombinant human OX2R in HEK-293, dominant-negative G proteins, Gq, Gs, Gi. Family lines hold.
   - 8702611: "presumably via Gs and Gq" is an introductory statement about the receptor; the paper's own data are
     cAMP and inositol phosphate induction by the rat receptor. Family lines hold as effector-only (the note says so).
   - 10493819: alpha q or alpha 11 "did not reproduce the PLC activation by the LH receptor"; murine receptor in Sf9.
     Gq/11 "does not support" holds.
   - 11040035: mouse LPA2 in B103; inositol phosphates, cAMP inhibition; "multiple G-proteins" not named. Holds.
   - 19679818: G alpha i and G alpha 12/13; nothing on Gs. Gs "does not support" holds on the abstract.
   - 18297070: no family named in the abstract. "unread" holds.
   - 19386608: full text to be checked on the saved PMC page.
   Next: last PMIDs through the connector, then saved full-text pages and GtoPdb JSON.
8. PubMed connector, PMIDs 12615958, 9504401, 9742207, 10601267, 15363951, 9177352, 9462300, 8179609, 11459843,
   9826060, 8903968: each is the paper its note names (Brink 2003; Capra 1998; Gaudreau 1998; Haribabu 1999; Sabirsh
   2004; Yokomizo 1997; Carrasco 1997; Ito 1994; Palanche 2001; Catalioto 1998; Stratowa 1995). Read whole. With
   steps 5-7 that is all 41 PMIDs on checked lines plus 12037135; every PMID is the paper cited.
   - 12615958: review, no family in the abstract. "unread" holds.
   - 9504401: cysteinyl-LT antagonists, [3H]-LTD4 binding, human lung and bronchi; no LTB4, no BLT receptor in title,
     abstract or MeSH. "not about this receptor" holds.
   - 9742207: BLTR in COS-7 gave no IPs with endogenous G alpha q and G alpha 11; title "but not alphaq or alpha11".
     Gq/11 "does not support" holds for GNAQ and GNA11 (gene list to check). Gi/o family line: the quotation on the
     line carries no alpha i result; the support is the title alone, as the note says (limit).
   - 10601267: BLTR in RBL-2H3, partial Ptx sensitivity. Both family lines hold.
   - 15363951: BLT1 in HeLa; the abstract attributes the calcium release to IP3 ("IP3 mediated calcium release")
     but reports no inositol phosphate measurement, no toxin, no G protein. "does not support" holds under the batch
     convention; limit noted (an IP3 attribution is more than a bare calcium rise).
   - 9177352: InsP3 accumulation, cyclase inhibition, Ptx-sensitive chemotaxis in CHO. Both family lines hold.
   - 9462300, 8179609: Gq only; nothing on Gs or cAMP. Gs "does not support" holds. 8179609 Gq/11 family holds.
   - 11459843: quotation is from full text (Consensus); to verify.
   - 9826060: IP3, Ptx-insensitive; no cAMP. Both hold.
   - 8903968: TRE-luciferase reporter only. Both "does not support" hold under the convention.
   Next: gene lists of the split units; saved full texts (Dalrymple, Yanagida); Palanche; GtoPdb JSON; Skeberdis.
9. Saved full texts (`batch8_check_work/fulltext.py`, text written to `batch8_check_work/fulltext_21378163.txt` and
   `fulltext_19386608.txt`; SHA-256 of both html files recomputed and equal to the digests the lines name).
   - Dalrymple 2011, PMC3089514 (119e141d...): quotation found word for word as the first sentence of Results,
     "Inositol Phosphate Signaling". The assay is in COS-7 cells (Experimental Procedures, "Inositol Phosphate
     Assays"). The whole page text has no "pertussis", "PTX", "cAMP", "Gq", "Gi" or "Gs". Gq/11 family (effector
     only) holds; Gi/o and Gs "does not support" hold.
   - Yanagida 2009, PMC2719412 (51c91ff0...): Gi/o quotation found word for word (Discussion). Gs quotation: second
     part found word for word (Results, before Fig. 1); first part found with "chimeric α subunit" where the batch
     writes "chimeric alpha subunit" (rendering). The sentence the batch's ellipsis skips: "However, when the cells
     transfected with Gs/13 were treated with PTX, LPA significantly increased the cAMP level in a dose-dependent
     manner (Fig. 5). In B103-vector cells, there was no significant change in cAMP levels even after the
     transfection of Gs/13 and treatment with PTX (Fig. 5)." (Results, "Adenylyl Cyclase Activation by p2y5 through
     a Gs/13 Chimeric Protein").
     * Gs "does not support" holds: no cAMP rise without the chimera, no CRE reporter activation.
     * Gi/o "does not support": the note's "the paper measured no Gi/o coupling" understates the source. The paper
       measured a p2y5-dependent pertussis-toxin effect (above) and reads it as "PTX-sensitive G proteins (possibly
       Gi/o family G proteins) might modulate the signaling of p2y5, although the precise mechanism is unclear".
       CORRECTION to the note (8 lines: 330, 333, 336, 342, 348, 351, 354, 357). The verdict stands only as the
       authors' own hedge; the same kind of observation (pertussis toxin enhancing a cAMP response) is counted as
       family support on the GPR12 lines from Uhlenbrock 2002, where the authors assert the coupling.
     * Pasternack lines (326, 332, 341, 350): the note says the saved page does not let reference 30 be confirmed.
       It does: the page's reference list has "30. Pasternack S. M., von Kügelgen I., Aboud K. A., ... (2008) Nat.
       Genet. 40, 329– 334", which is PMID 18297070 (PubMed: Nat Genet 40(3):329-34). CORRECTION to the note. The
       verdict "unread" holds: what Yanagida says of it is second-hand.
   Next: Palanche 2001 through Consensus (free re-read); Hoang 2003 full text for which receptor the PTX test used;
   Skeberdis 1999 in PubMed; GtoPdb JSON for targets 30 and 326.
10. Palanche 2001 through the Consensus connector (DOI 10.1074/jbc.M104363200, chars 0-39,928 of 53,406; 0 credits
    charged). Quotation found in Results, "Effects of PKA Activators and Inhibitors on TR1-NKA Binding and Calcium
    and IP3 Responses", last sentence: "PKA and PKC effectors have similar effects on IP 3 responses evoked either
    by TR1-NKA or TR7-NKA-(4 -10) (Fig. 4 E )." (spacing is the connector's rendering). IP3 was measured by
    radioreceptor assay in HEK 293 cells expressing the EGFP-labelled NK2 receptor (Experimental Procedures, "Inositol
    Triphosphate Determination"; Fig. 4E legend). No G protein is tested; "G q -mediated intracellular calcium
    release" in the Introduction is a general example. Line 448 Gq/11 family (effector only) holds. Excerpts saved in
    `batch8_check_pages/consensus_excerpts_palanche2001.txt`.
11. Hoang 2003 full text (DOI 10.1152/jn.00001.2003): Consensus answered "blocked: not open access", 0 credits. No
    PMC copy (Europe PMC record has no PMCID). Not read; the limit of step 6 stands for lines 186 and 250: the
    abstract's pertussis toxin sentence does not say whether the HEK cells carried OX1R or OX2R.
12. ADRB3 title citation. PubMed connector searches: "Skeberdis[Author] AND 1999[pdat]" returned 0 records;
    "Skeberdis VA[Author] AND beta3 adrenergic L-type calcium current atrial" returned 18704193 (Skeberdis ...
    Jurevicius, Fischmeister 2008, J Clin Invest 118:3219-27, human atrial myocytes) and 24531741 (Treinys ...
    Jurevičius, Skeberdis 2014, J Membr Biol 247:309-18, human ventricle). So PubMed holds no 1999 record, as the
    batch says; the batch's "the one PubMed record by these authors on the subject" misses 24531741 (two of the
    three authors, ventricle not atrium). The saved `batch8_pages/gtopdb_target_30_transduction.json` gives more
    than a title for reference 1029: "title": "Biophys J", "year": 1999, "volume": "76", "pages": "A343-A343",
    "authors": "Skeberdis VA, Jurevicius J, Fischmeister R", under the Gs mechanism only. CORRECTION (addition) to
    the note on lines 16 and 25: the item is a single page, A343, of Biophysical Journal volume 76 - by its page
    number a meeting abstract (my reading of the "A" pagination; no quotation behind it). "unread" holds.
13. GtoPdb JSON: target 326 (P2RY6) primary Gq/G11 mechanism has "refs": [] - line 434 confirmed; the table cell is
    `nan` (configs csv lines for P2RY6). Target 322 (HCRTR2) has one mechanism, "Gq/G11 family", primary, as the
    notes say.
14. Report counts recomputed from batch8.csv: 136 rows; 98 with a supporting line, 18 with every line failing
    (CYSLTR2 8, ADORA2A 4, C5AR1 4, PTGFR 2), 20 pending (ADRB3 8, P2RY6 6, CNR2 2, LPAR2 2, LPAR6 2); the three
    "supports" are lines 327, 372, 445. All as the report states. Of the 180 failing lines checked, 160 rest on an
    abstract and 20 on a saved full text. Next: table of units and the check report.
15. Wrote `batch8_check_work/table.md` (80 units, 236 lines: confirmed 222 of which 50 with a limit, corrected 14, not found 0) and `batch8_check.md`. Done.
