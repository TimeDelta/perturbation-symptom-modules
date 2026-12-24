# Valbenazine's identifier and targets, checked at source for decision 9.117

24 December 2026, for the two items decision 9.117 carried open as "valbenazine's identifier and targets", which
the owner raised on 23 December 2026 ("can you please dispatch some tasks to deal with the 9.117 open items?").
Read-only on the repository at `62cd147f`, apart from the commit this record goes in with. Nothing in
`data/processed` was read or built, no suite was run whole and nothing was installed: the session had no install
permission, and cobra, libsbml, h5py, torch, networkx and scipy are all absent from it, so no count of the whole
suite is given here.

**What was read, and where.** EMBL-EBI's UniChem REST API at `www.ebi.ac.uk`, which the owner allowed on 23
December 2026. The ChEMBL web service, through this session's ChEMBL connector. The US label of INGREZZA, read at
openFDA (`api.fda.gov`) because `dailymed.nlm.nih.gov` is refused to this session, returning the same SPL the
curated rows cite: set id 4c970164-cafb-421f-9eb5-c226ef0a3417, version 34, effective 17 April 2026. The US label
of tetrabenazine at the same place, Apotex set 471ac1d8-e3ad-7729-87c5-c26ae92c32eb, effective 18 September 2026.
The repository's own `configs/curated_drug_targets.csv`, `configs/curated_label_events.csv`,
`configs/centrally_acting_drugs.csv`, `docs/generated/transporter_connectivity_audit.md` and
`docs/records/2026-10/psychiatric_drug_additions.md`.

**What was not read.** The Guide to PHARMACOLOGY's ligand 8694, cited in the row and in the config's source field:
`www.guidetopharmacology.org` is refused to this session, and the owner's Claude Code session holds that API as a
standing exception with his own key. It was not asked, because the label and the ChEMBL mechanism row already
attest the target and, under the affinity rule of 9 October 2026, only a GtoPdb value above 8.52 could bear on the
one open question. DrugCentral's own page for 5227 was not opened either; UniChem attests the mapping, and the
arithmetic below is what identifies its pKi. The live study-sheet document was not opened.

## The identifier holds

UniChem returns exactly one compound for the free base's InChIKey `GEJDGVNQKABXKG-CFKGEZKQSA-N`, UCI 34553610,
mapped to PubChem 24795069, ChEMBL `CHEMBL2364639`, DrugCentral 5227, DrugBank `DB11915`, FDA SRS (UNII)
`54K37P50KH` and ChEBI `CHEBI:754993`. So `CID124795069` is valbenazine's free base under the convention
`docs/records/2026-10/psychiatric_drug_additions.md` sets, which is how tetrabenazine is keyed too
(`CID100006018` for PubChem 6018). ChEMBL gives that molecule the ATC code N07XX13, which is the group-N code the
row relies on for the gate, and makes it the parent of the marketed tosylate `CHEMBL3707248`. One small
mismatch, recorded rather than acted on: the label's own active ingredient is the tosylate, whose UNII is
`5SML1T733B`, while the identifier chain here is the free base's. Keying the free base is the convention.

## The target list stays at SLC18A2 alone

ChEMBL files one mechanism row for the drug: `CHEMBL2364639` to `CHEMBL1893`, INHIBITOR, direct interaction true,
disease efficacy true, "Synaptic vesicular amine transporter inhibitor", reference PMID 26346941, with a second
row on the tosylate citing the FDA label. `CHEMBL1893` is the human synaptic vesicular amine transporter, gene
SLC18A2, UniProt `Q05940`, so both the `CHEMBL1893` and the DrugCentral `Q05940` citations in
`configs/curated_drug_targets.csv` check out. The node is in the graph:
`docs/generated/transporter_connectivity_audit.md` gives SLC18A2 ten in-edges and eight out-edges.

Section 12.2 of the label, word for word: "Valbenazine inhibits human VMAT2 (Ki ~ 150 nM) with no appreciable
binding affinity for VMAT1 (Ki > 10 µM). Valbenazine is converted to the active metabolite
[+]-α-dihydrotetrabenazine ([+]-α-HTBZ). [+]-α-HTBZ also binds with relatively high affinity to human VMAT2 (Ki ~
3 nM). Valbenazine and [+]-α-HTBZ have no appreciable binding affinity (Ki > 5000 nM) for dopaminergic (including
D2), serotonergic (including 5HT2B), adrenergic, histaminergic or muscarinic receptors." Two things follow. The
150 nM is valbenazine's own and not the metabolite's, so the row's `p_affinity` of 6.82 (-log10 of 1.5e-7 is
6.824) is correctly attributed. And the receptor sentence is a stronger ground for the list being complete than
the VMAT1 sentence the row cited alone.

