"""One-off edit of experiments/ph_optimum_planted_controls.py: control 2 in parallel, cosine schedule in fits."""
from pathlib import Path

path = Path("experiments/ph_optimum_planted_controls.py")
text = path.read_text()
start = text.index("def run_control2(")
end = text.index("# ---------------------------------------------------------------- control 3")
new_run_control2 = '''def control2_world_head(task: dict) -> list[dict]:
    """Control 2 for one world seed and one head over the task's arms and seed offsets (one process's share)."""
    torch.set_num_threads(task.get("threads", 1))
    world = make_world(task["world_seed"], **task.get("world_size", {}))
    layout = layout_of(world)
    sensitivity = live_sensitivity(world, layout)
    head = untrained_head(world, 6, 8, task["world_seed"]) if task["head"] == "untrained" else planted_head(world, layout, planted_gain(), seed=task["world_seed"])
    results = []
    for name in task["arms"]:
        for offset in task["seed_offsets"]:
            configuration = control2_configuration(world, layout, ARM_BY_NAME[name], head, offset, sensitivity)
            configuration.update({"world_seed": task["world_seed"], "head": task["head"], "by_group": control2_aggregate(configuration["proteins"])})
            results.append(configuration)
            print(f"control 2: world {task['world_seed']} head {task['head']} {name} seed {offset:+g}: {configuration['seconds']} s", flush=True)
    return results


def run_control2(world_seeds, heads=("untrained", "planted"), seed_offsets=(0.0, 1.0, -1.0), arms=ARMS, world_size: dict | None = None,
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
    return {"control": 2, "configurations": [configuration for part in parts for configuration in part]}


'''
text = text[:start] + new_run_control2 + text[end:]
replacements = [
    ("""    optimiser = torch.optim.Adam(groups)
""", """    optimiser = torch.optim.Adam(groups)
    # full-batch Adam at a fixed rate went on oscillating in a trial fit (the training loss rose between steps 300 and
    # 1000), so the rate falls along a cosine to a hundredth of its start over the fit's steps
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(optimiser, T_max=max(1, task["steps"]), eta_min=0.01 * task["learning_rate"])
"""),
    ("""        optimiser.zero_grad(set_to_none=True)
        loss.backward()
        optimiser.step()
        largest_unconverged""", """        optimiser.zero_grad(set_to_none=True)
        loss.backward()
        optimiser.step()
        schedule.step()
        largest_unconverged"""),
    ("""    control2_parser.add_argument("--output", type=Path, default=None)""", """    control2_parser.add_argument("--jobs", type=int, default=1, help="processes, one per (world seed, head)")
    control2_parser.add_argument("--output", type=Path, default=None)"""),
    ("""                  **run_control2(arguments.world_seeds, heads=arguments.heads, arms=[ARM_BY_NAME[name] for name in arguments.arms])}""",
     """                  **run_control2(arguments.world_seeds, heads=arguments.heads, arms=[ARM_BY_NAME[name] for name in arguments.arms], jobs=arguments.jobs)}"""),
]
for old, new in replacements:
    assert text.count(old) == 1, old[:80]
    text = text.replace(old, new)
path.write_text(text)
print("edited")
