"""The root-finder of decision 9.157: Anderson mixing forward, implicit differentiation backward, for a fixed point
h = F(h) whose map acts on each column of the state on its own.

What it is for. Amendment item 40 (4) and 37f (7) rule that the encoder's forward pass reaches its steady state by a
root-finder "accelerated by Anderson mixing" and that "the backward pass differentiates implicitly, with a matrix-free
iterative solve"; 37f (7) reads "the damped iteration replaced by a root-finder with implicit differentiation, started
from rest". Decision 9.157 (30 November 2026) builds it first, on the linear-response encoder as it stands, with no warm
start from an earlier epoch: LinearResponseEncoder.response solves every fixed point with it
(LinearResponseEncoder.solve_to_the_fixed_point). The prototype of the same two steps is
mechanistic_pathway_learning/models/exposure_ramp.py (anderson_fixed_point, _implicitly_differentiated_state), which
mixes the whole tensor with one set of coefficients; it is left as it is, and this module is the per-column variant.

Columns. The encoder's map F acts on a state [nodes, columns, channels], and nothing in it couples two columns (a
column is a perturbation, or one seed's column under a cone normalisation): the sparse products act on the node axis,
the extracellular pool mixes channels within a column, and the presence mask, the input and the cone divisor are per
column. So each column is its own fixed-point problem, and anderson_by_column gives each column its own Anderson
coefficients, so that one slow perturbation does not set the mixing of the rest. Whether a column has settled is the
caller's test, which returns a verdict per column; as long as a column's verdict reads nothing outside its own
perturbation's columns, no perturbation's result depends on the batch it shares. The encoder's test reads a
perturbation as a whole: under forward_cone a perturbation's columns are its seeds and its response is their sum, so the
test is applied to that sum and its verdict given to each of the perturbation's columns
(LinearResponseEncoder.solve_to_the_fixed_point). A column is frozen at the first iterate that passes its test, the
columns of one perturbation together. The map is still evaluated on the whole batch at each step, so a call costs as
many map evaluations as its slowest column needs.

Anderson mixing (type II, the constrained least-squares form, as anderson_fixed_point in exposure_ramp.py): with the
residuals r_i = F(x_i) - x_i of the last memory + 1 iterates of a column, the coefficients a minimise |sum_i a_i r_i|^2
subject to sum_i a_i = 1, and the column's next iterate is sum_i a_i F(x_i). The mixing parameter is 1 because the
encoder's map is the round itself, h <- messages + input then the extracellular pool and the presence mask, applied once
with no extra relaxation (the owner removed damping on 7 December 2026; the round is undamped, and damping, kept as a
settable parameter, never moved the fixed point). With memory 0 it is the plain iteration x <- F(x), the plain
relaxation, and keeps no history. The residuals' inner products are accumulated in float64 (after
a sum over the channels in the state's dtype) and the small least-squares system is solved in float64 whatever the
state's dtype, with a regularization added to the Gram matrix's diagonal, relative to its largest diagonal entry; a
column whose system cannot be solved takes the plain step. The regularization and the memory set how fast the
iteration settles, not where: a column is accepted only by its settle test, which reads the map itself.

Stability. Item 40 (4) reads only stable states ("Stable means the relaxation settles on the state"; since 7 December
2026 its test, once built, reads the continuous-time condition, every eigenvalue's real part below one), and the
prototype keeps an Anderson state only where the linearized relaxation contracts at it (relaxation_growth_rate). Nothing
here checks it, because on the encoder this is built for, under its mean aggregator (the default) and every
normalisation but spectral, the fixed point is unique and the relaxation settles on it from anywhere (the gains are
bounded by the 0.9 clamp and every row of the normalised absolute adjacency sums to at most one, both kept in this build
by 9.157 (b)): on a graph without entry nodes the map is a contraction by 0.9 in the max norm, and on one whose entry
nodes receive no edge these bounds do not make it one, an entry edge being added outside the normalisation with a gain
the clamp does not bound, but the first round sets the entry nodes to their inputs and the other nodes contract by 0.9
from there (linear_response_encoder.py's module docstring; under a cone normalisation either contraction holds on the
states the solve visits, which are zero outside the column's cone, not on every state: LinearResponseEncoder.response).
Where an entry node receives an edge, a loop through it can break this (found 8 December 2026, not measured on a built
graph). Under the spectral normalisation, whose rows can sum to more than one, none of this follows from these bounds
(LinearResponseEncoder.response, which gives two examples), nor under the encoder's softmax_mixture aggregator
(linear_response_encoder.py's CrossRelationAggregator). A column is still accepted only by its settle test. The check
belongs with saturation inside the loop (37f (1)), which can make several states.

The settle tests. Forward, settled_by_node: every node and channel of a column of the state it is given within
|F(h) - h| <= rtol * |h| + atol (the encoder gives it each perturbation's state, the sum of its seed columns under
forward_cone), the per-node form of the amendment of item 7 (decision 9.157 (a)), its tolerance ruled by the owner on 7
December 2026 after they asked on 30 November 2026 "shouldn't it be max relative change in node activation between
rounds?"; with the round undamped F(h) - h is the steady-state residual itself. The absolute part is there because a purely relative test never ends at a node
whose settled value is zero, which the negative edges allow. settle_ratio gives, per column, the largest ratio of a
node's change to its allowance, which is at most 1 exactly where the column passes; the encoder reports it for a
perturbation that does not. Backward, settled_by_column_norm: the adjoint's residual, largest absolute entry per
column, at most a tolerance times the adjoint's own largest entry, since a gradient has no natural absolute scale.

Implicit differentiation (attach_implicit_gradient). At a fixed point h* = F(h*, theta) the gradient of a loss L is
dL/dtheta = (dF/dtheta)^T w with w solving w = g + J^T w, where g = dL/dh and J = dF/dh at h*. This is the derivative
of the fixed point h*(theta) itself, which does not depend on the damping: in the encoder's round the combination
(1 - d) h + d (messages + input) is followed by the extracellular pool's mean and the presence mask, both linear
projections (call their product P), and a fixed point lies in P's range, so h* = P ((1 - d) h* + d (messages + input))
reduces to h* = P (messages + input) for every damping d in (0, 1]. So neither does the gradient, which is why removing
damping (the owner, 7 December 2026, setting d to 1) leaves both the fixed point and its gradient unchanged. The settled state is
re-attached to the graph
by one application of the map to h*.detach() with the parameters attached, and a hook on that tensor replaces the
incoming gradient g by w, so autograd's own pass through the one application gives (dF/dtheta)^T w. J^T is applied
matrix-free by reverse-mode products on one recorded evaluation of the map, as _reverse_mode_jacobian_product in
exposure_ramp.py does, and w is found by anderson_by_column; a solve that does not settle within its cap raises, as the
prototype does. The forward rounds run under torch.no_grad, so the backward pass keeps no per-round graph: its memory is
that of two evaluations of the map and the adjoint's Anderson history, whatever the number of rounds.
"""
from __future__ import annotations

