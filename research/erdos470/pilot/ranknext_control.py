"""Brute-check small complementary roots and exact rational pair inequalities."""
from ranknext import possible, candidates, Counter, gcd, isqrt
from fractions import Fraction as F
from math import prod
assert __debug__

def prime(q):
    return q>1 and all(q%d for d in range(2,isqrt(q)+1))

def main():
    c=Counter()
    for E in (7,11):
        primes=[p for p in range(3,60,2) if prime(p) and pow(-2*E,(p-1)//2,p)==1]
        for h in [(p,p,q) for p in primes for q in primes if q!=p]:
            M=prod(h)
            for m in (1,3,5,11):
                if gcd(m,M)>1:continue
                r=next(z for z in range(M) if (2*m*m*z*z+E)%M==0)
                assert possible(m*m,M,E,h,r,c)
                assert not possible(m*m,M,E,h,r-1,c)
                c['root_cases']+=1
        for n in range(5,150):
            for d in (1,2,3,4,5,7):
                s=2*n-d
                a=F(2*n,d)
                lo,hi=max(3,s//d+1),4*n//d
                if lo>hi:continue
                allowed=set(candidates(lo,hi,n,s,s,n,E))
                for q in range(lo,hi+1):
                    if not prime(q):continue
                    if q<=a:assert q in allowed;continue
                    R=int(a*(q-1)/(q-a))
                    D=2*n*q*q-s*(q*q+q+1)
                    if R>q and F(2*n*q*q,D)<=R+F(1+E,q):
                        assert q in allowed
                        c['pair_cases']+=1
    print(c)
if __name__=='__main__':main()
