# The compound-target rulings of 27 December 2026 (decision 9.121)

Record of the owner's rulings on the wrong targets the 9.121 sweep found, with their grounds. Row 9.121 carries a
short pointer to this record rather than the detail: it stood at 15,781 characters of the decision log's 19,000
ceiling, and his standing instruction of 21 December 2026 is to keep moving reasoning into records.

The rulings reached this session as a handoff from another of his sessions, which had them in his chat; his words
here are as that session reported them. What this session checked itself is marked as such.

## 1. What is recorded, and what is held back

Five of the six compounds are recorded below: bupivacaine, dextroamphetamine, pizotifen, budipine and tramadol.
**Zopiclone is held for the owner and nothing is written for it**, for the reason in section 7. He ruled on all six;
this session stopped at five and put the sixth back to him, so the gap is deliberate and is not an oversight.

These rulings settle how each compound's targets are to be read. The curation itself - the rows in
`configs/curated_drug_targets.csv` and the rebuild that carries them into the tables - is not in this record and is
still owed.

## 2. Bupivacaine takes the ten-gene sodium-channel set

Ruled 27 December 2026, 02:16Z, with the other target fixes; his words, "The four". Row 9.123 records bupivacaine's
verdict of no brain-expressed target as a curation asymmetry rather than a fact about the compound: its only ChEMBL
target is SCN4A, while the eight other local anaesthetics of N01B carry the ten-gene set. The asymmetry is what the
ruling removes.

## 3. Dextroamphetamine gains VMAT2 on the racemate

Same ruling. **Checked in ChEMBL by this session, and exactly as reported**: `CHEMBL612` carries "Synaptic vesicular
amine transporter inhibitor", target `CHEMBL1893`, action type INHIBITOR, referenced to PubMed 15955613 and 7751968,
and the row is on the parent record and on all four amphetamine records (`CHEMBL612`, `CHEMBL1200782`,
`CHEMBL3544971`, `CHEMBL3989844`). So the absence was in this repository and not in the source. Its bearing on 9.121
is that the missing VMAT2 row overstated the difference between dextroamphetamine and the racemate, which the
enantiomer pass had used to split them.

## 4. Pizotifen's SERT row is left out

Same ruling, on the ground the owner used for aspirin and diflunisal: pizotifen's one label places the uptake
inhibition in platelets, so it is not a central row and nothing outside the brain is modelled.

## 5. Budipine's MAO-B row is left out

Ruled 27 December 2026, 02:23Z; his words, "Leave it out". The grounds put to him: Eltze et al. 1999 is the only
source for it; no medicines agency's label corroborates it, budipine's only label being German and so out of scope
under his own rule; and Klockgether et al. 1996 found no dopaminergic action in vivo, which is the effect a
functional MAO-B inhibition would produce. Budipine keeps its NMDA rows (GRIN1 and GRIN2A to GRIN2D) and CHRM1.

**A correction that travels with this ruling.** The sending session first told him budipine fell to decision 9.122's
gate, then checked and withdrew that. It does not. 9.122 contests claims that share endpoints, sign and relation, and
Klockgether contributes a muscarinic value ("budipine at CHRM1, 5.96, pIC50, Klockgether 1996 [3H]QNB IC50 1.1 uM"),
so the pairs differ.

## 6. Tramadol: two rulings

**(a) SLC6A4 and SLC6A2 go in as sourced rows.** Ruled 14:48Z; his words, "Both, as sourced rows". Read from
`CHEMBL1237044`'s activity records, all assay type B, Homo sapiens, none carrying a data validity comment:

- SLC6A4 (`CHEMBL228`): IC50 1,493 nM, "Inhibition of SERT mediated 5-hydroxytryptamine uptake", `CHEMBL1141623`,
  Bioorg Med Chem Lett 2008; IC50 4,300 nM, "Inhibition of reuptake of 5HT", `CHEMBL1149431`, Bioorg Med Chem Lett
  2006; Ki 198 nM and IC50 372 nM, `CHEMBL1909046`, DrugMatrix radioligand binding, no journal or year; AC50
  2,000 nM, `CHEMBL5291721`, Nat Commun 2023.
