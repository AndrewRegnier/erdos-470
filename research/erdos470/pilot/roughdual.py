"""Exact finite controls for roughdual.md. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod, factorial, isqrt
from collections import Counter

def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))

def chi(n, p):
    a = pow(n, (p-1)//2, p)
    return -1 if a == p-1 else a

def weights(z):
    primes = [p for p in range(2,z+1) if prime(p)]
    H, mu = {}, {}
    for n in range(1,z+1):
        factors = [p for p in primes if n%p == 0]
        if prod(factors) == n:
            H[n] = F(1,prod(p-1 for p in factors))
            mu[n] = (-1)**len(factors)
    G = sum(H.values())
    w = {d: mu[d]*d*H[d]*sum(H[k] for k in H if k*d<=z and gcd(d,k)==1)/G for d in H}
    assert w[1]==1 and max(map(abs,w.values()))==1
    assert sum(w[d]*w[e]/lcm(d,e) for d in w for e in w)==1/G
    return w, G

def run():
    stats = Counter()
    for r in filter(prime,range(3,150)):
        for q in filter(prime,range(2,14)):
            if (r-1)%q: continue
            roots = [x for x in range(2,r) if pow(x,q,r)==1]
            assert len(roots)==q-1
            for x,length in product(roots, range(q,5*q,q)):
                assert sum(pow(x,i,r) for i in range(length))%r==0
                stats['orders']+=1
            for k,y in product(range(1,12),repeat=2):
                n=k*y*y
                if n%r==0: continue
                E=r*(1+k)-2*n
                assert chi(-2*k*E,r)==1
                stats['splitting']+=1
    chars = (3,5,7,11,13)
    for z in range(2,25):
        w,G = weights(z)
        D=311
        W=[sum(a for d,a in w.items() if n%d==0)**2 for n in range(D,2*D)]
        assert abs(sum(W)-D/G)<=len(w)**2
        for n,v in enumerate(W,D):
            if all(n%p for p in range(2,z+1)): assert v==1
        stats['weights']+=1
        for p,t in product(chars,repeat=2):
            if p>=t: continue
            for m in {lcm(d,e) for d in w for e in w}:
                assert sum(chi(m*i,p)*chi(m*i,t) for i in range(p*t))==0
                stats['periods']+=1
            assert abs(sum(v*chi(n,p)*chi(n,t) for n,v in enumerate(W,D)))<=len(w)**2*p*t
            stats['cross_terms']+=1
    for q in (2,3,5,7):
        pool=[r for r in range(17,70) if prime(r) and r%q==1]
        for j in range(1,5):
            u=Counter(prod(row) for row in product(pool,repeat=j))
            assert max(u.values())<=factorial(j)
            for p in chars:
                assert sum(F(chi(r,p),r) for r in pool)**j==sum(F(v*chi(n,p),n) for n,v in u.items())
                stats['moments']+=1
    print(dict(stats))

if __name__=='__main__': run()
