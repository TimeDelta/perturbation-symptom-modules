"""Review check: how many perturbations move each pH-weighted protein's own field (which sets the edge arm's count of
perturbations that can train its pair), and how many proteins receive any protein-protein (signalling) edge."""
import sys, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
for seed in (0, 1, 2):
    world = m.make_world(seed); layout = m.layout_of(world)
    params = {"centre": torch.as_tensor(world.reference_rest, dtype=m.DTYPE), "width": torch.full((len(world.enzyme_node),), 1.5, dtype=m.DTYPE),
              "gain": m.planted_gain(), "sensitivity": torch.zeros(5, dtype=m.DTYPE)}
    field = m.settle(world, layout, m.ARMS[0], params, np.arange(240))["settled"].numpy()
    reach = (np.abs(field[world.enzyme_node]) > 1e-9).sum(axis=1)
    rel = world.stated["relation"]; tgt = world.stated["target"]
    signalling = np.isin(rel, [m.RELATIONS.index("activates"), m.RELATIONS.index("inhibits")])
    with_signal = np.isin(world.enzyme_node, tgt[signalling]).sum()
    regulated = np.isin(world.enzyme_gene, tgt[rel == m.RELATIONS.index("regulates_transcription_of")]).sum()
    print(f"world {seed}: perturbations moving a weighted protein's field: median {np.median(reach):.0f}, range {reach.min()}-{reach.max()}; "
          f"proteins receiving a signalling edge {with_signal} of {len(reach)}; genes under a transcription factor {regulated} of {len(reach)}")
