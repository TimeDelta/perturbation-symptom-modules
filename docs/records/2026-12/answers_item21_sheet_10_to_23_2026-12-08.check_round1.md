# Verification round 1 of `B_item21_L_U_R.md` (answers to sheet Nos. 10 to 23)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`). Independent check of the Fable pass's answers before the session
brings them to the owner. Nothing in the repository was edited; nothing was committed. The progress log is
`B_item21_L_U_R.verify_round1.progress.md` beside this file; a recount script is in `B_verify1_work/`, one page read
here is in `B_verify1_pages/`.

**Verdict: fix.** Three blocking findings, each a small correction to wording or to one recommendation's form; no
quotation is wrong and no number fails to reproduce. Twelve of the fourteen answers stand: six as written (Nos. 13, 18,
19, 21, 22, 23) and six with a minor addition (Nos. 10, 11, 15, 16, 17, 20). The blocking findings are in Nos. 12
and 14.

## 1. What was checked and holds

- **Questions.** All fourteen (Nos. 10 to 23) are answered, each in the six-part form; each question quotation
  matches the sheet (`owner_questions_1208.md`, lines 201 to 427).
- **The owner's words of 8 December** ("1 group 1 and the changed reactions only", "2 have Fable answer the cyclase
  questions", "3 accept suggestions", "Yes, option (i)", "4 confirm", "5-36 ask Fable", "Back to me first
  (Recommended)") are quoted exactly as the brief gives them. The answers rule nothing and record nothing.
