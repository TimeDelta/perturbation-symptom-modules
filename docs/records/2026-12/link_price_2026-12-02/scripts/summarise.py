"""Summary table of outputs/link_prices_seed*_P*.json. Usage: python summarise.py (run in outputs/)."""
import json
rows={}
for P in (300,1200):
    for s in (0,1,2):
        d=json.load(open(f'link_prices_seed{s}_P{P}.json'))
        for n,r in d['prices'].items():
            pp=r['price_on_planted_links_nats']
            rows.setdefault(n,{})[(P,s)]=(pp['median'],pp['min'],pp['max'],r['planted_worth_refit_below_price'],r['unplanted_1d_gain_above_price'],r['binary_planted_worth_refit_below_price'],r['binary_unplanted_gain_at_1_above_price'])
        A=d['free_strength_oracle_0.9'];B=d['binary_oracle_1.0']
        print(P,s,'planted',d['planted'],'reach',round(min(d['share_of_rows_each_module_is_reached']),2),round(max(d['share_of_rows_each_module_is_reached']),2),
          'worth q',[round(x,1) for x in A['planted_worth_refit_nats']['quartiles']],'bin worth q',[round(x,1) for x in B['planted_worth_refit_nats']['quartiles']],
          'unpl gain 50/90/99/max',[round(x,2) for x in A['unplanted_1d_gain_hat_nats']['quantiles_50_90_99']],round(A['unplanted_1d_gain_hat_nats']['max'],2),
          'lhat@1',A['planted_lhat_at_boundary_1'],'@0',A['planted_lhat_at_boundary_0'],'unpl lhat@0',A['unplanted_lhat_at_0'],'of',A['unplanted_count'],'unpl bin gain max',round(B['unplanted_gain_at_1_nats']['max'],2), {k:round(v,2) for k,v in d['set_code'].items()})
print('price median [min,max] on planted links : planted priced out (refit worth) / unplanted admitted (1-D best strength) / binary planted out / binary unplanted admitted')
for n,r in rows.items():
    for P in (300,1200):
        print(f"{n:44s} P={P:4d} ", ' | '.join(f"{r[(P,s)][0]:.2f} [{r[(P,s)][1]:.2f},{r[(P,s)][2]:.2f}] {r[(P,s)][3]}/{r[(P,s)][4]}/{r[(P,s)][5]}/{r[(P,s)][6]}" for s in (0,1,2)))
