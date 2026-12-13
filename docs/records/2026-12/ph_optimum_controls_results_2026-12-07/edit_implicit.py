"""One-off edit of experiments/ph_optimum_planted_controls.py: an implicit Jacobian for the iterated arms, the message
function at module level, and control 2 parts saved to disk as they finish."""
from pathlib import Path

path = Path("experiments/ph_optimum_planted_controls.py")
text = path.read_text()


def replace(old: str, new: str) -> None:
    global text
    assert text.count(old) == 1, old[:90]
    text = text.replace(old, new)


# 1. the messages at module level
replace('''    catalysis = values[layout.catalysis_index]

    def messages(state: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        if arm.attach == "edge":  # each catalysis edge's message scaled by its own slot's weight
            carried = (catalysis[:, None] * weights) * (layout.catalysis_source @ state)
            return other @ state + layout.catalysis_target @ carried
        node_factor = 1.0 + layout.reaction_mean @ (weights - 1.0)
        return node_factor * (adjacency @ state)

    def step(state: torch.Tensor, inputs: torch.Tensor) -> torch.Tensor:
        weights = slot_weights(arm, layout, centre, width, ph_shift(layout, state, params["sensitivity"]), slot_centre)
        return (1.0 - DAMPING) * state + DAMPING * (messages(state, weights) + inputs)
''', '''    catalysis = values[layout.catalysis_index]

    def step(state: torch.Tensor, inputs: torch.Tensor) -> torch.Tensor:
        return (1.0 - DAMPING) * state + DAMPING * undamped_map(arm, layout, prepared, params, state, inputs)
''')
replace('''def head_output(head: dict, field: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:''', '''def weighted_messages(arm: Arm, layout: Layout, prepared: dict, state: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
    """[N, B] the messages of one step inside the solve: the sum over relations of gain * share * source field, with
    each catalysis message scaled by its slot's weight (edge) or every message into a catalysed reaction by the mean of
    its catalysts' weights (node). weights is [Q, B] or [Q, 1]."""
    if arm.attach == "edge":
        carried = (prepared["values"][layout.catalysis_index][:, None] * weights) * (layout.catalysis_source @ state)
        return prepared["other"] @ state + layout.catalysis_target @ carried
    node_factor = 1.0 + layout.reaction_mean @ (weights - 1.0)
    return node_factor * (prepared["adjacency"] @ state)


def undamped_map(arm: Arm, layout: Layout, prepared: dict, params: dict, state: torch.Tensor, inputs: torch.Tensor) -> torch.Tensor:
    """G(h) = messages(h, w(h)) + u, the map whose fixed point the damped iteration of settle reaches (damping sets the
    path to it, not where it is)."""
    weights = slot_weights(arm, layout, params["centre"], params["width"], ph_shift(layout, state, params["sensitivity"]), params.get("slot_centre"))
    return weighted_messages(arm, layout, prepared, state, weights) + inputs


def implicit_output_jacobian(world: World, layout: Layout, arm: Arm, head: dict, params: dict, prepared: dict, rows, field: torch.Tensor
                             ) -> tuple[np.ndarray, np.ndarray]:
    """(dP/dc, dP/ds), each [B * S, P], at a settled field of an arm iterated inside the solve, by the implicit function
    theorem: at h = G(h), dh/dtheta = (I - dG/dh)^-1 dG/dtheta, taken per perturbation (G acts on each perturbation's
    column alone) and carried through the head by forward-mode differentiation. field must be settled (every column of
    rows converged); the result is the derivative of the fixed point itself, which differentiating through a fixed
    number of damped steps approaches as the steps grow (tests/test_ph_optimum_planted_controls.py compares the two)."""
    rows = np.asarray(rows)
    inputs = world_input(world)[:, rows]
    centre, width = params["centre"], params["width"]
    by_centre, by_width = torch.func.jacfwd(lambda c, s: undamped_map(arm, layout, prepared, {**params, "centre": c, "width": s}, field, inputs),
                                            argnums=(0, 1))(centre, width)  # [N, B, P] each
    column = lambda state, column_input: undamped_map(arm, layout, prepared, params, state[:, None], column_input[:, None])[:, 0]  # noqa: E731
    by_state = torch.func.vmap(torch.func.jacfwd(column, argnums=0), in_dims=(1, 1))(field, inputs)  # [B, N, N]
    system = torch.eye(layout.num_nodes, dtype=DTYPE)[None] - by_state
    tangents = torch.linalg.solve(system, torch.cat([by_centre, by_width], dim=2).permute(1, 0, 2))  # [B, N, 2P]
    probability = lambda state: head_output(head, state)[0].reshape(-1)  # noqa: E731
    outputs = torch.func.vmap(lambda tangent: torch.func.jvp(probability, (field,), (tangent,))[1])(tangents.permute(2, 1, 0))  # [2P, B * S]
    num_proteins = centre.shape[0]
    return outputs[:num_proteins].T.numpy(), outputs[num_proteins:].T.numpy()


def head_output(head: dict, field: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:''')

