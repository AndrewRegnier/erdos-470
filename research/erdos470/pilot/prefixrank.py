"""Exact controls for prefixrank.md. No search for weird numbers."""
from itertools import product
from math import gcd, prod, comb
from exchange import layers

assert __debug__
ps=(7,13,83)
ss=[1+p+p*p for p in ps]
assert ss==[3*19,3*61,19*367]
assert prod(ss[1:])%ss[0]==0
assert gcd(prod(ps),prod(ss))==1
T=prod(ps)**2*prod(ss)
B=5*11*17
assert gcd(B,T)==1
weights=set()
groups={}
for scale in range(1,B+1):
    if B%scale: continue
    for choices in product(range(4),repeat=3):
        I=tuple(i for i,v in enumerate(choices) if v)
        if not I: continue
        val=scale*prod((1,s,p,p*p)[v] for p,s,v in zip(ps,ss,choices))
        assert B*T%val==0 and val not in weights
        weights.add(val)
        groups.setdefault((scale,I),[0,0])[sum(v>=2 for v in choices)%2]+=val
reach={0}
for (scale,I),(pos,neg) in groups.items():
    assert pos-neg==scale
    reach |= {a+pos-neg for a in reach}
assert reach==set(range(1+7*6*12*18))
print('scaled weights',len(weights),'groups',len(groups),'interval width',max(reach))
assert 128*128**128 < 127**128*2**10
count=0
for d in (8192,8193,32768,32769,*(2**j+b for j in range(14,81) for b in (-1,0,1))):
    L=d//4096
    f=d//3
    s=(2*d).bit_length()
    assert f-6*s>=d/4 and comb(f-6*s,2)>=6*d
    assert f-s>=2*max(L,s+2)
    assert 2*d.bit_length()+8*L+4<f-d//8
    for r in range(s):
        if d<=32768:
            assert r//128==0
        else:
            assert (32*comb(r+r//128,r//128))**2<d
        count+=1
print('rank parameter checks',count)
rows=[layers((3,5,7,11,13),es) for es in product(range(2,5),repeat=5)]
print('translation paths',len(rows),'maximum multiplicity',max(m for _,m in rows))
