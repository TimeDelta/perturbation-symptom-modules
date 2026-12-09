"""Append the last sections to trace.check.md (no shell interpolation)."""
import sys

p = sys.argv[1]
t = open(p, encoding="utf-8").read()
old = "No setting tried reverses either sign. |"
new = ("No setting tried reverses either sign. |\n"
       "| (added) H, random per-relation gains: 200 draws per variant, gains in (1e-4, 0.9), `binds` in (-0.9, 0.9), by "
       "fixed-point iteration (500 sweeps; it reproduces the direct solve at uniform 0.5 and 0.9) | **Option (c) negative in "
       "200 of 200; option (b) and the NALCN row positive in 200 of 200; the same with random node weights** | "
       "`chk_H_gains2.nocarriers.out`. (c): min -9.66e-5, max -7.2e-11; (b): min +1.96e-6, max +1.20e-2; NALCN: min +5.7e-7, "
       "max +9.8e-3. With random weights in [0, 1] on every gene, reaction and entity node as well: the same counts. "
       "Corners for (c), other gains 0.9: depletion off -2.26e-6; depletion and substrate off -1.71e-6; product off -1.33e-4; "
       "depletion off with only catalysis, product, activates and driving_force high (0.9) and the rest 0.05 -1.73e-6 (that "
       "corner favours the positive NMDA-unblock route; it stays negative). |\n"
       "| (added) The carrier mask the main model applies (`--carrier-rule all`) | **Changes nothing on these routes** | "
       "`chk_H.carriers.out`: 281,110 entries against 282,199, and every path count, normalised sum and uniform-gain fixed "
       "point of H identical. |")
if t.count(old) != 1:
    raise SystemExit("anchor not found exactly once")
t = t.replace(old, new)
t += '''
**What the sweeps say about the side conversation's wording.** Under option (c) the sign at VM_c is negative under
every gain setting tried, so "SCN7A still reaches VM_c, but only indirectly ... through the cytosolic sodium pool"
holds as far as reach goes, and the trace is right that the effect is **downward**, the opposite of a sodium current.
Most of it (F: 93 per cent of the first-order paths' normalised product; H: 99 per cent) does not come through the
cytosolic pool. It comes from the encoder's mass-action reading of the extracellular pool: more Nax flux depletes
`NEURON_MAM02519e`, which lowers the flux of the 16 other sodium pores that take it as a substrate, and with it their
depolarising edges. With depletion switched off, the pool route alone is still negative.

## As the branch stands now (`03cc9190`, option (b))

Rebuilt from my own export of `03cc9190` on the same inputs (`chk_H_b/`, 20:07:57Z to 20:08:15Z, exit 0;
`chk_H_b.out`): the graph differs from H at `4c764622` by exactly one edge, MAR_NAX_SODIUM to VM_c, driving_force,
+1 x 24.559684 mV, its evidence flagged ("the sodium-only unit, as the build treats its other gated pores closed at
rest ... with the wild-type potassium permeability unsourced; the weight is the counted unit of 37a (vii), unsourced
and waiting on [P 1]; and no edge gates it"). No other edge changes sign or weight. Conductance units at VM_c: 58
(Na+ 4). The summary key `population_nodes_without_a_conductance_edge` is gone. h(VM_c) for +1 at GENE:SCN7A at
uniform gain 0.1, 0.5 and 0.9 is **+1.690e-4, +4.198e-3 and +1.341e-2**, exactly the trace's in-memory "+Na-only"
row. So on the branch as it stands, an SCN7A gain moves VM_c **up**. Nax still takes no gating edge: SCN7A matches no
voltage-gating pattern, and neither endothelin nor extracellular sodium has a gating edge to it. The trace's caveat
for H applies here too: this is a hybrid scratch build on the 6 December base, not v5.

## Summary of verdicts

- **T1** holds. The 5 paths on F, the H counts (1, 16 and 40 paths of 3, 4 and 5 edges) and every product and sum
  recompute exactly on my own rebuilds. One item is wrong: the 16 four-edge sodium pores include **three AMPA and one
  kainate**, not "four AMPA and two kainate" (the trace's list names 18 pores for 16 paths). Added: there are 191
  six-edge paths, net +2.8e-6. The largest is the positive NMDA-unblock route through Na+ c, which activates
  RCT_432162. It does not change the sign.
- **T2** holds: the pool edge is -1 x 1.3062 mV = |(-4.8594 x 0.0995)| x 2.7016, option (b) +24.5597, NALCN
  +19.1936, ratios 18.80 and 14.69, and every fixed point on F and H agrees. **Under option (c) the sign is down**, and
  this holds beyond the trace's uniform gains. It is negative under every random per-relation gain draw (20,000 on F,
  200 on H), with signed `binds`, with random node weights and with the carrier mask. Option (b) and the NALCN row are
  positive in every draw.
- **T3** holds. MAR_NAX_SODIUM is the only pore kept off VM_c by name. Another 9 + 21 lack an edge under structural
  rules, and none of the rules reads whether a pore is open or closed at rest. Two refinements. In code, the
  "unclassified" rule also takes a single-ion pore whose ion has no conductance term (there are none on H). And all 30
  are catalysed by SLC genes or by the Na+/K+-ATPase, so **by gene family, Nax is the only ion channel on H that moves
  an ion across the plasma membrane and has no conductance edge**.
- **T4** holds. VM_c is one node, named and built as a neuron's potential on Düsterwald et al. 2018's constants. It
  has weight 1 in every cell class, as does MAR_NAX_SODIUM. Na+ e is a pool with weight 0 into VM_c that feeds Nax by
  mass action. The endothelin genes are present and have no edge to Nax. Minor: EDNRB has nine `couples_primary`
  edges, not eight.
- **T5** holds: every file, hash, row count and value recomputes. The 37b line numbers (:2970-2990) were right when
  the trace read them and have been at :2988 onward since `3735c701`.
- **Not checkable here**: whether any of this matches the physiology is a source question for a Fable pass. That
  covers claims (3) and (4) of the side conversation and which cell VM_c should represent. The remark about the
  gene/protein split was not rechecked.
'''
open(p, "w", encoding="utf-8").write(t)
print("ok")