import dataclasses
from collections.abc import Callable

import torch
from torch import Tensor

FixedPointMap = Callable[[Tensor], Tensor]
ColumnTest = Callable[[Tensor, Tensor], Tensor]  # (iterate, map value at it) -> [columns] bool, True where settled


def _axis(column_dim: int, num_axes: int) -> int:
    """column_dim as an axis from 0 of a tensor with num_axes axes; a negative one counts from the last axis, as in
    torch, and one out of range raises IndexError."""
    if not -num_axes <= column_dim < num_axes:
        raise IndexError(f"column_dim {column_dim} is out of range for a tensor with {num_axes} axes")
    return column_dim % num_axes


def _per_column(tensor: Tensor, column_dim: int, reduce: str) -> Tensor:
    """[columns]: tensor reduced over every axis but column_dim ("all", "amax", or "sum", returned in float64);
    column_dim may count from the end (-1 is the last axis).

    The last axis, when it is not column_dim, is reduced first and on its own: it is contiguous, so this is several
    times faster than one reduction over strided axes. A sum takes that first step in the tensor's dtype, over a few
    entries (the channels), and accumulates the rest in float64."""
    column_dim = _axis(column_dim, tensor.dim())
    if tensor.dim() > 1 and column_dim != tensor.dim() - 1:
        if reduce == "all":
            tensor = tensor.all(dim=-1)
        elif reduce == "amax":
            tensor = tensor.amax(dim=-1)
        else:
            tensor = tensor.sum(dim=-1)
    other = tuple(axis for axis in range(tensor.dim()) if axis != column_dim)
    if reduce == "sum":
        tensor = tensor.to(torch.float64)
    if not other:
        return tensor
    if reduce == "all":
        return tensor.all(dim=other)
    if reduce == "amax":
        return tensor.amax(dim=other)
    return tensor.sum(dim=other)


def _column_shape(state: Tensor, column_dim: int) -> list[int]:
    """The shape that puts a [columns] vector on column_dim (which may count from the end) and broadcasts it over every
    other axis."""
    column_dim = _axis(column_dim, state.dim())
    return [-1 if axis == column_dim else 1 for axis in range(state.dim())]


def settled_by_node(iterate: Tensor, value: Tensor, relative_tolerance: float, absolute_tolerance: float,
                    column_dim: int) -> Tensor:
    """[columns] bool: True where every entry of the column has |F(h) - h| <= rtol * |h| + atol (module docstring)."""
    allowance = iterate.abs().mul_(relative_tolerance).add_(absolute_tolerance)
    return _per_column((value - iterate).abs_() <= allowance, column_dim, "all")