ChEMBL holds 41 activities for the drug and no second mechanism target. Most are a screening panel at AC50 above
30 µM (DRD1, DRD3, SLC6A2, SLC6A3, SLC6A4, ADRA1A, ADRA2A, CHRM1, CHRM2, HRH3, HTR2B, MAOA, ACHE and others).
Three sit below it, none of them a mechanism row and none admissible under the convention, which takes mechanism
rows from a ChEMBL mechanism row, a DrugCentral `MOA = 1` or a GtoPdb `Primary Target` mark: human HTR1A at AC50
1,410 nM, human KCNH2 (hERG) at IC50 1,700 nM (Eur J Med Chem 2021, `CHEMBL4828724`) and rat VMAT2 at AC50 460
nM. The HTR1A figure is an exception to the label's blanket sentence about serotonergic receptors, though 5HT2B
itself reads above 30 µM in that panel, and it is out of reach at the unbound exposure below.

## Three corrections to row 9.117's own account

1. **The 12.1 quotation was unhedged.** The row and the config note quote "reversible inhibition of vesicular
   monoamine transporter 2". The fragment is word for word, but the sentence reads: "The mechanism of action of
   valbenazine for the treatment of tardive dyskinesia and chorea in patients with Huntington's disease is
   unclear, but is thought to be mediated through the reversible inhibition of vesicular monoamine transporter 2
   (VMAT2)". The note now carries the hedge.
2. **ChEMBL's hierarchy does not join valbenazine to tetrabenazine.** ChEMBL files valbenazine as a prodrug
   (`prodrug` 1) whose active moiety is `CHEMBL576222`, DIHYDROTETRABENAZINE, InChIKey
   `WEQLWGNDNRARGE-DJIMGWMZSA-N`, and that molecule has no mechanism row, which is the row's third ground and
   holds. But tetrabenazine `CHEMBL117785` has itself as its active moiety, so the claim that the metabolite is
   tetrabenazine's too rests on the two labels and not on ChEMBL. The tetrabenazine label supplies it: that drug
   is metabolized "by carbonyl reductase to the active metabolites α-HTBZ and β-HTBZ", its own human VMAT2 Ki is
   about 100 nM, and its parent plasma concentrations are "generally below the limit of detection".
   (Deutetrabenazine `CHEMBL3137326` does carry `CHEMBL117785` as both parent and active moiety, which is the
   bridge merge 9.117 (b) names, and it has its own ATC code N07XX16 against tetrabenazine's N07XX06. That item
   belongs to another pass.)
3. **The merge the row guards against would not be clean.** Valbenazine's label says it "is converted to the
   active metabolite [+]-α-HTBZ", one stereoisomer, while tetrabenazine's gives a mixture of α-HTBZ and β-HTBZ.
   So the two drugs do not deliver the same metabolite profile, and a shared metabolite node would not be an
   identity.

## The affinity, and what the owner ruled

The rule of 9 October 2026, recorded in `docs/records/2026-10/psychiatric_drug_additions.md`, is that
`p_affinity` is "the maximum over every DrugCentral and Guide to PHARMACOLOGY measurement of that drug and gene",
with one registered extension for four pairs taken from the ChEMBL service where neither local source holds
anything better; the same record says the column feeds
`fit_concentration_calibration(best_mechanism_p_affinity, ...)`. The valbenazine row departs from that: it takes
6.82 from the label and sets DrugCentral's 8.52 aside as the metabolite's. The arithmetic supports the note's
reading of what DrugCentral's number is, 8.52 being -log10 of 3e-9 and the label's metabolite Ki being about 3 nM,
but the departure itself was registered nowhere.

Whichever number the row carries, the occupancy is the metabolite's. From the label's own figures, and this is
this pass's arithmetic rather than a measurement: after 80 mg of the sprinkle formulation, valbenazine's Cmax of
512 ng/mL at above 99 per cent plasma protein binding is under about 12 nM unbound against its own Ki of 150 nM,
while [+]-α-HTBZ's Cmax of 23 ng/mL at about 64 per cent bound is about 26 nM unbound against a Ki of 3 nM. That
puts the metabolite roughly two orders of magnitude ahead on unbound concentration over Ki, so 6.82 understates
the occupancy the dose produces. The protein-binding figures are the label's; the division is this pass's and has
not been checked against any pharmacokinetic model.

Put to the owner as two answers, keep 6.82 or carry 8.52, with the first recommended because the perturbation node
is valbenazine and the exposure the pipeline pairs with it is valbenazine's, so pairing a parent concentration
with a metabolite affinity would mix two species in one occupancy term. **Ruled 24 December 2026, the owner's
words: "Keep 6.82, valbenazine's own".** So the value in `configs/curated_drug_targets.csv` is unchanged, the
label stands as a third affinity source beside the registered ChEMBL extension, and the cost above is disclosed in
that row's note.

## Left open, and not by this pass

Valbenazine has no row in `configs/centrally_acting_drugs.csv` and so no measured Kp,uu,brain, as tetrabenazine
has none ("target only, no measured Kp,uu,brain"). Its ATC code is in group N, so it passes the gate without rule
14 and needs none. How the concentration calibration treats a drug with an affinity and no Kp,uu was not traced,
the owner's rule of 15 December 2026 being not to read the code for what the model does.
