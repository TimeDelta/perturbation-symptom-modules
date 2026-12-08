# Verification round 1 of `A_mar11311.md` (sheet Nos. 5 to 9)

8 December 2026, on Fable 5.2 (`claude-fable-5-2`, the model this pass's system prompt states). Progress log:
`A_mar11311.verify_round1.progress.md`. Pages saved by this check: `A_mar11311_verify1_pages/`. Nothing was edited
outside this folder; nothing was committed.

**Verdict: fix.** Two blocking points, each a one-sentence correction. The five recommendations themselves hold.

Graph: every measurement below was repeated on the scratch build of 6 December 2026 (session scratch
`pores37a/build/`, Human-GEM v2.0.1 and Reactome release 98, `graph_full` and `graph_full_neuronal_pores`). It is
not the v5 graph and not a v2.1.1 graph.

## Blocking

**B1. No. 6, reason 4 puts the session's words in the owner's mouth.** The answers file (line 203): "The owner's
reading of option (i) is that "the rebuild does not stop on MAR11311"." Those words are the session's reading in
the brief, and the record's ("the rebuild does not stop on it", record line 448). The owner's words are "3 accept
suggestions" and "Yes, option (i)". The file's own head (lines 20-23) says the reading is the session's. Fix:
attribute the sentence to the record's option (i) and the session's reading.

**B2. The correction-row section is stale: a held branch now carries the row.** The file (line 81): "Neither held
branch (`humangem-v211-ready`, `humangem-v211-adjudicated`) carries a MAR11311 row yet." `humangem-v211-ready` is at
`68ef14da` (committed 16:41:22 UTC, 8 December 2026, the minute the answers file was finished) and its
`configs/human_gem_corrections.csv` line 55 is the row, with the ruling cell "9.151 Q-A option (i) (the owner, 8
December 2026, on sheet No. 3 of docs/records/2026-12/owner_question_sheet_2026-12-08.md: "accept suggestions",
then, asked whether that is option (i), "Yes, option (i)")" and the table test extended. `humangem-v211-adjudicated`
(`ac43b9ba`) has none. So three statements need restating: the branch line; "the session replaces it with the
owner's words once they confirm the reading" (a ruling cell is already written on the held branch, without "4
confirm"); and "this is the first of its kind ... a test ... is engineering for the session" (the table test now
lists the row; whether an emptied rule leaves no catalyst edge in a built graph is still untested).

## Minor

1. **Nos. 5 and 8, TRPV5 and TRPV6.** "Human-GEM's list would contribute no gene the pores lack" (No. 8) and
   "choosing 37a's form drops no gene from the graph" (No. 5) are true of the 13 CaV and ORAI genes. v2.1.1's rule
   has 15; TRPV5 and TRPV6 are on no pore (item 37a (v), question 27). Say so in both places.
2. **No. 6, "the two sources agree on the order".** Jilka and Martonosi 1977 gives no permeability coefficient in
   its abstract; it says the ATPase raises passive calcium permeability "by several orders of magnitude". It
   supports "a protein-free bilayer is far less permeable", not Zeng's number. The derivation is arithmetically
   right (8.92e-19 mol per cm2 per second; 5.4 ions a second over 1e-5 cm2; 1.72e-13 A per cm2). It leaves out the
   membrane potential, which for a divalent ion at about -65 mV raises inward flux a few-fold; the order of
   magnitude stands.
3. **No. 6, the encoder.** Read at `linear_response_encoder.py` lines 1222-1260: the mask drops every edge whose
   source is a currency node, the derived `product_opposes` edge of a reversible reaction included, so nothing
   reaches MAR11311. It sends to two currency nodes, not one: `product_of` to `MAM01413c` and the derived
   `depletes_substrate` to `MAM01413e`. "Keeping it and removing it give the same computed response" holds under
   the registered `forward_cone` normalisation (`configs/registered_rules.json`), where an edge outside every
   seed's cone does not count; under `total_in_degree` MAR11311's edges would sit in the two calcium nodes'
   divisors. Name the normalisation.
4. **No. 6, counts.** "21 reactions join `MAM01413e` and that pool" is 21 by any edge type; by substrate and
   product edges it is 15 (14 inward, 1 outward). "The pumps and exchangers all take calcium out of it": the seven
   consumers of `MAM01413c` include MAR09580 (a lithium transport) and the reversible MAR10371 (homocarnosine).
5. **Licence of the two new papers: a third route was not tried.** Crossref (read by this check 17:03 UTC after
   one 429; saved `A_mar11311_verify1_pages/c27403183b5bdb90.txt` and `0acd1e25d935e829.txt`) names the publisher
   as Elsevier BV and gives one licence entry for each, `content-version: tdm`,
   `https://www.elsevier.com/tdm/userlicense/1.0/` (the 1977 paper also `https://www.elsevier.com/legal/tdmrep-license`).
   That is Elsevier's text-mining licence, not an open one. The publisher's page was tried by neither pass. The
   rows stay "unverified", with this route listed.
