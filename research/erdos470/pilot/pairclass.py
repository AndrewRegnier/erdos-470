"""Compare direct factoring to a progression sieve for six finite cells."""
from math import isqrt
from flint import fmpz
assert __debug__
for X in (10000,100000,1000000):
    sieve=bytearray([1])*(X+2)
    sieve[0:2]=bytes(2)
    for p in range(2,isqrt(X+1)+1):
        if sieve[p]:sieve[p*p::p]=bytes((X+1-p*p)//p+1)
    shifted=set()
    for r in range(isqrt(X)+1,X+2):
        if sieve[r]:
            for s in range(2*r-1,X+1,2*r):
                if sieve[s] and s>X//2:shifted.add(s)
    for a in [1,2]:
        base=[p for p in range(X//2+1,X+1) if sieve[p] and p%3==a]
        direct={s for s in base if any(p*p>X for p,e in fmpz(s+1).factor())}
        assert direct==shifted.intersection(base)
        print(X,a,len(base),len(direct))
