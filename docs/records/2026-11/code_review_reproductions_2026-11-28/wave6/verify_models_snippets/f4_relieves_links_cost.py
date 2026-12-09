"""F4 check: the relieves (relation 1) links of NoisyOrPathwayModuleHead are read by no prediction (the trainer calls
head(field, relation_index=0)), so their only gradient is the description-length penalty's. This trains a real head
on a data loss through relation 0 only, plus the trainer's penalty (coefficient 1e-6, link group lr 0.02, AdamW,
weight decay 0 as in optimizer_parameter_groups), and reads how much of description_length_penalty is relation 1."""
import torch
from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import NoisyOrPathwayModuleHead

def relation_one_share(num_modules, num_symptoms, steps, seed=0):
    torch.manual_seed(seed)
    num_nodes, state_dim, batch = 30, 4, 8
    head = NoisyOrPathwayModuleHead(num_nodes, state_dim, num_modules, num_symptoms)
    optimizer = torch.optim.AdamW([{"params": [head.module_symptom_link_logit], "lr": 0.02, "weight_decay": 0.0},
                                   {"params": [p for n, p in head.named_parameters() if n != "module_symptom_link_logit"]}],
                                  lr=1e-3, weight_decay=1e-4)
    field = torch.randn(batch, num_nodes, state_dim)
    labels = (torch.rand(batch, num_symptoms) < 0.2).float()
    for _ in range(steps):
        optimizer.zero_grad()
        output = head(field, relation_index=0)
        data_loss = torch.nn.functional.binary_cross_entropy(output.symptom_probability.clamp(1e-6, 1 - 1e-6), labels)
        loss = data_loss + 1e-6 * head.description_length_penalty(node_cost=float(torch.log(torch.tensor(float(num_nodes)))))
        loss.backward()
        optimizer.step()
    with torch.no_grad():
        relation_one_links = float(torch.sigmoid(head.module_symptom_link_logit[1]).sum())
        relation_zero_links = float(torch.sigmoid(head.module_symptom_link_logit[0]).sum())
        relation_one_logit = float(head.module_symptom_link_logit[1].mean())
        # check that relation 1 does not touch the prediction: perturbing it leaves the output unchanged (eval mode,
        # so the hard-concrete gates are deterministic; in training mode they are sampled and two calls differ anyway)
        head.eval()
        before = head(field, relation_index=0).symptom_probability.clone()
        head.module_symptom_link_logit[1] += 5.0
        after = head(field, relation_index=0).symptom_probability
        head.module_symptom_link_logit[1] -= 5.0
    return relation_one_links, relation_zero_links, relation_one_logit, float((after - before).abs().max())

for num_modules in (8, 16):
    for steps in (100, 500, 2000):
        one, zero, logit, change = relation_one_share(num_modules, 39, steps)
        print(f"K {num_modules:2d} steps {steps:5d}: relieves links in the model cost {one:7.3f} nats (mean logit {logit:6.2f}); "
              f"induces links {zero:7.3f}; prediction change when relieves logits move by 5: {change:.1e}")
