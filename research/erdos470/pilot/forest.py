"""Finite example of the shifted-prime construction. Run with assertions."""
from math import prod,gcd,isqrt
from fringe import certify
from flint import fmpz
assert __debug__
L=[3,11,13,17]
meta=certify(L)
assert (meta['G'],meta['c'])==(5,36)
def prime(n):
    return bool(fmpz(n).is_prime())
def chain(q):
    while prime(q):
        yield q
        q=2*q-1
chains=[]
used=set()
for leaf in range(10001,1000000,2):
    path=list(chain(leaf))[:5]
    if len(path)==5 and not used.intersection(path):
        chains.append(path)
        used.update(path)
        if len(chains)==8:break
assert len(chains)==8
X=max(used)
a=2
while 3**a<1000*X**2:a+=1
F={3:a,11:2,13:2,17:2}
seed=prod(p**j for p,j in F.items())
for p in used:F[p]=1
def values(F):
    return (prod(p**j for p,j in F.items()),prod((p**(j+1)-1)//(p-1) for p,j in F.items()))
b,S=values(F)
assert 17*(2*b-S)<S and S<2*b
while S<=10*X**2*(2*b-S):
    p=S//(2*b-S)+1
    while p in F or not prime(p):p+=1
    assert p*(2*b-S)<2*S
    F[p]=1
    b,S=b*p,S*(p+1)
assert values(F)==(b,S)
g=prod(q for path in chains for q in path[:-1])
assert gcd(b,S)%g==0 and g>36 and b>7000*(g+800)
assert all(prime(p) and (p in L or 40*p<=seed) for p in F)
for path in chains:
    for q,r in zip(path,path[1:]):
        assert r+1==2*q
        e=S//(r+1)*(r*r+r+1)-2*b*r
        assert e>=36 and b*r>=36
print('chains',chains)
print('factorization',sorted(F.items()))
print('base',b)
print('g',g)
print('minimum fresh primes',(g+4)//5)
