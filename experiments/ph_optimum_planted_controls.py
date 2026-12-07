"""Controls 2 and 3 for a learned per-protein pH optimum (decision 9.135), on small planted worlds. SKELETON.

Why. On 6 December 2026 the owner ruled that centring every enzyme's pH-activity curve on its compartment's resting
pH is a defect; on 7 December 2026 they set the fallback for an enzyme with no measured human optimum: the same
protein measured in another species, else an optimum and a width learned per protein and shared across every
compartment the protein acts in. They doubted that the sharing pins the pair and approved two cheap label-blind
controls, which this script runs on planted worlds only (no real symptom label is read and no real graph is loaded):

- Control 2, output Jacobian and mirror check (no fit): how much the outputs move when each protein's centre and
  width move, the rank of the output Jacobian in each protein's (centre, width) pair beside the head's per-node gate
  columns, and whether replacing a centre c by its mirror 2 * rest - c changes any output.
- Control 3, planted recovery with a null world (fits): world A plants centres on both sides of rest and widths inside
  the S3a bounds, fits, and scores recovery; world B plants every centre at rest and edge-by-edge gain differences
  inside a relation instead, and measures how far the learned centres drift from rest.

This commit holds the plan and the criteria only; nothing has been run.

Criteria stated before the run (proposed by the session's brief of 7 December 2026, not ruled by the owner):
- Control 2: if the (centre, width) pair has rank one, or the mirror changes no output, for most proteins of a world, the pair is
  not identifiable there and the centre would be frozen (at rest, or the weight normalised at rest) for those proteins.
- Control 3: if side-of-rest accuracy in world A is near one half, or the drift of learned centres from rest in world B is as large
  as the recovered offsets in world A, the learned centre is not recovering an optimum.
"""
from __future__ import annotations


def main() -> None:
    raise NotImplementedError("skeleton: the controls are built in the next commit")


if __name__ == "__main__":
    main()