6. **Row section.** "The five `reaction_gene_rule` rows fill one or narrow one": two fill (MAR02560, MAR02571),
   two add a gene to a rule (MAR20096, MAR20097), one narrows (MAR05339).
7. **No. 5, citation.** "The project's cell-class weights (item 37b) act per pore population": "One weight per
   pore population" is item 37a (iv) (`docs/preregistration.md` line 2864); 37b is the brain-expression rule and
   its classes.
8. **No. 5, part 5.** "the owner's confirmation of No. 4 can be recorded as covering it" is a reading of the
   owner, who sent No. 5 to Fable ("5-36 ask Fable"). Put it as a question for the owner to confirm.
9. **No. 7.** `REPLACED_HUMAN_GEM_REACTIONS` is commented "Human-GEM reactions the curated set replaces" and
   reported as `human_gem_reactions_replaced_by_curated_ones`; one of MAR11311's four stand-ins, `RCT_210420`, is
   Reactome's. If the mechanism were used, the comment and key would need a word (CLAUDE.md, "Code").

## What was checked and holds

- **Questions.** Nos. 5 to 9 are each quoted exactly from the sheet (lines 107-196) and each is answered, with the
  sheet's options.
- **The owner's words** at the head of the file match the brief. `origin/main` is `df43906c`; its
  `docs/open_decisions.md` holds neither "one node based on the two sources" nor "Yes, option (i)" (0 hits each).
  The store-step words are in scratch `questions1207/owner_answers_1208.md` line 34 as quoted.
- **Row 1.** `pinned_value` equals v2.1.1's rule (same 15 ids, same order); v2.0.1's rule is empty; v2.1.1 keeps
  the name, seven references and bounds of -1000 and 1000. Code as cited: `CORRECTION_KINDS` (lines 154-155), the
  SBML path (577-588), the cobra path (726), `parse_gene_rule("")` returning `None`, the equal-values refusal (301).
- **Code cited in Nos. 6, 7, 9.** `build_neuronal_graph_variant.py` 383-385; `reactome_import.py` 472;
  `tests/test_reactome_import.py` 380; encoder docstring 35-36; item 22a's "a currency node's outgoing edges are
  dropped" (`docs/preregistration.md` line 1749); `leakage_only_adversary.py` 79-81. All as quoted.
- **Graph.** MAR11311: reaction, empty rule, reversible, degree 2 (`MAM01413e` `substrate_of`, `product_of`
  `MAM01413c`) in both builds; both calcium nodes `is_currency`; `NEURON_MAM01413c` not. Producers of `MAM01413c`:
  MAR01529 and MAR11311 only. The four pores carry all 13 genes; the three CaV pores have a `voltage_gates` edge
  and ORAI none; each has a `driving_force` edge. 13,804 reaction nodes, 2,736 gene-less transport reactions, 1,391
  of them cytosol to outside. MAR08976 "K Transport", reversible, no gene.
- **UniProt.** The 15 saved flat files were re-opened: every quotation is there (the alpha-1 sentence on CACNA1A,
  1B, 1D, 1E, 1F; ORAI1's two; "Skeletal muscle specific" CACNA1S; "Brain specific" CACNA1I, and CACNA1A too;
  CACNA1F; the Rhea direction on the three ORAI entries). CC BY 4.0 footer on 15 of 15.
- **GitHub.** Pull request 1033 and issue 1001 quotations are in the saved pages named. `LICENSE.md` at v2.1.1 is
  Attribution 4.0 International. `origin/develop` has the reaction with lower bound 0 (commit `92bb191e`).
- **Papers.** According to PubMed, Zeng, Borchman and Paterson 1997 ([doi](https://doi.org/10.1006/exer.1996.0186)),
  Jilka and Martonosi 1977 ([doi](https://doi.org/10.1016/0005-2736(77)90208-5)) and Catterall 2011
  ([doi](https://doi.org/10.1101/cshperspect.a003947)) carry the quoted sentences in their abstracts, read again
  through the PubMed connector. Its copyright tool gives "not_available" for the first two and "Copyright © 2011
  Cold Spring Harbor Laboratory Press; all rights reserved" for Catterall. The two bibliography drafts match PubMed
  and the saved Europe PMC pages field for field.
- **Physiology and delegation.** No. 5 and No. 8 follow from the sources and choose the physiological form. No. 6
  states its choice is between two statements of the graph and not a numerical one, gives the case for removal and
  the condition that flips it, and leaves the choice to the owner. Nos. 7 and 9 are moot under "Yes, option (i)"
  as the file says; No. 7 correctly notes row 1 would still be needed with removal. MAR01527 is cited as a
  mechanism's use and not as precedent. Nothing is recorded as a ruling.
- **Wording.** The avoided word does not appear in the answers, the log or the bibliography drafts.
- No page carried text addressed to an AI assistant. No refusal and no check on the visitor was met. Nothing of
  the owner's went into a request.
