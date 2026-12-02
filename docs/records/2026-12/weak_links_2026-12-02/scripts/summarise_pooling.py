"""Summarise outputs/pool_{A,B,C}_seed*_P*.json. Usage: python summarise_pooling.py <outputs dir> > summary"""
import sys, json, glob, math
import numpy as np
d = sys.argv[1]
def load(kind, P): return [json.load(open(f)) for f in sorted(glob.glob(f"{d}/pool_{kind}_seed*_P{P}.json"))]
def kept_at_chance(score, pl, c):
    """planted links ranked above the (c+1)-th best chance link: how many planted are kept when at most c chance links are admitted"""
    ch = np.sort(score[~pl])[::-1]; thr = ch[c] if c < len(ch) else -np.inf
    return int((score[pl] > thr).sum())
ARMS = ["eb", "rowcol", "group", "learned"]
for kind in "ABC":
    for P in (300, 1200):
        runs = load(kind, P)
        if not runs: continue
        n = len(runs); tot = dict()
        def add(k, v): tot.setdefault(k, []).append(v)
        for r in runs:
            pl = np.array(r["planted"], bool); st = np.array(r["strength"]); G = np.array(r["G"]); G1 = np.array(r["G1"]); BD = np.array(r["BD"]); KL = np.array(r["KL"])
            weak = st == 0.3; strong = st == 0.9
            add("planted", pl.sum()); add("weak", weak.sum()); add("strong", strong.sum()); add("cand", pl.size)
            add("G<0.1", (G[pl] < 0.1).sum()); add("G<1", (G[pl] < 1).sum()); add("G<0.1 weak", (G[weak] < 0.1).sum()); add("G<1 weak", (G[weak] < 1).sum())
            add("G<0.1 strong", (G[strong] < 0.1).sum()); add("G<1 strong", (G[strong] < 1).sum())
            add("chance max", G[~pl].max()); add("chance>0.1", (G[~pl] > 0.1).sum()); add("chance>1", (G[~pl] > 1).sum())
            for name, price in (("0.1", 0.1), ("1", 1.0), ("halflnP", 0.5 * math.log(P))):
                add(f"price {name} out", (G[pl] < price).sum()); add(f"price {name} out weak", (G[weak] < price).sum()); add(f"price {name} in", (G[~pl] > price).sum())
                add(f"binary price {name} out", (G1[pl] < price).sum()); add(f"binary price {name} in", (G1[~pl] > price).sum())
            for c in (0, 2, 5): add(f"labels kept@{c}", kept_at_chance(G, pl, c)); add(f"labels kept weak@{c}", kept_at_chance(G, pl, c) - kept_at_chance(np.where(weak, -1, G), pl, c) if weak.any() else 0)
            # oracle limit: error sum >= 0.5 exp(-2 BD)
            bound = 0.5 * np.exp(-2 * BD[pl]); add("oracle bound>0.05", (bound > 0.05).sum()); add("oracle bound>0.05 weak", (0.5 * np.exp(-2 * BD[weak]) > 0.05).sum())
            add("BD weak median", np.median(BD[weak]) if weak.any() else np.nan); add("BD strong median", np.median(BD[strong])); add("KL weak median", np.median(KL[weak]) if weak.any() else np.nan); add("KL strong median", np.median(KL[strong]))
            add("G weak median", np.median(G[weak]) if weak.any() else np.nan); add("G strong median", np.median(G[strong]))
            add("ll truth", r["ll_truth"]); add("ll free", r["ll_free_fit"]); add("learned in group", r["learned_neighbours_in_planted_group"])
            low = pl & (G < 1)
            for a in ARMS:
                q = np.array(r["arms"][a]["q"]); keep = q > 0.5; c = int(keep[~pl].sum())
                add(f"{a} kept", keep[pl].sum()); add(f"{a} kept weak", keep[weak].sum()); add(f"{a} chance", c); add(f"{a} kept lowG", keep[low].sum())
                add(f"{a} labels kept at same chance", kept_at_chance(G, pl, c))
                for cc in (0, 2, 5): add(f"{a} kept@{cc}", kept_at_chance(q, pl, cc))
                if a in ("group", "learned"): add(f"{a} beta", r["arms"][a]["params"]["beta"])
        S = lambda k: int(np.sum(tot[k])); M = lambda k: float(np.nanmean(tot[k]))
        print(f"\n=== world {kind}, P = {P}, {n} seeds; totals over seeds unless said ===")
        print(f"candidates {S('cand')}, planted {S('planted')} (0.9: {S('strong')}, 0.3: {S('weak')}), chance {S('cand') - S('planted')}")
        print(f"free fit against the truth: mean log-likelihood truth {M('ll truth'):.1f}, free fit {M('ll free'):.1f}")
        print(f"oracle limit (all else known): median KL nats 0.9-links {M('KL strong median'):.1f}, 0.3-links {M('KL weak median'):.1f}; median Bhattacharyya 0.9: {M('BD strong median'):.2f}, 0.3: {M('BD weak median'):.2f}; planted links whose oracle error bound exceeds 0.05: {S('oracle bound>0.05')} (0.3-links: {S('oracle bound>0.05 weak')})")
        print(f"labels alone, profile gain G: median 0.9-links {M('G strong median'):.2f}, 0.3-links {M('G weak median'):.2f}; planted with G < 0.1: {S('G<0.1')} (0.9: {S('G<0.1 strong')}, 0.3: {S('G<0.1 weak')}); G < 1: {S('G<1')} (0.9: {S('G<1 strong')}, 0.3: {S('G<1 weak')})")
        print(f"chance links: largest G per world mean {M('chance max'):.2f} [min {np.min(tot['chance max']):.2f}, max {np.max(tot['chance max']):.2f}]; with G > 0.1: {S('chance>0.1')}; G > 1: {S('chance>1')}")
        for name in ("0.1", "1", "halflnP"):
            print(f"  price {name:8s}: planted out {S(f'price {name} out')} (0.3-links {S(f'price {name} out weak')}), chance in {S(f'price {name} in')} | link held at 0 or 1: planted out {S(f'binary price {name} out')}, chance in {S(f'binary price {name} in')}")
        print("  kept planted when at most c chance links per world are admitted (c = 0, 2, 5), by ranking:")
        print(f"    labels alone (G): {S('labels kept@0')} / {S('labels kept@2')} / {S('labels kept@5')}")
        for a in ARMS: print(f"    {a:8s}        : {S(f'{a} kept@0')} / {S(f'{a} kept@2')} / {S(f'{a} kept@5')}")
        print("  each arm at its own decision (posterior > 0.5): planted kept (0.3-links kept; of the planted with G < 1) | chance admitted | planted that labels alone keep when admitting the same number of chance links")
        for a in ARMS:
            extra = f" | beta mean {M(f'{a} beta'):.2f} [{np.min(tot[f'{a} beta']):.2f}, {np.max(tot[f'{a} beta']):.2f}]" if a in ("group", "learned") else ""
            print(f"    {a:8s}: {S(f'{a} kept')} ({S(f'{a} kept weak')}; {S(f'{a} kept lowG')} of {S('G<1')}) | {S(f'{a} chance')} | {S(f'{a} labels kept at same chance')}{extra}")
        print(f"    per-seed chance admitted: " + "; ".join(f"{a} {[int(x) for x in tot[f'{a} chance']]}" for a in ARMS))
        if kind == "C": print(f"  learned arm: share of a symptom's two label-correlated neighbours that are in its planted group: {M('learned in group'):.2f}")
