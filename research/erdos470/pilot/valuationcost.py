"""Finite residue cost tables and checks on odd integers."""
from collections import Counter
from itertools import product
from math import prod, log, exp
assert __debug__
def cost(S,a):
    for j in range(1,max(S)+1):
        if all(sum(x**i for i in range(j+1))%r for r,x in zip(S,a)):
            return j
    raise AssertionError
for S,lo in [((3,),14142),((3,5),16817),((3,7),17817),((3,5,7),21114),
             ((3,5,7,11),23338),((3,5,7,11,13),25661)]:
    c=Counter(cost(S,a) for a in product(*(range(1,r) for r in S)))
    # Independently compute the geometric sum by its recurrence.
    M=prod(S)
    tally=Counter()
    for j in range(1,M):
        if any(j%r==0 for r in S):continue
        z=1
        for e in range(1,max(S)+1):
            z=(z*j+1)%M
            if all(z%r for r in S):
                tally[e]+=1
                break
    assert tally==c
    n=sum(c.values())
    assert n==prod(r-1 for r in S)
    assert prod(i**j for i,j in c.items())*10000**n>lo**n
    print(S,sorted(c.items()),exp(sum(log(i)*j for i,j in c.items())/n))
def val(n,r):
    a=0
    while n%r==0:n//=r;a+=1
    return a
def factor(n):
    p=3
    while p*p<=n:
        if n%p==0:
            a=val(n,p)
            yield p,a
            n//=p**a
        p+=2
    if n>1:yield n,1
cases=hits=0
for n in range(3,300000,2):
    f=list(factor(n))
    s=prod((p**(a+1)-1)//(p-1) for p,a in f)
    E=s-2*n
    if E<=0:continue
    S=[r for r in (3,5,7) if val(E,r)!=val(2*n,r)]
    if not S:continue
    hits+=sum(a<cost(S,[p%r for r in S]) for p,a in f if p>7)
    assert sum(a<cost(S,[p%r for r in S]) for p,a in f if p>7)<=sum(min(val(E,r),val(2*n,r)) for r in S)
    cases+=1
print('abundant tests',cases,'exceptional local exponents',hits)
