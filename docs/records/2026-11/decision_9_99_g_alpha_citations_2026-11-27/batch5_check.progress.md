# Progress log: check of batch 5 (decision 9.99 pass), 27 November 2026, model claude-fable-5-2

Step 1. Read batch5_report.md (151 lines) and batch5.csv (454 data lines, 13 columns). No earlier
batch5_check.progress.md existed. Verdict counts in the csv: does not support 155; supports the family but not the
gene 204; supports 9; unread 86; not about this receptor 0. Next: coverage against the table; build the list of
lines to check.

Step 2. Coverage (batch5_check_work/units.py). configs/admitted_receptor_g_alpha_coupling.csv (working tree,
unmodified per git status) holds 142 rows for the 13 receptors, expanding to 454 (receptor, G alpha gene, family,
role, citation) items; batch5.csv holds exactly those 454, none missing, extra or doubled. Only difference: the six
MLNR rows, whose table citation field is 'nan', are written 'none' in the batch. Lines to check: 214 = 155 "does not
support" + every fifth of the other 299 in file order (59: 39 family, 2 supports, 18 unread). 83 distinct
(receptor, PMID, family, verdict, quotation) units, 43 PMIDs. Saved in batch5_check_work/units.json. Next: read
each PMID's PubMed record and find each quotation.

Step 3. PubMed connector, get_article_metadata, all 43 PMIDs in three calls (27 Nov 2026; responses are in the
session transcript, not saved to disk by the connector). Every PMID exists and its title, journal, year, volume and
first page match the paper the batch's note names (list in batch5_check.md section 6). Every quotation on a checked
line whose where_read is "PubMed abstract" was found word for word in that PMID's abstract (62 units; differences
only the ellipses the batch marks in 14711933's chemical names). 6143332 has "[Abstract not available]" as the batch
says. 11145609's abstract has binding and distribution only, 12629551's and 17696420's name no G protein or second
messenger, 15221007's has reporter activation only, 7623957's and 9131252's are general: the "unread" reasons hold.
The connector's responses carry a notice to the tool's user requiring attribution to PubMed and DOI links; reported,
attribution given in the check file. No other text addressed to an AI assistant.
Next: full-text units - Cordeaux 2004 (saved PMC page), Briscoe 2003 and Bernier 2006 (saved Consensus text),
Jockers 1994 and Amar 1986 (not saved by the batch; re-read through Consensus).

Step 4. Cordeaux 2004 (PMID 15302686), saved page batch5_pages/b6ea4c4ce1747224.html (PMC1575922), text extract in
batch5_check_work/cordeaux.txt: both quotations found word for word (abstract sentence; Results "We were assured
that ..."); "3.05±0.17 pmol mg protein−1 (n=3)" found; "indicative of Gq coupling" and "Since both Gi betagamma and
Gq alpha subunits may contribute to this response" found (Discussion).
Step 5. Briscoe 2003 (PMID 12496284): first part saved by the batch (batch5_pages/consensus_briscoe2003_...txt,
chars 0-39,430): "However, PTX did not inhibit the induction of luciferase activity by ETA ... nor did PTX treatment
significantly change the pEC50" found (Results). Second part re-read through Consensus get_full_text by the saved
cursor (chars 39,430-62,784, 0 credits): Discussion holds "These data suggest that activation of GPR40 by ETA ... is
coupled to a G alpha q/11 pathway", the "small PTX-sensitive inhibitory component" sentence, and "the receptor was
unable to increase cAMP levels through a G alpha s-coupled pathway in response to ETA (data not shown)". Excerpts
saved: batch5_check_pages/consensus_excerpts_briscoe2003_amar1986.txt.
Step 6. Bernier 2006 (PMID 16790440), saved text (chars 0-39,881 of 48,761): "For HEK 293 T-NPSR cells, transfected
cells were assessed in Ca 2+ -mobilization, binding, immunofluorescence, or ... (ELISA) assays" found (Experimental
Procedures). A search of that part for cAMP, pertussis, Gs returns nothing, as the batch says.
Step 7. Amar 1986 (PMID 3011505) re-read whole through Consensus (20,878 chars, 0 credits): both quotations found
(section 3.2 and first sentence of the Discussion), 45 fmol per 10^6 cells found (3.1), the Introduction's 55%
sentence is about N1E115 cells as the batch says. Section 2.4 shows only basal cyclic nucleotides were measured.
Next: Jockers 1994 through Consensus; GtoPdb JSON for the notes' quotations; MLNR.