# 2. control 2 uses it for the iterated arms
replace('''    Where the solve is iterated, a perturbation whose iteration does not settle within CONTROL2_MAX_ITERATIONS at the seed is
    left out of every reading of the configuration (counted in unconverged_perturbations), the Jacobian is taken by
    forward-mode differentiation through as many fixed steps as the slowest settling perturbation took, and a mirror's
    output change is read over the perturbations that settle under the mirror too (the rest counted per protein)."""''',
        '''    The Jacobian is taken by forward-mode differentiation where the fixed point is an exact solve, and by the implicit
    function theorem where the solve is iterated (implicit_output_jacobian). There a perturbation whose iteration does
    not settle within CONTROL2_MAX_ITERATIONS at the seed is left out of every reading of the configuration (counted in
    unconverged_perturbations), and a mirror's output change is read over the perturbations that settle under the
    mirror too (the rest counted per protein)."""''')
replace('''    rows = np.flatnonzero(everything["converged"])
    steps = int(everything["column_iterations"][rows].max()) if arm.placement == "inside" and arm.deviation == "live" else None
    with torch.no_grad():
        probability, activation, settled = outputs(centre0, width0, rows, steps)
    flat = lambda centre, width: outputs(centre, width, rows, steps)[0].reshape(-1)  # noqa: E731
    jacobian_centre, jacobian_width = torch.func.jacfwd(flat, argnums=(0, 1))(centre0, width0)  # [B * S, P] each
    jacobian_centre, jacobian_width = jacobian_centre.numpy(), jacobian_width.numpy()
    field = settled["field"]''', '''    rows = np.flatnonzero(everything["converged"])
    iterated = arm.placement == "inside" and arm.deviation == "live"
    with torch.no_grad():
        probability, activation, settled = outputs(centre0, width0, rows)
    field = settled["field"]
    if iterated:
        jacobian_centre, jacobian_width = implicit_output_jacobian(world, layout, arm, head, {**params, "centre": centre0, "width": width0}, prepared,
                                                                   rows, field)
    else:
        flat = lambda centre, width: outputs(centre, width, rows)[0].reshape(-1)  # noqa: E731
        jacobian_centre, jacobian_width = (jacobian.numpy() for jacobian in torch.func.jacfwd(flat, argnums=(0, 1))(centre0, width0))  # [B * S, P]''')
replace('''    return {"arm": arm.name, "seed_offset": seed_offset, "perturbations_read": int(len(rows)), "iterations": steps or 0,''',
        '''    return {"arm": arm.name, "seed_offset": seed_offset, "perturbations_read": int(len(rows)), "iterations": int(everything["column_iterations"][rows].max()),''')

# 3. control 2 parts saved as they finish
replace('''def run_control2(world_seeds, heads=("untrained", "planted"), seed_offsets=(0.0, 1.0, -1.0), arms=ARMS, world_size: dict | None = None,
                 jobs: int = 1) -> dict:
    """Control 2 for every world seed, head, arm and seed offset, one process per (world seed, head) when jobs > 1;
    world_size passes make_world's sizes (tests use a smaller world)."""
    tasks = [{"world_seed": seed, "head": head, "arms": [arm.name for arm in arms], "seed_offsets": list(seed_offsets), "world_size": dict(world_size or {})}
             for seed in world_seeds for head in heads]
    if jobs > 1:
        with multiprocessing.get_context("spawn").Pool(jobs) as pool:
            parts = pool.map(control2_world_head, tasks)
    else:
        parts = [control2_world_head(task) for task in tasks]
    return {"control": 2, "configurations": [configuration for part in parts for configuration in part]}''',
        '''def run_control2(world_seeds, heads=("untrained", "planted"), seed_offsets=(0.0, 1.0, -1.0), arms=ARMS, world_size: dict | None = None,
                 jobs: int = 1, parts_directory: Path | None = None) -> dict:
    """Control 2 for every world seed, head, arm and seed offset, one process per (world seed, head) when jobs > 1;
    world_size passes make_world's sizes (tests use a smaller world). With parts_directory each (world seed, head) part
    is written there as part_<seed>_<head>.json when it finishes, so that a run stopped part-way keeps what it did."""
    tasks = [{"world_seed": seed, "head": head, "arms": [arm.name for arm in arms], "seed_offsets": list(seed_offsets), "world_size": dict(world_size or {})}
             for seed in world_seeds for head in heads]
    parts = []

    def keep(part: list[dict]) -> None:
        parts.append(part)
        if parts_directory is not None and part:
            parts_directory.mkdir(parents=True, exist_ok=True)
            (parts_directory / f"part_{part[0]['world_seed']}_{part[0]['head']}.json").write_text(json.dumps(part, default=float) + "\\n")

    if jobs > 1:
        with multiprocessing.get_context("spawn").Pool(jobs) as pool:
            for part in pool.imap_unordered(control2_world_head, tasks):
                keep(part)
    else:
        for task in tasks:
            keep(control2_world_head(task))
    order = {(task["world_seed"], task["head"]): index for index, task in enumerate(tasks)}
    parts.sort(key=lambda part: order[(part[0]["world_seed"], part[0]["head"])] if part else -1)
    return {"control": 2, "configurations": [configuration for part in parts for configuration in part]}''')
replace('''                  **run_control2(arguments.world_seeds, heads=arguments.heads, arms=[ARM_BY_NAME[name] for name in arguments.arms], jobs=arguments.jobs)}''',
        '''                  **run_control2(arguments.world_seeds, heads=arguments.heads, arms=[ARM_BY_NAME[name] for name in arguments.arms], jobs=arguments.jobs,
                                 parts_directory=None if arguments.output is None else arguments.output.with_suffix(".parts"))}''')
path.write_text(text)
print("edited")
