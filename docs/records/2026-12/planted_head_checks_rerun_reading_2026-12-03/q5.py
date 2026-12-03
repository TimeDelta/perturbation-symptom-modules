import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
print('joint fit iterations:',collections.Counter(tuple(r['joint_fit_iterations']) for r in ST))
for n in (300,1200):
    rs=sorted([r for r in ST if r['num_training']==n],key=lambda r:r['seed'])
    for eps in ('0.1','0.3'):
        u=f'eps {eps}, evidenced negatives used'; x=f'eps {eps}, evidenced negatives as unlabelled'
        for c in ('0','2','5'):
            d=np.array([r['evidenced_negatives'][u][c]-r['evidenced_negatives'][x][c] for r in rs])
            ob=sum(r['evidenced_negatives']['observed'][c] for r in rs)
            print(n,'eps',eps,'chance',c,'used',sum(r['evidenced_negatives'][u][c] for r in rs),'unlabelled',sum(r['evidenced_negatives'][x][c] for r in rs),'observed',ob,'| diff per world',d.tolist(),'worlds +%d/-%d/=%d'%((d>0).sum(),(d<0).sum(),(d==0).sum()))
        for b in ('0-1','2-3','4-more'):
            a=np.array([r['evidenced_negatives_by_sharing'][u][b] for r in rs]); bb=np.array([r['evidenced_negatives_by_sharing'][x][b] for r in rs]); o=np.array([r['evidenced_negatives_by_sharing']['observed'][b] for r in rs])
            d=a[:,0]-bb[:,0]
            print('    sharing',b,'used %d unl %d obs %d of %d'%(a[:,0].sum(),bb[:,0].sum(),o[:,0].sum(),a[:,1].sum()),'diff per world',d.tolist(),'worlds +%d/-%d/=%d'%((d>0).sum(),(d<0).sum(),(d==0).sum()))
        en=[r['evidenced_negatives'][u]['evidenced_negatives'] for r in rs]
        print('   evidenced negatives per world',min(en),max(en),' of entries',n*12)
