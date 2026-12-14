"""Necessary local roots for any dominant prime power in the seven-prime list."""
from math import gcd,prod
from fractions import Fraction as F
from functools import cache
from flint import fmpz
@cache
def ok(q,e,a):
    t=q*q if q!=2 else 16
    for x in range(1,t):
        if x%q==0 or (q==2 and x%8 not in (1,7)):continue
        s=(pow(x,a+1,t*(x-1))-1)//(x-1) if x!=1 else a+1
        if (s-e*x-(2 if q==2 else 0))%t==0:return True
    return False
def rows():
    for p,es in [(11,[2,7,22]),(13,[2]),(17,[2,7,11]),(19,[2,7,11]),(23,[2,22]),(29,[2,22]),(31,[2,22])]:
        for e in es:yield (3,5,p),e
    for p,rs,es in [(11,[19,23],[2,6]),(11,[29,31,37,41,43,47],[2,6,26]),(13,[19,23,29,31],[2,6,18]),(17,[19,23],[2,6,14]),(19,[23],[2,6,14,18])]:
        for r in rs:
            for e in es:yield (3,7,p,r),e
def test(f,e,a):
    if not all(ok(q,e,a) for q in (2,*f)):return False
    # Extra primes of m may be anywhere above this prefix.
    # For the index upper bound ignore all further ranked floors.
    u=prod(F(q,q-1) for q in f)*F(10**9+1,10**9)
    q=f[-1]
    for _ in range(6-len(f)):
        q+=2
        while q<251 and not (fmpz(q).is_prime() and ok(q,e,a)):q+=2
        u*=F(q,q-1)
    return u>2
if __name__=='__main__':
    for e in (2,6,7,11,14,18,22,26):
        print(e,[(a,[f for f,t in rows() if t==e and test(f,e,a)]) for a in range(2,101) if any(t==e and test(f,e,a) for f,t in rows())][:2],flush=True)