def settle_ratio(iterate: Tensor, value: Tensor, relative_tolerance: float, absolute_tolerance: float,
                 column_dim: int) -> Tensor:
    """[columns] float64: the largest over the column of |F(h) - h| / (rtol * |h| + atol), at most 1 exactly where
    settled_by_node passes; an entry with no change counts 0 and one with a change and no allowance counts inf."""
    change = (value - iterate).abs().to(torch.float64)
    allowance = relative_tolerance * iterate.abs().to(torch.float64) + absolute_tolerance
    ratio = torch.where(change == 0, torch.zeros_like(change),
                        torch.where(allowance > 0, change / allowance.clamp_min(torch.finfo(torch.float64).tiny),
                                    torch.full_like(change, float("inf"))))
    if ratio.numel() == 0:
        return torch.zeros(iterate.shape[column_dim], dtype=torch.float64, device=iterate.device)
    return _per_column(ratio, column_dim, "amax")


def settled_by_column_norm(iterate: Tensor, value: Tensor, relative_tolerance: float, column_dim: int) -> Tensor:
    """[columns] bool: True where the largest absolute residual of the column is at most relative_tolerance times the
    largest absolute entry of the iterate (an all-zero column with a zero residual passes)."""
    residual = _per_column((value - iterate).abs(), column_dim, "amax")
    size = _per_column(iterate.abs(), column_dim, "amax")
    return residual <= relative_tolerance * size


@dataclasses.dataclass(frozen=True)
class ColumnSolve:
    """The outcome of anderson_by_column: the state (each settled column at the iterate that passed its test, each
    other column at the last iterate), which columns settled, the map evaluations made, and last_value, the map's value
    at the state, F(state), from the last evaluation (None when the map was not evaluated). Under the plain iteration
    (memory 0) last_value is the next iterate of every column not settled, so a caller can continue the iteration from
    it without evaluating the map again."""

    state: Tensor
    settled: Tensor
    map_evaluations: int
    last_value: Tensor | None = None


def _mixing_coefficients(gram: Tensor, regularization: float) -> Tensor:
    """[columns, k] coefficients minimising |sum_i a_i r_i|^2 with sum_i a_i = 1, from the [columns, k, k] float64 Gram
    matrix of the residuals, with the regularization relative to each column's largest diagonal entry. A column whose
    system is singular or gives non-finite coefficients takes the plain step (all weight on the newest iterate)."""
    num_columns, size = gram.shape[0], gram.shape[1]
    identity = torch.eye(size, dtype=gram.dtype, device=gram.device).expand(num_columns, size, size)
    largest = gram.diagonal(dim1=1, dim2=2).amax(dim=1)
    system = torch.where((largest > 0)[:, None, None], gram + regularization * largest[:, None, None] * identity, identity)
    weights, info = torch.linalg.solve_ex(system, torch.ones(num_columns, size, dtype=gram.dtype, device=gram.device))
    total = weights.sum(dim=1, keepdim=True)
    coefficients = weights / total
    usable = (info == 0) & torch.isfinite(coefficients).all(dim=1) & (total.squeeze(1).abs() > 0)
    plain = torch.zeros_like(coefficients)
    plain[:, -1] = 1.0
    return torch.where(usable[:, None], coefficients, plain)


