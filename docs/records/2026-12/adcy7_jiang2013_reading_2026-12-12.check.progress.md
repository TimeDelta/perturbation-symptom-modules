# Progress log: substance check of pass N62 (Jiang, Wang and Sternweis 2013; sheet No. 62, decision 9.97)

Check on Fable 5.2 (system prompt names `claude-fable-5-2`), 12 December 2026. Report beside this log:
`adcy7_jiang2013_reading_2026-12-12.check.md`. This check edits only these two files; no commit.

- Step 1. Model checked: Fable 5.2. Read the record and its progress log in full. A mechanical check's log
  (`...mech.progress.md`) is beside them and is another pass's; not touched.
  Next: find the pass folder and the supplied PDF, re-read the paper's text.
- Step 2. Pass folder is the session scratchpad (`.../scratchpad/fable_queue_1212/N62_pages/`); supplied PDF at
  `scratchpad/supplied_papers_1208/pmid23229509_jiang2013.pdf`, SHA-256 57e01b78...e7e2 (matches). Read the licence
  note and the saved PubMed search note. Extracted the PDF text afresh (`scratchpad/check_n62/jiang.txt`) and read all
  seven pages. What it showed: the record's account of cells, constructs, measurement, the "presumably mediated by
  Gβγ" sentence (p. 589), absence of any Gβγ manipulation and of any named G beta or G gamma subunit all hold. Reference
  list counted: 26, as the record says. Small point: the packaging cells are transfected to make the virus (p. 588),
  so "no cell line ... is used" is true of the cells measured, not of the whole procedure.
  Next: read the filed answer to No. 62, the cyclase record's AC7 passages and row 9.97, to test the record's use of
  them (the "three cases", option (a), what is held of Jiang 2008 and Yoshimura 1996).
- Step 3. Read the filed answer to No. 62 (lines 619 to 686 of `answers_cyclase_sheet_2_58_to_65_2026-12-08.md`) and
  the cyclase record's AC7 rows and bullets (lines 264 to 268, 318 to 350, 415 to 436). What it showed: the "three
  cases" are in the answer's part 6 and the cyclase record's option (c) (scavenger, added subunit, Gi-coupled ligand as
  proxy), and "the answer stays (a)" is in part 4: the record uses both correctly. What the record says of Jiang 2008
  (Grk2 PH domain in transfected 293T cells only; attempted and uninformative in RAW 264.7) and of Yoshimura 1996
  (Gβ1, Gγ2 cotransfected, HEK 293, abstract) matches the cyclase record.
- Step 4. PubMed connector, `get_article_metadata` for PMIDs 19549762, 12711600, 11226046, 31562188 (according to
  PubMed), to re-read the abstracts the record's section 6 and its note in section 4 rest on. What it showed:
  Fan 2009 (doi 10.1124/mol.109.057802): "However, cAMP superactivation does not require G betagamma" and PKC epsilon
  "to further stimulate AC5 and AC7": as the record says. Ostrom 2003 (doi 10.1074/jbc.M212659200): "Inhibitors of
  tyrosine kinases, protein kinase C, or Gbetagamma did not alter this cross-talk"; the cross-talk is Gq-Gs (ANG II),
  attributed to AC3 through calcium: the record's "did not need Gβγ" is true but the effect is not a Gi one and is
  assigned to AC3, which the record's "not specific to AC7" understates. Asbóth 2001 (doi 10.1530/rep.0.1210217): the
  quoted phrase is there ("may be active"); the same abstract also says Gi stimulation (clonidine) inhibited
  hCG-induced activity in cells where it concludes "adenylyl cyclase VII is the dominant functional isoenzyme", and
  names only "adenylyl cyclase II and IV subtypes" as "stimulated by betagamma subunits released from G(i)": a
  native-cell observation bearing on the question (weakly, by inference) that the record read and did not report.
  Jung 2019 (doi 10.1242/jcs.232645): "sequentially activating Gα_i_βγ, AC7 and PKA", no subunit named: as recorded.
  Next: an independent search for a source the pass could have missed (full-text search; PubMed with other terms).
- Step 5. Independent search. (a) PubMed connector, two queries with spellings and terms the pass's queries lacked
  ("type VII adenylyl cyclase" and variants with G protein terms, 12 records; adenylyl cyclase in title with isoform,
  Gβγ and Sf9/purified/membranes terms, 4 records); the 11 abstracts not in the pass's note read through
  `get_article_metadata` (PMIDs 16954601, 20363852, 21481845, 15581358, 9034014, 7961850, 8749807, 21635274, 9584209,
  10607934, 9751186; according to PubMed). What it showed: no cell-free Gβγ test of AC7 and no dimer named for AC7.
  Two bear on the record's note about an indirect route: Watson et al. 1994 (PMID 7961850, J Biol Chem 269:28893-8;
  transfected HEK 293; phorbol ester potentiates isoproterenol on type VII, not prevented by pertussis toxin) and
  Haslauer et al. 1998 (PMID 9584209, Mol Pharmacol 53:837-45; native human erythroid progenitors that
  "predominantly express adenylyl cyclase type VII"; thrombin potentiates the Gs response through protein kinase C,
  "in intact, but not in permeabilized" cells).
  (b) Europe PMC full-text search through `experiments/read_public_page.py` (AC7 names AND Gβγ terms AND Sf9 or
  purified AND "adenylyl cyclase" in title): timed out at 15:41:51 UTC (transient), answered at 15:45:09 UTC, 19
  records, saved `scratchpad/check_n62/pages/41a85d3c051e6682.txt` (SHA-256 41a85d3c...c77d). Titles read; abstracts of
  29950405, 36613790, 41653498 read through the connector. None is a Gβγ test of AC7. Bodies not read.
  (c) Europe PMC `PMC3583495/supplementaryFiles`, 15:43:52 UTC: answered 200 with "Article with id PMC3583495 is not
  open access one" (saved `pages/0f409e756c8a126b.txt`): the supplement is not served there. `fullTextXML` for
  PMC3583495 at 15:44:17 UTC: HTTP 500 again, transient, still owed.
- Step 6. Rendered p. 589 of the supplied PDF (`scratchpad/check_n62/p589-3.png`) and looked at Fig. 2: the AC7KO
  trace stays flat after C5a; AC7KO+AC7 and AC7KO+AC2 both give the second peak. The record's account of Fig. 2 holds.
- Step 7. What the graph holds for Gi into ADCY7: `docs/generated/g_alpha_family_balance_measured_v5_after_9_86.json`
  (graph `data/processed/graph_full_neuronal_split_binders_drugs_v5`; file last committed 20 November 2026) lists
  ADCY7 with "Gi/o -": 5 and "Gs +": 2. Not checked on the 9.97 branch or a later build. Bears on the record's
  question 3: with no G beta gamma edge, the only Gi input that graph gives ADCY7 is inhibitory, the opposite sign to
  the macrophage observation.
  Next: write the check report.
- Step 8. Report written (`adcy7_jiang2013_reading_2026-12-12.check.md`): verdict, one blocking finding (B1, the
  sentence "for AC7 neither exists" in the record's section 7), eleven non-blocking (N1 to N11), the rules table,
  what was read and saved. Status: done, 12 December 2026, about 15:50 UTC. Nothing edited but the report and this
  log; no commit. Owed by others: the session, the corrections to the record if it takes them, and N1 re-read on the
  9.97 branch before it goes to the owner; Europe PMC `fullTextXML` for PMC3583495 still owed (HTTP 500 at 15:44:17).
