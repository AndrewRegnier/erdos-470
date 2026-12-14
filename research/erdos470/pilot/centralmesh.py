"""Exact controls for centralmesh.md. Run with assertions enabled."""
from fractions import Fraction as F
from math import gcd
from itertools import combinations
from collections import Counter
import random
assert __debug__
def loss(x):
    total=0
    for k in range(1,16):
        c=2*(int(k*x)//2)+1
        if gcd(c,k)==1:total+=max(0,F(1,k)-abs(c-k*x))
    return total
centers={F(c,k) for k in range(1,16) for c in range(1,k+1,2) if gcd(c,k)==1}
best=max((loss(x),x) for x in centers|{F(0)})
print('centers',len(centers),'maximum',*best)
assert best[0]==F(67,60)
# Real support width by direct vertex enumeration, independent of median formula
rng=random.Random(470)
counts=Counter()
for _ in range(2000):
    n=rng.randrange(2,9)
    ks=sorted(rng.choices(range(1,9),k=n))
    pairs=[]
    for k in ks:
        c=rng.choice([i for i in range(1,6*k,2) if gcd(i,k)==1 and (k,i) not in pairs] or [101+2*len(pairs)])
        if gcd(c,k)!=1:break
        pairs.append((k,c))
    if len(pairs)!=n:continue
    W=sum(F(1,k) for k in ks)
    val=min(sum(abs(c-k*F(t,j)) for k,c in pairs) for j,t in pairs)
    assert val>=W-F(97,60)
    assert sum(ks)>=ks[0]*ks[1]*W
    if n<=5:
        v=0
        for i,(k,c) in enumerate(pairs):
            for mask in range(1<<n):
                a,b=0,0
                for j,(q,z) in enumerate(pairs):
                    if i!=j:
                        sign=1 if mask>>j&1 else -1
                        a+=q*sign;b+=z*sign
                if abs(a)<=k:v=max(v,b-F(a*c,k))
        assert v==val
        counts['vertices']+=1
    counts['widths']+=1

# Direct bitset of degree-one sums with holes and their first product layer.
def prime(n):return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for s in range(46,101,2):
    ps=[p for p in range(s+1,2*s+1) if prime(p)]
    for _ in range(12):
        cs=sorted(rng.sample(ps,rng.randrange(3,6)))
        if s*sum(F(1,c) for c in cs)<2:continue
        X=set(range(s+1))-set(rng.sample(range(1,s),2))
        z=sum(1<<i for i in X)
        for scale in cs:
            old=z;z=0
            for i in X:z|=old<<(scale*i)
        T=s*(1+sum(cs));b=cs[0]*cs[1]
        lo=(T-b)//2
        missing=b+1-((z>>lo)&((1<<(b+1))-1)).bit_count()
        assert missing<=s*len(cs)*2
        counts['central_intervals']+=1
print(dict(counts))
