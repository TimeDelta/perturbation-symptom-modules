# Progress log: plasma binding fixed values (decision 9.191, item 37j)

Class: record. Recorded 27 December 2026. Append only.

Log of the Fable pass that writes `plasma_binding_fixed_values_2026-12-27.md`. One entry after every source read.

1. Read `CLAUDE.md` at commit 3eb2d8f4 (whole file). No predecessor report or log of this name existed in
   `docs/records/2026-12/`. Next: decision 9.191's row, then item 37j and item 37h in `docs/preregistration.md`.
2. Read `docs/open_decisions.md:301` (row 9.191), `docs/preregistration.md:3386-3441` (item 37j) and `:3294-3337`
   (item 37h), `docs/item37_rulings_draft_2026-11-13.md` sections 14 to 17 (lines 836-866, 974-1130, 1311-1500,
   1940-1960), `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md` section 2-3, and the inventory
   `method_comparison_half_widths_2026-12-12_inventory.md` sections 3.1 and 5. Showed: (i) none of the three 37j
   values is built: `mechanistic_pathway_learning/graph/drug_entry_nodes.py:13` builds "one sequestration edge,
   relation sequesters, sign -1" per named carrier and no share, fraction or offset; (ii) their inputs are `[P 14]`,
   "not yet in any config of this worktree, so nothing can be counted" (inventory line 203-204); (iii) the earlier
   passes' tables (`ion_state_sources_2026-11-19.md`, `zwitterion_2026-11-19.md`, `pka_temperature_2026-11-19.md`,
   `carrier_class_definition_2026-11-18.md`) are named as session scratchpads and `find /` finds none of them on this
   disk, so their counts survive only as the sentences the rulings draft quotes; (iv)
   `configs/drug_plasma_carriers_v5.csv` holds 72 rows, carrier albumin 40, orosomucoid 15, both 17: a share inside a
   carrier set is needed only for the 17 "both" rows. Next: PubChem measured pKa records (the host exception) for the
   17 "both" compounds and mianserin; then McNamara and Meiman 2019 Table 3 for (c); then Dargo et al. 2020 for (b).
3. Read PubChem `/rest/pug_view/data/compound/<cid>/JSON?heading=Dissociation+Constants` with
   `experiments/read_public_page.py` (the pKa host exception) for 18 compounds: the 17 "both" rows of
   `configs/drug_plasma_carriers_v5.csv` (CIDs 2441, 2826, 3152, 3386, 4585, 4893, 5073, 5466, 60149, 60834, 60853,
   65856, 82148, 156326, 9924495, 24965990, and 11978813 for brexpiprazole, a CID this pass supplied and the 404
   left unconfirmed) and mianserin (4184). Saved in
   `data/raw/public_pages/fable_2026-12-27/plasma_binding_fixed_values/pubchem/`. 15 answered HTTP 404 (no record
   under that heading), mianserin among them. Three answered: donepezil (901e3a4e...txt, SHA-256
   901e3a4e0813cfc369deb3e74c512eb84d11ef310f3ed68c6c25ed0213b05117; two ChEMBL lines, 9.08 and 9, and one DrugBank
   line), risperidone (a1f362a1..., SHA-256 a1f362a1613c8e8f0d5d62e42e6b8b4530567f98f3707136474688cdb812f682; one
   ChEMBL line, 8.3), prazosin (ef18107a..., SHA-256
   ef18107adfc7da15dae846efd19ee53350ae2441b9bf567a78ab1daa74027254; one DrugBank line only). The DrugBank lines
   were printed by this pass's parser before it filtered them; under ruling I1 they "stay unread" and nothing here
   rests on them. So PubChem shows no disagreement among measured constants for any of the 17: one compound has two
   lines 0.08 apart. Mianserin's row in the v5 carrier table is carrier "orosomucoid", not "both".
   Next: a second source for mianserin's constants (PubChem failed), then McNamara and Meiman Table 3.