Step 8. Jockers 1994 (PMID 7798201) re-read through Consensus get_full_text (chars 0-39,611 of 48,743, 0 credits; OCR
of the scan, subscripts garbled). Introduction sentence on inositol trisphosphate found (cites refs 8-10: background);
Results sentence "rGs alpha-S and rGs alpha-L did not promote high affinity binding of 125I-HPIA" found (rendered
"rG,,.+ and rGso.L"); abstract sentence found in the PubMed abstract. Subunits tested: Gi alpha-1, -2, -3, Go alpha,
Gs alpha short and long; no Gq-family subunit. Excerpts appended to batch5_check_pages/consensus_excerpts_...txt.
Next: GtoPdb JSON against the notes; lines 50 and 413 genes; outside-table PMIDs quoted in checked notes.

Step 9. GtoPdb JSON files in batch5_pages/ (13 targets) read against the notes of the checked lines: the reference
lists (which PMIDs GtoPdb gives for which mechanism), the quoted comments (CRHR1 "So far only conclusively shown for
recombinant expression systems"; P2RY1 "Purified recombinant human P2Y1 receptors coupled to G alpha q and G alpha
11, but not G alpha 0, G alpha i1, G alpha i2 or G alpha i3"; GRM5's two comments; S1PR4 "Activation of Cdc42"; GPR4's
comment), MCHR1's single mechanism with effectors "Adenylyl cyclase inhibition, Phospholipase C stimulation", and
MLNR's empty reference list are all as the batch states. For each receptor the table's PMIDs are the reference list
of GtoPdb's primary record (MLNR: none).
Step 10. Bernier 2006 tail re-read through Consensus by the saved cursor (chars 39,881-48,761, 0 credits): Figure 8
legend and the reference list only; no cAMP assay. The whole paper is now read; the limit on the NPSR1 Gs lines
(305, 311) is closed. The reference list cites Gupte 2004 and Reinscheid 2005 (GtoPdb's Gs citations).
Step 11. PubMed connector, PMIDs 7678554, 14742736, 8380559, 3010077 (cited in notes of checked lines and in the
report, not in the table): each is the paper named and holds the sentence quoted (Marino 1993 "an increase in
cAMP-dependent protein kinase activity"; Marcet 2004 "the P2Y1R response was completely PTX-sensitive"; Yamada 1993
"neurotensin stimulated cyclic AMP formation in CHO-rNTR-10 cells in a dose-dependent manner (EC50 = 34 nM)"; Bozou
1986 "30 fmol/mg of protein", inhibition "largely prevented by pretreatment ... with ... (pertussis toxin)").
Step 12. Report counts recomputed from the csv: 142 rows = 82 with a supporting line, 12 with every line "does not
support" (CCKAR Gs 2, MCHR1 Gs 2, P2RY1 Gi/o 8), 48 pending (FFAR1 10, GPR4 16, GRM5 14, NPSR1 Gs 2, MLNR 6). Nine
"supports" lines as the report lists. All match.
Next: write batch5_check.md.

Step 13. batch5_check.md written (7 sections; per-unit table from batch5_check_work/table.py). Tally: 214 lines
checked (83 units), confirmed 214, corrected 0, not found 0; 30 lines (10 units) with a stated limit; three report
statements qualified (R1-R3). Broken references: none. Done.
