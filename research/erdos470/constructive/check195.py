"""Small exact controls for the deficiency and parity arguments."""
from itertools import combinations
from math import gcd
assert __debug__
def sums(d):
    x={0}
    for a in d:x|={b+a for b in x}
    return x
def gap(s):
    t=sorted(s)
    return max(b-a for a,b in zip(t,t[1:]))
def evengap(d):
    return max(d[j]+d[0]*(1+int(j%2==1))-sum(d[:j]) for j in range(1,len(d)))
n=0
for k in range(2,9):
    for d in combinations(range(1,23,2),k):
        x=sums(d)
        assert gap([v for v in x if v%2==0])==evengap(d)
        assert gap([v for v in x if v%2==1])<=evengap(d)
        n+=1
print(n,'parity controls')
def divs(m):return [i for i in range(1,m+1) if m%i==0]
def info(m):
    d=divs(m);return 2*m-sum(d),gap(sums(d))
n=0
for c in range(1,70,2):
    d,g=info(c)
    if d<=0:continue
    for p in [3,5,7,11,13,17,19]:
        if not c%p:continue
        for a in (1,2):
            z=p**a
            t,r=info(c*z)
            assert t==d-(2*c-p*d)*((z-1)//(p-1))
            assert t+z*(g-d)<=r<=max(g,t+z*(g-d))
            if t>0 and r>t and g==d:
                assert p*d<2*c<(p+1)*d
            n+=1
print(n,'layer controls')
# Actual prime interval formulas on synthetic parameters including lifted gaps.
n=0
for m in range(7,80,2):
 for d in range(1,6):
    s=2*m-d
    for p in [3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        r=p*d-s
        if r<=0:continue
        u,v=1,d+2
        lo=s*(p+1)-p*v;hi=s*(p+1)-p*u-s
        assert hi-lo==p+r
        for q in [lo//r,lo//r+1,hi//r,hi//r+1]:
            e=s*(p+1)-q*r
            assert (lo<q*r<hi)==(p*u+s<e<p*v)
            n+=1
print(n,'synthetic interval checks')
