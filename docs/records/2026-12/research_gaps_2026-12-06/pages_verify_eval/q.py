import re,unicodedata,sys
G='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/'
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    for a,b in [('’',"'"),('‘',"'"),('“','"'),('”','"'),('–','-'),('—','-'),('−','-')]: s=s.replace(a,b)
    s=re.sub(r'\[\d+(?:[-,–]\s*\d+)*\]','',s)
    return re.sub(r'\s+',' ',s).lower()
Q=[
('pages_evaluation/PMC12621394.txt',["it is uncommon for expression forecasting methods to outperform simple baselines","expression forecasting performance evaluation has enough degrees of freedom to show many methods as the best performer, or at least better than baseline, in ways that are not robust or generalizable","correctly specified structural models can successfully predict responses to unseen perturbations","In network-based simulated data, correct network structures perform best"]),
('pages_evaluation/PMC13271886.txt',["generalizing to unseen perturbations remains a substantial challenge"]),
('pages_evaluation/PMC12202205.txt',["simple but appropriate benchmarks to compare predictive methods"]),
('pages_genetic/PMC12184500.txt',["a simple predictive model that uses bias as the only feature outperforms sophisticated models","Despite these efforts, the impact of degree distribution is largely ignored while evaluating new link prediction algorithms"]),
('pages_genetic/PMC10848215.txt',["performance attributable to factors other than degree is often only a small portion of overall performance"]),
('pages_evaluation/PMC13657403.txt',["rely on balanced testing datasets and sampled negative examples, which do not capture the highly imbalanced and structured set of unknown side effects encountered in practice","Standard benchmarks commonly rely on randomized splits and artificially balanced test sets"]),
('pages_evaluation/PMC4147924.txt',["the impact of missing data on reliable evaluation is surprisingly small"]),
('pages_evaluation/PMC13750547.txt',["Such overlap can inflate performance estimates and make interpolation appear to be extrapolation","The term cold start is used inconsistently across DDI and DTI studies"]),
('pages_evaluation/PMC10082765.txt',["learn the binding patterns from the degree of the nodes"]),
('pages_evaluation/PMC7486409.txt',["about 95% of the associations are unobserved","a zero entry indicates that a specific side effect was not detected for a given drug-which could either mean that the drug does not cause the side effect or that it does, but it could not be detected","any drug for which a small number of side effect frequencies have been identified"]),
('pages_evaluation/PMC4702794.txt',["is available for 39% of drug-ADR pairs, 19% of which can be compared to the frequency under placebo treatment"]),
('pages_evaluation/PMC12256195.txt',["computational extraction methods are prone to errors","there may be known ADEs that are not yet reflected on drug labels"]),
('pages_evaluation/PMC12077397.txt',["external validation is often neglected in practice","should be separated by the public disclosure (e.g., preregistration)"]),
('pages_evaluation/PMC7250718.txt',["Of the 100 studies assessed, 45 reported an in-sample statistical association as the sole support for the claims of prediction"]),
('pages_evaluation/PMC6912996.txt',["Systematic reviews have found that calibration is assessed far less often than discrimination"]),
('pages_evaluation/PMC13617071.txt',["the analysis domain was rated moderate in 6 of 11 (insufficient calibration assessment in all six and limited sample-size justification in three)"]),
('pages_evaluation/PMC13308562.txt',["we currently lack a principled approach to assess whether BiNNs will successfully detect this signal","extreme feature sparsity"]),
('pages_evaluation/PMC3315453.txt',["have typically assumed that high-performance cross-validation in a network is due to a generalizable encoding of function"]),
]
for f,qs in Q:
    t=norm(open(G+f).read())
    for q in qs:
        n=norm(q); i=t.find(n)
        print(('OK  ' if i>=0 else 'MISS'),f.split('/')[-1],'|',q[:70])
        if i>=0 and '-v' in sys.argv: print('     CTX:',t[max(0,i-300):i+len(n)+300])
