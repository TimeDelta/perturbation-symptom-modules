"""Learning from simulated treatment responses, planted example only. Run with PYTHONPATH=. python experiments/run_simulated_nosology.py.

Two synthetic treatments each inhibit one of two pathways. The pathways can jointly vary across presentations.
Use the repository's encoder and noisy-OR head with planted weights so this exercise needs no fitted checkpoint,
trial records or external data. It checks the training procedure and makes no claim about a clinical effect.
"""
from __future__ import annotations

import json

import numpy as np
import torch

from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder
from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import NoisyOrPathwayModuleHead
from mechanistic_pathway_learning.models.simulated_nosology import fit_nosology, paired_responses, sample_joint_inputs


@torch.no_grad()
def planted_model() -> tuple[LinearResponseEncoder, NoisyOrPathwayModuleHead]:
    """Nodes 0 and 1 carry sustained inputs. Treatment nodes 2 and 3 inhibit them respectively."""
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(0)
        encoder = LinearResponseEncoder(
            4, ["inhibits"], edge_source=torch.tensor([2, 3]), edge_target=torch.tensor([0, 1]),
            edge_relation=torch.tensor([0, 0]), edge_sign=torch.tensor([-1., -1.]), node_features=torch.ones(4, 1),
            node_state_dim=1, propagation_channels=1,
        )
        head = NoisyOrPathwayModuleHead(4, 1, 2, 2, initial_readout_bias=-4.0, initial_link_logit=-8.0)
    encoder.channel_expansion.fill_(1)
    encoder.gain_logit.fill_(4)
    encoder.output_gate.weight.zero_()
    encoder.output_gate.bias.zero_()
    head.support_gate.log_alpha.fill_(-20)
    head.support_gate.log_alpha.diagonal().fill_(20)
    head.module_readout_weight.fill_(16)
    head.module_symptom_link_logit[0].diagonal().fill_(5)
    return encoder.eval(), head.eval()


def example() -> dict:
    encoder, head = planted_model()
    # Paired synthetic observations in encoder units. These numbers are not physiological measurements.
    draws = sample_joint_inputs(np.array([[1.0, 0.05], [0.95, 0.1], [0.05, 1.0], [0.1, 0.95]]),
                               np.array([[0., 1.], [0., 1.]]), count=128, seed=186)
    baseline, relief = paired_responses(encoder, head, [0, 1], draws, [2, 3])
    present = baseline >= 0.5  # illustrative observation rule only
    rule = fit_nosology(present, relief, max_depth=2, steps_per_unit=10)
    pooled = fit_nosology(present, relief, max_depth=0, steps_per_unit=10)
    equal_effects = np.repeat(relief[:, :1], 2, axis=1)
    null_rule = fit_nosology(present, equal_effects, max_depth=2, steps_per_unit=10)
    summaries = []
    for symptoms in np.unique(present, axis=0):
        label, contrast = rule.assign(symptoms)
        summaries.append({"symptoms": symptoms.astype(int).tolist(), "class": label,
                          "relief_B_minus_A_by_symptom": contrast[0].tolist()})
    return {"source": "planted four-node graph only", "training_draws": len(present),
            "bits_saved_against_one_class": pooled.bits - rule.bits, "presentations": summaries,
            "split_under_equal_effects": null_rule.split_symptom is not None}


if __name__ == "__main__":
    print(json.dumps(example(), indent=2))