- **UniProt.** The record's saved row (`pages/uniprot/7edc2e0966f4bdda.txt`, sha256 prefix matches) re-opened: every
  quoted line is there (VMAT1/2, VAChT, VGAT "n H(+)" and the beta-alanine lines, both SLC6A12 lines with their
  evidence tags, SLC5A6 2:1 citing PubMed 10329687 and 20980265, SLC5A5 with RHEA:71207 and eight human evidence
  papers, ATP12A's two activities with RHEA:18353 and EC 7.2.2.13, GLYAT, taurohyocholate by similarity); "5-hydroxy"
  occurs nowhere in it. The pass's own page (`B_work/pages/uniprot/7c25bffaffd62ca4.txt`) holds the PMCA class lines.
- **Model files.** v2.0.1, v2.1.1 and the copy at `6d540fec` (its sha256 equals `git show 6d540fec:model/Human-GEM.yml`
  in the clone; commit dated 31 October 2026, tag v2.1.1 7 October 2026) re-read: every equation, bound, gene rule and
  note the answers state is as stated. My own recount reproduces 12,877 / 12,748 / 155 and the per-name lists (5-HTP:
  removed MAR00052, changed MAR07634; L-dopa: none; choline: removed MAR04696, changed MAR08441; tyrosine and
  tryptophan add MAR06793, MAR11142, MAR11188; beta-alanine: removed MAR00087 only).
- **Reactome.** The held v98 export holds reaction 352029 one-way, 3 Na+ : 2 Cl- : 1 "ligands of SLC6A12 (BGT-1)",
  with the note sentence, and the GAT1-3 reaction. Licence stated as unverified, with the address: correct under the
  rule.
- **Code** (`land-partD-1208`): the shortcut deletion is keyed on catalysts; the docstring names "Recon3D's
  5-hydroxytryptophan secretion"; `NEVER_CURRENCY_NAMES` holds taurine and adenosine and its comment is the quoted test.
- **Held base graph (history; v2.0.1, 4 December 2026).** Every brain TPM and flag in the answers reproduces, and the
  beta-alanine degrees (13, 8, 3). The answers label these as history each time.
- **Abstracts.** According to PubMed (connector, `get_article_metadata`, 8 December 2026), all sixteen quoted
  abstracts hold the quoted words verbatim: Rasola 1995 ([DOI](https://doi.org/10.1016/0014-5793(95)01052-g)),
  Matskevitch 1999 ([DOI](https://doi.org/10.1074/jbc.274.24.16709)), Zhou 2012
  ([DOI](https://doi.org/10.1152/ajprenal.00464.2011)), Lehre 2011
  ([DOI](https://doi.org/10.1016/j.eplepsyres.2011.02.014)), Wang 1999
  ([DOI](https://doi.org/10.1074/jbc.274.21.14875)), Eskandari 1997
  ([DOI](https://doi.org/10.1074/jbc.272.43.27230)), Grishin and Caplan 1998
  ([DOI](https://doi.org/10.1074/jbc.273.43.27772)), Adams 2001 ([DOI](https://doi.org/10.1021/bi010191y)), Larsen
  1978 ([DOI](https://doi.org/10.1007/BF01872000)), Gomes and Soares-da-Silva 1999
  ([DOI](https://doi.org/10.1016/s0006-8993(99)01387-6)), Tiedje 2010
  ([DOI](https://doi.org/10.1016/j.neuint.2010.06.001)), Abbas 2020 ([DOI](https://doi.org/10.1126/science.aaz2924)),
  Juge 2009 ([DOI](https://doi.org/10.1074/jbc.M109.062414)), Farsi 2016
  ([DOI](https://doi.org/10.1126/science.aad8142)), Kempson 2014 ([DOI](https://doi.org/10.3389/fphys.2014.00159)),
  Gong 2018 ([DOI](https://doi.org/10.1038/s41467-018-06075-7)).
- **Full texts.** The two saved Europe PMC texts hold the Kempson and Gong passages and both licence sentences.
- **Licences.** Human-GEM `LICENSE.md` "Attribution 4.0 International" at both commits; the UniProt sentence is in the
  record's saved `3197af7d4dc69ffd.txt`; Kempson CC BY (3.0 link), Gong CC BY 4.0.
- **Bibliography drafts.** The eleven entries' fields agree with PubMed and with the saved Europe PMC record; the five
  PMIDs said to be in `docs/references.bib` already are there.
- **Second sources.** Three further PubMed searches for 5-HTP through system L found only PMID 10350540, 24988527
  and 31776959 (the last on heart rhythm, unrelated). The pass's "one source" stands.

## 2. Blocking findings

### B1. No. 14 (R8): the recommended form is not the carrier the answer names, and the answer does not say so

The answer recommends MAR07634 "restore corrected" as `5-HTP[c] <=> 5-HTP[e]` and grounds it in system L ("That is a
carrier, reversible, with no ATP"), saying it is recommended "on the literature and not on pull request 1177". But:

- The page the pass itself saved for LAT1 (UniProt Q01650, `B_work/pages/uniprot/7c25bffaffd62ca4.txt`) reads
  "Functions as an obligatory amino acid antiporter, mediating the exchange of amino acids and amino acid-related
  compounds across the plasma membrane". System L does not carry a substrate alone; it exchanges it for another
  neutral amino acid.
- v2.1.1 already writes the sister substrate that way: MAR06859, `L-dopa[e] + leucine[c] -> L-dopa[c] + leucine[e]`,
  gene rule SLC7A5 and SLC3A2 (read from the held copy).

So the plain reversible form is pull request 1177's form, and the literature the answer cites supports a different
one (an exchange, on MAR06859's pattern). The rule that the version closest to physiology is used, or the reason it
is not is stated, is not met: the exchange is neither recommended nor named. **To fix:** either recommend the
exchange form (still on one rat-cell abstract, gene owed), or keep the plain form and state that it simplifies an
obligatory exchanger and why, and say plainly that the plain form is 1177's (so it does lean on U1). The fallback
(iii-a) and "MAR00052 keep removed" are unaffected.

### B2. No. 14, section 5: MAR00052 is group 2, not group 1

The answer says "No. 1's answer keeps group 1 with MAR00052", and the file's title calls Nos. 13 to 23 "the group 1
removals R1 to R19". The record puts MAR00052 in **group 2** (line 171 "MAR00052 (group 2)", line 738; group 1 is
the 18 removals R1 to R7 and R9 to R19), and the sheet says so ("MAR00052 of group 2 at No. 14"). Under the owner's
"1 group 1 and the changed reactions only", MAR00052's removal does not hold the rebuild through No. 1; and MAR07634
is a changed reaction under the lists only if No. 10 is answered beyond (a) (5-HTP is not on the 27 names). What does
make No. 14 a matter before the rebuild is F1 itself (v2.1.1's gene-less MAR07634 survives the shortcut deletion as
the code stands). **To fix:** restate section 5 on that ground, drop "the removal of MAR00052 still forces the
choice" as a consequence of No. 1, and correct the title.

### B3. No. 12 (U1): row text is called the owner's own wording

Section 3 introduces "(1) the pin moves to the latest upstream release then published, not `develop`" as "The
owner's row", and section 4 says confidence is high because "it is the owner's own wording". On `origin/main` that
sentence is the row's prose (the steps written under the owner's quoted "B: Before the draw"); it is not inside
quotation marks and is not the owner's words. **To fix:** say "row 9.151's recorded step (1)" and rest the
confidence on the row, not on the owner's wording.

## 3. Minor points

1. **No. 15 and No. 16, Matskevitch 1999.** The abstract also says the currents and uptake "were strictly
   Na+-dependent but only partially dependent on the presence of Cl-" (the record's section 14.1 quotes it). No. 15
   names weak chloride dependence as the thing that would change its answer and leaves this line out. Add it; the
   recommendation (3:2, the one human measurement) can stand.
2. **No. 16 confidence.** "Moderate to high" for betaine against "moderate" for GABA is the wrong way round: Rasola
   1995 measured GABA on the human protein; for betaine there is no human measurement, UniProt's two-chloride line is
   by similarity to the dog protein, and the dog paper gives "3:1:1 or 3:2:1". "The evidence is cleaner" should go.
3. **No. 15, section 6 (2), and No. 17.** "the protein is on the meninges and scarcely in neurons or glia" is stated
   without the species: the three localisation sources are mouse. On the held base graph (history) SLC6A12 is 19.8
   TPM and SLC6A1 (GAT1) 62.6, about 1 to 3, not the mouse "several hundred times lower". Say that the human
   localisation is not shown.
4. **No. 17.** Reading the importer (lines 546 to 572) settles what the answer left open: species 352007 is a
   DefinedSet with no ChEBI identity in the export, so it becomes a `protein_entity` node `RCTE_352007`, not the GABA
   or betaine node. That supports the recommendation and can replace "was not read here" (still code, not a built
   graph). Also to be said: the importer has no way to leave a Reactome reaction out (only
   `replaced_human_gem_reactions` for the other direction), so the recommended side needs new engineering.
5. **No. 20.** Adams 2001's abstract reports "inhibitory effects of Na(+)" and that the enzyme "differs from
   Na,K-ATPase in cation dependence", which speaks against the sodium mode; the answer says only "no ratio". It
   strengthens (i) and weakens the MAR05429 route; add it beside "So the removal does drop something real".
6. **No. 20, ATP12A tissue line.** The quotation drops "(PubMed:29391451)" from inside the sentence without an
   ellipsis.
7. **No. 11.** "Two sources agree that it acts at inhibitory receptors": only Tiedje 2010 says so among the sources
   cited; UniProt speaks to vesicular transport. One source for the receptor action, one (by similarity) for the
   carrier.
8. **No. 10 and No. 11 read together.** No. 10's summary says "`NEVER_CURRENCY_NAMES` itself unchanged"; No. 11 says
   beta-alanine belongs on that list. Reconcile the wording (unchanged by L1; one name proposed by No. 11).
9. **No. 10.** The reason given for leaving out tyrosine and tryptophan (a name that brings in unrelated chemistry)
   applies to choline too: the one reaction it adds, MAR08441, is mitochondrial choline oxidation to betaine
   aldehyde, not acetylcholine synthesis. Say so, so the owner sees the three-name list is not uniform on its own test.
10. **U1 read ahead of its answer.** The pass read twelve entries at `6d540fec` before the owner has answered U1. It
    is disclosed at the top and in No. 12 section 6, and no recommendation rests on it alone once B1 is fixed; the
    session should point the owner to that disclosure.
11. **Licence of the three JBC abstracts.** Named "cc by" from Europe PMC's field and not verified, with no routes
    listed. A route exists: Crossref's record for Wang 1999 (read here, `B_verify1_pages/3d5b9077445ed8b6.txt`; the
    robots file answered 429 once and the request was repeated) gives the version of record
    `http://creativecommons.org/licenses/by/4.0/` from 8 October 2020. The same check is owed for the other two.

## 4. Reading notes

No page read carried text addressed to an AI assistant. No request was refused. One transient answer (429 on
Crossref's robots file), repeated on the same host and read.
