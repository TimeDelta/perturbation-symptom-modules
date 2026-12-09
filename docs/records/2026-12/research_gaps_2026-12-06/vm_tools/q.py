import re,sys,unicodedata
G='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_mechanistic/ft/'
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('‘',"'").replace('’',"'").replace('“','"').replace('”','"').replace('‐','-').replace('‑','-').replace('–','-').replace('—','-')
    return re.sub(r'\s+',' ',s).lower()
Q=[
('PMC10848215',32,'performance attributable to factors other than degree is often only a small portion of overall performance'),
('PMC13817455',20,'it remains unclear whether improvements from graph-based models reflect biologically meaningful interaction structure or generic properties of graph topology'),
('PMC12184500',23,'this bias persists even when different network snapshots are used for evaluation'),
('PMC9316933',464,'It is still unclear whether this is an inherent property of biological networks, or whether it is a product of annotation preferences introduced by humans'),
('PMC10111792',385,'target recovery heavily depends on target connectivity'),
('PMC13520922',13,'find no evidence that predictions are driven by degree alone'),
('PMC9316933',496,'we believe that the field lacks benchmark studies to determine the validity of the many assumptions made by each method'),
('PMC9316933',457,'We could not find an independent study that benchmarked the methods described in this Review'),
('PMC12703490',345,'the absence of comprehensive ground truth datasets, makes standardized benchmarking potentially misleading'),
('PMC10111792',52,'more benchmarking studies are required'),
('PMC12621394',341,'most evaluations are negative, with very simple baselines often performing at least as well as the benchmarked methods'),
('PMC12328236',111,'prediction of perturbation effects still remains an open challenge'),
('PMC12885384',31,'limited to relatively small studies due to simplistic parametric assumptions'),
('PMC13271886',14,'substantially harder than standard metrics suggest'),
('PMC13557097',9,'no method consistently generalized across cell types'),
('PMC13520922',8,'current evaluations often overlook the issue of data leakage'),
('PMC13520922',15,'current benchmarking practices may overestimate how well KGE models generalize to practical applications'),
('PMC6743778',9,'Standard cross-validation led to over-optimistic performance estimates due to the presence of protein complexes'),
('PMC12621394',358,'has enough degrees of freedom to show many methods as the best performer'),
('PMC12621394',358,'in ways that are not robust or generalizable'),
('PMC7379147',24,'it remains unclear which of these targets cause adverse effects in the human body'),
('PMC11247120',60,'Network models tend to overpredict drug phenotypes and there is insufficient evidence to validate these predictions'),
('PMC13040068',262,'differentiate between drug SEs and indications'),
('PMC11645266',44,'drops drastically'),
('PMC9316933',461,'we only know the function (e.g., activatory or inhibitory) of less than 5% of the known phosphorylations that occur in human cells'),
('PMC7983032',140,'Cross-checking the interaction directions and effect signs between resources reveal contradictory information'),
('PMC12781092',7,'reveals only the existence of an interaction without any information on its functional roles'),
('PMC12703490',356,'avoiding overextension of signal propagation to distant, unobserved nodes'),
('PMC7979814',29,'biased random walks'),
('PMC13446513',32,'a fundamental and largely unexplored question: do BINNs exploit biological knowledge beyond the sparsity they impose'),
('PMC13446513',125,'randomized models achieved performance statistically indistinguishable from biologically informed counterparts'),
('PMC13446513',737,'our results highlight the need for rigorous, structure-matched null models'),
('PMC10564878',17,'only the BIOS model was trained in replicates, and only the DTox model compared interpretations to networks trained on shuffled labels'),
('PMC12310660',49,'do not yet exist'),
('PMC9163072',213,'presumably due to lack of identifiability'),
('PMC13457084',16,'provided the model is regularized with a sufficiently large L2 norm'),
('PMC8129713',30,'Integration of models representing different neurobiological scales from the cellular and molecular level to neural circuitry, brain, and ultimately functional and behavioral clinical end points remains a major challenge'),
('PMC6966183',155,'it remains challenging to link multiscale data types'),
('PMC12147853',57,'a vertically integrated theory of brain function that links molecular structures with neural functions'),
('PMC7838823',369,"we converted the reaction network of Recon3D into a causal network where metabolite reactants 'activate' metabolic enzymes"),
('PMC7838823',370,'This first approximation assumes that metabolite abundances are only driven by their production rates'),
('PMC12703490',355,'Next-generation methods should jointly analyze multiple molecular layers'),
('PMC6966183',325,'A major challenge is to couple models of processes of metabolism'),
('PMC9316933',468,'Another major limitation of prior knowledge is that it is not directly transferable between different biological contexts, despite it being common practice'),
('PMC9316933',471,'we do not yet have an accurate estimate of how much information we are missing in our current prior knowledge'),
('PMC12703490',349,'PKDBs often exhibit systematic curation/literature biases (e.g. overrepresentation of cancer/immunology)'),
]
for pmc,n,q in Q:
    lines=open(G+pmc+'.sent.txt',encoding='utf8').read().split('\n')
    full=norm(' '.join(re.sub(r'^\[\d+\] ','',l) for l in lines))
    ok=norm(q) in full
    hit=[l for l in lines if l.startswith('[%d] '%n)]
    inl= bool(hit) and norm(q) in norm(hit[0])
    print('OK ' if ok else 'MISS', 'line' if inl else 'NOLINE', pmc,n,q[:60])
    if '-v' in sys.argv or not inl:
        for d in (n-1,n,n+1):
            h=[l for l in lines if l.startswith('[%d] '%d)]
            if h: print('    ',h[0][:700])