- SLC6A2 (`CHEMBL222`): IC50 790 nM, "Inhibition of reuptake of Norepinephrine", `CHEMBL1149431`, 2006; IC50
  3,861 nM, "Inhibition of NET mediated norepinephrine uptake", `CHEMBL1141623`, 2008; AC50 10,000 nM,
  `CHEMBL5291721`, 2023. The DrugMatrix NET entries carry no value.
- SLC6A3 (DAT, `CHEMBL238`) is left out: only AC50 10,000 nM from Nat Commun 2023, the DrugMatrix entries null. He
  was offered it and did not take it.

The 2006 and 2008 uptake assays are the ones to cite, being the functional measure the label's wording describes.
**A named limit**: the values span 372 to 4,300 nM at SERT and 790 to 3,861 nM at NET, so any single strength put on
the row is a judgement and not a reading. He was told this before he ruled.

**A correction that travels with this ruling.** The sending session first told him the step to these two gene nodes
was its own inference, having checked only the mechanism table, which holds one row. **This session confirmed that
mechanism table independently**: `get_mechanism(CHEMBL1237044)` returns count 1, mu opioid receptor agonist
(`CHEMBL233`), referenced to the 2015 FDA label, and nothing for SLC6A4 or SLC6A2. The activity records above are a
separate table and do hold the measured values, which is why these rows are sourced and not inferred. The correction
reached him before he ruled.

**(b) The active metabolite takes no row of its own, with the 200-fold gap noted.** Ruled 15:01Z; his words, "No row,
note the 200-fold gap". This follows row 9.117's valbenazine convention, "Its active metabolite takes no row of its
own". The sending session tested that convention's three reasons against O-desmethyltramadol: same target and
direction holds, it being a mu agonist; no ChEMBL mechanism row holds, which **this session confirmed** -
`get_mechanism(CHEMBL4650315)` returns count 0; and shared with a second parent fails, since valbenazine's
metabolite is tetrabenazine's too while this one is tramadol's alone. The failing reason existed to prevent an
identity merge, which is not a risk here. So no perturbation node for the metabolite, and a note beside tramadol's
OPRM1 row that the label puts it at 200 times the parent's mu-opioid binding, in animal models.

## 7. Why zopiclone is held, and what is true of it

The handoff asked that zopiclone take eszopiclone's GABA-A complex. **This session did not write it and put it back
to the owner**, who then confirmed holding it ("Write it please", 27 December 2026, on the proposal to write the five
and hold this one).

What is true, and checked here: `CHEMBL2109244`, the complex zopiclone's own record carries, holds exactly nine
components - GABRA1 to GABRA6 and GABRB1 to GABRB3 - and **no gamma subunit**, while the site both labels describe
needs one. So the gap is real.

Why the proposed fix was not written. Row 9.121 already records, from the enantiomer pass of 8 November 2026 applying
his C5 ruling: "Not known, so separate: eszopiclone (GtoPdb holds no interaction for either form; both labels
describe one site without comparing them)." Zopiclone and eszopiclone are therefore separate perturbations, held
apart on the ground that no source shows them acting alike. Taking one's target set for the other reads across
exactly the line that ruling drew, and the handoff itself records that this item "rests on my pharmacological
reading, not on a source". It also meets the owner's standing rule of 8 December 2026, that a gene goes on a step
only where a source names it for that step and a related record's genes are not put in its place. Filling the gamma
gap needs either a source naming subunits for zopiclone, or a ruling that the two compounds are one perturbation
after all, which would reverse the C5 reading above.

## 8. What this record does not settle

Open on 9.121 and not part of these rulings: **lisuride**, whose sources disagree in sign and which waits on a GtoPdb
read; and **C2**, levodopa's combination labels, which waits on the own-indication pass. The curation and rebuild
behind the five rulings above are owed, and nothing here has been built or measured.
