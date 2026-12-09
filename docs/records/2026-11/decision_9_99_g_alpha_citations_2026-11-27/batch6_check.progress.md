# Progress log: check of batch 6 (decision 9.99 pass)

Fable check, 27 November 2026, model claude-fable-5-2. Nothing in the repository or the batch files is edited.

- Step 0. Read batch6_report.md, batch6.csv header and counts (462 lines; verdicts 13 supports / 228 family / 185 does
  not support / 24 not about / 12 unread). No earlier batch6_check log existed. Next: coverage against the table.
- Step 1. Coverage. configs/admitted_receptor_g_alpha_coupling.csv holds 140 rows for the 13 receptors, expanding to
  462 (receptor, G alpha gene, family, role, PMID) items; batch6.csv holds exactly those 462 (none missing, extra or
  twice). Script batch6_check_work/units.py. Selection: 209 lines with "does not support" (185) or "not about this
  receptor" (24) and every fifth of the other 253 (50) = 259 lines, 85 units over all 44 PMIDs
  (batch6_check_work/units.json). Next: abstracts for the 44 PMIDs through the PubMed connector.
- Step 2. PubMed connector, get_article_metadata, all 44 PMIDs in three calls (15, 15, 14). Not saved to disk by the
  connector; the 14 of them in batch6_pages/pubmed_metadata_batch3of3.json are the same records. Each PMID is the
  paper its line describes (title, first author, journal, year read from the record); 9578584 is Davis et al. 1998,
  "Melting of a DNA hairpin without hyperchromism", Biochemistry 37(19):6975-8, as the batch says. Abstract-held units
  compared by reading, string against abstract: every quotation is in the PubMed abstract word for word (ellipses
  mark omissions; "0. 26 nM" and "G1 [sic]" are PubMed's own text). Points to write up: (a) 12506116 Sudo 2003,
  RXFP2 "not about this receptor": the abstract also reports a chimeric LGR7/8 "with the ectodomain from LGR7 but the
  transmembrane region from LGR8" that "maintains responsiveness to relaxin ... based on ligand stimulation of cAMP
  production" - bears on the Gs lines; (b) 7981210 An 1994 PTGER3 Gq/11: pertussis-toxin-insensitive calcium rise,
  fails only by the batch's calcium convention; (c) 7532011: sulprostone "binds only to the EP1 and EP3 receptor
  subtypes", the sentence is about EP1 and EP3 together; (d) 11976386: "5-HT(2) receptors", 2A or 2C not separated.
  Next: full-text units against saved pages (11416224, 12711604, 12496283, 17876302, 23554393), then GtoPdb JSON.
- Step 3. Full-text units against the saved pages (batch6_check_work/pages.py). 11416224 (50afe6f6cd06ebb3.txt),
  17876302 (f828c30d78fdba2c.txt), 23554393 (cd0d8985db8e5e8d.txt): every fragment found word for word; the Ryberg
  sentence sits in Results after "suggesting that Gi G-proteins are not involved downstream of GPR55". Lewis page
  searched for phospholipase, inositol, calcium, Gq, pertussis: none but "G protein-coupled". 12711604 and 12496283
  (consensus_lepoul2003_brown2003.txt): fragments found; the saved text renders alpha and gamma as PDF glyphs
  ("G␣ 16", "GTP␥S") and splits "h GPR43", so the batch's strings are transliterations of that text.
- Step 4. GtoPdb JSON in batch6_pages re-read for report section 3: target 244 ref 20476 = PMID 9578584 with the Davis
  authors (both mechanisms); target 14 primary 7608168, 2841607, secondary 17065363, 17392404; target 213 Gq/11
  secondary 15450949 only; target 324 primary 17609252, 17291397, secondary 16186116, 17452627; target 352 comment
  "unlike RXFP1 does not couple to G<sub>i3</sub>"; target 342 Gq/11 secondary 7981210 and 19769944; refs 20558 =
  17604017, 20559 = 7427106, 11667 = 18263732, 11668 = 17906678. All as the report says.
- Step 5. PubMed connector, get_article_metadata for 9578554, 17604017, 7427106, 18263732, 17906678: 9578554 is Wang
  S, Hashemi T, Fried S, Clemmons AL, Hawes BE, Biochemistry 37(19):6711-7, doi 10.1021/bi9728405, abstract holds
  "GalR2 is capable of stimulating signaling which is consistent with activation of Go, Gq/G11, and Gi"; 17604017 is
  Lassiter 2007 Dev Biol (Wnt); 7427106 is Elmes 1980 Br Med J letter "Tardive dyskinesia"; 18263732 Lauckner 2008
  holds GtoPdb's sentence about Gq and G12; 17906678 is Brown 2007 review. Report items 1, 2 and 9 confirmed.
- Step 6. PubMed connector, get_full_text_article PMC409917 (Kawamura 2004): "PMC sent no full text", as the batch
  found. Not a refusal by a site; nothing new read. Next: write batch6_check.md.
- Step 7. Wrote batch6_check.md (sections 1-7; unit table from batch6_check_work/table.py). Tally by line: confirmed
  249, corrected 10 (C1, Sudo 2003 on RXFP2), not found 0. Done.
