"""Integer tests of the two-factor step in onegap.md; assertions required."""
from math import isqrt
from collections import Counter
from random import Random
assert __debug__
rng=Random(470)
stats=Counter()
def step(s,r,t,d):
    assert r*t-s*(r+t+1)==d and s<r<t
    k=(2*t+r)//(2*r)
    b=t-k*r
    a=abs(b)
    F=(k+1)**2*d+(b-k)*(b+1)
    assert F==(r+t+1)*(k*(k+1)*r+b-k-(k+1)**2*s)
    assert F>0 and F>=r+t+1
    assert r<=2*s+2 and t<=r*s
    assert (r-s)*k<=5*s
    stats['identities']+=1
    if k>isqrt(s) or 16*k*d>=s:
        stats['direct']+=1
        return
    assert 4*a*a>=k*s
    j=(r-s+a-1)//a
    shifts=sorted({0,(j-1)*b%r,j*b%r})
    assert max(y-x for x,y in zip(shifts,shifts[1:]+[r]))<=s+2
    assert j*j*k<=144*s
    stats['shifted']+=1
    if j>1:stats['multi']+=1

# Synthetic deficient prefixes. Only the final arithmetic is modeled.
for s in range(101,3002,2):
    for gap in range(2,s+3,2):
        r=s+gap
        t=s+(s*s+s)//gap+1
        t+=1-t%2
        d=r*t-s*(r+t+1)
        if t>r and 0<d<=s//8:
            step(s,r,t,d)
            if d<=isqrt(s):stats['small']+=1
# Check actual finite digit sets with two independent missing digits.
for s in range(31,152,2):
    for gap in range(2,s,2):
        r=s+gap
        t=s+(s*s+s)//gap+1
        t+=1-t%2
        d=r*t-s*(r+t+1)
        if t<=r or d>s//4 or t>5*r:continue
        X=set(range(s+1))-set(rng.sample(range(1,s),2))
        A=sum(1<<x for x in X)
        for c in (r,t):
            old=A;A=0
            for x in X:A|=old<<(c*x)
        assert s*(1+r+t)==r*t-d
        holes=r*t-d+1-A.bit_count()
        assert holes<=8*(1+r+t)*(2+isqrt(s)+d)
        stats['bitsets']+=1
print(dict(stats))
