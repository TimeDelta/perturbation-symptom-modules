# What stands between item 37f and its build, read on 29 December 2026

Class: record. Recorded 29 December 2026. Append only.

**Why.** The owner asked for item 37f to be built. It cannot be built as it stands, and the reasons are not this
session's reading: each is written into the item, into decision row 9.81, into decision row 9.191 or into the gate
script's own docstring. They are set out here so the owner can clear them in one pass. **Nothing was built and no
registered value was changed.** Read at `origin/main` e400378d, on the v0.5 release (v5 rebuild of 14 December 2026,
`git_commit` 80274838, 49,652 nodes, 274,506 edges).

## The item's own gate

Item 37f: "Decision 9.81's four counts, a count of positive-feedback cycles and the scoping of which node kinds can
take a sourced headroom **come before the build**." Row 9.81 repeats it: "owed before the build, on the v5 rebuild:
this row's four counts and the positive-feedback cycle count", with the row's status reading **"ruled and
registered, not built"**.

`experiments/measure_saturation_counts.py` already exists and takes counts 1, 2 and 4 and the cycles. It was found
built, not written here. Its docstring states two of the blockers below independently of this reading.

## Part by part

| part of 37f | state on 29 December 2026 |
| --- | --- |
| (1) saturation inside the loop, "Michaelis-Menten or Hill" | **The form is not registered.** The disjunction is as far as the registration goes, and "neither the slope at rest nor the ceiling's relation to the slope is registered" (`settle_point_as_built_2026-12-08_definition.md`). The only concrete form in the repository is the exposure-ramp pilot's stand-in, S(x) = (1 + H) / (1 + H exp(-n x)) - 1, which that record calls "test values, not sourced, registered or physiological" |
| (2) floor at -1 for every node | No blocker found |
| (3) sourced upward headroom per node, `[P 13]` by item 37e | **Blocked: the tables do not exist.** The Fable pass of 27 December 2026 reports that "block (a)'s count cannot be taken because the sourced headroom tables do not exist yet" |
| (4) learned headroom per relation type as the fallback | **Superseded by decision 9.191**, whose row records "37f (4), ambient serotonin and the peptide bands: all three removed, with the sourced siblings' median standing in for the headroom; this settles that 37f (4) is not learned". The replacement needs the same tables as (3), and the 27 December record says each such reversal "needs an amendment" |
| (5) the 0.9 gain clamp removed | Buildable in itself, but item 42 records that the clamp is what holds every eigenvalue at or below 0.9, and that once it goes the stability test "reads the continuous-time condition", which is itself registered as not yet built |
| (6) bottleneck and pH ceiling inside the loop | Decision 9.135's per-protein pH optimum and width were also removed from the learned parameters by 9.191, so this part waits on those sourced values in the same way as (3) |
| (7) root-finder and noisy-OR readout | **Already settled elsewhere**: the root-finder is built (decision 9.157, on `main` since 8 December 2026), and (7)'s readout was replaced by item 42's "the branch from rest is read" |

## The five gating counts

| count | state |
| --- | --- |
| 1. perturbations with more than one seed | Computable now |
| 2. per candidate operator, the (perturbation, node) pairs at which it fires | Needs the sourced headroom table of (3), which does not exist; the script takes `uniform:H` as a stand-in or `none` instead |
| 3. the labelled contrasts | **Blocked.** Defined by the owner on 25 December 2026 on the modules grown from the current encoder, and "growth of the modules is not built (decision 9.161: 'No growth code exists')". `experiments/run_main_model.py` names no growth flag, and the repository's own task list still has wiring growth into the training loop as in progress |
| 4. cones reaching a proton node | Computable now |
| 5. positive-feedback cycles | Computable now |

## What running even the gate measurement needs from the owner

The script refuses to default four arguments, each marked in its help text "no default, the choice is the owner's":
`--gains` (`init`, or `fixed:G`), `--ceiling` (a headroom table, `uniform:H` as a stand-in, or `none`),
`--cycle-edges` (`stored` or `encoder`) and `--max-cycle-length` (the bound of the cycle enumeration). A run was
started on the v0.5 release with `--gains init --ceiling none --cycle-edges stored --max-cycle-length 4` **purely to
confirm the script runs end to end on this release**; its output is in the session scratchpad, is not a record of
any count, and is not committed.

## The shortest path to a build

Two of these decide whether 37f is buildable at all, and neither is a measurement: **the saturation form of (1)**,
and **the amendment that 9.191's removal of (4) needs**. The sourced headroom tables of item 37e block (2), (3) and
the replacement for (4) together, and module growth blocks count 3. The owner's wish, recorded in row 9.81, is "the
saturation inside the loop for the January confirmatory", so the order that serves it is: rule the form, amend (4),
source the headroom tables, then take the counts.
