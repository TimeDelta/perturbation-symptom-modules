# Progress log: fix round 2 of cyclase_gnb5_and_ac3478_2026-12-08.md (after recheck round 1)

Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Research may proceed.

- Step 1 (8 December 2026): copied the record, its bibliography drafts and its saved-pages folder as they stood to
  the scratchpad folder fable_queue_1208/P4_round2_prefix/ before any edit. Next: read the recheck report and record.
- Step 2: read the recheck report (1 blocking F1, 7 minor) and the record whole (534 lines). The record has no
  "Corrections after the check" section yet; one is to be added at the end.
- Step 3: Gao and Gilman 1991 re-read whole at source (Consensus get_full_text by doi 10.1073/pnas.88.22.10178, paper
  id w:416f04c5-604a-457d-8509-6afccca5e06e, characters 0 to 29,343 of 29,343; reply not saved whole, quotations go to
  pages/fix_round2_excerpts_2026-12-08.md). Showed: (a) F1's sentence is there, discussion: "their capacity to be
  inhibited (type I), unaffected (type III), or stimulated (in the presence of G..) (types II and IV) by the G-protein
  f3ry subunit complex" (scan glyphs; Gsα and βγ). The sentence carries no reference number of its own; the results
  cite ref 22 "Tang, W.-J. & Gilman, A. G. (1991) Science, in press" for type II and refs 13, 21, 22 for type I. The
  paper itself tests only type IV and type I (Table 2), not type III. (b) Minor 3 is right: Fig. 2B legend "One
  microgram of poly(A)+ RNA from each tissue was used for polymerase chain reaction"; no species is given for the
  tissue RNA anywhere in the text served; "rat" is said only of the testis cDNA library.
- Step 4: Tang and Gilman 1991: Consensus get_full_text by doi 10.1126/science.1962211 answered "blocked: not open
  access, retracted, or no open-access copy held" (same as the recheck). PubMed connector metadata for PMID 1962211
  re-read: abstract "In the presence of Gs alpha, the alpha subunit of the G protein that activates adenylyl cyclase,
  one form of adenylyl cyclase was inhibited by beta gamma, some forms were activated by beta gamma, and some forms
  were not affected by beta gamma." No type named. MeSH includes Cattle, Rabbits, Recombinant Proteins. No PMC id.
- Step 5: Simonds and Zhang 2000 (PMID 10812978) abstract re-read (PubMed connector): "The G beta 5 isoform exhibits
  novel properties in its activation of effector pathways such as MAPK, phospholipase C-beta, and adenylyl cyclase type
  II when compared to G beta 1. Recently specific native complexes between G beta 5 and the regulator of G protein
  signaling (RGS) protein-7 (RGS7) and between G beta 5L (a splice variant with a 42 amino acid N-terminal extension)
  and RGS9 have been isolated from different retinal fractions." Minor 6 is right.
  Next: re-read Diel et al. 2006 and Jiang et al. 2007 at source, Jiang et al. 2008 sentence, the 8 November record
  line 707 on origin/main, and where D2 "Option a" is recorded.
- Step 6: Diel et al. 2006 re-read at source (Consensus get_full_text by doi 10.1074/jbc.M511045200, characters 0 to
  39,931 of 41,766). Showed: "at the time of construction, ACIII was not described to be regulated by Gβγ. In Fig. 5,
  we could show for the first time that ACIII was not neutral but was inhibited by Gβγ"; Fig. 5B assay has forskolin,
  calmodulin and Ca2+ and no Gαs; no Gβγ test of ACIII under Gαs is reported; the paper gives no reference for the
  earlier "neutral" description; its refs 9 and 10 are Tang and Gilman 1991 and Gao and Gilman 1991; Gilman supplied
  the cDNAs for ACI, II, III and the Gβ1 and Gγ2 baculoviruses (acknowledgments).
- Step 7: Jiang et al. 2008 sentence ("Similar experiments have been attempted in RAW 264.7 cells, but apparent lower
  expression of the domains curtailed any significant effects, including attenuation of known responses such as the
  Gi-mediated stimulation of Ca2+ by C5a through its βγ subunits") re-read in the check's saved copy of the Consensus
  full text, fable_queue_1208/P4_check_pages/consensus_jiang2008_duan2010_fulltext_2026-12-08.txt line 68. Minor 2 is
  right.
- Step 8: Jiang et al. 2007 re-read at source (Consensus get_full_text by doi 10.1074/jbc.M609695200, characters 0 to
  39,891 of 42,686). "we examined the cAMP responses in primary macrophages derived from mouse bone marrow ...
  (supplemental Fig. S7)"; S1P only. Minor 7 is right.
- Step 9: origin/main is at 5a6cd9966d. The 8 November record (docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md)
  lines 707-709, 259 and 199 read with git show; they are as the recheck says. docs/open_decisions.md on origin/main:
  0 matches for "Option a"; D2 is at questions1207/owner_answers_1208.md line 77 (scratchpad) and the queue README
  line 153. Minor 4 is right.
- Step 10: second routes to Tang and Gilman 1991's full text. OpenAlex record read with read_public_page.py at
  07:12:59 UTC, saved pages/58adcac909586fcb.txt (SHA-256 58adcac9...568a): closed, no repository copy. doi.org ->
  www.science.org at 07:13:23 UTC: robots file disallows; refusal, respected, nothing saved. So the conditions of the
  1991 test of type III stay unread; the owner's copy of Science 254:1500-3 would close it.
- Step 11: wrote pages/fix_round2_excerpts_2026-12-08.md (every passage of this round). All eight findings confirmed;
  none disputed. Next: edit the record (anchored replacements), then the bibliography notes, then the Corrections
  section.
- Step 12: record edited in place by uniquely-anchored replacements (scripts in the scratchpad folder
  fable_queue_1208/P4_fix2_work/: edit_round2.py, edit_round2b.py). Changed: head note (eleven findings; a second-round
  note); section 0 (where D2 is recorded); 1.4 (Simonds and Zhang bullet); 2.1 (a new "AC3, against" table row, a new
  bullet on the AC3 disagreement, Jiang 2007 system cell, point (ii) of the macrophage bullet); 2.2 (ADCY3 reading);
  2.3 (both ADCY3 rows carry the disagreement); 2.5 (AC4 "rat" removed from the mRNA; pointer for Gβ5); section 5
  (science.org refusal, the route paragraph, two "not verified" lines); section 6 (question 2 rewritten with options
  (a) to (d); new question 9 on the route); section 7 (two new files); new last section "Corrections after the check
  (8 December 2026)". Rows, sign and relation of 2.3 unchanged. The barred word is absent from all files written.
- Step 13: bibliography drafts: notes of tang1991type, gao1991cloning, diel2006gbetagamma and simonds2000new extended;
  no field changed (diff of non-note lines against the prefix copy is empty); braces balance.
- Step 14: no finding disputed, so no line is added to the recheck report.
- Done. Still open, for the owner: Tang and Gilman 1991 full text (Science 254:1500-3) for the type III test;
  question 9 (the Consensus route); Jiang et al. 2013 full text (Europe PMC 500s, to be requested again).