4. Read Dargo, Bajusz, Simon, Muller and Balogh 2020 (J Med Chem 63(4):1763-1774, PMID 31995375, PMC7307925,
   doi:10.1021/acs.jmedchem.0c00046) in full through the PubMed connector's full-text tool; saved as
   `data/raw/public_pages/fable_2026-12-27/plasma_binding_fixed_values/pubmed_fulltext_PMC7307925_dargo2020.txt`,
   SHA-256 256752b7e4cf5301ddbd50467c91bb19ee1b593051d694df9e33f79a5c65a68e (of the tool's full_text field; images
   and Table S1 not included). Showed: Table 2 gives a measured pKa shift on adding albumin for 22 compounds on 31
   ionisation centres; every shift at or above 0.1 is toward the deprotonated form ("In each case, the pK_a_ shifted
   toward a more acidic value, favoring the deprotonated form of the APIs when bound to HSA"); conditions 33.3 uM
   albumin at 1:1 with the compound, 0.15 M KCl, 25.0 C. No compound of the 17 "both" rows is among them, and the
   paper never uses the word zwitterion. Crossref record saved (`crossref/d77da611925693be.txt`, SHA-256
   d77da611925693becede8f8ec27670e6e4b5cf6365c003a0e377496edd5d37b1).
5. McNamara and Meiman 2019 (doi:10.1016/j.xphs.2019.03.018, PMID 30905706): PubMed's id converter returns no PMC
   id; Consensus's full-text tool answered "blocked: not open access, retracted, or no open-access copy held";
   Crossref record saved (`crossref/8f00aea094b119a9.txt`, SHA-256
   8f00aea094b119a9bd03b8f5e08cdf83768760640498a1e9793e98a41a438205). `data/raw/supplied_papers/` does not exist in
   this container and `find /` finds no file named for the paper, so Table 3, which the rulings draft (C11) says was
   "verified digit for digit against the PDF", is not on this disk. Next: Europe PMC and OpenAlex for an open copy of
   McNamara; then other open sources carrying per-compound albumin/AAG splits with ion class.
6. Sought an open copy of a per-compound table of carrier shares for (c). OpenAlex record of McNamara 2019 saved
   (`openalex/`, SHA-256 3c4ab0b599a87278f58f71179739170a6bf5596c7dcfc6d977e6d62fbb28c77e): "oa_status" closed, no
   repository copy. So three routes closed (PMC none, Consensus blocked, OpenAlex closed); the publisher host was
   not tried because ScienceDirect's refusal is already recorded in `docs/references.bib`. Consensus search (20 open
   results) and a PubMed search gave no open table of measured albumin/AAG splits by ion class. Read and set aside:
   Al-Qassabi et al. 2024 (doi:10.1016/j.xphs.2024.02.024, Crossref vor licence CC BY 4.0, `crossref/48e170a8...`;
   Consensus full text "temporarily unavailable" three times, jpharmsci.org disallowed by robots, Europe PMC abstract
   saved in `tan2024/`): a single-protein model, no share table. Pike et al. 1983 (PMID 6626414, PMC1427992; the
   connector returned the abstract only, saved as `pubmed_PMC1427992_pike1983.json`, SHA-256
   00ada132b03365bde5d2161c3dab89e1e17b1fcf3b06b1552e05eb7ef867bb1b): qualitative, bases lose binding when
   orosomucoid is removed, acid and neutral when albumin is. Smith and Waters 2019 (PMC7089466, full text saved as
   `pubmed_fulltext_PMC7089466.txt`, SHA-256 7463d036f8882a2ae8a7574e6e5af8f9c43ed2eeaf42de47665495afdbdc0ae0): no
   per-compound share table. Routledge 1986 (PMC1401182): the connector returned no full text.
7. Mianserin's constants, second source after PubChem's 404: PubMed search "mianserin AND (pKa OR dissociation
   constant OR ionization)", 48 hits, the first 10 abstracts saved
   (`pubmed_metadata_mianserin_pka_search.json`, SHA-256
   8f71d9a2594026e3c033cdd4b8f3b8569a10db62207c249e60f6ae7ba2c78a52); none states a measured constant for mianserin.
   So the 7.1 to 8.4 spread rests on the rulings draft's sentence alone here. Arithmetic check at pH 7.40, cation
   fraction = 1/(1+10^(7.40-pKa)): 7.1 gives 0.33, 8.4 gives 0.91, 7.75 gives 0.69; 6.8 gives 0.20, 8.1 gives 0.83,
   7.49 gives 0.55. So the draft's "0.21 to 0.84" matches 7.1 to 8.4 only after a shift of about -0.3, and its seed
   "7.75 at 37 degrees C, fraction 0.55" is not self-consistent: 0.55 is 7.49.
8. Methadone's PubChem pKa record read (CID 4095, `pubchem/a719451513d62f23.txt`, SHA-256
   a719451513d62f2370b51b9379301001a7a3b499ae00ce0f5497284578dc2659): one HSDB line, "pKa = 8.94 (conjugate acid)",
   citing Perrin 1965; a DrugBank line left unread. Next: write the three report sections.
9. Report written, sections 0 to 6. Every repository quotation and line reference in it was then checked by script
   against the files (7 line ranges were off by one or two and were corrected; all quotations found), and the ten
   Dargo quotations against the saved text (all found; "zwitter" absent from it). Correction to entries 6 above:
   the names "Pike" and "Routledge" there came from this pass and not from anything it read (the connector returned
   no author fields for PMID 6626414, and nothing for PMC1401182); the report names both works by title and PMID.
   Finished. Not committed, not pushed; no other repository file touched.
