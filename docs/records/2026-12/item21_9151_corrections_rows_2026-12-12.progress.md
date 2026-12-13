# Progress log: pass R9151-ROWS (corrections rows for MAR07634, MAR09886, MAR09873), 12 December 2026

Model check: the system prompt names Fable 5.2 (claude-fable-5-2). Research pass, proposes only; edits nothing but the
record, this log, the rows CSV and the pass folder.

1. Read `git show humangem-v211-ready:configs/human_gem_corrections.csv` (54 rows; working copy at
   scratchpad/fable_queue_1212/R9151_corrections_branch.csv) and
   `humangem-v211-ready:mechanistic_pathway_learning/graph/human_gem_corrections.py` (docstring, parse_corrections).
   Showed: columns kind,row_id,column,pinned_value,corrected_value,source_1,source_2,ruling,note; kinds
   reaction_equation (column "equation", pinned and corrected equations in MAM ids, "<=>" or "->"; "->" sets lower
   bound 0, upper kept), reaction_gene_rule (column "gene_reaction_rule", empty corrected = no gene), reaction_name.
   There is no bounds kind: a direction is set only through the arrow of a reaction_equation row. A reaction cannot
   take both reaction_species rows and a reaction_equation row. Next: the answers record for Nos. 14 to 17.
2. Read answers_item21_sheet_10_to_23_2026-12-08.md, header (sources and licences) and Nos. 14 to 17. Showed: No. 14
   recommends MAR07634 as `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`, no gene, on the pattern of MAR06859;
   Nos. 15 and 16 recommend 3 Na+ : 2 Cl- : 1 inward only for MAR09886 and MAR09873 (upstream writes them reversible);
   No. 17 (keep the pair, leave Reactome 352029 out; GAT1-3 double statement reported, nothing recommended). Next:
   check round 3, the earlier proposed rows, final.json.
