from math import comb, factorial
def tail(k,c,p=0.5): return sum(comb(k,i)*p**i*(1-p)**(k-i) for i in range(c,k+1))
def crit(k,a=0.05):
    for c in range(k+1):
        if tail(k,c)<=a: return c
    return None
print("sign test")
for k in [4,5,7,8,9,10,13,15,20,22,25,30,50,100]:
    c=crit(k)
    if c is None: print(k,"none",tail(k,k)); continue
    print(k,c,round(c/k,2),round(tail(k,c),3),[round(tail(k,c,p),2) for p in (.6,.7,.8,.9)])
print("smallest k significant at rate r (observed c>=ceil? r*k) and for 80% power")
import math
for r in [1,.9,.8,.75,.7,.65,.6]:
    ks=None
    for k in range(1,400):
        c=crit(k)
        if c is not None and c/k<=r+1e-12:
            ks=(k,c);break
    kp=None
    for k in range(1,600):
        c=crit(k)
        if c is not None and tail(k,c,r)>=0.8: kp=k;break
    # also: all k>=kp have power>=.8?
    bad=[k for k in range(kp,kp+40) if tail(k,crit(k),r)<0.8] if kp else None
    print(r,ks,kp,"nonmonotone later k below .8:",bad)
print("bonf k=22", tail(22,16),tail(22,17))
# derangements / fixed points
def D(n): 
    return round(factorial(n)*sum((-1)**i/factorial(i) for i in range(n+1)))
def pfix(k,j): return sum(comb(k,i)*D(k-i) for i in range(j,k+1))/factorial(k)
for k in [3,4,5,7,10,13,20,25]:
    need=None
    for j in range(0,k+1):
        if pfix(k,j)<=0.05: need=j;break
    print(k,need, None if need is None else round(pfix(k,need),4), [round(tail(k,need,q),2) for q in (.3,.5,.7)] if need else None)
print("k=7 >=4",pfix(7,4)*5040,pfix(7,3)*5040, pfix(7,3))
print("design effect: 17 items rho .3", 17/(1+16*.3))
for m,n,rho in [(102/9,102,1),(102/9,102,.5),(102/9,102,.3),(13/7,13,.5),(7/4,7,.5)]:
    print(m,n,rho,n/(1+(m-1)*rho))
print(4*2*3*2*3*2*2*2)
print("chance agree", 14/17)
