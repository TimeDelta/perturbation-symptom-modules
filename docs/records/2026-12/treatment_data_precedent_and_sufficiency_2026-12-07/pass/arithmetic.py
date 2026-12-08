import math, itertools, random
from math import comb
def tail(k, c, p): return sum(comb(k, i) * p**i * (1-p)**(k-i) for i in range(c, k+1))
def crit(k, alpha=0.05, p0=0.5):
    for c in range(0, k+1):
        if tail(k, c, p0) <= alpha: return c
    return None
print("A. One-sided exact sign test, null agreement 0.5, alpha 0.05")
print("k | critical count c | c/k | attained alpha | power at true agreement 0.6 0.7 0.8 0.9")
for k in [2,4,5,6,7,8,9,10,12,13,15,18,20,22,25,30,40,50,100]:
    c = crit(k)
    if c is None: print(f"{k} | none (even k of k has p = {0.5**k:.3f}) |"); continue
    print(f"{k} | {c} | {c/k:.2f} | {tail(k,c,0.5):.4f} | " + " ".join(f"{tail(k,c,p):.2f}" for p in (0.6,0.7,0.8,0.9)))
print("\nB. Smallest k at which an observed agreement rate r is significant (exists c>=ceil(r k) ... i.e. crit(k)/k <= r), and smallest k with power >= 0.8")
for r in (1.0, 0.9, 0.8, 0.75, 0.7, 0.65, 0.6):
    ks = next(k for k in range(1, 2000) if crit(k) is not None and crit(k) <= math.floor(r*k + 1e-9))
    kp = next((k for k in range(1, 3000) if crit(k) is not None and tail(k, crit(k), r) >= 0.8), None) if r < 1 else 5
    print(f"rate {r}: smallest k with r*k agreeing significant = {ks} (needs {crit(ks)} of {ks}); smallest k with power 0.8 at true rate {r} = {kp}")
print("\nC. Design effect: k_eff = k / (1 + (m-1) rho), clusters of size m")
for k, m in ((22, 2.4), (10, 2), (102, 11.3), (41, 3.7), (17, 17), (30, 30), (10, 10)):
    print(f"k={k}, mean cluster size m={m}: " + ", ".join(f"rho={rho}: {k/(1+(m-1)*rho):.1f}" for rho in (0.1, 0.3, 0.5, 0.8, 1.0)))
print("\nD. Label-permutation test with k compounds, statistic = number of analyses whose own compound is the best match (fixed points)")
def derange(n):
    d = [1, 0]
    for i in range(2, n+1): d.append((i-1)*(d[i-1]+d[i-2]))
    return d[n]
def p_fixed_ge(k, j): return sum(comb(k, i) * derange(k-i) for i in range(j, k+1)) / math.factorial(k)
print("k | k! | smallest p (all k right) | hits needed for p<=0.05 | its p | power if each analysis independently finds its own compound w.p. q=0.3 0.5 0.7")
for k in [3,4,5,6,7,8,10,13,15,20,25]:
    need = next((j for j in range(0, k+1) if p_fixed_ge(k, j) <= 0.05), None)
    line = f"{k} | {math.factorial(k):.3g} | {1/math.factorial(k):.2g} | {need} | " + (f"{p_fixed_ge(k, need):.4f}" if need is not None else "-")
    if need is not None: line += " | " + " ".join(f"{tail(k, need, q):.2f}" for q in (0.3, 0.5, 0.7))
    print(line)
print("\nE. Spearman correlation over n distinct values: one-sided 5% critical value (Monte Carlo, 200k permutations; exact for n<=8)")
random.seed(1)
def spearman_crit(n):
    base = list(range(n)); den = n*(n*n-1)
    if n <= 8:
        vals = sorted((1 - 6*sum((a-b)**2 for a, b in zip(base, perm))/den for perm in itertools.permutations(base)), reverse=True)
    else:
        vals = []
        for _ in range(200000):
            perm = base[:]; random.shuffle(perm)
            vals.append(1 - 6*sum((a-b)**2 for a, b in zip(base, perm))/den)
        vals.sort(reverse=True)
    idx = int(0.05*len(vals))
    # smallest value v such that P(rho >= v) <= 0.05
    v = vals[idx-1]
    while sum(1 for x in vals[:idx+2000] if x >= v) > 0.05*len(vals): 
        idx -= 1; v = vals[idx-1]
    return v
for n in (5, 6, 7, 9, 10, 11, 17, 30):
    print(f"n={n}: rho >= {spearman_crit(n):.3f}")
print("\nF. Spearman between the two tabulated HDRS-17 profiles of the 5 Dec record (SSRIs pooled, duloxetine week 6)")
ssri = [0.40,0.26,0.22,0.08,0.07,0.13,0.23,0.21,0.08,0.30,0.06,-0.02,0.16,-0.01,0.12,-0.06,0.07]
dul  = [0.46,0.27,0.22,0.06,0.03,0.18,0.30,0.29,0.11,0.42,0.09,0.08,0.25,0.05,0.22,-0.03,0.04]
def rank(x):
    s = sorted(range(len(x)), key=lambda i: x[i]); r = [0]*len(x); i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and x[s[j+1]] == x[s[i]]: j += 1
        for t in range(i, j+1): r[s[t]] = (i+j)/2 + 1
        i = j+1
    return r
def pearson(a, b):
    ma, mb = sum(a)/len(a), sum(b)/len(b)
    return sum((x-ma)*(y-mb) for x, y in zip(a, b)) / math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print(f"Spearman = {pearson(rank(ssri), rank(dul)):.3f}; Pearson = {pearson(ssri, dul):.3f}; items positive: SSRIs {sum(v>0 for v in ssri)}/17, duloxetine {sum(v>0 for v in dul)}/17")
print("\nG. Chance sign agreement when the marginals are skewed: a = share of items the trial improves, b = share the model predicts relieved")
for a, b in ((0.5, 0.5), (14/17, 0.5), (14/17, 14/17), (14/17, 1.0), (16/17, 1.0), (1.0, 1.0)):
    print(f"a={a:.2f}, b={b:.2f}: chance agreement = {a*b + (1-a)*(1-b):.2f}")
