# Why `sign-bottleneck-412b` cannot be landed as built: the check of 28 December 2026

Class: record. Recorded 28 December 2026. Append only.

What this is: the result of setting up the landing of `backup/2026-12-08/sign-bottleneck-412b`, which rows 4.12b
and 8.3 both record as owed. Nothing was landed, nothing was resolved and no row was closed. Checked at `8e0194f4`,
which `main` still points at; the work was done in a throwaway worktree, since removed.

## 1. The branch is where the rows say

`git ls-remote` gives `refs/heads/backup/2026-12-08/sign-bottleneck-412b` at `0a177462`, and row 4.12b names
`ab2e3aeb` and `0a177462`. Those two commits are exactly the 4.12b work:

- `ab2e3aeb` "Decision 4.12 (option (a) of 4.12b, 8.3): the bottleneck over routes of the settled sign, behind a
  switch"
- `0a177462` "Settled-sign bottleneck: read gated signs on mixed-sign slots, and close the review's test gaps (item
  4.12b)"

The other 175 commits on the branch are unrelated project work of early December, most of it since on `main` by
other routes. So a landing is these two commits, not the branch.

## 2. It does not merge, and the cherry-pick narrows but does not solve it

Merging the branch whole into `main` conflicts in **54 files**, among them `CLAUDE.md`, `docs/open_decisions.md`,
`docs/preregistration.md`, `docs/references.bib` and every generated page. Cherry-picking the two commits instead
narrows it to **one file, `mechanistic_pathway_learning/models/linear_response_encoder.py`, in four hunks**. The
merge base is `567c1ff8`, with 177 commits on the branch and 668 on `main` since.

## 3. What the conflict actually is, which is the finding

The four hunks are not two readings of the same design. They are the branch being written against a propagation
that `main` no longer has.

Decision 9.157's root-finder, Anderson mixing forward with implicit differentiation backward, replaced the damped
iteration after this branch was cut. `main`'s encoder names its parameters (`anderson_memory`,
`adjoint_tolerance` and the rest) **15 times**; the branch's encoder names them **not once**. The signature hunk
shows it plainly: where `main` now carries `fixed_point_absolute_tolerance`, `max_relaxation_steps`,
`anderson_memory`, `anderson_regularization`, `adjoint_tolerance`, `adjoint_max_iterations` and `solve_dtype`, the
branch adds `bottleneck_route_sign: str = "unsigned"`.

The comment hunk says why that matters for this particular build. `main`'s own text reads that bounding the
bottleneck by the rounds the propagation took would make a numerical tolerance set a physiological ceiling, "and
the root-finder that replaced it counts map evaluations, which are not rounds of the propagation at all". The
4.12b bottleneck is taken over routes across rounds. On `main` there are no longer rounds of the propagation in
that sense.

So this is not a landing whose conflicts need resolving. It is a build that needs re-implementing against the
root-finder, and a session that resolves the four hunks by hand would produce something that compiles and whose
physiology nobody has checked. That is why nothing was resolved here.

## 4. The cache cost

Row 4.12b calls "the per-seed bottleneck cache, which the signed pass cannot use" the one real cost left, and asks
for "a careful implementation pass with the cache cost measured". The branch carries
`experiments/measure_settled_sign_bottleneck_cost.py`, 150 lines, with its test, and `main` has neither. No page or
record of what the measurement came to is on the branch: the script exists, its result does not. And whatever it
would have measured, it was written against the pre-root-finder propagation, so a figure from it would not describe
what a re-implementation costs.

## 5. What is owed, unchanged by this

The amendment to item 20, the limiting-step rule computed by `class_bottleneck`, registering the signed form, with
its `Amends:` trailer. It is not written here: it would register a form that does not yet exist on `main`.

## 6. What this record does not do

It does not close 4.12b or 8.3, which is the owner's to do and which they have not asked for. It does not edit
either row: both say the landing is owed, and whether that becomes a re-implementation instead is a modelling
decision rather than a fact a session may correct into them. And it does not touch the branch, which stays as it is
on origin.
