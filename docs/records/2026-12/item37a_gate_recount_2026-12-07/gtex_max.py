import gzip, sys
path = sys.argv[1]
wanted = {'ENSG00000146276':'GABRR1','ENSG00000111886':'GABRR2','ENSG00000183185':'GABRR3','ENSG00000095981':'KCNK16','ENSG00000124780':'KCNK17','ENSG00000186795':'KCNK18','ENSG00000104321':'TRPA1'}
with gzip.open(path,'rt') as f:
    f.readline(); f.readline()
    header = f.readline().rstrip('\n').split('\t')
    brain = [i for i,h in enumerate(header) if h.startswith('Brain_')]
    print('brain columns:', len(brain), [header[i] for i in brain])
    seen = {}
    for line in f:
        p = line.rstrip('\n').split('\t')
        base = p[0].split('.')[0]
        if base in wanted or p[1] in wanted.values():
            vals = [(p[i], header[i]) for i in brain]
            m = max(float(v) for v,_ in vals)
            regs = [h for v,h in vals if float(v)==m]
            txt = [v for v,_ in vals if float(v)==m][0]
            n1 = sum(1 for v,_ in vals if float(v)>=1)
            # max excluding spinal cord
            m2 = max(float(v) for v,h in vals if 'Spinal' not in h)
            print(f"{p[1]}\t{p[0]}\tmax {txt} ({'; '.join(regs)})\tno-spinal {m2}\tn>=1 {n1}\tall: " + ', '.join(f"{h.replace('Brain_','')}={v}" for v,h in vals))