3. Read check_round3.md (minor points 1 and 2: Babu et al. 2003, PMID 12930836, LAT3 a system L facilitated
   diffuser; Yamamoto and Newsholme 2000 may show 5-HTP held, not carried), the earlier proposed_rows_2026-12-08.csv
   (its MAR09886 row is the 3:1 form, option R9 (iii), "PROPOSED, not ruled") and final.json lines 80-135 (the 3:1 row
   for MAR09886 and the empty-rule row for MAR03848 are not applied; the three rows of this pass are owed "RESEARCH on
   Fable then BUILD, same branch, before the rebuild").
4. Pinned model: the main checkout's data/raw/Human-GEM/model is not v2.1.1 (yml sha256 3b944902...). The v2.1.1
   files whose SHA-256 equal PINNED_HUMAN_GEM_SHA256 on the branch (yml daee00ca..., xml dc0efd80..., metabolites
   0b7509a3...) are data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/ (also
   .claude/worktrees/agent-aaffac2c214589bc6/data/raw/Human-GEM/model/). Read from the yml there:
   MAR07634 "transport of 5-hydroxy-L-tryptophan (cytosol to extracellular)": MAM01107c -3, MAM01107e +3, MAM01285c +2,
   MAM01371c -2, MAM02039c +2, MAM02040c -2, MAM02751c +2; bounds 0, 1000; NO gene_reaction_rule; rxnFrom HMRdatabase.
   MAR09886 "GABA Transport by Bgt": MAM00970e -1, MAM01442e -2, MAM02519e -3 to c; bounds -1000, 1000; ENSG00000111181.
   MAR09873 "Betaine Transport by Bgt": MAM01393e -1, MAM01442e -2, MAM02519e -3 to c; bounds -1000, 1000; ENSG00000111181.
   MAR06859 (pattern): MAM02354e + MAM02360c -> MAM02354c + MAM02360e, bounds 0, 1000, ENSG00000103257 and ENSG00000168003.
   metabolites.tsv: MAM01107c/e 5htrp, MAM02360c/e leu__L, MAM00970 4abut, MAM01442 cl, MAM02519 na1.
   Consequence: MAR07634 needs one reaction_equation row only; its pinned rule is already empty, so a gene-rule row
   would be refused ("the corrected value equals the pinned one"). Next: how the code applies an equation row; dry run.
5. Code on the branch (68ef14da), `_correct_sbml_reaction` and `_correct_cobra_reaction`: an equation row is compared
   with the held reaction as participants, coefficients and direction; "->" sets reversible="false" and the lower
   bound to cobra_0_bound (cobra: lower_bound 0.0), the upper bound and the gene association are kept. So a row whose
   two equations differ only in the arrow is a valid direction correction. Module exported for a dry run to
   scratchpad/fable_queue_1212/R9151_dryrun/src (git archive, read-only on the branch).
6. Re-read the saved UniProt rows (files on disk, SHA-256 recomputed and equal to the file names):
   data/raw/public_pages/fable_queue_2026-12-08/answers_item21_sheet_10_to_23_2026-12-08_pages/pass/uniprot/7c25bffaffd62ca4.txt
   (Q01650 SLC7A5, entry version 233, requested 2026-12-08T16:41:14Z): "Functions as an obligatory amino acid
   antiporter, mediating the exchange of amino acids and amino acid-related compounds across the plasma membrane
   (PubMed:11557028, PubMed:12117417, PubMed:12225859, PubMed:11847106, PubMed:17896864)"; activity lines are all
   exchanges, among them "L-tryptophan(in) + L-phenylalanine(out) = L-tryptophan(out) + L-phenylalanine(in)" and
   "L-leucine(in) + L-phenylalanine(out) = ..."; 5-hydroxytryptophan is not named in the saved fields.
   data/raw/public_pages/fable_queue_2026-12-08/item21_9151_transmitter_calcium_changes_2026-12-08/pages/uniprot/7edc2e0966f4bdda.txt
   (requested 2026-12-08T01:51:19Z): P48065 SLC6A12, entry version 197: GABA line "4-aminobutanoate(out) +
   chloride(out) + 3 Na(+)(out) = ..." RHEA:70731, Evidence ECO:0000269|PubMed:7589472, PhysiologicalDirection
   left-to-right; betaine line "glycine betaine(out) + 2 chloride(out) + 3 Na(+)(out) = glycine betaine(in) + 2
   chloride(in) + 3 Na(+)(in)" RHEA:71175, Evidence ECO:0000250|UniProtKB:P27799, PhysiologicalDirection
   left-to-right. Q05940 (v213) and P54219 (v203): activity lines serotonin, dopamine, histamine, noradrenaline; no
   5-hydroxytryptophan.
7. Re-read from the source through the PubMed connector (one call, 12 December 2026 15:2x UTC; saved as
   R9151-ROWS_pages/pubmed_connector_abstracts_8_pmids.json, sha256 79bb8396...): abstracts of PMIDs 10350540 (Gomes
   1999), 18757434 (Neels 2008), 10779700 (Yamamoto 2000), 11847106 (Meier 2002, PMC125871), 12117417 (Simmons-Willis
   2002, PMC1222880), 12930836 (Babu 2003), 7589472 (Rasola 1995), 10358010 (Matskevitch 1999). Every sentence the
   8 December answers quote from them is in the abstract as returned today. New from this reading: Gomes 1999 gives
   5-HTP its own saturation curve ("Non-linear analysis of the saturation curves for L-DOPA and L-5-HTP revealed ...
   Km values (in microM) of 72 and 102"), so 5-HTP uptake itself was measured there, not only its inhibition of
   L-DOPA uptake. Next: Meier 2002 full text (PMC), the held Reactome export for reaction 352029, row 9.151.
8. Meier 2002 full text: the PubMed connector returned no full text for PMC125871 ("PMC sent no full text"); second
   route, Europe PMC's REST service through experiments/read_public_page.py
   (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC125871/fullTextXML), answered HTTP 500 at 15:21:57Z and
   15:22:44Z on 12 December 2026 (transient, not a refusal; to be requested again on the same host). Abstract read.
9. Held Reactome v98 export re-read (data/raw/_held_copies_2026-12-04/reactome_v98/R-HSA-112316.sbml, sha256
   9f6c17cf..., fetched 2026-12-04T21:04:13Z): reaction_352029 "SLC6A12 (BGT-1)-mediated uptake of GABA and betaine",
   reversible="false"; inputs ligands of SLC6A12 (BGT-1) x1, Cl- x2, Na+ x3 [extracellular region], outputs the same
   in cytosol; catalyst SLC6A12 [plasma membrane]; note "Together with each amino acid molecule, 3 sodium ions and 2
   chloride ions are taken up."; cites pubmed 10358010 and 7589472 only, so it is a curated reading of the same two
   papers and not an independent measurement.
10. Row 9.151 read in full (awk; 18,992 characters, 8 under the 19,000 ceiling; status cell 1,733). Its status cell
   lists "the corrections rows for MAR07634 (the exchange) and for MAR09886 and MAR09873 (inward only), drafted on
   Fable" under "owed before the rebuild ... on the held branch", and "a source naming MAR07634's gene" under "owed,
   not before the rebuild". The owner's words as the row quotes them: "accept all recommendations except 61. no
   choosing genes by analogy. use option (a) instead".
11. No code on the branch names MAR07634, MAR09886, MAR09873, MAR00052, MAR09604, MAR09603 or MAR06859 (git grep over
   *.py, *.csv, *.json).
12. Saved Kempson, Zhou and Danbolt 2014 full text re-opened (.../pass/pubmed_connector_fulltext_PMC4006062_kempson2014.json,
   sha256 ebce2232...): abstract "mediates cellular uptake of betaine and GABA in a sodium- and chloride-dependent
   process"; body "At the molecular level, the transport mechanism and specific sites that bind and couple betaine
   transport to the movement of Na+ and Cl- ions are not understood." It gives no ratio.
13. NEW, against the accepted ratio's family context. PubMed search (connector) "(BGT-1 OR BGT1 OR "betaine/GABA
   transporter" OR SLC6A12) AND (stoichiometry OR "coupling ratio" OR "charge flux")": 4 hits (28828607, 10358010,
   11241581, 7589472). PMID 28828607, Eskandari, Willford and Anderson 2017 (Adv Neurobiol 16:85, a review in a book
   series; abstract): "recent evidence in support of a 3 Na+: 1 Cl-: 1 GABA coupling stoichiometry for plasma
   membrane GABA transporters (SLC6A1, SLC6A11, SLC6A12, SLC6A13)". Its primary paper, found by an author search:
   PMID 25824654, Willford et al. 2015 (J Membr Biol 248:795; abstract): "We expressed GAT1 and GAT3 in Xenopus laevis
   oocytes"; "our results strongly suggest a 3 Na(+):1 Cl(-):1 GABA coupling stoichiometry for the GABA transporters".
   So the measurement is on GAT1 and GAT3, not on BGT1; the review's abstract extends it to SLC6A12 by family. The 8
   December answer to No. 15 wrote "A PubMed search for further measurements of BGT1's coupling found none"; that
   stays true of measurements on BGT1, but this review names SLC6A12 at one chloride and was not reported. It also
   bears on MAR09613 (GAT1 to GAT3 at 2 Na+ : 1 Cl-), which is outside this pass. Saved:
   R9151-ROWS_pages/pubmed_connector_bgt1_stoichiometry_search.json. Goes to the owner; not settled here.
   Next: write the rows CSV; dry run against the pinned files; record.
14. Rows written: item21_9151_corrections_rows_2026-12-12_rows.csv (three reaction_equation rows, header as the
   table's), by scratchpad/fable_queue_1212/R9151_dryrun/tools/write_rows.py.
15. Dry run (measurement; pinned v2.1.1 files, branch reader 68ef14da exported unedited; 12 December 2026):
   tools/dry_run.py: parse_corrections accepts the branch's 54 rows + 3; correct_sbml_text applies; MAR07634 becomes
   5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e], lower bound cobra_default_lb, no gene; MAR09886 and MAR09873
   become "->" with lower bound cobra_0_bound, SLC6A12 kept; all three balanced in elements and charge;
   corrections_without_their_row empty; only these three reactions differ from the branch table's result (12,749
   reactions both ways); a stale pinned value is refused. tools/dry_run_cobra.py (cobra 0.32.1): the same three
   results, bounds (-1000, 1000), (0, 1000), (0, 1000), check_mass_balance empty for each. No graph was built.
16. Europe PMC, PMC125871 full text: third request 15:27:24Z, HTTP 500 again. Three transient answers on the same
   host; nothing read through a mirror. Owed: request again. The rows cite Meier 2002 by its abstract.
   Next: write the record sections 4 to 9.
17. Record written, sections 1 to 12 (item21_9151_corrections_rows_2026-12-12.md). Status-cell proposal: three
   uniquely-anchored replacements, each fragment counted once in the row, row length 18,992 before and after with a
   16-character date. Next: mechanical self-check of the rows' quotations against the saved copies; then return.
18. Mechanical self-check: the 38 quotations in the three rows are each word for word in a saved copy (the two
   connector files in R9151-ROWS_pages/, the saved UniProt rows, the saved Kempson full text, the held Reactome export,
   check_round3.md, CLAUDE.md, the pinned yml, row 9.151). One sentence of Simmons-Willis 2002's abstract quoted in the
   record ("two of the major L-type carriers in humans") was not in the first saved file and is saved separately:
   R9151-ROWS_pages/pubmed_connector_abstract_12117417_further_sentence.json (sha256 b7ee7c64...). One bullet of the
   record's section 12 reworded.
19. DONE, 12 December 2026. Nothing edited outside the record, this log, the rows CSV and the pass folders; no commit.
   Owed next, by others: the owner's answers to section 9 (one chloride or two; GAT1 to GAT3; the name; the reading of
   No. 14); the session's build of the rows on humangem-v211-ready with the docstring and test (section 10); Opus:
   licences and bibliography entries for Babu 2003, Eskandari 2017, Willford 2015 (section 11); Europe PMC asked again
   for PMC125871 (three HTTP 500 answers today).
