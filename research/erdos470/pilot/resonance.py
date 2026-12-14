"""Finite checks for the scale lemma and window arithmetic, not a proof."""
from itertools import combinations_with_replacement
from math import isqrt, prod
from second import check

assert __debug__
check()
h=4426397269208420140782
assert 10**68*h < 12*4*10**88
assert 64*100*90+40*33*h < 33*45*h
B,W=10000,9990
primes=[n for n in range(4001,9000,2) if all(n%d for d in range(2,isqrt(n)+1))][:64]
tested=0
for j in (1,2,3):
    batch=sorted(prod(f) for f in combinations_with_replacement(primes,j))
    for i,d in enumerate(batch):
        r=next(p for p in primes if d%p==0)
        repl=[d//r*p for p in primes if d%p]
        assert len(set(repl))>=61 and min(repl)*3>d
        assert max(repl)<=W*(d//r)
        if i==0:
            assert min(repl)>d
        else:
            assert W*batch[i-1]>=3*d
        tested+=1
# Exercise a truncated list of actual digits with a model initial interval.
def sums(m):
    b=1
    for d in range(1,min(m,1601)):
        if m%d==0:b|=b<<d
    return b
m=45
b=47*53*59*61*67*71*73*m
A=2*m
digits=sums(b)
T=1500
W=T-2*A
R=sums(m).bit_length()-1
h=m-R
assert digits>>A & ((1<<(W+1))-1)==(1<<(W+1))-1
v=[i for i in range(T+1) if digits>>i&1]
assert max(y-x for x,y in zip(v,v[1:]))<=h
holes=windows=0
for z in range(1,W//3+1):
    # Translate an initial interval by every actual proper b digit.
    last=T-A
    for x in v:
        lo=A+x*z
        if lo>last+1:
            left=last+1
            right=min(lo-1,A*(1+z)-1)
            if right>=left:
                assert any((j*m-h)*z+T-A<left<=right<j*m*z+A for j in (1,2))
                holes+=right-left+1
                windows+=1
        last=max(last,T-A+x*z)
assert holes>0
print('batch products',tested,'toy scales',W//3,'missed intervals',windows,'missed integers',holes)
