"""Rational proof of a two-factor upper majorant for shifted primes."""
from fractions import Fraction as Q
from pathlib import Path
assert __debug__
scale=10**10
a,b,c,*f=map(lambda t:Q(int(t),scale),Path(__file__).with_name('pairknots.txt').read_text().split())
N=4*(len(f)-1)
assert c>0
a=max(a,b*b/(4*c))
def P(z):return a+b*z+c*z*z
x=[Q(i,N) for i in range(N//4,N//2+1)]
# Lift for linear interpolation error and all supporting inequalities.
for i,t in enumerate(x):
    f[i]=max(f[i],0,1-P(1-t)+c/(4*N*N),
             (1-P(Q(1,4)))/3+(b+c/2)*(t-Q(1,4)))
assert P(1)>=1 and min(f)>0
def logbounds(t):
    z=(t-1)/(t+1)
    assert 0<z<Q(1,100)
    low=2*sum(z**j/j for j in [1,3,5])
    return low,low+2*z**7/(7*(1-z*z))
def ceil(z):
    return -(-z.numerator//z.denominator)
L=10**18
single=0
for i,t in enumerate(x[:-1]):
    m=N*(f[i+1]-f[i]);r=f[i]-m*t
    single+=ceil(L*(m/N+r*logbounds(x[i+1]/t)[r>=0]))
pair=0;active=0
cost=[[1-P(1-t-u)-f[i]-f[j]+c/(2*N*N) for j,u in enumerate(x)] for i,t in enumerate(x)]
for i,t in enumerate(x[:-1]):
    for j,u in enumerate(x[:-1]):
        h=sum(max(0,cost[v][w]) for v in (i,i+1) for w in (j,j+1))
        if not h:continue
        active+=1
        den=t*u*(1-x[i+1]-x[j+1])
        assert den>0
        pair+=ceil(L*h/(4*N*N*den))
total=a+b/4+3*c/32+Q(single+pair,L)
print(N,active,'quadratic',float(a+b/4+3*c/32),'single',single,'pair',pair,'scale',L)
print('upper cost',total,float(total),'lower fraction',float(1-total))
assert total<Q(44198,100000)
from math import gcd,prod
from collections import Counter
# Exact bounds on log via z=(x-1)/(x+1) after range reduction.
def logs(x):
    if x>=2 and x!=2:
        a,b=logs(x/2);c,d=logs(Q(2))
        return a+c,b+d
    z=(x-1)/(x+1)
    assert 0<=z<=Q(1,3)
    s=2*sum(z**j/j for j in range(1,24,2))
    return s,s+2*z**25/(25*(1-z*z))
for M,lower in [(1,14722),(3,20820),(5,15894),(15,23122),(21,24594),(105,27693),(1155,30510),(15015,32807)]:
    classes=Counter()
    for j in range(M):
        if gcd(j,M)!=1:continue
        h=1
        u=None
        for i in range(1,33):
            h=(j*h+1)%M
            if gcd(h,M)>1:continue
            if u is None:u=i
            if i%2==0:
                classes[u,i]+=1
                break
        else:raise AssertionError
    alpha=Q(55802,100000)
    value=sum(num*((1-alpha)*logs(Q(u))[0]+alpha*logs(Q(v))[0]) for (u,v),num in classes.items())/sum(classes.values())
    assert value>logs(Q(lower,10000))[1]
    print(M,sum(classes.values()),'cost >',lower,'/10000')
