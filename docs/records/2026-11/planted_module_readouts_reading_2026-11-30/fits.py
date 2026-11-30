"""Scratch fits for the Fable reading of the planted readout test, 30 Nov 2026. Imports the tracked script, edits nothing.
Same training loop and seeds as fit_and_score, but keeps the model so it can be read on true and on churned members."""
import json, math, sys, multiprocessing, numpy as np, torch
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
from torch import nn
import experiments.run_planted_module_readout_test as T
from mechanistic_pathway_learning.models.linear_response_encoder import CrossRelationAggregator, entmax_exponent_for_epoch

UNSIGNED = ("mean_absolute", "maximum_absolute")
class MenuWithUnsigned(T.ModuleReadout):
    """The `menu` readout (with reached offset) plus two even statistics over the reached members: mean |x| and max |x|. No member weights."""
    def __init__(self, num_modules, num_node_types, settings):
        super().__init__("menu", num_modules, num_node_types, settings)
        self.statistics = T.MIXTURE_STATISTICS + UNSIGNED
        gap = CrossRelationAggregator.warm_start_gap(settings.initial_mean_weight, len(self.statistics), "entmax", entmax_exponent=settings.entmax_starting_exponent)
        logit = torch.zeros(num_modules, len(self.statistics)); logit[:, 0] = gap
        assert self.statistics[0] == "mean"
        self.mixture_logit = nn.Parameter(logit)
    def pooled(self, values, reached, member_type, member_adjacency):
        p = torch.exp(self.log_power_mean_exponent)[None, :, None]
        computed = [T.masked_statistic(values, reached, s, p) for s in T.MIXTURE_STATISTICS]
        computed.append(T.masked_statistic(values.abs(), reached, "mean"))
        computed.append(T.masked_statistic(values.abs(), reached, "signed_maximum_magnitude"))
        return (torch.stack(computed, -1) * self.mixture_weight()[None]).sum(-1)

def score(model, world, n, members, tag):
    rows = slice(n, None)
    with torch.no_grad():
        v, r, mt, adj = T.gathered_inputs(world, rows, members)
        logit = model.activation_logit(v, r, mt, adj); prob = model.symptom_probability(logit)
    tm = torch.from_numpy(world.module_members); tx = world.scaled_response[rows][:, tm]; tr = world.reached[rows][:, tm]; ttype = torch.from_numpy(world.node_type)[tm]
    recs = []
    for k, kind in enumerate(world.module_kind):
        rk = world.planted_module_reached[rows, k].numpy(); y = world.labels[rows, k].numpy(); z = world.planted_value[rows, k].numpy()
        rec = dict(k=k, kind=kind, tag=tag, sp=float(np.nan_to_num(spearmanr(logit[rk, k].numpy(), z[rk]).statistic)),
                   auc=float(roc_auc_score(y, prob[:, k].numpy())), auc_reached=float(roc_auc_score(y[rk], prob[rk, k].numpy())),
                   planted_auc=float(roc_auc_score(y, world.planted_probability[rows, k].numpy())),
                   planted_auc_reached=float(roc_auc_score(y[rk], world.planted_probability[rows][rk, k].numpy())))
        if kind == "type_conjunction":
            xa = tx[:, k].abs() * tr[:, k]; cnt = tr[:, k].sum(-1).clamp_min(1); meanabs = (xa.sum(-1) / cnt).numpy()
            both = ((tr[:, k] & (ttype[k] == 0)).any(-1) & (tr[:, k] & (ttype[k] == 1)).any(-1)).numpy()
            lg = logit[:, k].numpy()
            rec["sp_logit_meanabs"] = float(np.nan_to_num(spearmanr(lg[rk], meanabs[rk]).statistic))
            rec["sp_given_both"] = float(np.nan_to_num(spearmanr(lg[both], z[both]).statistic))
            # partial Spearman of logit and z given mean|x| (ranks, on reached rows)
            from scipy.stats import rankdata
            a, b, c = rankdata(lg[rk]), rankdata(z[rk]), rankdata(meanabs[rk])
            rab, rac, rbc = np.corrcoef(a, b)[0, 1], np.corrcoef(a, c)[0, 1], np.corrcoef(b, c)[0, 1]
            rec["partial_sp_given_meanabs"] = float(np.nan_to_num((rab - rac * rbc) / math.sqrt(max(1e-12, (1 - rac**2) * (1 - rbc**2)))))
        recs.append(rec)
    return recs