def anderson_by_column(fixed_point_map: FixedPointMap, initial_state: Tensor, column_dim: int, memory: int,
                       regularization: float, column_settled: ColumnTest, iteration_cap: int,
                       frozen_columns: Tensor | None = None) -> ColumnSolve:
    """x = fixed_point_map(x), each column mixed with its own Anderson coefficients (module docstring); memory 0 is the
    plain iteration x <- F(x).

    At each step the map is evaluated on the whole state and column_settled(x, F(x)) is read; a column that passes is
    frozen at that iterate. The solve returns as soon as every column has passed, or after iteration_cap evaluations
    with the columns that have not passed at their last iterate. frozen_columns ([columns] bool) are held at their
    initial value and count as settled from the start (the plain fallback after Anderson mixing uses it to keep the
    columns Anderson mixing settled). A state with no columns is returned at once, with no map evaluation. Run it
    under torch.no_grad for a forward solve; the map's values are detached. column_dim may count from the end."""
    if memory < 0 or int(memory) != memory:
        raise ValueError("memory must be a whole number, zero or more")
    if regularization < 0.0:
        raise ValueError("regularization must be zero or more")
    if iteration_cap < 1 or int(iteration_cap) != iteration_cap:
        raise ValueError("iteration_cap must be a whole number, one or more")
    iterate = initial_state.detach().clone()
    column_dim = _axis(column_dim, iterate.dim())
    num_columns = iterate.shape[column_dim]
    shape = _column_shape(iterate, column_dim)
    settled = (torch.zeros(num_columns, dtype=torch.bool, device=iterate.device) if frozen_columns is None
               else frozen_columns.to(device=iterate.device, dtype=torch.bool).clone())
    if num_columns == 0:
        return ColumnSolve(iterate, settled, 0)
    values: list[Tensor] = []  # F(x_i) of the history; the residuals below are F(x_i) - x_i
    residuals: list[Tensor] = []
    gram = torch.zeros(num_columns, 0, 0, dtype=torch.float64, device=iterate.device)
    for evaluation in range(1, iteration_cap + 1):
        value = fixed_point_map(iterate).detach()
        residual = value - iterate
        settled = settled | column_settled(iterate, value)
        if bool(settled.all()) or evaluation == iteration_cap:
            return ColumnSolve(iterate, settled, evaluation, value)
        if memory == 0:  # the plain iteration: no history, no mixing
            iterate = torch.where(settled.view(shape), iterate, value)
            continue
        values.append(value)
        residuals.append(residual)
        if len(residuals) > memory + 1:
            del values[0], residuals[0]
            gram = gram[:, 1:, 1:]
        # the Gram matrix of the history's residuals per column, kept from step to step and extended by the new
        # residual's inner products, accumulated in float64 (module docstring)
        products = torch.stack([_per_column(residual * earlier, column_dim, "sum") for earlier in residuals], dim=1)  # [columns, k]
        size = len(residuals)
        extended = torch.zeros(num_columns, size, size, dtype=torch.float64, device=iterate.device)
        extended[:, :-1, :-1] = gram
        extended[:, -1, :] = products
        extended[:, :, -1] = products
        gram = extended
        if len(residuals) == 1:
            mixed = value
        else:
            coefficients = _mixing_coefficients(gram, regularization).to(iterate.dtype)  # [columns, k]
            mixed = values[0] * coefficients[:, 0].view(shape)
            for index in range(1, len(values)):
                mixed.addcmul_(values[index], coefficients[:, index].view(shape))
        iterate = torch.where(settled.view(shape), iterate, mixed)
    raise AssertionError("unreachable: the loop returns at its last evaluation")


@dataclasses.dataclass
class AdjointSettings:
    """The backward solve's settings: Anderson mixing's memory and regularization (as in the forward), the relative
    tolerance of settled_by_column_norm and the cap on its evaluations."""

    memory: int
    regularization: float
    tolerance: float
    iteration_cap: int


def attach_implicit_gradient(fixed_point_map: FixedPointMap, fixed_point: Tensor, column_dim: int,
                             settings: AdjointSettings, record: list[dict] | None = None) -> Tensor:
    """fixed_point_map(fixed_point.detach()) with the parameters attached, its incoming gradient g replaced on the way
    back by the w solving w = g + J^T w (module docstring). Without gradients enabled it is the one application alone.

    J^T is applied by reverse-mode products on one evaluation of the map at the fixed point, recorded when the backward
    pass reaches the hook, so a forward pass that is never differentiated does not pay for it. record, when given,
    receives one entry per adjoint solve. Raises RuntimeError when the adjoint does not settle within its cap."""
    reattached = fixed_point_map(fixed_point.detach())
    if not reattached.requires_grad:
        return reattached
    anchor = fixed_point.detach()

    def adjoint(upstream: Tensor) -> Tensor:
        with torch.enable_grad():
            probe = anchor.clone().requires_grad_(True)
            value = fixed_point_map(probe)

        def transpose_product(vector: Tensor) -> Tensor:
            with torch.enable_grad():
                (gradient,) = torch.autograd.grad(value, probe, vector, retain_graph=True, allow_unused=True)
            return torch.zeros_like(vector) if gradient is None else gradient

        upstream = upstream.detach()
        solve = anderson_by_column(lambda vector: upstream + transpose_product(vector), upstream, column_dim,
                                   settings.memory, settings.regularization,
                                   lambda iterate, mapped: settled_by_column_norm(iterate, mapped, settings.tolerance, column_dim),
                                   settings.iteration_cap)
        settled = bool(solve.settled.all())
        if record is not None:
            record.append({"map_evaluations": solve.map_evaluations, "settled": settled,
                           "columns": int(solve.settled.numel()), "columns_settled": int(solve.settled.sum())})
        if not settled:
            raise RuntimeError(f"the adjoint solve of the implicit backward pass did not settle within {settings.iteration_cap} "
                               f"evaluations ({int((~solve.settled).sum())} of {solve.settled.numel()} columns unsettled)")
        return solve.state

    reattached.register_hook(adjoint)
    return reattached
