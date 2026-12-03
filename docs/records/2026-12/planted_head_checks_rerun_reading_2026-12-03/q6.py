import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
for n in (300,1200):
    rs=sorted([r for r in ST if r['num_training']==n],key=lambda r:r['seed'])
    print('n',n,'planted per world (strong,weak,unplanted):',[(r['planted_strong'],r['planted_weak'],r['unplanted']) for r in rs])
    for key in ('fitted oracle half_exp 0.05','fitted mimic half_exp 0.05','truth oracle half_exp 0.05','truth mimic half_exp 0.05','fitted mimic half_exp 0.25','fitted mimic sqrt 0.05'):
        c=[r['not_determinable_counts'][key] for r in rs]
        print(f"  {key:30s} strong {[x['strong'] for x in c]} sum {sum(x['strong'] for x in c)} | weak {[x['weak'] for x in c]} sum {sum(x['weak'] for x in c)} | unplanted {[x['unplanted'] for x in c]}")
        tot=[x['strong']+x['weak']+x['unplanted'] for x in c]
        print('      all 192 candidates per world:',tot, ' planted not determinable per world:',[x['strong']+x['weak'] for x in c],'of',[r['planted_strong']+r['planted_weak'] for r in rs])
    # three-state for ref arm & original
    for a in ('b: log_candidates, uniform, P_cancels','a: (1/2) ln P'):
        for key in ('fitted mimic half_exp 0.05','fitted oracle half_exp 0.05'):
            t={cl:{s:sum(r['arms'][a]['three_state'][key][cl][s] for r in rs) for s in ('open','closed','not_determinable')} for cl in ('strong','weak','unplanted')}
            print('  3-state',a,key,t)
    # relation of floor and gain: of the planted links kept by ref arm, how many not determinable -> from three_state 'open' counts vs kept
    a='b: log_candidates, uniform, P_cancels'
    kept_s=178-sum(r['arms'][a]['planted_out_strong'] for r in rs); kept_w=155-sum(r['arms'][a]['planted_out_weak'] for r in rs); ci=sum(r['arms'][a]['chance_in'] for r in rs)
    print('  ref arm kept strong/weak/chance',kept_s,kept_w,ci)
# structure of bhattacharyya
r=ST[0]; print(type(r['bhattacharyya_distances']['fitted']), list(r['bhattacharyya_distances']['fitted'].keys()))