def one(job):
    readout, seed, n, churn = job
    torch.set_num_threads(1)
    ws, ts = T.WorldSettings(), T.TrainingSettings()
    world = T.trimmed_world(T.build_world(ws, 1200 + ws.num_test_perturbations, seed), n, ws.num_test_perturbations)
    torch.manual_seed(seed); gen = np.random.default_rng(seed + 1_000_003)
    K, NT = len(world.module_kind), int(world.node_type.max()) + 1
    model = MenuWithUnsigned(K, NT, ts) if readout == "menu_plus_unsigned" else T.ModuleReadout(readout, K, NT, ts)
    labels = world.labels[:n]
    with torch.no_grad():
        br = labels.mean(0).clamp(1e-3, 1 - 1e-3); model.leak_logit.copy_(torch.log(br) - torch.log1p(-br))
    opt = torch.optim.Adam(model.parameters(), lr=ts.learning_rate)
    for epoch in range(ts.epochs):
        model.entmax_exponent = entmax_exponent_for_epoch(ts.entmax_starting_exponent, ts.entmax_anneal_epochs, epoch)
        v, r, mt, adj = T.gathered_inputs(world, slice(0, n), T.churned_members(world, churn, gen))
        prob = model.symptom_probability(model.activation_logit(v, r, mt, adj))
        loss = nn.functional.binary_cross_entropy(prob.clamp(1e-6, 1 - 1e-6), labels)
        opt.zero_grad(); loss.backward(); opt.step()
    model.entmax_exponent = entmax_exponent_for_epoch(ts.entmax_starting_exponent, ts.entmax_anneal_epochs, ts.epochs)
    out = dict(readout=readout, seed=seed, n=n, train_churn=churn, loss=loss.item(), scores=[])
    out["scores"] += score(model, world, n, T.churned_members(world, churn, gen), "as_run")  # the run's own test draw
    out["scores"] += score(model, world, n, world.module_members, "test_true_members")
    g2 = np.random.default_rng(777 + seed)
    for rho in (0.2, 0.4):
        for d in range(5):
            out["scores"] += score(model, world, n, T.churned_members(world, rho, g2), f"test_churn{rho}")
    mw = model.mixture_weight()
    out["mixture"] = {k: {s: round(float(x), 3) for s, x in zip(model.statistics, mw[k]) if x > 0} for k in range(K)}
    if model.uses_member_weights and readout == "menu_and_member_weights":
        with torch.no_grad():  # member weight as a function of type and x
            grid = {}
            for t in range(NT):
                for xv in (-4.0, -2.0, -0.5, 0.5, 2.0, 4.0):
                    f = torch.zeros(NT + 2); f[t] = 1; f[NT] = xv; f[NT + 1] = abs(xv)
                    grid[f"type{t}_x{xv:+.1f}"] = round(float(nn.functional.softplus(model.member_weight_network(f))), 3)
            out["member_weight_grid"] = grid
            out["signed_type_weight"] = [round(float(x), 3) for x in torch.tanh(model.signed_type_weight_logit)]
    return out

if __name__ == "__main__":
    jobs = [(ro, s, 300, c) for ro in ("menu_and_member_weights", "menu_plus_unsigned", "menu") for s in (0, 1, 2) for c in (0.0, 0.2, 0.4)]
    jobs += [("menu_without_reached_offset", s, 300, 0.0) for s in (0, 1, 2)]
    jobs += [(ro, s, 1200, 0.0) for ro in ("menu_plus_unsigned", "menu_and_member_weights") for s in (0, 1, 2)]
    res = []
    with multiprocessing.get_context("spawn").Pool(4) as pool:
        for r in pool.imap(one, jobs):
            res.append(r); print(r["readout"], r["seed"], r["n"], r["train_churn"], round(r["loss"], 4), flush=True)
            json.dump(res, open(sys.argv[1], "w"), indent=1)
