"""Exact witness that an unconstrained polynomial factor can force pseudoperfection."""
from math import gcd,prod,isqrt
assert __debug__
primes=[3,5,13,19,23,59,61,71,79]
assert len(set(primes))==len(primes) and all(
    all(p%i for i in range(2,isqrt(p)+1)) for p in primes)
M=prod(primes)
x=1586608038436
assert 0<x<M and gcd(x,M)==1 and (x*x+14)%M==0
D=[1]
for p in primes:D += [p*d for d in D]
omit=[14958412131,383549029,2036857,27255,437,115,23,19,3,1]
assert len(omit)==len(set(omit)) and set(omit)<set(D)-{M}
assert sum(omit)==sum(D)-2*M
assert sum(set(D)-set(omit)-{M})==M
print('M',M,'excess',sum(omit),'residue',x,'representing divisors',len(D)-len(omit)-1)
