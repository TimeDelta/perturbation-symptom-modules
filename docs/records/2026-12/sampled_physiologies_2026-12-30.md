# Sampling physiologies to carry the uncertainty in sourced constants

30 December 2026. Decision 9.212, accepted and not built. The owner's ruling came relayed with their approval from
another of their chats, over four messages; the two sentences quoted in the decision row are theirs word for word,
and the scheme below is the relaying session's read-back, which they corrected once and then accepted. Nothing here
is registered, and nothing is amended: this is a record of what was decided and of what is still owed.

## Where it came from

The HTR1A affinity dispute (`docs/records/2026-12/htr1a_affinity_dispute_2026-12-27.md`, filed for decision 9.191)
set out a published range for HTR1A's affinity for serotonin of 0.2 to 9.5 nM, against the depletion nulls. A Fable
pass recommended fixing a value and propagating it. This ruling replaces that reading: the spread is carried rather
than collapsed.

The owner's own framing, which the relaying session reports from a message too old to attach: "sample (method TBD)
within each range X times and extend the training data that way (the training data then gets optimized over multiple
sampled physiologies with all params shared in-place across them)", with the condition that "Each range type will
have to have its assumed distribution ruled independently and only if all can be reasonably assumed."

## The scheme as accepted

1. **The constant stays fixed, not learned.** The uncertainty is carried by sampling rather than by spending a
   parameter, which keeps the ground of decision 9.170.
2. **Each sampled physiology draws every uncertain constant** from a distribution registered for its range type.
   Every type is ruled on its own, and the scheme is adopted only if each type can reasonably be assumed a
   distribution.
3. **All X physiologies enter training**, with the parameters shared in place across them.
4. **The range ends stay out of the training draws.** All-mins, all-maxes and any further extreme reads are
   evaluated on the finished fit. The owner's word on this was "Reporting only".
5. **Each physiology records the drawn value of every constant**, and per-draw predictions on the scored rows are
   kept rather than the loss alone, so a slope per constant can be regressed off the Monte Carlo sample.
6. **The condition on the ruling**: where X must be too large for tractability, the fallback is one-at-a-time —
   everything held at centre, one constant moved to its min and then its max, two reads a constant, no training
   draws.

### The flag that was dropped, and why

The owner had earlier proposed that each physiology record which constants sat at an end. They then asked what that
clause could mean once the ends were out of the loss, and the answer is nothing: with continuous draws no training
physiology sits at an end, so the flag would always be empty. Recording the drawn values instead gives a slope per
constant rather than a two-level contrast. The catch, which the relaying session raised and which the open items
below carry, is resolution: with many uncertain constants, X has to sit well above their number before slopes can be
fitted, and plain random draws are the least efficient design for attribution.

## What is owed, and by whom

- **The sampling method inside each range.** Not settled.
- **X itself.** Not settled. Note that decision 9.170 already carries an open threshold called X, for when an edge
  parameter may be learned; they are different quantities and should not be conflated.
- **What counts as "too large for tractability", and who judges it.** The condition cannot be applied without one,
  and neither was given.
- **Whether this governs the January confirmatory run or only later work.** If it governs the January run it needs
  amendments to item 52 and to the input freezes of decisions 9.111 and 9.151, because sampling makes the input
  distribution part of the model. This is the owner's call and they have not made it.

## Two points of the relaying session's own, recorded as theirs

Neither is the owner's and neither was ruled.

- **The typology should split first on the kind of range.** Real physiological variation, as the ambient serotonin
  band of 0.7 to 2.8 nM is, differs from ignorance about one number, as HTR1A's 0.2 to 9.5 nM is: marginalising is
  plainly right for the first and is a prior to own for the second.
- **A check is owed before any build**: that a learnable gate cannot absorb a sampled constant by closing its edge,
  which would be a directional bias rather than variance. The ground is that a parameter and a gate on one edge are
  "parallel to first order", which `docs/records/2026-12/affinity_and_occupancy_fixed_values_2026-12-27.md`
  attributes to decision 9.170.
