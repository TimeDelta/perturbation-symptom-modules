# Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.
# Exact null tail of fixed points of a random permutation, and the binomial approximation of power used in G3 3.3.
from math import comb, factorial
def D(n):
    return round(factorial(n)*sum((-1)**i/factorial(i) for i in range(n+1)))
def tail(k,j):
    return sum(comb(k,i)*D(k-i) for i in range(j,k+1))/factorial(k)
def power(k,j,p):
    return sum(comb(k,i)*p**i*(1-p)**(k-i) for i in range(j,k+1))
for k in (5,6,7,8,10):
    j=next(j for j in range(1,k+1) if tail(k,j)<=0.05)
    print(k,'need',j,'p=%.4f'%tail(k,j),'power .3/.5/.7 = %.2f %.2f %.2f'%tuple(power(k,j,p) for p in (.3,.5,.7)))
